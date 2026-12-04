open Classical in
/-- The intended problem statement in the staged-set formulation. -/
theorem erdos_424 :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ x : ℕ in Filter.atTop,
      c * (x : ℝ) ≤
        (((Finset.Icc 1 x).filter fun n ↦ n ∈ generatedSet).card : ℝ) :=
  generatedSet_has_positive_lower_density
