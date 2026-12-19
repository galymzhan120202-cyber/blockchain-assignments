import json
import os
from blockchain.block import create_genesis

CHAIN_FILE = "chain.json"


def save(data, path=CHAIN_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load(path=CHAIN_FILE):
    if not os.path.exists(path):
        data = {"blocks": [create_genesis()], "pending": []}
        save(data, path)
        return data
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def add_record(text, path=CHAIN_FILE):
    data = load(path)
    data["pending"].append(text)
    save(data, path)


def get_pending(path=CHAIN_FILE):
    return load(path)["pending"]


def get_blocks(path=CHAIN_FILE):
    return load(path)["blocks"]