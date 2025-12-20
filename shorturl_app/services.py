import hashlib

def generate_short_id(url: str) -> str:
    return hashlib.md5(url.encode()).hexdigest()[:8]
