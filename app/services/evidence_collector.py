import platform
import subprocess
import uuid
from datetime import datetime
from pathlib import Path


class EvidenceCollector:
    def __init__(self, collector_id: str):
        self.collector_id = collector_id

    def collect(self) -> dict:
        """Collect system security configuration."""
        evidence = {
            "evidence_id": str(uuid.uuid4()),
            "timestamp": datetime.utcnow().isoformat(),
            "collector_id": self.collector_id,
            "source_system": platform.node(),
            "firewall_status": self._check_firewall(),
            "antivirus_status": self._check_antivirus(),
            "os_version": f"{platform.system()} {platform.release()}",
            "password_policy": self._check_password_policy(),
        }
        
        # Create raw data string for hashing
        evidence["raw_data"] = str(evidence)
        return evidence

    def _check_firewall(self) -> str:
        """Check firewall status based on OS."""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(
                    ["netsh", "advfirewall", "show", "allprofiles"],
                    capture_output=True, text=True, timeout=10
                )
                return "Enabled" if "ON" in result.stdout else "Disabled"
            else:
                result = subprocess.run(
                    ["sudo", "ufw", "status"], capture_output=True, text=True, timeout=10
                )
                return "Enabled" if "active" in result.stdout else "Disabled"
        except Exception:
            return "Unknown"

    def _check_antivirus(self) -> str:
        """Check antivirus status based on OS."""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(
                    ["powershell", "-Command", "Get-MpComputerStatus"],
                    capture_output=True, text=True, timeout=10
                )
                return "Active" if "True" in result.stdout else "Inactive"
            else:
                result = subprocess.run(
                    ["systemctl", "status", "clamav-daemon"],
                    capture_output=True, text=True, timeout=10
                )
                return "Active" if "active (running)" in result.stdout else "Inactive"
        except Exception:
            return "Unknown"

    def _check_password_policy(self) -> dict:
        """Check password policy based on OS."""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(
                    ["net", "accounts"],
                    capture_output=True, text=True, timeout=10
                )
                # Parse minimum password length
                min_length = 0
                for line in result.stdout.split('\n'):
                    if "Minimum password length" in line:
                        try:
                            min_length = int(line.split(':')[1].strip())
                        except:
                            pass
                return {"min_length": min_length, "complexity": True}
            else:
                # Linux - check pwquality.conf
                pwquality_path = Path("/etc/security/pwquality.conf")
                if pwquality_path.exists():
                    content = pwquality_path.read_text()
                    min_length = 8
                    for line in content.split('\n'):
                        if "minlen" in line and not line.startswith('#'):
                            try:
                                min_length = int(line.split('=')[1].strip())
                            except:
                                pass
                    return {"min_length": min_length, "complexity": True}
                return {"min_length": 8, "complexity": True}
        except Exception:
            return {"min_length": 8, "complexity": True}

    def save_evidence_file(self, evidence: dict, evidence_dir: str = "data/evidence") -> str:
        """Save evidence to a text file."""
        evidence_path = Path(evidence_dir)
        evidence_path.mkdir(parents=True, exist_ok=True)
        
        filename = f"evidence_{evidence['evidence_id']}.txt"
        file_path = evidence_path / filename
        
        with open(file_path, 'w') as f:
            f.write(evidence["raw_data"])
        
        return str(file_path)
