-- Speiser/Final.lean
theorem speiser_of_RH (hRH : RiemannHypothesis) : SpeiserStatement :=
  speiser_of_RH_of_band hRH Band.speiserBand

-- Speiser/Main.lean
theorem speiserAbove_of_RH (hRH : RiemannHypothesis) : SpeiserAbove 7
theorem speiser_of_RH_of_below (hRH : RiemannHypothesis) (hB : SpeiserBelow 7) :
    SpeiserStatement
theorem speiser_of_RH_of_band (hRH : RiemannHypothesis) (hM : SpeiserBand (5 / 2) 7) :
    SpeiserStatement

-- Speiser/Low.lean
theorem speiserBelow_of_RH (hRH : RiemannHypothesis) : SpeiserBelow (5 / 2)

-- Speiser/Band/Main.lean
theorem deriv_ne_zero_of_coverOK (k : ℕ) : ∀ {s0 s1 t0 t1 : ℤ},
    coverOK s0 s1 t0 t1 k = true → ∀ {s : ℂ}, (s0 : ℝ) / δ ≤ s.re → s.re ≤ (s1 : ℝ) / δ →
      (t0 : ℝ) / δ ≤ s.im → s.im ≤ (t1 : ℝ) / δ → deriv riemannZeta s ≠ 0
theorem speiserBand : SpeiserBand (5 / 2) 7

-- Speiser/Band/Run.lean
theorem coverOK_upper : coverOK 0 (D / 2) (5 * D / 2) (7 * D) 40 = true := by native_decide
theorem coverOK_lower : coverOK 0 (D / 2) (-7 * D) (-5 * D / 2) 40 = true := by native_decide
