from datetime import datetime


def create_block(index, prev_hash, transactions, validator):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ids = [tx["id"] for tx in transactions]

    block = {
        "index": index,
        "timestamp": timestamp,
        "prev_hash": prev_hash,
        "merkle_root": merkle_root(ids),
        "validator": validator,
        "transactions": transactions,
        "signature": None,
    }

    block["hash"] = block_hash_bot(block)
    return block


def create_genesis(address):
    return create_block(0, "0" * 64, [genesis_transaction_bot(address)], "genesis")
