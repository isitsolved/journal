theorem vvRecord (D : D7) (B : ℝ) (h : VVle D.host.E D.R.t B) :
    ShaFinOdd D ∧ Summable (vvTerm D) ∧ ∑' l, vvTerm D l ≤ B
