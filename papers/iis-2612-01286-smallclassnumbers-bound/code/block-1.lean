def PropZ : Prop :=
  ∀ (Ω : Type) [Field Ω] [CharZero Ω] [IsAlgClosure ℚ Ω] (l : ℕ) [Fact l.Prime] (c : Coef l) (e : ℕ),
    5 ≤ l → 2 ≤ e → Even e → l - 1 ∣ 2 * e → Chr.V l e (1 : G ℚ Ω →* c.Oˣ) = 0
