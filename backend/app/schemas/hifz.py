from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime


class HifzEntryCreate(BaseModel):
    entry_type: str = Field(..., pattern="^(sabaq|sabaq_para|dohar)$")
    surah: str = Field(..., min_length=1)
    from_ayah: int = Field(..., ge=1)
    to_ayah: int = Field(..., ge=1)
    mistakes: int = Field(default=0, ge=0)
    notes: Optional[str] = None
    date: Optional[datetime] = None


class HifzEntryResponse(BaseModel):
    id: UUID
    user_id: UUID
    date: datetime
    entry_type: str
    surah: str
    from_ayah: int
    to_ayah: int
    mistakes: int
    notes: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


class HifzStatsResponse(BaseModel):
    total_entries: int
    sabaq_count: int
    sabaq_para_count: int
    dohar_count: int
    total_mistakes: int
    streak_days: int
