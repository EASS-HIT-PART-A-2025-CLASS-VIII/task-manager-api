"""
Background Worker Entry Point
Runs the analytics refresh worker continuously or on-demand
"""

import asyncio
import signal
import sys
from refresh import refresh_all_analytics

# Graceful shutdown
shutdown_event = asyncio.Event()

def signal_handler(sig, frame):
    """Handle shutdown signals"""
    print("\n🛑 Received shutdown signal, stopping worker...")
    shutdown_event.set()

async def run_worker_loop(interval: int = 3600):
    """Run worker in a loop with interval (default: 1 hour)"""
    print(f"🔄 Worker running in loop mode (interval: {interval}s)")
    
    while not shutdown_event.is_set():
        try:
            await refresh_all_analytics()
            print(f"⏳ Waiting {interval}s until next run...")
            
            # Wait but check for shutdown
            for _ in range(interval):
                if shutdown_event.is_set():
                    break
                await asyncio.sleep(1)
                
        except KeyboardInterrupt:
            print("\n🛑 Interrupted by user")
            break
        except Exception as e:
            print(f"❌ Error in worker loop: {e}")
            await asyncio.sleep(10)  # Wait before retry

async def run_worker_once():
    """Run worker once and exit"""
    print("🎯 Running worker in one-shot mode")
    await refresh_all_analytics()

async def main():
    """Main entry point"""
    # Setup signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Check for mode
    mode = sys.argv[1] if len(sys.argv) > 1 else "loop"
    
    if mode == "once":
        await run_worker_once()
    else:
        interval = int(sys.argv[2]) if len(sys.argv) > 2 else 3600
        await run_worker_loop(interval)
    
    print("👋 Worker stopped")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Worker stopped by user")