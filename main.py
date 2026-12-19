from blockchain.chain import add_record, get_pending, get_blocks, mine, verify, CHAIN_FILE
from blockchain.merkle import merkle_proof, verify_proof_synthetic

AUTHOR = "Galymzhan"


def print_menu(miner):
    blocks = get_blocks()
    print()
    print(f"=== My Blockchain ===   author: {AUTHOR}   interface: automatic")
    print(f"Miner: {miner}           file: {CHAIN_FILE}       blocks: {len(blocks)}")
    print("1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")


def show_pending():
    pending = get_pending()
    if not pending:
        print("No waiting records")
        return
    for i, r in enumerate(pending, 1):
        print(f"{i}. {r}")


def do_mine(miner):
    block = mine(miner)
    print(f"Block number: {block['index']}")
    print(f"Records: {len(block['records'])}")
    print(f"Merkle root: {block['merkle_root']}")
    print(f"Nonce found: {block['nonce']}")
    print(f"Block hash: {block['hash']}")


def show_blocks():
    for block in get_blocks():
        print("-" * 60)
        print(f"Block {block['index']}")
        print(f"Time: {block['timestamp']}")
        print(f"Miner: {block['miner']}")
        print(f"Nonce: {block['nonce']}")
        print(f"Prev hash: {block['prev_hash']}")
        print(f"Merkle root: {block['merkle_root']}")
        print(f"Hash: {block['hash']}")
        print("Records:")
        for r in block["records"]:
            print(f" - {r}")
    print("-" * 60)


def check_proof():
    try:
        b = int(input("Block number: "))
        r = int(input("Record number: "))
        if b < 0 or r < 0:
            raise IndexError
        blocks = get_blocks()
        block = blocks[b]
        record = block["records"][r]
        proof = merkle_proof(block["records"], r)
        ok = verify_proof_synthetic(record, proof, block["merkle_root"])
    except (ValueError, IndexError):
        print("Wrong block or record number")
        return

    print(f"Record: {record}")
    print(f"Merkle root: {block['merkle_root']}")
    print("Proof steps:")
    if not proof:
        print("  (only one record, its hash is the root)")
    for i, (sibling, side) in enumerate(proof, 1):
        print(f"  {i}. neighbour on the {side}: {sibling}")
    if ok:
        print("Record belongs to block")
    else:
        print("Proof failed")


def main():
    miner = input("Miner name: ").strip()
    if not miner:
        miner = "Miner1"

    while True:
        print_menu(miner)
        choice = input("> ").strip()

        if choice == "1":
            text = input("Record: ").strip()
            if text:
                add_record(text)
                print("Record added")
            else:
                print("Record cannot be empty")
        elif choice == "2":
            show_pending()
        elif choice == "3":
            do_mine(miner)
        elif choice == "4":
            print(verify())
        elif choice == "5":
            show_blocks()
        elif choice == "6":
            check_proof()
        elif choice == "0":
            break
        else:
            print("Unknown command")


if __name__ == "__main__":
    main()