
#!/usr/bin/env python3
"""Generate cryptographically secure passwords."""

import argparse
import secrets
import string


def generate_password(length=16, use_upper=True,
                      use_lower=True, use_digits=True,
                      use_symbols=True):
    """Generate a secure random password."""

    if length < 1:
        raise ValueError("Password length must be positive.")

    groups = []

    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{}?")

    if not groups:
        raise ValueError("Select at least one character type.")

    if length < len(groups):
        raise ValueError("Length must allow every selected character type.")

    password = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)

    password.extend(
        secrets.choice(alphabet)
        for _ in range(length - len(password))
    )

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a cryptographically secure password."
    )
    parser.add_argument("-l", "--length", type=int, default=16)
    parser.add_argument("--no-upper", action="store_true")
    parser.add_argument("--no-lower", action="store_true")
    parser.add_argument("--no-digits", action="store_true")
    parser.add_argument("--no-symbols", action="store_true")

    args = parser.parse_args()

    try:
        password = generate_password(
            args.length,
            not args.no_upper,
            not args.no_lower,
            not args.no_digits,
            not args.no_symbols,
        )
        print(password)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
