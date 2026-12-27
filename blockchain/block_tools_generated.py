# This whole module was written by Claude Code (Task 5 helpers).
from blockchain.transaction import new_transaction  # bot
from myhash.sha256 import sha256  # bot
from signature.signature import sign  # bot


def block_hash_bot(block_bot):  # bot
    names_bot = ["index", "timestamp", "prev_hash", "merkle_root", "validator"]  # bot
    return sha256("|".join(str(block_bot[name_bot]) for name_bot in names_bot))  # bot


def sign_block_bot(block_bot, private_key_bot):  # bot
    block_bot["signature"] = sign(block_bot["hash"], private_key_bot)  # bot
    return block_bot  # bot


def genesis_transaction_bot(address_bot):  # bot
    outputs_bot = [{"address": address_bot, "amount": 50, "locked": True}]  # bot
    return new_transaction("genesis", [], outputs_bot, "")  # bot
