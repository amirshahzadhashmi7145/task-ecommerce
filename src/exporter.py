import json
from typing import Dict, List
from datetime import datetime, timezone

class DataExporter:
    def export(self, customers: List[Dict], output_file: str) -> Dict:
        customers_sorted = sorted(customers, key=lambda c: c["full_name"].lower())
        summary = self._summary(customers_sorted)
        payload = {
            "metadata": {
                "total_customers": len(customers_sorted),
                "export_timestamp": datetime.now(timezone.utc).isoformat(),
                "data_quality_summary": summary,
            },
            "customers": customers_sorted,
        }
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        return payload

    def _summary(self, customers: List[Dict]) -> Dict[str, int]:
        buckets = {"high_quality": 0, "medium_quality": 0, "low_quality": 0}
        for c in customers:
            s = c["data_quality_score"]
            if s >= 85: buckets["high_quality"] += 1
            elif s >= 60: buckets["medium_quality"] += 1
            else: buckets["low_quality"] += 1
        return buckets
