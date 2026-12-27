def build_utxo(blocks):
    utxo = {}
    for block in blocks:
        for tx in block["transactions"]:
            apply_transaction(utxo, tx)
    return utxo


def add_block(data, wallet):
    last = data["blocks"][-1]
    number = last["index"] + 1

    utxo = build_utxo(data["blocks"])
    validator = choose_validator(last["hash"], number, utxo)

    private_key = None
    for account in wallet.values():
        if account["address"] == validator:
            private_key = account["private_key"]
            break
    if private_key is None:
        raise ValueError(f"Кезек мына валидаторда: {validator}, бірақ оның жеке кілті әмиянда жоқ")

    outputs = [{"address": validator, "amount": 10, "locked": False}]
    reward = new_transaction("reward", [], outputs, "")

    block = create_block(number, last["hash"], [reward] + data["waiting"], validator)
    sign_block_bot(block, private_key)

    data["blocks"].append(block)
    data["waiting"] = []
    return block
