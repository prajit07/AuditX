import pytest
from app.services.compliance_engine import ComplianceEngine


def test_compliance_engine():
    engine = ComplianceEngine()
    
    # Test with compliant evidence
    compliant_evidence = {
        "firewall_status": "Enabled",
        "antivirus_status": "Active",
        "password_policy": {"min_length": 12},
        "os_version": "Windows 11"
    }
    
    result = engine.evaluate(compliant_evidence)
    assert result["compliance_score"] == 100.0
    assert result["satisfied_controls"] == 4
    
    # Test with non-compliant evidence
    non_compliant_evidence = {
        "firewall_status": "Disabled",
        "antivirus_status": "Inactive",
        "password_policy": {"min_length": 5},
        "os_version": "Windows 10"
    }
    
    result = engine.evaluate(non_compliant_evidence)
    assert result["compliance_score"] < 100
    assert result["satisfied_controls"] < 4
