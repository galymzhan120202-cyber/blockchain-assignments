import json
import os
from blockchain.block import create_genesis, create_block, block_hash
from blockchain.merkle import merkle_root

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


def verify(path=CHAIN_FILE):
    blocks = load(path)["blocks"]

    for i, block in enumerate(blocks):
        # 1а. Блок нөмірі
        if block["index"] != i:
            return f"Block {i}: wrong index"

        # 1ә. Алдыңғы блоктың хеші
        if i > 0 and block["prev_hash"] != blocks[i - 1]["hash"]:
            return f"Block {i}: wrong previous hash"

        # 2. Merkle root
        if merkle_root(block["records"]) != block["merkle_root"]:
            return f"Block {i}: wrong Merkle root"

        # 3. Блок хеші
        if block_hash(block) != block["hash"]:
            return f"Block {i}: wrong block hash"

        # 4. Proof of Work
        if i > 0 and not block["hash"].startswith(DIFFICULTY):
            return f"Block {i}: hash does not start with {DIFFICULTY}"

    return "Blockchain is valid"