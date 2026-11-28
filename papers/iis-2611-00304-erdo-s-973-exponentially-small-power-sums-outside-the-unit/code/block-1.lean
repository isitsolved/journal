def OriginalStatement : Prop :=
  ∃ C : ℝ, C > 1 ∧
    ∀ n : ℕ, n ≥ 2 → ∃ z : ℕ → ℂ,
      z 1 = 1 ∧
      (∀ i ∈ Icc 1 n, 1 ≤ ‖z i‖) ∧
      (∀ k ∈ Icc 2 (n + 1), ‖∑ i ∈ Icc 1 n, z i ^ k‖ < C ^ (-(n : ℝ)))

theorem not_erdos_973 : ¬ OriginalStatement := by
  sorry

theorem eventually_exterior_power_sum_strict_lower_bound (C : ℝ) (hC : 1 < C) :
    ∀ᶠ n : ℕ in atTop, ∀ z : Fin n → ℂ, (∀ i, 1 ≤ ‖z i‖) →
      ∃ k ∈ Icc 2 (n + 1), C ^ (-(n : ℝ)) < ‖∑ i : Fin n, z i ^ k‖ := by
  sorry
