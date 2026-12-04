theorem erdos489_statement :
    ∀ A : Set ℕ,
      (fun x : ℕ => (((Finset.Icc 1 x).filter (· ∈ A)).card : ℝ))
          =o[atTop] (fun x : ℕ => Real.sqrt (x : ℝ)) →
      (sievedSet A).Infinite →
      ∃ L : ℝ,
        Tendsto (fun x : ℕ => gapSumSq A x / (x : ℝ)) atTop (𝓝 L) := by
