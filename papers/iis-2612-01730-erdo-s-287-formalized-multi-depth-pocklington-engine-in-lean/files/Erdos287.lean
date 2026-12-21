import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Sum
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Rat.BigOperators
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic

/-!
# Erdős Problem #287: Formalized $p$-adic Top-Valuation, Multi-Depth, Harmonic-Stretch,
and Pocklington Chain Exclusion Engine

This module formalizes the universal analytic and arithmetic exclusion engine for Erdős #287:
if `1 = ∑ d ∈ S, 1 / d` with distinct integers `2 ≤ a = min S < ... < M = max S` and
maximum consecutive gap at most 2, then:

1. **Universal $p$-adic Top-Valuation Zero-Sum Theorem** (`top_valuation_zero_sum`):
   for any prime `p`, if `S` contains a multiple of `p^e` (`e ≥ 1`) and `M < (K + 1) * p^e`,
   then `p` divides `∑ j ∈ J, L_K / j` for some nonempty `J ⊆ {1, ..., K}` with all `j ∈ J`
   coprime to `p`.
2. **Exact Verified Multi-Depth Prime Ceilings** (`forbidden_depth6`, `forbidden_depth10`):
   - `K = 6` (`L_6 = 60`): no prime `q > 137` divides any nonempty subset sum of `{60/j : 1 ≤ j ≤ 6}`
     (matching `K = 5` at zero extra prime cost);
   - `K = 10` (`L_10 = 2520`): no prime `q > 7129` divides any nonempty subset sum of
     `{2520/j : 1 ≤ j ≤ 10}` (matching `K = 9` at zero extra prime cost).
3. **Sharp Harmonic-Integral Stretch** (`harmonic_stretch_543_200`):
   `∑ d ∈ Icc (x + 1) M, (1 : ℝ) / d < 1` whenever `2 ≤ x`, `x + 1 ≤ M`, and `200 * M ≤ 543 * x`
   (tightening `27/10 = 540/200` to `543/200 = 2.715 < e`).
4. **Universal Pocklington Primality Certificate** (`pocklington_prime`):
   deterministically certifies primality of `P = k * q^e + 1` (`k ∈ {2, 4}`) from a single
   witness base `a`.
5. **Certified-Link & Chained-Interval Exclusion Theorems**
   (`certified_link_excludes`, `certified_chain_excludes`):
   every certified `(k, q, e, a)` link (`k = 2, q > 137` or `k = 4, q > 7129`) unconditionally
   excludes every maximum denominator `M ∈ [k * q^e + 1, 543 * k * q^e / 200]`, and any
   contiguous chain of certified links excludes their entire union interval.
-/

namespace ErdosProgress.Erdos287

open Finset BigOperators

/-- A finite set `S ⊆ ℕ` is a unit-fraction representation of `1` with denominators `≥ 2`. -/
def IsUnitFractionRep (S : Finset ℕ) : Prop :=
  (∀ d ∈ S, 2 ≤ d) ∧ ∑ d ∈ S, (1 : ℚ) / (d : ℚ) = 1

/-- `S` lies in `[a, M]` with endpoints `a, M ∈ S` and has maximum consecutive gap at most `2`. -/
def HasMaxGapLeTwo (S : Finset ℕ) (a M : ℕ) : Prop :=
  a ∈ S ∧ M ∈ S ∧ (∀ d ∈ S, a ≤ d ∧ d ≤ M) ∧
    ∀ x : ℕ, a ≤ x → x < M → x ∈ S ∨ x + 1 ∈ S

/-- No unit-fraction representation of `1` with maximum denominator `M` has max gap `≤ 2`. -/
def ExcludedMaxDenom (M : ℕ) : Prop :=
  ∀ (S : Finset ℕ) (a : ℕ), IsUnitFractionRep S → HasMaxGapLeTwo S a M → False

/-! ### Section 1: Universal $p$-adic Top-Valuation Zero-Sum Theorem -/

/-- Least common multiple of `{1, ..., K}` (as a `ℕ`). -/
def lcmUpTo : ℕ → ℕ
  | 0 => 1
  | K + 1 => Nat.lcm (lcmUpTo K) (K + 1)

lemma lcmUpTo_pos (K : ℕ) : 0 < lcmUpTo K := by
  induction K with
  | zero => exact Nat.one_pos
  | succ K ih => exact Nat.lcm_pos ih (Nat.succ_pos K)

lemma dvd_lcmUpTo {K j : ℕ} (hj1 : 1 ≤ j) (hjK : j ≤ K) : j ∣ lcmUpTo K := by
  induction K with
  | zero => omega
  | succ K ih =>
    unfold lcmUpTo
    rcases Nat.eq_or_lt_of_le hjK with rfl | hlt
    · exact Nat.dvd_lcm_right _ _
    · exact dvd_trans (ih (Nat.lt_succ_iff.mp hlt)) (Nat.dvd_lcm_left _ _)

