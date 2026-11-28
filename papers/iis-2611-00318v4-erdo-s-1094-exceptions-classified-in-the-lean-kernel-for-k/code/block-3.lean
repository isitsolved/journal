/-! ## Consequence for Erdős problem 1094 -/

/-- The exceptional set of Erdős Problem 1094 (verbatim from Formal Conjectures). -/
def Exc : Set (ℕ × ℕ) :=
  {(n, k) : ℕ × ℕ | 0 < k ∧ 2 * k ≤ n ∧ (n.choose k).minFac > max (n / k) k}

/-- **Theorem (1094).** For every exception `(n, k)` of Erdős problem 1094, the multiple `k * (n / k)` of `k`
in `(n - k, n]` divides `lcm(1, …, k)`. -/
theorem exc_multiple_dvd_lcm {n k : ℕ} (h : (n, k) ∈ Exc) : k * (n / k) ∣ (Finset.Icc 1 k).lcm id := by
  obtain ⟨hk, hn, hmin⟩ := h
  have hadm : ∀ q : ℕ, q.Prime → q ≤ k → ¬ q ∣ n.choose k := by
    intro q hq hqk hd
    have := Nat.minFac_le_of_dvd hq.two_le hd
    have := le_max_right (n / k) k
    omega
  have hi : n % k < k := Nat.mod_lt _ hk
  have hin : n % k ≤ n := Nat.mod_le _ _
  have hm : n - n % k = k * (n / k) := by
    have := Nat.div_add_mod n k
    omega
  rw [← hm]
  refine smooth_term_dvd_lcm hadm hi hin ?_
  intro q hq hd
  by_contra hqk
  have hqk' : k < q := by omega
  rw [hm] at hd
  have hq1 : q ∣ n / k := by
    rcases (hq.dvd_mul).1 hd with h1 | h1
    · exact absurd (Nat.le_of_dvd hk h1) (by omega)
    · exact h1
  have hpos : 0 < n / k := Nat.div_pos (by omega) hk
  have hqle : q ≤ n / k := Nat.le_of_dvd hpos hq1
  -- q divides the term n - n % k of the falling factorial, hence C(n,k)
  have hterm : q ∣ n.descFactorial k := by
    rw [Nat.descFactorial_eq_prod_range]
    exact dvd_trans (hm ▸ hd) (Finset.dvd_prod_of_mem _ (Finset.mem_range.2 hi))
  rw [Nat.descFactorial_eq_factorial_mul_choose] at hterm
  have hc : q ∣ n.choose k := by
    rcases (hq.dvd_mul).1 hterm with h1 | h1
    · exact absurd ((hq.dvd_factorial).1 h1) (by omega)
    · exact h1
  have := Nat.minFac_le_of_dvd hq.two_le hc
  have := le_max_left (n / k) k
  omega

/-- **Corollary (1094).** Every exception of Erdős problem 1094 satisfies `n < lcm(1, …, k) + k`.
So for each `k` there are finitely many exceptions, found by a finite search. -/
theorem exc_lt_lcm_add {n k : ℕ} (h : (n, k) ∈ Exc) : n < (Finset.Icc 1 k).lcm id + k := by
  have hd := exc_multiple_dvd_lcm h
  obtain ⟨hk, hn, -⟩ := h
  have hpos : 0 < (Finset.Icc 1 k).lcm id := by
    apply Nat.pos_of_ne_zero
    rw [Ne, Finset.lcm_eq_zero_iff]
    simp
  have := Nat.le_of_dvd hpos hd
  have := Nat.div_add_mod n k
  have := Nat.mod_lt n hk
  omega
