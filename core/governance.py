from enum import Enum

class RiskLevel(str, Enum):
    SAFE = "safe"
    PRIVILEGED = "privileged"
    DESTRUCTIVE = "destructive"

class GovernanceEngine:
    BLOCKED = ["rm -rf /", "format", "dd if="]
    
    def classify(self, action: str, cmd: str = "") -> RiskLevel:
        if any(p in cmd.lower() for p in self.BLOCKED):
            return RiskLevel.DESTRUCTIVE
        if any(k in cmd.lower() for k in ["sudo", "chmod 777"]):
            return RiskLevel.PRIVILEGED
        return RiskLevel.SAFE
    
    def is_allowed(self, risk: RiskLevel, mode: str = "chill") -> bool:
        if risk == RiskLevel.DESTRUCTIVE:
            return False
        if risk == RiskLevel.PRIVILEGED and mode == "chill":
            return False
        return True
