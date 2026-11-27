theorem formalF_rhs :
    ∃ c,
      (fun n => formalF n - 2 * n : ℕ → ℝ) ~[atTop]
        (fun n => c * n / log (n : ℝ))
