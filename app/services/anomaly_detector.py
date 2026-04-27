from sklearn.ensemble import IsolationForest
import numpy as np
from typing import List, Dict, Any


class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.is_trained = False

    def featurize(self, evidence: dict) -> list:
        """Convert evidence to numerical feature vector."""
        return [
            1 if evidence.get("firewall_status") == "Enabled" else 0,
            1 if evidence.get("antivirus_status") == "Active" else 0,
            evidence.get("password_policy", {}).get("min_length", 0),
            1 if "11" in str(evidence.get("os_version", "")) else 0,
        ]

    def train(self, evidence_list: List[Dict[str, Any]]):
        """Train on historical normal compliance data."""
        features = np.array([self.featurize(e) for e in evidence_list])
        if len(features) > 0:
            self.model.fit(features)
            self.is_trained = True

    def detect(self, evidence: dict) -> bool:
        """Returns True if anomalous."""
        if not self.is_trained:
            return False
        features = np.array([self.featurize(evidence)])
        prediction = self.model.predict(features)
        return prediction[0] == -1  # -1 = anomaly
