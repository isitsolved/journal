/-- **Classification for `k ≤ 28`.** Every exception `(n, k)` of Erdős problem 1094 with `k ≤ 28`
(and any `n`) is one of the 14 known exceptions. -/
theorem exc_classification {n k : ℕ} (he : (n, k) ∈ Exc) (hk : k ≤ 28) : (n, k) ∈ known14 := by …

/-- **Exact classification for `k ≤ 28`**: for every `n`, `(n, k)` is an exception iff it is one of the 14. -/
theorem exc_iff_of_le_28 {n k : ℕ} (hk : k ≤ 28) : (n, k) ∈ Exc ↔ (n, k) ∈ known14 :=
  ⟨fun he => exc_classification he hk, known14_subset⟩

theorem lcm_pos' (k : ℕ) : 0 < (Finset.Icc 1 k).lcm id := by …

/-- **Reduction.** The Formal Conjectures statement of Erdős problem 1094 (`Exc` is finite) holds
iff the exceptions have bounded `k`. -/
theorem exc_finite_iff_bounded : Exc.Finite ↔ ∃ K : ℕ, ∀ n k : ℕ, (n, k) ∈ Exc → k ≤ K := by …

/-- Any further exception has `k ≥ 29`. -/
theorem new_exception_large_k {n k : ℕ} (he : (n, k) ∈ Exc) (hnew : (n, k) ∉ known14) : 29 ≤ k := by …

/-- **Residue windows.** For an exception `(n, k)` and every prime `q ≤ max (n / k) k`: `k mod q ≤ n mod q`.
For `k < q ≤ n / k` this reads `k ≤ n mod q`; for `k / 2 < q ≤ k` it reads `k - q ≤ n mod q`. -/
theorem exc_mod_le {n k q : ℕ} (he : (n, k) ∈ Exc) (hq : q.Prime) (hle : q ≤ max (n / k) k) :
    k % q ≤ n % q := by …

/-- **Every term is (`k`-smooth) × (primes above `n / k`).** For an exception `(n, k)`, a prime dividing one of
`n, n - 1, …, n - k + 1` is either `≤ k` or `> n / k`. -/
theorem exc_term_prime {n k j q : ℕ} (he : (n, k) ∈ Exc) (hj : j < k) (hq : q.Prime) (hd : q ∣ n - j) :
    q ≤ k ∨ n / k < q := by …

/-- For an exception with `n ≥ k^2`, a term has at most one prime factor above `n / k` (two would exceed `n`):
if primes `q₁ q₂ > n / k` satisfy `q₁ * q₂ ∣ n - j`, contradiction. -/
theorem exc_term_one_large {n k j q₁ q₂ : ℕ} (he : (n, k) ∈ Exc) (hn2 : k ^ 2 ≤ n) (hjn : j < n)
    (h1 : n / k < q₁) (h2 : n / k < q₂) (hd : q₁ * q₂ ∣ n - j) : False := by …

/-- **Floor-prime theorem.** In an exception of Erdős 1094 with `n ≥ k²`, for every `m` with `k/2 < m ≤ k`
the quotient `n / m` is a prime, unless the term `m * (n / m)` is `k`-smooth. -/
theorem exc_floor_prime {n k m : ℕ} (he : (n, k) ∈ Exc) (hn2 : k * k ≤ n) (hm1 : k < 2 * m)
    (hm2 : m ≤ k) : (n / m).Prime ∨ ∀ q : ℕ, q.Prime → q ∣ m * (n / m) → q ≤ k := by …

/-- Interval lemma. `p` prime in `(k/2, k]` and `N * p ≤ n < N * p + k - p` imply `p ∣ C(n, k)`. -/
theorem dvd_choose_of_window {n k N p : ℕ} (hp : p.Prime) (hp2 : k < 2 * p) (hpk : p ≤ k)
    (hNp : N * p ≤ n) (hlow : n + p < N * p + k) : p ∣ n.choose k := by …

/-- An exception of Erdős 1094 has no prime in any window `((n - k)/(N - 1), n/N]` inside `(k/2, k]`. -/
theorem exc_no_window {n k N p : ℕ} (he : (n, k) ∈ Exc) (hp : p.Prime) (hp2 : k < 2 * p)
    (hpk : p ≤ k) (hNp : N * p ≤ n) (hlow : n + p < N * p + k) : False := by …
