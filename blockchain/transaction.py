# The line marked "generated" was written by Claude Code.
import json
import time

from myhash.sha256 import sha256
from signature.signature import sign  # generated


def transaction_id(tx):
    data = {
        "type": tx["type"],
        "inputs": [{"tx_id": i["tx_id"], "index": i["index"]} for i in tx["inputs"]],
        "outputs": tx["outputs"],
        "note": tx["note"],
        "timestamp": tx["timestamp"],
    }
    return sha256(json.dumps(data, sort_keys=True))


def new_transaction(tx_type, inputs, outputs, note):
    tx = {
        "type": tx_type,
        "inputs": inputs,
        "outputs": outputs,
        "note": note,
        "timestamp": time.time(),
    }
    tx["id"] = transaction_id(tx)
    return tx


def faucet(address):
    outputs = [{"address": address, "amount": 100, "locked": False}]
    return new_transaction("faucet", [], outputs, "")


def sign_transaction(tx, private_key):
    signature = sign(tx["id"], private_key)
    for tx_input in tx["inputs"]:
        tx_input["signature"] = signature
    return tx


def transfer(sender, private_key, receiver, amount, utxo, note):
    if amount <= 0:
        raise ValueError("amount must be positive")

    inputs = []
    total = 0
    for key, output in utxo.items():
        if total >= amount:
            break
        if output["address"] == sender and not output["locked"]:
            tx_id, index = key.rsplit(":", 1)
            inputs.append({"tx_id": tx_id, "index": int(index)})
            total += output["amount"]

    if total < amount:
        raise ValueError("not enough coins")

    outputs = [{"address": receiver, "amount": amount, "locked": False}]
    if total > amount:
        outputs.append({"address": sender, "amount": total - amount, "locked": False})

    tx = new_transaction("transfer", inputs, outputs, note)
    return sign_transaction(tx, private_key)


def stake(sender, private_key, amount, utxo):
    if amount <= 0:
        raise ValueError("amount must be positive")

    inputs = []
    total = 0
    for key, output in utxo.items():
        if total >= amount:
            break
        if output["address"] == sender and not output["locked"]:
            tx_id, index = key.rsplit(":", 1)
            inputs.append({"tx_id": tx_id, "index": int(index)})
            total += output["amount"]

    if total < amount:
        raise ValueError("not enough coins")

    outputs = [{"address": sender, "amount": amount, "locked": True}]
    if total > amount:
        outputs.append({"address": sender, "amount": total - amount, "locked": False})

    tx = new_transaction("stake", inputs, outputs, "")
    return sign_transaction(tx, private_key)


def unstake(sender, private_key, utxo):
    inputs = []
    total = 0
    for key, output in utxo.items():
        if output["address"] == sender and output["locked"]:
            tx_id, index = key.rsplit(":", 1)
            inputs.append({"tx_id": tx_id, "index": int(index)})
            total += output["amount"]

    if not inputs:
        raise ValueError("no locked coins")

    outputs = [{"address": sender, "amount": total, "locked": False}]
    tx = new_transaction("unstake", inputs, outputs, "")
    return sign_transaction(tx, private_key)
