import pytest
from app.services.blockchain_service import BlockchainService
from pathlib import Path
import tempfile
import os


def test_blockchain_service():
    # Use a temporary directory for testing
    original_ledger_path = Path("data/ledger.json")
    
    # Create a temporary ledger
    with tempfile.TemporaryDirectory() as tmpdir:
        temp_ledger = Path(tmpdir) / "test_ledger.json"
        
        # Monkey patch the LEDGER_PATH
        import app.services.blockchain_service as bs
        original_path = bs.LEDGER_PATH
        bs.LEDGER_PATH = temp_ledger
        
        try:
            blockchain = BlockchainService()
            
            # Test genesis block
            assert len(blockchain.chain) == 1
            assert blockchain.chain[0]["block_number"] == 0
            
            # Test adding a block
            test_hash = "a" * 64
            block = blockchain.add_block(test_hash)
            
            assert block.block_number == 1
            assert block.evidence_hash == test_hash
            assert len(blockchain.chain) == 2
            
            # Test chain integrity
            assert blockchain.verify_chain_integrity() == True
            
        finally:
            bs.LEDGER_PATH = original_path
