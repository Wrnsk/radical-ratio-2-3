# E1 status: blocked by factorization

Experiment E1 from note 09 asks for a valid-rectangle `Q`-max scan at
`log2 N ≈ 300, 450, 600, 900` (91–273 digits), with full factorization
of `N` and `H`.

## What is feasible

- Enumerating valid pairs in the strip is cheap: about `1.31·log H`
  pairs per height.
- Computing `H`, `N`, and checking the off-pairs condition is cheap.
- **Full factorization of arbitrary 91–273 digit `N` and `H` is not**
  with the pure-Python Pollard-rho code in this dossier.  A test
  candidate `(a,b)=(302,181)` did not factor within 120 s; the record
  `(300,180)` was factorable only because its factors are relatively
  small/smooth.

## What E1 needs

- ECM (e.g. `primefac`/GMP-ECM) for the 91–136 digit range;
- ECPP or deterministic Miller–Rabin below the relevant bound for
  certification;
- or a public factorization database for the specific candidates.

**Update (primefac test).** `primefac 2.0.12` and `gmpy2` were installed.
The test candidate `H=2^302+3^181-2` still did not factor within
another 10 minutes with `primefac`.  Pure-Python ECM is not enough for
arbitrary 91-digit candidates; GMP-ECM/CADO or a factorization database
is required.  Installing packages does not remove the factorization
bottleneck.

Without that, a `Q` value computed from partial factorization is only a
lower bound and is usually negligible, not a record.

## Conclusion

E1 is **not** completed.  The valid-rectangle count and the growth
heuristic (note 09) are the honest output; the higher-digit `Q` scan
needs an ECM/ECPP toolchain that is not part of this dossier.

This is a negative status note, not evidence for or against URC_valid.
