from fastapi import APIRouter
from app.services import blockchain

router = APIRouter()


@router.get("/chain")
async def get_chain():
    """Return full blockchain ledger."""
    return {"chain": blockchain.chain, "length": len(blockchain.chain)}


@router.get("/verify")
async def verify_chain():
    """Verify blockchain integrity."""
    return {"valid": blockchain.verify_chain_integrity()}


@router.get("/block/{block_number}")
async def get_block(block_number: int):
    """Get a specific block by number."""
    if 0 <= block_number < len(blockchain.chain):
        return blockchain.chain[block_number]
    return {"error": "Block not found"}
