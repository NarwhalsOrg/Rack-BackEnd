import re

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def validate_email(email: str) -> str:
    if not isinstance(email, str) or not EMAIL_REGEX.match(email.strip()):
        raise ValueError("Invalid email address")
    return email.strip().lower()


def validate_password(password: str) -> str:
    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must be at least 8 characters long")
    if not any(ch.isupper() for ch in password):
        raise ValueError("Password must contain at least one uppercase letter")
    if not any(ch.islower() for ch in password):
        raise ValueError("Password must contain at least one lowercase letter")
    if not any(ch.isdigit() for ch in password):
        raise ValueError("Password must contain at least one digit")
    return password