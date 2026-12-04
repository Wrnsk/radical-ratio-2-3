# Corrections and retractions

This file records changes made before publication of v0.1.0.

## 1. URC was stated for all `a,b`; that is false

The first draft defined

```
rad(2^a+3^b) ≤ C rad(2^a+3^b-2)      for all a,b.
```

At `a=1`, `H=3^b` and `rad(H)=3`, while `rad(3^b+2)` is unbounded, so
the unrestricted statement is false.  The corrected object is
**URC_valid**, restricted to valid H1_2 pairs (`a` even, `b≥2`, `H` off
every small pair).  The `a=1` family is degenerate and is not a valid
H1_2 tuple.

## 2. Bounded `rad(H)` note

The draft claimed that no infinite family has bounded `rad(H)`.  This
is false for `a=1` (`rad(3^b)=3`).  The corrected statement requires
`a≥2`, where the multi-term `S`-unit equation is non-degenerate.

## 3. Q record caveat

The draft described `Q≥4335.13` as conditional on probable primes.  The
largest factor of `H+2` is below the deterministic 12-base Miller–Rabin
bound `3.317·10^24`, so the record is unconditional.  The verification
script is `computations/verify_record_300_180.py`.

## 4. H1_2 vs URC_valid

The draft said URC is "exactly H1_2".  Corrected: H1_2 implies
URC_valid, but URC_valid is one test family and does not imply the
universal H1_2 statement.
