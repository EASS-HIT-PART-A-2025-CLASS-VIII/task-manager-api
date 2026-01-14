"""
Manual Rate Limiting Implementation
Simple in-memory rate limiter for login attempts
"""

from datetime import datetime, timedelta
from typing import Dict, Tuple
from fastapi import HTTPException

# In-memory storage for login attempts
# Format: {username: {"attempts": count, "blocked_until": datetime}}
login_attempts: Dict[str, dict] = {}

# Configuration
MAX_ATTEMPTS = 5
BLOCK_DURATION_MINUTES = 15

def check_rate_limit(username: str) -> None:
    """
    Check if user has exceeded rate limit
    Raises HTTPException if blocked
    """
    now = datetime.now()
    
    # Get user's attempt data
    if username not in login_attempts:
        login_attempts[username] = {
            "attempts": 0,
            "blocked_until": None
        }
    
    user_data = login_attempts[username]
    
    # Check if currently blocked
    if user_data["blocked_until"] and now < user_data["blocked_until"]:
        time_left = (user_data["blocked_until"] - now).total_seconds() / 60
        raise HTTPException(
            status_code=429,
            detail=f"Too many login attempts. Please try again in {time_left:.1f} minutes."
        )
    
    # Reset if block period has passed
    if user_data["blocked_until"] and now >= user_data["blocked_until"]:
        user_data["attempts"] = 0
        user_data["blocked_until"] = None

def record_failed_attempt(username: str) -> None:
    """
    Record a failed login attempt
    Block user if max attempts exceeded
    """
    now = datetime.now()
    
    if username not in login_attempts:
        login_attempts[username] = {
            "attempts": 0,
            "blocked_until": None
        }
    
    user_data = login_attempts[username]
    user_data["attempts"] += 1
    
    # Block if exceeded max attempts
    if user_data["attempts"] >= MAX_ATTEMPTS:
        user_data["blocked_until"] = now + timedelta(minutes=BLOCK_DURATION_MINUTES)
        raise HTTPException(
            status_code=429,
            detail=f"Too many failed login attempts. Account locked for {BLOCK_DURATION_MINUTES} minutes."
        )

def reset_attempts(username: str) -> None:
    """
    Reset attempts after successful login
    """
    if username in login_attempts:
        login_attempts[username] = {
            "attempts": 0,
            "blocked_until": None
        }

def get_attempts_info(username: str) -> Tuple[int, int]:
    """
    Get current attempts info
    Returns: (current_attempts, remaining_attempts)
    """
    if username not in login_attempts:
        return (0, MAX_ATTEMPTS)
    
    attempts = login_attempts[username]["attempts"]
    remaining = MAX_ATTEMPTS - attempts
    return (attempts, max(0, remaining))