"""
Authentication service with dual mode support (mock and JWT).
"""
from typing import Optional, Union
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from app.models.user import User
from app.auth.schemas import UserCreate, UserInDB, Token, LoginRequest
from app.auth.security import verify_password, get_password_hash, create_access_token
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class MockAuthService:
    """Mock authentication service for development."""
    
    # Mock users for development
    MOCK_USERS = {
        "admin": {
            "id": 1,
            "username": "admin",
            "email": "admin@example.com",
            "full_name": "Admin User",
            "hashed_password": get_password_hash("admin123"),
            "is_active": True,
            "is_superuser": True,
            "is_verified": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        },
        "user": {
            "id": 2,
            "username": "user",
            "email": "user@example.com",
            "full_name": "Regular User",
            "hashed_password": get_password_hash("user123"),
            "is_active": True,
            "is_superuser": False,
            "is_verified": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
    }
    
    async def authenticate_user(self, username: str, password: str) -> Optional[dict]:
        """Authenticate user with mock data."""
        user_data = self.MOCK_USERS.get(username)
        if not user_data:
            # Try to find by email
            for user in self.MOCK_USERS.values():
                if user["email"] == username:
                    user_data = user
                    break
        
        if user_data and verify_password(password, user_data["hashed_password"]):
            return user_data
        return None
    
    async def get_user_by_username(self, username: str) -> Optional[dict]:
        """Get user by username."""
        return self.MOCK_USERS.get(username)
    
    async def get_user_by_email(self, email: str) -> Optional[dict]:
        """Get user by email."""
        for user in self.MOCK_USERS.values():
            if user["email"] == email:
                return user
        return None
    
    async def create_user(self, user_data: UserCreate) -> dict:
        """Create new user (mock)."""
        # In mock mode, just return a new user dict
        new_user = {
            "id": len(self.MOCK_USERS) + 1,
            "username": user_data.username,
            "email": user_data.email,
            "full_name": user_data.full_name,
            "hashed_password": get_password_hash(user_data.password),
            "is_active": user_data.is_active,
            "is_superuser": False,
            "is_verified": user_data.is_verified,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        self.MOCK_USERS[user_data.username] = new_user
        return new_user


class JWTAuthService:
    """JWT-based authentication service for production."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """Authenticate user against database."""
        # Try to find user by username or email
        stmt = select(User).where(
            (User.username == username) | (User.email == username)
        )
        result = await self.db.execute(stmt)
        user = result.scalar_one_or_none()
        
        if user and verify_password(password, user.hashed_password):
            # Update last login
            user.last_login = datetime.utcnow()
            await self.db.commit()
            return user
        return None
    
    async def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username."""
        stmt = select(User).where(User.username == username)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        stmt = select(User).where(User.email == email)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()
    
    async def create_user(self, user_data: UserCreate) -> User:
        """Create new user in database."""
        # Check if user already exists
        existing_user = await self.get_user_by_username(user_data.username)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered"
            )
        
        existing_email = await self.get_user_by_email(user_data.email)
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create new user
        db_user = User(
            username=user_data.username,
            email=user_data.email,
            full_name=user_data.full_name,
            hashed_password=get_password_hash(user_data.password),
            is_active=user_data.is_active,
            is_verified=user_data.is_verified,
        )
        
        self.db.add(db_user)
        await self.db.commit()
        await self.db.refresh(db_user)
        return db_user


class AuthService:
    """Main authentication service that switches between mock and JWT modes."""
    
    def __init__(self, db: Optional[AsyncSession] = None):
        self.db = db
        if settings.auth_mode == "mock":
            self.service = MockAuthService()
        else:
            if not db:
                raise ValueError("Database session required for JWT auth mode")
            self.service = JWTAuthService(db)
    
    async def login(self, login_data: LoginRequest) -> Token:
        """Login user and return access token."""
        user = await self.service.authenticate_user(login_data.username, login_data.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create access token
        access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
        access_token = create_access_token(
            data={"sub": user["username"] if isinstance(user, dict) else user.username,
                  "user_id": user["id"] if isinstance(user, dict) else user.id},
            expires_delta=access_token_expires
        )
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            expires_in=settings.access_token_expire_minutes * 60
        )
    
    async def register(self, user_data: UserCreate) -> Union[dict, User]:
        """Register new user."""
        return await self.service.create_user(user_data)
    
    async def get_current_user(self, username: str) -> Union[dict, User, None]:
        """Get current user by username."""
        return await self.service.get_user_by_username(username)
