# Circle depth: a 75-point set giving Pi(n) <= 16 ceil(n/75) - 1

Files
- `note.pdf`, `note.tex`, `refs.bib`: the paper (pdfLaTeX + BibTeX, standard packages only).
- `points.json`: the 75 points, `{"points": [[x, y], ...]}`, integer coordinates. Indices in the JSON files start at 0;
  point `i` in the JSON is p_(i+1) in the paper.
- `certificate.json`: `k` (= 16), `normals` (one integer vector N_i per point, the tangent directions of the paper's
  Section 3), and `witnesses`, one entry per pair: `[i, j, "tangent", target]` (condition (T) of the blow-up lemma, the
  circle through the other point tangent at `target` to the line normal to N_target) or `[i, j, "diameter"]`
  (condition (C) with the circle on p_i p_j as diameter).
- `verify.py`: standalone exact verifier (Python 3, standard library only, integer and rational arithmetic).
- `metadata.json`: draft metadata for filing.

What the verifier checks
1. Points are distinct and integral.
2. General position: no three collinear (orientation determinants), no four cocircular (distinct pencil thresholds).
3. The circle depth of all 2775 pairs (points on the circle count as inside), the maximum D and the depth profile.
4. Every certificate witness: a tangent witness has no other point on its circle and at most k - 1 = 15 points strictly
   inside; a diameter witness has at most k - 2 = 14 other points in the closed disk.
5. The form of the hypothesis in Section 5.1 of arXiv:2611.19600: every pair of maximum depth has a tangent witness that
   encloses exactly D points, and no point is the target of more than two such arcs.

Command (about 3 seconds on a laptop)

    python3 verify.py points.json certificate.json

Expected output (pasted from the run used for the paper)

```
points: 75, distinct integer coordinates, max |coordinate| = 973602
general position: no three collinear, no four cocircular
pairs: 2775, maximum circle depth D = 15
depth profile (depth: pairs): 0: 219, 1: 210, 2: 201, 3: 198, 4: 183, 5: 180, 6: 177, 7: 174, 8: 171, 9: 165, 10: 159, 11: 153, 12: 147, 13: 147, 14: 144, 15: 147
certificate with k = 16: 2397 tangent witnesses, 378 diameter witnesses, all valid
pairs of maximum depth 15: 147 arcs, each enclosing exactly 15 points; 75 targets, 72 of them targets of two arcs, none of more
(D + 1)/n = 16/75; k/n = 16/75 = 0.213333 < 3/14 = 0.214286: True
conclusion via the blow-up lemma: Pi(75m) <= 16m - 1 for every m >= 1
```

The verifier stops with an AssertionError naming the failing item if any check fails.
