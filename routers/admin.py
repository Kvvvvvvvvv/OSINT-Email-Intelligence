from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func

from api.deps import get_current_admin_user
from db.database import get_db
from models.audit import AuditLog

router = APIRouter(prefix="/admin", tags=["Admin Analytics"])

@router.get("/stats")
async def get_stats(db: AsyncSession = Depends(get_db), current_user = Depends(get_current_admin_user)):
    total_checks_res = await db.execute(select(func.count(AuditLog.id)))
    total_checks = total_checks_res.scalar()
    
    avg_score_res = await db.execute(select(func.avg(AuditLog.risk_score)))
    avg_score = avg_score_res.scalar() or 0.0
    
    return {
        "total_emails_checked": total_checks,
        "average_risk_score": round(avg_score, 2)
    }

@router.get("/logs")
async def get_logs(limit: int = 10, offset: int = 0, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_admin_user)):
    result = await db.execute(select(AuditLog).order_by(AuditLog.timestamp.desc()).offset(offset).limit(limit))
    return result.scalars().all()
