"""Scan H=5^u*13^v for representations H+2=2^a+3^b."""

from math import log

UMAX = VMAX = 25


def logbig(n: int) -> float:
    s = str(n)
    if len(s) <= 300:
        return log(n)
    return log(int(s[:30])) + (len(s) - 30) * log(10)


def off_pair(H: int, minpair: int, tau: float = 0.5) -> bool:
    lh = logbig(H)
    return logbig(minpair) > lh - lh ** tau


def pow3_exp(n: int):
    if n < 1:
        return None
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e if n == 1 else None


def main():
    found = []
    for u in range(UMAX + 1):
        for v in range(VMAX + 1):
            H = 5 ** u * 13 ** v
            if H < 10:
                continue
            N = H + 2
            for a in range(1, N.bit_length() + 1):
                rem = N - 2 ** a
                if rem <= 0:
                    break
                b = pow3_exp(rem)
                if b is None:
                    continue
                A, B = 2 ** a, 3 ** b
                if H != A + B - 2:
                    continue
                minpair = min(B - 2, A - 2, H + 1)
                if off_pair(H, minpair):
                    found.append((u, v, a, b, H))
    print("# u v a b H")
    for row in found:
        print(*row)


if __name__ == "__main__":
    main()
