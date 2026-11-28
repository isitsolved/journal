import OeisA234360.Generated.PhiSpec
import OeisA234360.Generated.CoverC1
import OeisA234360.Generated.CoverC3
import OeisA234360.Generated.CoverC4

/-!
# Three conjectures of Zhi-Wei Sun in OEIS A234360 are false

Statements are the negations of `OeisA234360.conjecture_1`, `conjecture_3`, `conjecture_4`
in google-deepmind/formal-conjectures, word for word.

* `conjecture_1_false`: `n = 4722` has no `0 < k < n` with `(k+1)^φ(n-k) + k` prime.
* `conjecture_3_false`: `n = 7588` has no `0 < k < n` with `k (k+1)^φ(n-k) + 1` prime.
* `conjecture_4_false`: `n = 3998` has no `0 < k < n` and prime `p` with
  `(p+1)^2 = k^2 (k+1)^φ(n-k)`.
-/

namespace OeisA234360

/-- Conjecture (i) of A234360 fails at `n = 4722`. -/
theorem conjecture_1_false : ¬ ∀ n : ℕ, 1 < n → 0 < a n := by
  intro h
  have h0 := h 4722 (by norm_num)
  have hz : a 4722 = 0 := by
    unfold a
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro k hk
    rw [Finset.mem_Ico] at hk
    obtain ⟨q, hq⟩ := coverC1 k (by omega) hk.2
    rw [← f1_eq (phiT_eq _ (by omega))]
    exact not_prime_of_certOK hq
  omega

/-- Conjecture (ii), first form, of A234360 fails at `n = 7588`. -/
theorem conjecture_3_false :
    ¬ ∀ n : ℕ, 1 < n →
      ∃ k, 0 < k ∧ k < n ∧ Nat.Prime (k * (k + 1) ^ (n - k).totient + 1) := by
  intro h
  obtain ⟨k, hk0, hkn, hp⟩ := h 7588 (by norm_num)
  obtain ⟨q, hq⟩ := coverC3 k hk0 hkn
  exact not_prime_of_certOK hq (f3_eq (n := 7588) (k := k) (phiT_eq _ (by omega)) ▸ hp)

/-- Conjecture (ii), second form, of A234360 fails at `n = 3998`. -/
theorem conjecture_4_false :
    ¬ ∀ n : ℕ, 3 < n →
      ∃ k, 0 < k ∧ k < n ∧
        ∃ p : ℕ, p.Prime ∧ (p + 1) ^ 2 = k ^ 2 * (k + 1) ^ (n - k).totient := by
  intro h
  obtain ⟨k, hk0, hkn, hp⟩ := h 3998 (by norm_num)
  obtain ⟨q, hq⟩ := coverC4 k hk0 hkn
  exact ok4_spec (phiT_eq _ (by omega)) hq hp

end OeisA234360

#print axioms OeisA234360.conjecture_1_false
#print axioms OeisA234360.conjecture_3_false
#print axioms OeisA234360.conjecture_4_false
