theorem erdos_550
    (k : ℕ) (hk : 2 ≤ k) (m : Fin k → ℕ)
    (hmono : Monotone m) (hpos : 1 ≤ m ⟨0, by omega⟩) :
    ∃ n0 : ℕ, ∀ n, n0 ≤ n → ∀ {V : Type} [Fintype V]
      (T : SimpleGraph V), T.IsTree → Fintype.card V = n →
      Erdos550.ramsey T (Erdos550.Kmult k m) ≤
        (k - 1) *
          (Erdos550.ramsey T
            (Erdos550.Kmult 2 (fun j => m (Fin.castLE hk j))) - 1)
          + m ⟨0, by omega⟩ := by
  sorry
