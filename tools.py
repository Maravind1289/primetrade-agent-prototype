import re

def password_strength_tool(password: str) -> dict:
    """
    Tool Wrapper:
    Checks password strength with validation.
    """

    if not password or len(password) < 6:
        return {"status": "fail", "message": "Password too short"}

    score = 0

    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[@$!%*?&]", password):
        score += 1

    if score == 1:
        strength = "Medium"
    elif score == 2:
        strength = "Strong"
    elif score == 3:
        strength = "Very Strong"
    else:
        strength = "Weak"

    return {
        "status": "success",
        "strength": strength,
        "length": len(password)
    }
