"""
Authentication API routes.
"""
from typing import Union
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.auth.service import AuthService
from app.auth.schemas import UserCreate, User, Token, LoginRequest
from app.auth.dependencies import get_current_user, get_current_active_user
from app.models.user import User as UserModel

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    """Register a new user."""
    auth_service = AuthService(db) if db else AuthService()
    
    try:
        user = await auth_service.register(user_data)
        # Convert to response model
        if isinstance(user, dict):
            return User(**user)
        else:
            return User.from_orm(user)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create user"
        )


@router.post("/login", response_model=Token)
async def login(
    login_data: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    """Login and get access token."""
    auth_service = AuthService(db) if db else AuthService()
    
    try:
        return await auth_service.login(login_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )


@router.get("/me", response_model=User)
async def get_current_user_info(
    current_user: Union[dict, UserModel] = Depends(get_current_active_user)
):
    """Get current user information."""
    if isinstance(current_user, dict):
        return User(**current_user)
    else:
        return User.from_orm(current_user)


@router.post("/logout")
async def logout():
    """Logout user (client should remove token)."""
    return {"message": "Successfully logged out"}


@router.get("/status")
async def auth_status():
    """Get authentication status and configuration."""
    from app.core.config import settings
    
    return {
        "auth_mode": settings.auth_mode,
        "authenticated": False,  # This would be determined by the frontend
        "features": {
            "registration": True,
            "password_reset": settings.auth_mode == "jwt",
            "oauth": bool(settings.google_client_id or settings.github_client_id),
        }
    }
