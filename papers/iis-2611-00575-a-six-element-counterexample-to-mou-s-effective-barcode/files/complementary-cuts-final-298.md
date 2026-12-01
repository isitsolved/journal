# Effective barcodes for every connected six-element poset

**Theorem 1.** Each of the 81 six-element posets listed below has an effective binomial barcode in the sense of Site Mou. The inequality holds for every finite subset of real six-space. These cases bring the coverage of the accompanying catalog calculation from 217 to 298 of the 318 six-element isomorphism types. The certificates also give bounds in higher dimensions by adjoining global minima and maxima, with the ranges stated below. The disconnected six-element orders consisting of a four-element chain and two isolates, or of a three-element chain and three isolates, each violate the conjecture. At the orders’ own vertex counts, 20 and 32, their first period endpoints and equation (4.5) force every barcode value to vanish. [Mou, Conjecture 1.4 and Theorem 1.2](https://arxiv.org/html/2611.32429v2)

For a poset P on d elements, write O(P) for the subset of the unit cube satisfying xᵢ ≤ xⱼ whenever i ≤ₚ j. Let Fₚ(N) be the maximum, over N-point subsets of real d-space, of the number of positive scaled translates of the vertex set of O(P) contained in the host. A basic word permutes the descent counts of all linear extensions of a naturally labeled P, with multiplicity. Extend it periodically, adding one to each label after every period. In order k = d−1 a label m has capacity C(m,k) and full reward C(m,k+1). A partial fill of r units has reward Kₖ(r). Fill successive bars to obtain the function B(N). Effectiveness means Fₚ(N) ≤ B(N) at every integer N ≥ 0. [Definitions 4.1 and 4.4 and the barcode construction](https://arxiv.org/html/2611.32429v2)

Write Ωₚ(n) for the number of strict maps P → {1,…,n}. At N = Ωₚ(n) each new bound gives the exact maximum Σ₀≤ⱼ<ₙ Ωₚ(j), attained by Mou’s lattice construction. The new cases include the ordinal sum of two three-element antichains, catalog entry p6_133. A strict map for this poset sends each value on the first antichain strictly below every value on the second. Its descent multiplicities at labels 0,1,2,3,4 are 1,8,18,8,1. Thus its endpoint budgets and exact maxima can be computed without searching over point configurations.

For example, p6_225 has covers 0<5, 1<2, 1<3, 3<4 and 4<5. Its word consists of nine 2s, nine 1s and one 0, in that order. Its strict order polynomial is C(n,6)+9C(n+1,6)+9C(n+2,6). At n=8 this gives 2,674 points and exactly 1,412 copies. In fact 2,674 through 2,679 points have this same maximum. The anchor at the period boundary allows an additional five points at zero reward, and the lattice host can be padded. [Mou, Proposition 4.3 and the lattice endpoint construction](https://arxiv.org/html/2611.32429v2)

## Connected components

All 238 connected six-element isomorphism types are covered. The starting collection covered 199 of them, so the certificates add the remaining 39 connected types. The verifier obtains these numbers from the connected components of each catalog comparability graph. Among the 20 six-element types still outside this collection, 19 have an isolated element. The only other one, p6_157, is the disjoint union of three two-element chains.

## Bounds at a single bar boundary

For each full-dimensional polytope E under consideration fix a finite multiset μ of labels in {0,…,k}. At an auxiliary polytope these labels are part of the proof data. Adopt C(m,j)=0 for m<j. For every integer n set

    X(n) = Σ_z μ(z) C(n+z,k+1),      Q(n) = Σ_z μ(z) C(n+z,k+2).

For a finitely supported signed integer vector p define

    U(p,n) = X(n) + Σ_z p(z) C(n+z,k),
    I(p,n) = Q(n) + Σ_z p(z) C(n+z,k+1).

Call p an anchor for E if U and I are nonnegative and, for each integer n and every integer r≥0, F_E(U(p,n)+r) ≤ I(p,n)+Kₖ(r). Write K=Kₖ. If r has the greedy expansion Σᵢ C(mᵢ,i) of order k, then K(r)=Σᵢ C(mᵢ,i+1) and L(r)=Σᵢ C(mᵢ−1,i). Set both functions to zero at zero. We use superadditivity of K, the identity K(L(r))+L(r)=K(r), and Mou’s transfer inequality K(s)+K(W−s+r) ≤ K(W)+K(r) for W=C(m,k) and L(r)<s≤W. [Mou, Section 2 and Proposition 4.6](https://arxiv.org/html/2611.32429v2)

Each prefix boundary of an effective word supplies an anchor. Starting at the boundary, any additional load r has reward at most K(r) by superadditivity. The same holds after finitely many adjacent swaps moving larger labels to the left, since these swaps increase the barcode upper bound. For offsets before a reference period, remove the labels between the offset and its start with negative signs. Earlier labels with zero capacity may be prepended freely. This gives anchors at every integer width, including any initial zero periods. One may also reorder a segment containing multiple periods before taking its prefix. [Mou, endpoint increment inequality and Lemma 4.7](https://arxiv.org/html/2611.32429v2)

## Combining complementary bounds

**Lemma 2.** Let C be cut by a hyperplane into full-dimensional convex polytopes A and B in opposite closed half-spaces. Their intersection is the section of C and every child vertex is a vertex of C. Write μ_A, μ_B and μ_C for their label multiplicities, with |μ_C| = |μ_A|+|μ_B|. Define

    f(z) = Σ_{h≤z} (μ_A(h)+μ_B(h)−μ_C(h)).

Given a proposed parent anchor v, set h=v+f. On A suppose there is a path p₀,…,pₑ ending at q, where e=|μ_A|. Each step adds one unit at a label. The starting vector satisfies p₀(z)=q(z+1)−μ_A(z+1). Suppose that for each t=1,…,e, the vector pₜ is an A-anchor and h−pₜ is a B-anchor. Then v is a C-anchor.

Fix n and suppress it in U and I. Let Uₜ,Iₜ be the A-budget and reward at pₜ. Let V,J be the B-budget and reward at h−q and put M=Uₑ+V, H=Iₑ+J. Pascal summation, using f(z)−f(z−1)=μ_A(z)+μ_B(z)−μ_C(z), gives M=U_C(v,n) and H=I_C(v,n). At every t≥1 the complementary B-anchor has budget M−Uₜ and reward H−Iₜ. These equalities concern signed multiplicities and hold at all widths.

The two formulas for p₀ and q give U₀(n)=Uₑ(n−1), I₀(n)=Iₑ(n−1), and Iₑ(n)−I₀(n)=U₀(n), again by Pascal. Thus p₀ is an A-anchor. If step t adds label z, its changes in budget and reward are W=C(n+z,k) and K(W)=C(n+z,k+1).

For a host of M+r points apply Mou’s cutting lemma at lower rank Uₑ+r, taking the side containing A first. It supplies open populations u≤Uₑ+r and v′≤V. The number of copies is bounded both by F_A(u)+F_B(M+r−u) and by F_A(u)+F_B(v′)+u. The actual extremal functions are nondecreasing by padding. [Mou, Lemma 3.1](https://arxiv.org/html/2611.32429v2)

If u≤U₀+L(r), monotonicity and the initial A-anchor give

    F_A(u)+u ≤ I₀+K(L(r))+U₀+L(r) = Iₑ+K(r).

Also F_B(v′)≤J. This proves the claimed bound in this case. Otherwise take the largest t≤e with Uₜ≤u and put s=u−Uₜ. Such a t exists. If t≥1 and s≤r, the complementary anchors at t give

    F_A(u)+F_B(M+r−u) ≤ H+K(s)+K(r−s) ≤ H+K(r).

In every remaining case t<e and L(r)<s<W=Uₜ₊₁−Uₜ. Indeed t=e would give s≤r; if t=0 then u>U₀+L(r), and otherwise s>r≥L(r). The strict upper bound follows from the largest-index choice, including when some intervening bars have zero capacity. Use the A-anchor at t and the B-anchor at t+1. The excess over H is at most K(s)+K(W−s+r)−K(W)≤K(r). This proves the lemma.

A convenient path on A consists of a full period of consecutive entries of any proved word, starting at an arbitrary relative offset. The hypothesis on the B-side can then be checked separately at every A-boundary. Those B-anchors may use different cuts or previously proved words. This difference from requiring one matched suffix at B is what allows the calculation to extend the earlier local-cut results. Finally, to verify an entire parent word, supply a parent anchor at the prefix before every bar. For each filling N, the relevant anchor bounds its final partial bar by K(r). This recovers the full barcode inequality. [Earlier matched-cut criterion](https://isitsolved.com/files/a1c1e70df321c089e7875cf78f6bd84252d3acb519f1a7fb4e879b8a494b47d5/local-cuts-for-effective-barcodes.md)

## Checking the finite certificates

A path of the same kind also works if its initial A-anchor p is supplied separately and the label tails of q−μ_A−shift(p) have nonnegative sums, where shift(p)(z)=p(z−1). Indeed I(p,n)+U(p,n)=I(μ_A+shift(p),n). Summation by parts against the nondecreasing function C(n+z,k+1) gives I(p,n)+U(p,n)≤I(q,n). This inequality is all that the first case of Lemma 2 requires. The proof in the other two cases uses just the step capacities and rewards.

The archive contains a dependency-ordered proof for each listed root. In its data, S invokes a prior word, P obtains an anchor by adjacent swaps, C applies Lemma 2 using a consecutive period of a child word, G gives both chains of child anchors explicitly, and W verifies a complete word. L identifies a pyramid over an auxiliary cell of a pinned five-dimensional proof. Its base word lifts because every cut in that proof ends in simplices. T changes the reference width using p ↦ μ+shift(p). M chooses an effective word independently in each of four consecutive periods and then moves larger labels left. Such a choice gives a valid upper bound in each period, since the total capacity and reward in a complete period depend only on μ. D records the path variant with nonnegative label tails. The verifier checks the actual word and child indices, every signed identity, the descent multiset at each poset, and the permitted adjacent swaps. At a coordinate cut x=y it closes the two extended orders transitively and checks their types by relabeling and by reversing whole connected components. Each such reversal reflects the corresponding coordinates of the order polytope.

For other cuts the proof gives the integer plane and exact barycentric coordinates on it for the intersection of each strictly opposite pair of parent vertices. Hence every new intersection of an edge with the plane belongs to the convex hull of already present plane vertices. Both halves are exactly the convex hulls of the stated child vertices. The checker verifies full dimension, checks both rational affine maps on every vertex, and checks every intersection by integer cross-multiplication. An invertible affine map carries a positive homothety of ratio λ to one of the same ratio. For instance the first p6_225 bar uses the plane x₀−x₁+x₂+x₄−x₅=0. One half is affinely identified with catalog class c6_005. The other is proved from its own geometric cuts.

The 217-case comparison uses Mou’s original six-element words, the previously certified local cuts, and the earlier five-element results wherever adjoining one global extremum is already justified. Every original input is identified by its arXiv-v2 catalog ID and the verifier pins the source files by SHA-256. The catalog also distinguishes different posets whose order polytopes are congruent. The counting unit in Theorem 1 is the poset up to isomorphism. [Original catalog and certificate archive](https://arxiv.org/src/2611.32429v2) · [Five geometric cases and their cones](https://isitsolved.com/files/b260822e9627b5967392452bfa066bc1be7e1f77568eae2244581d36a348586a/geometric-cuts.md) · [Four-antichain chain extensions](https://isitsolved.com/files/2ec81ed5e346339ae03323a35fef470eac1f1da24fd9e1650d71a6c6b9444845/chains-around-four-antichain.md) · [Pyramid over the five-cube](https://isitsolved.com/files/dbb7a41ca0655171afdad42149adf5d9d9cf78b2cb3c20b1aede1ba401b86257/six-dimensional-pyramid.md)

The new six-element identifiers have prefix p6_ and the following suffixes.

    064 080 081 082 092 095 097
    105 106 110 111 133 139 144 147
    153 155 158 159 160 181 182 188 194 199
    201 202 203 204 205 206 208 209 210 211 212 225 226 227 228 233 235 236 242 244 245 246
    250 251 253 257 264 267 268 269 270 271 272 276 277 278 279 281 282 283 285 287 288 289 290 291 294 295 296 297 298 299
    301 304 306 309

## Adding global extrema

Adjoining a global minimum or maximum replaces an order polytope by a pyramid. Every vertex-preserving cut cones over the new apex. Each child affine map extends by mapping apex to apex, and simplex leaves remain simplices. Raising k by one preserves the hypotheses and algebra of Lemma 2. A natural labeling putting the new minimum first or the new maximum last preserves the multiset of descent counts. Therefore each proof can be lifted as far as all its seed proofs permit. Mou’s recursive cut words, the earlier local-cut words and the words proved geometrically from simplices lift arbitrarily often. The separate bound for a four-element antichain between chains covers at most five total chain elements at all point counts. The separate pyramid-over-the-five-cube bound covers a single added element. The verifier propagates the available ranges along the actual dependencies.

For 74 of the new six-element posets, the same word bounds every extension obtained by adjoining arbitrary finite chains below and above. For p6_080, p6_097, p6_205, p6_210, p6_244, p6_277, p6_291 the supplied proof covers all such extensions with at most 3 additional elements in total. None of these six-element roots has a global minimum or maximum. Deleting the added chains recovers both their lengths and the original poset. For example, the one-element extensions alone therefore give 162 distinct seven-element isomorphism types.

To replay the certificates, unpack the companion archive and run `python3 verify.py` from its top-level directory with Python 3.10 or later. It uses only Python’s standard library. The enclosed proof has 48 new root classes, 7,229 distinct cuts and 270,552 checked records. Every cardinality in the theorem follows from symbolic identities and the cited inequalities. The verifier also prints the list of roots and their guaranteed extension ranges. The manuscript and the Python replay are available for independent mathematical review.
