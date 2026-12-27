from myhash.sha256 import sha256


def get_stakes(utxo):
    stakes = {}
    for output in utxo.values():
        if output["locked"]:
            address = output["address"]
            stakes[address] = stakes.get(address, 0) + output["amount"]
    return stakes


def choose_validator(prev_hash, number, utxo):
    stakes = get_stakes(utxo)
    total = sum(stakes.values())
    if total == 0:
        raise ValueError("no locked coins")

    seed = int(sha256(prev_hash + str(number)), 16)
    ticket = seed % total

    current = 0
    for address in sorted(stakes):
        current += stakes[address]
        if current > ticket:
            return address
