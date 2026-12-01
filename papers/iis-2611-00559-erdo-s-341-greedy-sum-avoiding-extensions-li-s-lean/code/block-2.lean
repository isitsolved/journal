theorem not_erdos_341 :
    ∃ a : ℕ → ℕ, StrictMono a ∧ (∀ n, 0 < a n) ∧
      (∃ k : ℕ, ∀ n : ℕ, k ≤ n →
        (¬ ∃ i ≤ n, ∃ j ≤ n, a i + a j = a (n + 1)) ∧
        ∀ t : ℕ, a n < t → t < a (n + 1) →
          ∃ i ≤ n, ∃ j ≤ n, a i + a j = t) ∧
      ¬ ∃ N p : ℕ, 0 < p ∧ ∀ n : ℕ, N ≤ n →
        a (n + p + 1) - a (n + p) = a (n + 1) - a n
