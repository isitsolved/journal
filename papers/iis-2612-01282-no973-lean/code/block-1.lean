def OriginalStatement : Prop :=
  ∃ C : ℝ, C > 1 ∧
    ∀ n : ℕ, n ≥ 2 → ∃ z : ℕ → ℂ,
      z 1 = 1 ∧
      (∀ i ∈ Icc 1 n, 1 ≤ ‖z i‖) ∧
      (∀ k ∈ Icc 2 (n + 1), ‖∑ i ∈ Icc 1 n, z i ^ k‖ < C ^ (-(n : ℝ)))

/-- The exact original all-orders exterior-point statement has answer NO. -/
theorem not_erdos_973 : ¬ OriginalStatement := by
  change ¬ _root_.Erdos973.OriginalStatement
  exact _root_.Erdos973.not_erdos_973
