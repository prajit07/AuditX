import hashlib
import json
from pathlib import Path
from app.models.blockchain import Block


LEDGER_PATH = Path("data/ledger.json")


class BlockchainService:
    def __init__(self):
        self.chain = self._load_ledger()
        if not self.chain:
            self._create_genesis_block()

    def hash_evidence(self, evidence_file_path: str) -> str:
        """Generate SHA-256 hash of an evidence file."""
        with open(evidence_file_path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()

    def add_block(self, evidence_hash: str) -> Block:
        """Add a new block to the chain."""
        previous_hash = self.chain[-1]["block_hash"]
        block_number = len(self.chain)
        block = Block(block_number, evidence_hash, previous_hash)
        self.chain.append(block.to_dict())
        self._save_ledger()
        return block

    def verify_evidence(self, evidence_file_path: str, stored_hash: str) -> bool:
        """Verify evidence integrity by comparing hashes."""
        current_hash = self.hash_evidence(evidence_file_path)
        return current_hash == stored_hash

    def verify_chain_integrity(self) -> bool:
        """Verify the entire blockchain is intact."""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current["previous_hash"] != previous["block_hash"]:
                return False
        return True

    def get_evidence_hash(self, block_number: int) -> str:
        """Get evidence hash from a specific block."""
        if 0 <= block_number < len(self.chain):
            return self.chain[block_number]["evidence_hash"]
        return None

    def _create_genesis_block(self):
        genesis = Block(0, "0" * 64, "0" * 64)
        self.chain = [genesis.to_dict()]
        self._save_ledger()

    def _load_ledger(self) -> list:
        if LEDGER_PATH.exists():
            return json.loads(LEDGER_PATH.read_text())
        return []

    def _save_ledger(self):
        LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
        LEDGER_PATH.write_text(json.dumps(self.chain, indent=2))
