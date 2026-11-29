/-- **Classification for `k ≤ 30`.** Every exception `(n, k)` of Erdős problem 1094 with `k ≤ 30`
(and any `n`) is one of the 14 known exceptions. -/
theorem exc_classification {n k : ℕ} (he : (n, k) ∈ Exc) (hk : k ≤ 30) : (n, k) ∈ known14 := …

/-- **Exact classification for `k ≤ 30`**: for every `n`, `(n, k)` is an exception iff it is one of the 14. -/
theorem exc_iff_of_le_30 {n k : ℕ} (hk : k ≤ 30) : (n, k) ∈ Exc ↔ (n, k) ∈ known14 := …

/-- **Reduction.** The Formal Conjectures statement of Erdős problem 1094 (`Exc` is finite) holds
iff the exceptions have bounded `k`. -/
theorem exc_finite_iff_bounded : Exc.Finite ↔ ∃ K : ℕ, ∀ n k : ℕ, (n, k) ∈ Exc → k ≤ K := …

/-- Any further exception has `k ≥ 31`. -/
theorem new_exception_large_k {n k : ℕ} (he : (n, k) ∈ Exc) (hnew : (n, k) ∉ known14) : 31 ≤ k := …

/-- **Residue windows.** For an exception `(n, k)` and every prime `q ≤ max (n / k) k`: `k mod q ≤ n mod q`.
For `k < q ≤ n / k` this reads `k ≤ n mod q`; for `k / 2 < q ≤ k` it reads `k - q ≤ n mod q`. -/
theorem exc_mod_le {n k q : ℕ} (he : (n, k) ∈ Exc) (hq : q.Prime) (hle : q ≤ max (n / k) k) :
    k % q ≤ n % q := …

/-- **Every term is (`k`-smooth) × (primes above `n / k`).** For an exception `(n, k)`, a prime dividing one of
`n, n - 1, …, n - k + 1` is either `≤ k` or `> n / k`. -/
theorem exc_term_prime {n k j q : ℕ} (he : (n, k) ∈ Exc) (hj : j < k) (hq : q.Prime) (hd : q ∣ n - j) :
    q ≤ k ∨ n / k < q := …

/-- For an exception with `n ≥ k^2`, a term has at most one prime factor above `n / k` (two would exceed `n`):
if primes `q₁ q₂ > n / k` satisfy `q₁ * q₂ ∣ n - j`, contradiction. -/
theorem exc_term_one_large {n k j q₁ q₂ : ℕ} (he : (n, k) ∈ Exc) (hn2 : k ^ 2 ≤ n) (hjn : j < n)
    (h1 : n / k < q₁) (h2 : n / k < q₂) (hd : q₁ * q₂ ∣ n - j) : False := …

/-- **Floor-prime theorem.** In an exception of Erdős 1094 with `n ≥ k²`, for every `m` with `k/2 < m ≤ k`
the quotient `n / m` is a prime, unless the term `m * (n / m)` is `k`-smooth. -/
theorem exc_floor_prime {n k m : ℕ} (he : (n, k) ∈ Exc) (hn2 : k * k ≤ n) (hm1 : k < 2 * m)
    (hm2 : m ≤ k) : (n / m).Prime ∨ ∀ q : ℕ, q.Prime → q ∣ m * (n / m) → q ≤ k := …

/-- **Structure of the multiples of `u`.** In an exception with `n ≥ k²`, for every `u` and every `s < k / u`,
the term `u * (n / u - s)` is `k`-smooth, or `n / u - s = b * q` with `q` a prime `> n / k` and `u * b < k`. -/
theorem exc_floor_struct {n k u s : ℕ} (he : (n, k) ∈ Exc) (hn2 : k * k ≤ n) (hs : s < k / u) :
    (∀ q : ℕ, q.Prime → q ∣ u * (n / u - s) → q ≤ k) ∨
      ∃ q b : ℕ, q.Prime ∧ n / k < q ∧ n / u - s = b * q ∧ u * b < k := …

/-- Interval lemma. `p` prime in `(k/2, k]` and `N * p ≤ n < N * p + k - p` imply `p ∣ C(n, k)`. -/
theorem dvd_choose_of_window {n k N p : ℕ} (hp : p.Prime) (hp2 : k < 2 * p) (hpk : p ≤ k)
    (hNp : N * p ≤ n) (hlow : n + p < N * p + k) : p ∣ n.choose k := …

/-- An exception of Erdős 1094 has no prime in any window `((n - k)/(N - 1), n/N]` inside `(k/2, k]`. -/
theorem exc_no_window {n k N p : ℕ} (he : (n, k) ∈ Exc) (hp : p.Prime) (hp2 : k < 2 * p)
    (hpk : p ≤ k) (hNp : N * p ≤ n) (hlow : n + p < N * p + k) : False := …
