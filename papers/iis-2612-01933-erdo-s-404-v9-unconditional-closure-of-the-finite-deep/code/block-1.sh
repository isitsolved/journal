# 1. Build all 19 Lean 4 modules (Lean v4.33.1 + Mathlib, 3,166 jobs, 0 errors, 0 warnings)
lake build

# 2. Verify Part VII ultrametric separation, 2-adic pole bound, bad-pole budget,
#    and exact 2/3-branching tree injectivity (dim_B(K_2) >= log_2(6)/4 = 0.646241)
python3 -I -B verify_404_part7_fractal.py

# 3. Verify Part VI 5-of-8 Super-Forced-Bit Lemma, sharp Case 4b-ii root bound,
#    4-layer dyadic ladder, and M^(-1/5000) power-saving inequalities
python3 -I -B verify_404_part6_powersaving.py

# 4. Verify Part V finite-modulus phase transition, multi-scale Parseval, small-jump
#    vanishing, and recursive tail-decay exponent headroom
python3 -I -B verify_404_part5_phase_transition.py

# 5. Verify Part IV-C Ruelle transfer operator, exact integer-DP Parseval collisions,
#    half-integer coprime spike obstruction, and L^1 / L^2 tables
python3 -I -B verify_404_q3_probe.py

# 6. Verify Part IV-A/B Hankel algebra, Pascal conjugation, rank-drop shift,
#    Lagrange small-values bound, and superpolynomial crossover table
python3 -I -B verify_404_part4_hankel.py

# 7. Verify Part III p = 2 densities (M = 1..15), 512-mask 6-case algebra,
#    stopping-time/derivative bounds, and odd-prime S_k(p) diagnostics
python3 -I -B verify_404_p2_zeromeasure.py

# 8. Independently verify all Part II multi-row breakouts up to f(a, 19) >= 2,613,659
python3 -I -B verify_404_multirow.py

# 9. Reproduce the multi-row Fourier L^1 level decay diagnostics
python3 -I -B verify_404_fourier_diagnostics.py
