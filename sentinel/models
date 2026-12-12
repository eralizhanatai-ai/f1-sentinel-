from enum import Enum 
from dataclasses import dataclass

class Severity(Enum):
    INFO ="info"
    LOW = "low"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class SecurityEvent:
    user: str
    timestamp: str 
    source: str 
    severity: Severity 
    message: str 
