import json
import uuid
from datetime import datetime, timezone

def generate_transaction(sender: str, receiver: str, amount: float, 
                          currency: str = "IDR", seq: int = 1) -> dict:
    return {
        "txn_id": str(uuid.uuid4()),
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "currency": currency,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "seq": seq
    }

def serialize(txn: dict) -> bytes:
    return json.dumps(txn, sort_keys=True, separators=(',', ':')).encode('utf-8')