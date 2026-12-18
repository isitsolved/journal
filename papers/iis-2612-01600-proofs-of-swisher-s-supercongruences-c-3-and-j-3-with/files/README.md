# Swisher's supercongruences (C.3) and (J.3)

Files:
- `note.pdf`, `note.tex`: the paper (11 pages). Theorem 1: (C.3) and the full-sum companion of (C.3) with the term (7/6) p^{4r} B_{p-3} modulo p^{4r+1}; Theorem 2: (J.3) with the term eps^r (7/24) p^{4r} B_{p-3} modulo p^{4r+1}, which is the case n = p^{r-1} of Sun's Conjecture 22 (2.21) (2019).
- `verify.py`: standalone exact verification (Python 3.8+, standard library only).

What `verify.py` checks, in exact arithmetic (fractions and residues modulo prime powers):
1. Lemma 2.1 (F_J(n) = n C_n W_n) and W_n = 1 + Z(n)/4 for odd n <= 61, and the one-step identity of its proof; Lemma 2.2 for M <= 25 and the polynomial identity of its proof; Lemma 2.3 with the closed forms of D(y_j) and l_j for N <= 30; both formulas of Lemma 2.4 (odd n <= 61, resp. 41); the values (4.2) of kappa.
2. Lemmas 3.1-3.4 and (3.1) for every prime 5 <= p <= 43.
3. Lemma 4.1 for the four parameter sets of (2.3), and Lemma 5.1, for p = 5, 7 (r <= 3) and p = 11, 13 (r <= 2).
4. Theorems 1 and 2 directly from the definitions for 29 pairs (p, r), p = 5..43, with the valuations of the three differences.
5. The valuations of S_J(p^r) - eps p S_J(p^(r-1)) (Remark 6.2).
Each check raises an AssertionError if it fails.

## Command

    python3 verify.py

## Expected output (run on 18 Dec 2026; under 1 s on a laptop; exit code 0)

```
[1] Lemmas 2.1-2.4 (exact identities; Lemma 2.2 for M <= 25, Lemma 2.3 for N <= 30, the C and J forms for odd n <= 61, the full-sum form for odd n <= 41): True
[2] Lemmas 3.1-3.4 and (3.1) for p = 5..43: True
[3] Lemma 4.1 (four parameter sets) and Lemma 5.1 for (p, r) in [(5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (11, 1), (11, 2), (13, 1), (13, 2)] : True
[4] Theorems 1 and 2 from the definitions in all 29 cases; columns p, r, v_p(D^C_r), v_p(D^S_r), v_p(D^J_r) (capped at 4r+2):
     (5, 1, 4, 4, 4)
     (5, 2, 8, 8, 8)
     (5, 3, 12, 12, 12)
     (5, 4, 16, 16, 16)
     (7, 1, 6, 5, 5)
     (7, 2, 9, 9, 9)
     (7, 3, 13, 13, 13)
     (11, 1, 4, 4, 4)
     (11, 2, 8, 8, 8)
     (11, 3, 12, 12, 12)
     (13, 1, 4, 4, 4)
     (13, 2, 8, 8, 8)
     (13, 3, 12, 12, 12)
     (17, 1, 4, 4, 4)
     (17, 2, 8, 8, 8)
     (19, 1, 4, 4, 4)
     (19, 2, 8, 8, 8)
     (23, 1, 4, 4, 4)
     (23, 2, 8, 8, 8)
     (29, 1, 4, 4, 4)
     (29, 2, 8, 8, 8)
     (31, 1, 4, 4, 4)
     (31, 2, 8, 8, 8)
     (37, 1, 4, 4, 4)
     (37, 2, 8, 8, 8)
     (41, 1, 4, 4, 4)
     (41, 2, 8, 8, 8)
     (43, 1, 4, 4, 4)
     (43, 2, 8, 8, 8)
[5] J full sums: p, r, v_p(S_J(p^r) - eps p S_J(p^(r-1))) (capped at 4r+2):
     (5, 1, 3)
     (5, 2, 6)
     (7, 1, 3)
     (7, 2, 6)
     (11, 1, 3)
     (11, 2, 6)
     (13, 1, 3)
     (13, 2, 6)
     (17, 1, 3)
     (19, 1, 3)
```
