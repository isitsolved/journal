theorem circuit_lower_bound (F : Type*) [Field F] {n m : ℕ} (hn : 2 ≤ n)
    (h : MatrixExponent.Computes F n m) : ⌈(n : ℝ) ^ ((9 : ℝ) / 4) / 2⌉₊ ≤ m := by
