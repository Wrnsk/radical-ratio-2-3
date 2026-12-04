# Growth heuristic and the valid rectangle

This note records a quantitative heuristic for URC_valid.  It is **not**
a proof.

## 1. The valid rectangle

For `H=2^a+3^b-2`, the condition that `H` is off every small pair
requires `3^b-2`, `2^a-2`, `H±1` all above `T(H)=H/exp(sqrt(log H))`.
Since `T(H)/H→0`, this is essentially the condition that `2^a` and
`3^b` are both close to their maximum, i.e. `a` and `b` lie in a strip
of width about `sqrt(log H)` near the balance line

```
a log 2 ≈ b log 3.
```

More precisely, the number of valid pairs with `N≤X` is about

```
#valid(X) ≈ (sqrt(log H)/log 2)·(sqrt(log H)/log 3)
          ≈ 1.31·log H.
```

At `(300,180)`, `log H≈207.9`, so `#valid≈273`; at `(18,13)`,
`log H≈14.4`, so `#valid≈19`.

## 2. The heuristic

A random integer `n` has `Z(n)>T` with probability about `c/T`; on the
valid rectangle, `Z(H)` is expected to be a small power of `log H`,
while `N` behaves randomly.  The observed records are consistent with

```
Q_max ≈ (20–50)·log N.
```

At `(18,13)`: `Q=793≈42·19`; at `(300,180)`: `Q=4335≈16·273`.
Both are within the heuristic range; the record is not a plateau.

If this heuristic is right, URC_valid is **false**, but only
logarithmically: `Q` doubles when `N` is squared (digit count doubles).
That is why abc and fixed-`S` S-unit tools do not see it: the excess is
polylogarithmic.

## 3. Experiment E1

A decisive test is a **valid-rectangle Q-max scan with growth fit**:

- heights `log2 N ≈ 300, 450, 600, 900` (91, 136, 182, 273 digits);
- `a` in the top `sqrt(log H)/log 2` strip, `b` in the top
  `sqrt(log H)/log 3` strip (about `1.3·log N` pairs per height);
- factor `N=2^a+3^b` by trial division + ECM + Miller–Rabin on the
  cofactor, compute `Q_low = rad_known(N)/(36 rad(H))`, certify the top
  records;
- fit `Q_max` against `log N`.

Prediction: `Q_max` grows roughly linearly in `log N`.  If it saturates
near `4335`, URC_valid is supported; if it doubles when digits double,
URC_valid is empirically false at the `10^4` level.

Companion cheap tests:

- **E2:** reproduce the `a=1` counterexample table (literal URC false).
- **E3:** perfect-power search `H=c y^k`, `k∈{2,3,5}`, `c≤10^4`,
  valid `a,b≤10^4`; known only `(18,13), k=5, c=5`.

## 4. Status

The heuristic is consistent with all current records but does not prove
anything.  E1 is the natural next computational experiment; it needs
factorization of 91–273 digit numbers for a small number of candidates.
