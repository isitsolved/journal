abbrev Omega := ℕ → Bool
noncomputable def coin : Measure Bool :=
  (1 / 2 : ℝ≥0∞) • Measure.dirac false + (1 / 2 : ℝ≥0∞) • Measure.dirac true
noncomputable def μ : Measure Omega := Measure.infinitePi fun _ : ℕ => coin
def ε (omega : Omega) (p : ℕ) : ℝ := if omega p then 1 else -1
noncomputable def f (omega : Omega) (n : ℕ) : ℝ :=
  if Squarefree n then ∏ p ∈ n.primeFactors, ε omega p else 0
noncomputable def partialSum (omega : Omega) (N : ℕ) : ℝ :=
  ∑ k ∈ Finset.range N, f omega (k + 1)
