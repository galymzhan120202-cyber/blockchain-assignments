# Blockchain Technologies 1 — Assignment 1: Report draft

## Contribution statement

Author: Nygmat Galymzhan, Astana IT University

I wrote Task 1 (SHA-256) and Task 2 (Merkle tree: `merkle_root`, `merkle_proof` and the tests) myself; in these tasks Claude wrote only the lines marked `[AI]` in `tests/test_sha256.py` and the function `verify_proof_synthetic` marked `synthetic`. The code for Tasks 3–6 (`blockchain/block.py`, `blockchain/chain.py`, `main.py`, `tests/test_chain.py`) was written by Claude; I studied it, understood it and committed it. I wrote the explanations in this report myself; for Task 1 I used Claude's earlier explanation as a base and shortened it. All requests to Claude are listed in `PROMPTS.md`.

## Repository

- Repository: https://github.com/galymzhan120202-cyber/blockchain-assignments
- Branch: `assignment-1`
- Last commit (full hash): `84075c4c786bcf5b480fc11d0e442041a8ee7681`

### git log --oneline

```
84075c4 PROMPTS.md: list of AI requests
d3684e3 README: how to run, structure, AI use, limits
1ea513c Add demo screenshots
249fb76 Console client: handmade menu
6c4cf96 Tests for verify
ccca2c3 Verify: index, prev hash, Merkle root, block hash, Proof of Work
7ee64e6 Mining: Proof of Work with nonce search, tests
5d2914d Tests for blocks and chain file
3ade500 Chain: shared chain.json, load/save, pending records
8e378b7 Block: store a copy of records
a6c6f70 Block: header, block hash, genesis
0e86bfb Tests for Merkle tree
b8892e7 Merkle tree: merkle_root and merkle_proof
5080f66 synthetic tree: verify_proof_synthetic, 8 lines (Claude)
bf1efb7 Own tests for SHA-256: 56 chars, bytes, avalanche
c145a81 SHA-256: accept bytes, add bit_difference, remove demo block
aed99d0 SHA-256: accept bytes, avalanche effect, own tests
f7cd3e8 [AI] tests for the hash: empty string and abc, 15 lines
1971a3a Fill .gitignore
162ae1c Project structure: myhash and blockchain packages
70af3c4 Add PROMPTS.md and report folder
59d2bd2 Fix typo in project description
9dc20ce Initial commit
```

## Tasks table

| Task | File(s) | Who did it | Commits |
|---|---|---|---|
| 1. SHA-256 | `myhash/sha256.py`, `tests/test_sha256.py` | Me; Claude wrote two tests in `tests/test_sha256.py` (empty string, "abc") and the test class lines, marked `[AI]` | aed99d0, c145a81, bf1efb7; [AI] f7cd3e8 |
| 2. Merkle tree | `blockchain/merkle.py`, `tests/test_merkle.py` | Me (`merkle_root`, `merkle_proof`, tests); Claude wrote `verify_proof_synthetic` (8 lines, marked `synthetic`) | b8892e7, 0e86bfb; synthetic 5080f66 |
| 3. Blocks and shared file | `blockchain/block.py`, `blockchain/chain.py`, `tests/test_chain.py` | Code written by Claude; I studied it, understood it and committed it | a6c6f70, 8e378b7, 3ade500, 5d2914d |
| 4. Mining (Proof of Work) | `blockchain/chain.py` (`mine`) | Code written by Claude; I studied it, understood it and committed it | 7ee64e6 |
| 5. Verify | `blockchain/chain.py` (`verify`) | Code written by Claude; I studied it, understood it and committed it | ccca2c3, 6c4cf96 |
| 6. Console client | `main.py` | Code written by Claude; I studied it, understood it and committed it | 249fb76 |

## Screenshots

1. Miner1 mines block 1 — `screenshots/01 Miner1 mine block 1.png`
2. Miner2 sees the block, Verify is valid — `screenshots/02 Miner2 sees block and verify valid.png`
3. Miner2 mines block 2 — `screenshots/03 Miner2 mine block 2.png`
4. Show blocks — `screenshots/04 Show blocks.png`
5. Merkle proof — `screenshots/05 Merkle proof.png`
6. Block 0 (genesis) — `screenshots/06 Block 0 genesis.png`
7. Block 1 with three records — `screenshots/07 Block 1 three records.png`
8. Two clients, same file, Verify is valid — `screenshots/08 Two clients same file verify valid.png`
9. Tampered record: Verify finds Block 1 — `screenshots/09 Tampered record verify finds Block 1.png`

---

## Task 1 — SHA-256

- Code: `myhash/sha256.py`, lines 52–58 (`pad`) and 76–85 (`sha256`)
- Written by: me
- AI used: Claude explained the parts of SHA-256 (no code) and checked my code; two tests (`test_empty`, `test_abc`) were written by Claude and marked `[AI]`; this explanation is based on Claude's explanation, shortened by me

