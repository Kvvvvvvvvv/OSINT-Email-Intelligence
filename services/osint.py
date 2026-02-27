import re
import asyncio

DISPOSABLE_DOMAINS = {"tempmail.com", "10minutemail.com", "sharklasers.com", "guerrillamail.com", "mailinator.com"}
KNOWN_BREACHED = {"test@example.com", "admin@admin.com", "hacked@domain.com"}

class OSINTService:
    @staticmethod
    async def format_validation(email: str) -> bool:
        pattern = r"^[\w\.-]+@([\w-]+\.)+[\w-]{2,4}$"
        return bool(re.match(pattern, email))

    @staticmethod
    async def check_disposable(email: str) -> bool:
        domain = email.split('@')[-1]
        return domain in DISPOSABLE_DOMAINS

    @staticmethod
    async def check_mx_records(email: str) -> bool:
        await asyncio.sleep(0.1) # Simulate network call
        domain = email.split('@')[-1]
        if domain == "nomx.test":
            return False
        return True

    @staticmethod
    async def check_breaches(email: str) -> int:
        await asyncio.sleep(0.2)
        return 5 if email in KNOWN_BREACHED else 0

    @staticmethod
    async def check_suspicious_patterns(email: str) -> bool:
        local_part = email.split('@')[0]
        digits = sum(c.isdigit() for c in local_part)
        return digits > 5

    @staticmethod
    async def check_domain_reputation(email: str) -> str:
        await asyncio.sleep(0.1)
        domain = email.split('@')[-1]
        if domain.endswith(".xyz") or domain.endswith(".click"):
            return "poor"
        return "good"

    @staticmethod
    async def check_blacklist(email: str) -> bool:
        await asyncio.sleep(0.1)
        return email == "spam@spam.com"

    @classmethod
    async def analyze_all(cls, email: str) -> dict:
        format_valid, is_disposable, mx_records, breaches, suspicious, domain_rep, blacklisted = await asyncio.gather(
            cls.format_validation(email),
            cls.check_disposable(email),
            cls.check_mx_records(email),
            cls.check_breaches(email),
            cls.check_suspicious_patterns(email),
            cls.check_domain_reputation(email),
            cls.check_blacklist(email)
        )
        return {
            "format_valid": format_valid,
            "is_disposable": is_disposable,
            "has_mx_records": mx_records,
            "domain_reputation": domain_rep,
            "known_breaches": breaches,
            "suspicious_patterns": suspicious,
            "blacklisted": blacklisted
        }
