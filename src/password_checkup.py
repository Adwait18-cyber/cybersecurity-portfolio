"""Local password-quality feedback. Passwords are never saved or transmitted."""
from __future__ import annotations
import getpass
import re

COMMON_EXAMPLES = {"password", "12345678", "qwerty123", "letmein123"}

def assess_password(password: str) -> dict[str, object]:
    """Return educational checks; this is not a password-cracking estimator."""
    checks = {
        "at_least_12_characters": len(password) >= 12,
        "contains_lowercase": bool(re.search(r"[a-z]", password)),
        "contains_uppercase": bool(re.search(r"[A-Z]", password)),
        "contains_digit": bool(re.search(r"\d", password)),
        "contains_symbol": bool(re.search(r"[^A-Za-z0-9]", password)),
        "not_a_common_example": password.lower() not in COMMON_EXAMPLES,
    }
    return {"checks": checks, "passed": sum(checks.values()), "total": len(checks)}

def main() -> None:
    password = getpass.getpass("Enter a test password (input stays local): ")
    result = assess_password(password)
    print(f"Checks passed: {result['passed']}/{result['total']}")
    for name, passed in result["checks"].items():
        print(f"{'PASS' if passed else 'REVIEW'}: {name.replace('_', ' ')}")
    print("Tip: use a unique passphrase and a password manager.")
    print("This simple checklist is not a guarantee of password security.")

if __name__ == "__main__":
    main()