```python
def pad(message):
    bit_length = len(message) * 8
    message += b"\x80"
    while len(message) % 64 != 56:
        message += b"\x00"
    message += bit_length.to_bytes(8, "big")
    return message

def sha256(message):
    if isinstance(message, bytes):
        data_bytes = message
    else:
        data_bytes = message.encode("utf-8")
    data = pad(data_bytes)
    H = H0[:]
    for i in range(0, len(data), 64):
        H = process_block(data[i:i + 64], H)
    return "".join(format(x, "08x") for x in H)
```

Explanation:

SHA-256 processes data only in 64-byte blocks, so the message is padded to a length that is a multiple of 64: a `0x80` byte is added, then zero bytes, and the last 8 bytes hold the original message length in bits (big-endian). The length separates different messages that end with the same zeros. The padded message is split into 64-byte blocks; from each block 16 words are taken and expanded to 64 words, and the variables `a..h` are mixed for 64 rounds with `Ch`, `Maj`, `Σ0`, `Σ1` and the `K` constants. At the end the result is added to `H`, so each next block depends on the previous ones. SHA-256 does all additions mod 2³², but Python integers have no limit, so `& 0xFFFFFFFF` keeps only the lower 32 bits; it is also needed in `rotr` and after `~x`, which gives a negative number in Python. The avalanche effect means that when one input character changes, about half of the hash bits change: `bit_difference` turns both hashes into numbers, XORs them and counts the 1 bits, and for `"abc"` and `"abd"` it gives about 128 of 256 bits.

## Task 2 — Merkle tree

- Code: `blockchain/merkle.py`, lines 5–14 (`merkle_root`)
- Written by: me (`merkle_root`, `merkle_proof`, tests); `verify_proof_synthetic`, lines 35–42, was written by Claude and is marked `synthetic`
- AI used: Claude explained the algorithm with an example and wrote `verify_proof_synthetic` (about 25% of Task 2)

```python
def merkle_root(records):
    hashes = [sha256(record) for record in records]
    while len(hashes) > 1:
        if len(hashes) % 2 == 1:
            hashes.append(hashes[-1])
        next_level = []
        for i in range(0, len(hashes), 2):
            next_level.append(sha256(hashes[i] + hashes[i + 1]))
        hashes = next_level
    return hashes[0]
```

Explanation:

The leaves are the hashes of the records inside one block. To get the root, neighbouring hashes are joined in pairs (left + right, as hex text) and hashed again; if a level has an odd number of hashes, the last one is repeated. This continues until one hash is left: the Merkle root, which is stored in the block header. A Merkle proof stores, for each level on the way from the record to the root, the neighbouring hash and its side (left or right). To check it, we start from the hash of the record, join each neighbour from the proof on its side and hash again; if the final hash equals the Merkle root of the block, the record is really in that block. The advantage over hashing all records as one text is that one record can be proved without seeing the other records, using only a few neighbouring hashes (about log₂ of the number of records), while with one text all records would have to be loaded and hashed again; this is why light clients in Bitcoin (SPV) can check a transaction with only the header and a proof.

## Task 3 — Blocks and the shared file

- Code: `blockchain/block.py`, lines 16–33 (`create_block`, `create_genesis`)
- Written by: Claude
- AI used: yes — the code was written by Claude; I studied it, understood it and committed it

```python
def create_block(index, prev_hash, records, miner, nonce=0):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    records = list(records)
    block = {
        "index": index,
        "timestamp": timestamp,
        "prev_hash": prev_hash,
        "merkle_root": merkle_root(records),
        "miner": miner,
        "nonce": nonce,
        "records": records,
    }
    block["hash"] = block_hash(block)
    return block

def create_genesis():
    return create_block(0, "0" * 64, [GENESIS_MESSAGE], "genesis")
```

Explanation:

The block header contains the block number, the time, the previous block hash, the Merkle root, the miner name and the nonce; the block hash is calculated from this header, not from the records. The genesis block is the first block, created together with the file: it has no previous block (`prev_hash` is 64 zeros), it holds one text record, and no Proof of Work is done for it. All clients run in the same folder and read and write the same `chain.json` file: every function starts with `load()` and, after a change, ends with `save()`. The file is read again before every command, so a client sees at once the records added and the blocks mined in another window, and does not write over them with old data. In Python a list is passed by reference, so `records = list(records)` stores a separate copy of the list in the block; if the outside list (for example `pending`) is later cleared with `.clear()` or changed, the records in the block stay the same.

## Task 4 — Mining

- Code: `blockchain/chain.py`, lines 39–52 (`mine`)
- Written by: Claude
- AI used: yes — the code and its tests were written by Claude; I studied them, understood them and committed them

