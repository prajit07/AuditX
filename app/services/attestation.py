from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from typing import Dict


class AgentAttestation:
    def __init__(self):
        self.registered_agents: Dict[str, any] = {}  # agent_id -> public_key

    def generate_agent_keys(self, agent_id: str):
        """Generate RSA key pair for an agent."""
        private_key = rsa.generate_private_key(
            public_exponent=65537, key_size=2048
        )
        public_key = private_key.public_key()
        self.registered_agents[agent_id] = public_key
        return private_key, public_key

    def sign_evidence(self, private_key, evidence_data: bytes) -> bytes:
        """Agent signs evidence with its private key."""
        return private_key.sign(
            evidence_data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )

    def verify_signature(self, agent_id: str, evidence_data: bytes,
                         signature: bytes) -> bool:
        """Verify agent's signature on evidence."""
        public_key = self.registered_agents.get(agent_id)
        if not public_key:
            return False
        try:
            public_key.verify(
                signature,
                evidence_data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            return True
        except Exception:
            return False

    def register_agent(self, agent_id: str, public_key):
        """Register an agent with its public key."""
        self.registered_agents[agent_id] = public_key
