from myhash.sha256 import sha256
from blockchain.merkle import merkle_root
from datetime import datetime

GENESIS_MESSAGE = "Genesis: Blockchain Technologies 1, AITU"


def header_string(block):
    return f"{block['index']}|{block['timestamp']}|{block['prev_hash']}|{block['merkle_root']}|{block['miner']}|{block['nonce']}"


def block_hash(block):
    return sha256(header_string(block))


def create_block(index, prev_hash, records, miner, nonce=0):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    records = list(records)
    block = {
        "index": index,
        "timestamp": timestamp,
        "prev_hash": prev_hash,
        "merkle_root": merkle_root(records),
        "miner": miner,
        "nonce": nonce,
        "records": records,
    }

    block["hash"] = block_hash(block)
    return block


def create_genesis():
    return create_block(0, "0" * 64, [GENESIS_MESSAGE], "genesis")