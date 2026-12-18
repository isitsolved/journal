# The Largest Comon Rank Gap of Real Hankel Tensors

Files:
- `note.pdf`, `note.tex`, `refs.bib`: the paper (build: `latexmk -pdf note.tex`).
- `verify.py`: standalone exact verifier (Python 3 standard library only, `fractions.Fraction`).

What the verifier checks: for (m, n) = (5,3), (5,4), (6,3), (6,4), (7,3) it builds the M-term CP decomposition and
the m(n-1)-term symmetric decomposition of the Hankel tensor with generating sequence delta at 2(n-1), checks every
one of the n^m entries exactly, nonzero weights, pairwise non-proportional vectors, a negative control (shifted
sequence), and the catalecticant ranks rho_j = min(j, 2d, D-j)+1 used by the lower-bound proof. Other cases:
`python3 verify.py 8 3 5 5`. Upper bounds only: the lower bound s >= m(n-1) is proved in the note.

Command (about 3 s):

    python3 -I verify.py

Expected output (exit code 0):

```
m=5 n=3: spike at index 4, M=9, D=10, entries=243
  cp:        9 terms, mismatches 0  ->  r(H) <= 9
  symmetric: 10 terms, mismatches 0, weights nonzero True, pairwise non-proportional True  ->  s(H) <= 10
  negative control (shifted sequence): cp fails on 75, symmetric fails on 75
  catalecticant ranks rho_0..rho_D = [1, 2, 3, 4, 5, 5, 5, 4, 3, 2, 1]  (formula min(j, 2d, D-j)+1: True)
m=5 n=4: spike at index 6, M=13, D=15, entries=1024
  cp:        13 terms, mismatches 0  ->  r(H) <= 13
  symmetric: 15 terms, mismatches 0, weights nonzero True, pairwise non-proportional True  ->  s(H) <= 15
  negative control (shifted sequence): cp fails on 236, symmetric fails on 236
  catalecticant ranks rho_0..rho_D = [1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 6, 5, 4, 3, 2, 1]  (formula min(j, 2d, D-j)+1: True)
m=6 n=3: spike at index 4, M=11, D=12, entries=729
  cp:        11 terms, mismatches 0  ->  r(H) <= 11
  symmetric: 12 terms, mismatches 0, weights nonzero True, pairwise non-proportional True  ->  s(H) <= 12
  negative control (shifted sequence): cp fails on 140, symmetric fails on 140
  catalecticant ranks rho_0..rho_D = [1, 2, 3, 4, 5, 5, 5, 5, 5, 4, 3, 2, 1]  (formula min(j, 2d, D-j)+1: True)
m=6 n=4: spike at index 6, M=16, D=18, entries=4096
  cp:        16 terms, mismatches 0  ->  r(H) <= 16
  symmetric: 18 terms, mismatches 0, weights nonzero True, pairwise non-proportional True  ->  s(H) <= 18
  negative control (shifted sequence): cp fails on 552, symmetric fails on 552
  catalecticant ranks rho_0..rho_D = [1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7, 7, 7, 6, 5, 4, 3, 2, 1]  (formula min(j, 2d, D-j)+1: True)
m=7 n=3: spike at index 4, M=13, D=14, entries=2187
  cp:        13 terms, mismatches 0  ->  r(H) <= 13
  symmetric: 14 terms, mismatches 0, weights nonzero True, pairwise non-proportional True  ->  s(H) <= 14
  negative control (shifted sequence): cp fails on 238, symmetric fails on 238
  catalecticant ranks rho_0..rho_D = [1, 2, 3, 4, 5, 5, 5, 5, 5, 5, 5, 4, 3, 2, 1]  (formula min(j, 2d, D-j)+1: True)
UPPER BOUNDS AND CATALECTICANT RANKS ONLY: the lower bound s(H) >= m(n-1) is proved in the note.
ALL CHECKS PASSED
```

Licence: CC BY 4.0.
