# Erdős Problem #404 — Question 1: Complete Progress Package

**Packaged:** December 31, 2026  
**Scope:** Consolidated single-file archive of all four Erdős #404 Q1 (prime $p = 2$, dyadic cancellation set $K_2$ and starting-index density $\delta_G$ / $\delta_M$) research documents and finite verification script, included **verbatim** in full below.

> **Epistemic Status:**  
> - **Parts I–III** are written analytic research arguments (not kernel-checked Lean proofs and not claims of peer review).  
> - **Part IV** contains a standalone Python 3 verification script (`verify_404_dyadic_laws.py`, stdlib only) and its recorded finite-check output; finite checks validate the local algebra and exponents but cannot certify infinite-scale exceptional-set estimates or asymptotic conclusions.

---

## Summary of Results

| Part | Title | Main Result / Artifact | Status |
|---|---|---|---|
| **Part I** | Dyadic starting-index density upper bound | $\delta_G \ll_\varepsilon G^{-\beta+\varepsilon}$ for every $\varepsilon > 0$, $\beta = \log_2(4/3)$ | Preliminary analytic draft |
| **Part II** | Eight-term branching & exact tree dimensions | Even-only `cantorEmbedK2` dim $= 1/2$; all `ValidChoice` dim $= \log_2(6)/4$; static 8-term Case 3b tree dim $= s_8 = 0.86653999796\ldots$; full $K_2$ dim $= 1$ | Written analytic draft |
| **Part III** | Polynomial lower density & Cantor set for $K_2$ | $M^{-C} \le R_M \le \delta_M$ for all $M \ge M_0$ (explicit analytic constants; full-dimensional Cantor set) | Research proof (analytic) |
| **Part IV** | `verify_404_dyadic_laws.py` & recorded output | Independent finite integer/Fourier checks for 8-term windows, backward-phase reconstruction, root lifting, and cyclic bit counts | Executed & recorded |

---

## Table of Contents

1. **Part I** — Dyadic Starting-Index Density Upper Bound (approaching $\log_2(4/3)$)  
   *Original file:* `dyadic-starting-index-density-in-erdős-404-approaching-log₂-4-3.md`
2. **Part II** — Elementary Eight-Term Branching Tree & Exact Tree Dimensions  
   *Original file:* `eight-term-branching-exact-tree-dimensions-and-an-elementary-covering-proof.md`
3. **Part III** — Polynomial Lower Density & Full-Dimensional Cantor Set for $K_2$  
   *Original file:* `polynomial-lower-density-and-a-full-dimensional-cantor-set-for-k₂.md`
4. **Part IV** — Standalone Verification Script (`verify_404_dyadic_laws.py`) & Recorded Output  
   *Original file:* `verify-404-dyadic-laws-py-standalone-script-and-recorded-output.md`

---

<!-- BEGIN VERBATIM: dyadic-starting-index-density-in-erdős-404-approaching-log₂-4-3.md (15853 chars, 106 lines) -->

## Part I — Dyadic Starting-Index Density Upper Bound (approaching log₂(4/3))

*Original file:* `dyadic-starting-index-density-in-erdős-404-approaching-log₂-4-3.md` (15,853 chars, 106 lines)

# Dyadic starting-index density in Erdős #404: an exponent arbitrarily close to log₂(4/3)

**Research argument, preliminary.** The argument below gives, for every $\varepsilon>0$,
$$\delta_G\ll_\varepsilon G^{-\beta+\varepsilon},\qquad \beta=\log_2(4/3).$$
It does not give the endpoint constant or an exponent above it. Here $\delta_G$ is the natural density of starting integers admitting a finite sum of distinct factorials with two-adic valuation at least $G$ above that of their smallest factorial. The proof uses Branch's [weighted roots](https://raw.githubusercontent.com/oakplank/mathematics/main/erdos/404/weighted-roots.md), [global density](https://raw.githubusercontent.com/oakplank/mathematics/main/erdos/404/global-density.md), and the typical-window collision estimate in §§1–3 of [dimension one](https://raw.githubusercontent.com/oakplank/mathematics/main/erdos/404/dimension-one.md), all research drafts. The new steps are a short aligned block estimate, a weighted Fourier average over odd multipliers, and a deterministic averaging argument for the actual multipliers of the lifted roots. No conditional decorrelation assumption from [Durfee §11.3](https://raw.githubusercontent.com/AstroCat93/erdos-404-research/main/note.md) is used.

## 1. Reduction and notation

Write $v=v_2$, $o(a)=a/2^{v(a)}$ for nonzero $a$, $s_2$ for binary weight and $\mu$ for Haar probability on $\mathbb Z_2$. Set $\pi_i(x)=\prod_{l=1}^i(x+l)$, $\pi_0=1$. As in Branch, parity forces even $x$ and first bit 1; the word becomes $(x+2)P(x)$, where
$$b_i(x)=(x+1)\prod_{l=3}^i(x+l),\qquad P_n=1+\sum_{2\le i<n}e_i b_i,$$
with finite binary words padded with zeros. For counting, take the $e_i$ independent and fair. The Haar event is the desired natural density by uniform tail divisibility $v(\pi_i)\ge v(i!)$. Put
$$K=\lfloor\log_2G\rfloor,\quad m=4K+20,\quad A=\lceil 12\log_2(m+2)\rceil,\quad B=10A,\quad D=K-2B.$$
Take $K$ sufficiently large. On even $x$ let
$$s=\max_{3\le j\le m}v(x+j),\qquad U_i=v(b_i(x)).$$
**Do not include $j=2$** in this maximum. On $s<\infty$, $i\le m$, we have $i-A\le U_i\le i+s$, by counting multiples of powers of two. All Hasse derivatives of orders 0,1,2 of terms $b_j$, $j\ge i$, are divisible by $2^{i-A}$ for $2\le i\le m$: deleting at most three factors in $\pi_j$ costs at most three per valuation level through $\lfloor\log_2 j\rfloor$. For $j>m$ use monotonicity of $j-1-4\log_2 j$. The stratum $s$ is fixed at depth $s+1$ and has mass at most $m2^{-s}$. The event $s\ge D$ can be discarded at cost $O(m2^{-D})$.

## 2. Uniform small-ball bound at coefficient boundaries

For $2\le l<t\le m$, at a fixed even parameter with finite $s$, a prescribed target modulo $2^{U_t}$ has probability at most
$$ C2^{-\alpha(t-l)}\quad\text{under}\quad \sum_{l\le i<t}e_i b_i(x),\qquad \alpha> (1+\beta)/2. \tag{1}$$
Indeed take complete windows of eight starting at $i$ with $x+i\equiv0\pmod8$. After dividing by $b_i$ the coefficients are $\pi_j(y)$, $0\le j<8$, $y=x+i$. Later windows vanish through depth $U_{i+8}$. It suffices to test this window at relative depth $\min(11,v(\pi_8(y)))$. Let $M_y$ be its largest fiber size. In each run of 256 windows all $y=0,8,\ldots,2040\pmod{2048}$ occur. The histogram of $M_y$ is

| $M_y$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| count | 11 | 29 | 48 | 16 | 104 | 32 | 16 |

Here is a complete reproducible finite computation using ordinary integers:

```python
from collections import Counter
from math import prod
c = Counter()
for y in range(0, 2048, 8):
    a, p = [0], 1
    for j in range(8):
        a += [z+p for z in a]
        p *= y+j+1
    mod = min(2048, p & -p)
    c[max(Counter(z % mod for z in a).values())] += 1
M = prod(k**v for k,v in c.items())
assert 2**1024 * M < 3**1024
```
The successive conditional probabilities multiply, since the target may depend on previous bits but not later bits. Partial periods cost a constant. Thus $\alpha=1-(\log_2 M)/2048=0.7086004787\ldots$, sufficient by the displayed integer inequality.

## 3. Stationary prefixes and their cost

