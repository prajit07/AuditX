from fastapi import APIRouter, HTTPException
from app.services.risk_engine import RiskEngine
from app.services.compliance_engine import ComplianceEngine
from app.services.evidence_collector import EvidenceCollector
from app.services import risk_engine, compliance

router = APIRouter()


@router.get("/calculate")
async def calculate_risk():
    """Calculate risk scores for non-compliant controls."""
    try:
        from pathlib import Path
        evidence_dir = Path("data/evidence")
        
        if not evidence_dir.exists() or len(list(evidence_dir.glob("*.txt"))) == 0:
            # Generate sample evidence for demo
            collector = EvidenceCollector("Agent1")
            evidence = collector.collect()
        else:
            # Load the most recent evidence
            evidence_files = sorted(evidence_dir.glob("*.txt"), key=lambda x: x.stat().st_mtime, reverse=True)
            if evidence_files:
                with open(evidence_files[0], 'r') as f:
                    content = f.read()
                    evidence = eval(content)
            else:
                collector = EvidenceCollector("Agent1")
                evidence = collector.collect()

        compliance_results = compliance.evaluate(evidence)
        risk_assessment = risk_engine.calculate_risk(compliance_results["results"])
        
        return risk_assessment
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/parameters")
async def get_risk_parameters():
    """Get risk parameters for all controls."""
    return {"risk_params": RiskEngine.RISK_PARAMS}
