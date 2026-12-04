"""Verify the (a,b)=(300,180) Q record without external dependencies."""

from fractions import Fraction
from math import log

FACTORS = [
    41, 89, 433, 2017, 4801, 149521, 408867073, 7628564401,
    313954418873521, 1096726782231121, 829131432448793655391681,
]
BASES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
MR_BOUND = 3317044064679887385961981  # 3.317e24, first 12 prime bases


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def logbig(n: int) -> float:
    s = str(n)
    if len(s) <= 300:
        return log(n)
    return log(int(s[:30])) + (len(s) - 30) * log(10)


def main():
    a, b = 300, 180
    H = 2 ** a + 3 ** b - 2
    N = H + 2
    prod = 1
    for q in FACTORS:
        prod *= q
    assert prod == N, "factor product does not equal N"
    assert len(set(FACTORS)) == len(FACTORS), "repeated factor"
    assert max(FACTORS) < MR_BOUND, "outside deterministic MR range"
    assert all(is_prime(q) for q in FACTORS), "non-prime factor"

    z = 1
    vals = []
    for p in (5, 7, 11, 13, 31, 61):
        e = 0
        n = H
        while n % p == 0:
            n //= p
            e += 1
        vals.append((p, e))
        z *= p ** (e - 1)

    q_lower = Fraction(z, 36) * (1 + Fraction(2, H))
    minpair = min(3 ** b - 2, 2 ** a - 2, H + 1)
    off = logbig(minpair) > logbig(H) - logbig(H) ** 0.5

    print("a,b", a, b)
    print("H digits", len(str(H)))
    print("N squarefree:", prod == N and all(is_prime(q) for q in FACTORS))
    print("valuations", vals)
    print("Z(H) lower", z)
    print("Q lower", float(q_lower), "fraction", q_lower)
    print("minpair > T(H):", off)
    print("valid tuple:", off)


if __name__ == "__main__":
    main()
