import re

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
)


def is_valid_email(email: str) -> bool:
    """Return True if email matches a basic valid email format."""
    if not isinstance(email, str):
        return False
    cleaned = email.strip()
    if not cleaned or ".." in cleaned or any(ch.isspace() for ch in cleaned):
        return False
    return bool(EMAIL_PATTERN.match(cleaned))


def is_valid_password(password: str) -> bool:
    """Return True if password is 8-64 chars with upper, lower, and digit."""
    if not isinstance(password, str):
        return False
    if not (8 <= len(password) <= 64):
        return False
    if any(ch.isspace() for ch in password):
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    return has_upper and has_lower and has_digit


def is_valid_age(age: int) -> bool:
    """Return True if age is an integer between 0 and 120 inclusive."""
    if isinstance(age, bool) or not isinstance(age, int):
        return False
    return 0 <= age <= 120