# Which harmonics enter the two cuts?

This is an independent check of the original twice-subtracted measurement. The reference is [Dong v2, §§5.3–5.4 and Appendix D](https://arxiv.org/pdf/2610.19149v2). The symmetric and antisymmetric scalar pair sectors are standard in multi-field positivity, for example [Li et al., after (4)](https://arxiv.org/pdf/2101.01191#page=2). A matrix formulation of crossed absorptive products in a different setting appears in [Du et al., (2.17) and (3.5)](https://arxiv.org/pdf/2111.01169). The argument below uses wall rotations and Dong's mass-dependent transfer.

## The physical pair space

At fixed physical energy write |ij,φ⟩ for the two scalar modes i,j with opposite planar momenta, the first at azimuth φ. The particles are ordinary bosons. Exchanging the labels also exchanges the momenta, giving |ji,φ⟩ = |ij,φ+π⟩. The momentum length is symmetric in i and j even for unequal masses. In Fourier harmonic ℓ this gives |ji,ℓ⟩ = (−1)^ℓ |ij,ℓ⟩. With Π the pair-label swap, let Pℓ = [1+(−1)^ℓΠ]/2. The absorptive matrix Aℓ is positive semidefinite and satisfies Aℓ=Pℓ Aℓ Pℓ. Averaging the two signs of the angle gives the cosine test even in a parity-violating theory.

A single neutral external mode n on all four legs has only the pair nn on each physical cut. Pℓ annihilates this pair for odd ℓ. The statement holds separately for every experiment in an incoherent sum of four-equal-mode measurements, even when n and the width vary. It does not depend on the parity of n under reflection of the strip. It is also independent of how many different modes or particles occur in an intermediate state. Charged fields may cross into distinguishable particle and antiparticle states.

For matched real packets a,b the ordered pair weights are c_ij=a_i b_j. With Kℓ from Dong (5.30), the matrix to test against arbitrary positive absorption is

    Pℓ diag(c) Kℓ diag(c) Pℓ .

For a signed linear combination, sum the weighted matrices before testing their restriction. This is sufficient for the physical positivity test, and necessary for a test against every positive matrix on that space. Real matched profiles give the same construction after relabeling the crossed pairs (14|32). For phases or general pair correlations one must form the crossed contraction separately. Equal real packets still allow an odd block when Kℓ resolves the pair labels. A scalar check for one mode does not establish matrix positivity. Dong proves the stronger all-integer matrix test for his cubic window.

## Cut signs and absolute factors

Take Λ=1, k=nπ/Y, M=4k²<1/2, Q²=1/2, v=q²=−t, C=M+v. At physical energy s≥1 put τ=s−M. Dong's oriented G is √v times g(s), where g(z)=z√(1−C/z) is analytic off [0,C] and g(z)~z. The subtraction product is (s−v)(s−M). Under u=C−s the factors become −(u−M), −(u−v). Also g(C−u)=−g(u) and ds=−du. Thus the oriented form has the same sign on both cuts, once each is oriented toward increasing physical energy. The crossed discontinuity is evaluated at fixed **u** before transfer smearing. The endpoint C<1 and subtraction poles v,M are interior for every v in range.

For a real integrable window W put dμ=4W(q)dq. The raw kernel, with the window W, follows by q=√τ sin(θ/2) in Dong (5.30),

    Kℓ = ∫ cos(ℓθ) dμ / [(1−v/s)√(1−v/τ)] / [2(sτ)^(3/2)].

The angle runs to the support endpoint. No halving of that interval or extra doubling of the integral occurs. Projecting a window onto its even harmonics amounts to averaging it with its π translate on the full circle. This preserves all even Fourier coefficients. At high energy any b≥0 can be approached by 2ℓ/√s using only even ℓ. Dominated convergence gives ∫cos(bq)dμ≥0. At finite energy, even positivity by itself allows multiplication by polynomials with nonnegative even Fourier coefficients. It does not directly authorize multiplication by cos θ.

For a bulk on-shell contact the six balanced normal sign assignments each carry 1/(4Y), so the total is 3/(2Y) times the three-shift average. Multiplying the raw functional by 2Y/3 leaves ∫R_H dμ/2. Here R_X=1, R_P2=2 and R_Z=v+M/3. Thus ∫dμ=1 normalizes P₂, and the normalized cubic window W=(1−q/Q)₊³/Q gives F[Z]=(Q²/15+M/3)/2.

For the projected Einstein tree the direct raw 16πγ factor in Dong (5.42) gives Y/30 times the resolvent integrated against dμ, after dividing by 80πγ and including the normalization. For a crossed graviton level h at s=κ_h²≥1, the two-dimensional traceless source contraction is 2|p|⁴ cos(2θ)=τ² cos(2θ)/8. With the 8πγ coupling and squared overlap I_h² removed as appropriate, the two poles together give

    L_su,h = (2Y/3) × 2 × πγ τ² I_h² K₂ / (80πγ)
           = Y I_h² τ/(120√s) ∫ cos(2θ) dμ / [(s−v)√(τ−v)] .

Both terms therefore retain the same positivity mechanisms with even harmonics. This uses the projected propagator, a compatible prior treatment of the zero-normal pressure pole, and the prescribed handling of any other singularities. Usual dispersion assumptions, including external-state stability, control on complex arcs and sufficient integrability to interchange spectral sums and smearing, are separate inputs.

## A two-mode test of the odd sector

Use the raw cubic W(r)=(1−r/Q)₊³ in Dong (5.30). Set Y=65, s=2 and take pair basis |13⟩, |31⟩. Let m=(π/Y)², n=(3π/Y)², M=2(m+n), Δ=m−n and P²=(s²−Ms+Δ²)/(4s). The diagonal and exchanged entries use

    r_diag² = 4P² sin²(θ/2),                 d_diag = 0,
    r_swap² = r_diag² + (2−1/s)Δ²,           d_swap = 2Δ².

Indeed, exchanging the two outgoing masses gives the squared energy difference Δ²/s and leaves P unchanged. Both supports are strictly within θ<π/2 since 2P²>Q². The ratio h(r)=W(r)/(s−r²) decreases on [0,Q], as 3(s−r²)>2r(Q−r), and the swapped denominator s−M+d is larger. Hence the ℓ=1 diagonal entry exceeds the exchanged one. The odd vector w=(|13⟩−|31⟩)/√2 tests this difference. For a=b=(e₁+e₃)/√2 its weight is

    wᵀ diag(c) K₁ diag(c) w = (K_diag−K_swap)/4 > 0 .

In fact on 0≤θ≤1/4, r_diag≤Q/4, cos θ≥31/32. Replacing h(r_swap) by h(r_diag) gives a rigorous lower bound

    (1/16)(31/32)(3/4)³ d_swap / [s^(3/2)(s−M)(s−M+d_swap)] .

Numerically this lower expression is about 1.65×10⁻⁶, and direct quadrature gives approximately 2.249935×10⁻⁴ for the odd weight. For a=e₁,b=e₃ the same test gives K_diag/2. Relabeling the real profiles gives the same example on the u cut at u=2. The calculation exhibits an allowed matrix direction with nonzero weight. No claim about the realized spectral density follows. Mode 3 can decay in Dong's gravitational setup. Its use here illustrates a kinematic kernel only.

## Reproducibility

Run `python3 bose_check.py` with assertions enabled. The standard-library script checks a rational contact normalization and samples the original complex contour. It compares the direct angular integral with the negative-s sheet on the u cut and with the transfer formula at physical level h=121, Y=375. It checks both cuts in the spin-two cost, and computes the two-mode example twice with different quadrature meshes. The samples are floating-point checks. The selection and strict odd-weight inequalities follow from the analytic arguments.
