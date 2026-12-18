# Four congruences of Sun's Conjecture 22 for every n

Files:
- `note.pdf`, `note.tex`: the paper (13 pages). Theorem 1.1: Sun's congruences (2.15) and (2.17) hold for every prime p >= 5 and every n >= 1. (2.21) holds for every p >= 5 and every odd n. (2.23) holds for every p >= 7 and every odd n. Sun's statements are from Nanjing Univ. J. Math. Biquarterly 36 (2019), Conjecture 22. This includes the n where p divides n, the binomial coefficient of the normalisation, or both.
- `verify.py`: a standalone exact verification (Python 3.8+, standard library only). It checks every lemma of the note, the exact formulas (6.1)-(6.3), and Sun's four statements from their definitions.

What `verify.py` checks, in exact rational arithmetic:
1. Lemmas 2.1 and 2.2 (exact identities) for m <= 40 and odd n <= 61.
2. Lemmas 3.1 and 3.3 for every prime 5 <= p <= 97. Lemma 3.2 for p <= 13 and odd multiples N < 40p of p.
3. Lemmas 4.1-4.4, for p = 5, 7, 11, 13:
   - the series T and R (truncated, error of valuation above 25), their shapes, and their values at integers and half-integers;
   - the closed forms of Lemma 4.4 for p <= 17, N <= 15.
4. Proposition 5.2, Lemmas 5.3, 5.4 (every cutoff M) and 5.6, and the slope in Remark 6.2, coefficientwise. This covers 12 pairs (p, L), including cutoffs L divisible by p (L = 5, 10 at p = 5; L = 7 at p = 7) and cutoffs with several prime factors.
5. The evaluation-point statements of Section 6 and the exact formulas (6.1)-(6.3), at 86 pairs (p, n) with p <= 13:
   - n = 45, 50, 75 at p = 5 and n = 49, 63 at p = 7;
   - all 13 odd cases in the grid where p divides binom(n-1,(n-1)/2).
6. Sun's (2.15), (2.17), (2.21) and (2.23) from the definitions, for 5 <= p <= 23 and pn <= 300.

Each check raises an AssertionError if it fails.

## Command

    python3 verify.py

## Expected output (run on 18 Dec 2026; about 5 s on a laptop; exit code 0)

```
[1] Section 2 (Lemmas 2.1, 2.2; m <= 40, odd n <= 61): True
[2] Section 3 (Lemmas 3.1, 3.3 for primes 5..97; Lemma 3.2 for p <= 13, N < 40p): True
[3] Section 4 (Lemmas 4.1-4.4; series for p = 5, 7, 11, 13; half-integer identities p <= 17, N <= 15): True
[4] Section 5 (Proposition 5.2, Lemmas 5.3, 5.4, 5.6, Remark 6.2, coefficientwise) for (p, L) in [(5, 1), (5, 2), (5, 3), (5, 5), (5, 6), (5, 10), (7, 1), (7, 2), (7, 6), (7, 7), (11, 2), (11, 3)] : True
[5] Section 6 (evaluation-point lemmas, exact formulas (6.1), (6.2), (6.3), Theorem 1.1) at 86 pairs (p, n); p | n in 19 of them; p | binom(n-1,(n-1)/2) in [(5, 7), (5, 9), (5, 17), (5, 19), (5, 27), (5, 29), (5, 45), (7, 9), (7, 11), (7, 13), (7, 63), (11, 13), (11, 15)]: True
[6] Sun's (2.15), (2.17), (2.21), (2.23) from the definitions, 5 <= p <= 23, pn <= 300: {'2.15': 197, '2.17': 197, '2.21': 101, '2.23': 71} : True
all checks passed in 4.8 s
```

## Build

    pdflatex note.tex && pdflatex note.tex

## Status

Produced with AI assistance and not yet reviewed by a human. Two blind GPT runs proposed the argument, and a Claude writer re-derived every step. Separately, a Claude referee read both runs and an adversarial numeric checker tested them; both reported no gap (130 claims, 9,321 exact checks, 0 failures).

Read levels for the prior art in the introduction:
- Pineda Montoya, hexagonmath 2612.00907: full text, read by a reader agent.
- Mao-Wen, arXiv 1910.00779: theorem statement.
- Mao-Sun, arXiv 2109.09877: theorem statement.
- Guo-Zudilin, arXiv 2001.02311, and Guo, arXiv 1910.07551: intro and theorems.
- Sun, Sci. China Math. 2011: Theorem 1.1.
- Z.-H. Sun, Discrete Appl. Math. 2000: cited through another paper; not read.
- Hu-Mao (Ramanujan J. 2017), Hu's thesis and Sun's 2021 book: not reachable.
