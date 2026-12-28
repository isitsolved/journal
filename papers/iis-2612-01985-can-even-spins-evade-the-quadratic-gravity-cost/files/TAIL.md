# A lower bound for one contact and one fixed analytic perturbation

Use the identical-mode convention of Mission 009, (1), (3), (6) and (8). Assume a finite family with integrable real windows on 0≤q≤1/√2, each with the physical even-harmonic tests, and 0<M_i<1/2. Write V=Σ‖μ_i‖, L for the normalized projected tree cost, c=4/(15π²) and J for the first-pole resolvent sum. The inputs below are L≥cJ and the dilation bound from 009. The first uses the cosine test at high energy and the spin-two sign on the two cuts. The dilation only uses the high-energy cosine test. The all-harmonic moment estimate is unnecessary.

## Which assumptions on cancellation are used?

Take F[P₂]=1, D≥3 and m=D−1. It suffices that F[P_j]=0 for 3≤j≤D. Cancellation of every monomial in those degrees implies this condition. The original denominators and three identical-mode shifts are needed in the probe formula. Separate experiments can differ in mode and width.

For n≥0 set

    ξ_n = F[P_{n+2}] / binom(n+2,2)
    C(B) = Σ_{n≥0} (−1)^n ξ_n B^(2n)/(2n)!
    H_b = max_{n≥m} b^(−n) [(−1)^n ξ_n]_+,    b≥1.

The affine-variable identity (6) of 009 gives |ξ_n|≤V C_*^n with C_*=max_i M_i+1/2<1. This proves absolute convergence and attainment for each finite design, with no uniform hypothesis on V. The high-energy tests give f_i≥0, with Σ f_i(0)=1. Continuity and the Laplace representation of J imply L≥cJ>0.

## A signed residual

For K=8.4/(πc)=31.5π, (8) of 009 gives C(B)−C(5B)/4≤KL/B². Subtracting the actual Taylor series before estimating gives

    3−4KL/B²
      ≤ Σ_{n≥m} (1−4/25^n)(−1)^n ξ_n (5B)^(2n)/(2n)!
      ≤ H_b T^m / [(2m)! (1−ρ)],

where T=25bB² and ρ=T/[(2m+1)(2m+2)]<1. In particular a positive gap forces a probe of the displayed sign. This works with any B obeying the ratio condition. For approximate cancellation subtract the *signed* sum over 1≤n<m on the left before taking its positive part. Pointwise small low responses need not give adequate control when B grows.

Ignoring the factor 1−ρ, optimizing (3−4KL/B²)/B^(2m) gives

    B² = 42π(1+1/m)L,     3−4KL/B² = 3/(m+1),
    ρ = 525π b L/[m(2m+1)] < 825 b L/m².

For L≤m²/(1650 b), use 1−ρ≥1/2, (1+1/m)^m≤e<3, 1050π<3300 and (2m)!≥(2m/e)^(2m). Thus

    H_b ≥ (2m)!/[2(m+1)(3300 b L)^m]
        ≥ [m²/(6100 b L)]^m/[2(m+1)].

For ground modes only one may replace L in these conclusions and their small-cost conditions by (9/16)L since the first-pole coefficient improves by 16/9.

## Individual probes

For b=1, V≥H₁, and there is a j>D with

    (−1)^j F[P_j] ≥ (m+2)/4 [m²/(6100 L)]^m .

The Newton recurrence P_j=XP_{j−2}+ZP_{j−3} has seeds P₂=2X, P₃=3Z, P₄=2X². Its coefficients are nonnegative and their sum N_j obeys

    N_j ≤ (9/4)(4/3)^(j−2).

The seeds satisfy the bound, and (3/4)²+(3/4)³=63/64. For a geometric coefficient cap A^(−j) with A≥1, take b=4A/3. For L≤m²/(2200 A) let j=n+2 attain H_b. At least one monomial H=X^r Z^p of that degree obeys

    A^(−j)(−1)^j F[H] ≥ (m+2)/(9 A²) [m²/(8200 A L)]^m = B_D(A).

