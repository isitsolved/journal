# Adversarial review · Mission 010

27 December 2026 · Internal review · Expert review pending

## Verdict

The calculations support a **conditional quadratic law** and several obstructions to proving or evading it. The full even-spin lower bound at unrestricted variation and unrestricted local response is open. The finite examples exclude identifying the two feasible sets. They do not decide the exponent. No error in Dong or the earlier all-spin theorem was established.

Three fresh-context AI reviewers separately investigated the spectral problem, attempted counterexamples and the kinematics of the strip. They contributed proofs and code and then challenged other parts of the manuscript. The lead agent integrated the results and ran the checks. The reviews share a model family and earlier project sources. They are neither external peer review nor a formal verification of the analysis. This report records the tests and their limits.

## Challenges and dispositions

| Challenge | Evidence and outcome | Classification |
|---|---|---|
| Does the old proof actually need any odd partial wave? | The all-spin moment calculation removes a factor affine in the cosine and then uses signed powers twice. Geometric and Cauchy estimates check out with all signs. The direct-cost result rules out the corresponding uniform estimate under even signs. | Reproduced |
| Does crossing restore the missing sector? | The independent physics reviewer projected the ordered pair and transformed the oriented contour, including the differential, both denominators and energy sheet. Both cuts of four identical neutral scalars select even spins. An antisymmetric direction survives for a mixed example. Its excited component is kinematic. | Reproduced and Extended |
| Can the high-energy check supply the claimed floor? | An independent orthogonal polynomial argument gives denominator 25000. Two reviewers tested the Poisson argument giving 11200, including Jensen averaging on circles meeting the real axis, the shift at negative signed moments, constants and factorial bounds. Both proofs require the original dilation comparison. | Extended |
| Could the large coefficient change with every experiment and never describe a fixed analytic tail? | The physics reviewer combined a signed power-sum inequality with positive Newton coefficients. Absolute summability follows on a centered complex contour for each fixed experiment. Uniform product measure and the summable failure probabilities then give a single fixed perturbation for each proposed sequence. Independent coefficient freedom is essential. | Extended |
| Can direct exchange by itself control the mass? | A spectral reviewer constructed a positive representation via weighted angular transforms, then tested tightness, recovery of exponential moments and analytic continuation. The positive first jump forces direct-only dual support to infinite energy. Convex interior interpolation supplies exact finite data. This infimum is zero, with no assertion of attainment. | Extended |
| Does the same proof work unchanged for the physical price? | It stops at the first unmatched crossed threshold. The square-root coefficient fixes a mass, leaving spin freedom. Abel inversion requires a scalar atom and continuous marginal directly above the threshold. Deleting only the isolated test energies leaves the original constraints by continuity. Removing open neighborhoods changes the experiment. | Discrepancy identified in the proposed extension |
| Does the large-variation construction overturn the full cost law? | Two reviewers independently checked the paired polynomial recurrence, sinc limit, real-axis estimate, interpolation and support of the squared filter. It gives bounded direct cost in the high-energy relaxation only. The reported sample convergence is slow and does not prove the asymptotic theorem. | Extended |
| Can a nonnegative window separate the classes? | The search reviewer supplied a trapezoid near the far endpoint and a cubic anchor. Phase, low-frequency and variation bounds establish strict signs over the continuum. Repeated quadrature checks the odd failure and prices. The example alone cannot cancel the cubic. | Discrepancy identified in the parity shortcut |
| Does a grid solution certify a price? | No. At the exact intersection of two sampled spin-12 constraints the midpoint response is about −0.00001196381. The accepted points use rational Bernstein certificates, followed by uniform estimates after smoothing. The even design also passes odd spins 1 through 9 and all spins at least 12. The saving within the space survives if only spin 11 is dropped. | Discrepancy identified in the sampled candidate |
| Can a giant free coordinate invalidate the lower prices? | Enclosing the separate test and price coefficients before solving the two dual equations avoids any a priori bound on free coordinates. Positive interval multipliers and feasible windows give disjoint brackets. Independent limiting prices use Arb. The rational and ball sums use the same cutoff of 251 after a reproducibility check at 201. | Extended |
| Are the tiny price gap and the contact budget numerical cancellation artifacts? | Two exact contact computations use different expansions through degree 72. Norm estimates bound all omitted terms and the smoothing difference. Ball trigonometric formulas agree with direct quadrature for the three specified wall terms. A relative density perturbation of order one divided by the variation can restore order-one response on the scale of the cubic. | Extended |
| Does separation survive all finite cancellation conditions? | The spectral reviewer checked interpolation on distinct masses and radii and suggested two scales. The search reviewer checked the angular margin when weights are recalculated. The program tested nine degrees using 2100-bit balls. The extra leg can be extremely weak. | Extended |

## Revisions prompted by the review

- Made the shifted transfer in the mixed-pair calculation explicit. A swapped parallel transfer can have the opposite sign close to zero angle.
- Specified the perturbation index set, radius parameter and sequence dependence. A cap on Wilson coefficients is distinct from a cap on their measured response.
- Clarified that the positive mixture provides the continuation of a local analytic germ. Local jump matching alone does not imply uniqueness through later singularities.
- Used a strict Bernstein test, added the remaining odd checks below spin eleven and rejected the sampled midpoint failure. Added a test of the actual two-scale perturbation.
- Reconciled tower cutoffs, checked both quoted upper endpoints, and explicitly included the three wall terms and the gravity normalization in the budget test.

## Remaining review priorities

1. Check the infinite-dimensional separation and interchange of boundary values in the spectral argument, especially the extension to one-sided smooth densities. The scripts check identities and limits at finite orders. The proofs are analytic.
2. Seek a global positive spectral representation past the singularity at \(T+M\), or exclude it. An unrestricted finite-order search cannot certify all Taylor orders.
3. Establish whether a microscopic theory allows the independent perturbations used in the stability theorem. At fixed energy the matrix sign, external-state stability and admissible UV correlations are separate questions.
4. Keep the tree pressure subtraction distinct from an interacting dispersion analysis. Neither loop effects nor unrestricted boundary terms have been bounded.

The detailed analytic notes and executable checks are indexed in [README.md](README.md).
