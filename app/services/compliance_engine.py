from typing import List, Dict, Any


class ComplianceEngine:
    """Rule-based compliance evaluation."""

    RULES = {
        "firewall_status": {"expected": "Enabled", "standard": "ISO 27001 A.13"},
        "antivirus_status": {"expected": "Active", "standard": "NIST SC-7"},
        "password_policy.min_length": {"expected_min": 8, "standard": "ISO 27001 A.9"},
        "os_version": {"must_contain": ["Windows 11", "Ubuntu 22", "Ubuntu 24"], "standard": "NIST SI-2"},
    }

    def evaluate(self, evidence: dict) -> dict:
        results = []
        for control, rule in self.RULES.items():
            value = self._get_nested(evidence, control)
            compliant = self._check_rule(value, rule)
            results.append({
                "control": control,
                "status": "Compliant" if compliant else "Non-Compliant",
                "standard": rule["standard"],
                "actual_value": str(value) if value is not None else "N/A",
            })

        satisfied = sum(1 for r in results if r["status"] == "Compliant")
        total = len(results)
        compliance_score = (satisfied / total) * 100 if total > 0 else 0

        return {
            "results": results,
            "compliance_score": compliance_score,
            "satisfied_controls": satisfied,
            "total_controls": total,
        }

    def _check_rule(self, value: Any, rule: Dict[str, Any]) -> bool:
        if "expected" in rule:
            return value == rule["expected"]
        if "expected_min" in rule:
            return isinstance(value, (int, float)) and value >= rule["expected_min"]
        if "must_contain" in rule:
            return any(v in str(value) for v in rule["must_contain"])
        return False

    def _get_nested(self, data: Dict[str, Any], key: str) -> Any:
        keys = key.split(".")
        for k in keys:
            data = data.get(k, None) if isinstance(data, dict) else None
        return data
