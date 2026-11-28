OAI.Combinatorics.Sunflower.erdosRadoSunflower : ∀ (r : ℕ),
  3 ≤ r →
    ∃ C,
      1 ≤ C ∧
        ∀ (k : ℕ) (α : Type u_1) (F : Finset (Finset α)),
          (∀ A ∈ F, A.card = k) → C ^ k < F.card → ∃ G ⊆ F, G.card = r ∧ ∃ K, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K
