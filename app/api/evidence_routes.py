from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.services.evidence_collector import EvidenceCollector
from app.services.blockchain_service import BlockchainService
from app.services.attestation import AgentAttestation
from app.services import blockchain, attestation

router = APIRouter()


class CollectRequest(BaseModel):
    collector_id: Optional[str] = "Agent1"


@router.post("/collect")
async def collect_evidence(request: CollectRequest):
    """Collect system evidence, hash it, store in blockchain."""
    try:
        collector = EvidenceCollector(request.collector_id)
        evidence = collector.collect()

        # Save evidence file
        evidence_path = collector.save_evidence_file(evidence)

        # Hash and add to blockchain
        evidence_hash = blockchain.hash_evidence(evidence_path)
        block = blockchain.add_block(evidence_hash)

        # Generate agent keys if not exists
        if request.collector_id not in attestation.registered_agents:
            private_key, public_key = attestation.generate_agent_keys(request.collector_id)
            # Sign the evidence
            signature = attestation.sign_evidence(private_key, evidence["raw_data"].encode())
        else:
            signature = None

        return {
            "evidence": evidence,
            "evidence_path": evidence_path,
            "block": block.to_dict(),
            "hash": evidence_hash,
            "signature": signature.hex() if signature else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/verify/{evidence_id}")
async def verify_evidence(evidence_id: str):
    """Verify evidence integrity against blockchain."""
    try:
        from pathlib import Path
        evidence_path = f"data/evidence/evidence_{evidence_id}.txt"
        
        if not Path(evidence_path).exists():
            raise HTTPException(status_code=404, detail="Evidence file not found")

        # Find the block with this evidence hash
        current_hash = blockchain.hash_evidence(evidence_path)
        
        # Search through blockchain for matching hash
        for block in blockchain.chain:
            if block["evidence_hash"] == current_hash:
                return {
                    "valid": True,
                    "evidence_id": evidence_id,
                    "block_number": block["block_number"],
                    "stored_hash": current_hash
                }
        
        return {
            "valid": False,
            "evidence_id": evidence_id,
            "message": "Hash not found in blockchain"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/list")
async def list_evidence():
    """List all evidence files."""
    from pathlib import Path
    evidence_dir = Path("data/evidence")
    
    if not evidence_dir.exists():
        return {"evidence_files": []}
    
    evidence_files = [f.name for f in evidence_dir.glob("*.txt")]
    return {"evidence_files": evidence_files}
