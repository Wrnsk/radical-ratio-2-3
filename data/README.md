# Data

## Q record

At `(a,b)=(300,180)`:

```
H = 2^300 + 3^180 - 2,
H + 2 = 41·89·433·2017·4801·149521·408867073·7628564401
      ·313954418873521·1096726782231121
      ·829131432448793655391681,
5² | H, 7⁵ | H, 11 | H, 13² | H, 31 | H, 61 | H.
```

Hence

```
Z(H) ≥ 5·7⁴·13 = 156065,
Q = rad(H+2)/(36 rad(H)) ≥ 156065/36·(1+2/H)
  = 4335.138...
```

The displayed factors of `H+2` are distinct primes.  The largest is
below `3.317·10^24`, so deterministic 12-base Miller–Rabin certifies
them; the record is unconditional.

## Reproduce

```
python computations/verify_record_300_180.py
```

Output: `data/record_300_180.txt`.

## Other scripts

`computations/search_5u13v.py` — scan `H=5^u*13^v` for
representations; output `scan_5u13v.txt` (only `(1,5,18,13)`).
`computations/search_Q_smooth_filter.py` — targeted smooth-H scan
(imports `search_H1_2_exponent`).
`computations/search_H1_2_exponent.py` — Q/K scan for (2^a,3^b).
`computations/search_CRT_Q.py` — CRT p^m | H construction; negative.
