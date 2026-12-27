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