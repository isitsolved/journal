theorem Balanced2n.balanced_nonlinearity_bound {n : ℕ} (hn : 4 ≤ n)
    (f : Vec (2 * n) → ZMod 2) (hbal : IsBalanced f) :
    ∃ ω : Vec (2 * n), (2 : ℤ) ^ n + 8 ≤ |W f ω|

theorem Balanced2n.balanced_affine_distance_bound {n : ℕ} (hn : 4 ≤ n)
    (f : Vec (2 * n) → ZMod 2) (hwt : 2 * wt f = 2 ^ (2 * n)) :
    ∃ (ω : Vec (2 * n)) (c : ZMod 2),
      distH f (fun x => dotProduct ω x + c) ≤ 2 ^ (2 * n - 1) - 2 ^ (n - 1) - 4

theorem Balanced2n.exists_balanced_even {n : ℕ} (hn : 1 ≤ n) :
    ∃ f : Vec (2 * n) → ZMod 2, 2 * wt f = 2 ^ (2 * n)
