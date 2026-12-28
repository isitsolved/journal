# Adversarial review · Mission 012

**Disposition** — The corrected manuscript survived the internal tests below. This is AI-assisted mathematical work. The review is independent at the level of fresh contexts and separately implemented derivations. The reviewers share a model family and source material. Human peer review remains outstanding.

## Review record

* The [corner analysis](reports/corner.md) starts at the metric and root identities. It supplies an exterior quadratic factorization and a two-radius upper bound for the residue ratio. [verify_corner.py](verify_corner.py) checks 33 symbolic identities and rational signs.
* The separate [ring derivation](reports/ring.md) uses reciprocal length normalization. [verify_ring.py](verify_ring.py) checks elimination, the cutoff, the sharp limit and the unfactored witness. [The extension](reports/extension.md) and [verify_extension.py](verify_extension.py) give a polynomial repair and an alternate rational derivative. They include exact real-root counts for the witness.
* The [numerical reviewer](reports/grid.md) reconstructed the published checks, isolated the horizon roots, enclosed the 906 suprema and found a distinct failing geometry with mass and spin both one. This reviewer used a partial-fraction expansion, separate from the paper's factorization.
* A [fresh-context falsification reviewer](reports/adversarial.md) was tasked explicitly with overturning the conclusions. The reviewer checked the source equations, signs, limiting windows, monotonicity, sharpness and repairs. [adversarial.py](adversarial.py) uses exact fractions without symbolic libraries. It reconstructs the ring residues, supplies the second all-angle example with spin below the mass and brackets both limiting endpoints. The reviewer inspected the numerical certificate logic and did not personally rerun all mesh points.
* In the final integration, [identities.py](identities.py) checks both metric routes with a free azimuth shift, reduces identities modulo the root relation and checks the mass-one discriminant. [windows.py](windows.py) uses a separate quartic division. [replay.py](replay.py) rechecks every saved envelope and curve bracket independently of the search. [atlas.py](atlas.py) repeats the counts using integer discriminants. The [run record](verified.txt) includes the results.

Notation in the supporting reports is local. In particular `K` can denote the positive inner residue magnitude in the window routines and the signed quadratic coefficient in the paper. In the ring report the pair \(c,h\) corresponds to \(C/L,K/L\) in the paper, and its quadratic constant equals \(J/L^2\).

## Attempts to break the argument

| Challenge | Resolution | Status |
|---|---|---|
| Wrong sign between the horizons | Invert the time–azimuth block, then pull back the metric with an arbitrary azimuth shift. The \(\Delta\) sign reverses the ratio test. The equatorial test in the cancelled margin has the same orientation on both sides. | Reproduced |
| A hidden axis or horizon failure | The latitude correction is nonnegative. Use advanced or retarded charts where residues match. At the corner the normal is evaluated only above the inner endpoint. | Extended |
| A negative exterior term in (E4) | An intermediate coefficient was inconsistent with the secant slope. In the final quotient the bracket is \(m+(r-u)(D-E)\), with slope at \(v\) of the full quotient equal to \(m+(v-u)(D-E)\). Expansion and a separate factorization check this correction. | Extended |
| A ring failure in the published sample range | Impossible by the uniform cutoff. The unqualified claim after (E5) fails at \((2,4,5)\) and \((4,22,23)\). A direct 65-digit evaluation also fails at \(M=a=1,\Lambda=3/20,r=1/4\). | Discrepancy identified |
| A negative quadratic vertex outside the allowed radial interval | When \(K<0\) the vertex lies below \(u/2\). Both positive roots of the quadratic, when distinct, lie below \(u\). | Extended |
| An artifact of spin above the mass | The second witness has \(\lvert a\rvert/M\) about 0.83906 and \(\Lambda M^2\) about 0.13474. | Discrepancy identified |
| A nonunique or tangential transition | In (9) one side is strictly increasing with positive derivative and the other has strictly negative derivative. A second expression checks the signs at 100 pairs of rational abscissae. | Extended |
| A false continuum floor due to coarse sampling | The proposed Kerr ratio passes all 906 points. Two exact exterior radii at a different in-box geometry give \(\varsigma_{\max}\le22/17\). The global infimum is one. | Discrepancy identified |
| A numerical extrapolation at a singular endpoint | The perturbation is nonuniform near \(u\). An independent rational enclosure gives the limiting upper endpoint 4.762962105875536. A step of \(10^{-4}\) explains how 4.86 can occur. The actual step is unknown. | Discrepancy identified |
| A misleading correction of the field problem | The polynomial derivative preserves finite residues but grows at infinity. The rational variant adds complex poles. Both are geometric constructions outside the stipulated family. | Extended |

## What the certificates establish

The mathematical conclusions use algebra and inequalities shown in the paper. A computer algebra check of an identity cannot establish the hypotheses of an inequality. The proof gives each denominator sign and treats the cancelled horizon values separately. The code checks identities, rational examples, numerical enclosures and finite-grid coverage. There is no formal proof-assistant verification.

For the lower witness of a residue bracket the replay uses de Casteljau subdivision and requires positive lower bounds on all Bernstein coefficients on every accepted interval. It fails closed on ambiguity at maximum depth. An upper witness needs only two conflicting constraints with correctly ordered radii. The program also checks that the exported decimal intervals contain the rational bounds, and that every point on the reconstructed corner grid appears exactly once.

## Remaining review risks

1. The public items do not identify a unique ring mesh or the 13 coordinates. The count can be reconstructed with two distinct grids. Only the authors could confirm exact identity unless their files become public.
2. Strict level-surface causality uses the exact background and a prescribed time orientation. The conformal diagram supplies the corner label. No conclusions about a nonlinear extension past the Cauchy horizon follow.
3. Simple horizon residues cease to define the same construction at coincident roots. The limiting arguments leave rescaled degenerate coordinates outside the claim.
