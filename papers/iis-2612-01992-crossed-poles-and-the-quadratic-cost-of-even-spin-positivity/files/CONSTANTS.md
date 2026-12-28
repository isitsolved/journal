# An explicit sufficient regime for the angular proof

These bounds are deliberately conservative. They make the orders of the choices on pp. 8–14 concrete. They are independent of the separate illustrative quadratures, which use moderate m. See certify.py for rational, symbolic and Arb checks of the inequalities. The code checks constants in the proof, not the full continuum by sampling.

Use \(K=64,\ 0<m\le10^{-20},\ N=\lceil K/\sqrt m\rceil\). The band \(B_0=10^{20}\) suffices for this part of the argument. Assume \(C_0\) is large enough to absorb the exponential rates in Lemma 3. In particular require
\(\sup_{|z|\le 1}|\lambda U_j(z)|\le 100 m^4\), uniformly in j. At j=0 the normalized gamma integral is bounded by \(e/\Gamma(7/4)<4\). For j>0 increase the one absolute constant as necessary. Here \(|\lambda|=m^4 C_0^{-j}\).

## The ellipses

On the two ellipses in (13), \(|z|\ge .75m+\phi^2/(4\pi^2)\). Since
\(4(1-\sqrt{7/8})/\sqrt{1+m}>1/4\), \(N(\tau_m-\tau_{U'})\ge K/4\) and \(N\tau_m>100\). The two Chebyshev numerators are bounded above and below by \(2e^{N\tau_u}\) and \(.49e^{N\tau_m}\) respectively. The Fejér ratio is at most \(10e^{-K/4}m/|z|\). The linear prefactor in \(P_N\) is at most \(3|z|/m\). Consequently
\[
 |P_N|\le 3\cdot10^4 e^{-64}(m/|z|)^3 <10^{-20}(m/|z|)^3.
\]
On the larger ellipse \(|A+z|\ge m/8\), so the polynomial error in (14) without derivatives is below \(10^{-18}\) there and throughout by the maximum principle. The elementary bound on \(D_N-1\) there is \(e^{-30N}\) and \(|J_N|\le12\). The total error on this ellipse from replacing \(J_*\) by \(D_NJ_N\) is below \(2\cdot10^{-18}\). Every point \(Z([0,U])\) has clearance at least \(m/8\) by the ellipse distance-sum criterion. Use circles of radius \(.04m\) to bound m times the derivative error by \(10^{-15}\). In particular there is no need to approximate on a disk of radius 3.

## Positive density and uniform signs

Write \(B_\beta=\|\beta\|_\infty\), so \(I\le m^{5/2} B_\beta/18\). For \(\Re y\ge1\), use \(k(p)\le 2\sqrt{p/\pi}\) and integrate \(\sqrt{pq}(p-q)^l e^{-p}\) on the triangle \(p>q>0\) to give
\[
 |H_b(y)|\le .125m^{5/2}B_\beta,\qquad |H'_b(y)|\le .3m^{5/2}B_\beta.
\]
The integral is \((l+2)!\operatorname{Beta}(3/2,l+1)\) for l=1,2. For real part at least one half the first bound costs a further factor 16, by dilation. Also \(|c_b|\le .08 m^{5/2} B_\beta\). Since \(D_NJ_N(-B)=0\) (product evaluated at \(-B\)), the coefficient of \(e^z\) is bounded by \(m^{5/2}B_\beta+200m^4\). On the small ellipses \(|L_0|,|e^z|\le2\), with the same bounds on their derivatives by the integral for \(L_0\). On \(0\le t\le 3/4\), the change in the scaled derivative d from its terms linear in \(\beta\) is bounded by \(100m^{5/2} B_\beta\), also for differences. Use \(f(1+mt)\le1.01,\ f'(1+mt)\le2\), and \(|\partial_t Z(mt)|\le2m\).

The scaled derivative of \(J_*(Z(mt))\) lies in \([.65,11]\) by (14) and the explicit rational derivative. Its value has modulus at most 3. At zero input the total error in d from approximating the leading expression on p. 10 is below \(10^{-10}\), using Cauchy's bound \(200m^4\) for the target derivative on the half disk. Thus \(\|d\|\le12\) at zero input. The update has norm from d bounded by \(4/(3\pi)\), maps the radius-10 ball into itself and has Lipschitz constant below .01. At its fixed point \(d\ge .3\).

On the real angular interval \(|g+z^{3/2}|\le100m\) by (18), \(\|b\|_1\le 10m^{3/2}/3\) and \(\sqrt z\le1/2\). The mean of \(z^{3/2}\) is \(1/(6\pi)\). Hence \(r_0<0\) and \(|r_1|<1\).

On \(u\in[m/2,5m/8]\), \(E(1+u)\ge .05\), \(\sqrt{u}(m-u)\ge .7(3/8)m^{3/2}\) and \(\Delta \tau\ge\sqrt m/8\). Hence the slit gives magnitude greater than \(.001 m^2\rho_U^{-k}\). On the outer contour the error other than \(-(A-B)\sqrt z P_N\) in (18) is below \(200m^{5/2}\) by the estimates above. The integral of the localized term has modulus at most
\(32\cdot10^{-20}m^2\) by substituting \(\phi=2\pi\sqrt m\,x\) and bounding the integral of \((.75+x^2)^{-5/2}\) on \(|x|\le1\) and its complement. Including the normalization, the error is below \(10^{-7}m^2\rho_U^{-k}\). The exterior comparison bracket on \(U\le u<m\) is positive since \(u(1+u)-B\ge5m/12\) dominates \(2m\cdot20m^{5/2}\).

The general theorem only needs existence of a sufficiently large band and exponential type constants. Neither this example band nor the intermediate coefficient bounds are optimized, and no numerical prefactor for the final lower bound is inferred from them.
