# URC_valid is an anti-squarefree conjecture

The working conjecture URC_valid is

```
(URC_valid)   rad(2^a+3^b) ≤ C · rad(2^a+3^b-2)
```

for valid H1_2 pairs (`a` even, `b≥2`, `H` off every small pair).
The unrestricted all-`a,b` inequality is false: at `a=1`,
`H=3^b`, `rad(H)=3`, and `rad(3^b+2)` is unbounded.

For the family `H=2^a+3^b-2`, `N=H+2` with `a` even, this is the H1_2
instance

```
Q := rad(N)/(36 rad(H)) ≤ C/36.
```

H1_2 implies URC_valid, not conversely.  This note records why the
standard tools do not reach URC_valid.

## 1. Anti-squarefree form

Write `Z(n)=n/rad(n)` (the squareful quotient).  Then

```
Q = Z(H)/Z(N) · (N/(36H)).
```

Thus URC says: when `H` is **powerful** (`Z(H)` large), `N` must also be
powerful (`Z(N)` at least comparable).  In the worst case `N`
squarefree (`Z(N)=1`), URC would force `Z(H)` bounded, i.e. the square
divisors of `2^a+3^b-2` bounded.  This is an **anti-squarefree**
statement: it predicts that the values `2^a+3^b` cannot be too often
squarefree when `H` is powerful.

## 2. Why the standard abc inequality does not directly imply it

abc for `(H,2,N)` gives

```
rad(H)·rad(N) ≥ N^{1-ε}.
```

This is a **lower** bound for the product, i.e. it allows
`rad(H)` small and `rad(N)` large.  URC needs an **upper** bound
`rad(N) ≤ C rad(H)`, which is the opposite direction.  In particular,
if `N` is squarefree, the abc inequality is automatic for every `H`;
abc cannot see the obstruction.  This shows only that the standard abc
inequality does not **directly** give URC_valid; it is not a proof that
abc does not imply it by some other route.

## 3. Why fixed-S S-unit does not give it

For fixed `S`, `2^a+3^b=N` with `S`-smooth `N` has finitely many
solutions (Evertse).  But URC is uniform in `S`: it asks for an upper
bound on `rad(N)` with no bound on the prime set.  Evertse's bound
`3·7^{2|S|}` grows with `|S|` and controls the number of solutions, not
the radical ratio.

The CRT construction of note 08 forces `p^m | H` for every `m`, but
gives no control over `rad(N)`; the computed lower bounds for `Q` are
negligible.  The missing input is a squarefree-values lower bound for
`2^a+3^b` on the CRT sequence, which is not a standard `S`-unit
statement.

## 4. Heuristic status

For a random integer, `Z(n)>T` has probability about `c/T`.  On a CRT
sequence with `p^m | H`, one expects `Z(H) ≥ p^{m-1}` while `N` behaves
randomly; the heuristic is that `Z(N)` stays small with high
probability, not that it is uniformly bounded.  This suggests URC_valid
is **likely false**, but it is not a proof: one would need a
squarefree-values theorem along the CRT sequence.

The computed record `Q≥4335.13` at `(300,180)` (note 02) is consistent
with slow growth; the old `793` plateau is not evidence for URC_valid.

## 5. What is provable or only heuristic

- Fixed squarefree part (heuristic sketch): if `H=c m²` with fixed
  squarefree `c`, one expects a norm-form/`S`-unit reduction in
  `Q(sqrt(-2c))`; this is **not supplied here**.  Treat it as a
  research direction, not a proved lemma.
- Linear H1/H1_0 are false (note 02); URC_valid is weaker than the
  constant bound and is not refuted by the Evertse argument.

## 5b. Attempted disproof

A disproof of URC needs an infinite family with `Q→∞`, i.e. `H`
powerful while `rad(N)` stays large.  The CRT construction of note 08
forces `p^m | H`, but gives no lower bound for `rad(N)`.  Algebraic
factorizations of `2^a+3^b` when `a,b` share a divisor control the
product of the factors but not the radical of the quotient.  No
construction producing an infinite squarefree (or bounded-powerful)
`N` on a CRT sequence was found.  A direct scan of the natural powerful
family `H=5^u·13^v` (`u,v≤25`) found only the known solution
`(u,v)=(1,5)`, i.e. `H=5·13^5`, `H+2=2^18+3^13`; no infinite
subfamily.  Thus URC was **not** disproved; the attempt reduces to the
same squarefree-values wall.

## 6. Conclusion

URC_valid is an anti-squarefree uniform radical-ratio conjecture.  The
standard abc inequality does not directly imply it, and fixed-`S`
S-unit finiteness does not reach it.  Its falsification would require a
squarefree-values lower bound on the CRT sequence.  A proof or disproof
is research-level.  The project should keep URC_valid as an explicit
conjecture, not as a claimed theorem.
