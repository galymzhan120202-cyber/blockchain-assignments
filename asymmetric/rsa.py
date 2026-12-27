import random


def is_prime(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        d = d // 2
        s = s + 1

    for _ in range(40):
        a = random.randint(2, n - 2)
        x = power_mod(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def power_mod(base, exp, mod):
    result = 1
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp = exp // 2
    return result


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverse(e, phi):
    old_r, r = phi, e
    old_t, t = 0, 1
    while r > 1:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_t, t = t, old_t - q * t
    if r == 0:
        raise ValueError("e and phi are not coprime, inverse does not exist")
    if t < 0:
        t = t + phi
    return t


def random_prime(bits):
    while True:
        n = random.getrandbits(bits)
        n = n | 1
        n = n | (1 << (bits - 1)) | (1 << (bits - 2))
        if is_prime(n):
            return n


def generate_keys():
    e = 65537
    while True:
        p = random_prime(256)
        q = random_prime(256)
        if p == q:
            continue
        n = p * q
        phi = (p - 1) * (q - 1)
        if gcd(e, phi) == 1:
            break
    d = mod_inverse(e, phi)
    return (e, n), (d, n)


def encrypt(message, public_key):
    e, n = public_key
    data = message.encode("utf-8")
    ciphertext = []
    for i in range(0, len(data), 60):
        block = b"\x01" + data[i:i + 60]
        m = int.from_bytes(block, "big")
        ciphertext.append(power_mod(m, e, n))
    return ciphertext


def decrypt(ciphertext, private_key):
    d, n = private_key
    data = b""
    for c in ciphertext:
        m = power_mod(c, d, n)
        length = (m.bit_length() + 7) // 8
        block = m.to_bytes(length, "big")
        data += block[1:]
    return data.decode("utf-8", errors="replace")