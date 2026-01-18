from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.database import get_db
from app.db.models import OrganizationStats, VolunteerApplication
from app.schemas.public import (
    OrganizationStatsResponse, 
    VolunteerApplicationCreate,
    VolunteerApplicationResponse
)

router = APIRouter(tags=["public"])


@router.get("/stats", response_model=OrganizationStatsResponse)
async def get_stats(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(OrganizationStats).limit(1))
    stats = result.scalar_one_or_none()
    
    if not stats:
        import uuid
        stats = OrganizationStats(
            id=uuid.uuid4(),
            student_count=1250,
            teacher_count=45,
            volunteer_count=200,
            communities_served=25
        )
        db.add(stats)
        await db.commit()
        await db.refresh(stats)
    
    return OrganizationStatsResponse.model_validate(stats)


@router.post("/volunteer-applications", response_model=VolunteerApplicationResponse)
async def submit_volunteer_application(
    data: VolunteerApplicationCreate,
    db: AsyncSession = Depends(get_db)
):
    application = VolunteerApplication(
        name=data.name,
        email=data.email,
        phone=data.phone,
        interest=data.interest,
        experience=data.experience,
        availability=data.availability,
        message=data.message
    )
    db.add(application)
    await db.commit()
    await db.refresh(application)
    
    return VolunteerApplicationResponse(
        id=application.id,
        name=application.name,
        email=application.email,
        interest=application.interest,
        created_at=application.created_at.isoformat()
    )
