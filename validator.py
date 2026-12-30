def is_valid_username(username: str) -> bool:
    if not isinstance(username, str):
        return False
    cleaned = username.strip()
    return 3 <= len(cleaned) <= 20 and cleaned.isalnum()
