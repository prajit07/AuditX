from pydantic import BaseModel
from typing import List, Optional


class ComplianceRule(BaseModel):
    control: str
    expected: Optional[str] = None
    expected_min: Optional[int] = None
    must_contain: Optional[List[str]] = None
    standard: str


class ComplianceResult(BaseModel):
    control: str
    status: str
    standard: str
    actual_value: str


class ComplianceReport(BaseModel):
    results: List[ComplianceResult]
    compliance_score: float
    satisfied_controls: int
    total_controls: int
