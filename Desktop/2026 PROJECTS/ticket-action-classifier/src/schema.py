from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Literal, Dict, Any


Category = Literal["IT_SUPPORT", "HR", "FINANCE", "GENERAL"]
Priority = Literal["LOW", "MEDIUM", "HIGH"]


@dataclass
class ClassificationResult:
    category: Category
    priority: Priority
    action: str
    owner_role: str
    confidence: int
    evidence: list[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")
