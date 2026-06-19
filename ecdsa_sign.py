from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

def generate_keypair():
    priv_key = ec.generate_private_key(ec.SECP256R1())
    public_key = priv_key.public_key()
    return priv_key, public_key

def sign(priv_key, payload: bytes) -> bytes:
    return priv_key.sign(payload, ec.ECDSA(hashes.SHA256()))

def verify(public_key, payload: bytes, signature: bytes) -> bool:
    try:
        public_key.verify(signature, payload, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False