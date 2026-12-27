# Lines marked "llm" were written by Claude Code.
# Every attack loads its own copy of the chain; chain2.json is never changed.
from blockchain.block_tools_generated import block_hash_bot  # llm
from blockchain.pos_chain import add_block  # llm
from blockchain.pos_verify import check_chain  # llm
from blockchain.view_generated import va_load_chain  # llm
from blockchain.wallet_files_generated import load_wallet_artificial  # llm

# 1. Changed amount
copy_llm = va_load_chain("chain2.json")["blocks"]  # llm
copy_llm[2]["transactions"][1]["outputs"][0]["amount"] = 90  # llm
print("1. Changed amount:", check_chain(copy_llm))  # llm

# 2. Double spend: an old transfer is put into a new block
data_llm = va_load_chain("chain2.json")  # llm
data_llm["waiting"] = [next(tx_llm for block_llm in data_llm["blocks"] for tx_llm in block_llm["transactions"] if tx_llm["type"] == "transfer")]  # llm
add_block(data_llm, load_wallet_artificial("wallet.json"))  # llm
print("2. Double spend:", check_chain(data_llm["blocks"]))  # llm

# 3. Forged signature
forged = va_load_chain("chain2.json")["blocks"]
transfer_tx = next(tx for block in forged for tx in block["transactions"] if tx["type"] == "transfer")
transfer_tx["inputs"][0]["signature"] += 1
print("3. Forged signature:", check_chain(forged))

# 4. Wrong validator: the last block names another account
blocks_llm = va_load_chain("chain2.json")["blocks"]  # llm
blocks_llm[-1]["validator"] = next(account_llm["address"] for account_llm in load_wallet_artificial("wallet.json").values() if account_llm["address"] != blocks_llm[-1]["validator"])  # llm
blocks_llm[-1]["hash"] = block_hash_bot(blocks_llm[-1])  # llm
print("4. Wrong validator:", check_chain(blocks_llm))  # llm
"blocks"]  # llm
blocks_llm[-1]["validator"] = next(account_llm["address"] for account_llm in load_wallet_artificial("wallet.json").values() if account_llm["address"] != blocks_llm[-1]["validator"])  # llm
blocks_llm[-1]["hash"] = block_hash_bot(blocks_llm[-1])  # llm
print("4. Wrong validator:", check_chain(blocks_llm))  # llm
