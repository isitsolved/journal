∀ (k : ℕ) (hk : 2 ≤ k) (m : Fin k → ℕ), Monotone m → 1 ≤ m ⟨0, ⋯⟩ →
  ∃ n0, ∀ (n : ℕ), n0 ≤ n → ∀ {V : Type} [inst : Fintype V] (T : SimpleGraph V),
    T.IsTree → Fintype.card V = n →
      Erdos550.ramsey T (Erdos550.Kmult k m) ≤
        (k - 1) * (Erdos550.ramsey T (Erdos550.Kmult 2 fun j => m (Fin.castLE hk j)) - 1) + m ⟨0, ⋯⟩
