import fastsha256

TARGET_INT = int(
    "00000FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF",
    16
)

def sha256_block(data: bytes) -> bytes:
    return fastsha256.sha256(data)

def check_hash(h: bytes) -> bool:
    return int.from_bytes(h, "big") < TARGET_INT
