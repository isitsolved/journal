def survivors (A : Set ℕ) (X : (n : A) → Set (ZMod (n : ℕ))) : Set ℕ :=
  {m | 0 < m ∧ ∀ n : A, (n : ℕ) < m → (m : ZMod (n : ℕ)) ∉ X n}

noncomputable def logSum (B : Set ℕ) (x : ℝ) : ℝ :=
  by
    classical
    exact ∑ m ∈ Finset.range ⌈x⌉₊,
      if m ∈ B ∧ (m : ℝ) < x then (m : ℝ)⁻¹ else 0

noncomputable def logAverage (B : Set ℕ) (x : ℝ) : ℝ :=
  logSum B x / Real.log x
