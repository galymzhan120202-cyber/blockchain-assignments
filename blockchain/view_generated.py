# This whole module was written by Claude Code (Task 7: chain file and display).
import json  # assistant
import os  # assistant

from blockchain.merkle import merkle_proof, verify_proof_synthetic  # assistant
from blockchain.pos_chain import build_utxo  # assistant
from blockchain.wallet import balance  # assistant


def va_load_chain(va_path):  # assistant
    if not os.path.exists(va_path):  # assistant
        return None  # assistant
    with open(va_path, encoding="utf-8") as va_file:  # assistant
        return json.load(va_file)  # assistant


def va_save_chain(va_data, va_path):  # assistant
    with open(va_path, "w", encoding="utf-8") as va_file:  # assistant
        json.dump(va_data, va_file, indent=2, ensure_ascii=False)  # assistant


def va_name(va_address, va_wallet):  # assistant
    va_short = va_address[:4] + "…" + va_address[-4:]  # assistant
    for va_account, va_keys in va_wallet.items():  # assistant
        if va_keys["address"] == va_address:  # assistant
            return f"{va_account} ({va_short})"  # assistant
    return va_address if va_address == "genesis" else va_short  # assistant


def va_outputs(va_data):  # assistant
    va_all = [va_tx for va_block in va_data["blocks"] for va_tx in va_block["transactions"]] + va_data["waiting"]  # assistant
    return {f"{va_tx['id']}:{va_i}": va_out for va_tx in va_all for va_i, va_out in enumerate(va_tx["outputs"])}  # assistant


def va_end():  # assistant
    print()  # assistant
    print("View: virtual assistant")  # assistant


def va_show_block(va_block, va_wallet):  # assistant
    print(f"Block:       {va_block['index']}")  # assistant
    print(f"Time:        {va_block['timestamp']}")  # assistant
    print(f"Hash:        {va_block['hash']}")  # assistant
    print(f"Prev hash:   {va_block['prev_hash']}")  # assistant
    print(f"Merkle root: {va_block['merkle_root']}")  # assistant
    print(f"Validator:   {va_name(va_block['validator'], va_wallet)}")  # assistant
    print("Transactions:")  # assistant
    for va_tx in va_block["transactions"]:  # assistant
        print(f"  {va_tx['type']:9} {va_tx['id']}")  # assistant
        for va_out in va_tx["outputs"]:  # assistant
            print(f"      {va_out['amount']} -> {va_name(va_out['address'], va_wallet)}{' locked' if va_out['locked'] else ''}")  # assistant
    va_end()  # assistant


def va_show_transaction(va_id, va_data, va_wallet):  # assistant
    va_places = [(va_block["index"], va_tx) for va_block in va_data["blocks"] for va_tx in va_block["transactions"]]  # assistant
    va_places += [("-", va_tx) for va_tx in va_data["waiting"]]  # assistant
    va_found = [va_place for va_place in va_places if va_place[1]["id"] == va_id]  # assistant
    if not va_found:  # assistant
        print("Transaction not found")  # assistant
    for va_number, va_tx in va_found[:1]:  # assistant
        print(f"Transaction: {va_id}")  # assistant
        print(f"Type:        {va_tx['type']}")  # assistant
        print(f"Note:        {va_tx['note']}")  # assistant
        print(f"Block:       {va_number}")  # assistant
        print(f"Status:      {'waiting' if va_number == '-' else 'confirmed'}")  # assistant
        print("Inputs:" if va_tx["inputs"] else "Inputs:      none")  # assistant
        for va_in in va_tx["inputs"]:  # assistant
            va_old = va_outputs(va_data)[f"{va_in['tx_id']}:{va_in['index']}"]  # assistant
            print(f"  {va_old['amount']} from {va_name(va_old['address'], va_wallet)}, output {va_in['index']} of {va_in['tx_id']}")  # assistant
        print("Outputs:")  # assistant
        for va_out in va_tx["outputs"]:  # assistant
            print(f"  {va_out['amount']} -> {va_name(va_out['address'], va_wallet)}{' locked' if va_out['locked'] else ''}")  # assistant
    va_end()  # assistant