/-- **Universal $p$-adic Top-Valuation Zero-Sum Theorem**:
if `S` is a unit-fraction representation of `1`, `p` is prime, `S` contains a multiple of `p^e`
(`e ≥ 1`), and every `d ∈ S` satisfies `d < (K + 1) * p^e`, then there exists a nonempty
`J ⊆ {1, ..., K}` of `p`-coprime cofactors such that `p ∣ ∑ j ∈ J, lcmUpTo K / j`. -/
theorem top_valuation_zero_sum {S : Finset ℕ} {p e K : ℕ}
    (hrep : IsUnitFractionRep S) (hp : Nat.Prime p) (he : 1 ≤ e)
    (hmax : ∀ d ∈ S, d < (K + 1) * p ^ e)
    (hex : ∃ d ∈ S, p ^ e ∣ d) :
    ∃ J : Finset ℕ, J.Nonempty ∧
      (∀ j ∈ J, 1 ≤ j ∧ j ≤ K ∧ ¬ p ∣ j) ∧
      p ∣ ∑ j ∈ J, lcmUpTo K / j := by
  have hSne : S.Nonempty := by
    rcases hex with ⟨d, hd, _⟩
    exact ⟨d, hd⟩
  have hdpos : ∀ d ∈ S, 0 < d := fun d hd => by have := hrep.1 d hd; omega
  let h : ℕ := S.sup' hSne (fun d => d.factorization p)
  have h_ge_e : e ≤ h := by
    rcases hex with ⟨d, hd, hdvd⟩
    have hd0 : d ≠ 0 := (hdpos d hd).ne'
    have hle : e ≤ d.factorization p := (hp.pow_dvd_iff_le_factorization hd0).mp hdvd
    exact le_trans hle (Finset.le_sup' (fun x => x.factorization p) hd)
  let S_top := S.filter (fun d => d.factorization p = h)
  let S_low := S.filter (fun d => d.factorization p ≠ h)
  have hTop_ne : S_top.Nonempty := by
    obtain ⟨d, hd, hdh⟩ := Finset.exists_mem_eq_sup' hSne (fun x => x.factorization p)
    exact ⟨d, Finset.mem_filter.mpr ⟨hd, hdh.symm⟩⟩
  have hpe_le_ph : p ^ e ≤ p ^ h := Nat.pow_le_pow_right hp.pos h_ge_e
  have h_top_props : ∀ d ∈ S_top, p ^ h ∣ d ∧ 1 ≤ d / p ^ h ∧ d / p ^ h ≤ K ∧ ¬ p ∣ (d / p ^ h) := by
    intro d hd
    have hdS : d ∈ S := (Finset.mem_filter.mp hd).1
    have hdh : d.factorization p = h := (Finset.mem_filter.mp hd).2
    have hd0 : d ≠ 0 := (hdpos d hdS).ne'
    have hdvd : p ^ h ∣ d := (hp.pow_dvd_iff_le_factorization hd0).mpr (le_of_eq hdh.symm)
    have hph_pos : 0 < p ^ h := pow_pos hp.pos h
    have hj_pos : 1 ≤ d / p ^ h := by
      have hle : p ^ h ≤ d := Nat.le_of_dvd (hdpos d hdS) hdvd
      exact (Nat.le_div_iff_mul_le hph_pos).mpr (by simpa using hle)
    have hj_le_K : d / p ^ h ≤ K := by
      have hlt : d < (K + 1) * p ^ h :=
        lt_of_lt_of_le (hmax d hdS) (Nat.mul_le_mul_left (K + 1) hpe_le_ph)
      have hlt' : d / p ^ h < K + 1 := (Nat.div_lt_iff_lt_mul hph_pos).mpr hlt
      omega
    have hnotdvd : ¬ p ∣ (d / p ^ h) := by
      intro hpd
      have hmul : p ^ (h + 1) ∣ d := by
        rcases hpd with ⟨q, hq⟩
        refine ⟨q, ?_⟩
        calc d = p ^ h * (d / p ^ h) := (Nat.mul_div_cancel' hdvd).symm
          _ = p ^ h * (p * q) := by rw [hq]
          _ = p ^ (h + 1) * q := by rw [pow_succ]; ring
      have hle1 : h + 1 ≤ d.factorization p := (hp.pow_dvd_iff_le_factorization hd0).mp hmul
      omega
    exact ⟨hdvd, hj_pos, hj_le_K, hnotdvd⟩
  let J : Finset ℕ := S_top.image (fun d => d / p ^ h)
  have hJ_inj : Set.InjOn (fun d => d / p ^ h) S_top := by
    intro d1 hd1 d2 hd2 heq
    have h1 := (h_top_props d1 hd1).1
    have h2 := (h_top_props d2 hd2).1
    have heq' : d1 / p ^ h = d2 / p ^ h := heq
    calc d1 = p ^ h * (d1 / p ^ h) := (Nat.mul_div_cancel' h1).symm
      _ = p ^ h * (d2 / p ^ h) := by rw [heq']
      _ = d2 := Nat.mul_div_cancel' h2
  refine ⟨J, hTop_ne.image _, ?_, ?_⟩
  · intro j hj
    rcases Finset.mem_image.mp hj with ⟨d, hd, rfl⟩
    exact (h_top_props d hd).2
  · let strip (d : ℕ) : ℕ := d / p ^ (d.factorization p)
    have hstrip_coprime : ∀ d ∈ S_low, ¬ p ∣ strip d := by
      intro d hd
      have hdS : d ∈ S := (Finset.mem_filter.mp hd).1
      have hd0 : d ≠ 0 := (hdpos d hdS).ne'
      have hdvd : p ^ (d.factorization p) ∣ d := Nat.ordProj_dvd d p
      intro hpd
      rcases hpd with ⟨q, hq⟩
      have hmul : p ^ (d.factorization p + 1) ∣ d := by
        refine ⟨q, ?_⟩
        calc d = p ^ (d.factorization p) * strip d := (Nat.mul_div_cancel' hdvd).symm
          _ = p ^ (d.factorization p) * (p * q) := by rw [hq]
          _ = p ^ (d.factorization p + 1) * q := by rw [pow_succ]; ring
      have := (hp.pow_dvd_iff_le_factorization hd0).mp hmul
      omega
    let B : ℕ := ∏ d ∈ S_low, strip d
    have hB_not_dvd : ¬ p ∣ B := by
      intro hpd
      rw [Prime.dvd_finsetProd_iff hp.prime] at hpd
      rcases hpd with ⟨d, hd, hdd⟩
      exact hstrip_coprime d hd hdd
    let L : ℕ := lcmUpTo K
    have hsplit : ∑ d ∈ S, (1 : ℚ) / (d : ℚ) =
        (∑ d ∈ S_top, (1 : ℚ) / (d : ℚ)) + ∑ d ∈ S_low, (1 : ℚ) / (d : ℚ) := by
      rw [← Finset.sum_filter_add_sum_filter_not S (fun d => d.factorization p = h)]
    have hsum1 : (∑ d ∈ S_top, (1 : ℚ) / (d : ℚ)) + ∑ d ∈ S_low, (1 : ℚ) / (d : ℚ) = 1 := by
      rw [← hsplit, hrep.2]
    have hmul_q : ((B * L * p ^ h : ℕ) : ℚ) =
        (∑ d ∈ S_top, ((B * (L / (d / p ^ h)) : ℕ) : ℚ)) +
        ∑ d ∈ S_low, ((p ^ (h - d.factorization p) * (B / strip d) * L : ℕ) : ℚ) := by
      have h1 : ((B * L * p ^ h : ℕ) : ℚ) * 1 =
          ((B * L * p ^ h : ℕ) : ℚ) *
            ((∑ d ∈ S_top, (1 : ℚ) / (d : ℚ)) + ∑ d ∈ S_low, (1 : ℚ) / (d : ℚ)) := by
        rw [hsum1]
      rw [mul_one, mul_add, Finset.mul_sum, Finset.mul_sum] at h1
      rw [h1]
      congr 1
      · refine Finset.sum_congr rfl fun d hd => ?_
        obtain ⟨hdvd, hj1, hjK, _⟩ := h_top_props d hd
        have hdS : d ∈ S := (Finset.mem_filter.mp hd).1
        have hd0 : (d : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (hdpos d hdS).ne'
        have hj_dvd_L : (d / p ^ h) ∣ L := dvd_lcmUpTo hj1 hjK
        have hnat : B * L * p ^ h = d * (B * (L / (d / p ^ h))) := by
          calc B * L * p ^ h = B * ((d / p ^ h) * (L / (d / p ^ h))) * p ^ h := by
                rw [Nat.mul_div_cancel' hj_dvd_L]
            _ = (p ^ h * (d / p ^ h)) * (B * (L / (d / p ^ h))) := by ring
            _ = d * (B * (L / (d / p ^ h))) := by rw [Nat.mul_div_cancel' hdvd]
        have hq : ((B * L * p ^ h : ℕ) : ℚ) = (d : ℚ) * ((B * (L / (d / p ^ h)) : ℕ) : ℚ) := by
          exact_mod_cast hnat
        rw [hq, mul_one_div, mul_div_cancel_left₀ _ hd0]
      · refine Finset.sum_congr rfl fun d hd => ?_
        have hdS : d ∈ S := (Finset.mem_filter.mp hd).1
        have hd0 : (d : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (hdpos d hdS).ne'
        have hle : d.factorization p ≤ h := Finset.le_sup' (fun x => x.factorization p) hdS
        have hsd_dvd_B : strip d ∣ B := Finset.dvd_prod_of_mem strip hd
        have hd_eq : p ^ (d.factorization p) * strip d = d :=
          Nat.mul_div_cancel' (Nat.ordProj_dvd d p)
        have hnat : B * L * p ^ h = d * (p ^ (h - d.factorization p) * (B / strip d) * L) := by
          calc B * L * p ^ h
              = (strip d * (B / strip d)) * L * (p ^ (d.factorization p) * p ^ (h - d.factorization p)) := by
                  rw [Nat.mul_div_cancel' hsd_dvd_B, ← pow_add, Nat.add_sub_of_le hle]
            _ = (p ^ (d.factorization p) * strip d) * (p ^ (h - d.factorization p) * (B / strip d) * L) := by ring
            _ = d * (p ^ (h - d.factorization p) * (B / strip d) * L) := by rw [hd_eq]
        have hq : ((B * L * p ^ h : ℕ) : ℚ) =
            (d : ℚ) * ((p ^ (h - d.factorization p) * (B / strip d) * L : ℕ) : ℚ) := by
          exact_mod_cast hnat
        rw [hq, mul_one_div, mul_div_cancel_left₀ _ hd0]
    have hnat_eq : B * L * p ^ h =
        (∑ d ∈ S_top, B * (L / (d / p ^ h))) +
        ∑ d ∈ S_low, p ^ (h - d.factorization p) * (B / strip d) * L := by
      exact_mod_cast hmul_q
    have hp_lhs : p ∣ B * L * p ^ h :=
      dvd_mul_of_dvd_right (dvd_pow_self p (by omega : h ≠ 0)) _
    have hp_low : p ∣ ∑ d ∈ S_low, p ^ (h - d.factorization p) * (B / strip d) * L := by
      refine Finset.dvd_sum fun d hd => ?_
      have hdS : d ∈ S := (Finset.mem_filter.mp hd).1
      have hne : d.factorization p ≠ h := (Finset.mem_filter.mp hd).2
      have hle : d.factorization p ≤ h := Finset.le_sup' (fun x => x.factorization p) hdS
      have hdiff : h - d.factorization p ≠ 0 := by omega
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_pow_self p hdiff) _) _
    have hp_top : p ∣ ∑ d ∈ S_top, B * (L / (d / p ^ h)) := by
      have hsum_dvd : p ∣ (∑ d ∈ S_top, B * (L / (d / p ^ h))) +
          ∑ d ∈ S_low, p ^ (h - d.factorization p) * (B / strip d) * L := by
        rw [← hnat_eq]; exact hp_lhs
      exact (Nat.dvd_add_left hp_low).mp hsum_dvd
    rw [← Finset.mul_sum] at hp_top
    have hp_sum : p ∣ ∑ d ∈ S_top, L / (d / p ^ h) :=
      (hp.dvd_mul.mp hp_top).resolve_left hB_not_dvd
    rwa [Finset.sum_image (by intro a ha b hb hab; exact hJ_inj ha hb hab)]

/-! ### Section 2: Exact Verified Multi-Depth Prime Ceilings (`K = 1, 2, 6, 10`) -/

/-- Exact depth-1 exclusion: no prime power `p^e > M / 2` can lie in `S`. -/
theorem forbidden_depth1 {S : Finset ℕ} {p e : ℕ}
    (hrep : IsUnitFractionRep S) (hp : Nat.Prime p) (he : 1 ≤ e)
    (hmax : ∀ d ∈ S, d < 2 * p ^ e) : ∀ d ∈ S, ¬ p ^ e ∣ d := by
  intro d hd hdvd
  obtain ⟨J, hJne, hJprop, hpJ⟩ := top_valuation_zero_sum hrep hp he hmax ⟨d, hd, hdvd⟩
  have hJsub : J ⊆ {1} := by
    intro j hj
    have ⟨h1, h2, _⟩ := hJprop j hj
    simp only [Finset.mem_singleton]; omega
  have hJeq : J = {1} := Finset.Subset.antisymm hJsub (by
    rcases hJne with ⟨j, hj⟩
    have hj1 : j = 1 := Finset.mem_singleton.mp (hJsub hj)
    subst hj1; exact Finset.singleton_subset_iff.mpr hj)
  rw [hJeq] at hpJ
  have hval : ∑ j ∈ ({1} : Finset ℕ), lcmUpTo 1 / j = 1 := by decide
  rw [hval] at hpJ
  exact hp.not_dvd_one hpJ

/-- Exact depth-2 exclusion: for `p > 3`, no multiple of `p^e` lies in `S` when `max S < 3 * p^e`. -/
theorem forbidden_depth2 {S : Finset ℕ} {p e : ℕ}
    (hrep : IsUnitFractionRep S) (hp : Nat.Prime p) (hp3 : 3 < p) (he : 1 ≤ e)
    (hmax : ∀ d ∈ S, d < 3 * p ^ e) : ∀ d ∈ S, ¬ p ^ e ∣ d := by
  intro d hd hdvd
  obtain ⟨J, hJne, hJprop, hpJ⟩ := top_valuation_zero_sum hrep hp he hmax ⟨d, hd, hdvd⟩
  have hJsub : J ⊆ {1, 2} := by
    intro j hj
    have ⟨h1, h2, _⟩ := hJprop j hj
    simp only [Finset.mem_insert, Finset.mem_singleton]; omega
  have hsum_le : ∑ j ∈ J, lcmUpTo 2 / j ≤ 3 := by
    calc ∑ j ∈ J, lcmUpTo 2 / j ≤ ∑ j ∈ ({1, 2} : Finset ℕ), lcmUpTo 2 / j :=
          Finset.sum_le_sum_of_subset hJsub
      _ = 3 := by decide
  have hsum_pos : 0 < ∑ j ∈ J, lcmUpTo 2 / j := by
    rcases hJne with ⟨j, hj⟩
    have ⟨h1, h2, _⟩ := hJprop j hj
    have hL : lcmUpTo 2 = 2 := by decide
    have hterm : 0 < lcmUpTo 2 / j := by
      rw [hL]
      exact Nat.div_pos h2 (by omega)
    exact lt_of_lt_of_le hterm (Finset.single_le_sum (fun _ _ => Nat.zero_le _) hj)
  have hple : p ≤ ∑ j ∈ J, lcmUpTo 2 / j := Nat.le_of_dvd hsum_pos hpJ
  omega

/-- Fast structural-recursion verifier: checks that every nonempty subset sum of `ts`
satisfies `ok`. Runs in O(2^|ts|) kernel steps with zero bitmask overhead. -/
def checkAllSubsums (ok : ℕ → Bool) : List ℕ → ℕ → Bool
  | [], acc => if acc == 0 then true else ok acc
  | t :: rest, acc => checkAllSubsums ok rest acc && checkAllSubsums ok rest (acc + t)

lemma checkAllSubsums_spec {ok : ℕ → Bool} {ts : List ℕ} {acc : ℕ}
    (h : checkAllSubsums ok ts acc = true) :
    ∀ (chosen : List ℕ), chosen.Sublist ts →
      acc + chosen.sum ≠ 0 → ok (acc + chosen.sum) = true := by
  induction ts generalizing acc with
  | nil =>
    intro chosen hsub hne
    have hnil : chosen = [] := List.sublist_nil.mp hsub
    subst hnil
    simp only [List.sum_nil, add_zero] at hne ⊢
    simp only [checkAllSubsums] at h
    have hne0 : (acc == 0) = false := beq_false_of_ne hne
    rw [hne0] at h
    simpa using h
  | cons t rest ih =>
    intro chosen hsub hne
    simp only [checkAllSubsums, Bool.and_eq_true] at h
    cases hsub with
    | cons _ hsub' =>
      exact ih h.1 chosen hsub' hne
    | @cons_cons l₁ _ _ hsub' =>
      simp only [List.sum_cons] at hne ⊢
      have hne' : acc + t + l₁.sum ≠ 0 := by omega
      have hres := ih h.2 l₁ hsub' hne'
      rwa [Nat.add_assoc] at hres

/-- Convert any `J ⊆ {1, ..., K}` to a sublist of `(List.range K).map (fun i => lcmUpTo K / (i + 1))`. -/
lemma finset_sum_as_sublist {K : ℕ} (J : Finset ℕ) (hJ : ∀ j ∈ J, 1 ≤ j ∧ j ≤ K) :
    ∃ chosen : List ℕ,
      chosen.Sublist ((List.range K).map (fun i => lcmUpTo K / (i + 1))) ∧
      chosen.sum = ∑ j ∈ J, lcmUpTo K / j := by
  classical
  -- Filter `List.range K` by `fun i => i + 1 ∈ J`
  let l : List ℕ := (List.range K).filter (fun i => decide (i + 1 ∈ J))
  refine ⟨l.map (fun i => lcmUpTo K / (i + 1)),
    List.Sublist.map _ (List.filter_sublist), ?_⟩
  have hnodup : l.Nodup := (List.nodup_range).filter _
  have htoFinset : l.toFinset = J.image (fun j => j - 1) := by
    ext i
    simp only [l, List.mem_toFinset, List.mem_filter, List.mem_range, decide_eq_true_eq,
      Finset.mem_image]
    constructor
    · rintro ⟨_, hiJ⟩
      exact ⟨i + 1, hiJ, by omega⟩
    · rintro ⟨j, hjJ, rfl⟩
      have ⟨h1, h2⟩ := hJ j hjJ
      exact ⟨by omega, by rwa [Nat.sub_add_cancel h1]⟩
  calc (l.map (fun i => lcmUpTo K / (i + 1))).sum
      = ∑ i ∈ l.toFinset, lcmUpTo K / (i + 1) := by
          rw [← List.sum_toFinset _ hnodup]
    _ = ∑ i ∈ J.image (fun j => j - 1), lcmUpTo K / (i + 1) := by rw [htoFinset]
    _ = ∑ j ∈ J, lcmUpTo K / (j - 1 + 1) := by
          rw [Finset.sum_image]
          intro a ha b hb hab
          have ha1 := (hJ a ha).1
          have hb1 := (hJ b hb).1
          have hab' : a - 1 = b - 1 := hab
          omega
    _ = ∑ j ∈ J, lcmUpTo K / j := by
          refine Finset.sum_congr rfl fun j hj => ?_
          have h1 := (hJ j hj).1
          rw [Nat.sub_add_cancel h1]

/-- Smoothness checker for `K = 6` (`max sum = 147`): every `n ≤ 147` has all prime factors
`≤ 137` if either `n ≤ 137` or `n` is divisible by some `d ∈ [2, 11]` (since then `n/d ≤ 73 < 137`). -/
def allFactorsLe137 (n : ℕ) : Bool :=
  if n ≤ 137 then true
  else [2, 3, 5, 7, 11].any fun d => n % d == 0

/-- Smoothness checker for `K = 10` (`max sum = 7381`): every `n ≤ 7381` has all prime factors
`≤ 7129` if either `n ≤ 7129` or `n` is divisible by some `d ∈ [2, 85]` (since then `n/d ≤ 3690 < 7129`). -/
def allFactorsLe7129 (n : ℕ) : Bool :=
  if n ≤ 7129 then true
  else (List.range 84).any fun i => n % (i + 2) == 0

lemma terms6_eq : (List.range 6).map (fun i => lcmUpTo 6 / (i + 1)) = [60, 30, 20, 15, 12, 10] := by
  decide

lemma terms10_eq :
    (List.range 10).map (fun i => lcmUpTo 10 / (i + 1)) =
      [2520, 1260, 840, 630, 504, 420, 360, 315, 280, 252] := by
  decide

/-- Kernel-checked exact certificate: `P_max(6) = 137` (matching `K = 5` at zero extra prime cost!). -/
lemma cert_Pmax_6 : checkAllSubsums allFactorsLe137 [60, 30, 20, 15, 12, 10] 0 = true := by
  decide

/-- Kernel-checked exact certificate: `P_max(10) = 7129` (matching `K = 9` at zero extra prime cost!). -/
lemma cert_Pmax_10 :
    checkAllSubsums allFactorsLe7129 [2520, 1260, 840, 630, 504, 420, 360, 315, 280, 252] 0 = true := by
  decide

lemma not_prime_gt_137_dvd {n p : ℕ} (hn_pos : 0 < n) (hn_le : n ≤ 147)
    (hcert : allFactorsLe137 n = true) (hp : Nat.Prime p) (hp137 : 137 < p) : ¬ p ∣ n := by
  intro hdvd
  unfold allFactorsLe137 at hcert
  split_ifs at hcert with hle
  · have := Nat.le_of_dvd hn_pos hdvd; omega
  · rw [List.any_eq_true] at hcert
    rcases hcert with ⟨d, hd, hmod⟩
    have hd_bounds : 2 ≤ d ∧ d ≤ 11 := by
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hd
      rcases hd with rfl | rfl | rfl | rfl | rfl <;> omega
    have hdv : d ∣ n := Nat.dvd_of_mod_eq_zero (beq_iff_eq.mp hmod)
    have hcop : Nat.Coprime p d := hp.coprime_iff_not_dvd.mpr (fun hpd => by
      have := Nat.le_of_dvd (by omega) hpd; omega)
    have hpmul : p ∣ d * (n / d) := by rwa [Nat.mul_div_cancel' hdv]
    have hpq : p ∣ n / d := hcop.dvd_of_dvd_mul_left hpmul
    have hq_pos : 0 < n / d := Nat.div_pos (Nat.le_of_dvd hn_pos hdv) (by omega)
    have hq_le : n / d ≤ 73 := by
      have : 2 * (n / d) ≤ d * (n / d) := Nat.mul_le_mul_right _ hd_bounds.1
      rw [Nat.mul_div_cancel' hdv] at this
      omega
    have := Nat.le_of_dvd hq_pos hpq
    omega

lemma not_prime_gt_7129_dvd {n p : ℕ} (hn_pos : 0 < n) (hn_le : n ≤ 7381)
    (hcert : allFactorsLe7129 n = true) (hp : Nat.Prime p) (hp7129 : 7129 < p) : ¬ p ∣ n := by
  intro hdvd
  unfold allFactorsLe7129 at hcert
  split_ifs at hcert with hle
  · have := Nat.le_of_dvd hn_pos hdvd; omega
  · rw [List.any_eq_true] at hcert
    rcases hcert with ⟨i, hi, hmod⟩
    have hi_lt : i < 84 := List.mem_range.mp hi
    have hdv : (i + 2) ∣ n := Nat.dvd_of_mod_eq_zero (beq_iff_eq.mp hmod)
    have hcop : Nat.Coprime p (i + 2) := hp.coprime_iff_not_dvd.mpr (fun hpd => by
      have := Nat.le_of_dvd (by omega) hpd; omega)
    have hpmul : p ∣ (i + 2) * (n / (i + 2)) := by rwa [Nat.mul_div_cancel' hdv]
    have hpq : p ∣ n / (i + 2) := hcop.dvd_of_dvd_mul_left hpmul
    have hq_pos : 0 < n / (i + 2) := Nat.div_pos (Nat.le_of_dvd hn_pos hdv) (by omega)
    have hq_le : n / (i + 2) ≤ 3690 := by
      have : 2 * (n / (i + 2)) ≤ (i + 2) * (n / (i + 2)) := Nat.mul_le_mul_right _ (by omega)
      rw [Nat.mul_div_cancel' hdv] at this
      omega
    have := Nat.le_of_dvd hq_pos hpq
    omega

/-- Exact depth-6 exclusion: for ANY prime `q > 137` and `e ≥ 1`, if `max S < 7 * q^e`,
then NO multiple of `q^e` can appear in `S`. -/
theorem forbidden_depth6 {S : Finset ℕ} {q e : ℕ}
    (hrep : IsUnitFractionRep S) (hq : Nat.Prime q) (hq137 : 137 < q) (he : 1 ≤ e)
    (hmax : ∀ d ∈ S, d < 7 * q ^ e) : ∀ d ∈ S, ¬ q ^ e ∣ d := by
  intro d hd hdvd
  obtain ⟨J, hJne, hJprop, hqJ⟩ := top_valuation_zero_sum hrep hq he hmax ⟨d, hd, hdvd⟩
  obtain ⟨chosen, hsub, hsum_eq⟩ := finset_sum_as_sublist J (fun j hj => ⟨(hJprop j hj).1, (hJprop j hj).2.1⟩)
  rw [terms6_eq] at hsub
  have hsum_pos : 0 < ∑ j ∈ J, lcmUpTo 6 / j := by
    rcases hJne with ⟨j, hj⟩
    have ⟨h1, h2, _⟩ := hJprop j hj
    have hL : lcmUpTo 6 = 60 := by decide
    have hterm : 0 < lcmUpTo 6 / j := by rw [hL]; exact Nat.div_pos (by omega) (by omega)
    exact lt_of_lt_of_le hterm (Finset.single_le_sum (fun _ _ => Nat.zero_le _) hj)
  have hsum_le : chosen.sum ≤ 147 := by
    have hle : chosen.sum ≤ ([60, 30, 20, 15, 12, 10] : List ℕ).sum :=
      hsub.sum_le_sum (fun _ _ => Nat.zero_le _)
    have htot : ([60, 30, 20, 15, 12, 10] : List ℕ).sum = 147 := by decide
    omega
  rw [← hsum_eq] at hqJ hsum_pos
  have hok := checkAllSubsums_spec cert_Pmax_6 chosen hsub (by omega)
  simp only [zero_add] at hok
  exact not_prime_gt_137_dvd hsum_pos hsum_le hok hq hq137 hqJ

/-- Exact depth-10 exclusion: for ANY prime `q > 7129` and `e ≥ 1`, if `max S < 11 * q^e`,
then NO multiple of `q^e` can appear in `S` (matching `K = 9` at zero extra prime cost!). -/
theorem forbidden_depth10 {S : Finset ℕ} {q e : ℕ}
    (hrep : IsUnitFractionRep S) (hq : Nat.Prime q) (hq7129 : 7129 < q) (he : 1 ≤ e)
    (hmax : ∀ d ∈ S, d < 11 * q ^ e) : ∀ d ∈ S, ¬ q ^ e ∣ d := by
  intro d hd hdvd
  obtain ⟨J, hJne, hJprop, hqJ⟩ := top_valuation_zero_sum hrep hq he hmax ⟨d, hd, hdvd⟩
  obtain ⟨chosen, hsub, hsum_eq⟩ := finset_sum_as_sublist J (fun j hj => ⟨(hJprop j hj).1, (hJprop j hj).2.1⟩)
  rw [terms10_eq] at hsub
  have hsum_pos : 0 < ∑ j ∈ J, lcmUpTo 10 / j := by
    rcases hJne with ⟨j, hj⟩
    have ⟨h1, h2, _⟩ := hJprop j hj
    have hL : lcmUpTo 10 = 2520 := by decide
    have hterm : 0 < lcmUpTo 10 / j := by rw [hL]; exact Nat.div_pos (by omega) (by omega)
    exact lt_of_lt_of_le hterm (Finset.single_le_sum (fun _ _ => Nat.zero_le _) hj)
  have hsum_le : chosen.sum ≤ 7381 := by
    have hle : chosen.sum ≤ ([2520, 1260, 840, 630, 504, 420, 360, 315, 280, 252] : List ℕ).sum :=
      hsub.sum_le_sum (fun _ _ => Nat.zero_le _)
    have htot : ([2520, 1260, 840, 630, 504, 420, 360, 315, 280, 252] : List ℕ).sum = 7381 := by decide
    omega
  rw [← hsum_eq] at hqJ hsum_pos
  have hok := checkAllSubsums_spec cert_Pmax_10 chosen hsub (by omega)
  simp only [zero_add] at hok
  exact not_prime_gt_7129_dvd hsum_pos hsum_le hok hq hq7129 hqJ

/-! ### Section 3: Sharp Harmonic-Integral Stretch (`543 / 200 = 2.715 < e`) -/

/-- `543 / 200 < exp 1` (from the 7-term Taylor lower bound `1957 / 720 > 543 / 200`). -/
lemma rat_543_200_lt_exp_one : (543 : ℝ) / 200 < Real.exp 1 := by
  have h := Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 1) 7
  have hval : (∑ i ∈ Finset.range 7, (1 : ℝ) ^ i / (i.factorial : ℝ)) = 1957 / 720 := by
    norm_num [Finset.sum_range_succ, Nat.factorial]
  linarith

/-- For every integer `d ≥ 2`, `1 / d < log (d / (d - 1))`. -/
lemma inv_lt_log_div {d : ℕ} (hd : 2 ≤ d) :
    (1 : ℝ) / (d : ℝ) < Real.log ((d : ℝ) / ((d : ℝ) - 1)) := by
  have hd_pos : (0 : ℝ) < (d : ℝ) := by exact_mod_cast (by omega : 0 < d)
  have hd1_pos : (0 : ℝ) < (d : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hd
    linarith
  have hne : -((1 : ℝ) / (d : ℝ)) ≠ 0 := by
    have : (0 : ℝ) < 1 / (d : ℝ) := one_div_pos.mpr hd_pos
    linarith
  have hexp := Real.add_one_lt_exp hne
  have h1 : (1 : ℝ) - 1 / (d : ℝ) = ((d : ℝ) - 1) / (d : ℝ) := by field_simp
  have h2 : ((d : ℝ) - 1) / (d : ℝ) < Real.exp (-(1 / (d : ℝ))) := by linarith
  have h3 : Real.log (((d : ℝ) - 1) / (d : ℝ)) < -(1 / (d : ℝ)) := by
    have hlog := Real.log_lt_log (div_pos hd1_pos hd_pos) h2
    rwa [Real.log_exp] at hlog
  have h4 : Real.log ((d : ℝ) / ((d : ℝ) - 1)) = -Real.log (((d : ℝ) - 1) / (d : ℝ)) := by
    rw [Real.log_div hd_pos.ne' hd1_pos.ne', Real.log_div hd1_pos.ne' hd_pos.ne']
    ring
  linarith

/-- Sharp harmonic stretch lemma: if `2 ≤ x`, `x + 1 ≤ M`, and `200 * M ≤ 543 * x`, then
`∑ d ∈ Icc (x + 1) M, 1 / d < 1`. -/
theorem harmonic_stretch_543_200 {x M : ℕ} (hx : 2 ≤ x) (hxM : x + 1 ≤ M)
    (hbound : 200 * M ≤ 543 * x) :
    ∑ d ∈ Finset.Icc (x + 1) M, (1 : ℝ) / (d : ℝ) < 1 := by
  have hxpos : (0 : ℝ) < (x : ℝ) := by exact_mod_cast (by omega : 0 < x)
  have hMpos : (0 : ℝ) < (M : ℝ) := by exact_mod_cast (by omega : 0 < M)
  have htele : ∀ n : ℕ, x ≤ n →
      ∑ d ∈ Finset.Icc (x + 1) n, Real.log ((d : ℝ) / ((d : ℝ) - 1)) =
        Real.log ((n : ℝ) / (x : ℝ)) := by
    intro n
    induction n with
    | zero => intro h; omega
    | succ n ih =>
      intro hxn
      rcases Nat.eq_or_lt_of_le hxn with rfl | hlt
      · have hne : (n + 1 : ℝ) ≠ 0 := by positivity
        simp [hne]
      · have hle : x ≤ n := by omega
        have hIcc : Finset.Icc (x + 1) (n + 1) = insert (n + 1) (Finset.Icc (x + 1) n) := by
          ext d; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
        have hnotmem : n + 1 ∉ Finset.Icc (x + 1) n := by simp
        rw [hIcc, Finset.sum_insert hnotmem, ih hle]
        have hnpos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
        have hn1pos : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
        have hsub : ((n + 1 : ℕ) : ℝ) - 1 = (n : ℝ) := by push_cast; ring
        rw [hsub, Real.log_div hn1pos.ne' hnpos.ne', Real.log_div hnpos.ne' hxpos.ne',
            Real.log_div hn1pos.ne' hxpos.ne']
        ring
  have hne : (Finset.Icc (x + 1) M).Nonempty := ⟨x + 1, Finset.mem_Icc.mpr ⟨le_rfl, hxM⟩⟩
  have hsum_lt : ∑ d ∈ Finset.Icc (x + 1) M, (1 : ℝ) / (d : ℝ) <
      ∑ d ∈ Finset.Icc (x + 1) M, Real.log ((d : ℝ) / ((d : ℝ) - 1)) := by
    refine Finset.sum_lt_sum_of_nonempty hne fun d hd => ?_
    have hd2 : 2 ≤ d := by have := (Finset.mem_Icc.mp hd).1; omega
    exact inv_lt_log_div hd2
  rw [htele M (by omega)] at hsum_lt
  have hratio : (M : ℝ) / (x : ℝ) ≤ 543 / 200 := by
    rw [div_le_div_iff₀ hxpos (by norm_num : (0 : ℝ) < 200)]
    have : (M : ℝ) * 200 ≤ 543 * (x : ℝ) := by exact_mod_cast (by omega : M * 200 ≤ 543 * x)
    linarith
  have hlog_lt : Real.log ((M : ℝ) / (x : ℝ)) < 1 := by
    calc Real.log ((M : ℝ) / (x : ℝ))
        ≤ Real.log (543 / 200) := Real.log_le_log (div_pos hMpos hxpos) hratio
      _ < Real.log (Real.exp 1) := Real.log_lt_log (by norm_num) rat_543_200_lt_exp_one
      _ = 1 := Real.log_exp 1
  exact lt_trans hsum_lt hlog_lt

/-- If two consecutive integers `x, x + 1` are forbidden from `S`, and `x + 1 ≤ M ≤ 543 * x / 200`,
then `S` cannot be a gap-`≤ 2` unit-fraction representation of `1` with max denominator `M`. -/
theorem forbidden_consecutive_pair_excludes {S : Finset ℕ} {a x M : ℕ}
    (hrep : IsUnitFractionRep S) (hgap : HasMaxGapLeTwo S a M)
    (hx : 2 ≤ x) (hxM : x + 1 ≤ M) (hbound : 200 * M ≤ 543 * x)
    (hforb0 : x ∉ S) (hforb1 : x + 1 ∉ S) : False := by
  have ha_gt : x < a := by
    by_contra hle
    have hle' : a ≤ x := by omega
    rcases hgap.2.2.2 x hle' (by omega) with h0 | h1
    · exact hforb0 h0
    · exact hforb1 h1
  have hsub : S ⊆ Finset.Icc (x + 1) M := by
    intro d hd
    have ⟨hlo, hhi⟩ := hgap.2.2.1 d hd
    exact Finset.mem_Icc.mpr ⟨by omega, hhi⟩
  have hsum_r : ∑ d ∈ S, (1 : ℝ) / (d : ℝ) = 1 := by
    have := congrArg (fun q : ℚ => (q : ℝ)) hrep.2
    simpa [Rat.cast_sum] using this
  have hle : ∑ d ∈ S, (1 : ℝ) / (d : ℝ) ≤ ∑ d ∈ Finset.Icc (x + 1) M, (1 : ℝ) / (d : ℝ) :=
    Finset.sum_le_sum_of_subset_of_nonneg hsub (fun d _ _ => by positivity)
  have hlt := harmonic_stretch_543_200 hx hxM hbound
  linarith

/-! ### Section 4: Universal Pocklington Primality Certificate for `P = k * q^e + 1` -/

/-- Universal Pocklington primality theorem for `P = k * q^e + 1`:
if `q` is prime, `e ≥ 1`, `P = k * q^e + 1`, `(q^e)^2 > P`, and some witness `a` satisfies
`(a^(k * q^(e-1)))^q % P = 1` and `Nat.Coprime (a^(k * q^(e-1)) - 1) P`,
then `Nat.Prime P`. -/
theorem pocklington_prime {k q e a : ℕ}
    (hq : Nat.Prime q) (he : 1 ≤ e) (hk : 1 ≤ k)
    (hsq : k * q ^ e + 1 < (q ^ e) ^ 2)
    (hw1 : (a ^ (k * q ^ (e - 1))) ^ q % (k * q ^ e + 1) = 1)
    (hw2 : Nat.Coprime (a ^ (k * q ^ (e - 1)) - 1) (k * q ^ e + 1)) :
    Nat.Prime (k * q ^ e + 1) := by
  set P := k * q ^ e + 1
  have hk_ne0 : k ≠ 0 := by omega
  have hP2 : 2 ≤ P := by
    have : 1 ≤ k * q ^ e := Nat.mul_pos hk (pow_pos hq.pos e)
    omega
  rw [Nat.prime_def_lt']
  refine ⟨hP2, fun r hr2 hrlt hrP => ?_⟩
  have hnot_prime : ¬ Nat.Prime P := by
    intro hPp
    rcases hPp.eq_one_or_self_of_dvd r hrP with h1 | hself <;> omega
  let p := P.minFac
  have hp : Nat.Prime p := Nat.minFac_prime (by omega)
  have hpP : p ∣ P := Nat.minFac_dvd P
  have hp_sq : p ^ 2 ≤ P := Nat.minFac_sq_le_self (by omega) hnot_prime
  have : Fact (Nat.Prime p) := ⟨hp⟩
  let w : ℕ := a ^ (k * q ^ (e - 1))
  have hw_pos : 1 ≤ w := by
    by_contra h0
    have hw0 : w = 0 := by omega
    have hmod0 : w ^ q % P = 0 := by rw [hw0, zero_pow hq.ne_zero]; simp
    have : w ^ q % P = 1 := hw1
    omega
  have hpowP : P ∣ (w ^ q - 1) := by
    have hge1 : 1 ≤ w ^ q := one_le_pow₀ hw_pos
    have hmod1 : w ^ q % P = 1 := hw1
    have hdiv_eq : w ^ q = P * (w ^ q / P) + 1 := by
      have := (Nat.div_add_mod (w ^ q) P).symm
      omega
    exact ⟨w ^ q / P, by omega⟩
  have hpow_p : p ∣ (w ^ q - 1) := dvd_trans hpP hpowP
  have hwp_q : ((w : ZMod p)) ^ q = 1 := by
    have h0 : ((w ^ q - 1 : ℕ) : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr hpow_p
    have hge1 : 1 ≤ w ^ q := one_le_pow₀ hw_pos
    rw [Nat.cast_sub hge1, Nat.cast_pow, Nat.cast_one, sub_eq_zero] at h0
    exact h0
  have hwp_ne1 : (w : ZMod p) ≠ 1 := by
    intro heq
    have h0 : ((w - 1 : ℕ) : ZMod p) = 0 := by
      rw [Nat.cast_sub hw_pos, Nat.cast_one, heq, sub_self]
    have hpd : p ∣ w - 1 := (ZMod.natCast_eq_zero_iff _ _).mp h0
    have hcop : Nat.Coprime (w - 1) p := hw2.coprime_dvd_right hpP
    have h1 : p ∣ 1 := by
      have := Nat.dvd_gcd hpd (dvd_refl p)
      rwa [hcop.gcd_eq_one] at this
    exact hp.not_dvd_one h1
  have ha_ne0 : (a : ZMod p) ≠ 0 := by
    intro ha0
    have hke_pos : 0 < k * q ^ (e - 1) := Nat.mul_pos hk (pow_pos hq.pos _)
    have hw0 : (w : ZMod p) = 0 := by
      change ((a ^ (k * q ^ (e - 1)) : ℕ) : ZMod p) = 0
      rw [Nat.cast_pow, ha0, zero_pow hke_pos.ne']
    rw [hw0, zero_pow hq.ne_zero] at hwp_q
    exact zero_ne_one hwp_q
  let u : (ZMod p)ˣ := Units.mk0 (a : ZMod p) ha_ne0
  have hu_pow_q : u ^ (k * q ^ e) = 1 := by
    apply Units.ext
    have hmul : k * q ^ e = k * q ^ (e - 1) * q := by
      rw [mul_assoc, ← pow_succ, Nat.sub_add_cancel he]
    rw [hmul, pow_mul]
    simpa [u, w] using hwp_q
  have hu_not_prev : u ^ (k * q ^ (e - 1)) ≠ 1 := by
    intro h1
    apply hwp_ne1
    have := congrArg Units.val h1
    simpa [u, w] using this
  have hord_dvd : orderOf u ∣ k * q ^ e := orderOf_dvd_of_pow_eq_one hu_pow_q
  have hord_not_dvd : ¬ orderOf u ∣ k * q ^ (e - 1) := by
    intro hd
    exact hu_not_prev (orderOf_dvd_iff_pow_eq_one.mp hd)
  have hqe_dvd_ord : q ^ e ∣ orderOf u := by
    have hord_pos : 0 < orderOf u := orderOf_pos u
    rw [hq.pow_dvd_iff_le_factorization hord_pos.ne']
    by_contra hlt
    have hlt' : (orderOf u).factorization q < e := by omega
    apply hord_not_dvd
    rw [← Nat.factorization_le_iff_dvd hord_pos.ne' (Nat.mul_pos hk (pow_pos hq.pos _)).ne']
    intro r
    have hle_all := (Nat.factorization_le_iff_dvd hord_pos.ne'
      (Nat.mul_pos hk (pow_pos hq.pos _)).ne').mpr hord_dvd r
    rw [Nat.factorization_mul hk_ne0 (pow_pos hq.pos e).ne', Finsupp.coe_add, Pi.add_apply,
        hq.factorization_pow] at hle_all
    rw [Nat.factorization_mul hk_ne0 (pow_pos hq.pos (e - 1)).ne', Finsupp.coe_add, Pi.add_apply,
        hq.factorization_pow]
    by_cases hrq : r = q
    · subst hrq; simp only [Finsupp.single_eq_same] at hle_all ⊢; omega
    · simp only [Finsupp.single_eq_of_ne hrq, add_zero] at hle_all ⊢; exact hle_all
  have hord_dvd_pm1 : orderOf u ∣ p - 1 := by
    have hcard : Fintype.card (ZMod p)ˣ = p - 1 := ZMod.card_units p
    rw [← hcard]
    exact orderOf_dvd_card
  have hqe_dvd_pm1 : q ^ e ∣ p - 1 := dvd_trans hqe_dvd_ord hord_dvd_pm1
  have hpm1_pos : 0 < p - 1 := by have := hp.two_le; omega
  have hqe_le_pm1 : q ^ e ≤ p - 1 := Nat.le_of_dvd hpm1_pos hqe_dvd_pm1
  have hqe_lt_p : q ^ e < p := by omega
  have hsq_lt : (q ^ e) ^ 2 < p ^ 2 := Nat.pow_lt_pow_left hqe_lt_p (by decide)
  omega

/-! ### Section 5: Certified Pocklington Links & Chained Interval Coverage -/

/-- A certified Pocklington link `(k, q, e, a)` for Erdős #287:
either `k = 2` with `q > 137` (depth `≤ 6`), or `k = 4` with `q > 7129` (depth `≤ 10`). -/
structure CertifiedLink where
  k : ℕ
  q : ℕ
  e : ℕ
  a : ℕ
  hq_prime : Nat.Prime q
  he_pos : 1 ≤ e
  hk_valid : (k = 2 ∧ 137 < q) ∨ (k = 4 ∧ 7129 < q)
  hsq : k * q ^ e + 1 < (q ^ e) ^ 2
  hw1 : (a ^ (k * q ^ (e - 1))) ^ q % (k * q ^ e + 1) = 1
  hw2 : Nat.Coprime (a ^ (k * q ^ (e - 1)) - 1) (k * q ^ e + 1)

def CertifiedLink.lo (L : CertifiedLink) : ℕ := L.k * L.q ^ L.e + 1
def CertifiedLink.hi (L : CertifiedLink) : ℕ := 543 * L.k * L.q ^ L.e / 200

/-- Every certified Pocklington link unconditionally excludes every maximum denominator
`M ∈ [k * q^e + 1, 543 * k * q^e / 200]`. -/
theorem certified_link_excludes (L : CertifiedLink) {M : ℕ}
    (hlo : L.lo ≤ M) (hhi : M ≤ L.hi) : ExcludedMaxDenom M := by
  intro S a hrep hgap
  set h := L.q ^ L.e
  set x := L.k * h
  have hk_pos : 1 ≤ L.k := by
    rcases L.hk_valid with ⟨hk2, _⟩ | ⟨hk4, _⟩ <;> omega
  have hP_prime : Nat.Prime (x + 1) :=
    pocklington_prime L.hq_prime L.he_pos hk_pos L.hsq L.hw1 L.hw2
  have hq_ge : 138 ≤ L.q := by
    rcases L.hk_valid with ⟨_, hq⟩ | ⟨_, hq⟩ <;> omega
  have hh_ge : 138 ≤ h := le_trans hq_ge (Nat.le_self_pow (by have := L.he_pos; omega) L.q)
  have hx_ge : 138 ≤ x := le_trans hh_ge (Nat.le_mul_of_pos_left h hk_pos)
  have hP_gt3 : 3 < x + 1 := by omega
  have hx_ge2 : 2 ≤ x := by omega
  have hbound : 200 * M ≤ 543 * x := by
    have hdiv : M ≤ 543 * x / 200 := by simpa [CertifiedLink.hi, x, h, mul_assoc] using hhi
    omega
  have hforb1 : x + 1 ∉ S := by
    intro hmem
    have hlt3 : ∀ d ∈ S, d < 3 * (x + 1) ^ 1 := by
      intro d hd
      have hdM := (hgap.2.2.1 d hd).2
      simp only [pow_one]
      omega
    exact forbidden_depth2 hrep hP_prime hP_gt3 le_rfl hlt3 (x + 1) hmem (by simp)
  have hforb0 : x ∉ S := by
    intro hmem
    rcases L.hk_valid with ⟨hk2, hq137⟩ | ⟨hk4, hq7129⟩
    · have hx2 : x = 2 * h := by simp [x, hk2]
      have hlt7 : ∀ d ∈ S, d < 7 * L.q ^ L.e := by
        intro d hd
        have hdM := (hgap.2.2.1 d hd).2
        have : 200 * d ≤ 543 * (2 * h) := by omega
        change d < 7 * h
        omega
      exact forbidden_depth6 hrep L.hq_prime hq137 L.he_pos hlt7 x hmem (dvd_mul_left h L.k)
    · have hx4 : x = 4 * h := by simp [x, hk4]
      have hlt11 : ∀ d ∈ S, d < 11 * L.q ^ L.e := by
        intro d hd
        have hdM := (hgap.2.2.1 d hd).2
        have : 200 * d ≤ 543 * (4 * h) := by omega
        change d < 11 * h
        omega
      exact forbidden_depth10 hrep L.hq_prime hq7129 L.he_pos hlt11 x hmem (dvd_mul_left h L.k)
  exact forbidden_consecutive_pair_excludes hrep hgap hx_ge2 hlo hbound hforb0 hforb1

/-- Contiguous chain of certified Pocklington links starting at `start` and reaching `finish`. -/
inductive CertifiedChain (start : ℕ) : ℕ → Type
  | nil : CertifiedChain start start
  | cons {mid : ℕ} (L : CertifiedLink)
      (hconnect : L.lo ≤ mid + 1) (hadv : mid ≤ L.hi)
      (rest : CertifiedChain start mid) :
      CertifiedChain start L.hi

/-- Any contiguous chain of certified Pocklington links extends an exclusion of `[2, start]`
to an exclusion of `[2, finish]`. -/
theorem certified_chain_excludes {start finish : ℕ} (C : CertifiedChain start finish)
    (hbase : ∀ M, 2 ≤ M → M ≤ start → ExcludedMaxDenom M) :
    ∀ M, 2 ≤ M → M ≤ finish → ExcludedMaxDenom M := by
  induction C with
  | nil => exact hbase
  | @cons mid L hconnect _ _ ih =>
    intro M hM2 hMhi
    by_cases hle : M ≤ mid
    · exact ih M hM2 hle
    · exact certified_link_excludes L (by omega) hMhi

end ErdosProgress.Erdos287
