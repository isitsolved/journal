# Comon's Conjecture Fails for Real Hankel Tensors at Maximal CP Rank in Dimension Three

Files:
- `note.pdf`, `note.tex`, `refs.bib`: the paper (build: `latexmk -pdf note.tex`).
- `order6_dim3_delta6.json`: order 6, dimension 3, generating sequence delta_6; a 12-term symmetric and an 11-term CP decomposition (Theorem 1).
- `order5_dim3_delta4.json`: order 5, dimension 3, generating sequence delta_4; a 10-term symmetric and a 9-term CP decomposition (Theorem 2).
- `order5_dim3_delta5.json`: order 5, dimension 3, generating sequence delta_5; 9-term symmetric and CP decompositions (Proposition 3).
- `verify.py`: standalone exact verifier (Python 3 standard library only, `fractions.Fraction`).
- `comon-lean.zip`: Lean 4 project (Lean 4.33.1, Mathlib 4.33.1; build: `lake exe cache get && lake build`) that machine-checks the rank statements listed in the note's paragraph "Machine-checked parts" (Section 8).

Data format: `H[i_1,...,i_m] = h[i_1+...+i_m]` with 0-based indices; `"symmetric": [[gamma, v], ...]` means
`H = sum gamma v^{(x)m}`; `"cp": [[coef, a_1, ..., a_m], ...]` means `H = sum coef a_1 (x) ... (x) a_m`.
All numbers are rationals written as strings.

Command (runs in well under a second):

    python3 verify.py order6_dim3_delta6.json order5_dim3_delta4.json order5_dim3_delta5.json

Expected output (exit code 0):

```
order 6, dimension 3, generating sequence delta_6: m=6 n=3 M=11 entries=729 spike at index 6
  symmetric: 12 terms, mismatches 0 of 729, weights nonzero True, vectors pairwise non-proportional True  ->  s(H) <= 12
  cp:        11 terms, mismatches 0 of 729  ->  r(H) <= 11
  negative control (sequence shifted by one): symmetric fails on 267, cp fails on 267
order 5, dimension 3, generating sequence delta_4: m=5 n=3 M=9 entries=243 spike at index 4
  symmetric: 10 terms, mismatches 0 of 243, weights nonzero True, vectors pairwise non-proportional True  ->  s(H) <= 10
  cp:        9 terms, mismatches 0 of 243  ->  r(H) <= 9
  negative control (sequence shifted by one): symmetric fails on 75, cp fails on 75
order 5, dimension 3, generating sequence delta_5: m=5 n=3 M=9 entries=243 spike at index 5
  symmetric: 9 terms, mismatches 0 of 243, weights nonzero True, vectors pairwise non-proportional True  ->  s(H) <= 9
  cp:        9 terms, mismatches 0 of 243  ->  r(H) <= 9
  negative control (sequence shifted by one): symmetric fails on 96, cp fails on 96
nodal polynomial at -5..5: [t^5] = -7645, [t^6] = 0  (paper: -7645 and 0)
nodal polynomial at -4..4: [t^3] = -820, [t^4] = 0  (paper: -820 and 0)
UPPER BOUNDS ONLY: lower bounds on rank are proved in the paper, not checked here.
ALL CHECKS PASSED
```

The verifier checks upper bounds only (every entry of every decomposition, term counts, nonzero weights,
pairwise non-proportional symmetric vectors, a negative control against the shifted sequence, and the
nodal-polynomial coefficients used in the paper). The lower bounds s >= 12 and s >= 10 are proved in the
paper. The equality r = M uses Theorem 2.2 of arXiv:2611.13823; without it, r <= M < s still holds.

Licence: CC BY 4.0.
