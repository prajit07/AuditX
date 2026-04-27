import pytest
from app.services.evidence_collector import EvidenceCollector


def test_evidence_collector():
    collector = EvidenceCollector("TestAgent")
    evidence = collector.collect()
    
    assert evidence is not None
    assert "collector_id" in evidence
    assert evidence["collector_id"] == "TestAgent"
    assert "firewall_status" in evidence
    assert "antivirus_status" in evidence
    assert "os_version" in evidence
    assert "password_policy" in evidence
