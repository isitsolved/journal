# Independent physics check for Mission 009

This review concerns a single identical Dirichlet ground mode at width 375. I used the local text of [Dong v2](https://arxiv.org/pdf/2610.19149v2), (3.35)–(3.36), (4.15), §4.3, (5.27)–(5.30), (5.36)–(5.45), App. C, and companion papers 007 and 008. The new test uses changed energy denominators. It does not contradict the fixed-denominator obstruction in 008.

## Forward pressure and exterior poles

Use mostly minus signature. Set k=π/Y, M=4k², C=M+v and v=−t. Equation (4.15) gives the zero-normal projector P(1+r⊗r)/2−π, where P is de Donder and π is the wall-transverse traceless projector. For a canonically normalized diagonal minimal scalar vertex, integrated over y, the tangential tensor is

    V_ab = p_a p'_b + p'_a p_b − η_ab (p·p'−k²).

With t=(p−p')² this tensor is transverse, τ=tr V=2k²+t/2 and d=V_yy=2k²−t/2. Contracting with the opposite vertex gives

    V:V' + dd' − (τ−d)(τ'−d')/2 − [V:V'−ττ'/2]
    = 6 k⁴ − k² t − t²/8.

The zero-normal tree therefore contains a genuine 1/(Yv) pole. Its coefficient is independent of s. At each fixed v>0 the complete low contour of this term vanishes for the kernels tested here, since the energy integrand starts at s^−3 or faster. The pole can be subtracted before transfer smearing without changing either physical s or u discontinuity at tree order. An unprojected transfer integral of the pole would diverge. A positive interval at the origin precludes removing it with the transfer weight. Neither a gapped pressure spectrum nor an interacting dispersion prescription follows from this tree calculation.

For the diagonal source the tangential and yy components contain only cosines 0 and 2n. Mixed components contain sine 2n. Thus all possible non-TT poles from these parts lie below the exterior cut. At a nonzero normal mass κ the Ward identity also cancels the even P−π and odd mixed residues. In a rest frame q=(κ,0,0) conservation and vanishing boundary flux give V_yy^c=V_00^c and V_yb^s=−iV_0b^c at the pole, with opposite i for the second vertex. The even contraction is 2(V_00^c W_00^c−Σ_i V_0i^c W_0i^c) and the mixed contraction its negative. The TT sine term remains. Its local transverse projection removes the metric term and maps p,p' to (p+p')/2, with no residual t pole. The fixed low contour permits the convergent mode sum to be exchanged with the integral. Enlarge each tree term separately.

## Modified kernel

In the rest of this review P means s(s−C)=−su. Put Q=1/√2, w_R(q)=(1−q/R)₊³/R. Multiply the angular measure by Σ W_a/P^(a+1) instead of W/(P+Mv). Both new branch endpoints 0 and C are inside the low contour, including all higher poles there. The crossed substitution at fixed q exchanges the cuts and preserves P. The oriented root and differential both reverse. This still needs an analytic amplitude, no other unexplained exterior singularities, a justified transfer integral and enough complex growth control to remove the large arc.

Write the three-shift average as H̄=Σ A_iP^i. The variable x=√P, with x~s, gives ds/dx=(1+C²/(4P))^(−1/2). Hence

    res_a(H)=Σ_{i≥a+1} A_i binom(−1/2,i−a−1)(C²/4)^(i−a−1).

The normalized response is 2 Σ ∫W_a res_a dq. At M=0, X=P+v² and Z=vP. Each row X^r Z^p has top index a=r+p−1 and highest transfer power b=p at that index, with coefficient one. Lower terms in that block have lower b and powers of M. Solve in increasing a then increasing p. When solving the next block include all the higher moments of the windows already chosen.

For the degree-eight witness use A=.45, B=√((A²+Q²)/2), W₀=(1+c)w_A−c w_Q with c=(A²+5M)/(Q²−A²). Use knots A,B,Q in W₁,W₂ and only A in W₃. The solution uses nine scalar equations, including the leading normalization. The script computes these by direct Laurent series and independently checks them by integer-value interpolation in a second program.

## Angular signs

Write d=a+1, δ=R/√(s−M), u=sin(δx)/δ and y=2ℓ A/√(s−M). Up to common positive factors each summand is h[s(s−M)]^(−a) H_{d,δ}(yR/A), where H is the cosine transform of g(u)=(1−u)³/(1−δ²u²)^d on the interval up to u=1. There g'' is bounded below by

    6(1−u)[1−δ²(u²+2du(1−u))]/(1−δ²u²)^(d+1).

The quadratic maximum is d²/(2d−1). Here δ²<.502 for d≤3 and <.203 for d=4. Thus g''≥0, g'≤0 and f(x)=g(u(x)) is convex, with f'(0)=−3. Twice integrating by parts gives 0<H(y)≤6/y². The anchor f'' dominates (1−.203)² f₀'' for f₀=(1−x)₊³, so H_{1,δ_A}≥.635 H₀ at every frequency, where H₀(y)=3[1−sinc²(y/2)]/y² is decreasing by 008 Lemma 3.

At its own argument H differs from H₀ by at most ∫₀¹(1−u)³[(1−zu²)^(−d−1/2)−1]du for z≥δ², since f≥f₀. This bound is <.0054 for d=1,z=.203, <.015 for d=1,z=.502, and <.040 for d≤3,z=.502. Starting at c₀=1/4 the integrated series ratio is z(2k+2d−1)(2k−1)/[(2k+4)(2k+3)]≤z. Sum terms 1 through 12 and use c₁₃/(1−z).

For y≤7, H₀≥135/2401>.0562. For y≥7 use H₀≥(135/49)/y² and the upper bound 6/(yR/A)². The combined negative higher coefficients with their energy factors have magnitude <.17. The margins relative to H₀ are at least 1.685×.90−.686×1.27−.17×1.72>.352 and 1.685×.635−.686×.883−.17×2.18>.093 respectively.

## Conditional local contact remainder

Assume a convergent analytic local contact sector with independent coefficient bounds |g_{rp}|≤G for j=2r+3p≥3, in EFT units and in the basis X^r Z^p. Treat loops, walls and all other effects separately. Put E=v+2M and P*=3E²/4. The shift b=M gives X=P+C² and Z=CP. The other two shifts give

    X=P+(C²+M²+3v²)/4 ± M√(P+C²/4),
    Z=v[P+MC/2 ± M√(P+C²/4)].

Even powers survive in their average. Hence H̄ has nonnegative P coefficients. At P*, √(P*+C²/4)≤E, X≤7E²/4 and Z≤3E³/4. These are also absolute majorants on the x circle |x|=√P*, mapping to a contour surrounding [0,C]. Consequently |res_a(H)|≤H̄(P*)/(P*)^(a+1) by the binomial formula. For the original kernel a=0 multiply the majorant by 3/2, since Mv/P*≤1/3. The remainder past D has normalized coefficient sum bounded by

    K_D/2 Σ_{a,i} |h_ai| (4/3)^(a+1)
         Σ_{b=0}^n binom(n,b)(2M)^(n−b) R_i^(2b)/binom(2b+4,4),

where n=D−1−2a and K_D=Σ_{2r+3p>D}(7/4)^r(3/4)^p(.502)^(2r+3p−D−1) is evaluated by two geometric sums. Directly at D=8 this gives <.000192444. Evaluating all coefficients through D=32 first gives the sharper intervals in verified.txt. The independent box makes the supremum over these formal contact coefficients their absolute sum times G. A physical UV theory need not realize these signs independently.

## Reproduction

Run m9check.py then budget.py using Python, SymPy 1.14.0 and python-flint 0.9.0 with assertions enabled. They use 180-bit Arb real enclosures. The first checks the pressure contraction, nine rows, frequency inequalities, gravitational mode tails and specific layer factors. The second reconstructs all rows through degree 32, with separate exact integer samples and rational interpolation for the two denominators, and bounds the remaining sums. Run the package from its root with the dependencies listed in requirements.txt.

## General fixed-degree variant

For D≥3 choose D−2 distinct x_i in [1,2] and a sufficiently large fixed B_D. Use a narrow knot of squared radius M in W₀ and broader knots of squared radius B_D M x_i, taking M small enough that 2B_D M≤1/(9D). Prescribe T₀,₀=1, T₀,₁=−M/3 and other base moments zero through D−2. In each higher window fill 0≤b≤D−2−2a, with unused sites zero. The triangular pivots force moments T_{a,b}=O_D(M^{2a+b}). Use D−1−2a broad knots for a>0.

Divide each interpolation equation by (B_D M)^b. After accounting for the cubic moments the base targets are (1,−5/B_D,0,…), and the nodes are 1/B_D and the x_i. Thus the narrow coefficient tends to one and the others are O_D(1/B_D). Higher windows have coefficients O_{D,B_D}(M^{2a}). For M≤1/2 all exponents satisfy d≤D/2, δ²≤2/(9D) and the angular convexity bound dominates .8f₀''. The uniform transform upper bound is min(.3,6/y²) at each knot's own argument since (1−δ²)^(−d−1/2)≤exp[(D+1)/(9D−2)]. Using H₀(4)≥9/64 and H₀(y)≥9/(4y²) above four, every wider transform is at most (8/3)H₀ at the anchor frequency. The extra physical factor is at most 2^a. Taking B_D large then M small proves positivity for each fixed D.

Since all squared radii scale as M, the local contact tail is O_D(G M^{D−1}) in the declared coefficient box. The projected gravity budget is O_D(γ/M). Choosing M=(γ/G)^(1/D) gives O_D(G^(1/D) γ^(1−1/D)) as γ/G→0 for these two terms. Constants may grow with D. An order-one unknown local wall multiplier can already contribute O(M^{5/2}) and requires separate control. No assertion of a uniform physical family follows.

## Why fixed M differs from fixed degree

For any M>0, λ=(−log 2+iπ)/M makes the shifted sum of exp(λS)+exp(λT)+exp(λU) identically zero. A compact-contour continuous contact functional can evaluate its power series termwise. If F_D[1]=0, F_D[X]=1/2 and all degrees 3 through D vanish, the absolute sum R_D of all higher normalized coefficients obeys

    |λ|²/2 ≤ 3 R_D sup_{j>D} (√2 |λ|)^j / j!.

This follows from p_j=Σ S^j=Xp_{j−2}+Zp_{j−3}, whose coefficient of X^r Z^p at j=2r+3p is j binom(r+p,p)/(r+p)≤3·2^(j/2). Once D+2≥√2 |λ|, R_D is at least |λ|²(D+1)!/[6(√2 |λ|)^(D+1)]. Any sequence of such finite solutions at fixed M necessarily loses uniform control of the independent coefficient box. This argument uses no physical UV interpretation of the exponential.

The pole locations 0,C are interior for every finite D. Each extra denominator improves large-energy decay at fixed transfer. A growth condition for the actual pressure-subtracted smeared amplitude or a suitable uniform bound at fixed transfer is still needed. Passing to a limiting D would require new estimates on contour norms, the shrinking spectral gap if M varies and all unmodeled physical terms.

## Stronger result at exactly fixed width

Take Y=375 for every finite D≥3. Allow one additional inverse power beyond the last pivot. Let L=floor(D/2), fix 0<r<1/(3√(D+2)), and take W₀=(1+c) w_r−c w_Q, c=(r²+5M)/(Q²−r²). This gives the required normalization and first moment. Since r²≤1/45 and M<.000281 one has 0<c<.05.

Solve the pivot equations for a=1,…,L−1 in increasing a then increasing p, using enough distinct knots in [r,1/(3√(D+2))]. For a new block the required moments are p=0,…,min(a+1,D−2−2a). Include the actual induced higher moments of preceding blocks. The coefficients need only be finite. The last term W_L=K w_r contributes nothing at j≤D, since r_H+p_H≤L for each target monomial.

At s≥1 put x=1/[s(s−M)]<2, y=2ℓr/√(s−M). The support stays below the backward endpoint. Changing angle to the knot's scaled variable and dropping the common positive factor 2/[√s√(s−M)s(s−M)] leaves h x^a H_{d,δ}(yR/r). For all small knots and d≤(D+2)/2 the upper and lower transform comparisons of the general argument apply at D+2. The lower bound .8 H₀(y) applies at the narrow knot itself. For every R≥r the upper bound is (8/3)H₀(y). The wide Q term also satisfies the upper bound, since d=1 and its transform is bounded by min(.265,6/(yQ/r)²). It follows that W₀ alone has margin at least [.8(1+c)−(8/3)c]H₀(y)>.70H₀(y).

Set m=.70 and C₋=(8/3)Σ |h|2^(a−1), summing the negative coefficients at a=1,…,L−1. The total sign relative to H₀(y) is at least m−C₋ x+.8 K x^L. If C₋ vanishes use K=0. Otherwise K=(C₋/.8)(2C₋/m)^(L−1) suffices. Below x=m/(2C₋) the first two terms give m/2, and above this value the extra power dominates C₋x. The same sign test holds on the crossed cut.

This is a finite-order theorem on one geometry. The extra term can increase exterior graviton residues and its coefficients can be enormous. The coefficient-box divergence just proved for fixed M prevents inferring uniform physical estimates from arbitrary finite cancellation.
