
"""A password strength assessment utility."""

import re
import argparse


def check_password(password):
    """Assess password strength without storing the password."""

    checks = {
        "length": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "digits": bool(re.search(r"\d", password)),
        "symbols": bool(re.search(r"[^a-zA-Z0-9]", password)),
    }

    score = sum(checks.values())

    if len(password) < 8:
        strength = "Very Weak"
    elif score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Moderate"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    suggestions = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")
    if not checks["uppercase"]:
        suggestions.append("Include uppercase letters.")
    if not checks["lowercase"]:
        suggestions.append("Include lowercase letters.")
    if not checks["digits"]:
        suggestions.append("Include numbers.")
    if not checks["symbols"]:
        suggestions.append("Include special characters.")

    return {
        "strength": strength,
        "score": score,
        "checks": checks,
        "suggestions": suggestions,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Assess password strength."
    )
    parser.add_argument("password", help="Password to assess")
    args = parser.parse_args()

    result = check_password(args.password)

    print(f"Strength: {result['strength']}")
    print(f"Score: {result['score']}/5")

    for suggestion in result["suggestions"]:
        print(f"- {suggestion}")


if __name__ == "__main__":
    main()
