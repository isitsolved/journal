# Swisher's (G.3) supercongruence for primes p = 1 (mod 4)

Files:
- `note.pdf`, `note.tex`: the note (first line of Swisher's (G.3), with the leading term lambda_p modulo p^(4r+1); references are inline in `note.tex`).
- `verify.py`: standalone exact verification (Python 3.8+, standard library only).
- `verify_output.txt`: the output of the command below (plain run, without --selftest-gamma).

What `verify.py` checks, in exact rational arithmetic, with Gamma_p computed from its defining product (block evaluation for large arguments, compared with the plain product by `--selftest-gamma`):
1. identity (1) as a polynomial identity (degree <= 6 in each variable, checked on a 9 x 9 grid, so this proves it);
2. the Taylor expansion (3) through degree 4 for n = 0..12;
3. Lemma 3.1 (V = 1 - 2p^2 C X^3 mod p^4) and Lemma 3.2 (R = J_h(pX) V) at 7 points, p = 5, 13, 17;
4. Proposition 4.1 (Q_M constant mod p^5, with the stated value) for M = 0, 1, 2 at 5 points, p = 5, 13, 17;
5. Remark 1.1 (Bernoulli form of lambda_p) for the 37 primes p = 1 mod 4 below 400, and that lambda_p is nonzero mod p for all of them;
6. Theorem 1 from the definitions: v_p(D_r) >= 4r and D_r/p^(4r) = lambda_p (mod p), for p = 5, 13 (r <= 3) and p = 17, 29, 37, 41 (r <= 2);
7. Remark 5.1 (D_r = p^4 D_(r-1) mod p^(5r-1)), which the note does not prove, for the same pairs;
8. Remark 5.2 (numerical only): Gamma_p(1/2) Gamma_p(1/4)^2 = a + b i (mod p^12) with a^2 + b^2 = p, for the 14 primes p = 1 mod 4 below 120;
9. a negative control: with the opposite sign of the constant, (G.2) fails mod p^4.
The program exits with code 1 if any check fails. With the flag --selftest-gamma it also compares the block evaluation of Gamma_p with the plain product (one extra line).

## Command

    python3 verify.py

About 2 seconds on a laptop. Expected output: `verify_output.txt` (41 PASS lines, one INFO line, exit code 0; run on 18 Dec 2026).
