def check_chain(blocks):
    utxo = {}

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

            if not verify(block["validator"], block["hash"], block["signature"]):
                return f"Block {i}: invalid signature"

        for tx in block["transactions"]:
            if tx["id"] != transaction_id(tx):
                return f"Block {i}: transaction id mismatch: {tx['id']}"

            if tx["type"] in ("transfer", "stake", "unstake"):
                error = check_transaction(tx, utxo, [])
                if error:
                    return f"Block {i}: {tx['id']}: {error}"

            apply_transaction(tx, utxo)

    return None
