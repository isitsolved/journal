theorem conjecture_i_false :
    ¬ ∀ n : ℕ, 5 < n →
      ∃ k : ℕ, 2 < k ∧ k ≤ n / 2 ∧ (2 ^ k.totient + 2 ^ (n - k).totient - 1).Prime
