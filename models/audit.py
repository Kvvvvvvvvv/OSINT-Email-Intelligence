from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey
from datetime import datetime
from db.database import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    target_email = Column(String, index=True)
    risk_score = Column(Float)
    verdict = Column(String)
    signals = Column(JSON)
    timestamp = Column(DateTime, default=datetime.utcnow)
