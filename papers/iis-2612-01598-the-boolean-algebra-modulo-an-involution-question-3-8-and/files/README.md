# The Boolean algebra modulo an involution: homotopy type and Cohen-Macaulayness

Files attached to this paper:
- note.pdf, note.tex: the paper (build: latexmk -pdf note.tex).
- verify.py: standalone exact check (Python 3 standard library only).
- default_run.txt: output of the default command below.
- w0-n8-n9.txt: output of python3 -I verify.py --w0 8 and --w0 9 (5 s and 95 s on one core).
- README.md: this file.

What the script checks: for every open interval (a, b) of B_n / pi with rank length at least 2 (bottom and top
included) it computes the reduced integral homology of the order complex exactly. It forms the integer boundary
matrices, cancels pairs of cells joined by a +-1 entry, and takes the Smith normal form of the remainder. It then
compares the result with Theorem 3 of the note. For the long element w0 it also compares the whole complex with
Conjecture 3.5 of Hallam-Machacek as printed (n >= 6). It reports the Cohen-Macaulay property over Q, F_3 and F_2,
read off from the integral homology of all intervals. The default run covers w0 for n = 2..7 and every involution
type ((1 2)(3 4)...(2s-1 2s), s >= 1) for n <= 6. Homology computations are evidence for small n; the theorems
are proved in the note.

Command (under one second):

    python3 -I verify.py

Output (exit code 0):

```
w0 n=2: 1 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
w0 n=3: 5 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
w0 n=4: 17 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_2 = Z; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
w0 n=5: 67 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_3 = Z; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
w0 n=6: 216 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_3 = Z/2; torsion primes [2]; Cohen-Macaulay over Q True, F_3 True, F_2 False
  Conjecture 3.5 as printed, n=6: H_3 = Z/2; agrees with computation: True
w0 n=7: 744 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_4 = Z/2; torsion primes [2]; Cohen-Macaulay over Q True, F_3 True, F_2 False
  Conjecture 3.5 as printed, n=7: H_4 = Z/2; agrees with computation: True
s=1 transpositions n=2: 1 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=1 transpositions n=3: 5 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=1 transpositions n=4: 22 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=2 transpositions n=4: 17 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_2 = Z; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=1 transpositions n=5: 86 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=2 transpositions n=5: 67 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_3 = Z; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=1 transpositions n=6: 310 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex acyclic; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=2 transpositions n=6: 243 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_4 = Z; torsion primes none; Cohen-Macaulay over Q True, F_3 True, F_2 True
s=3 transpositions n=6: 216 intervals of rank length >= 2, 0 mismatches with Theorem 3; whole complex H_3 = Z/2; torsion primes [2]; Cohen-Macaulay over Q True, F_3 True, F_2 False
all checks passed
```
