# Lines marked "assistant" were written by Claude Code.
from blockchain.pos_block import create_genesis  # assistant
from blockchain.pos_chain import add_block, build_utxo  # assistant
from blockchain.pos_verify import check_chain  # assistant
from blockchain.transaction import faucet, stake, transfer, unstake  # assistant
from blockchain.utxo import check_transaction  # assistant
from blockchain.view_generated import va_load_chain, va_save_chain, va_show_account  # assistant
from blockchain.view_generated import va_show_accounts, va_show_block, va_show_transaction  # assistant
from blockchain.view_generated import va_show_proof, va_show_waiting  # assistant
from blockchain.wallet import create_account  # assistant
from blockchain.wallet_files_generated import load_wallet_artificial  # assistant

CHAIN = "chain2.json"
WALLET = "wallet.json"
NOTE = "machine-made"

MENU = """
1. Create account
2. Send coins
3. Stake
4. Unstake
5. Create block
6. Verify blockchain
7. Show all accounts
8. Show account history
9. Show block
10. Find transaction
0. Exit
"""
MENU = MENU.replace("0. Exit", "11. Show waiting transactions\n12. Check a Merkle proof\n0. Exit")  # assistant


def start():
    if va_load_chain(CHAIN) is None:
        address = create_account("Victor", WALLET)
        data = {"blocks": [create_genesis(address)], "waiting": []}
        va_save_chain(data, CHAIN)


def ask_account(prompt, wallet):
    name = input(prompt).strip()
    if name not in wallet:
        raise ValueError(f"Account not found: {name}")
    return wallet[name]


def ask_amount():
    text = input("Amount: ").strip()
    if not text.isdecimal() or int(text) == 0:
        raise ValueError("Amount must be a positive whole number")
    return int(text)


def add_waiting(tx, data, utxo):
    error = check_transaction(tx, utxo, data["waiting"])
    if error:
        print(f"Rejected: {error}")
        return
    data["waiting"].append(tx)
    va_save_chain(data, CHAIN)
    print(f"Transaction added: {tx['id']}")


def open_account(data, wallet):
    name = input("Name: ").strip()
    if not name or name in wallet:
        raise ValueError("Name is empty or already taken")
    address = create_account(name, WALLET)
    data["waiting"].append(faucet(address))
    va_save_chain(data, CHAIN)
    print(f"Account created: {address}")


def send_coins(data, wallet):
    sender = ask_account("From: ", wallet)
    recipient = ask_account("To: ", wallet)
    amount = ask_amount()
    utxo = build_utxo(data["blocks"])
    tx = transfer(sender["address"], sender["private_key"], recipient["address"], amount, utxo, NOTE)  # assistant
    add_waiting(tx, data, utxo)


def stake_coins(data, wallet):
    account = ask_account("Account: ", wallet)
    amount = ask_amount()
    utxo = build_utxo(data["blocks"])
    add_waiting(stake(account["address"], account["private_key"], amount, utxo), data, utxo)  # assistant


def unstake_coins(data, wallet):
    account = ask_account("Account: ", wallet)
    utxo = build_utxo(data["blocks"])
    add_waiting(unstake(account["address"], account["private_key"], utxo), data, utxo)  # assistant


def make_block(data, wallet):
    block = add_block(data, wallet)
    va_save_chain(data, CHAIN)
    print(f"Block {block['index']} created")


def verify_chain(data, wallet):
    error = check_chain(data["blocks"])
    print(error if error else "Blockchain is valid.")


def show_account(data, wallet):
    account = ask_account("Account: ", wallet)
    va_show_account(account["address"], data, wallet)


def show_block(data, wallet):
    text = input("Block number: ").strip()
    if not text.isdecimal() or int(text) >= len(data["blocks"]):
        raise ValueError("Block not found")
    va_show_block(data["blocks"][int(text)], wallet)


def find_transaction(data, wallet):
    va_show_transaction(input("Transaction id: ").strip(), data, wallet)


ACTIONS = {
    "1": open_account,
    "2": send_coins,
    "3": stake_coins,
    "4": unstake_coins,
    "5": make_block,
    "6": verify_chain,
    "7": va_show_accounts,
    "8": show_account,
    "9": show_block,
    "10": find_transaction,
    "11": va_show_waiting,  # assistant
    "12": va_show_proof,  # assistant
}


def main():
    start()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice not in ACTIONS:
            print("Unknown option")
            continue

        data = va_load_chain(CHAIN)
        wallet = load_wallet_artificial(WALLET)
        try:
            ACTIONS[choice](data, wallet)
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
