# Lines marked "generated" were written by Claude Code.
from blockchain.transaction import transaction_id  # generated
from signature.signature import verify  # generated


def apply_transaction(tx, utxo):
    for tx_input in tx["inputs"]:
        del utxo[f"{tx_input['tx_id']}:{tx_input['index']}"]
    for index, output in enumerate(tx["outputs"]):
        utxo[f"{tx['id']}:{index}"] = output


def check_transaction(tx, utxo, waiting):
    if tx["type"] not in ("transfer", "stake", "unstake"):
        return "unknown transaction type"

    for output in tx["outputs"]:
        if type(output["amount"]) is not int or output["amount"] <= 0:
            return "amount must be a positive integer"

    gen_locked = [output["locked"] for output in tx["outputs"]]  # generated
    if tx["type"] == "stake" and not any(gen_locked):  # generated
        return "stake must have a locked output"  # generated
    if tx["type"] != "stake" and any(gen_locked):  # generated
        return "only a stake can lock coins"  # generated

    if transaction_id(tx) != tx["id"]:
        return "wrong transaction id"

    if not tx["inputs"]:
        return "transaction has no inputs"

    waiting_keys = set()
    for other in waiting:
        for tx_input in other["inputs"]:
            waiting_keys.add(f"{tx_input['tx_id']}:{tx_input['index']}")

    used = set()
    owner = None
    input_sum = 0
    for tx_input in tx["inputs"]:
        key = f"{tx_input['tx_id']}:{tx_input['index']}"
        if key in used:
            return "input is used twice in this transaction"
        if key in waiting_keys:
            return "input is already used by a waiting transaction"
        used.add(key)

        if key not in utxo:
            return "input is already spent or does not exist"
        spent = utxo[key]

        if owner is None:
            owner = spent["address"]
        if spent["address"] != owner:
            return "inputs belong to different owners"

        signature = tx_input.get("signature")
        public_key = (65537, int(spent["address"], 16))
        if type(signature) is not int or not verify(tx["id"], signature, public_key):
            return "wrong signature"

        if tx["type"] in ("transfer", "stake") and spent["locked"]:
            return "input is locked"
        if tx["type"] == "unstake" and not spent["locked"]:  # generated
            return "unstake input is not locked"  # generated

        input_sum += spent["amount"]

    output_sum = sum(output["amount"] for output in tx["outputs"])
    if input_sum != output_sum:
        return "input and output sums are not equal"

    if tx["type"] == "unstake":
        locked = 0
        for key, output in utxo.items():
            if output["locked"] and key not in used and key not in waiting_keys:  # generated
                locked += output["amount"]
        for output in tx["outputs"]:
            if output["locked"]:
                locked += output["amount"]
        if locked == 0:
            return "no locked coins would remain in the system"

    return None
