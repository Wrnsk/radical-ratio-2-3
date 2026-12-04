# Statement and context

## Definitions

- `rad(n)` = product of the distinct primes dividing `n`.
- `Z(n) = n/rad(n)` = squareful quotient; `Z(n)=1` iff `n` is squarefree.
- `N = 2^a + 3^b`, `H = N - 2`.

## URC_valid (working name)

```
rad(2^a + 3^b) ≤ C · rad(2^a + 3^b - 2)
```

for **valid H1_2 pairs**: `a` even, `b ≥ 2`, `gcd(H,6)=1`, the tuple
`(1,1,H,-2^a,-3^b)` is pairwise coprime, and `H` is on no small pair.

The unrestricted inequality for all `a,b` is **false**: for `a=1`,
`H=3^b`, `rad(H)=3`, while `rad(3^b+2)` is unbounded.  That family is
degenerate (the pair `(H,-3^b)` sums to zero) and is not a valid H1_2
tuple.

For `a` even, with `Q = rad(N)/(36 rad(H))`,

```
Q = Z(H)/Z(N) · N/(36H) ≤ C/36.
```

URC_valid is **anti-squarefree**: if `H` is powerful (`Z(H)` large),
then `N` must also be powerful (`Z(N)` comparable).

## Relation to H1_2

For the tuple

```
(1, 1, H, -2^a, -3^b),     H = 2^a + 3^b - 2,   a even,
```

one has

```
R = 6 rad(H),     R_bc^+ = rad(H) rad(N),
R_bc^+/R^2 = rad(N)/(36 rad(H)) = Q.
```

So URC_valid is the **H1_2 instance** for this test family.  H1_2
implies URC_valid, but URC_valid does not imply H1_2.

## Known facts

- The **linear H1** constant bound `rad(N) ≤ 6C` is **false**
  (Evertse; note 02).  This is not URC_valid.
- URC_valid is **open**.
- abc + URC_valid implies `rad(H) ≥ c N^{1/2-ε}` (note 03).
- URC_valid + Stewart–Tijdeman gives
  `rad(H) ≥ c (log N)^{1/30}` (note 03).
- A bounded-`rad(H)` infinite family is impossible for `a≥2` valid
  pairs (note 07); the `a=1` family is degenerate.
- CRT cannot reach `rad(H) ≤ N^{1/2-δ}` (note 04).
- The computed record is `Q ≥ 4335.13` at `(300,180)` (note 02);
  `N` is squarefree, verified by deterministic 12-base Miller–Rabin.

## Caveat

URC is a working name used in this dossier; it does not claim priority
or standard terminology.
