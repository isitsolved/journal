theorem exponent_is_not_two_division_free (F : Type*) [Field F] :
    SpectralBooks.formalOmega F 1 1 1 ≠ 2 := by
...
theorem upper_bound_explicit (F : Type*) [Field F] {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ N : ℕ, 1 ≤ N →
      ∃ P : Arithmetic.MatrixAlgorithm F (SpectralBooks.wireDimension N 1)
        (SpectralBooks.wireDimension N 1) (SpectralBooks.wireDimension N 1),
        SpectralBooks.FormalCorrect P ∧ (P.cost : ℝ) ≤ C * (N : ℝ) ^ ((9 : ℝ) / 4 + ε) :=
...
theorem no_exponent_below_nine_fourths (F : Type*) [Field F] {τ : ℝ} (hτ : τ < (9 : ℝ) / 4) :
    ¬ SpectralBooks.FormalAdmissibleExponent F 1 1 1 τ := by
...
theorem lower_bound_explicit (F : Type*) [Field F] {τ : ℝ} (hτ : τ < (9 : ℝ) / 4) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ C : ℝ, 0 < C → ∃ N : ℕ, 1 ≤ N ∧
      ∀ P : Arithmetic.MatrixAlgorithm F (SpectralBooks.wireDimension N 1)
        (SpectralBooks.wireDimension N 1) (SpectralBooks.wireDimension N 1),
        ¬ (SpectralBooks.FormalCorrect P ∧ (P.cost : ℝ) ≤ C * (N : ℝ) ^ (τ + ε)) := by
...
theorem exponent_is_not_two_with_division (F : Type*) [Field F] :
    MatrixExponent.omega F ≠ 2 := by
