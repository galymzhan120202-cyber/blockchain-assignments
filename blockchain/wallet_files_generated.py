# This whole module was written by Claude Code (Task 3 helpers).
import json  # artificial
import os  # artificial


def load_wallet_artificial(path_artificial):  # artificial
    if not os.path.exists(path_artificial):  # artificial
        return {}  # artificial
    with open(path_artificial, encoding="utf-8") as file_artificial:  # artificial
        return json.load(file_artificial)  # artificial


def save_wallet_artificial(path_artificial, accounts_artificial):  # artificial
    with open(path_artificial, "w", encoding="utf-8") as file_artificial:  # artificial
        json.dump(accounts_artificial, file_artificial, indent=2, ensure_ascii=False)  # artificial


def short_address_artificial(address_artificial):  # artificial
    return address_artificial[:4] + "…" + address_artificial[-4:]  # artificial