Indeed dividing the signed power response by N_j gives a convex average of the signed monomial responses. The degree need not be D+1, or be the same as the degree detected by H₁. No upper bound on that degree follows here. Every finite-tail sum of absolute responses taken through the detected degree is at least this large after the indicated scaling.

For fixed A and L_D=o(D²), B_D(A) grows faster than any fixed exponential in D. A sequence with weighted absolute error of at most exp(o(D)) therefore has liminf L_D/(D−1)²≥1/(8200 A). The corresponding floor from V≤exp(o(D)) is 1/6100. Keeping π and e gives 1/(350πe² A) and 1/(262.5πe²). One may replace 4/3 in N_j by the positive root λ of λ³=λ+1, replacing the prefactor 9/4 by 3/λ and improving the first asymptotic constant to 1/(262.5πe²λ A). These are certified floors, with no claim of optimality.

## The full unit coefficient box converges for each finite design

At fixed v=q² put C=M+v and s=C/2+w. For each polynomial deform the contour representing R_H to |w|=1/2. This encloses the segment [0,C], including M and v. The energy denominator is (s−v)(s−M)g(s), with g(s)²=s(s−C) and the exterior branch g(s)~s. On the circle,

    |s−v|, |s−M| ≥ 1/4,    |g(s)| ≥ √(1−C_*²)/2 .

For the full shifted invariants set z=(S−U)/2. Then X=z²+3T²/4, Z=T(T²/4−z²). If the shift is in T, z=w and T=−C, giving

    |X| ≤ 1/4+3C²/4 < 1,     |Z| ≤ C(1+C²)/4 < 1/2.

For the other two shifts |z|≤(1+M)/2<3/4 and T=−v, giving |X|≤3/4 and |Z|≤5/16. Consequently χ=max(3/4,1/4+3C_*²/4)<1 gives

    |F[X^r Z^p]| ≤ 8V χ^r 2^(−p) / √(1−C_*²).

This proves absolute convergence and termwise evaluation of every local series with independent unit coefficient caps on these contact contours. The bound is per finite design. It loses uniformity as C_* approaches one or V diverges. This deformation was made term by term on polynomials. It gives no permission to deform a nonlocal amplitude through singularities.

## One perturbation across the sequence

Fix one design per degree. For any ε>0 consider one local perturbation with coefficients ε z_{rp} A^(−j), j=2r+3p≥3, |z_{rp}|≤1. For the simultaneous statement assume every monomial through D is cancelled in the corresponding design, or interpret the response as the tail beyond that design's D.

For every qualifying D select the monomial from the lower bound. With other coordinates fixed, the set of its z values with absolute perturbation response below ε B_D(A)/D² is an interval of length at most 2/D². On any finite list of designs, choose just their selected coordinates independently and uniformly on [−1,1], setting all others to zero. The excluded fraction of the cube is at most Σ_{D≥3}D^(−2)≤1/2. Thus one vector passes the finite list. Each individual condition with ≥ is closed under coordinatewise convergence by the preceding absolute bound. A diagonal subsequence as the list increases supplies one fixed perturbation passing every qualifying D. There is no assumption that the selected indices are distinct.

For L_D=o(D²) the absolute response to that one perturbation is eventually superexponentially large. Its sign can vary with D. A global reversal if necessary makes it adverse on an infinite subsequence. This statement is about a specified independent analytic coefficient class. Correlations, bounds from a microscopic theory or exact knowledge of coefficients can shrink that class. A Wilson coefficient variation in this calculation is a local analytic test, with no claim of its admissibility as a full ultraviolet amplitude. Projected tree growth alone does not determine the total physical error.

## Checks

Run `python3 tail_check.py` with assertions enabled. It uses exact rational bounds for the constants in the dilation and the geometric tail, independent integer recurrence checks, and samples the complex contour for all three shifts. The script does not prove the original dilation theorem or an optimal prefactor.
