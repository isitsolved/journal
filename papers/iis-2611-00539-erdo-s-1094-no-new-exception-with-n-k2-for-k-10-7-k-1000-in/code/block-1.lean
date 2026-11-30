theorem exc_mod_pow_le {n k p : ℕ} (he : (n, k) ∈ Exc) (hp : p.Prime) (hpk : p ≤ k) (e : ℕ) :
    k % p ^ e ≤ n % p ^ e

theorem exc_of_chkK {k p₁ p₂ : ℕ} {qs : List (ℕ × ℕ)} {known : List ℕ}
    (h : chkK k p₁ p₂ qs known = true) {n : ℕ} (he : (n, k) ∈ Exc) (hn : n < k * k) : n ∈ known

theorem exc_iff_below_sq {n k : ℕ} (hk : k ≤ 1000) (hn : n < k * k) :
    (n, k) ∈ Exc ↔ (n, k) ∈ known14

theorem exists_prime_dvd_choose_below_sq {n k : ℕ} (h29 : 29 ≤ k) (hk : k ≤ 1000) (h2 : 2 * k ≤ n)
    (hn : n < k * k) : ∃ p : ℕ, p.Prime ∧ p ≤ k ∧ p ∣ n.choose k

theorem dvd_choose_of_mod_pow_lt {n k p e : ℕ} (hp : p.Prime) (h : n % p ^ e < k % p ^ e) :
    p ∣ n.choose k

theorem exists_prime_dvd_choose_low {n k : ℕ} (h5 : 5 ≤ k) (hk : k ≤ 1000) (h1 : k + 2 ≤ n)
    (hn : n < 2 * k) : ∃ p : ℕ, p.Prime ∧ p ≤ k ∧ p ∣ n.choose k

theorem exists_prime_dvd_choose_lt_sq {n k : ℕ} (h29 : 29 ≤ k) (hk : k ≤ 1000) (h1 : k + 2 ≤ n)
    (hn : n < k * k) : ∃ p : ℕ, p.Prime ∧ p ≤ k ∧ p ∣ n.choose k

theorem exc_iff_of_le_40 {n k : ℕ} (hk : k ≤ 40) : (n, k) ∈ Exc ↔ (n, k) ∈ known14

theorem new_exception_ge_41 {n k : ℕ} (he : (n, k) ∈ Exc) (hnew : (n, k) ∉ known14) : 41 ≤ k

theorem not_exc_of_gap_two {n k L : ℕ} (h2 : 2 * k ≤ n) (hL : 8 * n * (L + 1) ≤ k * k)
    (hgap : ∀ a : ℕ, k < 2 * (a + 1) → a + L ≤ k → ∃ p : ℕ, p.Prime ∧ a < p ∧ p ≤ a + L) :
    (n, k) ∉ Exc

theorem not_exc_of_prime_gap {n k L : ℕ} (h2 : 2 * k ≤ n) (hL : 8 * n * (L + 1) ≤ k * k)
    (hgap : ∀ q : ℕ, q.Prime → q < k → ∃ p : ℕ, p.Prime ∧ q < p ∧ p ≤ q + L) :
    (n, k) ∉ Exc

theorem exc_prime_mem_bad {n k p : ℕ} (he : (n, k) ∈ Exc) (hp : p.Prime) (h1 : k < 2 * p) (h2 : p ≤ k) :
    2 ≤ n / p ∧ n / (n / p + 1) < p ∧ p ≤ (n - k) / (n / p - 1)

theorem exc_card_primes_le_sum {n k B : ℕ} (he : (n, k) ∈ Exc) (hB : B ≤ k) :
    ((Finset.Ioc (k / 2) B).filter Nat.Prime).card ≤
      ∑ q ∈ Finset.Icc (n / B) (2 * n / k), ((n - k) / (q - 1) - n / (q + 1))

theorem exc_card_primes_le {n k B : ℕ} (he : (n, k) ∈ Exc) (hB : B ≤ k)
    (hn : B * (2 * B) ≤ n + B * (k + 1)) :
    ((Finset.Ioc (k / 2) B).filter Nat.Prime).card ≤ 2 * n / k + 1 - n / B

theorem exc_card_primes_le_mul {n k B W : ℕ} (he : (n, k) ∈ Exc) (hB : B ≤ k)
    (hW : 2 * B ≤ k + 1 + (W + 1) * (n / B)) :
    ((Finset.Ioc (k / 2) B).filter Nat.Prime).card ≤ (W + 1) * (2 * n / k + 1 - n / B)
