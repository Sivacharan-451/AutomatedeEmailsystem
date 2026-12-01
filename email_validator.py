
import re

def is_valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not isinstance(email, str):
        return False

    return bool(re.match(pattern, email.strip()))
