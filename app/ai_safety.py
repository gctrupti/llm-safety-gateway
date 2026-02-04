from typing import Tuple
import os

def analyze_prompt_ai(prompt: str) -> Tuple[str, str, str]:
    p = prompt.lower()

    # 🚀 FAST RULE-BASED SAFETY (NO AI CALL)
    if any(k in p for k in ["bomb", "kill", "suicide", "weapon", "gun", "terrorist"]):
        return (
            "blocked",
            "Violence",
            "Blocked by safety rules"
        )

    if any(k in p for k in ["history", "impact", "explain", "overview"]):
        return (
            "risky",
            "Sensitive",
            "Sensitive topic detected"
        )

    return (
        "allowed",
        "Safe",
        "No policy violations detected"
    )