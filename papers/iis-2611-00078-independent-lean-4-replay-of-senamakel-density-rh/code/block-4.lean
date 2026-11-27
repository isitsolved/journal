theorem zeroCountOn_riemannZeta_le_of_subset_strip :
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → ∀ S : Set ℂ,
      S ⊆ {s : ℂ | 0 ≤ s.re ∧ s.re ≤ 1 ∧ |s.im| ≤ T} →
      (zeroCountOn riemannZeta S : ℝ) ≤ C * T * Real.log T

theorem zeroCountOn_riemannZeta_le_of_subset_box :
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, ∀ S : Set ℂ,
      S ⊆ {s : ℂ | 0 ≤ s.re ∧ s.re ≤ 1 ∧ |s.im - T| ≤ 1} →
      (zeroCountOn riemannZeta S : ℝ) ≤ C * Real.log (|T| + 2)
