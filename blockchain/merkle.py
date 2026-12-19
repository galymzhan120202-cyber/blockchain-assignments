# This file contains machine-generated lines (marked synthetic); the rest is written by Nygmat Galymzhan.
from myhash.sha256 import sha256


def verify_proof_synthetic(record, proof, root):  # synthetic
    current = sha256(record)  # synthetic
    for sibling, side in proof:  # synthetic
        if side == "left":  # synthetic
            current = sha256(sibling + current)  # synthetic
        else:  # synthetic
            current = sha256(current + sibling)  # synthetic
    return current == root  # synthetic
