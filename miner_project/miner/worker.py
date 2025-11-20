from .hashing import sha256_block, check_hash
from .config import LOG_EVERY
from .utils import timestamp, rand_block

def worker_main(proc_id: int, out_q):
    counter = 0
    while True:
        block = rand_block()
        h = sha256_block(block)

        counter += 1
        if check_hash(h):
            out_q.put((proc_id, block.hex(), h.hex()))

        if counter % LOG_EVERY == 0:
            print(f"{timestamp()} [CPU {proc_id}] {counter} hashes")
