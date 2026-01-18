from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from .auth import UserResponse
from .hifz import HifzEntryResponse


class UserWithStats(BaseModel):
    id: UUID
    email: str
    name: str
    is_admin: bool
    created_at: datetime
    total_entries: int
    last_entry_date: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserDetailResponse(BaseModel):
    user: UserResponse
    entries: List[HifzEntryResponse]
    stats: dict


class AdminDashboardResponse(BaseModel):
    total_users: int
    total_entries: int
    active_today: int
    users: List[UserWithStats]
