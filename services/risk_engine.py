from schemas.email import EmailRiskVerdict, OSINTSignals

class RiskEngine:
    @staticmethod
    def calculate_risk(email: str, signals: dict) -> EmailRiskVerdict:
        score = 0.0

        if not signals["format_valid"]:
            score += 100
        if signals["is_disposable"]:
            score += 80
        if not signals["has_mx_records"]:
            score += 50
        if signals["known_breaches"] > 0:
            score += min(signals["known_breaches"] * 5, 30)
        if signals["suspicious_patterns"]:
            score += 20
        if signals["domain_reputation"] == "poor":
            score += 40
        if signals["blacklisted"]:
            score += 100

        # Cap score at 100
        score = min(score, 100.0)

        if score >= 70:
            verdict = "HIGH_RISK"
        elif score >= 30:
            verdict = "MEDIUM_RISK"
        else:
            verdict = "LOW_RISK"
            
        return EmailRiskVerdict(
            email=email,
            risk_score=score,
            verdict=verdict,
            signals=OSINTSignals(**signals)
        )
