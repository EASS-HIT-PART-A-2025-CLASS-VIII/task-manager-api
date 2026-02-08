"""
Google OAuth2 Authentication
"""

import os
from authlib.integrations.starlette_client import OAuth
from fastapi import Request, HTTPException
from app.user_repository import user_repository
from app.database import get_session
from app.auth import create_access_token
from datetime import timedelta

# OAuth Configuration
oauth = OAuth()

oauth.register(
    name='google',
    client_id=os.getenv('GOOGLE_CLIENT_ID'),
    client_secret=os.getenv('GOOGLE_CLIENT_SECRET'),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile'
    }
)

async def google_login(request: Request):
    """Initiate Google OAuth flow"""
    redirect_uri = request.url_for('google_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)

async def google_callback(request: Request):
    """Handle Google OAuth callback"""
    try:
        token = await oauth.google.authorize_access_token(request)
        user_info = token.get('userinfo')
        
        if not user_info:
            raise HTTPException(status_code=400, detail="Failed to get user info")
        
        email = user_info.get('email')
        # Clean username - use email prefix to ensure uniqueness
        email_prefix = email.split('@')[0].replace('.', '_')
        name = email_prefix[:50]  # Use email as unique username
        
        # Check if user exists
        session = next(get_session())
        user = user_repository.get_by_email(email, session)
        
        if not user:
            # Create new user with Google account
            from app.models import UserCreate
            user_data = UserCreate(
                username=name,
                email=email,
                password="google-oauth-no-password"  # Dummy password for OAuth users
            )
            user = user_repository.create(user_data, session)
        
        # Create JWT token
        access_token = create_access_token(
            data={"sub": user.username, "user_id": user.id},
            expires_delta=timedelta(minutes=60)
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "username": user.username,
                "email": user.email
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"OAuth failed: {str(e)}")