"""Central place for fair-use and per-user generation limits."""
from dataclasses import dataclass
@dataclass(frozen=True)
class QuotaDecision:
    allowed: bool
    reason: str = ""
