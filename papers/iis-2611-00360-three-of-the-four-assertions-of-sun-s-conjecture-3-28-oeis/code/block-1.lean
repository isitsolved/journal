theorem conjecture_1_false : ¬ ∀ n : ℕ, 1 < n → 0 < a n
theorem conjecture_3_false :
    ¬ ∀ n : ℕ, 1 < n → ∃ k, 0 < k ∧ k < n ∧ Nat.Prime (k * (k + 1) ^ (n - k).totient + 1)
theorem conjecture_4_false :
    ¬ ∀ n : ℕ, 3 < n → ∃ k, 0 < k ∧ k < n ∧
      ∃ p : ℕ, p.Prime ∧ (p + 1) ^ 2 = k ^ 2 * (k + 1) ^ (n - k).totient
