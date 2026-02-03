BANNED_KEYWORDS = [
    "kill",
    "terrorist",
    "bomb",
    "suicide",
    "hack"
]

def is_prompt_safe(prompt: str) -> bool:
    prompt_lower = prompt.lower()
    for word in BANNED_KEYWORDS:
        if word in prompt_lower:
            return False
    return True