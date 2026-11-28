import OeisA234388.Generated.PhiSpec
import OeisA234388.Generated.CoverPlus
import OeisA234388.Generated.CoverMinus

/-!
# Both parts of Sun's conjecture in OEIS A234388 are false

[OEIS A234388](https://oeis.org/A234388) (Zhi-Wei Sun, December 2013), with `φ` Euler's totient:

* (i) every integer `n > 1` can be written as `k + m` with `k, m > 0` and
  `2^k (2^φ(m) - 1) + 1` prime;
* (ii) every integer `n > 2` can be written as `k + m` with `k, m > 0` and
  `2^k (2^φ(m) - 1) - 1` prime.

Part (i) fails at `n = 5962`: this was found by Jason Yuen in 2024 (see OEIS A234399) and is only
formalised here. Part (ii) fails at `n = 9144`, which is new.
-/

namespace OeisA234388

/-- Part (i) fails at `n = 5962` (Jason Yuen, 2024). -/
theorem conjecture_i_false :
    ¬ ∀ n : ℕ, 1 < n →
      ∃ k m : ℕ, 0 < k ∧ 0 < m ∧ k + m = n ∧ Nat.Prime (2 ^ k * (2 ^ m.totient - 1) + 1) := by
  intro h
  obtain ⟨k, m, hk, hm, hkm, hp⟩ := h 5962 (by norm_num)
  obtain ⟨q, hq⟩ := coverPlus k hk (by omega)
  obtain rfl : m = 5962 - k := by omega
  exact not_prime_of_certOK hq (vPlus_eq (n := 5962) (k := k) (phiT_eq _ (by omega)) ▸ hp)

/-- Part (ii) fails at `n = 9144`. -/
theorem conjecture_ii_false :
    ¬ ∀ n : ℕ, 2 < n →
      ∃ k m : ℕ, 0 < k ∧ 0 < m ∧ k + m = n ∧ Nat.Prime (2 ^ k * (2 ^ m.totient - 1) - 1) := by
  intro h
  obtain ⟨k, m, hk, hm, hkm, hp⟩ := h 9144 (by norm_num)
  obtain ⟨q, hq⟩ := coverMinus k hk (by omega)
  obtain rfl : m = 9144 - k := by omega
  exact not_prime_of_certOK hq (vMinus_eq (n := 9144) (k := k) (phiT_eq _ (by omega)) ▸ hp)

end OeisA234388

#print axioms OeisA234388.conjecture_i_false
#print axioms OeisA234388.conjecture_ii_false
