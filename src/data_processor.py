import random
from typing import Dict, List

ENGAGEMENT = ["high", "medium", "low"]
ACTIVITY = ["active", "inactive"]
CHANNELS = ["website", "mobile_app", "email_campaign"]
SEGMENTS = ["US-West", "US-East", "EU-Central", "APAC"]
TIERS = ["basic", "premium", "enterprise"]

class CustomerDataProcessor:
    def __init__(self, seed: int | None = None):
        if seed is not None:
            random.seed(seed)

    def process_customers(self, raw_customers: List[Dict]) -> List[Dict]:
        best_by_id: Dict[int, Dict] = {}
        for row in raw_customers:
            cid = int(row.get("id"))
            first = self._s(row.get("first_name"))
            last  = self._s(row.get("last_name"))
            email = self._s(row.get("email"))

            full_name = " ".join([p for p in (first, last) if p]) if (first or last) else "Unknown"
            email_domain, email_penalty = self._domain(email)

            out = {
                "customer_id": cid,
                "full_name": full_name,
                "email_domain": email_domain,
                "engagement_level": random.choice(ENGAGEMENT),
                "activity_status": random.choice(ACTIVITY),
                "acquisition_channel": random.choice(CHANNELS),
                "market_segment": random.choice(SEGMENTS),
                "customer_tier": random.choice(TIERS),
                "data_quality_score": self._score(email, first, last, full_name, email_penalty),
            }

            cur = best_by_id.get(cid)
            if not cur or out["data_quality_score"] > cur["data_quality_score"]:
                best_by_id[cid] = out

            # If equal scores and you want determinism, prefer lexicographically better name:
            # elif cur and out["data_quality_score"] == cur["data_quality_score"]:
            #     if out["full_name"] < cur["full_name"]:
            #         best_by_id[cid] = out

        return list(best_by_id.values())

    def _s(self, v) -> str:
        return v.strip() if isinstance(v, str) else ""

    def _domain(self, email: str) -> tuple[str, int]:
        if not email or "@" not in email:
            return "unknown", 10
        return email.split("@", 1)[1].lower().strip(), 0

    def _score(self, email, first, last, full_name, email_penalty) -> int:
        score = 100
        if not email: score -= 10
        score -= email_penalty
        if not first: score -= 10
        if not last:  score -= 10
        if full_name == "Unknown": score -= 10
        return max(0, min(100, score))
