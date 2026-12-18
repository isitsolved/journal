# A proof of Swisher's (K.3) supercongruence

Files:
- `note.pdf`, `note.tex`: the paper (Swisher's (K.3), Conjecture 5.2 of Li and Wang, arXiv:2612.20892, with a Bernoulli-number refinement and a sharper form, Theorem 3; references are inline in `note.tex`).
- `verify.py`: standalone exact verification (Python 3.8+, standard library only).
- `swisher-k3-lean.zip`: a Lean 4 project (Lean v4.33.1, Mathlib v4.33.1, library `SwisherK3`). It proves Lemmas 2.1 and 2.2 for all arguments, and Theorem 1, Conjecture 1 and Corollary 2 only at the 29 checked instances of Section 6, by exact arithmetic in the Lean kernel; Sections 3, 4, 7 and 8 are not formalized. No `sorry`, no `native_decide`, no axioms beyond `propext`, `Classical.choice`, `Quot.sound`. Build: unzip, then `lake exe cache get` and `lake build`.

What `verify.py` checks, in exact arithmetic (fractions and residues modulo prime powers):
1. The WZ relation of Lemma 2.1 as the polynomial identity P(m,k) = 0, on an 8 x 8 grid (P has degree <= 6 in m and <= 4 in k, so this proves it), and the relation itself for m <= 10, -3 <= k <= 2m+7, with F0(m,0) = A(m), G0(0,k) = 0, F0(m,k) = 0 for k >= 2m+2.
2. Lemma 2.2, F(n) = n C_n^3 (2T_n - 3), and F(n) = sum_k G0((n+1)/2, k), for odd n <= 61.
3. Every numbered congruence of Sections 3 and 4 ((3.1), (3.2), Lemma 3.3 with the product formula for R, the expansion of P_j, both parts of (3.3), Lemma 3.4, and (4.1)), for p = 5, 7 (r <= 3) and p = 11, 13 (r <= 2).
4. Theorem 1 directly from the definition of F for 29 pairs (p, r), p = 5..43; v_p(D_r) = 4r and D_r / p^(4r) = eps^r B_(p-3)/4 (mod p).
5. v_p(D_r - eps^(r-1) p^(4r-4) D_1) for the same pairs (Remark 4.2 and Theorem 3).
6. Lemma 7.1: identity (7.1) with its telescoping certificate for N <= 30, a_n = sigma_n C_n, and (7.2) for odd n <= 61.
7. Section 7 for p = 5, 7 (r <= 3) and p = 11, 13 (r <= 2), with the series L truncated beyond the moduli used: the coefficient valuations and parity of Lemma 7.2, -6 gamma = p^2 H_2(p) mod p^kappa, (7.4), the double roots of Lemma 7.4 for L <= 4, (7.5), a_m = 1 mod p^3, (7.7), the exact formula for D_r, Theorem 3 modulo p^(6r-delta), the comparison with D_1, and lambda_p = B_(p-3)/4 mod p; for p = 7, 11, 13 also Corollary 4 (Sun's (2.23) at n = p^(r-1): the left side = eps lambda_p mod p^(2r), and lambda_p = 3H_2(p)/(8p) = -3H_(p-1)/(4p^2) mod p^2).
Each check raises an AssertionError if it fails.

## Command

    python3 verify.py

## Expected output (run on 18 Dec 2026; under 1 s on a laptop; exit code 0)

```
[1] P(m,k) = 0 on the 8 x 8 grid (degree <= 6 in m and <= 4 in k, so P = 0); WZ relation, F0(m,0) = A(m), G0(0,k) = 0, F0(m,k) = 0 for k >= 2m+2, m <= 10: True
[2] F(n) = sum_{k=1}^{n+1} G0((n+1)/2, k), G0((n+1)/2,1) = -n C_n^3 and F(n) = n C_n^3 (2T_n - 3) for odd n <= 61: True
[3] (3.1), (3.2), Lemma 3.3, the expansion of P_j, both parts of (3.3), Lemma 3.4 and (4.1) for (p, r) in [(5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (11, 1), (11, 2), (13, 1), (13, 2)] : True
[4] Theorem 1 from the definition of F: v_p(D_r) = 4r and D_r/p^(4r) = eps^r B_(p-3)/4 (mod p) in all 29 cases (p = 5..43): True
[5] p, r, v_p(D_r), D_r/p^(4r) mod p, v_p(D_r - eps^(r-1) p^(4r-4) D_1):
     (5, 1, 4, 4, None)
     (5, 2, 8, 4, 9)
     (5, 3, 12, 4, 13)
     (5, 4, 16, 4, 17)
     (7, 1, 4, 1, None)
     (7, 2, 8, 6, 10)
     (7, 3, 12, 1, 14)
     (11, 1, 4, 10, None)
     (11, 2, 8, 1, 10)
     (11, 3, 12, 10, 14)
     (13, 1, 4, 11, None)
     (13, 2, 8, 11, 10)
     (13, 3, 12, 11, 14)
     (17, 1, 4, 1, None)
     (17, 2, 8, 1, 10)
     (19, 1, 4, 1, None)
     (19, 2, 8, 18, 10)
     (23, 1, 4, 2, None)
     (23, 2, 8, 21, 10)
     (29, 1, 4, 14, None)
     (29, 2, 8, 14, 10)
     (31, 1, 4, 12, None)
     (31, 2, 8, 19, 10)
     (37, 1, 4, 19, None)
     (37, 2, 8, 19, 11)
     (41, 1, 4, 18, None)
     (41, 2, 8, 18, 10)
     (43, 1, 4, 7, None)
     (43, 2, 8, 36, 10)
[6] Lemma 7.1: (7.1) with its certificate for N <= 30; a_n = sigma_n C_n and (7.2) for odd n <= 61: True
    p = 5, r <= 3: v_p(gamma) = 3, lambda_p mod p = 4 = B_(p-3)/4 mod p
    p = 7, r <= 3: v_p(gamma) = 3, lambda_p mod p = 6 = B_(p-3)/4 mod p
    p = 11, r <= 2: v_p(gamma) = 3, lambda_p mod p = 1 = B_(p-3)/4 mod p
    p = 13, r <= 2: v_p(gamma) = 3, lambda_p mod p = 11 = B_(p-3)/4 mod p
[7] Section 7: L in p^3 Z_p<X>, odd, j u_j = 0 mod p^kappa (j >= 5), -6 gamma = p^2 H_2(p) mod p^kappa, (7.4), the double roots of Lemma 7.4, (7.5), a_m = 1 mod p^3, (7.7), the exact formula for D_r, Theorem 3 modulo p^(6r-delta), the comparison with D_1, and Corollary 4 (Sun's (2.23) at n = p^(r-1), p >= 7): True
total time 0.7 s
```

The total time varies by machine; everything else is deterministic.
