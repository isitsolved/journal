def PointHV : Prop :=
  ∀ (χ : PChar) (j : ℕ → ℕ), ∃ (C r₁ r₂ : ℕ), r₁.Prime ∧ r₂.Prime ∧ ∀ h : Host, h.chi = χ →
    r₁ < h.q1 → r₁ < h.d → r₂ < h.q1 → r₂ < h.d → ∀ t : ℕ, 2 ≤ t → h.Big t → ∀ B : ℝ, 0 ≤ B →
      (∀ l ∈ Bchi χ, ∀ [Fact l.Prime], LayerLe χ l (j l) t B) →
      ∀ (E : Type) [Field E] [NumberField E] [IsCMField E], IsChiField χ h.ex h.q1 h.d E →
        VVplusLe E t (((h.N : ℝ) * t) ^ C + C * B)
