theorem normalized_tendsto_zero :
    ∀ᵐ omega ∂μ, Tendsto (fun N : ℕ =>
      |partialSum omega N| / Real.sqrt ((N : ℝ) * Real.log (Real.log N)))
      atTop (𝓝 0) :=
  erdos520Disproof_unconditional

theorem not_erdos_520 :
    ¬ ∃ c : ℝ, 0 < c ∧ ∀ᵐ omega ∂μ,
      limsup (fun N : ℕ =>
        partialSum omega N / Real.sqrt ((N : ℝ) * Real.log (Real.log N))) atTop = c := by
