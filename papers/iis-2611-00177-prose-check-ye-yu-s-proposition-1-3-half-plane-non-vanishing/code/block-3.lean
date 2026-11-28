    lemma New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero (s : ℂ) (h_re : s.re ≠ 0)
        (h_ne_one : s ≠ 1) (hs : χ.LFunction s = 0) :
        χ.gammaFactor s = 0 ∨ LFunction χ⁻¹ (1 - s) = 0
    