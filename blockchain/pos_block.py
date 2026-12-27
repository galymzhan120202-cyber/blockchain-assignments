# Lines marked "bot" were written by Claude Code.
from datetime import datetime

from blockchain.block_tools_generated import block_hash_bot, genesis_transaction_bot  # bot
from blockchain.merkle import merkle_root  # bot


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
