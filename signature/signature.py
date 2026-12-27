from myhash.sha256 import sha256
from asymmetric.rsa import power_mod


def sign(message, private_key):
    d, n = private_key
    h = int(sha256(message), 16)
    return power_mod(h, d, n)


def verify(message, signature, public_key):
    e, n = public_key
    h = int(sha256(message), 16)
    return power_mod(signature, e, n) == h