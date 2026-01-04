from __future__ import annotations

from src.schema import ClassificationResult


def classify_text(text: str) -> ClassificationResult:
    """
    Day 1: deterministic dummy classifier (no AI yet).
    We return a stable JSON contract so the CLI is usable.
    """

    t = (text or "").lower()

    # Very simple heuristics for Day 1 only
    if any(k in t for k in ["wifi", "vpn", "laptop", "password", "email", "outlook", "printer"]):
        return ClassificationResult(
            category="IT_SUPPORT",
            priority="MEDIUM",
            action="Diagnose issue and request required details",
            owner_role="IT Administrator",
            confidence=40,
            evidence=["Keyword-based heuristic (Day 1)"],
        )

    if any(k in t for k in ["payroll", "vacation", "holiday", "contract", "sick", "absence"]):
        return ClassificationResult(
            category="HR",
            priority="MEDIUM",
            action="Review request and respond with policy/next steps",
            owner_role="HR Specialist",
            confidence=40,
            evidence=["Keyword-based heuristic (Day 1)"],
        )

    if any(k in t for k in ["invoice", "billing", "payment", "refund", "expense"]):
        return ClassificationResult(
            category="FINANCE",
            priority="MEDIUM",
            action="Validate request and request missing documentation",
            owner_role="Finance Analyst",
            confidence=40,
            evidence=["Keyword-based heuristic (Day 1)"],
        )

    return ClassificationResult(
        category="GENERAL",
        priority="LOW",
        action="Clarify request and route to the correct team",
        owner_role="Operations",
        confidence=30,
        evidence=["Fallback (Day 1)"],
    )
