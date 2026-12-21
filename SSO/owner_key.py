"""SSO — single sign-on, owner lock. Minty Moe answers to one man.
The key is a phrase only the owner sets; stored as a hash, never in plain text."""
import hashlib
def key_hash(phrase: str) -> str:
    return hashlib.sha256(("AARPOTECH::" + phrase).encode()).hexdigest()
