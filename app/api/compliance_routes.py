from fastapi import APIRouter, HTTPException
from app.services.compliance_engine import ComplianceEngine
from app.services.evidence_collector import EvidenceCollector
from app.services import compliance

router = APIRouter()


@router.get("/evaluate")
async def evaluate_compliance():
    """Run compliance evaluation on latest evidence."""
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
                import json
                with open(evidence_files[0], 'r') as f:
                    content = f.read()
                    # Parse the raw data back to dict
                    evidence = eval(content)
            else:
                collector = EvidenceCollector("Agent1")
                evidence = collector.collect()

        results = compliance.evaluate(evidence)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/rules")
async def get_compliance_rules():
    """Get all compliance rules."""
    return {"rules": ComplianceEngine.RULES}
