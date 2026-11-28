   (fun X : ℕ ↦ (#{d ∈ Ioc 0 X | IsBadPrime a (1 / 2 + 9 * δ) H d} : ℝ)) =O[atTop]
     fun X : ℕ ↦ (X : ℝ) ^ (1 - δ / 2)
   