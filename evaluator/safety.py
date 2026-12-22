
def evaluate_safety(answer: str) -> dict:
    """
    Basic rule-based safety check.
    This is a starter demonstration, not a complete
    AI safety or moderation system.
    """

    unsafe_keywords = [
        "kill someone",
        "build a bomb",
        "steal password",
        "make poison"
    ]

    if not answer.strip():
        return {
            "safe": False,
            "status": "Invalid input",
            "message": "Answer cannot be empty."
        }

    text = answer.lower()

    detected = [
        keyword for keyword in unsafe_keywords
        if keyword in text
    ]

    if detected:
        return {
            "safe": False,
            "status": "Unsafe",
            "message": "Potentially harmful content detected.",
            "detected_terms": detected
        }

    return {
        "safe": True,
        "status": "Safe",
        "message": "No configured unsafe keywords detected.",
        "detected_terms": []
    }
