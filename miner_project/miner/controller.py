from multiprocessing import Process, Queue
from .worker import worker_main
from .config import WORKER_COUNT
from .utils import timestamp

def start_workers():
    out_q = Queue()
    workers = []

    for i in range(WORKER_COUNT):
        p = Process(target=worker_main, args=(i, out_q))
        p.start()
        workers.append(p)

    print(f"{timestamp()} Запущено {WORKER_COUNT} процессов")

    while True:
        result = out_q.get()
        proc_id, block, h = result
        print(f"{timestamp()} CPU {proc_id}: FOUND! block={block} hash={h}")
