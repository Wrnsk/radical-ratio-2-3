# Radical ratio 2-3

Research notes on the uniform radical-ratio problem for

```
N = 2^a + 3^b,        H = N - 2,
```

working name **URC**:

```
(URC_valid)  rad(2^a + 3^b) ≤ C · rad(2^a + 3^b - 2)
```

for **valid H1_2 pairs**: `a` even, `b ≥ 2`, `gcd(H,6)=1`, the tuple
`(1,1,H,-2^a,-3^b)` is pairwise coprime, and `H` lies on no small pair
(`min(3^b-2, 2^a-2, H±1) > T(H)`, `T(H)=H/exp(sqrt(log H))`).

**The unrestricted inequality for all `a,b` is false.**  At `a=1`,
`H=3^b`, `rad(H)=3`, but `rad(3^b+2)` is unbounded; this is the
degenerate `S`-unit family.  The unrestricted statement is recorded in
`notes/01_statement.md` only as a warning.

This is an **experimental research dossier**, not a peer-reviewed paper
and not a proof of the abc conjecture.

## Research stance

This dossier does **not** aim to prove or disprove URC_valid.  It maps
what is known, what is conditional, what is computable, and where the
barriers are.  The heuristic that URC_valid is likely false is recorded
as a heuristic, not as a goal; a finite `Q` record cannot refute an
existential constant, and an unbounded-`Q` disproof runs into the same
squarefree-values wall as a proof.

## Why this problem

URC_valid is the H1_2 instance for the test family
`(1,1,H,-2^a,-3^b)`; H1_2 implies URC_valid, but URC_valid does **not**
imply H1_2 (it is one family, not the universal statement).  For
`a` even,

```
Q := rad(N)/(36 rad(H)) = Z(H)/Z(N) · N/(36H) ≤ C/36,
Z(n) := n/rad(n).
```

So URC_valid is an **anti-squarefree** statement: a powerful `H`
forces `N` not to be too squarefree.

## What is in the dossier

- `notes/01_statement.md` — definitions, equivalences, context.
- `notes/02_linear_H1_false.md` — Evertse proof that the linear
  radical estimate is false.
- `notes/03_abc_conditional.md` — abc and Stewart–Tijdeman
  consequences; the `rad(H) ≤ N^{1/2-δ}` refutation threshold.
- `notes/04_CRT_obstruction.md` — why the CRT construction
  `p^m | H` cannot reach that threshold.
- `notes/05_squarefree_values.md` — squarefree-values primer and the
  missing theorem.
- `notes/06_records.md` — anti-squarefree formulation, attempted
  disproof.
- `notes/09_growth_heuristic.md` — valid-rectangle heuristic,
  `Q_max≈(20–50)logN`, and experiment E1.
- `notes/10_E1_status.md` — E1 is blocked by factorization (needs
  ECM/ECPP).
- `computations/verify_record_300_180.py` — exact verification of the
  Q record (deterministic 12-base Miller–Rabin, no external deps).
- `computations/` — other scripts (some share a sibling module),
  including `search_5u13v.py`.
- `data/` — saved outputs, including `record_300_180.txt` and
  `scan_5u13v.txt`.

## Status (honest)

- **Linear H1** on this family, i.e. the constant bound
  `rad(N) ≤ 6C`, is **false** (Evertse; note 02).  This is not URC.
- **URC_valid is open**; not proved, not disproved.  The unrestricted
  all-`a,b` inequality is false (`a=1`).
- `Q ≥ 4335.13` at `(a,b)=(300,180)` is a computed record **among valid
  pairs**; `H+2` is squarefree, verified by deterministic 12-base
  Miller–Rabin below the bound `3.317·10^24` (no ECPP needed).
- abc + URC_valid implies `rad(H) ≥ c N^{1/2-ε}`; hence abc plus an
  infinite valid family with `rad(H) ≤ N^{1/2-δ}` would refute
  URC_valid.
- Unconditionally, URC_valid + Stewart–Tijdeman gives
  `rad(H) ≥ c (log N)^{1/30}`.
- A bounded-`rad(H)` infinite family is impossible **for `a≥2` valid
  pairs** (Evertse; the `a=1` family is degenerate).
- CRT forces `p^m | H` but cannot make `p^m` comparable to `H`; the
  forced divisor is small relative to `H` (note 04).

## Open targets

1. Find an infinite family with `rad(H) ≤ N^{1/2-δ}` (e.g. `H` nearly
   a perfect power).
2. Prove or disprove bounded `Z(N)` on a CRT sequence (squarefree
   values).
3. Extend the abc-conditional threshold or find a Diophantine
   coincidence family.

## Corrections

See `RETRACTIONS.md` for the pre-publication corrections (all-`a,b`
statement, bounded-`rad(H)` note, Q-record caveat).

## AI assistance and disclaimer

This dossier was prepared with AI assistance.  The operator-supplied
model label is **DeepSeeK-V4.1-Flash**; the harness runtime identifier
is `deepseek-flash`.  The label is reported for transparency and is not
independently verified.  The model is not a co-author and does not
claim credit; all mathematical claims must be checked by human readers.

No claim of priority, peer review, or correctness is made.  Errors are
possible; please open an issue on the repository.  See `DISCLAIMER.md`
for the full disclosure.

## License

MIT (text and code).  See `LICENSE`.