```python
def mine(miner, path=CHAIN_FILE):
    data = load(path)
    records = [f"reward -> {miner}: {REWARD}"] + data["pending"]
    last = data["blocks"][-1]
    block = create_block(last["index"] + 1, last["hash"], records, miner)

    while not block["hash"].startswith(DIFFICULTY):
        block["nonce"] += 1
        block["hash"] = block_hash(block)

    data["blocks"].append(block)
    data["pending"] = []
    save(data, path)
    return block
```

Explanation:

`mine` reads the file, puts the record `reward -> Miner: 50` at the very start of the list and all pending records after it, and creates a new block with the previous block hash and the Merkle root. Then it increases the `nonce` by one, starting from 0, and calculates the header hash again each time; it stops when the hash starts with `00`. At the end it adds the block to the chain, clears the pending list and saves the file. A hash cannot be predicted in advance, so to find one that starts with `00` the nonces have to be tried one after another, about 256 hashes on average, and every extra zero makes this number 16 times bigger. To check it, it is enough to hash the header with the found nonce once and see that it starts with `00`.

## Task 5 — Verify

- Code: `blockchain/chain.py`, lines 55–78 (`verify`, comments omitted)
- Written by: Claude
- AI used: yes — the code and its tests were written by Claude; I studied them, understood them and committed them

```python
def verify(path=CHAIN_FILE):
    blocks = load(path)["blocks"]
    for i, block in enumerate(blocks):
        if block["index"] != i:
            return f"Block {i}: wrong index"
        if i > 0 and block["prev_hash"] != blocks[i - 1]["hash"]:
            return f"Block {i}: wrong previous hash"
        if merkle_root(block["records"]) != block["merkle_root"]:
            return f"Block {i}: wrong Merkle root"
        if block_hash(block) != block["hash"]:
            return f"Block {i}: wrong block hash"
        if i > 0 and not block["hash"].startswith(DIFFICULTY):
            return f"Block {i}: hash does not start with {DIFFICULTY}"
```

Explanation:

Starting from the genesis block, `verify` checks every block in four steps: the block number comes in order and `prev_hash` equals the hash of the previous block; the Merkle root calculated again from the records matches the one in the header; the hash calculated again from the header equals the saved hash; and the hash starts with `00` (for all blocks except the genesis block). If everything is correct, it prints `Blockchain is valid`; otherwise it prints the first error with the block number and the reason, for example `Block 1: wrong Merkle root`.

If a record is changed, the Merkle root calculated again from the records no longer matches the root in the header. The root is part of the header, so even if it is corrected, the block hash changes, and because the `prev_hash` field of the next block still holds the old hash, every link after it is broken. Verify shows exactly the block whose record was changed, for example `Block 1: wrong Merkle root`; if someone also recalculates the root and the hash, the `wrong block hash` check, the `00` check or the `wrong previous hash` error of the next block catches it. However, if someone changes an old block and mines it and all later blocks again, our Verify does not notice it: all Merkle roots, hashes, `prev_hash` values and the `00` condition are correct again, and there is no other copy and no network to compare with, only one file. In Bitcoin the network protects against this: thousands of nodes keep their own copy of the chain and accept the chain with the most work (the longest chain); since the difficulty there is tens of zeros instead of `00`, an attacker would have to mine the changed block and all later blocks again and also catch up with the whole network, which needs more than 50% of its computing power and is practically impossible.

## Task 6 — Console client

- Code: `main.py`, lines 83–101 (`main`, first part)
- Written by: Claude
- AI used: yes — the code was written by Claude; I studied it, understood it and committed it

```python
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
```

Explanation:

When the program starts, it asks for the miner name, for example `Miner1`; if the name is left empty, `Miner1` is used. The menu has 7 commands: 1 add a record, 2 show waiting records, 3 mine a block, 4 verify the chain, 5 show full details of all blocks, 6 check a record with a Merkle proof, 0 exit; the top of the menu shows the author, the interface type, the miner name, the file name and the number of blocks. Both clients use the same `chain.json` file, and the file is read again before every command, so a block mined in one window is visible in the other window right after the next command. In the demonstration Miner1 mined Block 1 with 3 records; in the Miner2 window the menu showed `blocks: 2` at once and Verify gave `Blockchain is valid`. After Miner2 mined Block 2, the number in the Miner1 menu changed from `blocks: 2` to `blocks: 3` when Verify was run there. This can be seen in screenshots 02 and 08; in 08 the two windows are side by side.

---

## Contribution statement (repeated)

I wrote Task 1 (SHA-256) and Task 2 (Merkle tree: `merkle_root`, `merkle_proof` and the tests) myself; in these tasks Claude wrote only the lines marked `[AI]` in `tests/test_sha256.py` and the function `verify_proof_synthetic` marked `synthetic`. The code for Tasks 3–6 (`blockchain/block.py`, `blockchain/chain.py`, `main.py`, `tests/test_chain.py`) was written by Claude; I studied it, understood it and committed it. I wrote the explanations in this report myself; for Task 1 I used Claude's earlier explanation as a base and shortened it. All requests to Claude are listed in `PROMPTS.md`.