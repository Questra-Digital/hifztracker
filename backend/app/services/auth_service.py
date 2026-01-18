from datetime import datetime
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.db.models import User, OTPCode
from app.core.security import generate_otp, hash_otp, verify_otp, is_otp_expired
from app.schemas.auth import UserResponse
from typing import Optional, Tuple


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_or_create_user(self, email: str, name: Optional[str] = None) -> Tuple[User, bool]:
        result = await self.db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        
        if user:
            return user, False
        
        if not name:
            name = email.split("@")[0]
        
        user = User(email=email, name=name)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user, True
    
    async def create_otp(self, user_id: UUID) -> str:
        await self.db.execute(
            OTPCode.__table__.update()
            .where(and_(OTPCode.user_id == user_id, OTPCode.used == False))
            .values(used=True)
        )
        await self.db.commit()
        
        otp = generate_otp()
        print(otp)
        otp_code = OTPCode(user_id=user_id, code_hash=hash_otp(otp))
        self.db.add(otp_code)
        await self.db.commit()
        return otp
    
    async def verify_otp(self, email: str, code: str) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        
        if not user:
            return None
        
        result = await self.db.execute(
            select(OTPCode)
            .where(and_(
                OTPCode.user_id == user.id,
                OTPCode.used == False
            ))
            .order_by(OTPCode.created_at.desc())
            .limit(1)
        )
        otp_record = result.scalar_one_or_none()
        
        if not otp_record:
            return None
        
        if is_otp_expired(otp_record.created_at):
            return None
        
        if not verify_otp(code, otp_record.code_hash):
            return None
        
        otp_record.used = True
        await self.db.commit()
        return user
    
    async def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
