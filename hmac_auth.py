import hmac
import hashlib
import os

def generate_key() -> bytes:
    return os.urandom(32)  # 256-bit shared secret

def compute_mac(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

def verify_mac(key: bytes, payload: bytes, received_mac: bytes) -> bool:
    expected = compute_mac(key, payload)
    return hmac.compare_digest(expected, received_mac)  