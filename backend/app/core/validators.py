import re


def validate_phone(phone: str) -> bool:
    return bool(re.fullmatch(r"\d{10,15}", phone))


def validate_postal_code(postal_code: str) -> bool:
    return bool(re.fullmatch(r"\d{6}", postal_code))