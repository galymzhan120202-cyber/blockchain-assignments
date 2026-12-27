# Lines marked "artificial" were written by Claude Code.
from asymmetric.rsa import generate_keys
from blockchain.wallet_files_generated import load_wallet_artificial, save_wallet_artificial  # artificial


def create_account(name, path):
    wallet = load_wallet_artificial(path)  # artificial
    if name in wallet:
        raise ValueError(f"Account '{name}' already exists")
    public_key, private_key = generate_keys()
    e, n = public_key
    d, n = private_key
    address = format(n, "x")
    wallet[name] = {"address": address, "private_key": [d, n]}
    save_wallet_artificial(path, wallet)  # artificial
    return address


def balance(address, utxo):
    available = 0
    locked = 0
    for output in utxo.values():
        if output["address"] == address:
            if output["locked"]:
                locked += output["amount"]
            else:
                available += output["amount"]
    return available, locked
