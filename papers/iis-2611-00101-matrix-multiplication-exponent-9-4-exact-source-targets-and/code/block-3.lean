def GatesPerN : Prop :=
  ∀ (F : Type) [Field F] (n : ℕ), 2 ≤ n →
    ∀ (C : Circuit (MatVar n) F) (val : ℕ → RF F n) (out : Fin n → Fin n → Fin C.size),
      Circuit.WellFormed C →
      Circuit.Consistent C (ratVar F n) (ratConst F n) val →
      (∀ i k : Fin n, val (out i k).val = ∑ j : Fin n, ratX F n i j * ratY F n j k) →
      Nat.ceil ((n : ℝ) ^ ((9 : ℝ) / 4) / 2) ≤ Circuit.nonscalarCount C (IsConstRF F n) val
