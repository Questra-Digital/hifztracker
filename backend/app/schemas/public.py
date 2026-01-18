from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID


class OrganizationStatsResponse(BaseModel):
    id: UUID
    student_count: int
    teacher_count: int
    volunteer_count: int
    communities_served: int
    
    class Config:
        from_attributes = True


class VolunteerApplicationCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    phone: Optional[str] = None
    interest: str = Field(..., min_length=1)
    experience: Optional[str] = None
    availability: Optional[str] = None
    message: Optional[str] = None


class VolunteerApplicationResponse(BaseModel):
    id: UUID
    name: str
    email: str
    interest: str
    created_at: str
    
    class Config:
        from_attributes = True
