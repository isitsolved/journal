def erdos_77.answer : ℝ := sorry
theorem erdos_77 :
    Filter.Tendsto (fun k : ℕ ↦ (SimpleGraph.diagonalRamsey k : ℝ) ^ (1 / (k : ℝ)))
      Filter.atTop (𝓝 erdos_77.answer)
