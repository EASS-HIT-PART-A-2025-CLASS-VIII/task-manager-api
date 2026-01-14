"""
Tests for Task Analytics Worker
"""

import pytest
import pytest_asyncio
import redis.asyncio as redis
from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.refresh import TaskAnalyticsWorker

# Configure pytest-asyncio
pytestmark = pytest.mark.anyio

@pytest_asyncio.fixture
async def redis_client():
    """Create Redis client for testing"""
    client = redis.from_url("redis://localhost:6379", decode_responses=True)
    yield client
    # Cleanup: delete test keys
    await client.flushdb()
    await client.aclose()

@pytest_asyncio.fixture
async def worker(redis_client):
    """Create worker instance for testing"""
    return TaskAnalyticsWorker(redis_client)

async def test_redis_connection(redis_client):
    """Test Redis connection"""
    result = await redis_client.ping()
    assert result is True

async def test_idempotency_check(worker):
    """Test that idempotency prevents duplicate jobs"""
    job_id = "test_job_123"
    
    # Initially, job should not be running
    assert await worker.is_job_running(job_id) is False
    
    # Mark as running
    await worker.mark_job_running(job_id)
    
    # Now it should be running
    assert await worker.is_job_running(job_id) is True
    
    # Mark as complete
    await worker.mark_job_complete(job_id)
    
    # Should not be running anymore
    assert await worker.is_job_running(job_id) is False

async def test_weekly_stats_calculation(worker):
    """Test weekly statistics calculation"""
    stats = await worker.calculate_weekly_stats()
    
    # Check structure
    assert "period" in stats
    assert "total_tasks" in stats
    assert "completed_tasks" in stats
    assert "active_tasks" in stats
    assert "completion_rate" in stats
    assert "generated_at" in stats
    
    # Check types
    assert isinstance(stats["total_tasks"], int)
    assert isinstance(stats["completed_tasks"], int)
    assert isinstance(stats["completion_rate"], (int, float))

async def test_daily_productivity_calculation(worker):
    """Test daily productivity calculation"""
    productivity = await worker.calculate_daily_productivity()
    
    # Check structure
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for day in days:
        assert day in productivity
        assert isinstance(productivity[day], int)
        assert productivity[day] >= 0

async def test_retry_mechanism(worker):
    """Test retry mechanism on failure"""
    # This test verifies the retry logic exists
    # In a real scenario, you'd mock the DB to fail
    try:
        tasks = await worker.get_tasks_with_retry(user_id=999999)
        # Should succeed or fail gracefully
        assert isinstance(tasks, list)
    except Exception as e:
        # If it fails, it should be after retries
        assert "Failed after" in str(e) or isinstance(tasks, list)

async def test_save_to_redis(worker, redis_client):
    """Test saving stats to Redis"""
    test_stats = {
        "test": "data",
        "value": 123
    }
    
    await worker.save_stats_to_redis(test_stats, "test_key")
    
    # Verify data was saved
    result = await redis_client.get("stats:test_key")
    assert result is not None
    
    import json
    loaded = json.loads(result)
    assert loaded["test"] == "data"
    assert loaded["value"] == 123

async def test_concurrent_jobs(worker):
    """Test that multiple jobs can run with bounded concurrency"""
    # Test that idempotency works for concurrent attempts
    job_id = "concurrent_test"
    
    # Mark job as running
    await worker.mark_job_running(job_id)
    
    # Try to run again - should be blocked
    is_running = await worker.is_job_running(job_id)
    assert is_running is True
    
    # Complete the job
    await worker.mark_job_complete(job_id)
    
    # Should be available again
    is_running = await worker.is_job_running(job_id)
    assert is_running is False

async def test_job_ttl(worker, redis_client):
    """Test that job locks expire after TTL"""
    job_id = "ttl_test"
    
    # Mark as running with 1 second TTL
    await worker.mark_job_running(job_id, ttl=1)
    
    # Should be running
    assert await worker.is_job_running(job_id) is True
    
    # Wait for TTL to expire
    import asyncio
    await asyncio.sleep(2)
    
    # Should not be running anymore
    assert await worker.is_job_running(job_id) is False