# Why CRT cannot reach rad(H) ≤ N^{1/2-δ}

This note explains a structural obstruction to the CRT route for
refuting URC.

## 1. The size mismatch

To force `p^m | H = 2^a+3^b-2` by congruences, one takes

```
a ≡ 0 (mod ord_{p^m}(2)),   b ≡ 0 (mod ord_{p^m}(3)).
```

For odd `p ∤ 6`, the multiplicative orders divide `p^{m-1}(p-1)` and
are at least `p^{m-s}` for a fixed `s` (Wieferich primes can lower the
order by a bounded amount; the qualitative bound below is unaffected).
Thus, up to a fixed power of `p`,

```
a, b ≳ p^{m-1}.
```

Hence

```
H ≈ max(2^a,3^b) ≥ exp(c·p^{m-1}),
```

while the forced divisor is only `p^m`.  The CRT construction makes `H`
vastly larger than the prime power it forces.  For several forced
prime powers, the lcm of the orders still gives `H ≥ exp(cL)` while
the product of the forced powers is `exp(O(k log L))`, negligible for
fixed `k`.

## 2. Consequence for rad(H)

From `p^m | H` one gets only

```
rad(H) ≤ H/p^{m-1}.
```

Since `H ≥ exp(c p^{m-1})`, we have `p^{m-1} ≤ (log H)/c`.  The best
upper bound this yields is

```
rad(H) ≤ H/p^{m-1},
```

and the right-hand side is at least `cH/log H`.  That is
`≫ H^{1/2-δ}` for every fixed `δ>0`, so the bound is far too weak to
certify

```
rad(H) ≤ H^{1/2-δ}.
```

The issue is not a borderline comparison: the forced divisor is always
at most polylogarithmic in `H`, so CRT cannot produce the threshold

```
rad(H) ≤ H^{1/2-δ}
```

with a fixed `δ>0`.

## 3. The record is a coincidence, not a construction

`H=5·13^5` has `rad(H)=65` and `13^5` comparable to `H`; the exponents
`a=18,b=13` are small.  This is an exponential Diophantine coincidence,
not an instance of the CRT construction with large `p^m`.

A direct scan of `H=5^u·13^v` (`u,v≤25`) found only this solution
(note 06).  A broader exact scan of `H=2^a+3^b-2` for `a,b≤40`
(the valid, `H`-off-pairs cases) found **only** `(a,b)=(18,13)` with
`rad(H)≤√H`; the powerful case is isolated in this range.

## 4. What this means for URC

- The abc-conditional threshold `rad(H)≤N^{1/2-δ}` (note 03) is **not
  reachable by CRT**.
- To reach it one needs `H` close to a perfect power (or with a very
  large high-order divisor), which is a rare exponential Diophantine
  event.
- The CRT route can prove `p^m | H` for every `m`, but the resulting
  `H` is too large for the divisor to control the radical at the
  `N^{1/2}` scale.

## 5. Status

URC remains open.  The structural obstruction above explains why the
natural CRT attack cannot close it; any disproof would need a
Diophantine coincidences family (H nearly a perfect power) or a
squarefree-values theorem on `N`.
