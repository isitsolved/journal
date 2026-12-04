def SumOut : Prop :=
  ∀ χ : PChar, ∃ (C r₁ r₂ : ℕ), r₁.Prime ∧ r₂.Prime ∧ ∀ h : Host, h.chi = χ → r₁ < h.q1 → r₁ < h.d → r₂ < h.q1 → r₂ < h.d →
    ∀ t : ℕ, 2 ≤ t → h.Big t → ∀ (E : Type) [Field E] [NumberField E] [IsCMField E], IsChiField χ h.ex h.q1 h.d E →
      ∀ (Ω : Type) [Field Ω] [Algebra E Ω] [IsAlgClosure E Ω] (ld : ∀ (p : ℕ) [Fact p.Prime], LData E Ω p)
        (S : Finset Nat.Primes), (∀ l ∈ S, (l : ℕ) ≠ 2 ∧ (l : ℕ) ∉ Bchi χ) → PlusLe ld S t (((h.N : ℝ) * t) ^ C)