For $h\le D$, $s+3A+4\le h$, count length-$h$ prefixes $Z_h$ passing
$$v(P_h)\ge U_h,\quad v(P_h')\ge h-A,\quad v(P_h'')=1.$$
Then
$$\int_{\{x\ {\rm even},\ M_m^*=s\}} Z_h(x)\,d\mu(x)\le K^{O(1)}2^{-\alpha h},\tag{2}$$
where $M_m^*$ denotes the maximum defining $s$. Here are details of the adaptation of Branch's parameter count. Start at $n_0=s+3A+4$; pass from $n$ to $t=\min(h,2n-s-2A-3)$. This takes $O(\log K)$ steps by doubling the excess over $s+2A+3$. On each ball of depth $n-A-1>s$ the parent's tests are constant: $P_n''$ is even, and once the derivative passes, the value is fixed through depth $2(n-A-1)$. Extensions retain the derivative and curvature tests at parent precision. Since $U_t\le t+s\le2(n-A-1)$, the extended value test is at a fixed representative. By (1) at most $C2^{(1-\alpha)(t-n)}$ extensions pass. Each has derivative distances of valuation $1+v(y-z)$ on the ball by Taylor and curvature, hence its new derivative test costs a fraction at most $2^{-(t-n)}$. Qualifying children project to qualifying parents by tail bounds and divisibility. The initial count is at most $C2^{(1-\alpha)n_0}$ by (1); multiply by $\mu(M_m^*=s)\le m2^{-s}$ and the refinement factors $C2^{-\alpha(t-n)}$ to obtain (2).

Write $a=x\bmod2^K$ in $[0,2^K)$ and $n=2^K-a$. Discard $n<m$ at cost $m2^{-K}$, so $j=v(x+2)<K$. A witness satisfies $v(P(x))\ge G-j$. Whenever also $v(P')\ge D$, curvature follows from $P(-4)\in\{1,-2,4\}$: expand at even $x$ modulo eight to see its second Hasse coefficient is odd. The witness supplies the prefix for (2) at $h=D$ when $s+3A+4\le D$. Larger $s$ cost $K^{O(1)}2^{-D}$ by Haar. Thus the entire high-derivative-valuation event costs $K^{O(1)}2^{-\alpha D}$.

Now fix $d=v(P')<D$ and $s<D$, and put
$$L=\max(s,d)+B,\qquad N=\min\{i\ge2:U_i\ge L+d\}.$$
These data are fixed on each depth-$L$ ball once $d$ is specified. We have $L+d-s\le N\le L+d+A<m$ and $N\ge d+B$. For a random $P_N$, the expected number of even depth-$L$ balls of specified $s,N$ passing
$$v(P_N)\ge L+d,\qquad v(P_N')=d \tag{3}$$
is at most $K^{O(1)}2^{-\alpha N}$. Indeed the tests are constant on each ball by Taylor. If $s+3A+4>d$, there are at most $m2^{L-s}=K^{O(1)}$ balls and (1) applies up to $N-1$ since $U_{N-1}<L+d$. Otherwise (3) forces the $d$-prefix tests of (2) by truncation and curvature. The expected number of such balls before the extension is at most $2^{L-d+2}\int Z_d\,d\mu$ on the stratum, since $P_d$ has $d-2$ bits. Here $L=d+B$. Conditional on that prefix, use (1) on $[d,N-1)$, ignoring the last bit since $U_{N-1}<L+d$. This proves the assertion. The extra value tests from $d$ to $N$ are essential.

## 4. A weighted window estimate

Fix a large even window length $p=2w$ with $w$ odd, and $h=v(p!)=p-O(\log p)$. Define $S_y=\sum_{l=0}^{p-1} e_l\pi_l(y)$ modulo $2^h$ for independent fair bits, $f_h(t)=2^{-s_2(t\bmod2^h)}$, and
$$W(y,c)=\max_{b\bmod 2^h}\mathbb E f_h(b+cS_y),\qquad c\text{ odd}.$$
For independent uniform even $y$ and odd $c$ modulo $2^h$,
$$\mathbb E_{y,c}[-\log_2 W(y,c)]\ge \beta p-o(p).\tag{4}$$

First, for all but $o(1)$ of the even $y$, the law $\nu_y$ of $S_y$ has collision probability $\le2^{-p+o(p)}$. This follows directly from Branch's [dimension-one §3](https://raw.githubusercontent.com/oakplank/mathematics/main/erdos/404/dimension-one.md): at relative depth $\min(3p,v(\pi_p(y)))$ the collision bound holds outside $o(1)$ of parameters. Exclude also $\max_{1\le i\le p}v(y+i)>3\log_2 p$, of probability $O(p^{-2})$. Then the depth is between $h$ and $p+O(\log p)$, so coarsening to $h$ costs at most $2^{O(\log p)}$ by Cauchy. The coarsened law depends only on $y\bmod 2^h$.

For detail on the input: §2 there bounds by $O(2^{-cH})$ the Haar set where some signed factorial word with constant one has both value and derivative divisible by $2^H$. Its proof uses a signed pair count 5 or 3 on alternating pairs (per-bit exponent $\log_2(15)/4<1$), Taylor subdivision at successive lengths, and the nonzero anchor at $-4$ of valuation at most four. Removing that set for each translate $y+j$ at $H=C\log_2 p$ costs $o(1)$. For two words first differing at $j$, divide by $\pm\pi_j$ to obtain such a signed word at $y+j$; a collision requires value valuation $\ge h-v(\pi_j)\ge p-j-O(\log p)$ on the retained set. Unless $p-j=O(\log p)$, Hensel with derivative valuation below $H$ confines $y$ to at most $p$ balls of depth $p-j-O(\log p)$. Multiplying by $2^{-j-1}$ and summing, then applying Markov, gives the stated typical collision bound directly at depth $h$ as well.

Use unnormalized Fourier coefficients of a probability measure. Parseval gives $\sum_k |\widehat\nu_y(k)|^2\le2^{o(p)}$ for these typical $y$. For the probability measure proportional to $f_h$, the absolute Fourier coefficients are products of factors $a(t)=|2+e^{2\pi it}|/3$. At all characters of order $2^r$ their sum is at most $C2^{r/2}$. To check this, put $Tg(x)=\sum_{2z=x\bmod1}a(z)g(z)$ and $g(x)=1-b\cos(2\pi x)$, $b=2/25$. For $u=\cos^2(\pi x)$,
$$9(Tg)^2=10+(10b^2-16b)u+2(1-b^2u)\sqrt{25-16u}.$$
The tangent bound $\sqrt{25-16u}\le41/8-2u$ gives $18g^2-9(Tg)^2\ge .7452-.9392u+.4352u^2>0$. Thus $T^r1(0)\ll 2^{r/2}$; this counts even all characters of order dividing $2^r$.

The average of $|\widehat\nu_y(ck)|$ over odd $c$ for order $2^r$ is at most $2^{o(p)}2^{-(r-1)/2}$ by Cauchy. Fourier inversion, taking absolute values before the shift maximum, gives $\mathbb E_c W(y,c)\le (3/4)^h(1+Ch 2^{o(p)})$. Apply Jensen to $-\log_2$, using $W\le1$ for the atypical $y$. This proves (4).

## 5. Why the actual odd multipliers are uniform in the window average

For fixed $h$, over a long consecutive interval of even indices $i\ge2$, the pairs
$$(x+i\bmod 2^h,\ c_0\,o(b_i(x))\bmod 2^h)$$
are asymptotically uniform on the product of even residues and odd units, uniformly in even $x$, odd $c_0$ and interval location, provided the products are nonzero. To see this, partition into runs starting at $i_0$ with $x+i_0\equiv0\pmod {2^R}$ of length $2^R$, ignoring end fragments. For $0\le n<2^R$, $o(b_{i_0+n})/o(b_{i_0})=\prod_{l=1}^n o(x+i_0+l)$. Replace each factor by $o(l)$ modulo $2^h$ except for $l$ divisible by $2^{R-h}$. Thus on each subinterval of length $2^{R-h}$ this ratio is a fixed unit times $o(n!)$. The top $h$ bits of $n$ are fixed on that subinterval, and the bottom $h$ are fixed upon conditioning on $x+i_0+n\bmod2^h$; the intervening bits are fair and independent.

Modulo $2^h$, $o(n!)=\prod_{r\ge0} A_0(\lfloor n/2^r\rfloor)$, with $A_0(t)$ the product of odds through $t$, periodic modulo $2^h$ for $h\ge3$ because the product of all odd units is one (pair inverses and multiply the four self-inverses). Each factor depends on an $h$-bit window. Take disjoint interior blocks of $2h+2$ bits, each a two-bit center with $h$ zeros on each side when its buffers are zero. Condition on all buffer bits and on all other bits except centers with zero buffers. The number of these free centers tends to infinity in probability for fixed $h$ as $R\to\infty$. Their contributions multiply independently, because no $h$-bit window containing a free center sees another nonzero bit outside that center. Center values $0,1,3$ give identity and two fixed units congruent to 3 and 7 modulo 8, respectively, by the product formula (isolated $2^t$ and $3\cdot2^t$, $t\ge h$). These generate the unit group modulo $2^h$: the square of the first has difference from one of valuation three and repeated squaring increases that valuation by one, giving the subgroup $1\bmod8$; their residues generate modulo eight. Thus every nontrivial character has one-center expectation of modulus strictly less than one. Products converge to uniform by finite Fourier inversion. This proves the asserted averaging by first taking $R$ large and then the interval long. For fixed $h$ the uniform error in any bounded sum on intervals of length at most $m$ is $o(K)$ as $K\to\infty$.

## 6. Lift and weight the roots

Fix $p,h$ before taking $K$ large. A ball passing (3) carries exactly one root of every extension through $m$ by Hensel and the exact Taylor distance identity on that ball. The derivative there has valuation $d$. Its odd part modulo $2^h$ is fixed across all these extensions and points by $N-A\ge d+h$ and $L\ge d+h$. Likewise $o(b_i)$ modulo $2^h$ is fixed for all $N\le i\le m$ by $L\ge s+h$.

Let $r_i$ be the root of the truncation at $i\ge N$ and $r$ that of $P_m$. On revealing a block $i,\ldots,i+p-1$, the digits at positions $U_i-d$ through $U_i-d+h-1$ of $r+2$ have the law of a shift plus
$$-\frac{o(b_i)}{o(P_N')}\,S_{x+i}\pmod{2^h},$$
where $x$ is any representative of the ball. Indeed $v(r-r_i)\ge U_i-d$ by the distance identity, and the quadratic Taylor terms vanish modulo $2^{U_i+h}$ since $U_i\ge L+d\ge2d+h$. The tail after this block vanishes at that precision by $U_{i+p}-U_i\ge h$. Expand at $r_i$, divide by $2^{U_i}$ and the odd derivative part; the shift is the corresponding digits of $r_i+2$. These digit blocks are thus determined when revealed, even though later bits still move the root.

Use even starting indices $i\ge N$ with $i+p\le K+d-s$. All selected positions are at least $L$ and below $K$, since $U_{i+p}\le i+p+s$. For a fixed offset modulo $p$ the blocks are disjoint both in inputs and outputs. By §§4–5 the sum of $-\log_2 W$ over all eligible even starts is at least their number times $\beta p-o(p)$, up to $o_p(K)$ error (subscript means $p$ fixed). One of the $p/2$ even offsets attains at least the average of these sums. Choose this offset before revealing fresh bits; the types and multipliers are already fixed. Conditional expectations can now be multiplied successively, using the shift-uniform bound. Unselected digit factors are at most one.

The low $s$ digits of $r+2$ have at least $s-O(\log K)$ ones: for some $3\le l\le m$, $r+2\equiv-(l-2)\pmod{2^s}$, whose low digits are the complement of $l-3$. These are disjoint from the selected positions. Therefore, writing $\gamma=\beta-o_{p\to\infty}(1)$ with $\gamma\le\beta$, the conditional bound is
$$\mathbb E 2^{-s_2((r+2)\bmod2^K)}\le K^{O(1)}2^{-s-\gamma(K+d-s-N)+o_p(K)}.\tag{5}$$
Short or empty intervals cause only bounded losses for fixed $p$; a negative length weakens this inequality.

## 7. Stopping and conclusion

Branch's stopping index $n=2^K-a$ gives $t=n-1+s_2(a)-j\le G-j$ and $v(P_n(x))\ge t$ by Legendre at $2^K$. For a witness of slope $d<D$, $P_m$ has a root in the same depth-$K$ class by Hensel, since its value has valuation at least $K+d$ and $K>d$. Each extension to $n$ has fixed slope $d$ throughout the class, and by Taylor the successful measure per extension is at most $2^{d-t}$. Multiplying by $2^{n-m}$ extensions and $2^{m-2}$ to convert the prefix sum to expectation gives $2^{d-1-s_2(a)+j}$. Since $s_2(a)-j=s_2((a+2)\bmod2^K)-2$, this costs at most twice $2^d$ times the root weight in (5). Each relevant root lies in a ball passing (3), by truncating at $N$. Thus (§3 and (5)) the decay exponent for fixed $s,d,N$, apart from $o_p(K)+O(\log K)$, is
$$\alpha N+s-d+\gamma(K+d-s-N)\ge \gamma K+(\alpha-\gamma)\max(s,d)-(1-\alpha)d+(1-\alpha)s\ge \gamma K.$$
The first inequality uses $N\ge\max(s,d)+d-s$, the second $2\alpha>1+\beta$. There are polynomially many triples, and the discarded terms decay faster. Choose $p$ sufficiently large for the desired $\varepsilon$ and then let $K$ tend to infinity. This gives the stated bound since $2^K\le G<2^{K+1}$.

**Scope.** This is a proposed analytic proof, not a claim that the exponent is already present in the cited drafts or has been independently reviewed. The two-limit argument leaves an $o(K)$ loss, so an exact $O(G^{-\beta})$ claim would require additional control.

<!-- END VERBATIM: dyadic-starting-index-density-in-erdős-404-approaching-log₂-4-3.md -->

---

<!-- BEGIN VERBATIM: eight-term-branching-exact-tree-dimensions-and-an-elementary-covering-proof.md (9994 chars, 98 lines) -->

## Part II — Elementary Eight-Term Branching Tree & Exact Tree Dimensions

*Original file:* `eight-term-branching-exact-tree-dimensions-and-an-elementary-covering-proof.md` (9,994 chars, 98 lines)

# An elementary eight-term tree for $K_2$ and what the two Part VII trees can prove

**December 24, 2026. Written mathematics, not kernel-checked.** This note gives a short route to Steps 1 and 2, and isolates Step 3 from the new polynomial-density argument. All logs are base two. Write $v=v_2$ and $\pi_i(x)=\prod_{j=1}^i(x+j)$, with $\pi_0=1$.

## Results

* For the explicit even-only `cantorEmbedK2` image in [Part VII, pinned source](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/FractalDimensionPrimeTwo.lean), both the Hausdorff and box dimensions are **$1/2$**. For the tree of all `ValidChoice` sequences, both are **$\log 6/4$**. A mass bound with exponent $\log 6/4$ on the even-only image is therefore impossible. The predicate `InK2Cantor` in the [base file](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/CriticalPrimeTwoBase.lean) instead allows any witness. It is not the assertion of belonging to that particular image.
* A different static tree of Case 3b roots, with aligned eight-term blocks and a fixed, periodic alphabet, has both dimensions exactly $s_8=0.86653999796\ldots$. Its elementary cylinder-cover estimate holds at every $s<s_8$, in particular $s=3/4$ and $s=0.86$.
* Letting the fixed block size vary between constructions and using the signed-word estimate of [Branch, research draft, §§1–3](https://raw.githubusercontent.com/oakplank/mathematics/bfdb022fb08561b16a5567d5ee5c27f017890dfb/erdos/404/dimension-one.md) gives both dimensions **one** for $K_2$. This last dimension result was already established in that draft. None of the sharper Fourier claims in the polynomial-density proof is needed here.

## 1. The common root law

Put $x=2t$. Write $B_i(t)=(2t+1)\prod_{u=3}^i(2t+u)/2$ for $i\ge6$. This is [the pinned $Q_i$](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/CriticalPrimeTwoPoly.lean) divided by two. It is integral and all coefficients are divisible by $2^{\lfloor i/2\rfloor-2}$. For any tail bits starting at index at least six,
$$
 P_e(t)=t+1+\sum_{i\ge6}e_iB_i(t),\qquad
 2(x+2)P_e(t)=1+\pi_1(x)+\pi_2(x)+\sum_{i\ge6}e_i\pi_i(x).
$$
Thus $P_e$ is an isometry on $\mathbb Z_2$: a difference is $t-t'$ times an odd unit. It permutes each finite residue ring and has a unique root $T_e$ with $T_e$ odd. Therefore $X_e=2T_e$ belongs to $K_2$. The coefficient bound ensures continuity. At $x=-r$ for even $r\ge4$ the right side is an ordinary integer equal to one modulo $r-1$ and not zero. Hence $X_e\ne-r$ for all $r\ge3$.

Let $U_i(t)=v(B_i(t))$. Counting divisible factors, with the single deletion $x+2$ and the division by two, gives
$$
 U_i(t)\ge i-2-2\log(i+1),\qquad U_i(t)\le i+k\quad\text{if }v(x+u)\le k\ (3\le u\le i). \tag{1}
$$
The first bound also holds at a zero coefficient. For finite valuations, $U_{i+p}-U_i=v(\pi_p(x+i))$.

## 2. Static alphabets

Choose even length $p\ge2$, depth cap $H\ge1$, and even $I\ge\max(6,2H+4)$. Set all bits in $[6,I)$ to zero. Then $X_e\equiv-2\bmod 2^H$ independently of the remaining bits. For each block start $i=I+qp$, $q\ge0$, set
$$
 y_i=(i-2)\bmod2^H,\qquad g_i=\min\{H,v(\pi_p(y_i))\}.
$$
For each distinct residue of $\sum_{l=0}^{p-1}e_l\pi_l(y_i)\bmod 2^{g_i}$ choose one representing binary string of length $p$ (for example the first in numerical order). Let $N_i$ be their number. It is at least two by the constant coefficient and $g_i\ge1$. Use just these strings in this block. This is a periodic product of finite alphabets, determined before starting the tree.

**Separation.** At a first differing block $i$, evaluate the two polynomials at $t=T_e$ for the first word. The difference from that block is $B_i(t)$ times a relative difference nonzero modulo $2^{g_i}$, since $x+i\equiv y_i\bmod 2^H$. Every later term is divisible by $2^{U_i+g_i}$. Isometry of the other polynomial gives
$$
 v(X_e-X_{e'})=1+v(P_e(t)-P_{e'}(t))\le U_i(t)+H. \tag{2}
$$
The argument applies at any common test point $t$ with the required congruence and $B_i(t)\ne0$ to give $v(P_e(t)-P_{e'}(t))<U_i(t)+H$. In particular the map is injective. The rate in bits per index is
$$
 s_* = \frac{1}{p}\operatorname{mean}_{\text{one period}}(\log N_i). \tag{3}
$$
Uniform independent choice in each alphabet gives each prefix through $q$ blocks mass $2^{-s_*pq+O(1)}$, with an error bounded in terms of the period, not $q$.

**The two Part VII variants.** Here take $p=2$, $I=6$, starts $i=2j$, and the prescribed two or three choices instead of the just-constructed alphabets. The even-only map uses $\varnothing,\{2j\}$ for every $j$. The full tree also allows $\{2j+1\}$ at even $j$. At any odd $t$, the difference of the two nonempty options, after removing $B_{2j}$, has valuation $v(2t+2j)=1$ when $j$ is even. The following jump is $1+v(t+j+1)\ge2$. A difference against the empty choice has relative valuation zero with next jump at least one. Thus the separation statements hold with $H=2$ at all odd $t$, without using $x\equiv-2$ to higher precision. This is the first-difference mechanism of `tree_ultrametric_diff`. By `trunc2_cantorEmbedK2` and the displayed formula for the Part VII polynomial, the compatible even-only roots are exactly the named image. In (3) the two rates are $1/2$ and $(\log2+\log3)/4$, respectively.

## 3. Pole control at all depths using only prefix counts

For either construction let $k_r=\lceil L+12p\log(r+1)\rceil$, $r\ge3$. A sufficiently large fixed integer $L$ makes the simultaneous requirements $v(X_e+r)\le k_r$ retain at least half the product mass. Here are the details needed to avoid assuming that roots are Haar distributed.

A violation for even $r$ implies $v(P_e(-r/2))\ge k_r$ by isometry. For the periodic tree the congruence $-r\equiv-2\bmod 2^H$ is then automatic when $L>H$. For the Part VII variants $-r/2$ is necessarily odd. If two violating words first differ at a block $i<\min(r,k_r/2)$, then $B_i(-r/2)$ is nonzero and $U_i(-r/2)\le i+\log r$ by (1). Their value difference has valuation $<i+\log r+H<k_r$ for $L$ large, a contradiction. Thus every violating word shares one prefix through all those starts. There are at least $\min(r,k_r/2)/p-I/p-1$ of them, each with at least two choices, so the lost fraction is at most
$$
 2^{I/p+1}\big(2^{-r/p}+2^{-L/(2p)}(r+1)^{-6}\big).
$$
This is summable uniformly in $L$. For each fixed $r$, the nonzero integer anchor in §1, bounded in absolute value by $4(r-1)!$, rules out the violation once $L$ is large enough. First bound the tail of the series and then the finite remainder. Odd $r$ cannot violate the constraint. This proves the mass claim.

Normalize the restriction to these paths. All masses may be formed by finite product counts followed by decreasing limits. Each restriction involves finitely many digits at a time, so the surviving path set is compact. By (1) and (2), if two retained roots agree to depth $m$, they must share every block starting at
$$
 i<m-H-L-12p\log(m+1)-2.
$$
Otherwise the first difference gives a valuation below $m$. Hence for a constant $C_0$ independent of the ball and its depth, the mass of any cylinder $B_m$ is at most
$$
 C_0(m+1)^{12p}2^{-s_*m}\le C_s 2^{-sm}\quad(0<s<s_*),\quad C_s=C_0\sup_{m\ge0}(m+1)^{12p}2^{-(s_*-s)m}.
$$
Every finite cover of the path set by cylinders has sum of masses at least one by refinement. A countable cylinder cover has a finite subcover by compactness (or descend to a child with no finite subcover to obtain a contradiction). Consequently $\sum_i 2^{-s m_i}\ge C_s^{-1}$. A cover of the entire original image is also a cover of the retained subset, so this bound applies to the whole image. In the other direction, (1) shows that the prefix up to the first block starting at or after $m+10\log(m+2)+10$ determines the root modulo $2^m$ for large $m$. This gives at most $2^{s_*m+O(\log m)}$ classes, which proves the matching upper box and Hausdorff bounds. Thus both dimensions of each tree are $s_*$.

## 4. The eight-term certificate and the limit one

Take $p=8$, $H=11$, $I=26$. Then $y_i$ runs periodically through $0,8,\ldots,2040$ modulo $2048$. The minimum alphabet size is 92, the maximum is 192. Even using just 92 choices at each step gives $\log(92)/8=0.81544524\ldots$. The full rate is
$$
 s_8=\frac{1}{2048}\log\!\prod_{y=0,8,\ldots,2040}N(y)=0.86653999796\ldots>0.86.
$$
Here is the reproducible integer enumeration. The last comparison only uses integers. Each doubling step lists the old sums and those using the new coefficient, so no subset is missed.

```python
from collections import Counter
from math import log2, prod
A=[]; H=[]; F=[]
for y in range(0,2048,8):
    p=1; sums=[0]
    for j in range(8):
        sums += [u+p for u in sums]
        p *= y+j+1
    q=min(2048,p&-p)
    a=Counter(u%q for u in sums)
    A.append(len(a)); F.append(max(a.values())); H.append(q.bit_length()-1)
print(min(A), max(A), max(F), sorted(Counter(H).items()))
print(log2(prod(A))/2048,log2(min(A))/8)
assert prod(A)**100 > 1<<(2048*86)
```

Recorded output:

```text
92 192 8 [(7, 128), (8, 64), (9, 32), (10, 16), (11, 16)]
0.8665399979622105 0.8154452445071266
```

Finally let $p=2w$ with $w$ odd and $H=3p$, and take any allowed even $I$. Now the period contains every even $y\bmod2^H$. If $p_p(y)$ is the relative collision probability in §3 of Branch's draft, Cauchy–Schwarz gives $N(y)\ge1/p_p(y)$. The typical-block estimate there yields $\operatorname{mean}[-\log p_p(y)]\ge p-O(\log(p+2))$. Therefore $s_*\to1$. For each fixed $s<1$ choose one such tree with $s_*>s$ and use §3. Since the ambient $\mathbb Z_2$ has exactly $2^m$ depth-$m$ classes, this proves $\dim_H K_2=\dim_B K_2=1$. The actual projections of $K_2$ are contained in the finite sets in the question, so $\log|K_2^{(M)}|/M\to1$ as well. This last limit alone gives no polynomial rate.

<!-- END VERBATIM: eight-term-branching-exact-tree-dimensions-and-an-elementary-covering-proof.md -->

---

<!-- BEGIN VERBATIM: polynomial-lower-density-and-a-full-dimensional-cantor-set-for-k₂.md (40907 chars, 408 lines) -->

## Part III — Polynomial Lower Density & Full-Dimensional Cantor Set for K₂

*Original file:* `polynomial-lower-density-and-a-full-dimensional-cantor-set-for-k₂.md` (40,907 chars, 408 lines)

# A polynomial lower bound for the dyadic cancellation set of Erdős #404

**Research proof, December 24, 2026.** This is an analytic argument, not a Lean proof or a claim of peer review. The Fourier and root-collision steps below are proposed additions to the earlier dimension argument. Constants have been chosen to make the losses easy to separate, not for numerical utility.

## 1. Statement, notation and provenance

All logarithms in this note are base two. Put $v=v_2$, $v(0)=+\infty$ and
$$
\pi_i(y)=\prod_{r=1}^i(y+r),\quad \pi_0=1,\quad V_i(y)=v(\pi_i(y)),\quad J_i(y)=v(y+i+1).
$$
Write $K_2$ for the set of $x\in\mathbb Z_2$ satisfying $1+\sum_{i\ge1}e_i\pi_i(x)=0$ for at least one binary sequence. Let $A_M$ be the set of residue classes admitting this equality modulo $2^M$. Terms $i\ge 2M$ vanish modulo $2^M$ as soon as $M\ge1$. Thus $A_M$ is exactly the finite set in the question, not a definition that assumes liftability. Write
$$
R_M=2^{-M}|K_2\bmod 2^M|,\qquad \delta_M=2^{-M}|A_M|.
$$

**Proposed theorem.** With the explicit constants below, for all $M\ge M_0$,
$$
 M^{-C}\ \le\ R_M\ \le\ \delta_M.
\tag{1}
$$
In fact a fixed positive part of a single fair-bit root distribution has normalized quadratic energy at most $M^{C/2}$. Consequently, there is one Cantor subset of $K_2$ with a cylinder mass bound $O((m+1)^{C+2}2^{-m})$. In particular the Hausdorff and both box dimensions are one. The same limit holds using the finite sets $A_M$.

**Starting points.** The finite problem and the earlier cardinality bounds are in the pinned [base](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/CriticalPrimeTwoBase.lean), [Part VI](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/PowerSavingPrimeTwo.lean) and [Part VII](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/FractalDimensionPrimeTwo.lean). Jacob Branch's [November 29 research draft, §§1–4](https://raw.githubusercontent.com/oakplank/mathematics/bfdb022fb08561b16a5567d5ee5c27f017890dfb/erdos/404/dimension-one.md) already gives dimension one and describes the polynomial lower bound as open. The signed-word and typical-block arguments in §2 below are from that draft, restated with quantitative slack. The fixed-parameter block method and simple root seed also follow that line of work. This note attempts to go from dimension one to (1), not to claim priority for the dimension statement.

**Idea.** An estimate costing even a small fixed fraction of the bits at every scale is not enough. Instead count pairs of roots according to the first distinct bit $j$ of their words. At depth comparable to $j$ use a polynomial bound for collisions of ordinary rising-product sums. Far beyond $j$ the two slopes separate; the Fourier contribution of the *last digit only* then decays exponentially. This makes the extra factors summable. Two points matter: the Fourier estimate has to work simultaneously for all admissible slopes, and the restriction to good roots must be delayed until it is determined by the revealed bits.

**Meaning of probabilities.** A depth-$m$ cylinder is a residue class modulo $2^m$. Write $\mu$ for uniform class mass ($2^{-m}$ for each such cylinder). Probabilities at finite precision are fractions of bit words or of residue classes. A sequence of simultaneous exclusions at all depths is interpreted by decreasing limits of finite restrictions. All union bounds below can first be used for finite families. No measure-theoretic dimension theorem is needed.

**Constants.** The following choices specify the bounds, including a deliberately very large starting point:
$$
\begin{gathered}
b=2^{-80},\quad \rho=2^{-90},\quad \sigma=2^{-120},\quad \kappa=2^{-160},\\
B=2^{128},\qquad D_*=512,\qquad \Delta=2^{-2^{144}},\qquad c=\Delta^6,\\
\xi=c^3,\qquad \epsilon=c^5,\quad P=2c^{-32}+2,\quad H=3P+4,\quad I=4H,\\
E_P=2^{6P},\quad N_0=2^{20P},\qquad C=c^{-20},\qquad M_0=2^{2N_0}.
\end{gathered} \tag{2}
$$
In particular $P/2$ is odd. $B$ is a phase-counting length, not the collision block length $P$. Constants such as $E_P$ below are **additive in a base-two exponent**. The elementary scale comparisons used below are collected at the end.

## 2. Two input bounds and their uniform block consequence

For any run of $l$ consecutive factors the sum $V$ of their valuations satisfies
$$
 V\ge v(l!)=l-s_2(l)\ge l-1-\log(l+1),\qquad V\le l+k\ \text{if every valuation is at most }k.
\tag{3}
$$
Here $s_2$ is the number of ones in the binary expansion. These inequalities follow by counting at least $\lfloor l/2^a\rfloor$ and at most $l/2^a+1$ multiples of $2^a$ at each level. Deleting at most $r$ factors gives the lower bound $l-s_2(l)-r\lfloor\log l\rfloor$ for $l\ge1$ by summing up to $\lfloor\log l\rfloor$. This applies to every term in Hasse derivatives (Taylor coefficients) of fixed order. In particular infinite words can be truncated uniformly for value and derivative tests.

### 2.1. Signed transversality

A signed word is $F=1+\sum_{i\ge1}d_i\pi_i$, with $d_i\in\{-1,0,1\}$. Let $\mathcal T_h$ be the set of $y$ where *some* such word has both value and first derivative divisible by $2^h$. Then
$$
 \mu(\mathcal T_h)\le 2^{-2^{-64}h}\qquad(h\ge2^{150}). \tag{4}
$$
Here and later, tests at depth $h$ are unions of depth-$h$ classes. We include details of Branch's counting proof to specify constants. Only even $y$ can pass. For even $i$, the pair of terms $i,i+1$ has common valuation $V_i$. At the next jump $J=v(y+i+2)$ the divided sum prescribes $d_i-d_{i+1}\bmod 2^J$, with at most five choices if $J=1$, three otherwise. The two types alternate. The cost per digit in a run of pairs is at most $\gamma=\log(15)/4<1-1/64$ bits, with an end factor at most two; $15^{16}<2^{63}$.

For $r=2,3,4$, $D\ge2^{100}$ and $0\le u\le D/2^{20}$, count the event of a word with $v(F^{[s]}(y))\ge D$ for $0\le s<r$ but $v(rF^{[r]}(y))\le u$. Set
$$
 A=\lceil8\log(D+2)\rceil+10,\quad t_n=n-A,\quad q=\lfloor D/3^{16}\rfloor,\quad n_\ell=2^{16-\ell}3^\ell q,\quad L=\lfloor D/2^{20}\rfloor.
$$
Discard any of the first $D$ factors with valuation $>L$, at cost at most $D2^{-L-1}$. Count prefixes of indices $0,\ldots,n-1$ passing at $t_n$ with the same upper cap $u$. By (3) with deletions, terms at indices $\ge n$ have all Taylor coefficients through order four divisible by $2^{t_n}$. Thus at each step $n\to N=3n/2$ the conditions project to the parent, and all the tests at the parent are fixed on a depth-$t_n$ class.

On such a class an extension $Q$ has $Q'\equiv0\bmod 2^{t_n}$, so $Q\bmod 2^{t_N}$ is constant since $2t_n\ge t_N$. Apply the pair count at its representative to every complete pair from $n$ ending before $t_N-L$ (that is, $i+2\le t_N-L$). The number of extensions that need to be tested is at most $2^{\gamma(N-n)+2(A+L+4)}$. For each one, $Q^{[r-1]}$ on the class is affine modulo $2^{t_N}$ with linear coefficient $2^{t_n} rQ^{[r]}$ evaluated at the representative. The relative mass passing is at most $2^{-(N-n)+u}$. Starting with at most $2^{2n_0}$ words, the expected final count has base-two logarithm at most
$$
 2n_0-(n_{16}-n_0)/64+16(2A+2L+8+u)\le -D/100.
$$
For this last inequality use $n_{16}\ge D-3^{16}$ and $n_0\le(2/3)^{16}D$. Including the discards, the event has mass at most $2^{-D/2^{21}}$.

Use this first with $r=2,D=h,u=\lfloor h/2^{20}\rfloor=:h_2$. If the cap fails then $v(F^{[2]})\ge h_2$. Next use $r=3,D=h_2,u=\lfloor h_2/2^{20}\rfloor=:h_3$. If that cap too fails, all Taylor coefficients through order three have valuation at least $h_3$. At $-4$ one has $F(-4)=1-3d_1+6d_2-6d_3\ne0$, of absolute value at most $16$. Taylor expansion from even $y$ shows that the order-four term must have valuation at most four, as all other terms are divisible by $32$. Hence $F^{[4]}(y)$ is a unit. Use $r=4,D=h_3,u=2$. The three bounds imply (4). One can use finite truncations throughout, including in the evaluation at $-4$.

### 2.2. Typical blocks

For even $y$, let $p_P(y)$ be the probability that two independent fair binary sums on $\pi_0(y),\ldots,\pi_{P-1}(y)$ agree to depth $\min(3P,V_P(y))$. Then
$$
 \operatorname{mean}_{y\ {\rm even}\bmod 2^{3P}}\big[-\log p_P(y)\big]\ \ge\ (1-\epsilon)P. \tag{5}
$$
Here is the estimate with our choices. Put $h=\lfloor\epsilon P/100\rfloor$. Discard a factor of valuation $>P$ in the first $P$ or any $y+j\in\mathcal T_h$, $0\le j<P$. The total discarded even-coset fraction is at most $4P2^{-2^{-64}h}$. On the remainder $V_P\le2P$. For a first disagreement at $j$ (probability $2^{-j-1}$), divide the difference by $\pm\pi_j(y)$ to get a signed polynomial in $y+j$ independent of the parameter. A collision requires valuation at least $k_j=\lfloor P-j-1-\log(P+1)\rfloor$. For $j\le P-4h$, $k_j>2h$, and (4)'s exclusion forces derivative valuation $<h$. Each fixed polynomial of degree $\le P$ confines these parameters to at most $P$ root balls of depth $k_j-h$: Newton iteration from a value of valuation $k>2d$ and derivative valuation $d$ preserves that derivative valuation, with first displacement of valuation at least $k-d$ and strictly improving subsequent displacements. The polynomial is nonzero by its value at $-4$.

Average over the other bits and sum $2^{-j-1}\cdot 2P2^{h-k_j}$ over the early disagreements. All later disagreements together with identical words cost at most $2^{-P+4h}$. Thus the integral on the retained even parameters is at most $2^{-P+5h}$. Markov's inequality gives $p_P\le2^{-P+6h}$ except on an additional fraction $2^{-h}$. Both exceptional fractions together are $<\epsilon/2$. This proves (5).

### 2.3. A deterministic bound stable under changes of coefficients

Let $X_y=\sum_{i\ge0} e_i\pi_i(y)$ with independent fair bits, **including index zero**. Write $\nu_y$ for its law and
$$
 C_n(y)=2^n\Pr(X_y\equiv X'_y\bmod 2^n),\qquad
 f_{y,n}(t)=\left|\widehat\nu_y(t/2^n)\right|=\prod_{i\ge0}|\cos(\pi t\pi_i(y)/2^n)|.
$$
In this formula the plain $\pi$ in the cosine is the circular constant. Products stop by index $2n$. Orthogonality on the cyclic group gives $C_n(y)=\sum_{t\bmod 2^n} f_{y,n}(t)^2$.

Suppose $J_i(y)\le k$ through the first $2n$ factors. Even if each coefficient is separately multiplied by a unit $u_i\equiv1\bmod 2^{3P}$, the normalized collision energy of the modified sum satisfies
$$
 C_n^{\boldsymbol u}(y)\le 2^{\epsilon n+k+E_P}. \tag{6}
$$
Indeed take successive full blocks $[i,i+P)$ with $i=0$ or $1$ initially so $y+i$ is even and with $i+P\le n-k$. For a collision, condition on all earlier bits, subtract and divide by $\pi_i(y)$. A necessary relative test has depth $\min(3P,V_{i+P}-V_i)$, since $V_{i+P}\le n$ and all later terms vanish there. The units disappear in that test. The probability of any specified difference is at most the zero-difference probability $p_P(y+i)$ by Cauchy–Schwarz. The types $y+i\bmod 2^{3P}$ cycle through all even residues in $2^{3P-1}$ blocks because $P/2$ is odd. Multiply the conditional bounds and apply (5) to full periods. Omitting a period and the end fragments loses at most $P(2^{3P-1}+2)+1<E_P$ indices besides $k$. This proves (6), including the trivial short ranges.

## 3. Uniform separation on the primitive Fourier layer

Here is the first additional input needed for a polynomial bound. For $n\ge N_0/8$, outside depth-$n$ classes of total mass at most $2^{-2\xi n}$, the following estimates hold:
$$
 \max_{t\ {\rm odd}}f_{y,n}(t)\le 2^{-bn}, \tag{7}
$$
$$
 \sum_{t\ {\rm odd}\bmod 2^n} f_{y,n}(t)f_{y,n}(\alpha t)\le 2^{-cn}
 \qquad\big(H\le v(\alpha-1)\le\kappa n\big).
 \tag{8}
$$
The exceptional set in (7) alone has mass at most $2^{-\kappa n/2}$. Crucially the same exceptional set for (8) works **simultaneously for every indicated unit** $\alpha$. A bound obtained only for each fixed unit would not be enough.

### 3.1. Recording a phase backwards

Discard $J_i>\kappa n$ for any $0\le i<2n$, at cost at most $2n2^{-\kappa n}$. Put $N=\lfloor(1-4\kappa)n\rfloor$, $L=\lfloor\kappa n\rfloor+1$. Within a fixed low-$L$ class of $y$, all these $J_i$ are fixed. For a frequency $u\bmod 2^n$ with $h=v(u)\le\kappa n$, write
$$
 r_i=n-h-V_i,\qquad \theta_i(u)=u\pi_i(y)/2^n\pmod 1=a_i/2^{r_i}\quad (0\le i\le N),
$$
with $a_i$ odd modulo $2^{r_i}$. By (3), $2\kappa n\le r_N\le4\kappa n+2+\log(n+1)\le5\kappa n$. The backwards equation is
$$
 (y+i+1)a_i\equiv 2^{J_i}a_{i+1}\pmod {2^{r_i}},\qquad r_i=r_{i+1}+J_i. \tag{9}
$$
Start by specifying $y\bmod 2^{r_N}$ and $a_N$, at cost at most $2r_N$ bits. Each step back costs at most $2J_i$ bits: extend $y$ by $J_i$ bits and choose the remaining $J_i$ bits of $a_i$. At the end include the top $h$ bits of $y$; $a_0$ specifies $u$.

Two savings will be used. Write $\|\theta\|$ for the distance to the nearest integer.

1. If $J_i\le D$ and $\|\theta_i(u)\|<\tau$ with $2\tau<2^{-2D}$, there is **at most one** backward step. Indeed the old $y$ and $a_{i+1}$ already determine $a_i$ modulo $2^{r_{i+1}-J_i}$ by dividing (9) by $2^{J_i}$. The allowed phases are spaced by $2^{-2J_i}$. The recovered odd $a_i$ then fixes the extension of $y$ by (9).
2. Over $[l,r)$, if the extension of $y$ down to the left endpoint is specified, then $a_r$ determines $a_l$ modulo $2^{r_r}$, by dividing out the product's power of two. This costs $S=V_r-V_l$ bits for the parameter. If $\|\theta_l(u)\|<\tau$ with $2\tau<2^{-S}$, the phase at $l$ is unique, so no phase bits need be paid. Its forward images specify the intermediate phases. This also works at any later anchor in the interval, leaving only the phase choices **before** that anchor to be paid.

In particular no uniformity in the unknown high bits of $y$ is being assumed. For use in bounding costs, counting the multiples of $2^a$ gives
$$
 \sum_{i<N:\ J_i>D}J_i\le (D+2)n/2^{D+1}+D+\kappa n. \tag{10}
$$
Indeed use $D\#\{J_i>D\}+\sum_{a>D}\#\{J_i\ge a\}$ and the cap.

### 3.2. One frequency

Take $h=0$, $D=10$, $\tau=2^{-24}$. Count all $(y,u)$ for which fewer than $\tau n$ of the first $N$ phases have distance $\ge\tau$. Record their locations using at most $0.001n$ bits (bound the binomial sum by $(n+1)(e/\tau)^{\tau n}$). Use the first saving at every remaining location with $J_i\le D$. The total count, including all low classes, has logarithm at most
$$
 L+10\kappa n+0.001n+2D\tau n+2((D+2)n/2^{D+1}+D+\kappa n)<n/2.
$$
Thus the fraction of parameters with even one such odd frequency is at most $2^{-n/2}$ besides the cap discard. For all others, use $|\cos(\pi t)|\le 2^{-\|t\|^2}$ at least $\tau n$ times. Since $\tau^3>b$, this proves (7) with the claimed individual exceptional rate.

### 3.3. Two frequencies without a union bound over slopes

Let $Q(y)$ count ordered pairs $(u,v')$ modulo $2^n$ with both frequency valuations at most $\kappa n$ for which fewer than $\Delta n$ locations $i<N$ have
$$
 \|\theta_i(u)\|\ge\Delta\quad\text{and}\quad \|\theta_i(v')\|\ge\Delta. \tag{11}
$$
Set $Q=0$ on the cap discard for this count. We show
$$
 \mathbb E_y\sqrt{Q(y)}\le 2^{\rho n/4},\qquad
 \mu\{Q>2^{\rho n}\}\le 2^{-\rho n/4}. \tag{12}
$$

Partition $[0,N)$ into adjacent chunks of length $B$. Mark a chunk bad if it is incomplete, if it contains (11), or if one of its $J_i>D_*$. There are at most $B(\Delta n+n/2^{D_*+1}+2)$ indices in bad chunks. By (10) their total valuation $S_{\rm bad}$ is at most
$$
 D_* B(\Delta n+n/2^{D_*+1}+2)+(D_*+2)n/2^{D_*+1}+D_*+\kappa n<2^{-150}n.
$$
In a good chunk color an index red if the first phase has distance $<\Delta$ and blue otherwise, so blue forces the second phase small. Record only: bad, monochrome and its color, or initial color and the first switch $a\to a+1$. At most $(2B+3)^{n/B+1}$ patterns occur.

Fix a low parameter class, the two frequency valuations and a pattern. For each $y$ in the class, project the possible pairs onto the two separate frequencies, with sizes $U_y,W_y$. We may enlarge each projection by retaining just the indicated small phases for its color. Count $\sum_y U_y$ and $\sum_y W_y$ by separate backward records. The following are **combined costs in the two logarithms** for any chunk $[l,r)$ of total valuation $S$:

* Bad: pay at most $4S$.
* Monochrome: the first saving of §3.1 for its color, and the unrestricted cost for the other, total $2S$.
* With a switch: on $[l,a)$ use the monochrome rule. On $[a,r)$ pay for the parameter extension in both records. The first color has a small phase at $a$ and the second at $a+1$. The second saving of §3.1 applies since $2\Delta<2^{-BD_*}$, leaving only $J_a\le D_*$ extra phase bits in the second record to get from $a+1$ to $a$. Total at most $2S+D_*$. No later colors in this chunk need to be recorded.

Thus, for every pattern actually occurring, the logarithm of the product of the two sums is at most
$$
 2V_N+2S_{\rm bad}+D_*(n/B+1)+22\kappa n.
$$
The last term covers both initial and final records. For each $y$ the number counted for this pattern is bounded by $U_yW_y$. Take the square root, sum over $y$ using Cauchy–Schwarz, divide by $2^n$ and sum over classes, both valuations and patterns using $\sqrt{\sum z_i}\le\sum\sqrt{z_i}$. This gives the logarithmic bound
$$
 L+2\log(n+1)+(n/B+1)\log(2B+3)+V_N-n+2^{-150}n+\tfrac{D_*}2(n/B+1)+11\kappa n\le\rho n/4.
$$
Here $V_N\le N+\kappa n\le n$. This proves (12) by Markov's inequality. Notice that this argument counts parameter-frequency *projections*, not pairs of phases for an independently randomized parameter.

### 3.4. From phase separation to (8)

In addition discard $J_i>c^2 n$ through the first $2n$ factors at cost $\le2n2^{-c^2 n}$. This cap is independent of the rate $\epsilon=c^5$ used in (5). Work outside these exclusions and those in (7), (12). For any allowed $\alpha$, set $u=(1+\alpha)t$, $v'=(1-\alpha)t$ for odd $t$. Both frequency valuations are at most $\kappa n$ because $v(1+\alpha)=1$. The map is at most two-to-one. Thus at most $2^{1+\rho n}$ of these $t$ have fewer than $\Delta n$ locations satisfying (11), **whatever the choice of** $\alpha$. Their contribution is at most $2^{1+\rho n-2bn}$ by (7).

For each remaining $t$ put $A_i=\cos^2(\pi\theta_i(t))$ and $B_i'=\cos^2(\pi\theta_i(\alpha t))$. At every location in (11) we have
$$
 |A_i-B_i'|=|\sin(\pi\theta_i(u))\sin(\pi\theta_i(v'))|\ge4\Delta^2.
$$
Consequently $\sqrt{A_iB_i'}\le e^{-2\Delta^4}(A_i+B_i')/2$, by $\sqrt{1-z^2}\le e^{-z^2/2}$ applied to the relative difference. Elsewhere use ordinary arithmetic-geometric mean. The product of the arithmetic means is the average of the squared Fourier magnitudes for sums with coefficients multiplied independently by $1$ or $\alpha$. These are precisely changes allowed in (6). Sum over all frequencies to bound this nonnegative contribution. The result is at most
$$
 2^{1+\rho n-2bn}+e^{-2\Delta^5 n}\,2^{\epsilon n+c^2 n+E_P}\le2^{-cn}.
$$
The discarded mass is bounded by $2^{-2\xi n}$. This proves (8). No choices of $\alpha$ are enumerated in the exceptional mass.

## 4. A signed, derivative-resolved density increment

We need better than (6) at a parameter known to be good at every sufficiently large depth. In this section the digits $d_i$ for $i\ge1$ are independent differences of two fair bits. Define $F$ as in §2.1 and set
$$
 Z_{n,d}(y)=2^n\Pr\{v(F(y))\ge n,\ v(F'(y))=d\},\qquad Z_n(y)=2^n\Pr\{v(F(y))\ge n\}.
$$
For $n\ge N_0$, outside a union of depth-$n$ classes of mass $\le2^{-2\xi n}$ we claim
$$
 |Z_{n,d}(y)-Z_{n-1,d}(y)|\le 2^{-\xi n}\qquad(0\le d\le\sigma n). \tag{13}
$$

Discard any $J_i>\sigma n$ in the first $4n$ factors. Put $a=\lceil 2n/3\rceil$ and take the first $i$ with $V_i\ge a+d$. Write $w=V_i=a+d+g$ and $h=n-w$. On a remaining class modulo $2^a$, $i,w$ are fixed, $0\le g\le\sigma n$, $a+d-\sigma n\le i\le 2(a+d)$ and $n/4\le h\le a$. The derivative of the suffix starting at $i$ has valuation at least $w-\sigma n$ by factoring out $\pi_i$ and using the product rule. Thus its value is constant to depth $n$ on this class, by Taylor expansion and $2a\ge n$, and it cannot affect the derivative test at $d$.

Fix a representative $y_0$. A prefix $F_{<i}$ must have value divisible by $2^{a+d}$ and derivative valuation exactly $d$ at $y_0$. These tests are necessary for either of the two consecutive levels. For an eligible prefix and $y=y_0+2^az$, modulo $2^{n-a-d}$ we have
$$
 \frac{F(y)}{2^{a+d}}\equiv A+pz+2^g q\,(X_{y_0+i}-X'_{y_0+i}), \tag{14}
$$
where $p=F'_{<i}(y_0)/2^d$ and $q=\pi_i(y_0)/2^w$ are odd, $A=F_{<i}(y_0)/2^{a+d}$, and the copies of the window sum are fresh. This includes the digit at $i$.

For clarity, a law on $\mathbb Z/2^l$ with probability mass function $p_l$ has normalized density $2^lp_l$ in the uniform average. Pulling the normalized density at $l-1$ back to depth $l$ retains exactly the even characters. The squared mean of the difference of the two normalized densities is therefore the sum of squared Fourier coefficients at odd characters. In (14) put $l=n-a-d$. The affine parameter with odd slope ranges uniformly; $2^g$ in the random term repeats each odd character of depth $h=l-g$ exactly $2^g$ times. The difference of two independent copies has Fourier magnitudes $f^2$. Taking the triangle inequality over prefixes thus gives
$$
 \|Z_{n,d}-Z_{n-1,d}\|_{2,\text{class}}
 \le 2^{a+d}\Pr(\text{eligible})\left(2^g\sum_{t\ {\rm odd}\bmod 2^h} f_{y_0+i,h}(t)^4\right)^{1/2}. \tag{15}
$$
Here the prefactor is at most $2C_{a+d}(y_0)$. Indeed the suffix vanishes at depth $a+d$, and the prescribed difference $-1$ of the sums starting at index one has probability at most the probability of difference zero by Cauchy–Schwarz. Inserting a zero bit difference at index zero costs a factor two.

Discard failure of (7) at any possible $y+i,h$. These are tests known on the depth-$a$ class; their combined full Haar cost is at most $4n^2 2^{-\kappa n/8}$. By (6) the two energies $C_{a+d}(y_0)$ and $C_h(y_0+i)$ are each at most $2^{2\sigma n}$, since the factors needed lie within the first $4n$. Bound the fourth-power sum in (15) by $2^{-2bh} C_h(y_0+i)$. The resulting norm is at most $2^{-bn/8}$. Chebyshev's inequality, then a union over $d$, gives (13), since
$$
 4n2^{-\sigma n}+4n^2 2^{-\kappa n/8}+(n+1)2^{-bn/4+2\xi n}\le2^{-2\xi n}.
$$

Let $\mathcal E_n$ be the union of the exceptional sets for (7), (8), (13) and $\mathcal T_n$, enlarging them to include any cap discards actually made in their proofs. For $n\ge N_0$ it is a union of depth-$n$ classes with
$$
 \mu(\mathcal E_n)\le2^{-\xi n}. \tag{16}
$$
The unweighted existence test $\mathcal T_n$ is important: (13) alone says nothing about a possible singular mass where the derivative vanishes.

## 5. A single root law and transfer of the exceptions

### 5.1. Root parametrization and poles

For $x=2t$ put
$$
 R_i^*(t)=\frac{(2t+1)\prod_{r=3}^i(2t+r)}2=(2t+1)(t+2)\prod_{\substack{3\le r\le i\\r\ne4}}(2t+r),\quad U_i=v(R_i^*(t))\quad(i\ge4).
$$
Use independent fair bits from $I$ onward and define
$$
 P_e(t)=t+1+\sum_{i\ge I}e_iR_i^*(t).
$$
The original binary word with bits one at $1,2$ and zero at $3,\ldots,I-1$ is exactly
$$
 1+\pi_1(2t)+\pi_2(2t)+\sum_{i\ge I}e_i\pi_i(2t)=2(2t+2)P_e(t). \tag{17}
$$
Each $R_i^*$ has coefficients divisible by $2^{\lfloor i/2\rfloor-2}$ by its even factors. The series is therefore defined on every residue ring and all its non-seed terms have coefficients divisible by $2^H$. In particular $P_e$ is an isometry: $P_e(t)-P_e(t')$ is $t-t'$ times an odd unit. On each finite ring it is a permutation. Its compatible zeros give a unique $T(e)\in\mathbb Z_2$ with $2T(e)\in K_2$. All truncated versions are also isometries. Write $\lambda$ for the law of $T(e)$.

For $i\ge4$ one has $U_i\ge i-2-2\log(i+1)$ by (3) with one deletion and division by two. If $v(x+r)\le k$ for $3\le r\le i$, then $U_i\le i+k$, by counting multiples on $3,\ldots,i$. Also $U_{i+1}-U_i=v(x+i+1)$ whenever finite, and $(R_i^*)'$ has valuation $\ge U_i+1-k$ under this cap, by differentiating the product. The omitted factor $x+2$ needs no cap.

Restrict to the compact set of root parameters satisfying
$$
 v(2T+r)\le k_r:=\lfloor P^3+100\log(r+1)\rfloor \qquad(r\ge3). \tag{18}
$$
This keeps mass at least $3/4$. Only even $r\ge4$ matter. By isometry a violation requires $v(P_e(-r/2))\ge k_r$. The left side of (17) at $x=-r$ is an integer congruent to $1\bmod (r-1)$ of absolute value at most $4(r-1)!$. In particular it is nonzero, and for $r\le8I$ the violation is impossible since $2+r\log r<P^3$. For $r>8I$, keep the random bits at even indices $I\le i\le\min(r-1,\lfloor k_r/2\rfloor)$. At $-r/2$ their coefficients have distinct valuations (a new even factor intervenes at each step), all $\le i+\log r<k_r$. Given all other bits, at most one choice of these selected bits can hit a specified target modulo $2^{k_r}$, by taking a first difference. The probability is at most
$$
 2^{I/2+2}\big(2^{-r/2}+2^{-P^3/4}(r+1)^{-25}\big).
$$
The sum over $r>8I$ is $<1/4$. Denote the restricted, unnormalized distribution by $\lambda_0$.

### 5.2. A near-full energy estimate for the transfer only

For $n\ge N_0$ we first show
$$
 2^n\sum_{z\bmod 2^n}\lambda_0(z)^2\le 2^{2\epsilon n}. \tag{19}
$$
Here $\lambda_0(z)$ means the mass of the depth-$n$ class of $z$. This is a preliminary estimate, not the desired polynomial one. Put $k'=\lceil P^3+100\log(10n+2)\rceil$ and let $i_0$ be the first even integer at least $I+8(k'+3P+1)$. Reveal two independent word prefixes ending before $i_0$. The first prefix determines the first root $t$ to depth $k'+3P+1$ by the lower bound on $U_{i_0}$ or by coefficient divisibility. Hence the necessary caps $v(2t+r)\le k'$ up to $n$ are known. Reject a failure now; do **not** require the eventual restrictions on the tails. All $U_i$ needed and the block types $2t+i\bmod2^{3P}$ are now known.

Use consecutive $P$-blocks from $i_0$ with $i+P\le n-k'$. At the start of a block let $t_i$ be the zero of the first prefix truncated just before $i$. Then $t_i\equiv t\bmod 2^{U_i}$, since the tail at $t$ vanishes at that depth and the prefix is an isometry. If the two roots agree to depth $n$, the difference of the two words at $t$ vanishes to depth $n$. This difference can be evaluated instead at $t_i$ to depth $U_i+3P$, since its coefficients are divisible by $2^H$. Levels $U_i,U_{i+P}$ at $t_i$ are unchanged by the known low residue. Thus at the required depth
$$
 U_i+\min(3P,U_{i+P}-U_i)\le n
$$
the terms from $i+P$ onward vanish. Dividing by $R_i^*(t_i)$, the new block must meet a prescribed difference target, conditional only on the two earlier prefixes, for coefficients $\pi_\ell(2t_i+i)$, $0\le\ell<P$. The conditional probability is at most $p_P(2t+i)$ since the type is already fixed. This is a necessary test even though the final root is not yet known.

Multiply, use the complete periods in (5), and omit at most $i_0+k'+E_P$ indices. The log of the normalized energy is bounded by $\epsilon n+i_0+k'+E_P\le2\epsilon n$, giving (19). There is no use of (8), (13) or the sought polynomial bound in (19).

### 5.3. Simultaneous good translates and depths

For each fixed integer $j\ge I$ the inverse image of $\mathcal E_n$ under $t\mapsto2t+j$ occupies at most $2^{1-\xi n}$ of the depth-$n$ classes as a fraction. By Cauchy–Schwarz and (19) it therefore has $\lambda_0$-mass at most $2^{-\xi n/3}$. Keep only parameters satisfying
$$
 2t+j\notin\mathcal E_n\quad\text{for every }j\ge I\quad\text{and } n\ge N_0+\lceil100\xi^{-1}\log(j+2)\rceil. \tag{20}
$$
The cost is at most $2^{-\xi N_0/3}(1-2^{-\xi/3})^{-1}\sum_{j\ge I}(j+2)^{-100/3}<1/4$. Let $G$ be the compact set of roots satisfying (18), (20), intersected with the image of the binary words. This image is compact since the map depends on finitely many bits at each finite precision. Write $\lambda_* = \lambda|_G$ without renormalizing. Its mass is at least $1/2$. It is the **same law at all depths**.

## 6. Polynomial window energy on retained roots

Fix any $M\ge M_0$ and set
$$
 k=\lceil1000\xi^{-1}\log M\rceil. \tag{21}
$$
For $t\in G$, $x=2t$, (18) caps every $v(x+r)$, $3\le r\le 10M$, by $k$. All shifts $x+j$ with $I\le j\le 10M$ pass (20) at every depth $\ge k$. No claim of uniformity in all 2-adic parameters is intended.

First, for these shifts $y=x+j$ and every $0\le l\le M$,
$$
 Z_l(y)\le 2^{3k/\sigma}. \tag{22}
$$
For $l\ge k$, exclusion of $\mathcal T_k$ means that a signed word reaching depth $l$ has derivative valuation $d<k$. For $l\le l_0=\lceil k/\sigma\rceil$ use $Z_l\le2^l$. Otherwise for each $d<k$ telescope (13) from $l_0$ to $l$. The base is at most $2^{l_0}$ and the extra sum at most $(1-2^{-\xi})^{-1}$. Summing over $d<k$ gives (22).

Now for $I\le j\le4M$ and $0\le n\le M$ we have
$$
 C_n(x+j)\le 2^{10k/\sigma}. \tag{23}
$$
To see this, set $y=x+j$ and let $s$ be the first index with $V_s(y)\ge n$. Then $n-k\le s\le2n$ by (3). Two windows with identical indices $0,\ldots,s-1$ contribute $2^{n-s}\le2^k$ to the normalized collision probability. For first difference $i<s$, dividing the difference by $\pm\pi_i(y)$ leaves a signed word with independent difference digits. Symmetry makes its distribution independent of the sign. Thus the exact remaining contribution is
$$
 \sum_{0\le i<s}2^{V_i(y)-i-1}Z_{n-V_i(y)}(y+i).
$$
The shifts needed are within $6M$, $V_i\le i+k$, and (22) proves (23). The estimate is polynomial in $M$ even for a window of length comparable to $M$.

## 7. Root collisions with delayed restrictions

Take two independent **unrestricted** words with roots $T_1,T_2$. Denote the first differing index by $J$. The event of identical infinite words can be included in $J>M$ for all finite calculations. For $I\le j\le M$ put
$$
 L_j=j+10k,\qquad a_j(m)=\min\{m,\max(\lceil2m/3\rceil,L_j)\},\qquad 0\le m\le M.
$$
Let $G_a$ be the projection of $G$ at depth $a$. Define
$$
 D_m(j)=2^m\Pr\{J=j,\ T_1\equiv T_2\bmod 2^m,\ T_1\bmod 2^{a_j(m)}\in G_{a_j(m)}\}. \tag{24}
$$
The condition in (24) is only on a coarser projection, not on final survival. This dominates the desired contribution when both roots lie in $G$. Also $a_j(m)$ is nondecreasing in $m$. For $m\le L_j$ the elementary bound is $D_m(j)\le2^{I+10k}$ by $\Pr(J=j)=2^{I-j-1}$.

### 7.1. Conditional affine lifts

Suppose $m>L_j$, set $a=a_j(m)<m$, and fix a depth-$a$ class in $G_a$ with representative $t_0\in G$. Write $x_0=2t_0$ and evaluate all $U_i$ here. Let $i$ be the first index $\ge I$ with $w=U_i\ge a$. We have
$$
 j<i\le 2M,\qquad 0\le g=w-a\le k,\qquad i\ge a-k.
$$
Indeed $U_j\le j+k<a$, $U_{2M}\ge M$, and the jumps are capped. For each word let $P_{s,<i}$ be the polynomial truncated before $i$, $s=1,2$. Membership of each root in this class is equivalent to $P_{s,<i}(t_0)\equiv0\bmod 2^a$ by isometry and $w\ge a$. Thus both class tests and $J=j$ are determined by these prefixes alone. Conditional on each such prefix pair the tails are independent fair bits. This assertion is made class by class; there is no stopping rule conditioning the fresh bits on final survival.

Put $p_s=P_{s,<i}'(t_0)$, $q=R_i^*(t_0)/2^w$, and $A_s=P_{s,<i}(t_0)/2^a$. The $p_s$ and $q$ are odd and $p_s\equiv1\bmod 2^H$. At relative depth $m-a$ the roots lift by
$$
 \frac{T_s-t_0}{2^a}\equiv -p_s^{-1}\big(A_s+2^gq X_s\big)\pmod {2^{m-a}},\qquad X_s\ \text{independent with law }\nu_{x_0+i}. \tag{25}
$$
Indeed the suffix at $t_0$ is $R_i^*(t_0)X_s$. Its derivative has valuation $\ge w+1-k$ by the product rule and the cap on the first $i$ factors, even when the later factors are unrestricted. The displacement of the root is divisible by $2^a$. Both $2a\ge m$ and $a+w+1-k\ge m$ hold since $a\ge2m/3$ and $m>10k$. Taylor expansion proves (25). The same expression reduces to every shallower relative depth.

### 7.2. Intermediate scales

If $m-a\le g$, the trivial probability bound for the lifts, normalized by $2^{m-a}$, costs at most $2^k$. Otherwise agreement requires a specified congruence of two unit multiples of independent windows to depth $h=m-a-g$. By Cauchy–Schwarz their probability of any prescribed difference is at most $2^{-h}C_h(x_0+i)$: translation and unit multiplication permute the residues. Using (23), the normalized cost is at most $2^{k+10k/\sigma}$. Summing over classes and prefix pairs, the probability of the conditioning events times $2^a$ is bounded by $D_a(j)$, since $a_j(a)\le a$. Thus
$$
 D_m(j)\le 2^{20k/\sigma}D_a(j)\qquad (m>L_j). \tag{26}
$$
Use (26) only for $m\le R L_j$, where $R=\lceil100/c^2\rceil$. From here to $L_j$ at most $F_0=10+4\lceil\log R\rceil$ applications suffice: at every step not reaching $L_j$, $\lceil2m/3\rceil\le 3m/4$ for $m\ge12$. Thus all these $D_m(j)$ are bounded by $2^{I+10k+(20k/\sigma)F_0}$. Iterating (26) all the way down from arbitrary $M$ instead would lose the polynomial conclusion.

### 7.3. Far beyond the first split: a summable increment

Suppose $m>R L_j$. Then $a=\lceil2m/3\rceil$ and $h=m-a-g\ge m/4\ge k$. Work with the same prefix pair as in (25). By first disagreement, as a polynomial identity,
$$
 P_{1,<i}(t)-P_{2,<i}(t)=\pm R_j^*(t) F(2t+j)
$$
for a finite signed word with constant digit one. At $t_0$ this gives $v(F(x_0+j))\ge a-U_j\ge k$. The good translate condition excludes $\mathcal T_k$, so $d=v(F'(x_0+j))<k$. On differentiating, the term $(R_j^*)'F$ has valuation at least $a+1-k$; the term $2R_j^* F'$ has valuation $U_j+1+d\le j+2k$. The first is strictly larger. We conclude
$$
 H\le v(p_1/p_2-1)=U_j+1+d\le j+2k\le\kappa h. \tag{27}
$$
The lower bound follows from coefficient divisibility, the upper from the definition of $R$ and $h\ge m/4$. This controls the ratio even though the slopes depend on the prefixes.

For the fixed pair let $q_r$ denote the conditional probability of agreement to relative depth $r$. Put $l=m-a$. Subtract the Fourier inversion formulas at consecutive depths. The even frequencies at depth $l$ equal the whole formula at depth $l-1$, and only odd characters remain. From (25), after permuting odd characters by the unit $q/p_1$ and taking absolute values,
$$
 |2^l q_l-2^{l-1}q_{l-1}|
 \le 2^g\sum_{u\ {\rm odd}\bmod2^h} f_{x_0+i,h}(u)\,f_{x_0+i,h}((p_1/p_2)u)
 \le 2^{g-ch}\le 2^{-cm/8}. \tag{28}
$$
The repetitions $2^g$ come from the common power of two in (25). The second inequality uses (8), which holds for the common representative by (20), $h\ge k$ and (27). The last uses $m>R L_j$.

Sum (28) over exactly the same prefix events, each weighted by $2^a$ times its probability. The term from $q_{l-1}$ is at most $D_{m-1}(j)$ because the filter in the present sum is $G_a$, which projects into $G_{a_j(m-1)}$. The error term is bounded using $D_a(j)$ as in (26). This yields the crucial **one-bit** recursion
$$
 D_m(j)\le D_{m-1}(j)+2^{-cm/8}D_a(j). \tag{29}
$$
Replacing $D_{m-1}$ here by $D_a$ is not justified. Nor does (29) follow by conditioning directly on both roots belonging to $G$.

### 7.4. Total energy

The running maximum of the $D_m(j)$ grows at most by the product of $1+2^{-cm/8}$ over the remaining $m$. Even the product over all $m\ge1$ has log at most $40/c$, by a geometric sum. Sum over $j=I,\ldots,M$ and use $2^M\Pr(J>M)\le2^I$ for the rest. For every $M\ge M_0$ we have proved
$$
 \begin{split}
 2^M\sum_{z\bmod 2^M}\lambda_*(z)^2
 &\le 2^I+ M\,2^{I+10k+(20k/\sigma)F_0+40/c}\\
 &\le M^{C/2}.
 \end{split} \tag{30}
$$
For the numerical slack in the last line, $I+40/c\le\log M$, $k\le1001 c^{-3}\log M$, $F_0\le c^{-1}$ and $\sigma^{-1}\le c^{-1}$. The bound in (30) is for a positive part of the law, not necessarily the unrestricted one.

## 8. Density, dimensions and an elementary mass distribution

Push $\lambda_*$ forward by $t\mapsto2t$, writing the resulting cylinder masses as $\omega$. The map is two-to-one on depth-$M$ residue classes onto the even ones. Thus at the same depth the sum of squares increases by at most a factor two. By (17) this mass is carried by $K_2$. From (30), Cauchy–Schwarz, and $\omega(\mathbb Z_2)\ge1/2$,
$$
 |K_2\bmod 2^M|\ge \frac{(1/2)^2}{\sum_z\omega(z)^2}\ge\frac{2^M}{8M^{C/2}}\ge2^M M^{-C}\quad(M\ge M_0).
$$
The inclusion of these residue classes in $A_M$ follows by truncating each witness to $2M$ and reducing its argument. This proves (1). No converse lifting assertion is used. In particular for either cardinality the quotient of its log by $M$ lies between $1-C\log M/M$ and one. This proves the requested limit, independently of the base of the logarithms when the denominator is written $M\log 2$. It also gives the eventual $3/4-\varepsilon$ bound, in fact $1-\varepsilon$.

Here is a cylinder proof for variable-depth covers, not an inference from box dimension. Take $A=2^{M_0+5}$. Remove every depth-$m$ cylinder whose $\omega$-mass exceeds $A(m+1)^{C+2}2^{-m}$. None are removed for $m<M_0$. At each later depth, the total removed mass is at most
$$
 \frac{\sum_z\omega(z)^2}{A(m+1)^{C+2}2^{-m}}\le \frac{2}{A(m+1)^2}.
$$
The sum over all depths is $<1/4$. The restricted masses, divided by their total, give consistent masses $\nu$ on a closed binary subtree with
$$
 \nu(B_m)\le 4A(m+1)^{C+2}2^{-m}\le C_s 2^{-sm},\qquad
 C_s=4A\sup_{m\ge0}(m+1)^{C+2}2^{-(1-s)m}<\infty \quad(0<s<1). \tag{31}
$$
Here $B_m$ is any depth-$m$ ball. All these restrictions can be defined by taking decreasing limits of cylinder masses after finitely many removals. Finite additivity across the two children passes through the limit. Keep just vertices of positive final mass. Every such vertex has a split into two positive descendants after finitely many levels, since the upper bound in (31) tends to zero. Taking each next split in order embeds the binary Cantor space continuously and injectively onto the path set $K_*$, contained in $2G\subset K_2$ by compactness. This is a new Cantor subset; no claim is made that it is the particular static embedding of Part VII.

Every finite cover of the path set by cylinders has total $\nu$-mass at least one by refining to a common depth. A countable cylinder cover has a finite subcover: if not, successively choose a child whose path set has no finite subcover. The resulting path lies in some covering cylinder, a contradiction. Thus for every such cover of depths $m_i$,
$$
 \sum_i 2^{-s m_i}\ge C_s^{-1}>0. \tag{32}
$$
Likewise $\sum_i(m_i+1)^{C+2}2^{-m_i}\ge(4A)^{-1}$. Every non-singleton set in the 2-adic metric is contained in a cylinder of diameter equal to its diameter; countably many singletons can be covered at arbitrarily small total $s$-cost. Hence (32) yields Hausdorff dimension at least one on taking $s\uparrow1$. At any exponent $s>1$, the ambient cover by $2^m$ depth-$m$ balls costs $2^{(1-s)m}\to0$. This gives equality. A Frostman bound with $s=1$ itself is not claimed.

## 9. Checking the scale choices and scope

The scales in (2) are intentionally inefficient. Here are useful comparisons for checking where each threshold is used.

* In §2.1 the smallest $D$ in the descent is at least $2^{110}$ when $h\ge2^{150}$. Already at $D\ge2^{100}$ one has $A+2<D/2^{30}$, $n_0/2>D/2^{11}$, $t_{n_0}>L$ and $2t_n\ge t_N$ on the grid. In §2.2, $h=\lfloor c^5 P/100\rfloor\ge c^{-26}$, so $2^{-64}h>100\log(P+2)$; this absorbs the polynomial prefactors in both exceptional bounds. Also $h>100\log(P+2)$ absorbs the polynomial prefactors in the collision integral.
* For $n\ge N_0/8$ one has $\log(n+2)/n<c^{100}$, $E_P/n<c^{100}$, and $P^4/n<c^{100}$, by checking the left endpoint and monotonicity. These allow all the displayed integer roundings and polynomial prefactors in §§3–5. In §3.3, $D_* B=2^{137}<2^{144}-1$, $(\log(2B+3)+D_*/2)/B<2^{-119}$, and $2^{-150}\ll\rho/4$. In §3.4 the extra cap costs an exponential with rate $c^2$, which is larger than $2\xi$; its contribution to the log energy is at most $c^2 n$, much less than the saving $2\Delta^5 n$ in natural logarithms. The choice of the still smaller $\epsilon$ in (5) is what allows (19) to transfer (16).
* For $M\ge M_0$ we have $\log M\ge2N_0$. Thus the $k$ in (21) dominates both $P^3+100\log(10M+1)$ and $N_0+\lceil100\xi^{-1}\log(10M+2)\rceil$. The ratio $R$ in §7.2 is chosen larger than both $100/\kappa$ and $100/c$ so that it handles the valuation and the overshoot in the same step. In (30) one can bound the base-two logarithm of the right-hand majorant before $M^{C/2}$ by $10^5 c^{-5}\log M$.

This proof does not produce a practical lower exponent or establish a sharp one. It does not settle the exclusion of positive integers. The new analytic steps to scrutinize are the simultaneous two-frequency projection count (§3.3), the signed-density increment (§4), and the change from fixed-parameter estimates to the slope-dependent one-digit recursion with delayed restrictions (§7). Finite computations can test their identities but cannot certify the asymptotic theorem.

<!-- END VERBATIM: polynomial-lower-density-and-a-full-dimensional-cantor-set-for-k₂.md -->

---

<!-- BEGIN VERBATIM: verify-404-dyadic-laws-py-standalone-script-and-recorded-output.md (5893 chars, 133 lines) -->

## Part IV — Standalone Verification Script (verify_404_dyadic_laws.py) & Recorded Output

*Original file:* `verify-404-dyadic-laws-py-standalone-script-and-recorded-output.md` (5,893 chars, 133 lines)

# Independent finite checks for the dyadic cancellation estimates

This is a standalone Python 3 script. Copy the code block to `verify_404_dyadic_laws.py` and run `python3 verify_404_dyadic_laws.py`. It needs only the standard library. The output below is from running the indicated sections. All checks use integers except the Fourier comparison and printed logarithms.

* Count the signed pair multiplicities and the maximum fibers of the 256 aligned eight-term windows by a cyclic subset-sum recurrence. The test comparing the two exponents uses integers, not rounding.
* Exhaust the small backward-phase reconstruction for several dyadic precisions and jumps. Compare a direct agreement increment with the odd-character formula for two slopes. This checks normalization, signs and the distinction between an increment and a full-scale estimate.
* For all 2,048 words with freely chosen bits 6 through 16, first lift the actual root directly to precision 16. Then independently test the affine formula at admissible cuts, including positive overshoots. The small seed is used only to test the algebra, not the asymptotic cutoff in the manuscript.
* Count the finite set from the [pinned definition](https://raw.githubusercontent.com/Ethan-prog-netizen/erdos-404-progress/7d0e8228011fb85551d969d86485bcd8d037046b/Erdos404/CriticalPrimeTwoBase.lean) directly with a cyclic bit set, without assuming that witnesses lift.

These checks cannot validate the infinite-scale exceptional-set estimates or the proposed asymptotic conclusions.

## Script

```python
# verify_404_dyadic_laws.py -- standalone, Python 3.10+, no dependencies
from collections import Counter
from math import prod, log2, pi, cos, sin

def v(z):
    return (z & -z).bit_length()-1 if z else 10**9

def window(y, Q, length=None):  # counts of all subset sums, including index 0
    a, w, r = [1]+[0]*(Q-1), [], 1
    while r and (length is None or len(w) < length):
        w.append(r)
        a = [a[z]+a[(z-r)%Q] for z in range(Q)]
        r = (r*(y+len(w)))%Q
    if length is not None:
        a = [z << (length-len(w)) for z in a]
    return a, w

assert [max(Counter((i-j)%(1<<s) for i in (-1,0,1) for j in (-1,0,1)).values()) for s in range(1,8)] == [5]+[3]*6
assert 15**16 < 2**63
fib = Counter()
for y in range(0,2048,8):
    depth = min(11, sum(v(y+i) for i in range(1,9)))
    a,_ = window(y,1<<depth,8)
    assert sum(a)==256
    fib[max(a)] += 1
M = prod(k**n for k,n in fib.items())
assert (M<<1024)<3**1024
print('8-term max fibers:',sorted(fib.items()))
print('alpha, beta, 2*alpha-1-beta:',1-log2(M)/2048,log2(4/3),1-log2(M)/1024-log2(4/3))

# Backward uniqueness: b represents y+i+1. Record low b and next phase.
checks=0
for r in range(3,10):
    for J in range(4):
        Q=1<<(r+J); data=set()
        small=[a for a in range(1,Q,2) if min(a,Q-a)*(1<<(2*J+2))<Q]
        for b in range(1<<J,Q,2<<J):
            for a in small:
                key=(b%(1<<r), ((b*a)>>J)%(1<<r))
                assert key not in data
                data.add(key); checks+=1
print('small-phase lifts checked:',checks)

# Exact counts versus Fourier inversion on the last digit for two slopes.
checks=0; err=0.0
for h in range(2,8):
    Q=1<<h; w=[complex(cos(2*pi*j/Q),sin(2*pi*j/Q)) for j in range(Q)]
    for y in range(16):
        a,rs=window(y,Q); den=sum(a)**2
        f=[prod((1+w[(u*r)%Q])/2 for r in rs) for u in range(Q)]
        assert abs(sum(abs(z)**2 for z in f)-Q*sum(x*x for x in a)/den)<1e-9
        for alpha in (3,5,9):
            for d in (0,1,3):
                cnt=lambda t: sum(x*a[(alpha*i+t)%Q] for i,x in enumerate(a))
                diff=Q*(cnt(d)-cnt(d+Q//2))/(2*den)
                odd=sum(f[u]*f[(-alpha*u)%Q]*w[(-d*u)%Q] for u in range(1,Q,2))
                err=max(err,abs(diff-odd));checks+=1
assert err<1e-9
print('one-digit Fourier identities:',checks,'max error < 1e-9')

# Root lifting and overshoot check on smaller-scale analogue, tail from 6.
def rootcheck(mask):
    def R(t,j,q):
        r=2*t+1
        for l in range(3,j+1): r=r*(2*t+l)%(2*q)
        return r//2
    S=[6+j for j in range(11) if mask>>j&1]
    T=0; count=over=0
    for a in range(16):
        T+=(((1+T+sum(R(T,j,65536) for j in S))>>a)&1)<<a
    assert (T+1+sum(R(T,j,65536) for j in S))%65536==0
    for a in range(6,13):
        t=T%(1<<a); i=6
        while i<=16 and v(R(t,i,65536))<a: i+=1
        m=a+min(a,i//2-2)
        if i>16 or m>16 or m<=a: continue
        q=1<<m
        def L(z): return z+1+sum(R(z,r,q*q) for r in S if r<i)
        p=(L(t+q)-L(t))//q
        X=0; prod=1
        for r in range(i,17):
            if r in S: X=(X+prod)%q
            prod=prod*(2*t+r+1)%q
        assert p%2==1 and ((T-t)*p+L(t)+R(t,i,q)*X)%q==0
        count+=1; over+=v(R(t,i,65536))>a
    return count,over
checks=overshoots=0
for msk in range(1<<11):
    num,num_over=rootcheck(msk)
    checks+=num; overshoots+=num_over
print('root lifts checked:',checks,'positive overshoot:',overshoots)

# Direct finite-witness count. Start with the mandatory constant 1.
for n in (4,6,8,10,12):
    Q=1<<n; keep=(1<<Q)-1; count=0
    for x in range(Q):
        bits=2;r=1
        for j in range(1,2*n+1):
            r=r*(x+j)%Q
            if not r: break
            bits |= ((bits<<r)&keep)|(bits>>(Q-r))
        count+=bits&1
    print('depth, |A_n|, denominator:',n,count,Q)
```

## Recorded output

```text
8-term max fibers: [(2, 11), (3, 29), (4, 48), (5, 16), (6, 104), (7, 32), (8, 16)]
alpha, beta, 2*alpha-1-beta: 0.7086004787011939 0.41503749927884376 0.002163458123544071
small-phase lifts checked: 81880
one-digit Fourier identities: 864 max error < 1e-9
root lifts checked: 10752 positive overshoot: 3840
depth, |A_n|, denominator: 4 6 16
depth, |A_n|, denominator: 6 24 64
depth, |A_n|, denominator: 8 62 256
depth, |A_n|, denominator: 10 238 1024
depth, |A_n|, denominator: 12 802 4096
```

<!-- END VERBATIM: verify-404-dyadic-laws-py-standalone-script-and-recorded-output.md -->

---

