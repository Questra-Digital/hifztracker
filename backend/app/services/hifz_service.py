from datetime import datetime, timedelta
from uuid import UUID
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from app.db.models import HifzEntry
from app.schemas.hifz import HifzEntryCreate, HifzStatsResponse


class HifzService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_entry(self, user_id: UUID, data: HifzEntryCreate) -> HifzEntry:
        entry = HifzEntry(
            user_id=user_id,
            date=data.date or datetime.utcnow(),
            entry_type=data.entry_type,
            surah=data.surah,
            from_ayah=data.from_ayah,
            to_ayah=data.to_ayah,
            mistakes=data.mistakes,
            notes=data.notes
        )
        self.db.add(entry)
        await self.db.commit()
        await self.db.refresh(entry)
        return entry
    
    async def get_user_entries(
        self, 
        user_id: UUID, 
        limit: int = 50, 
        offset: int = 0
    ) -> List[HifzEntry]:
        result = await self.db.execute(
            select(HifzEntry)
            .where(HifzEntry.user_id == user_id)
            .order_by(HifzEntry.date.desc())
            .limit(limit)
            .offset(offset)
        )
        return result.scalars().all()
    
    async def get_user_stats(self, user_id: UUID) -> HifzStatsResponse:
        result = await self.db.execute(
            select(
                func.count(HifzEntry.id).label("total"),
                func.sum(func.cast(HifzEntry.entry_type == "sabaq", type_=int)).label("sabaq"),
                func.sum(func.cast(HifzEntry.entry_type == "sabaq_para", type_=int)).label("sabaq_para"),
                func.sum(func.cast(HifzEntry.entry_type == "dohar", type_=int)).label("dohar"),
                func.sum(HifzEntry.mistakes).label("mistakes")
            )
            .where(HifzEntry.user_id == user_id)
        )
        row = result.one()
        
        streak = await self._calculate_streak(user_id)
        
        return HifzStatsResponse(
            total_entries=row.total or 0,
            sabaq_count=row.sabaq or 0,
            sabaq_para_count=row.sabaq_para or 0,
            dohar_count=row.dohar or 0,
            total_mistakes=row.mistakes or 0,
            streak_days=streak
        )
    
    async def _calculate_streak(self, user_id: UUID) -> int:
        result = await self.db.execute(
            select(func.date(HifzEntry.date).label("entry_date"))
            .where(HifzEntry.user_id == user_id)
            .distinct()
            .order_by(func.date(HifzEntry.date).desc())
        )
        dates = [row.entry_date for row in result.all()]
        
        if not dates:
            return 0
        
        streak = 0
        today = datetime.utcnow().date()
        expected_date = today
        
        for entry_date in dates:
            if entry_date == expected_date:
                streak += 1
                expected_date = expected_date - timedelta(days=1)
            elif entry_date < expected_date:
                break
        
        return streak
    
    async def delete_entry(self, entry_id: UUID, user_id: UUID) -> bool:
        result = await self.db.execute(
            select(HifzEntry).where(
                and_(HifzEntry.id == entry_id, HifzEntry.user_id == user_id)
            )
        )
        entry = result.scalar_one_or_none()
        
        if not entry:
            return False
        
        await self.db.delete(entry)
        await self.db.commit()
        return True
