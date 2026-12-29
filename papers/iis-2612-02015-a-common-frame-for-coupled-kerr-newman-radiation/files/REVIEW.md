# Independent adversarial review · Mission 013

**Disposition** · Ready for human review with the scope restrictions below. This is internal AI review. The reviewers used fresh contexts, with separate derivations and implementations. They share a model family, the source literature and in places the same mathematics libraries. They are not independent human referees. The review was directed at the results and code, and the paper incorporates their corrections.

## What was challenged

Three initial work streams reconstructed the radiative equations, separated systems and numerical matching. Four additional reviewers tried to break the central claims. Their reports are attached unabridged apart from local path adjustments.

### 1 · Does the frame actually regularize physical variables?

[Field audit](review/field/audit.md) · [direct ray argument](review/field/ray.md) · [independent symbolic code](review/field/independent.py)

The reviewer attacked the sign of the azimuth shift, conformal determinant, boost weights, smoothness at zero charge, elimination at an exterior zero and the status of the six-field system. The independent inverse-metric calculation recovered the squared characteristic cone. At Q = 71/73 and a = 12/73 the outer horizon is at 85/73, while the offending factor vanishes at 20164/15987 on the equator.

**Revision.** Keep derivative auxiliaries and mark the principal rank bound explicitly. Use division only near infinity where justified. Include a direct conormal bootstrap and the separate Maxwell subtraction. No claim of six-component time evolution, general metric inversion or physical flux from phantom variables survives.

### 2 · Can a false wave pass the endpoint criterion?

[Series audit and full proof](review/leaver/leaver.md) · [recurrence checks](review/leaver/check.py)

The initial target was an equivalence off the cut. The reviewer checked sector coverage, the direction of integration, the inner residue shift and the nonintegrable endpoint cases. The proof uses a translation-invariant domain and a moving Cauchy circle, avoiding an unjustified boundary Fourier integral. For our projected pair the reviewer obtained distinct ordinary and absolute thresholds, exact borderline examples and a continuation to small rotation. A separate direct charged recurrence was tested through index 131071. Its finite values are diagnostics. The proof depends on estimates uniform on closed angular sectors and the existence of an analytic horizon germ.

**Revision.** Restrict the equivalence to the slit plane. On the cut label the projection, branches and polynomial exception precisely. Nothing here forces a one-sided outgoing solution to be polynomial without an extra condition such as reality of the radial germ and coefficients.

### 3 · Do the interval certificates bound the actual infinite problem?

[Numerical audit](review/num/REVIEW.md) · [replay](review/num/replay.txt) · [scalar cross-check](review/num/dch_crosscheck.py)

The reviewer checked transfer order, derivative bounds on the infinite tail, recurrence indexing, the right preconditioner and uniqueness beyond its smaller invariant ball. All twelve certificates replayed. The separate scalar implementation uses the centers as inputs, the original spectral coordinate and two oblique rays. It also checks the distance of the eliminated radial pole from the real line for each box. Its tiny residuals alone cannot certify a root.

**Revision.** Require the angular derivative bound explicitly. Keep the poorly conditioned real-grid trials, including the failed degree-20 Newton iteration. The enclosures establish simple local roots in the specified separated problem. A common center is insufficient to infer exact spin equality.

### 4 · Does the spin map fail when its determinant vanishes?

[Spin audit](review/spin/review.md) · [independent polynomial substitution](review/spin/check.py)

This reviewer was asked to overturn the proposed map. The checker takes the generated coefficients as candidate data, undoes the change of frame, and verifies both differential equations, the determinant, horizon congruences and infinity limits as physical polynomial identities. It independently tests the parameters on boxes larger than the certified ones. The checker does not independently generate the candidate map or redo the ball integration.

**Revision.** Credit the previous gravitational identity to Kubota, Kyutoku and Motohashi. Use the signed angular chart. Compare boundary multipliers instead of relying on invertibility. At a nonresonant determinant zero both image lines are nonzero and coincide, excluding a match. Do not extrapolate to Matsubara resonances. The additional rank argument is conditional on identical continuation paths for the two spins.

## What could still change the conclusions

1. A mismatch between the published radiative equations and the full physical perturbation problem would affect physical interpretation. We took the former as input.
2. A different prescription on the frequency cut or a singular projection can change which functions are tested and which thresholds apply.
3. Ball arithmetic and exact symbolic arithmetic depend on software correctness. The interval proof also depends on analytic bounds implemented by hand. The second numerical solver does not constitute an independent interval proof.
4. The separation and gauge conventions, stationary phase proof in §17 and connection coefficient normalization in §20 merit particular human scrutiny. The general coefficient proposition is a direct normal-order test with a restricted ansatz. No global matrix classification has been independently established.
5. Priority is provisional. In particular an announced companion to the TS work could overlap the polynomial implementation. No result here implies mode completeness, metric reconstruction or black-hole stability.
