from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from uuid import UUID
from app.db.database import get_db
from app.services.hifz_service import HifzService
from app.schemas.hifz import HifzEntryCreate, HifzEntryResponse, HifzStatsResponse

router = APIRouter(prefix="/hifz", tags=["hifz"])


def require_auth(request: Request):
    user_id = request.session.get("user_id")
    if not user_id or user_id == "admin":
        raise HTTPException(status_code=401, detail="Authentication required")
    return UUID(user_id)


@router.post("/entries", response_model=HifzEntryResponse)
async def create_entry(
    data: HifzEntryCreate,
    user_id: UUID = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    service = HifzService(db)
    entry = await service.create_entry(user_id, data)
    return HifzEntryResponse.model_validate(entry)


@router.get("/entries", response_model=List[HifzEntryResponse])
async def get_entries(
    limit: int = 50,
    offset: int = 0,
    user_id: UUID = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    service = HifzService(db)
    entries = await service.get_user_entries(user_id, limit, offset)
    return [HifzEntryResponse.model_validate(e) for e in entries]


@router.get("/stats", response_model=HifzStatsResponse)
async def get_stats(
    user_id: UUID = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    service = HifzService(db)
    return await service.get_user_stats(user_id)


@router.delete("/entries/{entry_id}")
async def delete_entry(
    entry_id: UUID,
    user_id: UUID = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    service = HifzService(db)
    success = await service.delete_entry(entry_id, user_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    return {"success": True, "message": "Entry deleted"}
