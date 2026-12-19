import json
import os
from blockchain.block import create_genesis, create_block, block_hash

CHAIN_FILE = "chain.json"
REWARD = 50
DIFFICULTY = "00"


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


def mine(miner, path=CHAIN_FILE):
    data = load(path)
    records = [f"reward -> {miner}: {REWARD}"] + data["pending"]
    last = data["blocks"][-1]
    block = create_block(last["index"] + 1, last["hash"], records, miner)

    while not block["hash"].startswith(DIFFICULTY):
        block["nonce"] += 1
        block["hash"] = block_hash(block)

    data["blocks"].append(block)
    data["pending"] = []
    save(data, path)
    return block