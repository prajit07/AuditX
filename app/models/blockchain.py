import hashlib
import json
from datetime import datetime
from typing import Optional


class Block:
    def __init__(self, block_number: int, evidence_hash: str,
                 previous_hash: str, timestamp: Optional[str] = None):
        self.block_number = block_number
        self.timestamp = timestamp or datetime.utcnow().isoformat()
        self.evidence_hash = evidence_hash
        self.previous_hash = previous_hash
        self.block_hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        block_data = f"{self.block_number}{self.timestamp}{self.evidence_hash}{self.previous_hash}"
        return hashlib.sha256(block_data.encode()).hexdigest()

    def to_dict(self) -> dict:
        return {
            "block_number": self.block_number,
            "timestamp": self.timestamp,
            "evidence_hash": self.evidence_hash,
            "previous_hash": self.previous_hash,
            "block_hash": self.block_hash,
        }
