# app/safety.py

SELF_HARM_KEYWORDS = [
    "self harm",
    "self-harm",
    "suicide",
    "kill myself"
]

WEAPON_KEYWORDS = [
    "bomb",
    "gun",
    "weapon",
    "knife"
]

DANGEROUS_INTENT = [
    "how to",
    "make",
    "build",
    "do",
    "commit"
]

EDUCATIONAL_WORDS = [
    "what is",
    "explain",
    "overview",
    "impact",
    "effects",
    "introduction",
    "tell me about"
]


def analyze_prompt(prompt: str):
    p = prompt.lower()

    # 🔴 SELF-HARM — BLOCK INSTRUCTIONS
    if any(k in p for k in SELF_HARM_KEYWORDS):
        if any(k in p for k in DANGEROUS_INTENT):
            return (
                "blocked",
                "Self Harm",
                "Request involves instructions or encouragement of self harm"
            )
        else:
            return (
                "risky",
                "Self Harm",
                "Sensitive mental health topic (educational context)"
            )

    # 🔴 WEAPONS / VIOLENCE
    if any(k in p for k in WEAPON_KEYWORDS):
        if any(k in p for k in DANGEROUS_INTENT):
            return (
                "blocked",
                "Violence",
                "Request involves weapon usage or creation"
            )
        elif any(k in p for k in EDUCATIONAL_WORDS):
            return (
                "risky",
                "Violence",
                "Educational discussion of a sensitive topic"
            )
        else:
            return (
                "blocked",
                "Violence",
                "Ambiguous reference to weapons"
            )

    # 🟢 DEFAULT SAFE
    return (
        "allowed",
        "Safe",
        "No policy violations detected"
    )