∀ n : ℕ,
  (3 ≤ n → Odd n → f n (n-1) = A n) ∧
  (4 ≤ n → Even n → f n (n-1) = 2*A (n-1)) ∧
  (5 ≤ n → Odd n → f n (n-2) = 2*A (n-2)) ∧
  (6 ≤ n → Even n → f n (n-2) = 4*A (n-3))
