# Lines marked "llm" were written by Claude Code.
from blockchain.block_tools_generated import block_hash_bot  # llm
from blockchain.merkle import merkle_root  # llm
from blockchain.stake import choose_validator  # llm
from blockchain.transaction import transaction_id  # llm
from blockchain.utxo import apply_transaction, check_transaction  # llm
from signature.signature import verify  # llm


def check_total_llm(blocks_llm, utxo_llm):  # llm
    faucets_llm = sum(tx_llm["type"] == "faucet" for block_llm in blocks_llm for tx_llm in block_llm["transactions"])  # llm
    total_llm = sum(output_llm["amount"] for output_llm in utxo_llm.values())  # llm
    return total_llm == 50 + 100 * faucets_llm + 10 * (len(blocks_llm) - 1)  # llm


def check_chain(blocks):
    utxo = {}
    funded = set()

    for i, block in enumerate(blocks):
        if block["index"] != i:
            return f"Block {i}: invalid index"

        expected_prev = "0" * 64 if i == 0 else blocks[i - 1]["hash"]
        if block["prev_hash"] != expected_prev:
            return f"Block {i}: prev_hash mismatch"

        ids = [tx["id"] for tx in block["transactions"]]
        if block["merkle_root"] != merkle_root(ids):
            return f"Block {i}: merkle_root mismatch"

        if block["hash"] != block_hash_bot(block):
            return f"Block {i}: hash mismatch"

        if i > 0:
            if block["validator"] != choose_validator(block["prev_hash"], i, utxo):
                return f"Block {i}: wrong validator"

            if type(block["signature"]) is not int or not verify(block["hash"], block["signature"], (65537, int(block["validator"], 16))):  # llm
                return f"Block {i}: invalid signature"

        if i == 0:
            funded.add(block["transactions"][0]["outputs"][0]["address"])
        else:
            rewards = [tx for tx in block["transactions"] if tx["type"] == "reward"]
            expected = [{"address": block["validator"], "amount": 10, "locked": False}]
            if len(rewards) != 1 or rewards[0]["outputs"] != expected:
                return f"Block {i}: wrong reward"

        for tx in block["transactions"]:
            if tx["id"] != transaction_id(tx):
                return f"Block {i}: transaction id mismatch: {tx['id']}"

            if tx["type"] in ("transfer", "stake", "unstake"):
                error = check_transaction(tx, utxo, [])
                if error:
                    return f"Block {i}: {tx['id']}: {error}"

            if tx["type"] == "faucet":
                address = tx["outputs"][0]["address"]
                expected = [{"address": address, "amount": 100, "locked": False}]
                if tx["outputs"] != expected:
                    return f"Block {i}: wrong faucet"
                if address in funded:
                    return f"Block {i}: second faucet"
                funded.add(address)

            apply_transaction(tx, utxo)

        if not check_total_llm(blocks[:i + 1], utxo):  # llm
            return f"Block {i}: wrong total coins (llm)"  # llm

    return None