def va_show_accounts(va_data, va_wallet):  # assistant
    va_utxo = build_utxo(va_data["blocks"])  # assistant
    print(f"{'Account':28}{'Available':>10}{'Locked':>8}")  # assistant
    for va_address in dict.fromkeys(va_out["address"] for va_out in va_outputs(va_data).values()):  # assistant
        va_available, va_locked = balance(va_address, va_utxo)  # assistant
        print(f"{va_name(va_address, va_wallet):28}{va_available:>10}{va_locked:>8}")  # assistant
    va_end()  # assistant


def va_show_account(va_address, va_data, va_wallet):  # assistant
    va_available, va_locked = balance(va_address, build_utxo(va_data["blocks"]))  # assistant
    print(f"Account: {va_name(va_address, va_wallet)}   Available: {va_available}   Locked: {va_locked}")  # assistant
    print()  # assistant
    print(f"{'Block':7}{'Type':10}{'From / To':28}{'Amount':>8}{'Locked':>8}")  # assistant
    va_old = va_outputs(va_data)  # assistant
    va_rows = [(va_block["index"], va_tx) for va_block in va_data["blocks"] for va_tx in va_block["transactions"]]  # assistant
    for va_number, va_tx in va_rows + [("wait", va_tx) for va_tx in va_data["waiting"]]:  # assistant
        va_spent = [va_old[f"{va_in['tx_id']}:{va_in['index']}"] for va_in in va_tx["inputs"]]  # assistant
        va_moves = [(va_out, 1) for va_out in va_tx["outputs"]] + [(va_out, -1) for va_out in va_spent]  # assistant
        va_mine = [(va_out["locked"], va_sign * va_out["amount"]) for va_out, va_sign in va_moves if va_out["address"] == va_address]  # assistant
        if va_mine:  # assistant
            va_free = sum(va_amount for va_is_locked, va_amount in va_mine if not va_is_locked)  # assistant
            va_lock = sum(va_amount for va_is_locked, va_amount in va_mine if va_is_locked)  # assistant
            va_other = "-"  # assistant
            if va_tx["type"] == "transfer" and va_spent[0]["address"] == va_address:  # assistant
                va_other = "to " + va_name(va_tx["outputs"][0]["address"], va_wallet)  # assistant
            elif va_tx["type"] == "transfer":  # assistant
                va_other = "from " + va_name(va_spent[0]["address"], va_wallet)  # assistant
            print(f"{va_number!s:7}{va_tx['type']:10}{va_other:28}{va_free:>+8}{va_lock:>+8}")  # assistant
    va_end()  # assistant


def va_show_waiting(va_data, va_wallet):  # assistant
    print(f"Waiting transactions: {len(va_data['waiting'])}")  # assistant
    for va_tx in va_data["waiting"]:  # assistant
        print(f"  {va_tx['type']:9} {va_tx['id']}")  # assistant
        for va_out in va_tx["outputs"]:  # assistant
            print(f"      {va_out['amount']} -> {va_name(va_out['address'], va_wallet)}{' locked' if va_out['locked'] else ''}")  # assistant
    va_end()  # assistant


def va_show_proof(va_data, va_wallet):  # assistant
    va_id = input("Transaction id: ").strip()  # assistant
    for va_block in va_data["blocks"]:  # assistant
        va_ids = [va_tx["id"] for va_tx in va_block["transactions"]]  # assistant
        if va_id in va_ids:  # assistant
            va_proof = merkle_proof(va_ids, va_ids.index(va_id))  # assistant
            print(f"Block:       {va_block['index']}")  # assistant
            print(f"Merkle root: {va_block['merkle_root']}")  # assistant
            for va_sibling, va_side in va_proof:  # assistant
                print(f"  neighbour on the {va_side}: {va_sibling}")  # assistant
            va_ok = verify_proof_synthetic(va_id, va_proof, va_block["merkle_root"])  # assistant
            print("The transaction belongs to the block" if va_ok else "Proof failed")  # assistant
            break  # assistant
    else:  # assistant
        print("The transaction is not in a block")  # assistant
    va_end()  # assistant
