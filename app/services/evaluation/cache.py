import json
import os
import hashlib

CACHE_FILE = "data/evaluation/cache.json"


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f, indent=2)


def hash_question(q: str):
    return hashlib.md5(q.encode()).hexdigest()