import os
import time

def timestamp():
    return time.strftime("[%H:%M:%S]")

def rand_block():
    return os.urandom(64)
