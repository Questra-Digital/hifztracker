from datetime import datetime, timedelta
from uuid import UUID
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from app.db.models import User, HifzEntry
from app.schemas.admin import UserWithStats, AdminDashboardResponse


class AdminService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_dashboard_data(self) -> AdminDashboardResponse:
        users_result = await self.db.execute(
            select(User).where(User.is_admin == False).order_by(User.created_at.desc())
        )
        users = users_result.scalars().all()
        
        entries_result = await self.db.execute(select(func.count(HifzEntry.id)))
        total_entries = entries_result.scalar() or 0
        
        today = datetime.utcnow().date()
        active_result = await self.db.execute(
            select(func.count(func.distinct(HifzEntry.user_id)))
            .where(func.date(HifzEntry.date) == today)
        )
        active_today = active_result.scalar() or 0
        
        users_with_stats = []
        for user in users:
            stats_result = await self.db.execute(
                select(
                    func.count(HifzEntry.id).label("total"),
                    func.max(HifzEntry.date).label("last_date")
                )
                .where(HifzEntry.user_id == user.id)
            )
            stats = stats_result.one()
            
            users_with_stats.append(UserWithStats(
                id=user.id,
                email=user.email,
                name=user.name,
                is_admin=user.is_admin,
                created_at=user.created_at,
                total_entries=stats.total or 0,
                last_entry_date=stats.last_date
            ))
        
        return AdminDashboardResponse(
            total_users=len(users),
            total_entries=total_entries,
            active_today=active_today,
            users=users_with_stats
        )
    
    async def get_user_entries(self, user_id: UUID) -> List[HifzEntry]:
        result = await self.db.execute(
            select(HifzEntry)
            .where(HifzEntry.user_id == user_id)
            .order_by(HifzEntry.date.desc())
        )
        return result.scalars().all()
    
    async def delete_user(self, user_id: UUID) -> bool:
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if not user or user.is_admin:
            return False
        
        await self.db.delete(user)
        await self.db.commit()
        return True
