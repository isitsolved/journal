def RamseyBounds.IsRamseyColouring (t k l : ℕ) {n : ℕ} (c : Finset (Fin n) → Bool) : Prop :=
  (∀ S : Finset (Fin n), S.card = k → ∃ e ⊆ S, e.card = t ∧ c e = true) ∧
  (∀ S : Finset (Fin n), S.card = l → ∃ e ⊆ S, e.card = t ∧ c e = false)

theorem RamseyBounds.ramsey_4_5_3 : ∃ c : Finset (Fin 37) → Bool, IsRamseyColouring 3 4 5 c
theorem RamseyBounds.ramsey_4_6_3 : ∃ c : Finset (Fin 70) → Bool, IsRamseyColouring 3 4 6 c
theorem RamseyBounds.ramsey_5_5_3 : ∃ c : Finset (Fin 98) → Bool, IsRamseyColouring 3 5 5 c
theorem RamseyBounds.ramsey_6_6_4 : ∃ c : Finset (Fin 600) → Bool, IsRamseyColouring 4 6 6 c
theorem RamseyBounds.ramsey_6_6_5 : ∃ c : Finset (Fin 83) → Bool, IsRamseyColouring 5 6 6 c
