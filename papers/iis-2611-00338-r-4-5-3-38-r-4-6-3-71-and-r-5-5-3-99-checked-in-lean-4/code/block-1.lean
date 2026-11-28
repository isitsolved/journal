def RamseyBounds.IsRamseyColouring (t k l : ℕ) {n : ℕ} (c : Finset (Fin n) → Bool) : Prop :=
  (∀ S : Finset (Fin n), S.card = k → ∃ e ⊆ S, e.card = t ∧ c e = true) ∧
  (∀ S : Finset (Fin n), S.card = l → ∃ e ⊆ S, e.card = t ∧ c e = false)
