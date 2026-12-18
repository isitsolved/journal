# Dwork-type refinements of Van Hamme's (K.2) supercongruence

Files attached to this paper:
- `note.pdf`, `note.tex`, `refs.bib`: the paper (proofs of Conjectures 5.1 and 5.3 of Li and Wang, arXiv:2612.20892).
- `verify.py`: standalone exact verification (Python 3.8+, standard library only).
- `vanhamme-k2-lean.zip`: Lean 4 project (Lake library `Supercongruences`, Lean v4.33.1, Mathlib v4.33.1).
- `README.md`: this file.

What `verify.py` checks, in exact arithmetic (integers, fractions, residues modulo prime powers):
1. Conjectures 5.1 and 5.3 directly for 33 pairs (p, r): p = 5 (r <= 5), 7 (r <= 4), 11 and 13 (r <= 3), 17..47 (r <= 2).
2. Identity (2.1) for N = 1..30, and the WZ relation and G(n,0) on a 10 x 10 grid.
3. Congruence (2.3): p^(2r-2) T_r = T_1 = -4 eps E_(p-3) (mod p).
4. Identity (3.1): S(n) = 32 n c_n B_(2n)(n - 1/2) for n = 0..30.
5. For p = 5, 7 (r = 1, 2) and p = 11 (r = 1): the interpolation series V built as in the proof of Lemma 3.3,
   modulo p^M, and every step of the proof of Theorem 2: V_k = 0 mod p^3 (k >= 1), V(a) = U(pa)/((p-1)!)^a,
   V(X)V(-X) = 1, (3.3), (3.4), (3.5), the double roots of D_L, Q_L = p^2 kappa (mod p^3) with kappa independent
   of L, kappa/4 = -E_(p-3) (mod p), and (3.6).
Each check raises an AssertionError (or prints a nonzero failure count) if it fails.

## Command

    python3 verify.py

## Expected output (run on 18 Dec 2026; about 7 s on a laptop; exit code 0)

```
[1] Conjectures 5.1 and 5.3 checked directly for 33 pairs (p, r), p = 5..47: 0 failures
[2] identity (2.1) for N = 1..30: True; WZ relation and G(n,0) on a 10 x 10 grid: True
[3] p^(2r-2) T_r = T_1 = -4 eps E_(p-3) mod p for p = 5,7 (r <= 3) and 11,13,17 (r <= 2): True
[4] identity (3.1) S(n) = 32 n c_n B_2n(n - 1/2) for n = 0..30: True
[5] p = 5: V, R, (3.3)-(3.6), double roots, Q_L = p^2 kappa mod p^3 for r in (1, 2) (modulo p^10): all hold; kappa = 4 mod p, kappa/4 = -E_(p-3) mod p
[5] p = 7: V, R, (3.3)-(3.6), double roots, Q_L = p^2 kappa mod p^3 for r in (1, 2) (modulo p^9): all hold; kappa = 1 mod p, kappa/4 = -E_(p-3) mod p
[5] p = 11: V, R, (3.3)-(3.6), double roots, Q_L = p^2 kappa mod p^3 for r in (1,) (modulo p^8): all hold; kappa = 4 mod p, kappa/4 = -E_(p-3) mod p
total time 7.5 s
```

The total time varies by machine; everything else is deterministic.

## Lean project

Unzip `vanhamme-k2-lean.zip` into an empty folder, then run `lake exe cache get` and `lake build`.
What it proves and what it only checks at instances is stated at the end of Section 4 of the note: identity (3.1)
for every n (`Supercongruences.vanHamme_transform`); the WZ relation, the value G(n,0) and the finite double
telescoping from the proof of Lemma 2.1; identity (2.1) for 1 <= N <= 30; Theorems 1 and 2 at the ten pairs
p = 5, 7 (r <= 3) and p = 11, 13 (r <= 2). No sorry, no native_decide, no axioms beyond propext, Classical.choice
and Quot.sound.
