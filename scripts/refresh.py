"""
Task Analytics Refresh Worker
Calculates task statistics asynchronously with Redis-backed idempotency
"""

import asyncio
import redis.asyncio as redis
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json
import os
from sqlmodel import Session, select, create_engine
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import TaskDB as Task, get_engine

# Configuration
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
MAX_CONCURRENT_TASKS = 3  # Bounded concurrency
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

class TaskAnalyticsWorker:
    """Async worker for task analytics with Redis idempotency"""
    
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.engine = get_engine()
    
    async def is_job_running(self, job_id: str) -> bool:
        """Check if job is already running (idempotency)"""
        key = f"job:running:{job_id}"
        return await self.redis.exists(key) > 0
    
    async def mark_job_running(self, job_id: str, ttl: int = 300):
        """Mark job as running with TTL"""
        key = f"job:running:{job_id}"
        await self.redis.setex(key, ttl, "1")
    
    async def mark_job_complete(self, job_id: str):
        """Mark job as complete"""
        key = f"job:running:{job_id}"
        await self.redis.delete(key)
    
    async def get_tasks_with_retry(self, user_id: int = None, retry_count: int = 0) -> List[Task]:
        """Fetch tasks with retry logic"""
        try:
            with Session(self.engine) as session:
                statement = select(Task)
                # Note: Tasks don't have user_id in current schema
                results = session.exec(statement)
                return list(results.all())
        except Exception as e:
            if retry_count < MAX_RETRIES:
                print(f"⚠️  Retry {retry_count + 1}/{MAX_RETRIES} after error: {e}")
                await asyncio.sleep(RETRY_DELAY)
                return await self.get_tasks_with_retry(user_id, retry_count + 1)
            else:
                print(f"❌ Failed after {MAX_RETRIES} retries: {e}")
                raise
    
    async def calculate_weekly_stats(self, user_id: int = None) -> Dict[str, Any]:
        """Calculate weekly task statistics"""
        print(f"📊 Calculating weekly stats for user {user_id or 'all'}...")
        
        tasks = await self.get_tasks_with_retry(user_id)
        
        # Filter tasks from last 7 days
        week_ago = datetime.now() - timedelta(days=7)
        recent_tasks = [
            t for t in tasks 
            if t.created_at and t.created_at >= week_ago
        ]
        
        completed = [t for t in recent_tasks if t.completed]
        active = [t for t in recent_tasks if not t.completed]
        
        # Calculate stats
        stats = {
            "period": "last_7_days",
            "total_tasks": len(recent_tasks),
            "completed_tasks": len(completed),
            "active_tasks": len(active),
            "completion_rate": round(len(completed) / len(recent_tasks) * 100, 2) if recent_tasks else 0,
            "tasks_with_deadlines": len([t for t in recent_tasks if t.due_date]),
            "overdue_tasks": len([
                t for t in active 
                if t.due_date and t.due_date < datetime.now().date()
            ]),
            "generated_at": datetime.now().isoformat()
        }
        
        return stats
    
    async def calculate_daily_productivity(self, user_id: int = None) -> Dict[str, int]:
        """Calculate tasks completed per day of week"""
        print(f"📈 Calculating daily productivity for user {user_id or 'all'}...")
        
        tasks = await self.get_tasks_with_retry(user_id)
        completed = [t for t in tasks if t.completed and t.updated_at]
        
        # Group by day of week
        days = {
            "Monday": 0,
            "Tuesday": 0,
            "Wednesday": 0,
            "Thursday": 0,
            "Friday": 0,
            "Saturday": 0,
            "Sunday": 0
        }
        
        for task in completed:
            if task.updated_at:
                day_name = task.updated_at.strftime("%A")
                days[day_name] += 1
        
        return days
    
    async def save_stats_to_redis(self, stats: Dict[str, Any], key_suffix: str):
        """Save stats to Redis"""
        key = f"stats:{key_suffix}"
        await self.redis.setex(key, 3600, json.dumps(stats))  # 1 hour TTL
        print(f"✅ Saved stats to Redis: {key}")
    
    async def save_stats_to_file(self, stats: Dict[str, Any], filename: str):
        """Save stats to JSON file"""
        os.makedirs("output", exist_ok=True)
        filepath = f"output/{filename}"
        
        with open(filepath, "w") as f:
            json.dump(stats, f, indent=2)
        
        print(f"✅ Saved stats to file: {filepath}")
    
    async def run_analytics_job(self, job_id: str, user_id: int = None):
        """Run complete analytics job with idempotency"""
        
        # Check idempotency
        if await self.is_job_running(job_id):
            print(f"⏭️  Job {job_id} already running, skipping...")
            return
        
        try:
            # Mark as running
            await self.mark_job_running(job_id)
            
            # Calculate stats
            weekly_stats = await self.calculate_weekly_stats(user_id)
            daily_productivity = await self.calculate_daily_productivity(user_id)
            
            combined_stats = {
                "weekly": weekly_stats,
                "daily_productivity": daily_productivity
            }
            
            # Save to Redis and file
            await self.save_stats_to_redis(combined_stats, f"user_{user_id or 'all'}")
            await self.save_stats_to_file(combined_stats, f"analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
            
            print(f"🎉 Job {job_id} completed successfully!")
            
        finally:
            # Always mark as complete
            await self.mark_job_complete(job_id)

async def refresh_all_analytics():
    """Main refresh function with bounded concurrency"""
    print("🚀 Starting Task Analytics Refresh Worker...")
    
    # Connect to Redis
    redis_client = redis.from_url(REDIS_URL, decode_responses=True)
    
    try:
        # Test Redis connection
        await redis_client.ping()
        print("✅ Connected to Redis")
        
        worker = TaskAnalyticsWorker(redis_client)
        
        # Create jobs for different analytics
        jobs = [
            ("weekly_all", None),  # All users
        ]
        
        # Run jobs with bounded concurrency
        semaphore = asyncio.Semaphore(MAX_CONCURRENT_TASKS)
        
        async def run_job_with_semaphore(job_id: str, user_id: int = None):
            async with semaphore:
                await worker.run_analytics_job(job_id, user_id)
        
        tasks = [
            run_job_with_semaphore(job_id, user_id)
            for job_id, user_id in jobs
        ]
        
        await asyncio.gather(*tasks)
        
        print("✅ All analytics jobs completed!")
        
    finally:
        await redis_client.aclose()

if __name__ == "__main__":
    asyncio.run(refresh_all_analytics())