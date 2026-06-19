import time
from transaction_model import generate_transaction, serialize
from hmac_auth import generate_key, compute_mac, verify_mac
from ecdsa_sign import generate_keypair, sign, verify

RUNS = 1000

def benchmark(label, fn):
    start = time.perf_counter()
    for _ in range(RUNS):
        result = fn()
    elapsed_ms = (time.perf_counter() - start) / RUNS * 1000
    print(f"{label:<35} {elapsed_ms:.4f} ms (avg of {RUNS} runs)")
    return result

txn = generate_transaction("1234567890", "0987654321", 5_000_000, seq=1)
payload = serialize(txn)

print("HMAC-SHA256")
key = benchmark("Key generation", generate_key)
mac = benchmark("MAC computation", lambda: compute_mac(key, payload))
benchmark("MAC verification", lambda: verify_mac(key, payload, mac))

print()
print("ECDSA (P-256)")
priv, pub = benchmark("Key generation", generate_keypair)
sig = benchmark("Signing", lambda: sign(priv, payload))
benchmark("Verification", lambda: verify(pub, payload, sig))

print()
print(f"MAC size   : {len(mac) * 8} bits ({len(mac)} bytes)")
print(f"Sig size   : {len(sig) * 8} bits ({len(sig)} bytes)")