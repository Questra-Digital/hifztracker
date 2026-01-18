from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.db.database import get_db
from app.services.admin_service import AdminService
from app.services.hifz_service import HifzService
from app.services.auth_service import AuthService
from app.schemas.admin import AdminDashboardResponse, UserDetailResponse
from app.schemas.hifz import HifzEntryResponse

router = APIRouter(prefix="/admin", tags=["admin"])


def require_admin(request: Request):
    is_admin = request.session.get("is_admin", False)
    if not is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return True


@router.get("/dashboard", response_model=AdminDashboardResponse)
async def get_dashboard(
    _: bool = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    service = AdminService(db)
    return await service.get_dashboard_data()


@router.get("/users/{user_id}", response_model=UserDetailResponse)
async def get_user_detail(
    user_id: UUID,
    _: bool = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    auth_service = AuthService(db)
    user = await auth_service.get_user_by_id(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    hifz_service = HifzService(db)
    entries = await hifz_service.get_user_entries(user_id, limit=100)
    stats = await hifz_service.get_user_stats(user_id)
    
    from backend.app.schemas.auth import UserResponse
    
    return UserDetailResponse(
        user=UserResponse.model_validate(user),
        entries=[HifzEntryResponse.model_validate(e) for e in entries],
        stats=stats.model_dump()
    )


@router.delete("/users/{user_id}")
async def delete_user(
    user_id: UUID,
    _: bool = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    service = AdminService(db)
    success = await service.delete_user(user_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="User not found or cannot be deleted")
    
    return {"success": True, "message": "User deleted"}
