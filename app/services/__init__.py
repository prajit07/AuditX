from app.services.blockchain_service import BlockchainService
from app.services.compliance_engine import ComplianceEngine
from app.services.risk_engine import RiskEngine
from app.services.anomaly_detector import AnomalyDetector
from app.services.attestation import AgentAttestation

# Initialize shared service instances
blockchain = BlockchainService()
compliance = ComplianceEngine()
risk_engine = RiskEngine()
anomaly = AnomalyDetector()
attestation = AgentAttestation()
