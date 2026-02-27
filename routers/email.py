from fastapi import APIRouter, Depends, BackgroundTasks, Request
from sqlalchemy.ext.asyncio import AsyncSession

from api.deps import get_current_active_user
from db.database import get_db
from models.user import User
from models.audit import AuditLog
from schemas.email import EmailAnalyzeRequest, EmailRiskVerdict
from services.osint import OSINTService
from services.risk_engine import RiskEngine
from slowapi import Limiter
from slowapi.util import get_remote_address

router = APIRouter(prefix="/analyze", tags=["Email Intelligence"])
limiter = Limiter(key_func=get_remote_address)

async def log_audit(db: AsyncSession, user_id: int, verdict: EmailRiskVerdict):
    audit = AuditLog(
        user_id=user_id,
        target_email=verdict.email,
        risk_score=verdict.risk_score,
        verdict=verdict.verdict,
        signals=verdict.signals.model_dump()
    )
    db.add(audit)
    await db.commit()

@router.post("/", response_model=EmailRiskVerdict)
@limiter.limit("10/minute")
async def analyze_email(
    request: Request,
    payload: EmailAnalyzeRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    signals = await OSINTService.analyze_all(payload.email)
    verdict = RiskEngine.calculate_risk(payload.email, signals)
    
    background_tasks.add_task(log_audit, db, current_user.id, verdict)
    
    return verdict
