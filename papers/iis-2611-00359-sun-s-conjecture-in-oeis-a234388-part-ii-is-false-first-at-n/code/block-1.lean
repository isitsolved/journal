theorem conjecture_i_false :
    ¬ ∀ n : ℕ, 1 < n →
      ∃ k m : ℕ, 0 < k ∧ 0 < m ∧ k + m = n ∧ Nat.Prime (2 ^ k * (2 ^ m.totient - 1) + 1)
theorem conjecture_ii_false :
    ¬ ∀ n : ℕ, 2 < n →
      ∃ k m : ℕ, 0 < k ∧ 0 < m ∧ k + m = n ∧ Nat.Prime (2 ^ k * (2 ^ m.totient - 1) - 1)
