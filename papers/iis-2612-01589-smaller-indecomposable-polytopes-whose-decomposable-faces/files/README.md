# Smaller indecomposable polytopes whose decomposable faces are exactly the three-faces

Files:
- `note.pdf`, `note.tex`, `refs.bib`: the paper.
- `P5_31.json`: the 5-polytope (integer inequalities `A x <= b` and its 31 vertices, exact).
- `P4_13.json`: the 4-polytope (integer inequalities and its 13 vertices, exact rationals as "p/q").
- `R4_control.json`: control, Pineda-Villavicencio's polytope R_4 (expected D(P) = {2,3}, so it reports FAIL).
- `verify.py`: standalone exact verifier (Python 3.8+, standard library only).

What `verify.py` does, in exact rational arithmetic: enumerates the vertices from all d x d subsystems and
checks them against the listed vertices; builds the face lattice from the facets; decides indecomposability of
every face of dimension >= 2 by two independent criteria (compatible parameter vectors, Lemma 2.3(iii) of
arXiv:2612.14887, and the edge-weight criterion of Kallay / Przeslawski-Yost) and asserts that they agree;
reports D(P) and PASS when P is indecomposable with D(P) = {3}.

## Commands

    python3 verify.py P5_31.json P4_13.json
    python3 verify.py R4_control.json

## Expected output (run on 18 Dec 2026, about 1 s in total; exit code 0)

```
P5_31.json: the 31 listed vertices are exactly the computed vertices
P5_31.json: d = 5, 11 inequalities
  f-vector (31, 87, 94, 47, 11)
  2-faces: 94, indecomposable: 20
  3-faces: 47, indecomposable: 0
  4-faces: 11, indecomposable: 2
  5-faces: 1, indecomposable: 1
  P indecomposable: True (both criteria agree on all 153 faces of dimension >= 2)
  D(P) = {3}
  PASS (0.9 s)
P4_13.json: the 13 listed vertices are exactly the computed vertices
P4_13.json: d = 4, 8 inequalities
  f-vector (13, 29, 24, 8)
  2-faces: 24, indecomposable: 10
  3-faces: 8, indecomposable: 0
  4-faces: 1, indecomposable: 1
  P indecomposable: True (both criteria agree on all 33 faces of dimension >= 2)
  D(P) = {3}
  PASS (0.1 s)
```

Control (exit code 1, as expected):

```
R4_control.json: d = 4, 15 inequalities
  f-vector (35, 80, 60, 15)
  2-faces: 60, indecomposable: 0
  3-faces: 15, indecomposable: 0
  4-faces: 1, indecomposable: 1
  P indecomposable: True (both criteria agree on all 76 faces of dimension >= 2)
  D(P) = {2, 3}
  FAIL (0.5 s)
```

Timings vary by machine; everything else is deterministic.
