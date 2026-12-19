# This file contains machine-generated lines (marked synthetic); the rest is written by Nygmat Galymzhan.
from myhash.sha256 import sha256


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


def merkle_proof(records, index):
    hashes = [sha256(record) for record in records]
    proof = []
    while len(hashes) > 1:
        if len(hashes) % 2 == 1:
            hashes.append(hashes[-1])
        if index % 2 == 0:
            proof.append((hashes[index + 1], "right"))
        else:
            proof.append((hashes[index - 1], "left"))
        next_level = []
        for i in range(0, len(hashes), 2):
            next_level.append(sha256(hashes[i] + hashes[i + 1]))
        hashes = next_level
        index = index // 2
    return proof


def verify_proof_synthetic(record, proof, root):  # synthetic
    current = sha256(record)  # synthetic
    for sibling, side in proof:  # synthetic
        if side == "left":  # synthetic
            current = sha256(sibling + current)  # synthetic
        else:  # synthetic
            current = sha256(current + sibling)  # synthetic
    return current == root  # synthetic