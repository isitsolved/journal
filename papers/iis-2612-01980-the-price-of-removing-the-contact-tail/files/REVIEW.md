# Adversarial review of Mission 009

Internal review record · 27 December 2026

## Decision

The principal mathematical results survived the internal challenges described below. The strongest result is the quadratic growth order in the precise class on pages 2–3. An application to the full gravitational amplitude remains conditional. A claim that all gravitational positivity bounds fail to isolate coefficients would go beyond the proofs.

Three AI reviewers worked from fresh contexts on separate challenges. They could read the same local papers and returned calculations and objections to the lead agent. The lead agent integrated those materials, made the corrections and wrote this report. A reviewer who developed an alternative construction also checked parts of its exposition. Separate derivations, tests and review passes reduce the risk of a shared mistake. Model errors can still be correlated. There has been no independent human review or formal proof verification.

| Finding | Classification | Basis |
|---|---|---|
| Single-mass identity, finite cancellation with multiple widths | Reproduced | Integer expansion, exact determinants, constructive proof |
| A bounded-cost limit in the original all-harmonic class | Extended | Ruled out by the resolvent and dilation inequalities |
| Optimal growth order of projected cost | Extended | Matching lower and upper rates, with unequal constants |
| Fixed-width hierarchy with changed energy denominators | Extended | Explicit triangular pivots and a positive final term |
| Fixed-mass instability of the absolute contact tail | Extended | Translation zero and Newton recurrence |
| Missing factor in a preliminary 009 layer estimate | Discrepancy identified | Corrected before delivery |
| Fixed-width comparison at degree eight | Extended | Both-cut sign proof and ball estimates under a declared coefficient model |

No discrepancy in Dong or in the principal results of Mission 008 was established.

## Review A · Contact algebra, construction and limit

**Challenge.** A vanishing finite moment matrix could reflect a shared expansion error, loss of rank at a special mass ratio, an illegal zero-radius window or moments extrapolated beyond the interpolation grid.

* A separate integer expansion uses Kronecker substitution for the mass and inverse energy. It gives zero in each of the five coefficients of the single-mass identity. It tests the 2-adic valuations of the leading square blocks through degree 120. The original basis code supplies a second implementation for smaller degrees.
* The two-mass classification reruns the earlier exact implementation. Fresh modular calculations reach the characteristic-zero dimension ceilings for the listed mass choices on each side of the first obstruction for one through seven masses. This certifies these examples. It does not classify all special ratios. For the four-mass example the ranks with and without the quadratic row at degree 39 are 146 and 145. At degree 40 both are 150.
* Independent reflection in the angular variable and exact averages of discrete Chebyshev polynomials check the upper construction. The code uses the actual extrapolated moments in later equations. In the 33-strip design at degree 50 it checks 232 higher contacts, including 6,836 uses of extrapolation. All vanish exactly. Ball arithmetic checks realization with positive radii. A separate many-node variant tests conditioning with different anchor and mass constants.
* The weak-limit proof tests the cosine transform condition against functions of mass before disintegrating the signed limit. This prevents an invalid inference from the sign of an averaged transform to the signs of its components. The limiting point measure is outside the finite-strip class.

**Corrections.** The finite designs require a quantitative sign bound on the complete signed window. In particular the coarse universal comparison with 0.8 alone does not certify the degree-50 design. The final code separately checks the stronger 0.878 comparison for every listed strip. The proof uses the smaller universal anchor for arbitrary degree. The initial leading layer expression in the numerical ladder had an extra division by Y². The corrected leading layer at degree three is about 1.44 × 10⁻¹³. Direct integration and elementary sine bounds confirm the Y⁻⁵ scaling on every strip. These errors concerned a certificate and a reported layer size. The moment cancellations and gravity sums are unchanged.

## Review B · Lower bound and possible escape routes

**Challenge.** Large signed weights might invalidate the Taylor truncation, the negative part of the affine variable could spoil the cosine comparison, or positivity might have been imposed at the wrong spin parity.

