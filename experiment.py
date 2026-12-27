victor = create_account("Victor", WALLET)
alice = create_account("Alice", WALLET)
bob = create_account("Bob", WALLET)
wallet = load_wallet_artificial(WALLET)
data = {"blocks": [create_genesis(victor)], "waiting": [faucet(alice), faucet(bob)]}
add_block(data, wallet)
