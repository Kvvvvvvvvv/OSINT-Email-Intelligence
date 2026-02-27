from pydantic import BaseModel, EmailStr
from typing import Dict, Any, List

class EmailAnalyzeRequest(BaseModel):
    email: EmailStr

class OSINTSignals(BaseModel):
    format_valid: bool
    is_disposable: bool
    has_mx_records: bool
    domain_reputation: str
    known_breaches: int
    suspicious_patterns: bool
    blacklisted: bool

class EmailRiskVerdict(BaseModel):
    email: str
    risk_score: float
    verdict: str
    signals: OSINTSignals
