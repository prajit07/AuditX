from pydantic import BaseModel
from typing import List


class RiskItem(BaseModel):
    control: str
    probability: float
    impact: float
    risk_value: float


class RiskAssessment(BaseModel):
    risks: List[RiskItem]
    total_risk: float
