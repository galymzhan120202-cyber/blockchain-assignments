# Lines marked "bot" were written by Claude Code.
import os  # bot
from blockchain.wallet import create_account  # bot
from blockchain.wallet_files_generated import load_wallet_artificial  # bot
from blockchain.pos_block import create_genesis  # bot
from blockchain.pos_chain import add_block, build_utxo  # bot
from blockchain.pos_verify import check_chain  # bot
from blockchain.stake import get_stakes  # bot
from blockchain.transaction import faucet, stake  # bot

WALLET = "wallet_experiment.json"  # bot

if os.path.exists(WALLET):  # bot
    os.remove(WALLET)  # bot

victor = create_account("Victor", WALLET)
alice = create_account("Alice", WALLET)
bob = create_account("Bob", WALLET)

wallet = load_wallet_artificial(WALLET)
data = {"blocks": [create_genesis(victor)], "waiting": [faucet(alice), faucet(bob)]}
add_block(data, wallet)

utxo = build_utxo(data["blocks"])  # bot
data["waiting"].append(stake(alice, wallet["Alice"]["private_key"], 30, utxo))  # bot
data["waiting"].append(stake(bob, wallet["Bob"]["private_key"], 20, utxo))  # bot
add_block(data, wallet)  # bot

counts = {victor: 0, alice: 0, bob: 0}  # bot
for _ in range(100):  # bot
    block = add_block(data, wallet)  # bot
    counts[block["validator"]] += 1  # bot

stakes = get_stakes(build_utxo(data["blocks"]))  # bot
for name, address in (("Victor", victor), ("Alice", alice), ("Bob", bob)):  # bot
    print(f"{name:8} stake {stakes[address]}%   blocks {counts[address]}%")  # bot
print(check_chain(data["blocks"]) or "Blockchain is valid")  # bot
