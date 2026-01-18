import os
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.services.auth_service import AuthService
from app.schemas.auth import (
    RequestOTPSchema, VerifyOTPSchema, AdminLoginSchema,
    AuthResponse, OTPResponse, UserResponse
)
from app.core.security import verify_admin_credentials

router = APIRouter(prefix="/auth", tags=["auth"])


def get_session_user_id(request: Request):
    return request.session.get("user_id")


def get_session_is_admin(request: Request):
    return request.session.get("is_admin", False)


@router.post("/request-otp", response_model=OTPResponse)
async def request_otp(
    data: RequestOTPSchema,
    db: AsyncSession = Depends(get_db)
):
    from app.core.config import settings
    
    if data.email.lower() == settings.ADMIN_EMAIL.lower():
        raise HTTPException(
            status_code=400, 
            detail="Admin accounts must use password login"
        )
    
    service = AuthService(db)
    user, is_new = await service.get_or_create_user(data.email, data.name)
    otp = await service.create_otp(user.id)
    
    is_dev = os.getenv("NODE_ENV") == "development" or os.getenv("REPLIT_ENVIRONMENT") == "development"
    
    return OTPResponse(
        success=True,
        message=f"OTP sent to {data.email}",
        otp_code=otp if is_dev else None
    )


@router.post("/verify-otp", response_model=AuthResponse)
async def verify_otp(
    data: VerifyOTPSchema,
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    from app.core.config import settings
    
    if data.email.lower() == settings.ADMIN_EMAIL.lower():
        raise HTTPException(
            status_code=400, 
            detail="Admin accounts must use password login"
        )
    
    service = AuthService(db)
    user = await service.verify_otp(data.email, data.code)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired OTP")
    
    request.session["user_id"] = str(user.id)
    request.session["is_admin"] = False
    
    return AuthResponse(
        is_authenticated=True,
        is_admin=False,
        user=UserResponse.model_validate(user)
    )


@router.post("/admin-login", response_model=AuthResponse)
async def admin_login(
    data: AdminLoginSchema,
    request: Request
):
    if not verify_admin_credentials(data.email, data.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    request.session["user_id"] = "admin"
    request.session["is_admin"] = True
    
    return AuthResponse(
        is_authenticated=True,
        is_admin=True,
        user=UserResponse(
            id="00000000-0000-0000-0000-000000000000",
            email=data.email,
            name="Administrator",
            is_admin=True
        )
    )


@router.get("/me", response_model=AuthResponse)
async def get_current_user(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    user_id = request.session.get("user_id")
    
    if not user_id:
        return AuthResponse(is_authenticated=False)
    
    if user_id == "admin":
        from app.core.config import settings
        return AuthResponse(
            is_authenticated=True,
            is_admin=True,
            user=UserResponse(
                id="00000000-0000-0000-0000-000000000000",
                email=settings.ADMIN_EMAIL,
                name="Administrator",
                is_admin=True
            )
        )
    
    service = AuthService(db)
    from uuid import UUID
    user = await service.get_user_by_id(UUID(user_id))
    
    if not user:
        request.session.clear()
        return AuthResponse(is_authenticated=False)
    
    return AuthResponse(
        is_authenticated=True,
        is_admin=user.is_admin,
        user=UserResponse.model_validate(user)
    )


@router.post("/logout")
async def logout(request: Request):
    request.session.clear()
    return {"success": True, "message": "Logged out successfully"}
