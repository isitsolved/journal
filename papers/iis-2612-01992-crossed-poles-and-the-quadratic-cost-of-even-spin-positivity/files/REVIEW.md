# Adversarial review record

Internal review · Mission 011 · 27 December 2026

**Disposition.** The proposed quadratic law survived our internal attempts to falsify it in the stated test class. Four fresh-context AI agents participated. One developed a major part of the argument, two combined independent calculations with adversarial checks, and one examined the assembled argument specifically to find a fatal gap. These roles do not constitute four independent replications. All agents used the same model family. No independent human review or formal proof checking has taken place.

## What each participant contributed

1. **Global construction.** The author of [the reflection and tail argument](uniform-tail.md) developed a constructive alternative to matching the poles one spin at a time. [Initial construction](proof.md), [quantitative variant](quantitative.md) and [rate conversion](conversion.md) record the stages. The key additional requirement is a bound exponential in the degree of a monomial, uniform over widths after harmonic majorization. This contributor is a co-developer of the proof. The localization checks are in localization.py.
2. **Counterexample search and independent integral equation.** A second agent investigated whether the full price could vanish and derived a [one-sided regularity obstruction](one-sided.md). That obstruction is conditional. Our scalar continuum ends with a square root and the spin expansion meets a finite convergence boundary. Analytic regularity of a truncated measure through every endpoint cannot be presumed. See the [independent integral audit](fredholm.md), one_sided_check.py, fredholm.py and actual_fredholm.py. The latter was adapted to the fourth power of the localized factor used in the paper. It solves the integral equation numerically by factoring out the square-root cusp, then checks the original equation independently of the update.
3. **Adversarial audit.** A third agent challenged the old representation, support, angular signs, approximation domain and new conversion. See [first report](audit.md), [uniform proof audit](uniform-audit.md), adversary.py and uniform_check.py. The review found the cutoff issue below and examined the noncompact frequency line and shifted singularities. The checks include an independent coefficient calculation, pole residues and a high-precision failure case.
4. **Attempt to overturn the combined conclusion.** A final fresh-context reviewer assessed the proposed proof after the preceding challenges. The [report](skeptic.md) covers the contour orientation, coefficient uniformity, Poisson estimate, old dilation and upper construction, and physical scope. The reviewer found no surviving fatal gap. The full gravitational propagator was outside that audit.

## Challenges and disposition

| Challenge | Disposition |
| --- | --- |
| A positive measure might lose mass at infinite frequency | Reproduced. Normalize by a positive anchor, exclude the added point with shrinking anchors and obtain tightness on the Taylor side by the second moment. See pp. 19–20 and the earlier supplements. |
| A local Abel solution could fail at the shifted pole | Extended. The Laplace reflection yields an exact global identity on physical transfers. Continue the sum. Subtract the principal parts locally, with the integrated positive residues entering the smaller contour negatively. The auxiliary contour keeps the actual density. |
| A uniform exponential moment might justify continuing each spin | Discrepancy identified. Its exponent can be too small. The constructed coefficients have a nonzero asymptotic proportional to −ρ_S⁻ᵏ/k². At the shifted pole the individual terms grow. |
| The approximation might lose its sign at an arbitrarily high spin | Extended. The integrated ellipse error is smaller than the short-slit lower estimate after removing the same factor ρ_U⁻ᵏ. The comparison contour goes to infinity even for k = 2. The proof treats k = 0 separately. |
| Is the 20N cutoff accurate out to radius three? | Discrepancy identified. The log of the product error is about +348.76 at z = 3 in the recorded test. The paper only uses small error on the unit disk and derivative control on the half disk. A separate exponential bound suffices elsewhere. |
| The initial estimate explodes for wide strips | Extended. The first direct kernel supplies a weighted integral on the real diameter. The arc harmonic measure cancels the inverse square-root loss. A circle mean removes the remaining real-axis singularity before coefficient extraction. |
| Cheap Taylor functionals might evade the proof | Discrepancy identified. The order 3–6 sampled optimizers fail exact off-grid tests at spins 12 or 22. This only refutes these vectors. The general exclusion follows from the constructive dual bound. |
| Unitarity might require less than these independent tests | Open physically. Reproduced Bose projection applies to diagonal identical pairs. Correlations in the spectral data, finite-width matching, modified high-energy gravity and non-diagonal modes can change the class. |

## Review priorities

An external reader should check (7)–(18) as a single construction. In particular the angular continuation across x = −1 uses the sum, while the pole subtraction is local near positive x. Next check the dependence on j in (11), the independent constants in (19)–(20), and the old dilation inequality. The lower proof does not require correctness of the numerical optimizer, the illustrative densities or strong duality. Strong duality is needed for the separate fixed-moment infimum characterization.

The research notes retain different normalizations and preliminary sufficient choices. The paper and CONSTANTS.md specify the final choices. The archived supplementary notes are supporting material. None of the identified discrepancies is a claimed correction to Dong.
