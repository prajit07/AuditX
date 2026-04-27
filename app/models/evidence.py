from pydantic import BaseModel
from datetime import datetime
import uuid


class EvidenceRecord(BaseModel):
    evidence_id: str = str(uuid.uuid4())
    timestamp: datetime = datetime.utcnow()
    collector_id: str
    source_system: str
    firewall_status: str
    antivirus_status: str
    os_version: str
    password_policy: dict
    raw_data: str
