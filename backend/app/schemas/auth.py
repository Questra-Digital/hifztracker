from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID


class RequestOTPSchema(BaseModel):
    email: EmailStr
    name: Optional[str] = None


class VerifyOTPSchema(BaseModel):
    email: EmailStr
    code: str = Field(..., min_length=6, max_length=6)


class AdminLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    email: str
    name: str
    is_admin: bool
    
    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    is_authenticated: bool
    is_admin: bool = False
    user: Optional[UserResponse] = None


class OTPResponse(BaseModel):
    success: bool
    message: str
    otp_code: Optional[str] = None  # Only in dev mode
