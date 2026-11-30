noncomputable def gammaFactor (χ : DirichletCharacter ℂ N) (s : ℂ) :=          -- lines 207-208
  if χ.Even then Gammaℝ s else Gammaℝ (s + 1)

lemma LFunction_eq_completed_div_gammaFactor (χ : DirichletCharacter ℂ N) (s : ℂ)   -- lines 259-260
    (h : s ≠ 0 ∨ N ≠ 1) : LFunction χ s = completedLFunction χ s / gammaFactor χ s := by

theorem completedLFunction_one_sub {χ : DirichletCharacter ℂ N} (hχ : IsPrimitive χ) (s : ℂ) :   -- lines 284-285
    completedLFunction χ (1 - s) = N ^ (s - 1 / 2) * rootNumber χ * completedLFunction χ⁻¹ s := by
