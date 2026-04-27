from typing import List, Dict


class RiskEngine:
    # Default risk parameters per control
    RISK_PARAMS = {
        "firewall_status": {"probability": 0.3, "impact": 5000},
        "antivirus_status": {"probability": 0.25, "impact": 4000},
        "password_policy": {"probability": 0.4, "impact": 3000},
        "os_version": {"probability": 0.2, "impact": 2000},
    }

    def calculate_risk(self, compliance_results: List[Dict]) -> Dict:
        """Calculate ALE-based risk for non-compliant controls."""
        risks = []
        total_risk = 0

        for result in compliance_results:
            if result["status"] == "Non-Compliant":
                control = result["control"].split(".")[0]
                params = self.RISK_PARAMS.get(control, {"probability": 0.1, "impact": 1000})
                risk_value = params["probability"] * params["impact"]
                total_risk += risk_value
                risks.append({
                    "control": result["control"],
                    "probability": params["probability"],
                    "impact": params["impact"],
                    "risk_value": risk_value,
                })

        return {"risks": risks, "total_risk": total_risk}