* Pages 4–7 were checked through the moment-to-resolvent estimate, the slit in the Cauchy transform and the dilation constants. Integration omits the single point on the slit and uses an integrable angular majorant. A separate real-axis quadrature of the transform identity agreed to within 5 × 10⁻⁴⁰ on its samples.
* Newton power sums from the integer contact expansion agree coefficient by coefficient with the independent simplex integral through degree 45. An additional exact expansion checks the Bessel transform coefficients through contact degree 22. The dilation comparison bounds the adverse hyperbolic terms by subtracting the larger probe. Rational and ball tests check the numerical constants in the printed proof.
* The lower estimate for unrestricted variation multiplies by powers of the cosine of the angular variable. This step uses odd as well as even harmonics. With even spins alone the dilation estimate still applies and a separate Taylor tail bound works for subexponential measure variation. The unrestricted even-spin case remains open.
* A finite list of surviving responses can drift with D. Pairing alternating interpolation weights at increasing frequencies handles this case. For coefficientwise convergence, bounded cost would give compact convergence of a subsequence of the probes to a polynomial, which the dilation inequality excludes.

**Limits of the checks.** The growth theorem rests on the analytic arguments. Finite tests do not establish uniform inequalities for arbitrary degree. The auxiliary comparison at a different dilation and the even-projection identity in crosscheck.py are exploratory checks. Neither closes the even-spin gap. The finite lower floors are often far below known examples and do not estimate an optimal prefactor.

## Review C · Fixed geometry and physical assumptions

**Challenge.** Changing the energy powers could introduce unwanted residues, change normalization, reverse a crossed sign, or disguise a physical error as a contact cancellation.

* [The separate physics calculation](PHYSICS.md) reconstructs the pressure numerator, sheet orientation, angular estimates, tail bound and the changed energy denominators. The tree pole is subtracted at fixed positive transfer before integrating. An analogous interacting prescription still requires justification.
* The two residue calculations use separate symbolic expansion and integer interpolation. Direct complex quadrature at two contour radii agrees through degree twelve to about 1.3 × 10⁻¹⁴. An early quadrature test incorrectly expected unit response to X. The normalization is unit response to 2X. The implemented test checks that convention.
* The complete degree-eight angular transform passes a two-region estimate, with relative margins above 0.35 and 0.093 on both cuts. The large-degree construction can pay an enormous price for a positive final term. The translation-zero proof does not presume those large coefficients are necessary in every implementation. It bounds the worst-case contact tail at a fixed mass by a separate argument.
* Independent position-space quadrature checks the direct projected tree. The tower estimates bound omitted direct and crossed terms. Extending the ladder through level 51 resolves rounding at degree 39. The degree-eight contact radius is printed with a precision supported by the degree-32 tail enclosure. The full angular measure includes √v before transfer substitution.
* A separate integration checked the absolute sums of the three wall responses. They are about 1.310006 × 10⁻¹⁰ and 1.307664 × 10⁻¹⁰. The illustrative total budgets on page 18 both pass with the common wall allowance. Those totals include a specified unit-layer model and surface operator. Other operators can change the comparison.

## Conditions for external use

1. Establish common bulk matching and renormalization conditions across widths. Independent wall coefficients, thresholds and finite-volume corrections must be controlled separately.
2. Verify analyticity, crossing, stability, growth on arcs and treatment of all low-energy singularities in the chosen theory. The pressure calculation is at tree level. A small splitting or a narrow resonance alone cannot certify an external state.
3. Check whether odd harmonics are physically required and whether an independent coefficient box is appropriate. A UV theory can correlate signs, and nonlocal contributions need separate bounds.
4. Seek external mathematical review of the uniform dilation and interpolation steps. The general packet problem and the optimum leading constant are open. No novelty claim follows from the literature search.

The [execution log](verified.txt) records the reproducible tests. [README.md](README.md) maps each claim to the relevant scripts.
