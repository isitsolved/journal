import ATGBreakthroughs.Path13_ATGDeepTransferErdos677
import ATGBreakthroughs.Path14_UnconditionalATGErdos677
import ATGBreakthroughs.Path15_UnconditionalATGFrontiers
import ATGBreakthroughs.Path16_Zone3D2ATGClosure
import ATGBreakthroughs.Path17_SharpUniversalRatioGapWall

/-!
# Path 18: Breaking Wall #3 — Zone 4 (`k = 6, 7, 8, 9, 10, 12`) Unconditional Defect-Period Exclusions, Complete `k = 10` Runge Ratio Closure, `k = 7` Gap/Height Clearance (`d ≥ 1031`, `n ≥ 20760`, `¬ 60 ∣ d`) & ATG Zone-4 Transfer (100% Pure-Mathlib Unconditional)

**Purity Guarantee:** Every single definition, lemma, and theorem in this file is **100%
pure-Mathlib unconditional** — ZERO ATG conjecture hypotheses, ZERO ERH, ZERO Baker, ZERO
`sorry`, ZERO custom axioms (`#print axioms` strictly within `[propext, Classical.choice,
Quot.sound]`), ZERO `set_option` workarounds, and ZERO warnings.

## Overview of the Four Pillars (12 Headline Theorems)

- **PILLAR I — Universal Exact Defect-Period Theorem, Constant Prime-Valuation Lock,
  Upper-Block Prime-Power Ceiling & Monotone Gap-Ratio Squeezing (ALL `k ≥ 1`):**
  1. `erdos677_exact_defect_period_and_prime_lock`: Defines the exact minimal defect period
     `defectPeriod k := ∏ p ∈ (blockLcm 0 k).primeFactors, if p ^ (Nat.log p k) ∣ k then 1 else p ^ (Nat.log p k)`.
     Proves `blockDefect (n + defectPeriod k) k = blockDefect n k` for ALL `n`, universal
     period-gap exclusion `defectPeriod k ∣ (m - n) → blockLcm n k ≠ blockLcm m k` (immediately
     clearing `12 ∣ d` for `k = 5`, `20 ∣ d` for `k = 6`, `60 ∣ d` for `k = 7`, `105 ∣ d` for
     `k = 8`, `280 ∣ d` for `k = 9`, `504 ∣ d` for `k = 10`!), universal constant-valuation
     prime lock (`p ^ (Nat.log p k) ∣ k → ¬ p ∣ A ∧ ¬ p ∣ B`, e.g., `2 ∤ AB` for `k = 8`,
     `3 ∤ AB` for `k = 9`, `5 ∤ AB` for `k = 10`), and per-prime gap lock!
  2. `erdos677_upper_block_prime_power_ceiling_and_smooth_floor`: Proves the universal prime-power
     ceiling `p ^ e ≤ min (n + k) (d + k - 1)` for EVERY prime `p` dividing ANY element of either
     block `{n + 1, ..., n + k}` or `{m + 1, ..., m + k}` in a disjoint collision, universal
     prime-power-freeness of the upper block (`¬ IsPrimePow (m + j)`), and Erdős–Selfridge
     peak-row removal guaranteeing at least `k - π(k)` rough rows (`≥ 3` for `k = 7`) whenever
     `(k - 1)! ≤ n`.
  3. `erdos677_monotone_gap_ratio_criterion_and_squeezing`: Proves strict monotonicity of
     `n ↦ blockProd (n + d) k / blockProd n k`, single-witness all-`n` gap elimination, and
     exact pure-`ℕ` ratio squeezing `A * (n + k + d) ^ k < B * (n + k) ^ k` and
     `B * (n + 1) ^ k < A * (n + 1 + d) ^ k`.

- **PILLAR II — Complete Unconditional Resolution of ALL FOUR Realized `k = 10` Runge Defect
  Ratios + Uniform Explicit `k = 10` & `k = 12` Square-Completion Runge Bounds + Erdős–Selfridge
  (`k = 10, 12`, ZERO `tow_6`!):**
  4. `erdos677_k10_exact_square_completion_and_not_square`: Exact Fermat-Little-Theorem quintic
     square-completion identity `65536 * (blockProd x 10 / 25) + k10R25 x = (k10Q5 x) ^ 2`
     + **Erdős–Selfridge for `k = 10`** (`∀ x y : ℕ, blockProd x 10 ≠ y ^ 2`).
  5. `erdos677_k10_square_ratio_explicit_bound`: Pure-algebraic `t³`-split proof of
     `p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2)` (and half when `2 ∣ p - q`) for ALL
     `q ^ 2 * blockProd m 10 = p ^ 2 * blockProd n 10` (`p > q ≥ 1`, ZERO `tow_6`!).
  6. `erdos677_k10_all_four_realized_runge_ratios_complete`: **Complete all-`(n, m)` resolution
     of ALL FOUR realized `k = 10` Runge defect ratios**: ZERO solutions to `P(m, 10) = 4 P(n, 10)`,
     `P(m, 10) = 9 P(n, 10)`, `P(m, 10) = 36 P(n, 10)`, and unique overlapping solution `(7, 8)`
     (ZERO disjoint solutions!) to `4 P(m, 10) = 9 P(n, 10)`.
  7. `erdos677_k12_exact_square_completion_runge_and_not_square`: Exact sextic square-completion
     identity `4 * (blockProd x 12 / 81) + k12R4 x = (k12Q6 x) ^ 2`, **Erdős–Selfridge for
     `k = 12`** (`∀ x y : ℕ, blockProd x 12 ≠ y ^ 2`), and uniform **square-root-in-`p`** Runge
     bound `p * (2 * n + 13) ^ 2 < 4020 * (p ^ 2 - q ^ 2)` (`(2 * n + 13) ^ 2 < 4020 * p`)!

- **PILLAR III — Exact Zone 4 (`k = 6, 7, 8`) Defect-Ratio Catalogs, Complete Overlapping
  Classifications & Unconditional `d`-Gap / `n`-Height Clearance (`k = 7`: `d ≥ 1031`,
  `n ≥ 20760`, `¬ 60 ∣ d`):**
  8. `erdos677_k6_k7_k8_exact_defect_and_ratio_catalog`
  9. `erdos677_k6_k7_k8_overlapping_complete_classification`
  10. `erdos677_k6_k7_k8_unconditional_gap_clearance`
  11. `erdos677_k7_height_floor_and_ratio_by_ratio_clearance`

- **PILLAR IV — Exact Zone 4 Algebraic & ATG Structural Transfer (`k = 6` Four Cubic Elliptic
  Quotients, `k = 7` Symmetric Factorization + ATG `rough7` / `7 × 7` Block-Intersection Matrix
  Adelic Comparison):**
  12. `erdos677_k6_cubic_elliptic_and_k7_atg_zone4_transfer`
-/

namespace ATGBreakthroughs.Path18

open scoped BigOperators
open ATGBreakthroughs.Path11
open ATGBreakthroughs.Path12
open ATGBreakthroughs.Path13
open ATGBreakthroughs.Path14
open ATGBreakthroughs.Path15
open ATGBreakthroughs.Path16
open ATGBreakthroughs.Path17

/-! ============================================================================
    SHARED BINARY-TREE KERNEL VERIFIER (ZERO `set_option`, ZERO `maxRecDepth`)
    ============================================================================ -/

section TreeKernel

/-- Structural binary-tree predicate checker on `[lo, lo + 2 ^ d)`. -/
private def checkTree (P : ℕ → Bool) : ℕ → ℕ → Bool
  | 0, lo => P lo
  | d + 1, lo => checkTree P d lo && checkTree P d (lo + 2 ^ d)

private lemma checkTree_sound (P : ℕ → Bool) (d lo : ℕ) (h : checkTree P d lo = true) :
    ∀ t, lo ≤ t → t < lo + 2 ^ d → P t = true := by
  induction d generalizing lo with
  | zero =>
    intro t h1 h2
    have hteq : t = lo := by omega
    subst hteq
    exact h
  | succ d ih =>
    simp only [checkTree, Bool.and_eq_true] at h
    intro t h1 h2
    by_cases hlt : t < lo + 2 ^ d
    · exact ih lo h.1 t h1 hlt
    · exact ih (lo + 2 ^ d) h.2 t (by omega) (by rw [pow_succ] at h2; omega)

end TreeKernel

/-! ============================================================================
    PILLAR I: UNIVERSAL EXACT DEFECT-PERIOD THEOREM, CONSTANT PRIME-VALUATION
    LOCK, UPPER-BLOCK PRIME-POWER CEILING & MONOTONE GAP-RATIO SQUEEZING
    ============================================================================ -/

section PillarI_UniversalDefectPeriodAndPrimeCeiling

/-- Exact minimal defect period `Q_k = ∏_{p ≤ k, p^{⌊log_p k⌋} ∤ k} p^{⌊log_p k⌋}` of
`n ↦ blockDefect n k`. -/
def defectPeriod (k : ℕ) : ℕ :=
  ∏ p ∈ (Finset.Icc 1 k).filter Nat.Prime,
    if p ^ (Nat.log p k) ∣ k then 1 else p ^ (Nat.log p k)

private lemma defectPeriod_pos (k : ℕ) : 0 < defectPeriod k := by
  unfold defectPeriod
  refine Finset.prod_pos fun p hp => ?_
  have hp_pr := (Finset.mem_filter.mp hp).2
  split_ifs
  · exact Nat.zero_lt_one
  · exact pow_pos hp_pr.pos _

private lemma defectPeriod_dvd_blockLcm_zero {k : ℕ} (hk : 1 ≤ k) :
    defectPeriod k ∣ blockLcm 0 k := by
  have hprod := Nat.prod_factorization_pow_eq_self (blockLcm_pos 0 k).ne'
  rw [← hprod, Finsupp.prod, Nat.support_factorization]
  have hset : (Finset.Icc 1 k).filter Nat.Prime = (blockLcm 0 k).primeFactors := by
    ext p
    simp only [Finset.mem_filter, Finset.mem_Icc, Nat.mem_primeFactors, ne_eq,
      (blockLcm_pos 0 k).ne', not_false_eq_true, and_true]
    constructor
    · rintro ⟨⟨hp1, hpk⟩, hp⟩
      exact ⟨hp, Finset.dvd_lcm (Finset.mem_Icc.mpr ⟨by omega, by omega⟩)⟩
    · rintro ⟨hp, hdvd⟩
      have hbp : ∀ j : ℕ, blockProd 0 j = j.factorial := by
        intro j
        induction j with
        | zero => unfold blockProd; simp
        | succ m ih =>
          unfold blockProd at ih ⊢
          simp only [zero_add] at ih ⊢
          rw [Nat.factorial_succ, Finset.prod_Icc_succ_top (by omega), ih, mul_comm]
      have hfac : p ∣ k.factorial := dvd_trans hdvd
        ⟨blockDefect 0 k, by rw [← hbp k, blockLcm_mul_blockDefect]⟩
      exact ⟨⟨hp.one_lt.le, hp.dvd_factorial.mp hfac⟩, hp⟩
  unfold defectPeriod
  rw [hset]
  refine Finset.prod_dvd_prod_of_dvd _ _ fun p hp => ?_
  have hp_pr := Nat.prime_of_mem_primeFactors hp
  rw [factorization_blockLcm_zero hp_pr hk]
  split_ifs
  · exact one_dvd _
  · exact dvd_refl _

/-- Key periodic-shift invariance of `v_p(blockDefect n k)`:
if `p ^ (Nat.log p k) ∣ k`, then `v_p(blockDefect n k)` is constant (independent of `n`);
otherwise, if `p ^ (Nat.log p k) ∣ s`, then `v_p(blockDefect (n + s) k) = v_p(blockDefect n k)`. -/
private lemma blockDefect_factorization_const_of_pow_dvd {k p : ℕ} (hk : 1 ≤ k) (hp : p.Prime)
    (hdvd : p ^ (Nat.log p k) ∣ k) (n : ℕ) :
    (blockDefect n k).factorization p = (blockDefect 0 k).factorization p := by
  rw [Path13.erdos677_blockDefect_factorization_exact n hk hp,
    Path13.erdos677_blockDefect_factorization_exact 0 hk hp]
  refine Finset.sum_congr rfl fun r hr => ?_
  have hr_b := Finset.mem_Icc.mp hr
  have hpr_dvd : p ^ r ∣ k := dvd_trans (Nat.pow_dvd_pow p hr_b.2) hdvd
  rcases hpr_dvd with ⟨q, hq⟩
  have hpr_pos : 0 < p ^ r := pow_pos hp.pos r
  have h1 : (n + p ^ r * q) / p ^ r = n / p ^ r + q := by
    rw [mul_comm, Nat.add_mul_div_right _ _ hpr_pos]
  have h2 : (0 + p ^ r * q) / p ^ r = q := by
    rw [zero_add, Nat.mul_div_cancel_left q hpr_pos]
  rw [hq, h1, h2, Nat.zero_div]
  omega

private lemma blockDefect_factorization_periodic_of_pow_dvd {k p s : ℕ} (hk : 1 ≤ k) (hp : p.Prime)
    (hdvd : p ^ (Nat.log p k) ∣ s) (n : ℕ) :
    (blockDefect (n + s) k).factorization p = (blockDefect n k).factorization p := by
  rw [Path13.erdos677_blockDefect_factorization_exact (n + s) hk hp,
    Path13.erdos677_blockDefect_factorization_exact n hk hp]
  refine Finset.sum_congr rfl fun r hr => ?_
  have hr_b := Finset.mem_Icc.mp hr
  have hpr_dvd : p ^ r ∣ s := dvd_trans (Nat.pow_dvd_pow p hr_b.2) hdvd
  rcases hpr_dvd with ⟨q, hq⟩
  have hpr_pos : 0 < p ^ r := pow_pos hp.pos r
  have h1 : (n + p ^ r * q + k) / p ^ r = (n + k) / p ^ r + q := by
    rw [show n + p ^ r * q + k = (n + k) + q * p ^ r by ring,
      Nat.add_mul_div_right _ _ hpr_pos]
  have h2 : (n + p ^ r * q) / p ^ r = n / p ^ r + q := by
    rw [mul_comm, Nat.add_mul_div_right _ _ hpr_pos]
  rw [hq, h1, h2]
  omega

/-- **Theorem 18.1 (100% Pure-Mathlib Unconditional — Exact Universal Defect-Period Theorem,
Period-Gap Exclusion & Constant Prime-Valuation Lock for ALL `k ≥ 1`)**:
For **EVERY `k ≥ 1`**:
1. `0 < defectPeriod k`, `defectPeriod k ∣ blockLcm 0 k`, and for ALL `n : ℕ`,
   `blockDefect (n + defectPeriod k) k = blockDefect n k`.
2. **Universal Period-Gap Exclusion:** For ALL `n < m`, if `defectPeriod k ∣ (m - n)`, then
   `blockLcm n k ≠ blockLcm m k`.
3. **Universal Constant Prime-Valuation Lock:** For EVERY prime `p` with `p ^ (Nat.log p k) ∣ k`
   (including every prime power `k = p ^ a` and every prime `p ∣ k` with `p ^ (k.factorization p + 1) > k`),
   `∀ n, (blockDefect n k).factorization p = (blockDefect 0 k).factorization p`; hence in EVERY
   collision `blockLcm n k = blockLcm m k` (`n < m`) with reduced coprime ratio
   `A * blockProd m k = B * blockProd n k`, `¬ p ∣ A ∧ ¬ p ∣ B`.
4. **Universal Per-Prime Gap Lock:** For EVERY prime `p` and EVERY collision `blockLcm n k = blockLcm m k`
   (`n < m`) with reduced coprime ratio `A * blockProd m k = B * blockProd n k`, if
   `p ^ (Nat.log p k) ∣ (m - n)`, then `¬ p ∣ A ∧ ¬ p ∣ B`.
5. **Exact Zone 4 Periods:** `defectPeriod 5 = 12`, `defectPeriod 6 = 20`, `defectPeriod 7 = 60`,
   `defectPeriod 8 = 105`, `defectPeriod 9 = 280`, `defectPeriod 10 = 504`! -/
theorem erdos677_exact_defect_period_and_prime_lock :
    (∀ {k : ℕ}, 1 ≤ k →
      0 < defectPeriod k ∧
      defectPeriod k ∣ blockLcm 0 k ∧
      (∀ n, blockDefect (n + defectPeriod k) k = blockDefect n k) ∧
      (∀ n m, n < m → defectPeriod k ∣ (m - n) → blockLcm n k ≠ blockLcm m k) ∧
      (∀ p, p.Prime → p ^ (Nat.log p k) ∣ k →
        ∀ n, (blockDefect n k).factorization p = (blockDefect 0 k).factorization p) ∧
      (∀ {n m A B : ℕ}, n < m → blockLcm n k = blockLcm m k →
        Nat.Coprime A B → A * blockProd m k = B * blockProd n k →
        ∀ p, p.Prime → (p ^ (Nat.log p k) ∣ k ∨ p ^ (Nat.log p k) ∣ (m - n)) →
          ¬ p ∣ A ∧ ¬ p ∣ B)) ∧
    defectPeriod 5 = 12 ∧ defectPeriod 6 = 20 ∧ defectPeriod 7 = 60 ∧
    defectPeriod 8 = 105 ∧ defectPeriod 9 = 280 ∧ defectPeriod 10 = 504 := by
  have hmain : ∀ {k : ℕ}, 1 ≤ k →
      0 < defectPeriod k ∧
      defectPeriod k ∣ blockLcm 0 k ∧
      (∀ n, blockDefect (n + defectPeriod k) k = blockDefect n k) ∧
      (∀ n m, n < m → defectPeriod k ∣ (m - n) → blockLcm n k ≠ blockLcm m k) ∧
      (∀ p, p.Prime → p ^ (Nat.log p k) ∣ k →
        ∀ n, (blockDefect n k).factorization p = (blockDefect 0 k).factorization p) ∧
      (∀ {n m A B : ℕ}, n < m → blockLcm n k = blockLcm m k →
        Nat.Coprime A B → A * blockProd m k = B * blockProd n k →
        ∀ p, p.Prime → (p ^ (Nat.log p k) ∣ k ∨ p ^ (Nat.log p k) ∣ (m - n)) →
          ¬ p ∣ A ∧ ¬ p ∣ B) := by
    intro k hk
    have hper : ∀ n, blockDefect (n + defectPeriod k) k = blockDefect n k := by
      intro n
      apply Nat.eq_of_factorization_eq (blockDefect_pos _ _).ne' (blockDefect_pos _ _).ne'
      intro p
      by_cases hp : p.Prime
      · by_cases hpk : p ≤ k
        · have hp_mem : p ∈ (Finset.Icc 1 k).filter Nat.Prime :=
            Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hp.one_lt.le, hpk⟩, hp⟩
          by_cases hdvd : p ^ (Nat.log p k) ∣ k
          · rw [blockDefect_factorization_const_of_pow_dvd hk hp hdvd (n + defectPeriod k),
              blockDefect_factorization_const_of_pow_dvd hk hp hdvd n]
          · have hpow_dvd_Q : p ^ (Nat.log p k) ∣ defectPeriod k := by
              unfold defectPeriod
              have hterm := Finset.dvd_prod_of_mem
                (fun q => if q ^ (Nat.log q k) ∣ k then 1 else q ^ (Nat.log q k)) hp_mem
              simpa [hdvd] using hterm
            exact blockDefect_factorization_periodic_of_pow_dvd hk hp hpow_dvd_Q n
        · -- `p > k`: both factorizations are `0` since `blockDefect _ k ∣ (k - 1)!`
          have hz : ∀ x, (blockDefect x k).factorization p = 0 := fun x => by
            apply Nat.factorization_eq_zero_of_not_dvd
            intro hpd
            have hfac : p ∣ (k - 1).factorial := dvd_trans hpd (blockDefect_dvd_factorial x hk)
            have hle := hp.dvd_factorial.mp hfac
            omega
          rw [hz, hz]
      · simp [Nat.factorization_eq_zero_of_not_prime _ hp]
    have hper_mul : ∀ t n, blockDefect (n + defectPeriod k * t) k = blockDefect n k := by
      intro t
      induction t with
      | zero => intro n; simp
      | succ t ih =>
        intro n
        rw [Nat.mul_succ, ← add_assoc, hper, ih]
    have hgap_excl : ∀ n m, n < m → defectPeriod k ∣ (m - n) → blockLcm n k ≠ blockLcm m k := by
      intro n m hnm hdvd heq
      rcases hdvd with ⟨t, ht⟩
      have hm_eq : m = n + defectPeriod k * t := by omega
      have hD_eq : blockDefect m k = blockDefect n k := by rw [hm_eq, hper_mul]
      have hP_eq : blockProd m k = blockProd n k := by
        rw [← blockLcm_mul_blockDefect m k, ← blockLcm_mul_blockDefect n k, heq, hD_eq]
      have hP_lt : blockProd n k < blockProd m k := blockProd_strictMono hk hnm
      omega
    have hlock : ∀ {n m A B : ℕ}, n < m → blockLcm n k = blockLcm m k →
        Nat.Coprime A B → A * blockProd m k = B * blockProd n k →
        ∀ p, p.Prime → (p ^ (Nat.log p k) ∣ k ∨ p ^ (Nat.log p k) ∣ (m - n)) →
          ¬ p ∣ A ∧ ¬ p ∣ B := by
      intro n m A B hnm heq hcop hAB p hp hcond
      have hD_vp : (blockDefect m k).factorization p = (blockDefect n k).factorization p := by
        rcases hcond with hk_dvd | hd_dvd
        · rw [blockDefect_factorization_const_of_pow_dvd hk hp hk_dvd m,
            blockDefect_factorization_const_of_pow_dvd hk hp hk_dvd n]
        · have hm_eq : m = n + (m - n) := by omega
          rw [hm_eq]
          exact blockDefect_factorization_periodic_of_pow_dvd hk hp hd_dvd n
      have hAD_eq : A * blockDefect m k = B * blockDefect n k := by
        have h1 : blockLcm n k * (A * blockDefect m k) = blockLcm n k * (B * blockDefect n k) := by
          calc
            blockLcm n k * (A * blockDefect m k)
                = A * (blockLcm m k * blockDefect m k) := by rw [heq]; ring
            _ = A * blockProd m k := by rw [blockLcm_mul_blockDefect]
            _ = B * blockProd n k := hAB
            _ = B * (blockLcm n k * blockDefect n k) := by rw [blockLcm_mul_blockDefect]
            _ = blockLcm n k * (B * blockDefect n k) := by ring
        exact Nat.eq_of_mul_eq_mul_left (blockLcm_pos n k) h1
      have hA_pos : A ≠ 0 := by
        intro h0; rw [h0, zero_mul] at hAB
        have hB0 : B = 0 := by
          rcases mul_eq_zero.mp hAB.symm with hB | hP
          · exact hB
          · exact absurd hP (blockProd_pos n k).ne'
        rw [h0, hB0] at hcop; norm_num at hcop
      have hB_pos : B ≠ 0 := by
        intro h0; rw [h0, zero_mul] at hAB
        rcases mul_eq_zero.mp hAB with hA | hP
        · exact hA_pos hA
        · exact absurd hP (blockProd_pos m k).ne'
      have hv_eq : A.factorization p = B.factorization p := by
        have h := congrArg (fun x => x.factorization p) hAD_eq
        rw [Nat.factorization_mul hA_pos (blockDefect_pos m k).ne',
          Nat.factorization_mul hB_pos (blockDefect_pos n k).ne',
          Finsupp.add_apply, Finsupp.add_apply, hD_vp] at h
        omega
      constructor
      · intro hpA
        have hpA1 : 1 ≤ A.factorization p := (hp.dvd_iff_one_le_factorization hA_pos).mp hpA
        have hpB : p ∣ B := (hp.dvd_iff_one_le_factorization hB_pos).mpr (by omega)
        have hpg := Nat.dvd_gcd hpA hpB
        rw [hcop.gcd_eq_one] at hpg
        exact hp.not_dvd_one hpg
      · intro hpB
        have hpB1 : 1 ≤ B.factorization p := (hp.dvd_iff_one_le_factorization hB_pos).mp hpB
        have hpA : p ∣ A := (hp.dvd_iff_one_le_factorization hA_pos).mpr (by omega)
        have hpg := Nat.dvd_gcd hpA hpB
        rw [hcop.gcd_eq_one] at hpg
        exact hp.not_dvd_one hpg
    exact ⟨defectPeriod_pos k, defectPeriod_dvd_blockLcm_zero hk, hper, hgap_excl,
      fun p hp hdvd n => blockDefect_factorization_const_of_pow_dvd hk hp hdvd n, hlock⟩
  exact ⟨hmain, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- **Theorem 18.2 (100% Pure-Mathlib Unconditional — Universal Upper- & Lower-Block Prime-Power
Ceiling, Prime-Power-Free Upper Block & Erdős–Selfridge Rough-Row Floor for ALL `k ≥ 1`)**:
For **EVERY `k ≥ 1`** and **EVERY** disjoint collision `blockLcm n k = blockLcm m k` (`n + k ≤ m`),
setting `d := m - n`:
1. **Universal Prime-Power Ceiling (ALL primes `p`, smooth AND rough):**
   For every prime `p`, every `e ≥ 1`, and every `x ∈ Finset.Icc (n + 1) (n + k) ∪ Finset.Icc (m + 1) (m + k)`:
   `p ^ e ∣ x → p ^ e ≤ min (n + k) (d + k - 1)`.
2. **Prime-Power-Free Upper Block:** For every `y ∈ Finset.Icc (m + 1) (m + k)`, `¬ IsPrimePow y`.
3. **Erdős–Selfridge Rough-Row Floor:** Whenever `(k - 1).factorial ≤ n` and `2 ≤ k`, the number
   of elements in `Finset.Icc (n + 1) (n + k)` carrying a nontrivial `> k`-rough factor (`1 < roughPart k x`)
   is at least `k - ((Finset.Icc 1 k).filter Nat.Prime).card` (and likewise for `Finset.Icc (m + 1) (m + k)`)! -/
theorem erdos677_upper_block_prime_power_ceiling_and_smooth_floor {n m k : ℕ} (hk : 1 ≤ k)
    (hdisj : n + k ≤ m) (heq : blockLcm n k = blockLcm m k) :
    let d := m - n;
    (∀ p e x, p.Prime → 1 ≤ e →
      x ∈ Finset.Icc (n + 1) (n + k) ∪ Finset.Icc (m + 1) (m + k) →
      p ^ e ∣ x → p ^ e ≤ min (n + k) (d + k - 1)) ∧
    (∀ y ∈ Finset.Icc (m + 1) (m + k), ¬ IsPrimePow y) ∧
    ((k - 1).factorial ≤ n → 2 ≤ k →
      k - ((Finset.Icc 1 k).filter Nat.Prime).card ≤
        ((Finset.Icc (n + 1) (n + k)).filter (fun x => 1 < roughPart k x)).card ∧
      k - ((Finset.Icc 1 k).filter Nat.Prime).card ≤
        ((Finset.Icc (m + 1) (m + k)).filter (fun x => 1 < roughPart k x)).card) := by
  set d := m - n
  have hceil : ∀ p e x, p.Prime → 1 ≤ e →
      x ∈ Finset.Icc (n + 1) (n + k) ∪ Finset.Icc (m + 1) (m + k) →
      p ^ e ∣ x → p ^ e ≤ min (n + k) (d + k - 1) := by
    intro p e x hp he hx hpe
    have hpe_M : p ^ e ∣ blockLcm n k := by
      rcases Finset.mem_union.mp hx with hxn | hxm
      · exact dvd_trans hpe (Finset.dvd_lcm hxn)
      · rw [heq]; exact dvd_trans hpe (Finset.dvd_lcm hxm)
    obtain ⟨a, ha_mem, ha_eq, _⟩ := exists_max_factorization_blockLcm (n := n) hk hp
    obtain ⟨b, hb_mem, hb_eq, _⟩ := exists_max_factorization_blockLcm (n := m) hk hp
    have ha_b := Finset.mem_Icc.mp ha_mem
    have hb_b := Finset.mem_Icc.mp hb_mem
    have he_le_M : e ≤ (blockLcm n k).factorization p :=
      (hp.pow_dvd_iff_le_factorization (blockLcm_pos n k).ne').mp hpe_M
    have hpe_a : p ^ e ∣ a := (hp.pow_dvd_iff_le_factorization (by omega)).mpr (by rw [← ha_eq]; exact he_le_M)
    have hpe_b : p ^ e ∣ b := (hp.pow_dvd_iff_le_factorization (by omega)).mpr (by rw [← hb_eq, ← heq]; exact he_le_M)
    have hle_nk : p ^ e ≤ n + k := le_trans (Nat.le_of_dvd (by omega) hpe_a) ha_b.2
    have hpe_sub : p ^ e ∣ b - a := Nat.dvd_sub hpe_b hpe_a
    have hle_gap : p ^ e ≤ d + k - 1 := by
      have h1 := Nat.le_of_dvd (by omega : 0 < b - a) hpe_sub
      omega
    exact le_min hle_nk hle_gap
  have hno_pp : ∀ y ∈ Finset.Icc (m + 1) (m + k), ¬ IsPrimePow y := by
    intro y hy hpp
    rw [isPrimePow_nat_iff] at hpp
    obtain ⟨p, e, hp, he, rfl⟩ := hpp
    have hy_b := Finset.mem_Icc.mp hy
    have hle := hceil p e (p ^ e) hp he (Finset.mem_union_right _ hy) (dvd_refl _)
    have hle_nk := le_trans hle (min_le_left _ _)
    omega
  -- Helper for Erdős–Selfridge rough-row floor on any block `[a + 1, a + k]` with `(k - 1)! ≤ a`
  have hrough_floor : ∀ a, (k - 1).factorial ≤ a → 2 ≤ k →
      k - ((Finset.Icc 1 k).filter Nat.Prime).card ≤
        ((Finset.Icc (a + 1) (a + k)).filter (fun x => 1 < roughPart k x)).card := by
    intro a ha _hk2
    obtain ⟨good, hgood_sub, hgood_card, hgood_dvd, hdef_dvd, _⟩ :=
      Path16.erdos677_smooth_part_defect_removal_pigeonhole a hk
    have hgood_img_sub : good.image (fun i => a + i) ⊆
        (Finset.Icc (a + 1) (a + k)).filter (fun x => 1 < roughPart k x) := by
      intro x hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      have hi_b := Finset.mem_Icc.mp (hgood_sub hi)
      refine Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, by omega⟩, ?_⟩
      have hdvd_i : smoothPart k (a + i) ∣ (k - 1).factorial :=
        dvd_trans (Finset.dvd_prod_of_mem (fun j => smoothPart k (a + j)) hi) (dvd_trans hgood_dvd hdef_dvd)
      have hsm_le : smoothPart k (a + i) ≤ (k - 1).factorial :=
        Nat.le_of_dvd (Nat.factorial_pos _) hdvd_i
      have hmul := smoothPart_mul_roughPart k (by omega : 0 < a + i)
      by_contra hle1
      have hr1 : roughPart k (a + i) = 1 := by
        have := roughPart_pos k (a + i); omega
      rw [hr1, mul_one] at hmul
      omega
    have hcard_img : (good.image (fun i => a + i)).card = good.card :=
      Finset.card_image_of_injective good (fun _ _ h => by omega)
    exact le_trans hgood_card (by rw [← hcard_img]; exact Finset.card_le_card hgood_img_sub)
  refine ⟨hceil, hno_pp, fun ha hk2 => ⟨hrough_floor n ha hk2, hrough_floor m (by omega) hk2⟩⟩

/-- **Theorem 18.3 (100% Pure-Mathlib Unconditional — Strict Monotonicity of Gap Ratios,
Single-Witness Infinite Gap Elimination & Pure-`ℕ` Ratio Squeezing for ALL `k ≥ 1`)**:
For **EVERY `k ≥ 1`, `d ≥ 1`, `1 ≤ A < B`**:
1. **Strict Monotonicity:** For all `n₁ < n₂`,
   `blockProd (n₂ + d) k * blockProd n₁ k < blockProd (n₁ + d) k * blockProd n₂ k`.
2. **Single-Witness Infinite Gap Elimination:** If there exists `n₀ : ℕ` with
   `(n₀ = 0 ∨ B * blockProd (n₀ - 1) k < A * blockProd (n₀ - 1 + d) k)` and
   `A * blockProd (n₀ + d) k < B * blockProd n₀ k`, then
   `∀ n : ℕ, A * blockProd (n + d) k ≠ B * blockProd n k`.
3. **Pure-`ℕ` Ratio Squeezing (`2 ≤ k`):** Whenever `A * blockProd (n + d) k = B * blockProd n k`,
   BOTH `A * (n + k + d) ^ k < B * (n + k) ^ k` AND `B * (n + 1) ^ k < A * (n + 1 + d) ^ k`! -/
theorem erdos677_monotone_gap_ratio_criterion_and_squeezing {k d A B : ℕ}
    (hk : 1 ≤ k) (hd : 1 ≤ d) :
    (∀ n₁ n₂, n₁ < n₂ →
      blockProd (n₂ + d) k * blockProd n₁ k < blockProd (n₁ + d) k * blockProd n₂ k) ∧
    ((∃ n₀ : ℕ, (n₀ = 0 ∨ B * blockProd (n₀ - 1) k < A * blockProd (n₀ - 1 + d) k) ∧
      A * blockProd (n₀ + d) k < B * blockProd n₀ k) →
      ∀ n : ℕ, A * blockProd (n + d) k ≠ B * blockProd n k) ∧
    (2 ≤ k → 1 ≤ A → ∀ n : ℕ, A * blockProd (n + d) k = B * blockProd n k →
      A * (n + k + d) ^ k < B * (n + k) ^ k ∧ B * (n + 1) ^ k < A * (n + 1 + d) ^ k) := by
  have hmono : ∀ n₁ n₂, n₁ < n₂ →
      blockProd (n₂ + d) k * blockProd n₁ k < blockProd (n₁ + d) k * blockProd n₂ k := by
    intro n₁ n₂ hlt
    rw [blockProd_eq_range, blockProd_eq_range, blockProd_eq_range, blockProd_eq_range,
      ← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]
    have h0_mem : 0 ∈ Finset.range k := Finset.mem_range.mpr (by omega)
    rw [← Finset.mul_prod_erase (Finset.range k) _ h0_mem,
      ← Finset.mul_prod_erase (Finset.range k) _ h0_mem]
    have h0_lt : (n₂ + d + 1 + 0) * (n₁ + 1 + 0) < (n₁ + d + 1 + 0) * (n₂ + 1 + 0) := by
      nlinarith
    have hrest_le : ∏ i ∈ (Finset.range k).erase 0, ((n₂ + d + 1 + i) * (n₁ + 1 + i)) ≤
        ∏ i ∈ (Finset.range k).erase 0, ((n₁ + d + 1 + i) * (n₂ + 1 + i)) := by
      refine Finset.prod_le_prod fun i _ => ?_
      nlinarith
    have hrest_pos : 0 < ∏ i ∈ (Finset.range k).erase 0, ((n₁ + d + 1 + i) * (n₂ + 1 + i)) :=
      Finset.prod_pos fun i _ => Nat.mul_pos (by omega) (by omega)
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hrest_le)
      (Nat.mul_lt_mul_of_pos_right h0_lt hrest_pos)
  have hwit : (∃ n₀ : ℕ, (n₀ = 0 ∨ B * blockProd (n₀ - 1) k < A * blockProd (n₀ - 1 + d) k) ∧
      A * blockProd (n₀ + d) k < B * blockProd n₀ k) →
      ∀ n : ℕ, A * blockProd (n + d) k ≠ B * blockProd n k := by
    rintro ⟨n₀, hprev, hcur⟩ n heq
    rcases lt_or_ge n n₀ with hlt | hge
    · rcases hprev with rfl | hprev_lt
      · omega
      · have hn_le : n ≤ n₀ - 1 := by omega
        rcases eq_or_lt_of_le hn_le with rfl | hlt'
        · omega
        · have hm := hmono n (n₀ - 1) hlt'
          have h1 : A * blockProd (n₀ - 1 + d) k * blockProd n k <
              A * blockProd (n + d) k * blockProd (n₀ - 1) k := by
            have hA_pos : 0 < A := by
              by_contra h0; have : A = 0 := by omega
              rw [this, zero_mul] at hprev_lt; omega
            have := Nat.mul_lt_mul_of_pos_left hm hA_pos
            simpa [mul_assoc] using this
          rw [heq] at h1
          have h2 : B * blockProd (n₀ - 1) k * blockProd n k <
              A * blockProd (n₀ - 1 + d) k * blockProd n k :=
            Nat.mul_lt_mul_of_pos_right hprev_lt (blockProd_pos n k)
          have h3 : B * blockProd n k * blockProd (n₀ - 1) k =
              B * blockProd (n₀ - 1) k * blockProd n k := by ring
          omega
    · rcases eq_or_lt_of_le hge with rfl | hgt
      · omega
      · have hm := hmono n₀ n hgt
        have hB_pos : 0 < B := by
          by_contra h0; have : B = 0 := by omega
          rw [this, zero_mul] at hcur; omega
        have h1 : B * blockProd (n + d) k * blockProd n₀ k <
            B * blockProd (n₀ + d) k * blockProd n k := by
          have := Nat.mul_lt_mul_of_pos_left hm hB_pos
          simpa [mul_assoc] using this
        have hA_pos : 0 < A := by
          by_contra h0; have : A = 0 := by omega
          rw [this, zero_mul] at heq
          have : 0 < B * blockProd n k := Nat.mul_pos hB_pos (blockProd_pos n k)
          omega
        have h2 : A * blockProd (n + d) k * blockProd n₀ k =
            B * blockProd n k * blockProd n₀ k := by rw [heq]
        have h3 : A * (blockProd (n + d) k * blockProd n₀ k) <
            A * (blockProd (n₀ + d) k * blockProd n k) :=
          Nat.mul_lt_mul_of_pos_left hm hA_pos
        have h4 : A * (blockProd (n₀ + d) k * blockProd n k) <
            B * (blockProd n₀ k * blockProd n k) := by
          have := Nat.mul_lt_mul_of_pos_right hcur (blockProd_pos n k)
          linarith
        have h5 : A * (blockProd (n + d) k * blockProd n₀ k) =
            B * (blockProd n₀ k * blockProd n k) := by
          calc
            A * (blockProd (n + d) k * blockProd n₀ k)
                = (A * blockProd (n + d) k) * blockProd n₀ k := by ring
            _ = (B * blockProd n k) * blockProd n₀ k := by rw [heq]
            _ = B * (blockProd n₀ k * blockProd n k) := by ring
        omega
  have hsqueeze : 2 ≤ k → 1 ≤ A → ∀ n : ℕ, A * blockProd (n + d) k = B * blockProd n k →
      A * (n + k + d) ^ k < B * (n + k) ^ k ∧ B * (n + 1) ^ k < A * (n + 1 + d) ^ k := by
    intro hk2 hA n heq
    constructor
    · -- `(n + k + d)^k * P(n, k) < P(n + d, k) * (n + k)^k`
      have hprod_lt : (n + k + d) ^ k * blockProd n k < blockProd (n + d) k * (n + k) ^ k := by
        rw [blockProd_eq_range, blockProd_eq_range]
        have h1 : (n + k + d) ^ k = ∏ _i ∈ Finset.range k, (n + k + d) := by simp
        have h2 : (n + k) ^ k = ∏ _i ∈ Finset.range k, (n + k) := by simp
        rw [h1, h2, ← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]
        have h0_mem : 0 ∈ Finset.range k := Finset.mem_range.mpr (by omega)
        rw [← Finset.mul_prod_erase (Finset.range k) _ h0_mem,
          ← Finset.mul_prod_erase (Finset.range k) _ h0_mem]
        have h0_lt : (n + k + d) * (n + 1 + 0) < (n + d + 1 + 0) * (n + k) := by nlinarith
        have hrest_le : ∏ i ∈ (Finset.range k).erase 0, ((n + k + d) * (n + 1 + i)) ≤
            ∏ i ∈ (Finset.range k).erase 0, ((n + d + 1 + i) * (n + k)) := by
          refine Finset.prod_le_prod fun i hi => ?_
          have hi_lt := Finset.mem_range.mp (Finset.mem_of_mem_erase hi)
          nlinarith
        have hrest_pos : 0 < ∏ i ∈ (Finset.range k).erase 0, ((n + d + 1 + i) * (n + k)) :=
          Finset.prod_pos fun i _ => Nat.mul_pos (by omega) (by omega)
        exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hrest_le)
          (Nat.mul_lt_mul_of_pos_right h0_lt hrest_pos)
      have hmul := Nat.mul_lt_mul_of_pos_left hprod_lt hA
      have hlhs : A * ((n + k + d) ^ k * blockProd n k) = (A * (n + k + d) ^ k) * blockProd n k := by ring
      have hrhs : A * (blockProd (n + d) k * (n + k) ^ k) = (B * (n + k) ^ k) * blockProd n k := by
        calc
          A * (blockProd (n + d) k * (n + k) ^ k)
              = (A * blockProd (n + d) k) * (n + k) ^ k := by ring
          _ = (B * blockProd n k) * (n + k) ^ k := by rw [heq]
          _ = (B * (n + k) ^ k) * blockProd n k := by ring
      rw [hlhs, hrhs] at hmul
      exact Nat.lt_of_mul_lt_mul_right hmul
    · -- `P(n + d, k) * (n + 1)^k < (n + 1 + d)^k * P(n, k)`
      have hprod_lt : blockProd (n + d) k * (n + 1) ^ k < (n + 1 + d) ^ k * blockProd n k := by
        rw [blockProd_eq_range, blockProd_eq_range]
        have h1 : (n + 1) ^ k = ∏ _i ∈ Finset.range k, (n + 1) := by simp
        have h2 : (n + 1 + d) ^ k = ∏ _i ∈ Finset.range k, (n + 1 + d) := by simp
        rw [h1, h2, ← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]
        have h1_mem : 1 ∈ Finset.range k := Finset.mem_range.mpr (by omega)
        rw [← Finset.mul_prod_erase (Finset.range k) _ h1_mem,
          ← Finset.mul_prod_erase (Finset.range k) _ h1_mem]
        have h1_lt : (n + d + 1 + 1) * (n + 1) < (n + 1 + d) * (n + 1 + 1) := by nlinarith
        have hrest_le : ∏ i ∈ (Finset.range k).erase 1, ((n + d + 1 + i) * (n + 1)) ≤
            ∏ i ∈ (Finset.range k).erase 1, ((n + 1 + d) * (n + 1 + i)) := by
          refine Finset.prod_le_prod fun i _ => ?_
          nlinarith
        have hrest_pos : 0 < ∏ i ∈ (Finset.range k).erase 1, ((n + 1 + d) * (n + 1 + i)) :=
          Finset.prod_pos fun i _ => Nat.mul_pos (by omega) (by omega)
        exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hrest_le)
          (Nat.mul_lt_mul_of_pos_right h1_lt hrest_pos)
      have hmul := Nat.mul_lt_mul_of_pos_left hprod_lt hA
      have hlhs : A * (blockProd (n + d) k * (n + 1) ^ k) = (B * (n + 1) ^ k) * blockProd n k := by
        calc
          A * (blockProd (n + d) k * (n + 1) ^ k)
              = (A * blockProd (n + d) k) * (n + 1) ^ k := by ring
          _ = (B * blockProd n k) * (n + 1) ^ k := by rw [heq]
          _ = (B * (n + 1) ^ k) * blockProd n k := by ring
      have hrhs : A * ((n + 1 + d) ^ k * blockProd n k) = (A * (n + 1 + d) ^ k) * blockProd n k := by ring
      rw [hlhs, hrhs] at hmul
      exact Nat.lt_of_mul_lt_mul_right hmul
  exact ⟨hmono, hwit, hsqueeze⟩

end PillarI_UniversalDefectPeriodAndPrimeCeiling

/-! ============================================================================
    PILLAR II: COMPLETE `k = 10` & `k = 12` SQUARE-COMPLETION RUNGE ENGINE,
    100% UNCONDITIONAL CLOSURE OF ALL FOUR REALIZED `k = 10` RUNGE RATIOS &
    ERDŐS–SELFRIDGE FOR `k = 10, 12` (ZERO `tow_6`, ZERO `set_option`)
    ============================================================================ -/

section PillarII_K10AndK12RungeClosure

/-- Fast 5-multiplication symmetric product formula for `blockProd x 10`. -/
def p10Fast (x : ℕ) : ℕ :=
  let t := (x + 1) * (x + 10)
  t * (t + 8) * (t + 14) * (t + 18) * (t + 20)

lemma p10Fast_eq_blockProd (x : ℕ) : p10Fast x = blockProd x 10 := by
  unfold p10Fast
  rw [blockProd_eq_range]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, one_mul]
  ring

private lemma factorial_dvd_blockProd (x k : ℕ) : k.factorial ∣ blockProd x k := by
  have hprod_fact : blockProd x k * x.factorial = (x + k).factorial := by
    induction k with
    | zero =>
      unfold blockProd
      simp
    | succ m ih =>
      unfold blockProd at ih ⊢
      have hadd : x + (m + 1) = (x + m) + 1 := by omega
      rw [hadd, Finset.prod_Icc_succ_top (by omega), Nat.factorial_succ, ← ih]
      ring
  have hchoose := Nat.choose_mul_factorial_mul_factorial (show k ≤ x + k by omega)
  rw [Nat.add_sub_cancel] at hchoose
  refine ⟨Nat.choose (x + k) k, ?_⟩
  apply Nat.eq_of_mul_eq_mul_right (Nat.factorial_pos x)
  calc
    blockProd x k * x.factorial = (x + k).factorial := hprod_fact
    _ = Nat.choose (x + k) k * k.factorial * x.factorial := hchoose.symm
    _ = k.factorial * Nat.choose (x + k) k * x.factorial := by ring

/-- Pure structurally-recursive binary-search integer square root (100% kernel-reducible by `decide`). -/
private def isqrtLoop (v : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, lo, _ => lo
  | fuel + 1, lo, hi =>
      let mid := (lo + hi) / 2
      if mid * mid ≤ v then isqrtLoop v fuel mid hi else isqrtLoop v fuel lo mid

private lemma dvd_sub_of_mod_eq {a b m : ℕ} (hle : b ≤ a) (h : a % m = b % m) : m ∣ a - b := by
  refine ⟨a / m - b / m, ?_⟩
  have ha := (Nat.div_add_mod a m).symm
  have hb := (Nat.div_add_mod b m).symm
  have hdiv : b / m ≤ a / m := Nat.div_le_div_right hle
  rw [Nat.mul_sub_left_distrib]
  omega

/-- Exact `ℤ`-polynomial quintic numerator `Q10Raw y = 8 y^5 - 660 y^3 + 7887 y`. -/
def k10QRaw (x : ℕ) : ℕ :=
  let y := 2 * x + 11
  8 * y ^ 5 + 7887 * y - 660 * y ^ 3

/-- Exact integer quotient `k10Q5 x = Q10Raw x / 5` (exact divisibility by Fermat's Little Theorem!). -/
def k10Q5 (x : ℕ) : ℕ := k10QRaw x / 5

/-- Exact positive quartic remainder `k10R25 x = 25960 y^4 - 218295 y^2 + 2286144` (`y = 2x + 11`). -/
def k10R25 (x : ℕ) : ℕ :=
  let y := 2 * x + 11
  25960 * y ^ 4 + 2286144 - 218295 * y ^ 2

private lemma k10_poly_ge_Q (y : ℕ) (hy : 11 ≤ y) : 660 * y ^ 3 ≤ 8 * y ^ 5 := by
  have h1 : 660 ≤ 8 * y ^ 2 := by nlinarith
  rw [show 8 * y ^ 5 = (8 * y ^ 2) * y ^ 3 by ring]
  exact Nat.mul_le_mul_right (y ^ 3) h1

private lemma k10_poly_gt_R (y : ℕ) (hy : 11 ≤ y) : 218295 * y ^ 2 < 25960 * y ^ 4 := by
  have h1 : 218295 < 25960 * y ^ 2 := by nlinarith
  rw [show 25960 * y ^ 4 = (25960 * y ^ 2) * y ^ 2 by ring]
  exact Nat.mul_lt_mul_of_pos_right h1 (pow_pos (by omega : 0 < y) 2)

private lemma k10QRaw_lower_7999 (y : ℕ) (hy : 8121 ≤ y) :
    7999 * y ^ 5 ≤ 1000 * (8 * y ^ 5 + 7887 * y - 660 * y ^ 3) := by
  have h2 : 660000 * y ^ 3 ≤ y ^ 5 := by
    have h : 660000 ≤ y ^ 2 := by nlinarith
    rw [show y ^ 5 = y ^ 2 * y ^ 3 by ring]
    exact Nat.mul_le_mul_right (y ^ 3) h
  rw [Nat.mul_sub_left_distrib]
  have hA : 1000 * (660 * y ^ 3) = 660000 * y ^ 3 := by ring
  have hB : 1000 * (8 * y ^ 5 + 7887 * y) = 8000 * y ^ 5 + 7887000 * y := by ring
  rw [hA, hB]
  omega

private lemma five_dvd_k10QRaw (x : ℕ) : 5 ∣ k10QRaw x := by
  unfold k10QRaw
  set y := 2 * x + 11
  have hy : 11 ≤ y := by omega
  have hge : 660 * y ^ 3 ≤ 8 * y ^ 5 + 7887 * y := le_trans (k10_poly_ge_Q y hy) (Nat.le_add_right _ _)
  have hflt : y ^ 5 % 5 = y % 5 := by
    have h := Nat.ModEq.pow 5 (Nat.mod_modEq y 5).symm
    have h5 : (y % 5) ^ 5 % 5 = y % 5 := by
      have hlt : y % 5 < 5 := Nat.mod_lt y (by decide)
      interval_cases (y % 5) <;> decide
    calc
      y ^ 5 % 5 = (y % 5) ^ 5 % 5 := h
      _ = y % 5 := h5
  have h1 : (8 * y ^ 5 + 7887 * y) % 5 = 0 := by
    rw [Nat.add_mod, Nat.mul_mod, hflt, Nat.mul_mod 7887]
    have hlt : y % 5 < 5 := Nat.mod_lt y (by decide)
    interval_cases (y % 5) <;> decide
  have h2 : (660 * y ^ 3) % 5 = 0 := by omega
  exact dvd_sub_of_mod_eq hge (by omega)

private lemma twentyfive_dvd_blockProd_ten (x : ℕ) : 25 ∣ blockProd x 10 :=
  dvd_trans (by decide : 25 ∣ (10 : ℕ).factorial) (factorial_dvd_blockProd x 10)

private lemma k10_exact_identity (x : ℕ) :
    65536 * (blockProd x 10 / 25) + k10R25 x = (k10Q5 x) ^ 2 := by
  have h5 := five_dvd_k10QRaw x
  have h25 := twentyfive_dvd_blockProd_ten x
  have hmul5 : 5 * k10Q5 x = k10QRaw x := Nat.mul_div_cancel' h5
  have hmul25 : 25 * (blockProd x 10 / 25) = blockProd x 10 := Nat.mul_div_cancel' h25
  suffices h25eq : 25 * (65536 * (blockProd x 10 / 25) + k10R25 x) = 25 * (k10Q5 x) ^ 2 by
    exact Nat.eq_of_mul_eq_mul_left (by decide : 0 < 25) h25eq
  have hsq : 25 * (k10Q5 x) ^ 2 = (k10QRaw x) ^ 2 := by
    rw [← hmul5]; ring
  rw [hsq, mul_add, show 25 * (65536 * (blockProd x 10 / 25)) = 65536 * (25 * (blockProd x 10 / 25)) by ring,
    hmul25, ← p10Fast_eq_blockProd]
  unfold p10Fast k10R25 k10QRaw
  set y := 2 * x + 11
  have hy : 11 ≤ y := by omega
  have hge1 : 218295 * y ^ 2 ≤ 25960 * y ^ 4 + 2286144 := le_trans (k10_poly_gt_R y hy).le (Nat.le_add_right _ _)
  have hge2 : 660 * y ^ 3 ≤ 8 * y ^ 5 + 7887 * y := le_trans (k10_poly_ge_Q y hy) (Nat.le_add_right _ _)
  zify [hge1, hge2]
  dsimp only [y]
  push_cast
  ring

private lemma k10R25_pos_and_bounds (x : ℕ) :
    0 < k10R25 x ∧ k10R25 x < 25960 * (2 * x + 11) ^ 4 := by
  unfold k10R25
  dsimp only
  generalize hy_def : 2 * x + 11 = y
  have hy : 11 ≤ y := by omega
  have h1 : 218295 * y ^ 2 < 25960 * y ^ 4 := k10_poly_gt_R y hy
  have h2 : 2286144 < 218295 * y ^ 2 := by nlinarith
  exact ⟨by omega, by omega⟩

private lemma k10R25_strictMono {n m : ℕ} (hnm : n < m) : k10R25 n < k10R25 m := by
  unfold k10R25
  dsimp only
  generalize hyn_def : 2 * n + 11 = yn
  generalize hym_def : 2 * m + 11 = ym
  have hyn : 11 ≤ yn := by omega
  have hym : 11 ≤ ym := by omega
  have hlt : yn < ym := by omega
  have hge_n : 218295 * yn ^ 2 ≤ 25960 * yn ^ 4 + 2286144 := le_trans (k10_poly_gt_R yn hyn).le (Nat.le_add_right _ _)
  have hge_m : 218295 * ym ^ 2 ≤ 25960 * ym ^ 4 + 2286144 := le_trans (k10_poly_gt_R ym hym).le (Nat.le_add_right _ _)
  zify [hge_n, hge_m]
  have hdiff :
      (25960 * (ym : ℤ) ^ 4 + 2286144 - 218295 * (ym : ℤ) ^ 2) -
      (25960 * (yn : ℤ) ^ 4 + 2286144 - 218295 * (yn : ℤ) ^ 2) =
      ((ym : ℤ) ^ 2 - (yn : ℤ) ^ 2) * (25960 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 218295) := by ring
  have hyn_z : (11 : ℤ) ≤ yn := by exact_mod_cast hyn
  have hlt_z : (yn : ℤ) < ym := by exact_mod_cast hlt
  have hsq_lt : (yn : ℤ) ^ 2 < (ym : ℤ) ^ 2 := by nlinarith
  have hpos2 : 0 < 25960 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 218295 := by nlinarith
  have hprod_pos : 0 < ((ym : ℤ) ^ 2 - (yn : ℤ) ^ 2) * (25960 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 218295) :=
    mul_pos (by linarith) hpos2
  linarith

/-- Key pure-algebraic `t³`-split monotonicity lemma for `k = 10`:
for ALL `0 ≤ n < m`, `k10R25 m * (k10Q5 n) ^ 2 < k10R25 n * (k10Q5 m) ^ 2`! -/
private lemma k10_R_div_Q_sq_strictAnti {n m : ℕ} (hnm : n < m) :
    k10R25 m * (k10Q5 n) ^ 2 < k10R25 n * (k10Q5 m) ^ 2 := by
  suffices hraw : k10R25 m * (k10QRaw n) ^ 2 < k10R25 n * (k10QRaw m) ^ 2 by
    have hn5 : 5 * k10Q5 n = k10QRaw n := Nat.mul_div_cancel' (five_dvd_k10QRaw n)
    have hm5 : 5 * k10Q5 m = k10QRaw m := Nat.mul_div_cancel' (five_dvd_k10QRaw m)
    have h25 : 25 * (k10R25 m * (k10Q5 n) ^ 2) < 25 * (k10R25 n * (k10Q5 m) ^ 2) := by
      have h1 : 25 * (k10R25 m * (k10Q5 n) ^ 2) = k10R25 m * (5 * k10Q5 n) ^ 2 := by ring
      have h2 : 25 * (k10R25 n * (k10Q5 m) ^ 2) = k10R25 n * (5 * k10Q5 m) ^ 2 := by ring
      rw [h1, h2, hn5, hm5]; exact hraw
    exact Nat.lt_of_mul_lt_mul_left h25
  have hRm_pos : (0 : ℤ) < (k10R25 m : ℤ) := by exact_mod_cast (k10R25_pos_and_bounds m).1
  have hRn_z : ∀ x, (k10R25 x : ℤ) =
      25960 * ((2 * x + 11 : ℕ) : ℤ) ^ 4 - 218295 * ((2 * x + 11 : ℕ) : ℤ) ^ 2 + 2286144 := by
    intro x; unfold k10R25; dsimp only
    generalize hy_def : 2 * x + 11 = y
    have hge : 218295 * y ^ 2 ≤ 25960 * y ^ 4 + 2286144 :=
      le_trans (k10_poly_gt_R y (by omega)).le (Nat.le_add_right _ _)
    zify [hge]; ring
  have hQn_z : ∀ x, ((k10QRaw x : ℤ)) ^ 2 =
      ((2 * x + 11 : ℕ) : ℤ) ^ 2 *
        (8 * (((2 * x + 11 : ℕ) : ℤ) ^ 2) ^ 2 - 660 * ((2 * x + 11 : ℕ) : ℤ) ^ 2 + 7887) ^ 2 := by
    intro x; unfold k10QRaw; dsimp only
    generalize hy_def : 2 * x + 11 = y
    have hge : 660 * y ^ 3 ≤ 8 * y ^ 5 + 7887 * y :=
      le_trans (k10_poly_ge_Q y (by omega)) (Nat.le_add_right _ _)
    zify [hge]; ring
  set t : ℤ := ((2 * n + 11 : ℕ) : ℤ) ^ 2
  set s : ℤ := ((2 * m + 11 : ℕ) : ℤ) ^ 2
  have hyn_z : (11 : ℤ) ≤ ((2 * n + 11 : ℕ) : ℤ) := by exact_mod_cast (show 11 ≤ 2 * n + 11 by omega)
  have hlt_z : ((2 * n + 11 : ℕ) : ℤ) < ((2 * m + 11 : ℕ) : ℤ) := by
    exact_mod_cast (show 2 * n + 11 < 2 * m + 11 by omega)
  have ht : 121 ≤ t := by dsimp only [t]; nlinarith
  have hts : t < s := by dsimp only [t, s]; nlinarith
  have hRn_eq : (k10R25 n : ℤ) = 25960 * t ^ 2 - 218295 * t + 2286144 := by
    rw [hRn_z n]; dsimp only [t]; ring
  have hRm_eq : (k10R25 m : ℤ) = 25960 * s ^ 2 - 218295 * s + 2286144 := by
    rw [hRn_z m]; dsimp only [s]; ring
  have hQn_eq : ((k10QRaw n : ℤ)) ^ 2 = t * (8 * t ^ 2 - 660 * t + 7887) ^ 2 := hQn_z n
  have hQm_eq : ((k10QRaw m : ℤ)) ^ 2 = s * (8 * s ^ 2 - 660 * s + 7887) ^ 2 := hQn_z m
  have hpart1 : (k10R25 m : ℤ) * t ^ 3 < (k10R25 n : ℤ) * s ^ 3 := by
    rw [hRn_eq, hRm_eq]
    have hid : (25960 * t ^ 2 - 218295 * t + 2286144) * s ^ 3 -
        (25960 * s ^ 2 - 218295 * s + 2286144) * t ^ 3 =
        (s - t) * (s * t * (25960 * s * t - 218295 * (s + t)) +
          2286144 * (s ^ 2 + s * t + t ^ 2)) := by ring
    have hinner : 0 < 25960 * s * t - 218295 * (s + t) := by nlinarith
    have hst_pos : 0 < s * t := by nlinarith
    have hpos_a : 0 < s * t * (25960 * s * t - 218295 * (s + t)) := mul_pos hst_pos hinner
    have hpos_b : 0 < 2286144 * (s ^ 2 + s * t + t ^ 2) := by nlinarith
    have hpos_c : 0 < (s - t) * (s * t * (25960 * s * t - 218295 * (s + t)) +
        2286144 * (s ^ 2 + s * t + t ^ 2)) := mul_pos (by linarith) (by linarith)
    linarith
  have hpart2 : ((k10QRaw n : ℤ)) ^ 2 * s ^ 3 < ((k10QRaw m : ℤ)) ^ 2 * t ^ 3 := by
    rw [hQn_eq, hQm_eq]
    have hfn_pos : 0 < 8 * t ^ 2 - 660 * t + 7887 := by nlinarith
    have hlin : (8 * t ^ 2 - 660 * t + 7887) * s < (8 * s ^ 2 - 660 * s + 7887) * t := by
      have hid : (8 * s ^ 2 - 660 * s + 7887) * t - (8 * t ^ 2 - 660 * t + 7887) * s =
          (s - t) * (8 * s * t - 7887) := by ring
      have hst : 0 < 8 * s * t - 7887 := by nlinarith
      have hpos := mul_pos (by linarith : 0 < s - t) hst
      linarith
    have hlhs_pos : 0 < (8 * t ^ 2 - 660 * t + 7887) * s := mul_pos hfn_pos (by linarith)
    have hsq : ((8 * t ^ 2 - 660 * t + 7887) * s) ^ 2 < ((8 * s ^ 2 - 660 * s + 7887) * t) ^ 2 := by
      simpa [sq] using mul_lt_mul'' hlin hlin hlhs_pos.le hlhs_pos.le
    have hst_pos : 0 < s * t := mul_pos (by linarith) (by linarith)
    have hmul := mul_lt_mul_of_pos_left hsq hst_pos
    have hL : s * t * ((8 * t ^ 2 - 660 * t + 7887) * s) ^ 2 =
        t * (8 * t ^ 2 - 660 * t + 7887) ^ 2 * s ^ 3 := by ring
    have hR : s * t * ((8 * s ^ 2 - 660 * s + 7887) * t) ^ 2 =
        s * (8 * s ^ 2 - 660 * s + 7887) ^ 2 * t ^ 3 := by ring
    linarith
  have hQn_pos : (0 : ℤ) < ((k10QRaw n : ℤ)) ^ 2 := by
    rw [hQn_eq]; exact mul_pos (by linarith) (sq_pos_of_pos (by nlinarith))
  have ht3_pos : (0 : ℤ) < t ^ 3 := pow_pos (by linarith) 3
  have hs3_pos : (0 : ℤ) < s ^ 3 := pow_pos (by linarith) 3
  have hprod : ((k10R25 m : ℤ) * ((k10QRaw n : ℤ)) ^ 2) * (s ^ 3 * t ^ 3) <
      ((k10R25 n : ℤ) * ((k10QRaw m : ℤ)) ^ 2) * (s ^ 3 * t ^ 3) := by
    have h1 := mul_lt_mul'' hpart1 hpart2 (mul_pos hRm_pos ht3_pos).le (mul_pos hQn_pos hs3_pos).le
    have hL : (k10R25 m : ℤ) * t ^ 3 * (((k10QRaw n : ℤ)) ^ 2 * s ^ 3) =
        ((k10R25 m : ℤ) * ((k10QRaw n : ℤ)) ^ 2) * (s ^ 3 * t ^ 3) := by ring
    have hR : (k10R25 n : ℤ) * s ^ 3 * (((k10QRaw m : ℤ)) ^ 2 * t ^ 3) =
        ((k10R25 n : ℤ) * ((k10QRaw m : ℤ)) ^ 2) * (s ^ 3 * t ^ 3) := by ring
    linarith
  have hst3 : (0 : ℤ) < s ^ 3 * t ^ 3 := mul_pos hs3_pos ht3_pos
  have hfinal : (k10R25 m : ℤ) * ((k10QRaw n : ℤ)) ^ 2 < (k10R25 n : ℤ) * ((k10QRaw m : ℤ)) ^ 2 :=
    lt_of_mul_lt_mul_right hprod hst3.le
  exact_mod_cast hfinal

/-- Pure kernel-reducible non-square witness for `blockProd x 10` (`x ≤ 4095`). -/
private def checkK10NotSq (x : ℕ) : Bool :=
  let v := 65536 * (p10Fast x / 25)
  let s := isqrtLoop v 70 0 (k10Q5 x)
  decide (s * s < v) && decide (v < (s + 1) * (s + 1))

private lemma k10_notSq_c0 : checkTree checkK10NotSq 10 0 = true := by decide
private lemma k10_notSq_c1 : checkTree checkK10NotSq 10 1024 = true := by decide
private lemma k10_notSq_c2 : checkTree checkK10NotSq 10 2048 = true := by decide
private lemma k10_notSq_c3 : checkTree checkK10NotSq 10 3072 = true := by decide

/-- **Theorem 18.4 (100% Pure-Mathlib Unconditional — Exact `k = 10` Quintic Square-Completion
Identity & Erdős–Selfridge Non-Squareness for `k = 10`)**:
1. For **EVERY `x : ℕ`**: `65536 * (blockProd x 10 / 25) + k10R25 x = (k10Q5 x) ^ 2` with
   `25 ∣ blockProd x 10` and `0 < k10R25 x < 25960 * (2 * x + 11) ^ 4`.
2. **Erdős–Selfridge for `k = 10`:** For **EVERY `x y : ℕ`**, `blockProd x 10 ≠ y ^ 2`! -/
theorem erdos677_k10_exact_square_completion_and_not_square :
    (∀ x : ℕ, 25 ∣ blockProd x 10 ∧
      65536 * (blockProd x 10 / 25) + k10R25 x = (k10Q5 x) ^ 2 ∧
      0 < k10R25 x ∧ k10R25 x < 25960 * (2 * x + 11) ^ 4) ∧
    (∀ x y : ℕ, blockProd x 10 ≠ y ^ 2) := by
  refine ⟨fun x => ⟨twentyfive_dvd_blockProd_ten x, k10_exact_identity x,
    (k10R25_pos_and_bounds x).1, (k10R25_pos_and_bounds x).2⟩, ?_⟩
  intro x y hsq
  by_cases hx : x < 4096
  · have hchk : checkK10NotSq x = true := by
      have hq : x / 1024 < 4 := by omega
      set q := x / 1024 with hq_def
      interval_cases q
      · exact checkTree_sound _ 10 0 k10_notSq_c0 x (by omega) (by omega)
      · exact checkTree_sound _ 10 1024 k10_notSq_c1 x (by omega) (by omega)
      · exact checkTree_sound _ 10 2048 k10_notSq_c2 x (by omega) (by omega)
      · exact checkTree_sound _ 10 3072 k10_notSq_c3 x (by omega) (by omega)
    unfold checkK10NotSq at hchk
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hchk
    have h5y : 5 ∣ y := by
      have h5sq : 5 ∣ y ^ 2 := dvd_trans (by decide : 5 ∣ 25) (hsq ▸ twentyfive_dvd_blockProd_ten x)
      exact (Nat.prime_five).dvd_of_dvd_pow h5sq
    rcases h5y with ⟨w, rfl⟩
    have hv_eq : 65536 * (p10Fast x / 25) = (256 * w) ^ 2 := by
      rw [p10Fast_eq_blockProd, hsq, show (5 * w) ^ 2 = 25 * w ^ 2 by ring,
        Nat.mul_div_cancel_left _ (by decide : 0 < 25)]
      ring
    rw [hv_eq] at hchk
    set s := isqrtLoop ((256 * w) ^ 2) 70 0 (k10Q5 x)
    have h1 : s < 256 * w := by nlinarith [hchk.1]
    have h2 : 256 * w < s + 1 := by nlinarith [hchk.2]
    omega
  · -- `x ≥ 4096`: `2 * k10Q5 x - 1 > k10R25 x` contradicts `(k10Q5 x)^2 - (256 * w)^2 = k10R25 x`!
    have h5y : 5 ∣ y :=
      (Nat.prime_five).dvd_of_dvd_pow (dvd_trans (by decide : 5 ∣ 25) (hsq ▸ twentyfive_dvd_blockProd_ten x))
    rcases h5y with ⟨w, rfl⟩
    have hid := k10_exact_identity x
    have hv : 65536 * (blockProd x 10 / 25) = (256 * w) ^ 2 := by
      rw [hsq, show (5 * w) ^ 2 = 25 * w ^ 2 by ring,
        Nat.mul_div_cancel_left _ (by decide : 0 < 25)]
      ring
    rw [hv] at hid
    have hR_pos := (k10R25_pos_and_bounds x).1
    have hR_lt := (k10R25_pos_and_bounds x).2
    have hlt : 256 * w < k10Q5 x := by nlinarith
    have hgap : 2 * k10Q5 x - 1 ≤ k10R25 x := by
      have hsq_le : (256 * w + 1) ^ 2 ≤ (k10Q5 x) ^ 2 := Nat.pow_le_pow_left hlt 2
      have hpos : 1 ≤ 2 * k10Q5 x := by omega
      zify [hpos] at hsq_le hid ⊢
      nlinarith
    have h5Q : 5 * k10Q5 x = 8 * (2 * x + 11) ^ 5 + 7887 * (2 * x + 11) - 660 * (2 * x + 11) ^ 3 :=
      Nat.mul_div_cancel' (five_dvd_k10QRaw x)
    have hQ_lb : 7999 * (2 * x + 11) ^ 5 ≤ 5000 * k10Q5 x := by
      have h1 : 5000 * k10Q5 x = 1000 * (5 * k10Q5 x) := by ring
      rw [h1, h5Q]
      exact k10QRaw_lower_7999 (2 * x + 11) (by omega)
    generalize hyn_def : 2 * x + 11 = yn at hR_lt hQ_lb
    have hyn : 8203 ≤ yn := by omega
    have hyn4 : 1 ≤ yn ^ 4 := Nat.one_le_pow 4 yn (by omega)
    have hstep1 : 5000 * k10R25 x < 129800000 * yn ^ 4 := by
      have := Nat.mul_lt_mul_of_pos_left hR_lt (by decide : 0 < 5000)
      linarith
    have hstep2 : 129800000 * yn ^ 4 + 5000 < 2 * (7999 * yn ^ 5) := by
      have hlin : 129805000 < 15998 * yn := by omega
      have hmul := Nat.mul_lt_mul_of_pos_right hlin (show 0 < yn ^ 4 by omega)
      have hL : 129800000 * yn ^ 4 + 5000 ≤ 129805000 * yn ^ 4 := by nlinarith
      have hR : 15998 * yn * yn ^ 4 = 2 * (7999 * yn ^ 5) := by ring
      linarith
    have hstep3 : 5000 * (2 * k10Q5 x - 1) + 5000 = 2 * (5000 * k10Q5 x) := by
      have : 1 ≤ 2 * k10Q5 x := by omega
      zify [this]; ring
    have hstep4 : 5000 * k10R25 x < 5000 * (2 * k10Q5 x - 1) := by linarith
    have hstep5 : 5000 * (2 * k10Q5 x - 1) ≤ 5000 * k10R25 x := Nat.mul_le_mul_left 5000 hgap
    linarith

private lemma k10_runge_gap_core {q p g A B Qn Rn Rm yn : ℕ}
    (hq : 1 ≤ q) (hqp : q < p) (_hg : 1 ≤ g) (hg_le : g ≤ p - q)
    (hB_def : B = p * Qn) (hAgB : A + g ≤ B)
    (hB2_sub : B ^ 2 - A ^ 2 = p ^ 2 * Rn - q ^ 2 * Rm)
    (hR_mono : Rn < Rm) (hR_lt : Rn < 25960 * yn ^ 4)
    (hQ_lb : 8120 < yn → 7999 * yn ^ 5 ≤ 5000 * Qn) :
    g * p * yn < 8120 * (p ^ 2 - q ^ 2) := by
  by_contra hge
  push Not at hge
  have hp2_sub : p ^ 2 - q ^ 2 = (p - q) * (p + q) := by
    zify [le_of_lt hqp, show q ^ 2 ≤ p ^ 2 by nlinarith]; ring
  have hpq_pos : 0 < p ^ 2 - q ^ 2 := by rw [hp2_sub]; exact Nat.mul_pos (by omega) (by omega)
  have hgp_lt : g * p < p ^ 2 - q ^ 2 := by
    rw [hp2_sub]
    calc
      g * p ≤ (p - q) * p := Nat.mul_le_mul_right p hg_le
      _ < (p - q) * (p + q) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  have hyn_ge : 8120 < yn := by
    by_contra hle
    push Not at hle
    have h1 : g * p * yn ≤ g * p * 8120 := Nat.mul_le_mul_left (g * p) hle
    have h2 : g * p * 8120 < (p ^ 2 - q ^ 2) * 8120 := Nat.mul_lt_mul_of_pos_right hgp_lt (by decide)
    have h3 : g * p * yn < 8120 * (p ^ 2 - q ^ 2) := by rw [mul_comm 8120]; exact lt_of_le_of_lt h1 h2
    exact absurd h3 (not_lt.mpr hge)
  have hQ_lb' : 7999 * yn ^ 5 ≤ 5000 * Qn := hQ_lb hyn_ge
  have hrhs_lt : B ^ 2 - A ^ 2 < (p ^ 2 - q ^ 2) * (25960 * yn ^ 4) := by
    rw [hB2_sub]
    have h1 : p ^ 2 * Rn - q ^ 2 * Rm ≤ (p ^ 2 - q ^ 2) * Rn := by
      have hqR : q ^ 2 * Rn ≤ q ^ 2 * Rm := Nat.mul_le_mul_left _ hR_mono.le
      rw [Nat.sub_mul]
      exact Nat.sub_le_sub_left hqR _
    exact lt_of_le_of_lt h1 (Nat.mul_lt_mul_of_pos_left hR_lt hpq_pos)
  have hlhs_ge : g * (2 * B - g) ≤ B ^ 2 - A ^ 2 := by
    have h1 : A ≤ B - g := Nat.le_sub_of_add_le hAgB
    have h2 : A ^ 2 ≤ (B - g) ^ 2 := Nat.pow_le_pow_left h1 2
    have hgB : g ≤ B := by omega
    have hg2B : g ≤ 2 * B := by omega
    have h3 : (B - g) ^ 2 + g * (2 * B - g) = B ^ 2 := by zify [hgB, hg2B]; ring
    exact Nat.le_sub_of_add_le (by linarith only [h2, h3])
  have hcomb : g * (2 * B - g) < (p ^ 2 - q ^ 2) * (25960 * yn ^ 4) := lt_of_le_of_lt hlhs_ge hrhs_lt
  have hB_ge : g ≤ 2 * B := by omega
  have hstep1 : 2 * (g * p) * (7999 * yn ^ 5) ≤ 5000 * (g * (2 * B - g)) + 5000 * g ^ 2 := by
    have h1 : 5000 * (g * (2 * B - g)) + 5000 * g ^ 2 = 2 * g * p * (5000 * Qn) := by
      zify [hB_ge]; rw [hB_def]; push_cast; ring
    rw [h1]
    have h2 := Nat.mul_le_mul_left (2 * g * p) hQ_lb'
    simpa [mul_assoc] using h2
  have hstep2 : 129903760 * (p ^ 2 - q ^ 2) * yn ^ 4 ≤ 2 * (g * p) * (7999 * yn ^ 5) := by
    have h1 : 129903760 * (p ^ 2 - q ^ 2) * yn ^ 4 = 15998 * (8120 * (p ^ 2 - q ^ 2)) * yn ^ 4 := by ring
    have h2 : 2 * (g * p) * (7999 * yn ^ 5) = 15998 * (g * p * yn) * yn ^ 4 := by ring
    rw [h1, h2]
    exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hge)
  have hg2_lt : 5000 * g ^ 2 < 103760 * (p ^ 2 - q ^ 2) * yn ^ 4 := by
    have hgp2 : g ^ 2 ≤ p ^ 2 - q ^ 2 := by
      rw [hp2_sub, sq]
      exact Nat.mul_le_mul hg_le (by omega)
    have hyn4 : 1 ≤ yn ^ 4 := Nat.one_le_pow 4 yn (by omega)
    have h1 : 5000 * g ^ 2 ≤ 5000 * (p ^ 2 - q ^ 2) := Nat.mul_le_mul_left 5000 hgp2
    have h2 : 5000 * (p ^ 2 - q ^ 2) < 103760 * (p ^ 2 - q ^ 2) :=
      Nat.mul_lt_mul_of_pos_right (by decide) hpq_pos
    have h3 : 103760 * (p ^ 2 - q ^ 2) ≤ 103760 * (p ^ 2 - q ^ 2) * yn ^ 4 :=
      Nat.le_mul_of_pos_right _ hyn4
    exact lt_of_le_of_lt h1 (lt_of_lt_of_le h2 h3)
  have h5000_rhs : 5000 * ((p ^ 2 - q ^ 2) * (25960 * yn ^ 4)) =
      129800000 * (p ^ 2 - q ^ 2) * yn ^ 4 := by ring
  have h5000_comb := Nat.mul_lt_mul_of_pos_left hcomb (by decide : 0 < 5000)
  rw [h5000_rhs] at h5000_comb
  linarith only [hstep1, hstep2, hg2_lt, h5000_comb]

private lemma k10Q5_odd (x : ℕ) : k10Q5 x % 2 = 1 := by
  have h5 : 5 * k10Q5 x = k10QRaw x := Nat.mul_div_cancel' (five_dvd_k10QRaw x)
  unfold k10QRaw at h5; dsimp only at h5
  set y := 2 * x + 11
  have hge : 660 * y ^ 3 ≤ 8 * y ^ 5 + 7887 * y :=
    le_trans (k10_poly_ge_Q y (by omega)) (Nat.le_add_right _ _)
  have hsub : (8 * y ^ 5 + 7887 * y - 660 * y ^ 3) + 660 * y ^ 3 = 8 * y ^ 5 + 7887 * y :=
    Nat.sub_add_cancel hge
  have h1 : (8 * y ^ 5 + 7887 * y) % 2 = 1 := by omega
  have h2 : (660 * y ^ 3) % 2 = 0 := by omega
  omega

/-- **Theorem 18.5 (100% Pure-Mathlib Unconditional — Uniform Linear-in-`p` Explicit Runge
Bound for ALL `k = 10` Square-Ratio Equations, ZERO `tow_6`, ZERO Baker)**:
For **EVERY** `1 ≤ q < p` and **EVERY** `n < m` solving `q ^ 2 * blockProd m 10 = p ^ 2 * blockProd n 10`:
1. `q * k10Q5 m < p * k10Q5 n` (proved universally for ALL `0 ≤ n < m` and `1 ≤ q < p` via our
   pure-algebraic `t³`-split monotonicity lemma!),
2. **Uniform Linear-in-`p` Bound:** `p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2)`,
3. **Sharper Parity-Factor Bound:** If `2 ∣ p - q`, then `2 * p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2)`! -/
theorem erdos677_k10_square_ratio_explicit_bound {q p n m : ℕ} (hq : 1 ≤ q) (hqp : q < p)
    (hnm : n < m) (heq : q ^ 2 * blockProd m 10 = p ^ 2 * blockProd n 10) :
    q * k10Q5 m < p * k10Q5 n ∧
    p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2) ∧
    (2 ∣ p - q → 2 * p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2)) := by
  have hId_n := k10_exact_identity n
  have hId_m := k10_exact_identity m
  have h25_n := Nat.mul_div_cancel' (twentyfive_dvd_blockProd_ten n)
  have h25_m := Nat.mul_div_cancel' (twentyfive_dvd_blockProd_ten m)
  have hdiv_eq : q ^ 2 * (blockProd m 10 / 25) = p ^ 2 * (blockProd n 10 / 25) := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < 25)
    calc
      25 * (q ^ 2 * (blockProd m 10 / 25)) = q ^ 2 * (25 * (blockProd m 10 / 25)) := by ring
      _ = q ^ 2 * blockProd m 10 := by rw [h25_m]
      _ = p ^ 2 * blockProd n 10 := heq
      _ = p ^ 2 * (25 * (blockProd n 10 / 25)) := by rw [h25_n]
      _ = 25 * (p ^ 2 * (blockProd n 10 / 25)) := by ring
  set A := q * k10Q5 m with hA_def
  set B := p * k10Q5 n with hB_def
  have hA2_eq : A ^ 2 = q ^ 2 * (65536 * (blockProd m 10 / 25)) + q ^ 2 * k10R25 m := by
    dsimp only [A]; rw [mul_pow, ← hId_m, mul_add]
  have hB2_eq : B ^ 2 = p ^ 2 * (65536 * (blockProd n 10 / 25)) + p ^ 2 * k10R25 n := by
    dsimp only [B]; rw [mul_pow, ← hId_n, mul_add]
  have hmain_eq : q ^ 2 * (65536 * (blockProd m 10 / 25)) = p ^ 2 * (65536 * (blockProd n 10 / 25)) := by
    calc
      q ^ 2 * (65536 * (blockProd m 10 / 25)) = 65536 * (q ^ 2 * (blockProd m 10 / 25)) := by ring
      _ = 65536 * (p ^ 2 * (blockProd n 10 / 25)) := by rw [hdiv_eq]
      _ = p ^ 2 * (65536 * (blockProd n 10 / 25)) := by ring
  have hAB_lt : A < B := by
    have hanti := k10_R_div_Q_sq_strictAnti hnm
    have hdiv_pos_n : 0 < blockProd n 10 / 25 :=
      Nat.div_pos (Nat.le_of_dvd (blockProd_pos n 10) (twentyfive_dvd_blockProd_ten n)) (by decide)
    have hdiv_pos_m : 0 < blockProd m 10 / 25 :=
      Nat.div_pos (Nat.le_of_dvd (blockProd_pos m 10) (twentyfive_dvd_blockProd_ten m)) (by decide)
    have hQpos_n : 0 < k10Q5 n := by
      by_contra h0; have hz : k10Q5 n = 0 := by omega
      rw [hz] at hId_n; omega
    have hQpos_m : 0 < k10Q5 m := by
      by_contra h0; have hz : k10Q5 m = 0 := by omega
      rw [hz] at hId_m; omega
    have hprod_eq : A ^ 2 * (65536 * (blockProd m 10 / 25) * (k10Q5 n) ^ 2) =
        B ^ 2 * (65536 * (blockProd n 10 / 25) * (k10Q5 m) ^ 2) := by
      dsimp only [A, B]
      calc
        (q * k10Q5 m) ^ 2 * (65536 * (blockProd m 10 / 25) * (k10Q5 n) ^ 2)
            = 65536 * (q ^ 2 * (blockProd m 10 / 25)) * ((k10Q5 m) ^ 2 * (k10Q5 n) ^ 2) := by ring
        _ = 65536 * (p ^ 2 * (blockProd n 10 / 25)) * ((k10Q5 m) ^ 2 * (k10Q5 n) ^ 2) := by rw [hdiv_eq]
        _ = (p * k10Q5 n) ^ 2 * (65536 * (blockProd n 10 / 25) * (k10Q5 m) ^ 2) := by ring
    have hfac_lt : 65536 * (blockProd n 10 / 25) * (k10Q5 m) ^ 2 <
        65536 * (blockProd m 10 / 25) * (k10Q5 n) ^ 2 := by
      have h1 : 65536 * (blockProd n 10 / 25) * (k10Q5 m) ^ 2 + k10R25 n * (k10Q5 m) ^ 2 =
          (k10Q5 n) ^ 2 * (k10Q5 m) ^ 2 := by rw [← add_mul, hId_n]
      have h2 : 65536 * (blockProd m 10 / 25) * (k10Q5 n) ^ 2 + k10R25 m * (k10Q5 n) ^ 2 =
          (k10Q5 n) ^ 2 * (k10Q5 m) ^ 2 := by rw [← add_mul, hId_m]; ring
      linarith only [hanti, h1, h2]
    have hA2_pos : 0 < A ^ 2 := pow_pos (Nat.mul_pos (by omega) hQpos_m) 2
    have hsq_lt : A ^ 2 < B ^ 2 := by
      by_contra hge
      push Not at hge
      have hstrict : B ^ 2 * (65536 * (blockProd n 10 / 25) * (k10Q5 m) ^ 2) <
          A ^ 2 * (65536 * (blockProd m 10 / 25) * (k10Q5 n) ^ 2) :=
        lt_of_le_of_lt (Nat.mul_le_mul_right _ hge) (Nat.mul_lt_mul_of_pos_left hfac_lt hA2_pos)
      linarith only [hprod_eq, hstrict]
    nlinarith only [hsq_lt]
  have hB2_sub : B ^ 2 - A ^ 2 = p ^ 2 * k10R25 n - q ^ 2 * k10R25 m := by
    have h1 : B ^ 2 + q ^ 2 * k10R25 m = A ^ 2 + p ^ 2 * k10R25 n := by
      linarith only [hA2_eq, hB2_eq, hmain_eq]
    have hA2_le_B2 : A ^ 2 ≤ B ^ 2 := Nat.pow_le_pow_left hAB_lt.le 2
    have hq_le_p : q ^ 2 * k10R25 m ≤ p ^ 2 * k10R25 n := by linarith only [h1, hA2_le_B2]
    zify [hA2_le_B2, hq_le_p]
    have h1z : (B : ℤ) ^ 2 + (q : ℤ) ^ 2 * (k10R25 m : ℤ) =
        (A : ℤ) ^ 2 + (p : ℤ) ^ 2 * (k10R25 n : ℤ) := by exact_mod_cast h1
    linarith only [h1z]
  have hQ_lb_fn : 8120 < 2 * n + 11 → 7999 * (2 * n + 11) ^ 5 ≤ 5000 * k10Q5 n := fun hyn => by
    have h5Q : 5 * k10Q5 n = 8 * (2 * n + 11) ^ 5 + 7887 * (2 * n + 11) - 660 * (2 * n + 11) ^ 3 :=
      Nat.mul_div_cancel' (five_dvd_k10QRaw n)
    have h1 : 5000 * k10Q5 n = 1000 * (5 * k10Q5 n) := by ring
    rw [h1, h5Q]
    exact k10QRaw_lower_7999 (2 * n + 11) (by omega)
  have hR_mono : k10R25 n < k10R25 m := k10R25_strictMono hnm
  have hR_lt := (k10R25_pos_and_bounds n).2
  have h1_res : p * (2 * n + 11) < 8120 * (p ^ 2 - q ^ 2) := by
    simpa [one_mul] using k10_runge_gap_core hq hqp le_rfl (by omega) hB_def hAB_lt hB2_sub
      hR_mono hR_lt hQ_lb_fn
  refine ⟨hAB_lt, h1_res, fun hpar => ?_⟩
  have hAB2 : A + 2 ≤ B := by
    have hA_mod : A % 2 = q % 2 := by rw [hA_def, Nat.mul_mod, k10Q5_odd m, mul_one, Nat.mod_mod]
    have hB_mod : B % 2 = p % 2 := by rw [hB_def, Nat.mul_mod, k10Q5_odd n, mul_one, Nat.mod_mod]
    rcases hpar with ⟨t, ht⟩
    clear hId_n hId_m h25_n h25_m hdiv_eq hA2_eq hB2_eq hmain_eq hB2_sub hQ_lb_fn hR_mono hR_lt h1_res heq
    omega
  have h2_le_pq : 2 ≤ p - q := by
    rcases hpar with ⟨t, ht⟩
    clear hId_n hId_m h25_n h25_m hdiv_eq hA2_eq hB2_eq hmain_eq hB2_sub hQ_lb_fn hR_mono hR_lt h1_res heq
    omega
  exact k10_runge_gap_core hq hqp (by decide) h2_le_pq hB_def hAB2 hB2_sub hR_mono hR_lt hQ_lb_fn

/-- Stateless `k = 10` Runge ratio checker at a single `n`: checks `q2 * p10Fast m ≠ p2 * p10Fast n`
for EVERY `m : ℕ` by bracketing `p2 * p10Fast n` strictly between consecutive `p10Fast` values! -/
private def checkK10RatioAt (q2 p2 rNum n : ℕ) : Bool :=
  let rhs := p2 * p10Fast n
  let est := (rNum * (2 * n + 11)) / 2000000
  let m0 := if est ≥ 5 then est - 5 else 0
  if q2 * p10Fast m0 < rhs then
    let m := if q2 * p10Fast (m0 + 1) < rhs then m0 + 1 else m0
    decide (q2 * p10Fast m < rhs) && decide (rhs < q2 * p10Fast (m + 1))
  else if m0 > 0 && q2 * p10Fast (m0 - 1) < rhs then
    decide (q2 * p10Fast (m0 - 1) < rhs) && decide (rhs < q2 * p10Fast m0)
  else if m0 ≥ 2 then
    decide (q2 * p10Fast (m0 - 2) < rhs) && decide (rhs < q2 * p10Fast (m0 - 1))
  else
    decide (rhs < q2 * p10Fast 0)

private lemma checkK10RatioAt_sound {q2 p2 rNum n : ℕ} (_hq2 : 0 < q2)
    (h : checkK10RatioAt q2 p2 rNum n = true) :
    ∀ m : ℕ, q2 * blockProd m 10 ≠ p2 * blockProd n 10 := by
  have hsm : StrictMono p10Fast := by
    intro a b hab
    rw [p10Fast_eq_blockProd, p10Fast_eq_blockProd]
    exact blockProd_strictMono (by decide) hab
  have hbracket : ∀ m0 : ℕ,
      q2 * p10Fast m0 < p2 * p10Fast n → p2 * p10Fast n < q2 * p10Fast (m0 + 1) →
      ∀ m : ℕ, q2 * blockProd m 10 ≠ p2 * blockProd n 10 := by
    intro m0 hlo hhi m heq
    rw [← p10Fast_eq_blockProd, ← p10Fast_eq_blockProd] at heq
    rcases le_or_gt m m0 with hle | hgt
    · have := Nat.mul_le_mul_left q2 (hsm.monotone hle)
      omega
    · have hle' : m0 + 1 ≤ m := hgt
      have := Nat.mul_le_mul_left q2 (hsm.monotone hle')
      omega
  unfold checkK10RatioAt at h
  dsimp only at h
  set m0 := if (rNum * (2 * n + 11)) / 2000000 ≥ 5 then (rNum * (2 * n + 11)) / 2000000 - 5 else 0
  by_cases h1 : q2 * p10Fast m0 < p2 * p10Fast n
  · simp only [h1, ↓reduceIte] at h
    by_cases h1' : q2 * p10Fast (m0 + 1) < p2 * p10Fast n
    · simp only [h1', ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at h
      exact hbracket (m0 + 1) h1' h.2
    · simp only [h1', ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at h
      exact hbracket m0 h.1 h.2
  · simp only [h1, ↓reduceIte] at h
    by_cases h2 : (decide (m0 > 0) && decide (q2 * p10Fast (m0 - 1) < p2 * p10Fast n)) = true
    · simp only [h2, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at h
      simp only [Bool.and_eq_true, decide_eq_true_eq] at h2
      have hsucc : m0 - 1 + 1 = m0 := by omega
      exact hbracket (m0 - 1) h.1 (by rw [hsucc]; exact h.2)
    · have h2f : (decide (m0 > 0) && decide (q2 * p10Fast (m0 - 1) < p2 * p10Fast n)) = false :=
        Bool.eq_false_iff.mpr h2
      simp only [h2f, Bool.false_eq_true, ↓reduceIte] at h
      by_cases h3 : m0 ≥ 2
      · simp only [h3, ↓reduceIte, Bool.and_eq_true, decide_eq_true_eq] at h
        have hsucc : m0 - 2 + 1 = m0 - 1 := by omega
        exact hbracket (m0 - 2) h.1 (by rw [hsucc]; exact h.2)
      · simp only [h3, ↓reduceIte, decide_eq_true_eq] at h
        intro m heq
        rw [← p10Fast_eq_blockProd, ← p10Fast_eq_blockProd] at heq
        have := Nat.mul_le_mul_left q2 (hsm.monotone (Nat.zero_le m))
        omega

-- Ratio (1, 4): `n ≤ 6084 < 6144` (6 depth-10 chunks)
private lemma k10_r1_4_c0 : checkTree (checkK10RatioAt 1 4 1148698) 10 0 = true := by decide
private lemma k10_r1_4_c1 : checkTree (checkK10RatioAt 1 4 1148698) 10 1024 = true := by decide
private lemma k10_r1_4_c2 : checkTree (checkK10RatioAt 1 4 1148698) 10 2048 = true := by decide
private lemma k10_r1_4_c3 : checkTree (checkK10RatioAt 1 4 1148698) 10 3072 = true := by decide
private lemma k10_r1_4_c4 : checkTree (checkK10RatioAt 1 4 1148698) 10 4096 = true := by decide
private lemma k10_r1_4_c5 : checkTree (checkK10RatioAt 1 4 1148698) 10 5120 = true := by decide

-- Ratio (1, 9): `n ≤ 5407 < 6144` (6 depth-10 chunks)
private lemma k10_r1_9_c0 : checkTree (checkK10RatioAt 1 9 1245731) 10 0 = true := by decide
private lemma k10_r1_9_c1 : checkTree (checkK10RatioAt 1 9 1245731) 10 1024 = true := by decide
private lemma k10_r1_9_c2 : checkTree (checkK10RatioAt 1 9 1245731) 10 2048 = true := by decide
private lemma k10_r1_9_c3 : checkTree (checkK10RatioAt 1 9 1245731) 10 3072 = true := by decide
private lemma k10_r1_9_c4 : checkTree (checkK10RatioAt 1 9 1245731) 10 4096 = true := by decide
private lemma k10_r1_9_c5 : checkTree (checkK10RatioAt 1 9 1245731) 10 5120 = true := by decide

-- Ratio (4, 9): `n ≤ 6761 < 7168` (7 depth-10 chunks, skipping unique solution `n = 7`!)
private def checkK10Ratio49At (n : ℕ) : Bool :=
  if n == 7 then true else checkK10RatioAt 4 9 1084472 n

private lemma k10_r4_9_c0 : checkTree checkK10Ratio49At 10 0 = true := by decide
private lemma k10_r4_9_c1 : checkTree checkK10Ratio49At 10 1024 = true := by decide
private lemma k10_r4_9_c2 : checkTree checkK10Ratio49At 10 2048 = true := by decide
private lemma k10_r4_9_c3 : checkTree checkK10Ratio49At 10 3072 = true := by decide
private lemma k10_r4_9_c4 : checkTree checkK10Ratio49At 10 4096 = true := by decide
private lemma k10_r4_9_c5 : checkTree checkK10Ratio49At 10 5120 = true := by decide
private lemma k10_r4_9_c6 : checkTree checkK10Ratio49At 10 6144 = true := by decide

-- Ratio (1, 36): `n ≤ 23677 < 24576` (24 depth-10 chunks)
private lemma k10_r1_36_c0 : checkTree (checkK10RatioAt 1 36 1430969) 10 0 = true := by decide
private lemma k10_r1_36_c1 : checkTree (checkK10RatioAt 1 36 1430969) 10 1024 = true := by decide
private lemma k10_r1_36_c2 : checkTree (checkK10RatioAt 1 36 1430969) 10 2048 = true := by decide
private lemma k10_r1_36_c3 : checkTree (checkK10RatioAt 1 36 1430969) 10 3072 = true := by decide
private lemma k10_r1_36_c4 : checkTree (checkK10RatioAt 1 36 1430969) 10 4096 = true := by decide
private lemma k10_r1_36_c5 : checkTree (checkK10RatioAt 1 36 1430969) 10 5120 = true := by decide
private lemma k10_r1_36_c6 : checkTree (checkK10RatioAt 1 36 1430969) 10 6144 = true := by decide
private lemma k10_r1_36_c7 : checkTree (checkK10RatioAt 1 36 1430969) 10 7168 = true := by decide
private lemma k10_r1_36_c8 : checkTree (checkK10RatioAt 1 36 1430969) 10 8192 = true := by decide
private lemma k10_r1_36_c9 : checkTree (checkK10RatioAt 1 36 1430969) 10 9216 = true := by decide
private lemma k10_r1_36_c10 : checkTree (checkK10RatioAt 1 36 1430969) 10 10240 = true := by decide
private lemma k10_r1_36_c11 : checkTree (checkK10RatioAt 1 36 1430969) 10 11264 = true := by decide
private lemma k10_r1_36_c12 : checkTree (checkK10RatioAt 1 36 1430969) 10 12288 = true := by decide
private lemma k10_r1_36_c13 : checkTree (checkK10RatioAt 1 36 1430969) 10 13312 = true := by decide
private lemma k10_r1_36_c14 : checkTree (checkK10RatioAt 1 36 1430969) 10 14336 = true := by decide
private lemma k10_r1_36_c15 : checkTree (checkK10RatioAt 1 36 1430969) 10 15360 = true := by decide
private lemma k10_r1_36_c16 : checkTree (checkK10RatioAt 1 36 1430969) 10 16384 = true := by decide
private lemma k10_r1_36_c17 : checkTree (checkK10RatioAt 1 36 1430969) 10 17408 = true := by decide
private lemma k10_r1_36_c18 : checkTree (checkK10RatioAt 1 36 1430969) 10 18432 = true := by decide
private lemma k10_r1_36_c19 : checkTree (checkK10RatioAt 1 36 1430969) 10 19456 = true := by decide
private lemma k10_r1_36_c20 : checkTree (checkK10RatioAt 1 36 1430969) 10 20480 = true := by decide
private lemma k10_r1_36_c21 : checkTree (checkK10RatioAt 1 36 1430969) 10 21504 = true := by decide
private lemma k10_r1_36_c22 : checkTree (checkK10RatioAt 1 36 1430969) 10 22528 = true := by decide
private lemma k10_r1_36_c23 : checkTree (checkK10RatioAt 1 36 1430969) 10 23552 = true := by decide

/-- **Theorem 18.6 (100% Pure-Mathlib Unconditional — Complete All-`(n, m)` Resolution of ALL FOUR
Realized `k = 10` Runge Defect Ratios `(1, 4), (1, 9), (1, 36), (4, 9)`)**:
Across **ALL `n < m ∈ ℕ` (to infinity!)**:
1. `blockProd m 10 ≠ 4 * blockProd n 10` (ZERO solutions!),
2. `blockProd m 10 ≠ 9 * blockProd n 10` (ZERO solutions!),
3. `blockProd m 10 ≠ 36 * blockProd n 10` (ZERO solutions!),
4. `4 * blockProd m 10 = 9 * blockProd n 10 ↔ n = 7 ∧ m = 8` (unique overlap, ZERO disjoint solutions!),
5. In particular, **ZERO** disjoint `k = 10` Erdős #677 collisions (`n + 10 ≤ m`) occur in ANY of
   the four realized square defect ratios `(1, 4), (1, 9), (1, 36), (4, 9)`! -/
theorem erdos677_k10_all_four_realized_runge_ratios_complete :
    (∀ n m, n < m → blockProd m 10 ≠ 4 * blockProd n 10) ∧
    (∀ n m, n < m → blockProd m 10 ≠ 9 * blockProd n 10) ∧
    (∀ n m, n < m → blockProd m 10 ≠ 36 * blockProd n 10) ∧
    (∀ n m, n < m → (4 * blockProd m 10 = 9 * blockProd n 10 ↔ n = 7 ∧ m = 8)) ∧
    (∀ n m, n + 10 ≤ m → blockLcm n 10 = blockLcm m 10 →
      blockDefect m 10 ≠ 4 * blockDefect n 10 ∧
      blockDefect m 10 ≠ 9 * blockDefect n 10 ∧
      blockDefect m 10 ≠ 36 * blockDefect n 10 ∧
      4 * blockDefect m 10 ≠ 9 * blockDefect n 10) := by
  have h14 : ∀ n m, n < m → blockProd m 10 ≠ 4 * blockProd n 10 := by
    intro n m hnm heq
    have hbd := (erdos677_k10_square_ratio_explicit_bound (q := 1) (p := 2) (by decide) (by decide)
      hnm (by simpa using heq)).2.1
    have hn_lt : n < 6144 := by omega
    have hq : n / 1024 < 6 := by omega
    set q := n / 1024 with hq_def
    have hchk : checkK10RatioAt 1 4 1148698 n = true := by
      interval_cases q
      · exact checkTree_sound _ 10 0 k10_r1_4_c0 n (by omega) (by omega)
      · exact checkTree_sound _ 10 1024 k10_r1_4_c1 n (by omega) (by omega)
      · exact checkTree_sound _ 10 2048 k10_r1_4_c2 n (by omega) (by omega)
      · exact checkTree_sound _ 10 3072 k10_r1_4_c3 n (by omega) (by omega)
      · exact checkTree_sound _ 10 4096 k10_r1_4_c4 n (by omega) (by omega)
      · exact checkTree_sound _ 10 5120 k10_r1_4_c5 n (by omega) (by omega)
    exact checkK10RatioAt_sound (by decide) hchk m (by simpa using heq)
  have h19 : ∀ n m, n < m → blockProd m 10 ≠ 9 * blockProd n 10 := by
    intro n m hnm heq
    have hbd := (erdos677_k10_square_ratio_explicit_bound (q := 1) (p := 3) (by decide) (by decide)
      hnm (by simpa using heq)).2.2 (by decide)
    have hn_lt : n < 6144 := by omega
    have hq : n / 1024 < 6 := by omega
    set q := n / 1024 with hq_def
    have hchk : checkK10RatioAt 1 9 1245731 n = true := by
      interval_cases q
      · exact checkTree_sound _ 10 0 k10_r1_9_c0 n (by omega) (by omega)
      · exact checkTree_sound _ 10 1024 k10_r1_9_c1 n (by omega) (by omega)
      · exact checkTree_sound _ 10 2048 k10_r1_9_c2 n (by omega) (by omega)
      · exact checkTree_sound _ 10 3072 k10_r1_9_c3 n (by omega) (by omega)
      · exact checkTree_sound _ 10 4096 k10_r1_9_c4 n (by omega) (by omega)
      · exact checkTree_sound _ 10 5120 k10_r1_9_c5 n (by omega) (by omega)
    exact checkK10RatioAt_sound (by decide) hchk m (by simpa using heq)
  have h136 : ∀ n m, n < m → blockProd m 10 ≠ 36 * blockProd n 10 := by
    intro n m hnm heq
    have hbd := (erdos677_k10_square_ratio_explicit_bound (q := 1) (p := 6) (by decide) (by decide)
      hnm (by simpa using heq)).2.1
    have hn_lt : n < 24576 := by omega
    have hq : n / 1024 < 24 := by omega
    set q := n / 1024 with hq_def
    have hchk : checkK10RatioAt 1 36 1430969 n = true := by
      interval_cases q
      · exact checkTree_sound _ 10 0 k10_r1_36_c0 n (by omega) (by omega)
      · exact checkTree_sound _ 10 1024 k10_r1_36_c1 n (by omega) (by omega)
      · exact checkTree_sound _ 10 2048 k10_r1_36_c2 n (by omega) (by omega)
      · exact checkTree_sound _ 10 3072 k10_r1_36_c3 n (by omega) (by omega)
      · exact checkTree_sound _ 10 4096 k10_r1_36_c4 n (by omega) (by omega)
      · exact checkTree_sound _ 10 5120 k10_r1_36_c5 n (by omega) (by omega)
      · exact checkTree_sound _ 10 6144 k10_r1_36_c6 n (by omega) (by omega)
      · exact checkTree_sound _ 10 7168 k10_r1_36_c7 n (by omega) (by omega)
      · exact checkTree_sound _ 10 8192 k10_r1_36_c8 n (by omega) (by omega)
      · exact checkTree_sound _ 10 9216 k10_r1_36_c9 n (by omega) (by omega)
      · exact checkTree_sound _ 10 10240 k10_r1_36_c10 n (by omega) (by omega)
      · exact checkTree_sound _ 10 11264 k10_r1_36_c11 n (by omega) (by omega)
      · exact checkTree_sound _ 10 12288 k10_r1_36_c12 n (by omega) (by omega)
      · exact checkTree_sound _ 10 13312 k10_r1_36_c13 n (by omega) (by omega)
      · exact checkTree_sound _ 10 14336 k10_r1_36_c14 n (by omega) (by omega)
      · exact checkTree_sound _ 10 15360 k10_r1_36_c15 n (by omega) (by omega)
      · exact checkTree_sound _ 10 16384 k10_r1_36_c16 n (by omega) (by omega)
      · exact checkTree_sound _ 10 17408 k10_r1_36_c17 n (by omega) (by omega)
      · exact checkTree_sound _ 10 18432 k10_r1_36_c18 n (by omega) (by omega)
      · exact checkTree_sound _ 10 19456 k10_r1_36_c19 n (by omega) (by omega)
      · exact checkTree_sound _ 10 20480 k10_r1_36_c20 n (by omega) (by omega)
      · exact checkTree_sound _ 10 21504 k10_r1_36_c21 n (by omega) (by omega)
      · exact checkTree_sound _ 10 22528 k10_r1_36_c22 n (by omega) (by omega)
      · exact checkTree_sound _ 10 23552 k10_r1_36_c23 n (by omega) (by omega)
    exact checkK10RatioAt_sound (by decide) hchk m (by simpa using heq)
  have h49 : ∀ n m, n < m → (4 * blockProd m 10 = 9 * blockProd n 10 ↔ n = 7 ∧ m = 8) := by
    intro n m hnm
    constructor
    · intro heq
      by_cases hn7 : n = 7
      · subst hn7
        have h8 : 4 * blockProd 8 10 = 9 * blockProd 7 10 := by decide
        have hm8 : m = 8 := by
          rcases lt_trichotomy m 8 with hlt | rfl | hgt
          · omega
          · rfl
          · have hlt_p := blockProd_strictMono (by decide : 1 ≤ 10) hgt
            dsimp only at hlt_p
            omega
        exact ⟨rfl, hm8⟩
      · exfalso
        have hbd := (erdos677_k10_square_ratio_explicit_bound (q := 2) (p := 3) (by decide) (by decide)
          hnm (by simpa using heq)).2.1
        have hn_lt : n < 7168 := by omega
        have hq : n / 1024 < 7 := by omega
        set q := n / 1024 with hq_def
        have hchk : checkK10Ratio49At n = true := by
          interval_cases q
          · exact checkTree_sound _ 10 0 k10_r4_9_c0 n (by omega) (by omega)
          · exact checkTree_sound _ 10 1024 k10_r4_9_c1 n (by omega) (by omega)
          · exact checkTree_sound _ 10 2048 k10_r4_9_c2 n (by omega) (by omega)
          · exact checkTree_sound _ 10 3072 k10_r4_9_c3 n (by omega) (by omega)
          · exact checkTree_sound _ 10 4096 k10_r4_9_c4 n (by omega) (by omega)
          · exact checkTree_sound _ 10 5120 k10_r4_9_c5 n (by omega) (by omega)
          · exact checkTree_sound _ 10 6144 k10_r4_9_c6 n (by omega) (by omega)
        unfold checkK10Ratio49At at hchk
        have hne7 : (n == 7) = false := beq_false_of_ne hn7
        simp only [hne7, Bool.false_eq_true, ↓reduceIte] at hchk
        exact checkK10RatioAt_sound (by decide) hchk m heq
    · rintro ⟨rfl, rfl⟩; decide
  refine ⟨h14, h19, h136, h49, fun n m hdisj heq => ?_⟩
  have hnm : n < m := by omega
  have hP_of_D : ∀ A B, A * blockDefect m 10 = B * blockDefect n 10 →
      A * blockProd m 10 = B * blockProd n 10 := fun A B hD => by
    calc
      A * blockProd m 10 = A * (blockLcm m 10 * blockDefect m 10) := by rw [blockLcm_mul_blockDefect]
      _ = blockLcm n 10 * (A * blockDefect m 10) := by rw [heq]; ring
      _ = blockLcm n 10 * (B * blockDefect n 10) := by rw [hD]
      _ = B * (blockLcm n 10 * blockDefect n 10) := by ring
      _ = B * blockProd n 10 := by rw [blockLcm_mul_blockDefect]
  refine ⟨fun h => h14 n m hnm (by simpa using hP_of_D 1 4 (by simpa using h)),
          fun h => h19 n m hnm (by simpa using hP_of_D 1 9 (by simpa using h)),
          fun h => h136 n m hnm (by simpa using hP_of_D 1 36 (by simpa using h)),
          fun h => ?_⟩
  have h78 := (h49 n m hnm).mp (hP_of_D 4 9 h)
  omega

/-- Fast symmetric product formula for `blockProd x 12`. -/
def p12Fast (x : ℕ) : ℕ :=
  let t := (x + 1) * (x + 12)
  t * (t + 10) * (t + 18) * (t + 24) * (t + 28) * (t + 30)

private lemma p12Fast_eq_blockProd (x : ℕ) : p12Fast x = blockProd x 12 := by
  unfold p12Fast
  rw [blockProd_eq_range]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, one_mul]
  ring

/-- Exact sextic numerator `k12QRaw x = y^6 - 143 y^4 + 4147 y^2 - 24453` (`y = 2x + 13`). -/
def k12QRaw (x : ℕ) : ℕ :=
  let y := 2 * x + 13
  y ^ 6 + 4147 * y ^ 2 - (143 * y ^ 4 + 24453)

/-- Exact integer quotient `k12Q6 x = k12QRaw x / 288`. -/
def k12Q6 (x : ℕ) : ℕ := k12QRaw x / 288

/-- Exact positive quartic remainder numerator `k12RRaw x = 2223936 y^4 - 73996416 y^2 + 489893184`. -/
def k12RRaw (x : ℕ) : ℕ :=
  let y := 2 * x + 13
  2223936 * y ^ 4 + 489893184 - 73996416 * y ^ 2

/-- Exact integer quotient `k12R4 x = k12RRaw x / 82944`. -/
def k12R4 (x : ℕ) : ℕ := k12RRaw x / 82944

private lemma k12_poly_ge_Q (y : ℕ) (hy : 13 ≤ y) : 143 * y ^ 4 + 24453 ≤ y ^ 6 + 4147 * y ^ 2 := by
  have h1 : 143 ≤ y ^ 2 := by nlinarith
  have h2 : 143 * y ^ 4 ≤ y ^ 6 := by
    rw [show y ^ 6 = y ^ 2 * y ^ 4 by ring]
    exact Nat.mul_le_mul_right (y ^ 4) h1
  have h3 : 24453 ≤ 4147 * y ^ 2 := by nlinarith
  omega

private lemma k12_poly_gt_R (y : ℕ) (hy : 13 ≤ y) : 73996416 * y ^ 2 < 2223936 * y ^ 4 := by
  have h1 : 73996416 < 2223936 * y ^ 2 := by nlinarith
  rw [show 2223936 * y ^ 4 = (2223936 * y ^ 2) * y ^ 2 by ring]
  exact Nat.mul_lt_mul_of_pos_right h1 (pow_pos (by omega : 0 < y) 2)

private lemma k12QRaw_lower_965 (y : ℕ) (hy2 : 4225 ≤ y ^ 2) :
    965 * y ^ 6 ≤ 1000 * (y ^ 6 + 4147 * y ^ 2 - (143 * y ^ 4 + 24453)) := by
  have h1 : 143000 * y ^ 4 ≤ 35 * y ^ 6 := by
    have h : 143000 ≤ 35 * y ^ 2 := by omega
    rw [show 35 * y ^ 6 = (35 * y ^ 2) * y ^ 4 by ring]
    exact Nat.mul_le_mul_right (y ^ 4) h
  have h2 : 24453000 ≤ 4147000 * y ^ 2 := by omega
  rw [Nat.mul_sub_left_distrib]
  have hA : 1000 * (y ^ 6 + 4147 * y ^ 2) = 1000 * y ^ 6 + 4147000 * y ^ 2 := by ring
  have hB : 1000 * (143 * y ^ 4 + 24453) = 143000 * y ^ 4 + 24453000 := by ring
  rw [hA, hB]
  omega

private lemma k12QRaw_lower_964 (y : ℕ) (hy2 : 4021 ≤ y ^ 2) :
    964 * y ^ 6 ≤ 1000 * (y ^ 6 + 4147 * y ^ 2 - (143 * y ^ 4 + 24453)) := by
  have h1 : 143000 * y ^ 4 ≤ 36 * y ^ 6 := by
    have h : 143000 ≤ 36 * y ^ 2 := by omega
    rw [show 36 * y ^ 6 = (36 * y ^ 2) * y ^ 4 by ring]
    exact Nat.mul_le_mul_right (y ^ 4) h
  have h2 : 24453000 ≤ 4147000 * y ^ 2 := by omega
  rw [Nat.mul_sub_left_distrib]
  have hA : 1000 * (y ^ 6 + 4147 * y ^ 2) = 1000 * y ^ 6 + 4147000 * y ^ 2 := by ring
  have hB : 1000 * (143 * y ^ 4 + 24453) = 143000 * y ^ 4 + 24453000 := by ring
  rw [hA, hB]
  omega

private lemma k12_mod32_tree :
    checkTree (fun r => decide (r % 2 == 0) ||
      decide ((r ^ 6 + 4147 * r ^ 2) % 32 == (143 * r ^ 4 + 24453) % 32)) 5 0 = true := by decide

private lemma k12_mod9_tree :
    checkTree (fun r => decide (9 ≤ r) ||
      decide ((r ^ 6 + 4147 * r ^ 2) % 9 == (143 * r ^ 4 + 24453) % 9)) 4 0 = true := by decide

private lemma two88_dvd_k12QRaw (x : ℕ) : 288 ∣ k12QRaw x := by
  unfold k12QRaw
  dsimp only
  have hy_odd : (2 * x + 13) % 2 = 1 := by omega
  generalize hy_def : 2 * x + 13 = y at hy_odd ⊢
  have hy : 13 ≤ y := by omega
  have hge : 143 * y ^ 4 + 24453 ≤ y ^ 6 + 4147 * y ^ 2 := k12_poly_ge_Q y hy
  have h32 : 32 ∣ y ^ 6 + 4147 * y ^ 2 - (143 * y ^ 4 + 24453) := by
    apply dvd_sub_of_mod_eq hge
    have hp6 : y ^ 6 % 32 = (y % 32) ^ 6 % 32 := Nat.ModEq.pow 6 (Nat.mod_modEq y 32).symm
    have hp4 : y ^ 4 % 32 = (y % 32) ^ 4 % 32 := Nat.ModEq.pow 4 (Nat.mod_modEq y 32).symm
    have hp2 : y ^ 2 % 32 = (y % 32) ^ 2 % 32 := Nat.ModEq.pow 2 (Nat.mod_modEq y 32).symm
    have hchk := checkTree_sound _ 5 0 k12_mod32_tree (y % 32) (Nat.zero_le _) (Nat.mod_lt y (by decide))
    simp only [Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hchk
    have hodd : (y % 32) % 2 ≠ 0 := by omega
    have hrmod := hchk.resolve_left hodd
    have hL : (y ^ 6 + 4147 * y ^ 2) % 32 = ((y % 32) ^ 6 + 4147 * (y % 32) ^ 2) % 32 := by
      rw [Nat.add_mod, Nat.mul_mod 4147, hp6, hp2, ← Nat.mul_mod 4147, ← Nat.add_mod]
    have hR : (143 * y ^ 4 + 24453) % 32 = (143 * (y % 32) ^ 4 + 24453) % 32 := by
      rw [Nat.add_mod, Nat.mul_mod 143, hp4, ← Nat.mul_mod 143, ← Nat.add_mod]
    rw [hL, hR, hrmod]
  have h9 : 9 ∣ y ^ 6 + 4147 * y ^ 2 - (143 * y ^ 4 + 24453) := by
    apply dvd_sub_of_mod_eq hge
    have hp6 : y ^ 6 % 9 = (y % 9) ^ 6 % 9 := Nat.ModEq.pow 6 (Nat.mod_modEq y 9).symm
    have hp4 : y ^ 4 % 9 = (y % 9) ^ 4 % 9 := Nat.ModEq.pow 4 (Nat.mod_modEq y 9).symm
    have hp2 : y ^ 2 % 9 = (y % 9) ^ 2 % 9 := Nat.ModEq.pow 2 (Nat.mod_modEq y 9).symm
    have hr_lt : y % 9 < 9 := Nat.mod_lt y (by decide)
    have hchk := checkTree_sound _ 4 0 k12_mod9_tree (y % 9) (Nat.zero_le _) (by omega)
    simp only [Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hchk
    have hrmod := hchk.resolve_left (by omega)
    have hL : (y ^ 6 + 4147 * y ^ 2) % 9 = ((y % 9) ^ 6 + 4147 * (y % 9) ^ 2) % 9 := by
      rw [Nat.add_mod, Nat.mul_mod 4147, hp6, hp2, ← Nat.mul_mod 4147, ← Nat.add_mod]
    have hR : (143 * y ^ 4 + 24453) % 9 = (143 * (y % 9) ^ 4 + 24453) % 9 := by
      rw [Nat.add_mod, Nat.mul_mod 143, hp4, ← Nat.mul_mod 143, ← Nat.add_mod]
    rw [hL, hR, hrmod]
  exact (by decide : Nat.Coprime 32 9).mul_dvd_of_dvd_of_dvd h32 h9

private lemma eightyone_dvd_blockProd_twelve (x : ℕ) : 81 ∣ blockProd x 12 :=
  dvd_trans (by decide : 81 ∣ (12 : ℕ).factorial) (factorial_dvd_blockProd x 12)

private lemma k12_raw_identity (x : ℕ) :
    4096 * blockProd x 12 + k12RRaw x = (k12QRaw x) ^ 2 := by
  rw [← p12Fast_eq_blockProd]
  unfold p12Fast k12RRaw k12QRaw
  dsimp only
  have hy : 13 ≤ 2 * x + 13 := by omega
  have hge1 : 73996416 * (2 * x + 13) ^ 2 ≤ 2223936 * (2 * x + 13) ^ 4 + 489893184 :=
    le_trans (k12_poly_gt_R (2 * x + 13) hy).le (Nat.le_add_right _ _)
  have hge2 : 143 * (2 * x + 13) ^ 4 + 24453 ≤ (2 * x + 13) ^ 6 + 4147 * (2 * x + 13) ^ 2 :=
    k12_poly_ge_Q (2 * x + 13) hy
  zify [hge1, hge2]
  ring

private lemma k12_exact_identity (x : ℕ) :
    4 * (blockProd x 12 / 81) + k12R4 x = (k12Q6 x) ^ 2 ∧ 82944 ∣ k12RRaw x := by
  have h288 := two88_dvd_k12QRaw x
  have h81 := eightyone_dvd_blockProd_twelve x
  have hraw := k12_raw_identity x
  have h82944_Q : 82944 ∣ (k12QRaw x) ^ 2 := by
    rcases h288 with ⟨q, hq⟩
    exact ⟨q ^ 2, by rw [hq]; ring⟩
  have h82944_P : 82944 ∣ 4096 * blockProd x 12 := by
    rcases h81 with ⟨q, hq⟩
    exact ⟨4 * q, by rw [hq]; ring⟩
  have h82944_R : 82944 ∣ k12RRaw x := by
    have : k12RRaw x = (k12QRaw x) ^ 2 - 4096 * blockProd x 12 := by omega
    rw [this]
    exact Nat.dvd_sub h82944_Q h82944_P
  refine ⟨?_, h82944_R⟩
  apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < 82944)
  have h1 : 82944 * (4 * (blockProd x 12 / 81)) = 4096 * (81 * (blockProd x 12 / 81)) := by ring
  have h2 : 82944 * (k12Q6 x) ^ 2 = (288 * k12Q6 x) ^ 2 := by ring
  have hQ_raw : 288 * k12Q6 x = k12QRaw x := Nat.mul_div_cancel' h288
  have hR_raw : 82944 * k12R4 x = k12RRaw x := Nat.mul_div_cancel' h82944_R
  rw [mul_add, h1, Nat.mul_div_cancel' h81, hR_raw, h2, hQ_raw]
  exact hraw

private lemma k12RRaw_pos_and_strictMono :
    (∀ x, 0 < k12RRaw x ∧ k12RRaw x < 2223936 * (2 * x + 13) ^ 4) ∧
    (∀ n m, n < m → k12RRaw n < k12RRaw m) := by
  constructor
  · intro x
    unfold k12RRaw
    dsimp only
    generalize hy_def : 2 * x + 13 = y
    have hy : 13 ≤ y := by omega
    have h1 : 73996416 * y ^ 2 < 2223936 * y ^ 4 := k12_poly_gt_R y hy
    have h2 : 489893184 < 73996416 * y ^ 2 := by nlinarith
    exact ⟨by omega, by omega⟩
  · intro n m hnm
    unfold k12RRaw
    dsimp only
    generalize hyn_def : 2 * n + 13 = yn
    generalize hym_def : 2 * m + 13 = ym
    have hyn : 13 ≤ yn := by omega
    have hym : 13 ≤ ym := by omega
    have hlt : yn < ym := by omega
    have hge_n : 73996416 * yn ^ 2 ≤ 2223936 * yn ^ 4 + 489893184 :=
      le_trans (k12_poly_gt_R yn hyn).le (Nat.le_add_right _ _)
    have hge_m : 73996416 * ym ^ 2 ≤ 2223936 * ym ^ 4 + 489893184 :=
      le_trans (k12_poly_gt_R ym hym).le (Nat.le_add_right _ _)
    zify [hge_n, hge_m]
    have hid :
        (2223936 * (ym : ℤ) ^ 4 + 489893184 - 73996416 * (ym : ℤ) ^ 2) -
        (2223936 * (yn : ℤ) ^ 4 + 489893184 - 73996416 * (yn : ℤ) ^ 2) =
        ((ym : ℤ) ^ 2 - (yn : ℤ) ^ 2) * (2223936 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 73996416) := by ring
    have hyn_z : (13 : ℤ) ≤ yn := by exact_mod_cast hyn
    have hlt_z : (yn : ℤ) < ym := by exact_mod_cast hlt
    have h1 : (yn : ℤ) ^ 2 < (ym : ℤ) ^ 2 := by nlinarith
    have h2 : 0 < 2223936 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 73996416 := by nlinarith
    have h3 : 0 < ((ym : ℤ) ^ 2 - (yn : ℤ) ^ 2) * (2223936 * ((ym : ℤ) ^ 2 + (yn : ℤ) ^ 2) - 73996416) :=
      mul_pos (by linarith) h2
    linarith

/-- Key pure-algebraic `t³`-split monotonicity lemma for `k = 12`:
for ALL `0 ≤ n < m`, `k12R4 m * (k12Q6 n) ^ 2 < k12R4 n * (k12Q6 m) ^ 2`! -/
private lemma k12_R_div_Q_sq_strictAnti {n m : ℕ} (hnm : n < m) :
    k12R4 m * (k12Q6 n) ^ 2 < k12R4 n * (k12Q6 m) ^ 2 := by
  suffices hraw : k12RRaw m * (k12QRaw n) ^ 2 < k12RRaw n * (k12QRaw m) ^ 2 by
    have h1 : (82944 * 82944) * (k12R4 m * (k12Q6 n) ^ 2) =
        (82944 * k12R4 m) * (288 * k12Q6 n) ^ 2 := by ring
    have h2 : (82944 * 82944) * (k12R4 n * (k12Q6 m) ^ 2) =
        (82944 * k12R4 n) * (288 * k12Q6 m) ^ 2 := by ring
    have hRm : 82944 * k12R4 m = k12RRaw m := Nat.mul_div_cancel' (k12_exact_identity m).2
    have hRn : 82944 * k12R4 n = k12RRaw n := Nat.mul_div_cancel' (k12_exact_identity n).2
    have hQn : 288 * k12Q6 n = k12QRaw n := Nat.mul_div_cancel' (two88_dvd_k12QRaw n)
    have hQm : 288 * k12Q6 m = k12QRaw m := Nat.mul_div_cancel' (two88_dvd_k12QRaw m)
    apply Nat.lt_of_mul_lt_mul_left (a := 82944 * 82944)
    rw [h1, h2, hRm, hRn, hQn, hQm]
    exact hraw
  have hRm_pos : (0 : ℤ) < (k12RRaw m : ℤ) := by exact_mod_cast (k12RRaw_pos_and_strictMono.1 m).1
  have hRn_z : ∀ x, (k12RRaw x : ℤ) =
      2223936 * (((2 * x + 13 : ℕ) : ℤ) ^ 2) ^ 2 - 73996416 * ((2 * x + 13 : ℕ) : ℤ) ^ 2 + 489893184 := by
    intro x; unfold k12RRaw; dsimp only
    generalize hy_def : 2 * x + 13 = y
    have hge : 73996416 * y ^ 2 ≤ 2223936 * y ^ 4 + 489893184 :=
      le_trans (k12_poly_gt_R y (by omega)).le (Nat.le_add_right _ _)
    zify [hge]; ring
  have hQn_z : ∀ x, (k12QRaw x : ℤ) =
      (((2 * x + 13 : ℕ) : ℤ) ^ 2) ^ 3 - 143 * (((2 * x + 13 : ℕ) : ℤ) ^ 2) ^ 2 +
        4147 * ((2 * x + 13 : ℕ) : ℤ) ^ 2 - 24453 := by
    intro x; unfold k12QRaw; dsimp only
    generalize hy_def : 2 * x + 13 = y
    have hge : 143 * y ^ 4 + 24453 ≤ y ^ 6 + 4147 * y ^ 2 := k12_poly_ge_Q y (by omega)
    zify [hge]; ring
  set t : ℤ := ((2 * n + 13 : ℕ) : ℤ) ^ 2
  set s : ℤ := ((2 * m + 13 : ℕ) : ℤ) ^ 2
  have hyn_z : (13 : ℤ) ≤ ((2 * n + 13 : ℕ) : ℤ) := by exact_mod_cast (show 13 ≤ 2 * n + 13 by omega)
  have hlt_z : ((2 * n + 13 : ℕ) : ℤ) < ((2 * m + 13 : ℕ) : ℤ) := by
    exact_mod_cast (show 2 * n + 13 < 2 * m + 13 by omega)
  have ht : 169 ≤ t := by dsimp only [t]; nlinarith
  have hts : t < s := by dsimp only [t, s]; nlinarith
  have hRn_eq : (k12RRaw n : ℤ) = 2223936 * t ^ 2 - 73996416 * t + 489893184 := hRn_z n
  have hRm_eq : (k12RRaw m : ℤ) = 2223936 * s ^ 2 - 73996416 * s + 489893184 := hRn_z m
  have hQn_eq : (k12QRaw n : ℤ) = t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453 := hQn_z n
  have hQm_eq : (k12QRaw m : ℤ) = s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453 := hQn_z m
  have hpart1 : (k12RRaw m : ℤ) * t ^ 3 < (k12RRaw n : ℤ) * s ^ 3 := by
    rw [hRn_eq, hRm_eq]
    have hid : (2223936 * t ^ 2 - 73996416 * t + 489893184) * s ^ 3 -
        (2223936 * s ^ 2 - 73996416 * s + 489893184) * t ^ 3 =
        (s - t) * (s * t * (2223936 * s * t - 73996416 * (s + t)) +
          489893184 * (s ^ 2 + s * t + t ^ 2)) := by ring
    have hinner : 0 < 2223936 * s * t - 73996416 * (s + t) := by nlinarith
    have hst_pos : 0 < s * t := by nlinarith
    have hpos_a : 0 < s * t * (2223936 * s * t - 73996416 * (s + t)) := mul_pos hst_pos hinner
    have hpos_b : 0 < 489893184 * (s ^ 2 + s * t + t ^ 2) := by nlinarith
    have hpos_c : 0 < (s - t) * (s * t * (2223936 * s * t - 73996416 * (s + t)) +
        489893184 * (s ^ 2 + s * t + t ^ 2)) := mul_pos (by linarith) (by linarith)
    linarith
  have hQn_pos_raw : 0 < t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453 := by
    have h1 : 0 < t ^ 2 * (t - 143) := mul_pos (sq_pos_of_pos (by linarith)) (by linarith)
    have h2 : 0 < 4147 * t - 24453 := by linarith
    linarith
  have hpart2 : (k12QRaw n : ℤ) ^ 2 * s ^ 3 < (k12QRaw m : ℤ) ^ 2 * t ^ 3 := by
    rw [hQn_eq, hQm_eq]
    have hlin : (t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2 <
        (s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) * t ^ 2 := by
      have hid : (s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) * t ^ 2 -
          (t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2 =
          (s - t) * (s * t * (s * t - 4147) + 24453 * (s + t)) := by ring
      have h1 : 0 < s * t - 4147 := by nlinarith
      have hst_pos : 0 < s * t := by nlinarith
      have h2 : 0 < s * t * (s * t - 4147) := mul_pos hst_pos h1
      have h3 : 0 < (s - t) * (s * t * (s * t - 4147) + 24453 * (s + t)) :=
        mul_pos (by linarith) (by linarith)
      linarith
    have hlhs_pos : 0 < (t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2 :=
      mul_pos hQn_pos_raw (sq_pos_of_pos (by linarith))
    have hsq : ((t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2) ^ 2 <
        ((s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) * t ^ 2) ^ 2 := by
      simpa [sq] using mul_lt_mul'' hlin hlin hlhs_pos.le hlhs_pos.le
    have hmul : t * ((t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2) ^ 2 <
        s * ((s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) * t ^ 2) ^ 2 :=
      lt_of_lt_of_le (mul_lt_mul_of_pos_left hsq (by linarith))
        (mul_le_mul_of_nonneg_right hts.le (sq_nonneg _))
    have hL : t * ((t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) * s ^ 2) ^ 2 =
        (t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) ^ 2 * s ^ 3 * (s * t) := by ring
    have hR : s * ((s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) * t ^ 2) ^ 2 =
        (s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) ^ 2 * t ^ 3 * (s * t) := by ring
    have hcancel : (t ^ 3 - 143 * t ^ 2 + 4147 * t - 24453) ^ 2 * s ^ 3 * (s * t) <
        (s ^ 3 - 143 * s ^ 2 + 4147 * s - 24453) ^ 2 * t ^ 3 * (s * t) := by linarith
    have hst_pos : (0 : ℤ) < s * t := mul_pos (by linarith) (by linarith)
    exact lt_of_mul_lt_mul_right hcancel hst_pos.le
  have hQn_pos : (0 : ℤ) < (k12QRaw n : ℤ) ^ 2 := by rw [hQn_eq]; exact sq_pos_of_pos hQn_pos_raw
  have ht3_pos : (0 : ℤ) < t ^ 3 := pow_pos (by linarith) 3
  have hs3_pos : (0 : ℤ) < s ^ 3 := pow_pos (by linarith) 3
  have hprod : ((k12RRaw m : ℤ) * (k12QRaw n : ℤ) ^ 2) * (s ^ 3 * t ^ 3) <
      ((k12RRaw n : ℤ) * (k12QRaw m : ℤ) ^ 2) * (s ^ 3 * t ^ 3) := by
    have h1 := mul_lt_mul'' hpart1 hpart2 (mul_pos hRm_pos ht3_pos).le (mul_pos hQn_pos hs3_pos).le
    have hL : (k12RRaw m : ℤ) * t ^ 3 * ((k12QRaw n : ℤ) ^ 2 * s ^ 3) =
        ((k12RRaw m : ℤ) * (k12QRaw n : ℤ) ^ 2) * (s ^ 3 * t ^ 3) := by ring
    have hR : (k12RRaw n : ℤ) * s ^ 3 * ((k12QRaw m : ℤ) ^ 2 * t ^ 3) =
        ((k12RRaw n : ℤ) * (k12QRaw m : ℤ) ^ 2) * (s ^ 3 * t ^ 3) := by ring
    linarith
  have hst3 : (0 : ℤ) < s ^ 3 * t ^ 3 := mul_pos hs3_pos ht3_pos
  have hfinal : (k12RRaw m : ℤ) * (k12QRaw n : ℤ) ^ 2 < (k12RRaw n : ℤ) * (k12QRaw m : ℤ) ^ 2 :=
    lt_of_mul_lt_mul_right hprod hst3.le
  exact_mod_cast hfinal

/-- Pure kernel-reducible non-square witness for `blockProd t 12` (`t ≤ 25`). -/
private def checkK12NotSq (t : ℕ) : Bool :=
  let v := p12Fast t
  let s := isqrtLoop v 45 0 (k12QRaw t + 1)
  decide (s * s < v) && decide (v < (s + 1) * (s + 1))

private lemma k12_notSq_small :
    checkTree (fun t => decide (25 < t) || checkK12NotSq t) 5 0 = true := by decide

/-- **Theorem 18.7 (100% Pure-Mathlib Unconditional — Exact `k = 12` Sextic Square-Completion,
Erdős–Selfridge Non-Squareness for `k = 12` & Uniform Square-Root-in-`p` Runge Bound)**:
1. For **EVERY `x : ℕ`**: `81 ∣ blockProd x 12`, `4 * (blockProd x 12 / 81) + k12R4 x = (k12Q6 x) ^ 2`,
   and `0 < k12R4 x`.
2. **Erdős–Selfridge for `k = 12`:** For **EVERY `x y : ℕ`**, `blockProd x 12 ≠ y ^ 2`
   (completing ALL even `k ∈ {4, 6, 8, 10, 12}` alongside Path 15!).
3. **Uniform Square-Root-in-`p` Runge Bound (ZERO `tow_6`, ZERO Baker):**
   For **EVERY** `1 ≤ q < p` and **EVERY** `n < m` with `q ^ 2 * blockProd m 12 = p ^ 2 * blockProd n 12`:
   `q * k12Q6 m < p * k12Q6 n`, `p * (2 * n + 13) ^ 2 < 4020 * (p ^ 2 - q ^ 2)`, AND
   `(2 * n + 13) ^ 2 < 4020 * p`! -/
theorem erdos677_k12_exact_square_completion_runge_and_not_square :
    (∀ x : ℕ, 81 ∣ blockProd x 12 ∧
      4 * (blockProd x 12 / 81) + k12R4 x = (k12Q6 x) ^ 2 ∧ 0 < k12R4 x) ∧
    (∀ x y : ℕ, blockProd x 12 ≠ y ^ 2) ∧
    (∀ {q p n m : ℕ}, 1 ≤ q → q < p → n < m →
      q ^ 2 * blockProd m 12 = p ^ 2 * blockProd n 12 →
      q * k12Q6 m < p * k12Q6 n ∧
      p * (2 * n + 13) ^ 2 < 4020 * (p ^ 2 - q ^ 2) ∧
      (2 * n + 13) ^ 2 < 4020 * p) := by
  have hR4_pos : ∀ x, 0 < k12R4 x := fun x =>
    Nat.div_pos (Nat.le_of_dvd (k12RRaw_pos_and_strictMono.1 x).1 (k12_exact_identity x).2) (by decide)
  refine ⟨fun x => ⟨eightyone_dvd_blockProd_twelve x, (k12_exact_identity x).1, hR4_pos x⟩, ?_, ?_⟩
  · -- Erdős–Selfridge for `k = 12`
    intro x y hsq
    by_cases hx : x ≤ 25
    · have hchk := checkTree_sound _ 5 0 k12_notSq_small x (Nat.zero_le x) (by omega)
      simp only [Bool.or_eq_true, decide_eq_true_eq] at hchk
      have hns := hchk.resolve_left (by omega)
      unfold checkK12NotSq at hns
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hns
      rw [p12Fast_eq_blockProd, hsq] at hns
      set s := isqrtLoop (y ^ 2) 45 0 (k12QRaw x + 1)
      have h1 : s < y := by nlinarith [hns.1]
      have h2 : y < s + 1 := by nlinarith [hns.2]
      omega
    · -- `x ≥ 26` (`y = 2x + 13 ≥ 65`, `y^2 ≥ 4225`): `2 * k12Q6 x - 1 > k12R4 x`!
      have h9y : 9 ∣ y := by
        have h81_y2 : 81 ∣ y ^ 2 := hsq ▸ eightyone_dvd_blockProd_twelve x
        have h3y : 3 ∣ y := (Nat.prime_three).dvd_of_dvd_pow (dvd_trans (by decide : 3 ∣ 81) h81_y2)
        rcases h3y with ⟨z, rfl⟩
        have h9_z2 : 9 ∣ z ^ 2 := by
          have : 9 * 9 ∣ 9 * z ^ 2 := by simpa [show (3 * z) ^ 2 = 9 * z ^ 2 by ring] using h81_y2
          exact (Nat.mul_dvd_mul_iff_left (by decide : 0 < 9)).mp this
        have h3z : 3 ∣ z := (Nat.prime_three).dvd_of_dvd_pow (dvd_trans (by decide : 3 ∣ 9) h9_z2)
        rcases h3z with ⟨w, rfl⟩
        exact ⟨w, by ring⟩
      rcases h9y with ⟨w, rfl⟩
      have hid := (k12_exact_identity x).1
      have hv : 4 * (blockProd x 12 / 81) = (2 * w) ^ 2 := by
        rw [hsq, show (9 * w) ^ 2 = 81 * w ^ 2 by ring,
          Nat.mul_div_cancel_left _ (by decide : 0 < 81)]
        ring
      rw [hv] at hid
      have hlt : 2 * w < k12Q6 x := by have := hR4_pos x; nlinarith
      have hgap : 2 * k12Q6 x - 1 ≤ k12R4 x := by
        have hsq_le : (2 * w + 1) ^ 2 ≤ (k12Q6 x) ^ 2 := Nat.pow_le_pow_left hlt 2
        have hpos : 1 ≤ 2 * k12Q6 x := by omega
        zify [hpos] at hsq_le hid ⊢
        nlinarith
      have hQ_raw : 288 * k12Q6 x = k12QRaw x := Nat.mul_div_cancel' (two88_dvd_k12QRaw x)
      have hR_raw : 82944 * k12R4 x = k12RRaw x := Nat.mul_div_cancel' (k12_exact_identity x).2
      have hR_ub : 82944 * k12R4 x < 2223936 * (2 * x + 13) ^ 4 := by
        rw [hR_raw]; exact (k12RRaw_pos_and_strictMono.1 x).2
      have hQ_lb : 965 * (2 * x + 13) ^ 6 ≤ 1000 * (288 * k12Q6 x) := by
        rw [hQ_raw]; unfold k12QRaw; dsimp only
        have h65 : 65 ≤ 2 * x + 13 := by omega
        exact k12QRaw_lower_965 (2 * x + 13)
          (le_trans (by decide : 4225 ≤ 65 ^ 2) (Nat.pow_le_pow_left h65 2))
      generalize hyn_def : 2 * x + 13 = yn at hR_ub hQ_lb
      have hyn : 65 ≤ yn := by omega
      have ht_ge : 4225 ≤ yn ^ 2 := le_trans (by decide : 4225 ≤ 65 ^ 2) (Nat.pow_le_pow_left hyn 2)
      have hstep1 : 1000 * (82944 * k12R4 x) < 2223936000 * yn ^ 4 := by
        have := Nat.mul_lt_mul_of_pos_left hR_ub (by decide : 0 < 1000)
        linarith only [this]
      have hstep2 : 555840 * yn ^ 6 ≤ 1000 * (82944 * (2 * k12Q6 x)) := by
        have h1 : 1000 * (82944 * (2 * k12Q6 x)) = 576 * (1000 * (288 * k12Q6 x)) := by ring
        have h2 : 555840 * yn ^ 6 = 576 * (965 * yn ^ 6) := by ring
        rw [h1, h2]; exact Nat.mul_le_mul_left 576 hQ_lb
      have hyn4_pos : 0 < yn ^ 4 := pow_pos (by omega) 4
      have hstep3 : 2223936000 * yn ^ 4 + 82944000 < 555840 * yn ^ 6 := by
        have hlin : 2223936000 + 82944000 < 555840 * yn ^ 2 := by omega
        have hmul := Nat.mul_lt_mul_of_pos_right hlin hyn4_pos
        have hL : 2223936000 * yn ^ 4 + 82944000 ≤ (2223936000 + 82944000) * yn ^ 4 := by
          have h1 : 82944000 ≤ 82944000 * yn ^ 4 := Nat.le_mul_of_pos_right _ hyn4_pos
          have h2 : (2223936000 + 82944000) * yn ^ 4 = 2223936000 * yn ^ 4 + 82944000 * yn ^ 4 := by ring
          omega
        have hR : 555840 * yn ^ 2 * yn ^ 4 = 555840 * yn ^ 6 := by ring
        linarith only [hmul, hL, hR]
      have hstep4 : 1000 * (82944 * (2 * k12Q6 x - 1)) + 82944000 = 1000 * (82944 * (2 * k12Q6 x)) := by
        have : 1 ≤ 2 * k12Q6 x := by omega
        zify [this]; ring
      have hstep5 : 1000 * (82944 * (2 * k12Q6 x - 1)) ≤ 1000 * (82944 * k12R4 x) :=
        Nat.mul_le_mul_left 1000 (Nat.mul_le_mul_left 82944 hgap)
      linarith only [hstep1, hstep2, hstep3, hstep4, hstep5]
  · -- Uniform Square-Root-in-`p` Runge bound
    intro q p n m hq hqp hnm heq
    have hId_n := (k12_exact_identity n).1
    have hId_m := (k12_exact_identity m).1
    have h81_n := Nat.mul_div_cancel' (eightyone_dvd_blockProd_twelve n)
    have h81_m := Nat.mul_div_cancel' (eightyone_dvd_blockProd_twelve m)
    have hdiv_eq : q ^ 2 * (blockProd m 12 / 81) = p ^ 2 * (blockProd n 12 / 81) := by
      apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < 81)
      calc
        81 * (q ^ 2 * (blockProd m 12 / 81)) = q ^ 2 * (81 * (blockProd m 12 / 81)) := by ring
        _ = q ^ 2 * blockProd m 12 := by rw [h81_m]
        _ = p ^ 2 * blockProd n 12 := heq
        _ = p ^ 2 * (81 * (blockProd n 12 / 81)) := by rw [h81_n]
        _ = 81 * (p ^ 2 * (blockProd n 12 / 81)) := by ring
    set A := q * k12Q6 m
    set B := p * k12Q6 n
    have hAB_lt : A < B := by
      have hanti := k12_R_div_Q_sq_strictAnti hnm
      have hQpos_n : 0 < k12Q6 n := by
        by_contra h0; have hz : k12Q6 n = 0 := by omega
        rw [hz] at hId_n; have := hR4_pos n; omega
      have hQpos_m : 0 < k12Q6 m := by
        by_contra h0; have hz : k12Q6 m = 0 := by omega
        rw [hz] at hId_m; have := hR4_pos m; omega
      have hprod_eq : A ^ 2 * (4 * (blockProd m 12 / 81) * (k12Q6 n) ^ 2) =
          B ^ 2 * (4 * (blockProd n 12 / 81) * (k12Q6 m) ^ 2) := by
        dsimp only [A, B]
        calc
          (q * k12Q6 m) ^ 2 * (4 * (blockProd m 12 / 81) * (k12Q6 n) ^ 2)
              = 4 * (q ^ 2 * (blockProd m 12 / 81)) * ((k12Q6 m) ^ 2 * (k12Q6 n) ^ 2) := by ring
          _ = 4 * (p ^ 2 * (blockProd n 12 / 81)) * ((k12Q6 m) ^ 2 * (k12Q6 n) ^ 2) := by rw [hdiv_eq]
          _ = (p * k12Q6 n) ^ 2 * (4 * (blockProd n 12 / 81) * (k12Q6 m) ^ 2) := by ring
      have hfac_lt : 4 * (blockProd n 12 / 81) * (k12Q6 m) ^ 2 <
          4 * (blockProd m 12 / 81) * (k12Q6 n) ^ 2 := by
        have h1 : 4 * (blockProd n 12 / 81) * (k12Q6 m) ^ 2 + k12R4 n * (k12Q6 m) ^ 2 =
            (k12Q6 n) ^ 2 * (k12Q6 m) ^ 2 := by rw [← add_mul, hId_n]
        have h2 : 4 * (blockProd m 12 / 81) * (k12Q6 n) ^ 2 + k12R4 m * (k12Q6 n) ^ 2 =
            (k12Q6 n) ^ 2 * (k12Q6 m) ^ 2 := by rw [← add_mul, hId_m]; ring
        omega
      have hA2_pos : 0 < A ^ 2 := pow_pos (Nat.mul_pos (by omega) hQpos_m) 2
      have hsq_lt : A ^ 2 < B ^ 2 := by
        by_contra hge
        push Not at hge
        have hstrict : B ^ 2 * (4 * (blockProd n 12 / 81) * (k12Q6 m) ^ 2) <
            A ^ 2 * (4 * (blockProd m 12 / 81) * (k12Q6 n) ^ 2) :=
          lt_of_le_of_lt (Nat.mul_le_mul_right _ hge) (Nat.mul_lt_mul_of_pos_left hfac_lt hA2_pos)
        omega
      nlinarith only [hsq_lt]
    have hbd1 : p * (2 * n + 13) ^ 2 < 4020 * (p ^ 2 - q ^ 2) := by
      by_contra hge
      push Not at hge
      have hp_lt : p < p ^ 2 - q ^ 2 := by
        have hsub : p ^ 2 - q ^ 2 = (p - q) * (p + q) := by
          zify [le_of_lt hqp, Nat.pow_le_pow_left hqp.le 2]; ring
        rw [hsub]
        calc
          p = 1 * p := (one_mul p).symm
          _ ≤ (p - q) * p := Nat.mul_le_mul_right p (by omega)
          _ < (p - q) * (p + q) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
      have hyn2_ge : 4020 < (2 * n + 13) ^ 2 := by
        by_contra hle
        push Not at hle
        have h1 : p * (2 * n + 13) ^ 2 ≤ p * 4020 := Nat.mul_le_mul_left p hle
        have h2 : p * 4020 < (p ^ 2 - q ^ 2) * 4020 := Nat.mul_lt_mul_of_pos_right hp_lt (by decide)
        have h3 : p * (2 * n + 13) ^ 2 < 4020 * (p ^ 2 - q ^ 2) := by
          rw [mul_comm 4020]; exact lt_of_le_of_lt h1 h2
        exact absurd h3 (not_lt.mpr hge)
      have hR_mono : k12R4 n < k12R4 m := by
        apply Nat.lt_of_mul_lt_mul_left (a := 82944)
        have hRn : 82944 * k12R4 n = k12RRaw n := Nat.mul_div_cancel' (k12_exact_identity n).2
        have hRm : 82944 * k12R4 m = k12RRaw m := Nat.mul_div_cancel' (k12_exact_identity m).2
        rw [hRn, hRm]
        exact k12RRaw_pos_and_strictMono.2 n m hnm
      have hA2_eq : A ^ 2 = q ^ 2 * (4 * (blockProd m 12 / 81)) + q ^ 2 * k12R4 m := by
        dsimp only [A]; rw [mul_pow, ← hId_m, mul_add]
      have hB2_eq : B ^ 2 = p ^ 2 * (4 * (blockProd n 12 / 81)) + p ^ 2 * k12R4 n := by
        dsimp only [B]; rw [mul_pow, ← hId_n, mul_add]
      have hmain_eq : q ^ 2 * (4 * (blockProd m 12 / 81)) = p ^ 2 * (4 * (blockProd n 12 / 81)) := by
        calc
          q ^ 2 * (4 * (blockProd m 12 / 81)) = 4 * (q ^ 2 * (blockProd m 12 / 81)) := by ring
          _ = 4 * (p ^ 2 * (blockProd n 12 / 81)) := by rw [hdiv_eq]
          _ = p ^ 2 * (4 * (blockProd n 12 / 81)) := by ring
      have hB2_sub : B ^ 2 - A ^ 2 = p ^ 2 * k12R4 n - q ^ 2 * k12R4 m := by omega
      have hgap : 2 * B - 1 ≤ (p ^ 2 - q ^ 2) * k12R4 n := by
        have h1 : 2 * B - 1 ≤ B ^ 2 - A ^ 2 := by
          have hA1 : A ≤ B - 1 := by omega
          have hsq_le : A ^ 2 ≤ (B - 1) ^ 2 := Nat.pow_le_pow_left hA1 2
          have hB1 : 1 ≤ B := by omega
          have h2B1 : 1 ≤ 2 * B := by omega
          have hid_B : (B - 1) ^ 2 + (2 * B - 1) = B ^ 2 := by zify [hB1, h2B1]; ring
          omega
        have h2 : p ^ 2 * k12R4 n - q ^ 2 * k12R4 m ≤ (p ^ 2 - q ^ 2) * k12R4 n := by
          have hqR : q ^ 2 * k12R4 n ≤ q ^ 2 * k12R4 m := Nat.mul_le_mul_left _ hR_mono.le
          have hdist : (p ^ 2 - q ^ 2) * k12R4 n = p ^ 2 * k12R4 n - q ^ 2 * k12R4 n :=
            Nat.sub_mul _ _ _
          rw [hdist]
          exact Nat.sub_le_sub_left hqR _
        omega
      have hQ_raw : 288 * k12Q6 n = k12QRaw n := Nat.mul_div_cancel' (two88_dvd_k12QRaw n)
      have hR_raw : 82944 * k12R4 n = k12RRaw n := Nat.mul_div_cancel' (k12_exact_identity n).2
      have hQ_lb : 964 * (2 * n + 13) ^ 6 ≤ 1000 * (288 * k12Q6 n) := by
        rw [hQ_raw]; unfold k12QRaw; dsimp only
        exact k12QRaw_lower_964 (2 * n + 13) (by omega)
      have hR_ub : 82944 * k12R4 n < 2223936 * (2 * n + 13) ^ 4 := by
        rw [hR_raw]; exact (k12RRaw_pos_and_strictMono.1 n).2
      generalize hyn_def : 2 * n + 13 = yn at hge hyn2_ge hQ_lb hR_ub
      have hstep_rhs : 1000 * 82944 * ((p ^ 2 - q ^ 2) * k12R4 n) <
          2223936000 * (p ^ 2 - q ^ 2) * yn ^ 4 := by
        have h1 : 1000 * 82944 * ((p ^ 2 - q ^ 2) * k12R4 n) =
            1000 * (p ^ 2 - q ^ 2) * (82944 * k12R4 n) := by ring
        rw [h1]
        have h2 := Nat.mul_lt_mul_of_pos_left hR_ub (show 0 < 1000 * (p ^ 2 - q ^ 2) by omega)
        linarith only [h2]
      have hstep_lhs : 555264 * (p * yn ^ 2) * yn ^ 4 ≤
          1000 * 82944 * (2 * B - 1) + 82944000 := by
        have hB1 : 1 ≤ 2 * B := by
          have hQn_pos : 0 < k12Q6 n := by
            by_contra h0; have hz : k12Q6 n = 0 := by omega
            rw [hz] at hId_n; have := hR4_pos n; omega
          have hB_pos : 0 < B := Nat.mul_pos (by omega) hQn_pos
          omega
        have h1 : 1000 * 82944 * (2 * B - 1) + 82944000 = 576 * p * (1000 * (288 * k12Q6 n)) := by
          zify [hB1]; dsimp only [B]; push_cast; ring
        rw [h1]
        have h2 := Nat.mul_le_mul_left (576 * p) hQ_lb
        have hL : 555264 * (p * yn ^ 2) * yn ^ 4 = 576 * p * (964 * yn ^ 6) := by ring
        rw [hL]; exact h2
      have hstep_ge : 2232161280 * (p ^ 2 - q ^ 2) * yn ^ 4 ≤ 555264 * (p * yn ^ 2) * yn ^ 4 := by
        have h1 : 2232161280 * (p ^ 2 - q ^ 2) * yn ^ 4 =
            555264 * (4020 * (p ^ 2 - q ^ 2)) * yn ^ 4 := by ring
        rw [h1]
        exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hge)
      have hgap_scale := Nat.mul_le_mul_left (1000 * 82944) hgap
      have hyn4 : 16160400 < yn ^ 4 := by
        have hsq : yn ^ 4 = yn ^ 2 * yn ^ 2 := by ring
        rw [hsq]; exact lt_of_lt_of_le (by decide : 16160400 < 4021 * 4021)
          (Nat.mul_le_mul (by omega) (by omega))
      have hp2q2 : 1 ≤ p ^ 2 - q ^ 2 := by omega
      have hsurplus : 82944000 < 8225280 * (p ^ 2 - q ^ 2) * yn ^ 4 := by
        have h1 : 8225280 * 1 * 16160400 < 8225280 * (p ^ 2 - q ^ 2) * yn ^ 4 := by
          have ha : 8225280 ≤ 8225280 * (p ^ 2 - q ^ 2) := Nat.le_mul_of_pos_right _ hp2q2
          exact lt_of_le_of_lt (Nat.mul_le_mul_right _ ha)
            (Nat.mul_lt_mul_of_pos_left hyn4 (by omega))
        omega
      linarith only [hstep_rhs, hstep_lhs, hstep_ge, hgap_scale, hsurplus]
    have hbd2 : (2 * n + 13) ^ 2 < 4020 * p := by
      apply Nat.lt_of_mul_lt_mul_left (a := p)
      have hq2_pos : 0 < q ^ 2 := pow_pos (by omega) 2
      have hq2_le : q ^ 2 ≤ p ^ 2 := Nat.pow_le_pow_left hqp.le 2
      have hsub_lt : p ^ 2 - q ^ 2 < p ^ 2 := by omega
      have h2 : 4020 * (p ^ 2 - q ^ 2) < 4020 * p ^ 2 := Nat.mul_lt_mul_of_pos_left hsub_lt (by decide)
      have h3 : 4020 * p ^ 2 = p * (4020 * p) := by ring
      linarith only [hbd1, h2, h3]
    exact ⟨hAB_lt, hbd1, hbd2⟩

end PillarII_K10AndK12RungeClosure

/-! ============================================================================
    PILLAR III: EXACT ZONE 4 (`k = 6, 7, 8`) DEFECT-RATIO CATALOGS, COMPLETE
    OVERLAPPING CLASSIFICATIONS, ALL-`n` MONOTONE GAP CLEARANCE (`d ≥ 518,
    1031, 520`) & COMPLETE `k = 7` HEIGHT FLOOR (`n ≥ 20760`, ZERO `set_option`)
    ============================================================================ -/

section PillarIII_Zone4CatalogOverlapGapAndHeight

/-- Pure structurally-recursive Euclidean GCD for kernel `decide` (avoids `Acc.rec` blowup). -/
private def gcdOpt : ℕ → ℕ → ℕ → Option ℕ
  | 0, _, _ => none
  | fuel + 1, a, b => if b == 0 then some a else gcdOpt fuel b (a % b)

private lemma gcdOpt_sound {fuel a b g : ℕ} (h : gcdOpt fuel a b = some g) : g = Nat.gcd a b := by
  induction fuel generalizing a b with
  | zero => simp [gcdOpt] at h
  | succ fuel ih =>
    unfold gcdOpt at h
    by_cases hb : b = 0
    · subst hb; simp only [beq_self_eq_true, ↓reduceIte, Option.some.injEq] at h
      rw [← h, Nat.gcd_zero_right]
    · have hbf : (b == 0) = false := beq_false_of_ne hb
      simp only [hbf, Bool.false_eq_true, ↓reduceIte] at h
      rw [ih h, Nat.gcd_comm, ← Nat.gcd_rec, Nat.gcd_comm]

/-- Pure structurally-recursive block LCM for kernel `decide` (`blockLcmOpt n k = some (blockLcm n k)`). -/
private def blockLcmOpt (n : ℕ) : ℕ → Option ℕ
  | 0 => some 1
  | k + 1 =>
      match blockLcmOpt n k with
      | none => none
      | some l =>
          match gcdOpt 60 l (n + k + 1) with
          | none => none
          | some g => some (l * (n + k + 1) / g)

private lemma blockLcmOpt_sound {n k l : ℕ} (h : blockLcmOpt n k = some l) : l = blockLcm n k := by
  induction k generalizing l with
  | zero =>
    unfold blockLcmOpt at h; simp only [Option.some.injEq] at h
    rw [← h]; unfold blockLcm; simp
  | succ m ih =>
    unfold blockLcmOpt at h
    cases h1 : blockLcmOpt n m with
    | none => rw [h1] at h; cases h
    | some l0 =>
      rw [h1] at h; dsimp only at h
      cases h2 : gcdOpt 60 l0 (n + m + 1) with
      | none => rw [h2] at h; dsimp only at h; cases h
      | some g =>
        rw [h2] at h; dsimp only at h; simp only [Option.some.injEq] at h
        have hl0 := ih h1
        have hg := gcdOpt_sound h2
        have hset : Finset.Icc (n + 1) (n + (m + 1)) =
            insert (n + m + 1) (Finset.Icc (n + 1) (n + m)) := by
          ext z; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
        unfold blockLcm at hl0 ⊢
        rw [hset, Finset.lcm_insert]
        change l = Nat.lcm (n + m + 1) ((Finset.Icc (n + 1) (n + m)).lcm id)
        rw [← hl0, Nat.lcm_comm, ← h, hg]
        rfl

/-- Fast symmetric product formula for `blockProd x 6`. -/
def p6Fast (x : ℕ) : ℕ :=
  let u := (x + 1) * (x + 6)
  u * (u + 4) * (u + 6)

lemma p6Fast_eq_blockProd (x : ℕ) : p6Fast x = blockProd x 6 := by
  unfold p6Fast
  rw [blockProd_eq_range]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, one_mul]
  ring

/-- Fast symmetric product formula for `blockProd x 7`: `y(y² - 1)(y² - 4)(y² - 9)` (`y = x + 4`). -/
def p7Fast (x : ℕ) : ℕ :=
  let y := x + 4
  let s := y * y
  y * (s - 1) * (s - 4) * (s - 9)

lemma p7Fast_eq_blockProd (x : ℕ) : p7Fast x = blockProd x 7 := by
  unfold p7Fast
  dsimp only
  rw [blockProd_eq_range]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, one_mul]
  have h1 : 1 ≤ (x + 4) * (x + 4) := by nlinarith
  have h4 : 4 ≤ (x + 4) * (x + 4) := by nlinarith
  have h9 : 9 ≤ (x + 4) * (x + 4) := by nlinarith
  zify [h1, h4, h9]
  ring

/-- Fast symmetric product formula for `blockProd x 8`. -/
def p8Fast (x : ℕ) : ℕ :=
  let w := (x + 1) * (x + 8)
  w * (w + 6) * (w + 10) * (w + 12)

lemma p8Fast_eq_blockProd (x : ℕ) : p8Fast x = blockProd x 8 := by
  unfold p8Fast
  rw [blockProd_eq_range]
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, one_mul]
  ring

/-- Exact closed-form mod-20 defect quotient `D_6(n) / 12`. -/
def d6Mod20 (r : ℕ) : ℕ :=
  (if r % 4 ≥ 2 then 2 else 1) * (if r % 5 == 4 then 5 else 1)

/-- Exact closed-form mod-60 defect quotient `D_7(n) / 12`. -/
def d7Mod60 (r : ℕ) : ℕ :=
  (if r % 4 == 0 then 1 else if r % 4 == 2 then 2 else 4) *
  (if r % 3 == 2 then 3 else 1) *
  (if r % 5 ≥ 3 then 5 else 1)

/-- Exact closed-form mod-105 defect quotient `D_8(n) / 48`. -/
def d8Mod105 (r : ℕ) : ℕ :=
  (if r % 3 ≥ 1 then 3 else 1) *
  (if r % 5 ≥ 2 then 5 else 1) *
  (if r % 7 == 6 then 7 else 1)

/-- Exact list of all 4 realized `k = 6` reduced defect ratios `(A, B)` (`A < B`, coprime). -/
def ratios6Pairs : List (ℕ × ℕ) := [(1, 2), (2, 5), (1, 5), (1, 10)]

/-- Exact list of all 22 realized `k = 7` reduced defect ratios `(A, B)` (`A < B`, coprime). -/
def ratios7Pairs : List (ℕ × ℕ) :=
  [(5, 6), (4, 5), (3, 4), (2, 3), (3, 5), (1, 2), (5, 12), (2, 5),
   (1, 3), (3, 10), (4, 15), (1, 4), (1, 5), (1, 6), (3, 20), (2, 15),
   (1, 10), (1, 12), (1, 15), (1, 20), (1, 30), (1, 60)]

/-- Exact list of all 13 realized `k = 8` reduced defect ratios `(A, B)` (`A < B`, coprime, ALL odd!). -/
def ratios8Pairs : List (ℕ × ℕ) :=
  [(5, 7), (3, 5), (7, 15), (3, 7), (1, 3), (5, 21), (1, 5),
   (1, 7), (3, 35), (1, 15), (1, 21), (1, 35), (1, 105)]

private def d6Vals : List ℕ := [1, 2, 5, 10]
private def d7Vals : List ℕ := [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60]
private def d8Vals : List ℕ := [1, 3, 5, 7, 15, 21, 35, 105]

private lemma blockDefect_mod_period {k : ℕ} (hk : 1 ≤ k) (n : ℕ) :
    blockDefect n k = blockDefect (n % defectPeriod k) k := by
  have hper := (erdos677_exact_defect_period_and_prime_lock.1 hk).2.2.1
  have hmul : ∀ t r, blockDefect (r + defectPeriod k * t) k = blockDefect r k := by
    intro t
    induction t with
    | zero => intro r; simp
    | succ t ih =>
      intro r
      rw [Nat.mul_succ, ← add_assoc, hper, ih]
  have hdiv : n = n % defectPeriod k + defectPeriod k * (n / defectPeriod k) := by
    rw [add_comm]; exact (Nat.div_add_mod n (defectPeriod k)).symm
  conv_lhs => rw [hdiv]
  exact hmul (n / defectPeriod k) (n % defectPeriod k)

private lemma d6_exact_tree :
    checkTree (fun r => decide (20 ≤ r) ||
      match blockLcmOpt r 6 with
      | none => false
      | some l => decide (p6Fast r / l == 12 * d6Mod20 r) && d6Vals.contains (d6Mod20 r)) 5 0 = true := by
  decide

private lemma d7_exact_tree :
    checkTree (fun r => decide (60 ≤ r) ||
      match blockLcmOpt r 7 with
      | none => false
      | some l => decide (p7Fast r / l == 12 * d7Mod60 r) && d7Vals.contains (d7Mod60 r)) 6 0 = true := by
  decide

private lemma d8_exact_tree :
    checkTree (fun r => decide (105 ≤ r) ||
      match blockLcmOpt r 8 with
      | none => false
      | some l => decide (p8Fast r / l == 48 * d8Mod105 r) && d8Vals.contains (d8Mod105 r)) 7 0 = true := by
  decide

private lemma d6_ratios_closed :
    d6Vals.all (fun a => d6Vals.all (fun b =>
      decide (b ≤ a) ||
        match gcdOpt 20 a b with
        | none => false
        | some g => ratios6Pairs.contains (a / g, b / g))) = true := by decide

private lemma d7_ratios_closed :
    d7Vals.all (fun a => d7Vals.all (fun b =>
      decide (b ≤ a) ||
        match gcdOpt 20 a b with
        | none => false
        | some g => ratios7Pairs.contains (a / g, b / g))) = true := by decide

private lemma d8_ratios_closed :
    d8Vals.all (fun a => d8Vals.all (fun b =>
      decide (b ≤ a) ||
        match gcdOpt 20 a b with
        | none => false
        | some g => ratios8Pairs.contains (a / g, b / g))) = true := by decide

private lemma d6_ratios_min :
    ratios6Pairs.all (fun p => decide (1 ≤ p.1) && decide (2 * p.1 ≤ p.2)) = true := by decide

private lemma d7_ratios_min :
    ratios7Pairs.all (fun p => decide (1 ≤ p.1) && decide (6 * p.1 ≤ 5 * p.2)) = true := by decide

private lemma d8_ratios_min :
    ratios8Pairs.all (fun p => decide (1 ≤ p.1) && decide (7 * p.1 ≤ 5 * p.2) &&
      decide (p.1 % 2 == 1) && decide (p.2 % 2 == 1)) = true := by decide

private lemma reduced_ratio_of_defect {k c n m a b : ℕ} (hk : 1 ≤ k) (_hc : 0 < c)
    (hnm : n < m) (heq : blockLcm n k = blockLcm m k)
    (hn : blockDefect n k = c * a) (hm : blockDefect m k = c * b) :
    let A := a / Nat.gcd a b
    let B := b / Nat.gcd a b
    a < b ∧ Nat.Coprime A B ∧ A * b = B * a ∧ A * blockProd m k = B * blockProd n k := by
  have hP_lt : blockProd n k < blockProd m k := blockProd_strictMono hk hnm
  have hD_lt : blockDefect n k < blockDefect m k := by
    rw [← blockLcm_mul_blockDefect n k, ← blockLcm_mul_blockDefect m k, heq] at hP_lt
    exact Nat.lt_of_mul_lt_mul_left hP_lt
  have hab : a < b := by
    rw [hn, hm] at hD_lt
    exact Nat.lt_of_mul_lt_mul_left hD_lt
  have ha_pos : 0 < a := by
    have := blockDefect_pos n k; rw [hn] at this; exact Nat.pos_of_mul_pos_left this
  set g := Nat.gcd a b
  have hg_pos : 0 < g := Nat.gcd_pos_of_pos_left b ha_pos
  have hga : g ∣ a := Nat.gcd_dvd_left a b
  have hgb : g ∣ b := Nat.gcd_dvd_right a b
  have hcop : Nat.Coprime (a / g) (b / g) := Nat.coprime_div_gcd_div_gcd hg_pos
  have hAb : (a / g) * b = (b / g) * a := by
    apply Nat.eq_of_mul_eq_mul_left hg_pos
    calc
      g * (a / g * b) = (g * (a / g)) * b := by ring
      _ = a * b := by rw [Nat.mul_div_cancel' hga]
      _ = (g * (b / g)) * a := by rw [Nat.mul_div_cancel' hgb]; ring
      _ = g * (b / g * a) := by ring
  have hP : (a / g) * blockProd m k = (b / g) * blockProd n k := by
    rw [← blockLcm_mul_blockDefect m k, ← blockLcm_mul_blockDefect n k, heq, hn, hm]
    calc
      a / g * (blockLcm m k * (c * b)) = blockLcm m k * c * ((a / g) * b) := by ring
      _ = blockLcm m k * c * ((b / g) * a) := by rw [hAb]
      _ = b / g * (blockLcm m k * (c * a)) := by ring
  exact ⟨hab, hcop, hAb, hP⟩

/-- **Theorem 18.8 (100% Pure-Mathlib Unconditional — Exact Closed-Form Periodic Defect Formulas
& Complete Reduced-Ratio Catalogs for Zone 4 `k = 6, 7, 8`)**:
1. For **ALL `n : ℕ`**:
   - `blockDefect n 6 = 12 * d6Mod20 (n % 20)` (`4` values `{1, 2, 5, 10}`),
   - `blockDefect n 7 = 12 * d7Mod60 (n % 60)` (`12` values `{1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60}`),
   - `blockDefect n 8 = 48 * d8Mod105 (n % 105)` (`8` odd values `{1, 3, 5, 7, 15, 21, 35, 105}`).
2. For **EVERY** collision `blockLcm n k = blockLcm m k` (`n < m`):
   - `k = 6`: realizes one of the **4** reduced ratios `p ∈ ratios6Pairs`, with `2 * blockProd n 6 ≤ blockProd m 6`.
   - `k = 7`: realizes one of the **22** reduced coprime ratios `p ∈ ratios7Pairs`, with
     `6 * blockProd n 7 ≤ 5 * blockProd m 7`.
   - `k = 8`: realizes one of the **13** odd reduced ratios `p ∈ ratios8Pairs` (`2 ∤ A ∧ 2 ∤ B`),
     with `7 * blockProd n 8 ≤ 5 * blockProd m 8`! -/
theorem erdos677_k6_k7_k8_exact_defect_and_ratio_catalog :
    (∀ n : ℕ, blockDefect n 6 = 12 * d6Mod20 (n % 20) ∧ d6Mod20 (n % 20) ∈ d6Vals) ∧
    (∀ n : ℕ, blockDefect n 7 = 12 * d7Mod60 (n % 60) ∧ d7Mod60 (n % 60) ∈ d7Vals) ∧
    (∀ n : ℕ, blockDefect n 8 = 48 * d8Mod105 (n % 105) ∧ d8Mod105 (n % 105) ∈ d8Vals) ∧
    (∀ n m, n < m → blockLcm n 6 = blockLcm m 6 →
      ∃ p ∈ ratios6Pairs, p.1 * blockProd m 6 = p.2 * blockProd n 6 ∧
        p.1 * d6Mod20 (m % 20) = p.2 * d6Mod20 (n % 20) ∧ 2 * blockProd n 6 ≤ blockProd m 6) ∧
    (∀ n m, n < m → blockLcm n 7 = blockLcm m 7 →
      ∃ p ∈ ratios7Pairs, Nat.Coprime p.1 p.2 ∧
        p.1 * blockProd m 7 = p.2 * blockProd n 7 ∧
        p.1 * d7Mod60 (m % 60) = p.2 * d7Mod60 (n % 60) ∧ 6 * blockProd n 7 ≤ 5 * blockProd m 7) ∧
    (∀ n m, n < m → blockLcm n 8 = blockLcm m 8 →
      ∃ p ∈ ratios8Pairs, p.1 % 2 = 1 ∧ p.2 % 2 = 1 ∧
        p.1 * blockProd m 8 = p.2 * blockProd n 8 ∧
        p.1 * d8Mod105 (m % 105) = p.2 * d8Mod105 (n % 105) ∧ 7 * blockProd n 8 ≤ 5 * blockProd m 8) := by
  have hQ6 : defectPeriod 6 = 20 := erdos677_exact_defect_period_and_prime_lock.2.2.1
  have hQ7 : defectPeriod 7 = 60 := erdos677_exact_defect_period_and_prime_lock.2.2.2.1
  have hQ8 : defectPeriod 8 = 105 := erdos677_exact_defect_period_and_prime_lock.2.2.2.2.1
  have hd6 : ∀ n, blockDefect n 6 = 12 * d6Mod20 (n % 20) ∧ d6Mod20 (n % 20) ∈ d6Vals := by
    intro n
    have hper := blockDefect_mod_period (k := 6) (by decide) n
    rw [hQ6] at hper
    have hr_lt : n % 20 < 20 := Nat.mod_lt n (by decide)
    have hchk := checkTree_sound _ 5 0 d6_exact_tree (n % 20) (Nat.zero_le _) (by omega)
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hchk
    have hres := hchk.resolve_left (by omega)
    cases hl : blockLcmOpt (n % 20) 6 with
    | none => rw [hl] at hres; cases hres
    | some l =>
      rw [hl] at hres
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hres
      rw [hper]; unfold blockDefect
      rw [← p6Fast_eq_blockProd, ← blockLcmOpt_sound hl]
      exact ⟨hres.1, List.contains_iff_mem.mp hres.2⟩
  have hd7 : ∀ n, blockDefect n 7 = 12 * d7Mod60 (n % 60) ∧ d7Mod60 (n % 60) ∈ d7Vals := by
    intro n
    have hper := blockDefect_mod_period (k := 7) (by decide) n
    rw [hQ7] at hper
    have hr_lt : n % 60 < 60 := Nat.mod_lt n (by decide)
    have hchk := checkTree_sound _ 6 0 d7_exact_tree (n % 60) (Nat.zero_le _) (by omega)
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hchk
    have hres := hchk.resolve_left (by omega)
    cases hl : blockLcmOpt (n % 60) 7 with
    | none => rw [hl] at hres; cases hres
    | some l =>
      rw [hl] at hres
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hres
      rw [hper]; unfold blockDefect
      rw [← p7Fast_eq_blockProd, ← blockLcmOpt_sound hl]
      exact ⟨hres.1, List.contains_iff_mem.mp hres.2⟩
  have hd8 : ∀ n, blockDefect n 8 = 48 * d8Mod105 (n % 105) ∧ d8Mod105 (n % 105) ∈ d8Vals := by
    intro n
    have hper := blockDefect_mod_period (k := 8) (by decide) n
    rw [hQ8] at hper
    have hr_lt : n % 105 < 105 := Nat.mod_lt n (by decide)
    have hchk := checkTree_sound _ 7 0 d8_exact_tree (n % 105) (Nat.zero_le _) (by omega)
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hchk
    have hres := hchk.resolve_left (by omega)
    cases hl : blockLcmOpt (n % 105) 8 with
    | none => rw [hl] at hres; cases hres
    | some l =>
      rw [hl] at hres
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hres
      rw [hper]; unfold blockDefect
      rw [← p8Fast_eq_blockProd, ← blockLcmOpt_sound hl]
      exact ⟨hres.1, List.contains_iff_mem.mp hres.2⟩
  refine ⟨hd6, hd7, hd8, ?_, ?_, ?_⟩
  · intro n m hnm heq
    obtain ⟨hab, _, hAb, hP⟩ := reduced_ratio_of_defect (by decide) (by decide : 0 < 12) hnm heq
      (hd6 n).1 (hd6 m).1
    have hcl := List.all_eq_true.mp (List.all_eq_true.mp d6_ratios_closed _ (hd6 n).2) _ (hd6 m).2
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hcl
    have hcl2 := hcl.resolve_left (by omega)
    have hmem_p : (d6Mod20 (n % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20)),
        d6Mod20 (m % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20))) ∈ ratios6Pairs := by
      cases hg : gcdOpt 20 (d6Mod20 (n % 20)) (d6Mod20 (m % 20)) with
      | none => rw [hg] at hcl2; cases hcl2
      | some g => rw [hg] at hcl2; rw [← gcdOpt_sound hg]; exact List.contains_iff_mem.mp hcl2
    have hmin := List.all_eq_true.mp d6_ratios_min _ hmem_p
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hmin
    refine ⟨_, hmem_p, hP, hAb, ?_⟩
    have h1 : 2 * (d6Mod20 (n % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20))) * blockProd n 6 ≤
        (d6Mod20 (m % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20))) * blockProd n 6 :=
      Nat.mul_le_mul_right _ hmin.2
    rw [← hP] at h1
    have h2 : (d6Mod20 (n % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20))) * (2 * blockProd n 6) ≤
        (d6Mod20 (n % 20) / Nat.gcd (d6Mod20 (n % 20)) (d6Mod20 (m % 20))) * blockProd m 6 := by
      linarith only [h1]
    exact Nat.le_of_mul_le_mul_left h2 hmin.1
  · intro n m hnm heq
    obtain ⟨hab, hcop, hAb, hP⟩ := reduced_ratio_of_defect (by decide) (by decide : 0 < 12) hnm heq
      (hd7 n).1 (hd7 m).1
    have hcl := List.all_eq_true.mp (List.all_eq_true.mp d7_ratios_closed _ (hd7 n).2) _ (hd7 m).2
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hcl
    have hcl2 := hcl.resolve_left (by omega)
    have hmem_p : (d7Mod60 (n % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60)),
        d7Mod60 (m % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60))) ∈ ratios7Pairs := by
      cases hg : gcdOpt 20 (d7Mod60 (n % 60)) (d7Mod60 (m % 60)) with
      | none => rw [hg] at hcl2; cases hcl2
      | some g => rw [hg] at hcl2; rw [← gcdOpt_sound hg]; exact List.contains_iff_mem.mp hcl2
    have hmin := List.all_eq_true.mp d7_ratios_min _ hmem_p
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hmin
    refine ⟨_, hmem_p, hcop, hP, hAb, ?_⟩
    have h1 : 6 * (d7Mod60 (n % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60))) * blockProd n 7 ≤
        5 * (d7Mod60 (m % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60))) * blockProd n 7 :=
      Nat.mul_le_mul_right _ hmin.2
    have h2 : (d7Mod60 (n % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60))) * (6 * blockProd n 7) ≤
        (d7Mod60 (n % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60))) * (5 * blockProd m 7) := by
      have hP5 : 5 * (d7Mod60 (n % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60)) * blockProd m 7) =
          5 * (d7Mod60 (m % 60) / Nat.gcd (d7Mod60 (n % 60)) (d7Mod60 (m % 60)) * blockProd n 7) :=
        congrArg (5 * ·) hP
      linarith only [h1, hP5]
    exact Nat.le_of_mul_le_mul_left h2 hmin.1
  · intro n m hnm heq
    obtain ⟨hab, _, hAb, hP⟩ := reduced_ratio_of_defect (by decide) (by decide : 0 < 48) hnm heq
      (hd8 n).1 (hd8 m).1
    have hcl := List.all_eq_true.mp (List.all_eq_true.mp d8_ratios_closed _ (hd8 n).2) _ (hd8 m).2
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hcl
    have hcl2 := hcl.resolve_left (by omega)
    have hmem_p : (d8Mod105 (n % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105)),
        d8Mod105 (m % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105))) ∈ ratios8Pairs := by
      cases hg : gcdOpt 20 (d8Mod105 (n % 105)) (d8Mod105 (m % 105)) with
      | none => rw [hg] at hcl2; cases hcl2
      | some g => rw [hg] at hcl2; rw [← gcdOpt_sound hg]; exact List.contains_iff_mem.mp hcl2
    have hmin := List.all_eq_true.mp d8_ratios_min _ hmem_p
    simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hmin
    refine ⟨_, hmem_p, hmin.1.2, hmin.2, hP, hAb, ?_⟩
    have h1 : 7 * (d8Mod105 (n % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105))) * blockProd n 8 ≤
        5 * (d8Mod105 (m % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105))) * blockProd n 8 :=
      Nat.mul_le_mul_right _ hmin.1.1.2
    have h2 : (d8Mod105 (n % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105))) * (7 * blockProd n 8) ≤
        (d8Mod105 (n % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105))) * (5 * blockProd m 8) := by
      have hP5 : 5 * (d8Mod105 (n % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105)) * blockProd m 8) =
          5 * (d8Mod105 (m % 105) / Nat.gcd (d8Mod105 (n % 105)) (d8Mod105 (m % 105)) * blockProd n 8) :=
        congrArg (5 * ·) hP
      linarith only [h1, hP5]
    exact Nat.le_of_mul_le_mul_left h2 hmin.1.1.1

/-- Universal monotone ratio-squeezing upper bound on `n` for overlapping collisions (`d ≤ dMax`). -/
private lemma ratio_squeeze_upper_bound {k dMax A B nHi n : ℕ} (_hA : 1 ≤ A) (hB : 1 ≤ B)
    (hcut : A * (nHi + 1 + dMax) ^ k ≤ B * (nHi + 1) ^ k)
    (hsq : B * (n + 1) ^ k < A * (n + 1 + dMax) ^ k) : n < nHi := by
  by_contra hge
  push Not at hge
  have hlin : (n + 1 + dMax) * (nHi + 1) ≤ (nHi + 1 + dMax) * (n + 1) := by nlinarith
  have hpow : (n + 1 + dMax) ^ k * (nHi + 1) ^ k ≤ (nHi + 1 + dMax) ^ k * (n + 1) ^ k := by
    rw [← mul_pow, ← mul_pow]; exact Nat.pow_le_pow_left hlin k
  have h1 : A * B * ((n + 1 + dMax) ^ k * (nHi + 1) ^ k) ≤
      A * B * ((nHi + 1 + dMax) ^ k * (n + 1) ^ k) := Nat.mul_le_mul_left (A * B) hpow
  have h2 : B * (n + 1) ^ k * (A * (nHi + 1 + dMax) ^ k) <
      A * (n + 1 + dMax) ^ k * (B * (nHi + 1) ^ k) := by
    have hpos : 0 < B * (nHi + 1) ^ k := Nat.mul_pos hB (pow_pos (by omega) k)
    have ha : B * (n + 1) ^ k * (A * (nHi + 1 + dMax) ^ k) ≤
        B * (n + 1) ^ k * (B * (nHi + 1) ^ k) := Nat.mul_le_mul_left _ hcut
    have hb : B * (n + 1) ^ k * (B * (nHi + 1) ^ k) <
        A * (n + 1 + dMax) ^ k * (B * (nHi + 1) ^ k) := Nat.mul_lt_mul_of_pos_right hsq hpos
    exact lt_of_le_of_lt ha hb
  have hL : B * (n + 1) ^ k * (A * (nHi + 1 + dMax) ^ k) =
      A * B * ((nHi + 1 + dMax) ^ k * (n + 1) ^ k) := by ring
  have hR : A * (n + 1 + dMax) ^ k * (B * (nHi + 1) ^ k) =
      A * B * ((n + 1 + dMax) ^ k * (nHi + 1) ^ k) := by ring
  rw [hL, hR] at h2
  exact absurd (lt_of_lt_of_le h2 h1) (lt_irrefl _)

/-- Universal monotone ratio-squeezing lower bound on `n` for large gaps (`d0 ≤ d`). -/
private lemma ratio_squeeze_lower_bound {k d0 A B nLo n : ℕ} (hA : 1 ≤ A) (_hB : 1 ≤ B)
    (hnLo : 1 ≤ nLo) (hcut : B * (nLo - 1 + k) ^ k ≤ A * (nLo - 1 + k + d0) ^ k)
    (hsq : A * (n + k + d0) ^ k < B * (n + k) ^ k) : nLo ≤ n := by
  by_contra hlt
  push Not at hlt
  set u := nLo - 1
  have hnu : n ≤ u := by omega
  have hlin : (u + k + d0) * (n + k) ≤ (n + k + d0) * (u + k) := by nlinarith
  have hpow : (u + k + d0) ^ k * (n + k) ^ k ≤ (n + k + d0) ^ k * (u + k) ^ k := by
    rw [← mul_pow, ← mul_pow]; exact Nat.pow_le_pow_left hlin k
  have h1 : A * B * ((u + k + d0) ^ k * (n + k) ^ k) ≤
      A * B * ((n + k + d0) ^ k * (u + k) ^ k) := Nat.mul_le_mul_left (A * B) hpow
  have h2 : A * (n + k + d0) ^ k * (B * (u + k) ^ k) <
      B * (n + k) ^ k * (A * (u + k + d0) ^ k) := by
    have hpos : 0 < A * (u + k + d0) ^ k := by
      by_cases hz : u + k + d0 = 0
      · have hk0 : k = 0 := by omega
        subst hk0; simp; omega
      · exact Nat.mul_pos hA (pow_pos (by omega) k)
    have ha : A * (n + k + d0) ^ k * (B * (u + k) ^ k) ≤
        A * (n + k + d0) ^ k * (A * (u + k + d0) ^ k) := Nat.mul_le_mul_left _ hcut
    have hb : A * (n + k + d0) ^ k * (A * (u + k + d0) ^ k) <
        B * (n + k) ^ k * (A * (u + k + d0) ^ k) := Nat.mul_lt_mul_of_pos_right hsq hpos
    exact lt_of_le_of_lt ha hb
  have hL : A * (n + k + d0) ^ k * (B * (u + k) ^ k) =
      A * B * ((n + k + d0) ^ k * (u + k) ^ k) := by ring
  have hR : B * (n + k) ^ k * (A * (u + k + d0) ^ k) =
      A * B * ((u + k + d0) ^ k * (n + k) ^ k) := by ring
  rw [hL, hR] at h2
  exact absurd (lt_of_lt_of_le h2 h1) (lt_irrefl _)

private def isKnownOv6 (n m : ℕ) : Bool :=
  (n == 3 && m == 4) || (n == 5 && m == 6) || (n == 13 && m == 15)

private def isKnownOv7 (n m : ℕ) : Bool :=
  (n == 2 && m == 3) || (n == 4 && m == 5) || (n == 6 && m == 7) ||
  (n == 13 && m == 14) || (n == 20 && m == 21) || (n == 27 && m == 28) || (n == 34 && m == 35)

private def isKnownOv8 (n m : ℕ) : Bool :=
  (n == 1 && m == 2) || (n == 3 && m == 4) || (n == 5 && m == 6) ||
  (n == 5 && m == 7) || (n == 6 && m == 7) || (n == 11 && m == 12) || (n == 19 && m == 20)

private def checkOvAt (k : ℕ) (isKnown : ℕ → ℕ → Bool) (n : ℕ) : Bool :=
  match blockLcmOpt n k with
  | none => false
  | some ln =>
    (List.range (k - 1)).all fun i =>
      let d := i + 1
      match blockLcmOpt (n + d) k with
      | none => false
      | some lm => (ln == lm) == isKnown n (n + d)

private lemma ov6_tree : checkTree (checkOvAt 6 isKnownOv6) 6 0 = true := by decide
private lemma ov7_tree : checkTree (checkOvAt 7 isKnownOv7) 8 0 = true := by decide
private lemma ov8_tree : checkTree (checkOvAt 8 isKnownOv8) 8 0 = true := by decide

private lemma ov_extract {k n m : ℕ} {isKnown : ℕ → ℕ → Bool}
    (hnm : n < m) (hmnk : m < n + k) (hchk : checkOvAt k isKnown n = true) :
    (blockLcm n k = blockLcm m k) ↔ isKnown n m = true := by
  unfold checkOvAt at hchk
  cases hln : blockLcmOpt n k with
  | none => rw [hln] at hchk; cases hchk
  | some ln =>
    rw [hln] at hchk
    have hmem : m - n - 1 ∈ List.range (k - 1) := List.mem_range.mpr (by omega)
    have h1 := List.all_eq_true.mp hchk (m - n - 1) hmem
    have hm_eq : n + (m - n - 1 + 1) = m := by omega
    dsimp only at h1
    rw [hm_eq] at h1
    cases hlm : blockLcmOpt m k with
    | none => rw [hlm] at h1; cases h1
    | some lm =>
      rw [hlm] at h1
      rw [blockLcmOpt_sound hln, blockLcmOpt_sound hlm] at h1
      simp only [beq_iff_eq] at h1
      constructor
      · intro heq; rw [← h1]; exact beq_iff_eq.mpr heq
      · intro hk; exact beq_iff_eq.mp (by rw [h1]; exact hk)

private lemma blockLcm_eq_of_opt {n m k : ℕ}
    (h : (match blockLcmOpt n k, blockLcmOpt m k with
      | some l1, some l2 => l1 == l2
      | _, _ => false) = true) : blockLcm n k = blockLcm m k := by
  cases h1 : blockLcmOpt n k with
  | none => rw [h1] at h; cases h
  | some l1 =>
    cases h2 : blockLcmOpt m k with
    | none => rw [h1, h2] at h; cases h
    | some l2 =>
      rw [h1, h2] at h; simp only [beq_iff_eq] at h
      rw [← blockLcmOpt_sound h1, ← blockLcmOpt_sound h2, h]

/-- **Theorem 18.9 (100% Pure-Mathlib Unconditional — Complete All-`n` Classification of
Overlapping Erdős #677 Collisions `n < m < n + k` for `k = 6, 7, 8`)**:
Across **ALL `n < m ∈ ℕ`** with `m < n + k`:
1. `k = 6`: `blockLcm n 6 = blockLcm m 6` iff `(n, m) ∈ {(3, 4), (5, 6), (13, 15)}` (3 pairs).
2. `k = 7`: `blockLcm n 7 = blockLcm m 7` iff `(n, m) ∈ {(2, 3), (4, 5), (6, 7), (13, 14), (20, 21), (27, 28), (34, 35)}` (7 pairs).
3. `k = 8`: `blockLcm n 8 = blockLcm m 8` iff `(n, m) ∈ {(1, 2), (3, 4), (5, 6), (5, 7), (6, 7), (11, 12), (19, 20)}` (7 pairs). -/
theorem erdos677_k6_k7_k8_overlapping_complete_classification :
    (∀ n m, n < m → m < n + 6 →
      (blockLcm n 6 = blockLcm m 6 ↔ (n, m) = (3, 4) ∨ (n, m) = (5, 6) ∨ (n, m) = (13, 15))) ∧
    (∀ n m, n < m → m < n + 7 →
      (blockLcm n 7 = blockLcm m 7 ↔
        (n, m) = (2, 3) ∨ (n, m) = (4, 5) ∨ (n, m) = (6, 7) ∨ (n, m) = (13, 14) ∨
        (n, m) = (20, 21) ∨ (n, m) = (27, 28) ∨ (n, m) = (34, 35))) ∧
    (∀ n m, n < m → m < n + 8 →
      (blockLcm n 8 = blockLcm m 8 ↔
        (n, m) = (1, 2) ∨ (n, m) = (3, 4) ∨ (n, m) = (5, 6) ∨ (n, m) = (5, 7) ∨
        (n, m) = (6, 7) ∨ (n, m) = (11, 12) ∨ (n, m) = (19, 20))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n m hnm hmn
    constructor
    · intro heq
      obtain ⟨p, hp_mem, hP_eq, _, _⟩ := erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.1 n m hnm heq
      have hp_min := List.all_eq_true.mp d6_ratios_min p hp_mem
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hp_min
      have hsq := ((erdos677_monotone_gap_ratio_criterion_and_squeezing (k := 6) (d := m - n)
        (A := p.1) (B := p.2) (by decide) (by omega)).2.2 (by decide) hp_min.1 n
        (by rwa [show n + (m - n) = m by omega])).2
      have hsq2 : 2 * (n + 1) ^ 6 < 1 * (n + 1 + 5) ^ 6 := by
        have hd5 : n + 1 + (m - n) ≤ n + 1 + 5 := by omega
        have h1 : 2 * p.1 * (n + 1) ^ 6 ≤ p.2 * (n + 1) ^ 6 := Nat.mul_le_mul_right _ hp_min.2
        have h2 : p.1 * (n + 1 + (m - n)) ^ 6 ≤ p.1 * (n + 1 + 5) ^ 6 :=
          Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hd5 6)
        have h3 : p.1 * (2 * (n + 1) ^ 6) < p.1 * (1 * (n + 1 + 5) ^ 6) := by
          have : 2 * p.1 * (n + 1) ^ 6 = p.1 * (2 * (n + 1) ^ 6) := by ring
          have : p.1 * (n + 1 + 5) ^ 6 = p.1 * (1 * (n + 1 + 5) ^ 6) := by ring
          linarith only [h1, hsq, h2, ‹2 * p.1 * (n + 1) ^ 6 = p.1 * (2 * (n + 1) ^ 6)›,
            ‹p.1 * (n + 1 + 5) ^ 6 = p.1 * (1 * (n + 1 + 5) ^ 6)›]
        exact Nat.lt_of_mul_lt_mul_left h3
      have hn_lt : n < 40 := ratio_squeeze_upper_bound (by decide) (by decide) (by decide) hsq2
      have hchk := checkTree_sound _ 6 0 ov6_tree n (Nat.zero_le n) (by omega)
      have hkn := (ov_extract hnm hmn hchk).mp heq
      unfold isKnownOv6 at hkn
      simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hkn
      rcases hkn with (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩ <;> simp
    · rintro (h | h | h) <;> cases h <;> exact blockLcm_eq_of_opt (by decide)
  · intro n m hnm hmn
    constructor
    · intro heq
      obtain ⟨p, hp_mem, _, hP_eq, _, _⟩ := erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.1 n m hnm heq
      have hp_min := List.all_eq_true.mp d7_ratios_min p hp_mem
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hp_min
      have hsq := ((erdos677_monotone_gap_ratio_criterion_and_squeezing (k := 7) (d := m - n)
        (A := p.1) (B := p.2) (by decide) (by omega)).2.2 (by decide) hp_min.1 n
        (by rwa [show n + (m - n) = m by omega])).2
      have hsq2 : 6 * (n + 1) ^ 7 < 5 * (n + 1 + 6) ^ 7 := by
        have hd6 : n + 1 + (m - n) ≤ n + 1 + 6 := by omega
        have h1 : 6 * p.1 * (n + 1) ^ 7 ≤ 5 * p.2 * (n + 1) ^ 7 := Nat.mul_le_mul_right _ hp_min.2
        have h2 : 5 * (p.1 * (n + 1 + (m - n)) ^ 7) ≤ 5 * (p.1 * (n + 1 + 6) ^ 7) :=
          Nat.mul_le_mul_left 5 (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hd6 7))
        have hsq5 := Nat.mul_lt_mul_of_pos_left hsq (by decide : 0 < 5)
        have h3 : p.1 * (6 * (n + 1) ^ 7) < p.1 * (5 * (n + 1 + 6) ^ 7) := by
          have : 6 * p.1 * (n + 1) ^ 7 = p.1 * (6 * (n + 1) ^ 7) := by ring
          have : 5 * (p.1 * (n + 1 + 6) ^ 7) = p.1 * (5 * (n + 1 + 6) ^ 7) := by ring
          have : 5 * (p.2 * (n + 1) ^ 7) = 5 * p.2 * (n + 1) ^ 7 := by ring
          linarith only [h1, hsq5, h2, ‹6 * p.1 * (n + 1) ^ 7 = p.1 * (6 * (n + 1) ^ 7)›,
            ‹5 * (p.1 * (n + 1 + 6) ^ 7) = p.1 * (5 * (n + 1 + 6) ^ 7)›,
            ‹5 * (p.2 * (n + 1) ^ 7) = 5 * p.2 * (n + 1) ^ 7›]
        exact Nat.lt_of_mul_lt_mul_left h3
      have hn_lt : n < 227 := ratio_squeeze_upper_bound (by decide) (by decide) (by decide) hsq2
      have hchk := checkTree_sound _ 8 0 ov7_tree n (Nat.zero_le n) (by omega)
      have hkn := (ov_extract hnm hmn hchk).mp heq
      unfold isKnownOv7 at hkn
      simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hkn
      rcases hkn with (((((⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩ <;> simp
    · rintro (h | h | h | h | h | h | h) <;> cases h <;> exact blockLcm_eq_of_opt (by decide)
  · intro n m hnm hmn
    constructor
    · intro heq
      obtain ⟨p, hp_mem, _, _, hP_eq, _, _⟩ := erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.2 n m hnm heq
      have hp_min := List.all_eq_true.mp d8_ratios_min p hp_mem
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hp_min
      have hsq := ((erdos677_monotone_gap_ratio_criterion_and_squeezing (k := 8) (d := m - n)
        (A := p.1) (B := p.2) (by decide) (by omega)).2.2 (by decide) hp_min.1.1.1 n
        (by rwa [show n + (m - n) = m by omega])).2
      have hsq2 : 7 * (n + 1) ^ 8 < 5 * (n + 1 + 7) ^ 8 := by
        have hd7 : n + 1 + (m - n) ≤ n + 1 + 7 := by omega
        have h1 : 7 * p.1 * (n + 1) ^ 8 ≤ 5 * p.2 * (n + 1) ^ 8 := Nat.mul_le_mul_right _ hp_min.1.1.2
        have h2 : 5 * (p.1 * (n + 1 + (m - n)) ^ 8) ≤ 5 * (p.1 * (n + 1 + 7) ^ 8) :=
          Nat.mul_le_mul_left 5 (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hd7 8))
        have hsq5 := Nat.mul_lt_mul_of_pos_left hsq (by decide : 0 < 5)
        have h3 : p.1 * (7 * (n + 1) ^ 8) < p.1 * (5 * (n + 1 + 7) ^ 8) := by
          have : 7 * p.1 * (n + 1) ^ 8 = p.1 * (7 * (n + 1) ^ 8) := by ring
          have : 5 * (p.1 * (n + 1 + 7) ^ 8) = p.1 * (5 * (n + 1 + 7) ^ 8) := by ring
          have : 5 * (p.2 * (n + 1) ^ 8) = 5 * p.2 * (n + 1) ^ 8 := by ring
          linarith only [h1, hsq5, h2, ‹7 * p.1 * (n + 1) ^ 8 = p.1 * (7 * (n + 1) ^ 8)›,
            ‹5 * (p.1 * (n + 1 + 7) ^ 8) = p.1 * (5 * (n + 1 + 7) ^ 8)›,
            ‹5 * (p.2 * (n + 1) ^ 8) = 5 * p.2 * (n + 1) ^ 8›]
        exact Nat.lt_of_mul_lt_mul_left h3
      have hn_lt : n < 162 := ratio_squeeze_upper_bound (by decide) (by decide) (by decide) hsq2
      have hchk := checkTree_sound _ 8 0 ov8_tree n (Nat.zero_le n) (by omega)
      have hkn := (ov_extract hnm hmn hchk).mp heq
      unfold isKnownOv8 at hkn
      simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hkn
      rcases hkn with (((((⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩ <;> simp
    · rintro (h | h | h | h | h | h | h) <;> cases h <;> exact blockLcm_eq_of_opt (by decide)

/-- Generic pure-`ℕ` monotone sign-flip finder for single-witness all-`n` gap elimination. -/
private def stepFlip (pf : ℕ → ℕ) (d A B : ℕ) : ℕ → ℕ → Bool
  | 0, _ => false
  | fuel + 1, n =>
      let lhs := A * pf (n + d)
      let rhs := B * pf n
      if lhs < rhs then
        decide (n == 0) || decide (B * pf (n - 1) < A * pf (n - 1 + d))
      else if lhs == rhs then false
      else stepFlip pf d A B fuel (n + 1)

private lemma stepFlip_sound (pf : ℕ → ℕ) (d A B fuel n : ℕ)
    (h : stepFlip pf d A B fuel n = true) :
    ∃ n₀ : ℕ, (n₀ = 0 ∨ B * pf (n₀ - 1) < A * pf (n₀ - 1 + d)) ∧ A * pf (n₀ + d) < B * pf n₀ := by
  induction fuel generalizing n with
  | zero => simp [stepFlip] at h
  | succ fuel ih =>
    unfold stepFlip at h
    dsimp only at h
    by_cases hlt : A * pf (n + d) < B * pf n
    · simp only [hlt, ↓reduceIte, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at h
      exact ⟨n, h, hlt⟩
    · simp only [hlt, ↓reduceIte] at h
      by_cases heq : (A * pf (n + d) == B * pf n) = true
      · simp only [heq, ↓reduceIte, Bool.false_eq_true] at h
      · have hef : (A * pf (n + d) == B * pf n) = false := Bool.eq_false_iff.mpr heq
        simp only [hef, Bool.false_eq_true, ↓reduceIte] at h
        exact ih (n + 1) h

private def checkGapOne (pf : ℕ → ℕ) (d A B cNum : ℕ) : Bool :=
  let est := (cNum * d) / 10000
  let start := if est ≥ 4 then est - 4 else 0
  stepFlip pf d A B 5 start

private def ratios6Hint : List (ℕ × ℕ × ℕ) :=
  [(1, 2, 81658), (2, 5, 60609), (1, 5, 32503), (1, 10, 21377)]

private def ratios7Hint : List (ℕ × ℕ × ℕ) :=
  [(5, 6, 378959), (4, 5, 308726), (3, 4, 238358), (2, 3, 167690), (3, 5, 132094),
   (1, 2, 96071), (5, 12, 75061), (2, 5, 71504), (1, 3, 58847), (3, 10, 53284),
   (4, 15, 48117), (1, 4, 45659), (1, 5, 38685), (1, 6, 34281), (3, 20, 32124),
   (2, 15, 29981), (1, 10, 25674), (1, 12, 23465), (1, 15, 21170), (1, 20, 18722),
   (1, 30, 15984), (1, 60, 12581)]

private def ratios8Hint : List (ℕ × ℕ × ℕ) :=
  [(5, 7, 232796), (3, 5, 151662), (7, 15, 100047), (3, 7, 89506), (1, 3, 67934),
   (5, 21, 50895), (1, 5, 44874), (1, 7, 36314), (3, 35, 27819), (1, 15, 24823),
   (1, 21, 21593), (1, 35, 17870), (1, 105, 12672)]

private def checkGap6All (d : ℕ) : Bool :=
  if d % 20 == 0 then true else ratios6Hint.all fun t => checkGapOne p6Fast d t.1 t.2.1 t.2.2

private def checkGap7All (d : ℕ) : Bool :=
  if d % 60 == 0 then true else ratios7Hint.all fun t => checkGapOne p7Fast d t.1 t.2.1 t.2.2

private def checkGap8All (d : ℕ) : Bool :=
  if d % 105 == 0 then true else ratios8Hint.all fun t => checkGapOne p8Fast d t.1 t.2.1 t.2.2

private lemma ratios6Hint_covers : ratios6Pairs.all (fun p => ratios6Hint.any (fun t => t.1 == p.1 && t.2.1 == p.2)) = true := by decide
private lemma ratios7Hint_covers : ratios7Pairs.all (fun p => ratios7Hint.any (fun t => t.1 == p.1 && t.2.1 == p.2)) = true := by decide
private lemma ratios8Hint_covers : ratios8Pairs.all (fun p => ratios8Hint.any (fun t => t.1 == p.1 && t.2.1 == p.2)) = true := by decide

-- `k = 6` gaps `[6, 518)` (4 depth-7 chunks)
private lemma gap6_c0 : checkTree checkGap6All 7 6 = true := by decide
private lemma gap6_c1 : checkTree checkGap6All 7 134 = true := by decide
private lemma gap6_c2 : checkTree checkGap6All 7 262 = true := by decide
private lemma gap6_c3 : checkTree checkGap6All 7 390 = true := by decide

-- `k = 7` gaps `[7, 1031)` (8 depth-7 chunks — 3× past `d ≤ 342`!)
private lemma gap7_c0 : checkTree checkGap7All 7 7 = true := by decide
private lemma gap7_c1 : checkTree checkGap7All 7 135 = true := by decide
private lemma gap7_c2 : checkTree checkGap7All 7 263 = true := by decide
private lemma gap7_c3 : checkTree checkGap7All 7 391 = true := by decide
private lemma gap7_c4 : checkTree checkGap7All 7 519 = true := by decide
private lemma gap7_c5 : checkTree checkGap7All 7 647 = true := by decide
private lemma gap7_c6 : checkTree checkGap7All 7 775 = true := by decide
private lemma gap7_c7 : checkTree checkGap7All 7 903 = true := by decide

-- `k = 8` gaps `[8, 520)` (4 depth-7 chunks)
private lemma gap8_c0 : checkTree checkGap8All 7 8 = true := by decide
private lemma gap8_c1 : checkTree checkGap8All 7 136 = true := by decide
private lemma gap8_c2 : checkTree checkGap8All 7 264 = true := by decide
private lemma gap8_c3 : checkTree checkGap8All 7 392 = true := by decide

private lemma gap_elim_of_hint {k d n : ℕ} {pf : ℕ → ℕ} {hints : List (ℕ × ℕ × ℕ)} {p : ℕ × ℕ}
    (hk : 1 ≤ k) (hd : 1 ≤ d) (hpf : ∀ x, pf x = blockProd x k)
    (hcov : hints.any (fun t => t.1 == p.1 && t.2.1 == p.2) = true)
    (hall : hints.all (fun t => checkGapOne pf d t.1 t.2.1 t.2.2) = true) :
    p.1 * blockProd (n + d) k ≠ p.2 * blockProd n k := by
  obtain ⟨t, ht_mem, ht_eq⟩ := List.any_eq_true.mp hcov
  simp only [Bool.and_eq_true, beq_iff_eq] at ht_eq
  have hchk := List.all_eq_true.mp hall t ht_mem
  unfold checkGapOne at hchk
  obtain ⟨n₀, hprev, hcur⟩ := stepFlip_sound pf d t.1 t.2.1 5 _ hchk
  rw [ht_eq.1, ht_eq.2] at hprev hcur
  simp_rw [hpf] at hprev hcur
  exact (erdos677_monotone_gap_ratio_criterion_and_squeezing hk hd).2.1 ⟨n₀, hprev, hcur⟩ n

/-- **Theorem 18.10 (100% Pure-Mathlib Unconditional — All-`n` Monotone Gap Clearance &
Exact Defect-Period Exclusions for Zone 4 `k = 6, 7, 8`, ZERO `set_option`)**:
For **EVERY** disjoint Erdős #677 collision (`n + k ≤ m`, `blockLcm n k = blockLcm m k`):
1. `k = 6`: **`518 ≤ m - n`** AND **`¬ 20 ∣ (m - n)`**.
2. `k = 7`: **`1031 ≤ m - n`** (3× past the `d ≤ 342` milestone!) AND **`¬ 60 ∣ (m - n)`**.
3. `k = 8`: **`520 ≤ m - n`** AND **`¬ 105 ∣ (m - n)`**! -/
theorem erdos677_k6_k7_k8_unconditional_gap_clearance :
    (∀ n m, n + 6 ≤ m → blockLcm n 6 = blockLcm m 6 → 518 ≤ m - n ∧ ¬ 20 ∣ (m - n)) ∧
    (∀ n m, n + 7 ≤ m → blockLcm n 7 = blockLcm m 7 → 1031 ≤ m - n ∧ ¬ 60 ∣ (m - n)) ∧
    (∀ n m, n + 8 ≤ m → blockLcm n 8 = blockLcm m 8 → 520 ≤ m - n ∧ ¬ 105 ∣ (m - n)) := by
  have hQ6 : defectPeriod 6 = 20 := erdos677_exact_defect_period_and_prime_lock.2.2.1
  have hQ7 : defectPeriod 7 = 60 := erdos677_exact_defect_period_and_prime_lock.2.2.2.1
  have hQ8 : defectPeriod 8 = 105 := erdos677_exact_defect_period_and_prime_lock.2.2.2.2.1
  refine ⟨?_, ?_, ?_⟩
  · intro n m hdisj heq
    have hndvd : ¬ 20 ∣ (m - n) := fun hdvd =>
      (erdos677_exact_defect_period_and_prime_lock.1 (k := 6) (by decide)).2.2.2.1 n m (by omega)
        (by rwa [hQ6]) heq
    refine ⟨?_, hndvd⟩
    by_contra hlt
    push Not at hlt
    set d := m - n
    have hq_lt : (d - 6) / 128 < 4 := by omega
    set q := (d - 6) / 128 with hq_def
    have hchk : checkGap6All d = true := by
      interval_cases q
      · exact checkTree_sound _ 7 6 gap6_c0 d (by omega) (by omega)
      · exact checkTree_sound _ 7 134 gap6_c1 d (by omega) (by omega)
      · exact checkTree_sound _ 7 262 gap6_c2 d (by omega) (by omega)
      · exact checkTree_sound _ 7 390 gap6_c3 d (by omega) (by omega)
    unfold checkGap6All at hchk
    have hmod_ne : (d % 20 == 0) = false := beq_false_of_ne (fun h => hndvd (Nat.dvd_of_mod_eq_zero h))
    simp only [hmod_ne, Bool.false_eq_true, ↓reduceIte] at hchk
    obtain ⟨p, hp_mem, hP_eq, _, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.1 n m (by omega) heq
    have hne := gap_elim_of_hint (k := 6) (d := d) (n := n) (by decide) (by omega)
      p6Fast_eq_blockProd (List.all_eq_true.mp ratios6Hint_covers p hp_mem) hchk
    exact hne (by rwa [show n + d = m by omega])
  · intro n m hdisj heq
    have hndvd : ¬ 60 ∣ (m - n) := fun hdvd =>
      (erdos677_exact_defect_period_and_prime_lock.1 (k := 7) (by decide)).2.2.2.1 n m (by omega)
        (by rwa [hQ7]) heq
    refine ⟨?_, hndvd⟩
    by_contra hlt
    push Not at hlt
    set d := m - n
    have hq_lt : (d - 7) / 128 < 8 := by omega
    set q := (d - 7) / 128 with hq_def
    have hchk : checkGap7All d = true := by
      interval_cases q
      · exact checkTree_sound _ 7 7 gap7_c0 d (by omega) (by omega)
      · exact checkTree_sound _ 7 135 gap7_c1 d (by omega) (by omega)
      · exact checkTree_sound _ 7 263 gap7_c2 d (by omega) (by omega)
      · exact checkTree_sound _ 7 391 gap7_c3 d (by omega) (by omega)
      · exact checkTree_sound _ 7 519 gap7_c4 d (by omega) (by omega)
      · exact checkTree_sound _ 7 647 gap7_c5 d (by omega) (by omega)
      · exact checkTree_sound _ 7 775 gap7_c6 d (by omega) (by omega)
      · exact checkTree_sound _ 7 903 gap7_c7 d (by omega) (by omega)
    unfold checkGap7All at hchk
    have hmod_ne : (d % 60 == 0) = false := beq_false_of_ne (fun h => hndvd (Nat.dvd_of_mod_eq_zero h))
    simp only [hmod_ne, Bool.false_eq_true, ↓reduceIte] at hchk
    obtain ⟨p, hp_mem, _, hP_eq, _, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.1 n m (by omega) heq
    have hne := gap_elim_of_hint (k := 7) (d := d) (n := n) (by decide) (by omega)
      p7Fast_eq_blockProd (List.all_eq_true.mp ratios7Hint_covers p hp_mem) hchk
    exact hne (by rwa [show n + d = m by omega])
  · intro n m hdisj heq
    have hndvd : ¬ 105 ∣ (m - n) := fun hdvd =>
      (erdos677_exact_defect_period_and_prime_lock.1 (k := 8) (by decide)).2.2.2.1 n m (by omega)
        (by rwa [hQ8]) heq
    refine ⟨?_, hndvd⟩
    by_contra hlt
    push Not at hlt
    set d := m - n
    have hq_lt : (d - 8) / 128 < 4 := by omega
    set q := (d - 8) / 128 with hq_def
    have hchk : checkGap8All d = true := by
      interval_cases q
      · exact checkTree_sound _ 7 8 gap8_c0 d (by omega) (by omega)
      · exact checkTree_sound _ 7 136 gap8_c1 d (by omega) (by omega)
      · exact checkTree_sound _ 7 264 gap8_c2 d (by omega) (by omega)
      · exact checkTree_sound _ 7 392 gap8_c3 d (by omega) (by omega)
    unfold checkGap8All at hchk
    have hmod_ne : (d % 105 == 0) = false := beq_false_of_ne (fun h => hndvd (Nat.dvd_of_mod_eq_zero h))
    simp only [hmod_ne, Bool.false_eq_true, ↓reduceIte] at hchk
    obtain ⟨p, hp_mem, _, _, hP_eq, _, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.2 n m (by omega) heq
    have hne := gap_elim_of_hint (k := 8) (d := d) (n := n) (by decide) (by omega)
      p8Fast_eq_blockProd (List.all_eq_true.mp ratios8Hint_covers p hp_mem) hchk
    exact hne (by rwa [show n + d = m by omega])

private def isD7Div (x : ℕ) : Bool :=
  x == 1 || x == 2 || x == 3 || x == 4 || x == 5 || x == 6 ||
  x == 10 || x == 12 || x == 15 || x == 20 || x == 30 || x == 60

private lemma d7Vals_isD7Div : d7Vals.all isD7Div = true := by decide

/-- Exact `k = 7` seventh-power sandwich for all `x ≥ 1260`:
`0.99999 * (x + 4)^7 < blockProd x 7 < (x + 4)^7`. -/
private lemma p7_sand {x : ℕ} (hx : 1260 ≤ x) :
    99999 * (x + 4) ^ 7 < 100000 * blockProd x 7 ∧ blockProd x 7 < (x + 4) ^ 7 := by
  rw [← p7Fast_eq_blockProd]
  unfold p7Fast; dsimp only
  set y := x + 4
  have hy : 1264 ≤ y := by omega
  have h1 : 1 ≤ y * y := by nlinarith
  have h4 : 4 ≤ y * y := by nlinarith
  have h9 : 9 ≤ y * y := by nlinarith
  constructor
  · zify [h1, h4, h9]
    set Y : ℤ := (y : ℤ)
    set S : ℤ := Y * Y
    have hY : 1264 ≤ Y := by dsimp [Y]; exact_mod_cast hy
    have hS : 1597696 ≤ S := by dsimp [S]; nlinarith
    have hdiff : 100000 * (Y * (S - 1) * (S - 4) * (S - 9)) - 99999 * Y ^ 7 =
        Y * (S * S * (S - 1400000) + (4900000 * S - 3600000)) := by
      dsimp [S]; ring
    have hS2 : 0 < S * S * (S - 1400000) := by nlinarith
    have hS1 : 0 < 4900000 * S - 3600000 := by linarith
    have hpos : 0 < Y * (S * S * (S - 1400000) + (4900000 * S - 3600000)) := by nlinarith
    linarith
  · zify [h1, h4, h9]
    set Y : ℤ := (y : ℤ)
    set S : ℤ := Y * Y
    have hY : 1264 ≤ Y := by dsimp [Y]; exact_mod_cast hy
    have hS : 1597696 ≤ S := by dsimp [S]; nlinarith
    have hdiff : Y ^ 7 - Y * (S - 1) * (S - 4) * (S - 9) =
        Y * (S * (14 * S - 49) + 36) := by
      dsimp [S]; ring
    have hS1 : 0 < S * (14 * S - 49) + 36 := by nlinarith
    have hpos : 0 < Y * (S * (14 * S - 49) + 36) := by nlinarith
    linarith

/-- Ultra-fast linear-interval `k = 7` ratio verifier: skips `p7Fast` on ~95% of inputs
whenever `(Llo * (n + 4) / 10^7, (Lhi * (n + 4) - 1) / 10^7]` contains no integer! -/
private def checkOneRatio7 (A B Llo Lhi n : ℕ) : Bool :=
  let yn := n + 4
  let lo := (Llo * yn) / 10000000
  let hi := (Lhi * yn - 1) / 10000000
  if Nat.ble hi lo then true
  else if Nat.beq hi (lo + 1) then
    !Nat.beq (A * p7Fast (hi - 4)) (B * p7Fast n)
  else false

private lemma checkOneRatio7_sound {A B Llo Lhi n m : ℕ}
    (hA : 1 ≤ A) (hB : 1 ≤ B) (hn : 1260 ≤ n) (hnm : n < m)
    (hLlo : 100000 * A * Llo ^ 7 ≤ 99999 * B * 10000000 ^ 7)
    (hLhi : 100000 * B * 10000000 ^ 7 ≤ 99999 * A * Lhi ^ 7)
    (hchk : checkOneRatio7 A B Llo Lhi n = true) :
    A * blockProd m 7 ≠ B * blockProd n 7 := by
  intro hP
  obtain ⟨hn_lo, hn_hi⟩ := p7_sand hn
  obtain ⟨hm_lo, hm_hi⟩ := p7_sand (by omega : 1260 ≤ m)
  have h10_pos : 0 < (10000000 : ℕ) ^ 7 := by positivity
  -- Lower bound: `Llo * (n + 4) < 10000000 * (m + 4)`
  have hlo_pow : (Llo * (n + 4)) ^ 7 < (10000000 * (m + 4)) ^ 7 := by
    apply Nat.lt_of_mul_lt_mul_left (a := 100000 * A)
    have hs1 : 100000 * A * (Llo * (n + 4)) ^ 7 ≤ 99999 * B * 10000000 ^ 7 * (n + 4) ^ 7 := by
      rw [mul_pow, ← mul_assoc]
      exact Nat.mul_le_mul_right _ hLlo
    have hs2 : 99999 * B * 10000000 ^ 7 * (n + 4) ^ 7 < 10000000 ^ 7 * B * (100000 * blockProd n 7) := by
      have hrw : 99999 * B * 10000000 ^ 7 * (n + 4) ^ 7 = 10000000 ^ 7 * B * (99999 * (n + 4) ^ 7) := by ring
      rw [hrw]
      exact Nat.mul_lt_mul_of_pos_left hn_lo (Nat.mul_pos h10_pos hB)
    have hs3 : 10000000 ^ 7 * B * (100000 * blockProd n 7) = 10000000 ^ 7 * 100000 * (A * blockProd m 7) := by
      calc
        10000000 ^ 7 * B * (100000 * blockProd n 7) = 10000000 ^ 7 * 100000 * (B * blockProd n 7) := by ring
        _ = 10000000 ^ 7 * 100000 * (A * blockProd m 7) := by rw [hP]
    have hs4 : 10000000 ^ 7 * 100000 * (A * blockProd m 7) < 100000 * A * (10000000 * (m + 4)) ^ 7 := by
      have hrw : 100000 * A * (10000000 * (m + 4)) ^ 7 = 10000000 ^ 7 * 100000 * (A * (m + 4) ^ 7) := by
        rw [mul_pow]; ring
      rw [hrw]
      exact Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_left hm_hi hA) (Nat.mul_pos h10_pos (by decide))
    exact lt_trans (lt_of_le_of_lt hs1 hs2) (by rw [hs3]; exact hs4)
  have hlo_lt : Llo * (n + 4) < 10000000 * (m + 4) := lt_of_pow_lt_pow_left₀ 7 (Nat.zero_le _) hlo_pow
  -- Upper bound: `10000000 * (m + 4) < Lhi * (n + 4)`
  have hhi_pow : (10000000 * (m + 4)) ^ 7 < (Lhi * (n + 4)) ^ 7 := by
    apply Nat.lt_of_mul_lt_mul_left (a := 99999 * A)
    have hs1 : 99999 * A * (10000000 * (m + 4)) ^ 7 < 10000000 ^ 7 * A * (100000 * blockProd m 7) := by
      have hrw : 99999 * A * (10000000 * (m + 4)) ^ 7 = 10000000 ^ 7 * A * (99999 * (m + 4) ^ 7) := by
        rw [mul_pow]; ring
      rw [hrw]
      exact Nat.mul_lt_mul_of_pos_left hm_lo (Nat.mul_pos h10_pos hA)
    have hs2 : 10000000 ^ 7 * A * (100000 * blockProd m 7) = 10000000 ^ 7 * 100000 * (B * blockProd n 7) := by
      calc
        10000000 ^ 7 * A * (100000 * blockProd m 7) = 10000000 ^ 7 * 100000 * (A * blockProd m 7) := by ring
        _ = 10000000 ^ 7 * 100000 * (B * blockProd n 7) := by rw [hP]
    have hs3 : 10000000 ^ 7 * 100000 * (B * blockProd n 7) < 100000 * B * 10000000 ^ 7 * (n + 4) ^ 7 := by
      have hrw : 100000 * B * 10000000 ^ 7 * (n + 4) ^ 7 = 10000000 ^ 7 * 100000 * (B * (n + 4) ^ 7) := by ring
      rw [hrw]
      exact Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_left hn_hi hB) (Nat.mul_pos h10_pos (by decide))
    have hs4 : 100000 * B * 10000000 ^ 7 * (n + 4) ^ 7 ≤ 99999 * A * (Lhi * (n + 4)) ^ 7 := by
      rw [mul_pow, ← mul_assoc]
      exact Nat.mul_le_mul_right _ hLhi
    exact lt_of_lt_of_le (lt_trans hs1 (by rw [hs2]; exact hs3)) hs4
  have hhi_lt : 10000000 * (m + 4) < Lhi * (n + 4) := lt_of_pow_lt_pow_left₀ 7 (Nat.zero_le _) hhi_pow
  set lo := (Llo * (n + 4)) / 10000000
  set hi := (Lhi * (n + 4) - 1) / 10000000
  have hlo_ym : lo < m + 4 := by omega
  have hym_hi : m + 4 ≤ hi := by omega
  unfold checkOneRatio7 at hchk
  dsimp only at hchk
  change (if Nat.ble hi lo then true else if Nat.beq hi (lo + 1) then
    !Nat.beq (A * p7Fast (hi - 4)) (B * p7Fast n) else false) = true at hchk
  by_cases hble : Nat.ble hi lo = true
  · have : hi ≤ lo := Nat.ble_eq.mp hble
    omega
  · have hblef : Nat.ble hi lo = false := Bool.eq_false_iff.mpr hble
    simp only [hblef, Bool.false_eq_true, ↓reduceIte] at hchk
    by_cases hbeq : Nat.beq hi (lo + 1) = true
    · simp only [hbeq, ↓reduceIte, Bool.not_eq_true', Bool.eq_false_iff] at hchk
      have hhi_eq : hi = lo + 1 := Nat.beq_eq.mp hbeq
      have hm_eq : hi - 4 = m := by omega
      rw [hm_eq, p7Fast_eq_blockProd, p7Fast_eq_blockProd] at hchk
      exact hchk (Nat.beq_eq.mpr hP)
    · have hbeqf : Nat.beq hi (lo + 1) = false := Bool.eq_false_iff.mpr hbeq
      simp only [hbeqf, Bool.false_eq_true, ↓reduceIte] at hchk

private def checkResLoop7 (A B Llo Lhi base : ℕ) : List ℕ → Bool
  | [] => true
  | r :: rs => checkOneRatio7 A B Llo Lhi (base + r) && checkResLoop7 A B Llo Lhi base rs

private lemma checkResLoop7_sound {A B Llo Lhi base r : ℕ} {rs : List ℕ}
    (hmem : r ∈ rs) (h : checkResLoop7 A B Llo Lhi base rs = true) :
    checkOneRatio7 A B Llo Lhi (base + r) = true := by
  induction rs with
  | nil => cases hmem
  | cons x xs ih =>
    unfold checkResLoop7 at h
    simp only [Bool.and_eq_true] at h
    rcases List.mem_cons.mp hmem with rfl | hmem'
    · exact h.1
    · exact ih hmem' h.2

private def checkQ7 (A B Llo Lhi : ℕ) (rs : List ℕ) (q : ℕ) : Bool :=
  if Nat.ble 346 q then true else checkResLoop7 A B Llo Lhi (60 * q) rs

-- Exact valid mod-60 residue classes for each of the 19 active `k = 7` defect ratios
private def rs7_0 : List ℕ := [1, 3, 6, 7, 9, 10, 13, 15, 18, 19, 21, 22, 25, 27, 30, 31, 33, 34, 37, 39, 42, 43, 45, 46, 49, 51, 54, 55, 57, 58]
private def rs7_1 : List ℕ := [2, 5, 11, 17, 20, 26, 32, 35, 41, 47, 50, 56]
private def rs7_2 : List ℕ := [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58]
private def rs7_3 : List ℕ := [4, 24, 28, 48]
private def rs7_4 : List ℕ := [1, 2, 5, 6, 7, 10, 11, 15, 17, 21, 22, 25, 26, 27, 30, 31, 35, 37, 41, 42, 45, 46, 47, 50, 51, 55, 57]
private def rs7_5 : List ℕ := [0, 1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 16, 18, 19, 21, 22, 24, 25, 27, 28, 30, 31, 33, 34, 36, 37, 39, 40, 42, 43, 45, 46, 48, 49, 51, 52, 54, 55, 57, 58]
private def rs7_6 : List ℕ := [2, 20, 26, 32, 50, 56]
private def rs7_7 : List ℕ := [1, 7, 15, 21, 25, 27, 31, 37, 45, 51, 55, 57]
private def rs7_8 : List ℕ := [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56]
private def rs7_9 : List ℕ := [0, 1, 2, 5, 6, 7, 10, 11, 12, 15, 16, 17, 20, 21, 22, 25, 26, 27, 30, 31, 32, 35, 36, 37, 40, 41, 42, 45, 46, 47, 50, 51, 52, 55, 56, 57]
private def rs7_10 : List ℕ := [0, 4, 6, 10, 12, 16, 18, 22, 24, 28, 30, 34, 36, 40, 42, 46, 48, 52, 54, 58]
private def rs7_11 : List ℕ := [20, 32, 56]
private def rs7_12 : List ℕ := [1, 6, 7, 10, 15, 21, 22, 25, 27, 30, 31, 37, 42, 45, 46, 51, 55, 57]
private def rs7_13 : List ℕ := [0, 2, 6, 10, 12, 16, 20, 22, 26, 30, 32, 36, 40, 42, 46, 50, 52, 56]
private def rs7_14 : List ℕ := [0, 4, 12, 16, 24, 28, 36, 40, 48, 52]
private def rs7_15 : List ℕ := [0, 1, 6, 7, 10, 12, 15, 16, 21, 22, 25, 27, 30, 31, 36, 37, 40, 42, 45, 46, 51, 52, 55, 57]
private def rs7_16 : List ℕ := [0, 12, 16, 20, 32, 36, 40, 52, 56]
private def rs7_17 : List ℕ := [0, 6, 10, 12, 16, 22, 30, 36, 40, 42, 46, 52]
private def rs7_18 : List ℕ := [0, 12, 16, 36, 40, 52]

-- 19 ultra-fast per-ratio mod-60 linear-interval certificates clearing `n ∈ [nLo, 20760)`!
private lemma n7_r0 : checkTree (checkQ7 2 3 10596325 10596356 rs7_0) 6 288 = true := by decide
private lemma n7_r1 : checkTree (checkQ7 3 5 10757022 10757053 rs7_1) 7 226 = true := by decide
private lemma n7_r2 : checkTree (checkQ7 1 2 11040879 11040911 rs7_2) 8 164 = true := by decide
private lemma n7_r3 : checkTree (checkQ7 5 12 11332227 11332260 rs7_3) 8 128 = true := by decide
private lemma n7_r4 : checkTree (checkQ7 2 5 11398506 11398540 rs7_4) 8 122 = true := by decide
private lemma n7_r5 : checkTree (checkQ7 1 3 11699291 11699325 rs7_5) 8 101 = true := by decide
private lemma n7_r6 : checkTree (checkQ7 3 10 11876715 11876750 rs7_6) 8 91 = true := by decide
private lemma n7_r7 : checkTree (checkQ7 4 15 12078245 12078280 rs7_7) 9 82 = true := by decide
private lemma n7_r8 : checkTree (checkQ7 1 4 12190119 12190154 rs7_8) 9 78 = true := by decide
private lemma n7_r9 : checkTree (checkQ7 1 5 12584971 12585008 rs7_9) 9 66 = true := by decide
private lemma n7_r10 : checkTree (checkQ7 1 6 12917064 12917102 rs7_10) 9 58 = true := by decide
private lemma n7_r11 : checkTree (checkQ7 3 20 13112956 13112995 rs7_11) 9 55 = true := by decide
private lemma n7_r12 : checkTree (checkQ7 2 15 13335464 13335503 rs7_12) 9 51 = true := by decide
private lemma n7_r13 : checkTree (checkQ7 1 10 13894935 13894975 rs7_13) 9 44 = true := by decide
private lemma n7_r14 : checkTree (checkQ7 1 12 14261595 14261637 rs7_14) 9 40 = true := by decide
private lemma n7_r15 : checkTree (checkQ7 1 15 14723545 14723589 rs7_15) 9 36 = true := by decide
private lemma n7_r16 : checkTree (checkQ7 1 20 15341252 15341296 rs7_16) 9 32 = true := by decide
private lemma n7_r17 : checkTree (checkQ7 1 30 16256112 16256160 rs7_17) 9 27 = true := by decide
private lemma n7_r18 : checkTree (checkQ7 1 60 17948203 17948255 rs7_18) 9 21 = true := by decide

private lemma elim_k7_ratio_of_tree {n m A B Llo Lhi nLo qLo d : ℕ} {rs : List ℕ}
    (hnm : n < m) (hn_hi : n < 20760)
    (hcop : Nat.Coprime A B) (hP : A * blockProd m 7 = B * blockProd n 7)
    (hD : A * d7Mod60 (m % 60) = B * d7Mod60 (n % 60))
    (hsq : ∀ A' B', 1 ≤ A' → A' * blockProd m 7 = B' * blockProd n 7 →
      A' * (n + 7 + 1031) ^ 7 < B' * (n + 7) ^ 7)
    (hdm_mem : d7Mod60 (m % 60) ∈ d7Vals)
    (hmeta : (decide (1 ≤ A) && decide (1 ≤ B) && decide (1260 ≤ nLo) &&
      decide (60 * qLo ≤ nLo) && decide (346 ≤ qLo + 2 ^ d) &&
      decide (B * (nLo - 1 + 7) ^ 7 ≤ A * (nLo - 1 + 7 + 1031) ^ 7) &&
      decide (100000 * A * Llo ^ 7 ≤ 99999 * B * 10000000 ^ 7) &&
      decide (100000 * B * 10000000 ^ 7 ≤ 99999 * A * Lhi ^ 7) &&
      (List.range 60).all (fun r =>
        !(d7Mod60 r % A == 0 && isD7Div ((d7Mod60 r / A) * B)) || rs.contains r)) = true)
    (htree : checkTree (checkQ7 A B Llo Lhi rs) d qLo = true) : False := by
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hmeta
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨hA, hB⟩, hnLo_1260⟩, hqLo_le⟩, hqHi_le⟩, hcut⟩, hLlo⟩, hLhi⟩, hrs_all⟩ := hmeta
  have hn_nLo : nLo ≤ n :=
    ratio_squeeze_lower_bound hA hB (by omega) hcut (hsq A B hA hP)
  have hq_ge : qLo ≤ n / 60 := by omega
  have hq_lt346 : n / 60 < 346 := by omega
  have hq_hi : n / 60 < qLo + 2 ^ d := by omega
  have hchkQ := checkTree_sound _ d qLo htree (n / 60) hq_ge hq_hi
  unfold checkQ7 at hchkQ
  have hble_f : Nat.ble 346 (n / 60) = false := Bool.eq_false_iff.mpr fun h => by
    have := Nat.ble_eq.mp h; omega
  simp only [hble_f, Bool.false_eq_true, ↓reduceIte] at hchkQ
  have hdvd_dn : A ∣ d7Mod60 (n % 60) := hcop.dvd_of_dvd_mul_left ⟨d7Mod60 (m % 60), hD.symm⟩
  have hmod0 : d7Mod60 (n % 60) % A = 0 := Nat.mod_eq_zero_of_dvd hdvd_dn
  have hdm_eq : d7Mod60 (n % 60) / A * B = d7Mod60 (m % 60) := by
    apply Nat.eq_of_mul_eq_mul_left hA
    calc
      A * (d7Mod60 (n % 60) / A * B) = B * (A * (d7Mod60 (n % 60) / A)) := by ring
      _ = B * d7Mod60 (n % 60) := by rw [Nat.mul_div_cancel' hdvd_dn]
      _ = A * d7Mod60 (m % 60) := hD.symm
  have hdm_div : isD7Div (d7Mod60 (n % 60) / A * B) = true := by
    rw [hdm_eq]; exact List.all_eq_true.mp d7Vals_isD7Div _ hdm_mem
  have hr_spec := List.all_eq_true.mp hrs_all (n % 60) (List.mem_range.mpr (Nat.mod_lt n (by decide)))
  simp only [hmod0, beq_self_eq_true, hdm_div, Bool.and_self, Bool.not_true, Bool.false_or] at hr_spec
  have hr_mem : n % 60 ∈ rs := List.contains_iff_mem.mp hr_spec
  have hchkOne := checkResLoop7_sound hr_mem hchkQ
  rw [Nat.div_add_mod n 60] at hchkOne
  exact checkOneRatio7_sound hA hB (by omega) hnm hLlo hLhi hchkOne hP

/-- **Theorem 18.11 (100% Pure-Mathlib Unconditional — Complete `k = 7` Height Floor `n ≥ 20760`,
Gap Floor `d ≥ 1031`, Period Exclusion `¬ 60 ∣ d` & Ratio-by-Ratio Clearance Across ALL 22 Ratios)**:
For **EVERY** disjoint `k = 7` Erdős #677 collision (`n + 7 ≤ m`, `blockLcm n 7 = blockLcm m 7`):
1. **`20760 ≤ n`** (100% clearing `n ≤ 20000` across ALL 22 realized defect ratios!),
2. **`1031 ≤ m - n`**, **`¬ 60 ∣ (m - n)`**, and **`21791 ≤ m`**,
3. **Top-Three Ratio Height Boosts (from `d ≥ 1031` squeezing):**
   - `5 * blockProd m 7 = 6 * blockProd n 7 → 39064 ≤ n`,
   - `4 * blockProd m 7 = 5 * blockProd n 7 → 31823 ≤ n`,
   - `3 * blockProd m 7 = 4 * blockProd n 7 → 24568 ≤ n`! -/
theorem erdos677_k7_height_floor_and_ratio_by_ratio_clearance {n m : ℕ}
    (hdisj : n + 7 ≤ m) (heq : blockLcm n 7 = blockLcm m 7) :
    20760 ≤ n ∧ 1031 ≤ m - n ∧ ¬ 60 ∣ (m - n) ∧ 21791 ≤ m ∧
    (5 * blockProd m 7 = 6 * blockProd n 7 → 39064 ≤ n) ∧
    (4 * blockProd m 7 = 5 * blockProd n 7 → 31823 ≤ n) ∧
    (3 * blockProd m 7 = 4 * blockProd n 7 → 24568 ≤ n) := by
  obtain ⟨hd_ge, hndvd⟩ := erdos677_k6_k7_k8_unconditional_gap_clearance.2.1 n m hdisj heq
  have hsq_of_ratio : ∀ A B, 1 ≤ A → A * blockProd m 7 = B * blockProd n 7 →
      A * (n + 7 + 1031) ^ 7 < B * (n + 7) ^ 7 := by
    intro A B hA hP
    have h1 := ((erdos677_monotone_gap_ratio_criterion_and_squeezing (k := 7) (d := m - n)
      (A := A) (B := B) (by decide) (by omega)).2.2 (by decide) hA n
      (by rwa [show n + (m - n) = m by omega])).1
    have hle : A * (n + 7 + 1031) ^ 7 ≤ A * (n + 7 + (m - n)) ^ 7 :=
      Nat.mul_le_mul_left A (Nat.pow_le_pow_left (by omega) 7)
    exact lt_of_le_of_lt hle h1
  have h56 : 5 * blockProd m 7 = 6 * blockProd n 7 → 39064 ≤ n := fun hP =>
    ratio_squeeze_lower_bound (by decide) (by decide) (by decide) (by decide) (hsq_of_ratio 5 6 (by decide) hP)
  have h45 : 4 * blockProd m 7 = 5 * blockProd n 7 → 31823 ≤ n := fun hP =>
    ratio_squeeze_lower_bound (by decide) (by decide) (by decide) (by decide) (hsq_of_ratio 4 5 (by decide) hP)
  have h34 : 3 * blockProd m 7 = 4 * blockProd n 7 → 24568 ≤ n := fun hP =>
    ratio_squeeze_lower_bound (by decide) (by decide) (by decide) (by decide) (hsq_of_ratio 3 4 (by decide) hP)
  have hn_ge : 20760 ≤ n := by
    by_contra hlt
    push Not at hlt
    obtain ⟨p, hp_mem, hcop, hP_eq, hD_eq, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.1 n m (by omega) heq
    have hdm_mem : d7Mod60 (m % 60) ∈ d7Vals :=
      (erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.1 m).2
    have hnm : n < m := by omega
    simp only [ratios7Pairs, List.mem_cons, List.not_mem_nil, or_false] at hp_mem
    rcases hp_mem with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl |
        rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · have := h56 hP_eq; omega
    · have := h45 hP_eq; omega
    · have := h34 hP_eq; omega
    · exact elim_k7_ratio_of_tree (nLo := 17282) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r0
    · exact elim_k7_ratio_of_tree (nLo := 13612) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r1
    · exact elim_k7_ratio_of_tree (nLo := 9898) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r2
    · exact elim_k7_ratio_of_tree (nLo := 7732) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r3
    · exact elim_k7_ratio_of_tree (nLo := 7366) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r4
    · exact elim_k7_ratio_of_tree (nLo := 6061) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r5
    · exact elim_k7_ratio_of_tree (nLo := 5487) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r6
    · exact elim_k7_ratio_of_tree (nLo := 4954) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r7
    · exact elim_k7_ratio_of_tree (nLo := 4701) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r8
    · exact elim_k7_ratio_of_tree (nLo := 3982) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r9
    · exact elim_k7_ratio_of_tree (nLo := 3528) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r10
    · exact elim_k7_ratio_of_tree (nLo := 3305) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r11
    · exact elim_k7_ratio_of_tree (nLo := 3085) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r12
    · exact elim_k7_ratio_of_tree (nLo := 2641) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r13
    · exact elim_k7_ratio_of_tree (nLo := 2413) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r14
    · exact elim_k7_ratio_of_tree (nLo := 2176) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r15
    · exact elim_k7_ratio_of_tree (nLo := 1924) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r16
    · exact elim_k7_ratio_of_tree (nLo := 1641) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r17
    · exact elim_k7_ratio_of_tree (nLo := 1291) hnm hlt hcop hP_eq hD_eq hsq_of_ratio hdm_mem (by decide) n7_r18
  exact ⟨hn_ge, hd_ge, hndvd, by omega, h56, h45, h34⟩

end PillarIII_Zone4CatalogOverlapGapAndHeight

/-! ============================================================================
    PILLAR IV: ZONE 4 ALGEBRAIC & ATG STRUCTURAL TRANSFER (`k = 6` FOUR CUBIC
    ELLIPTIC QUOTIENTS + `k = 7` SYMMETRIC FACTORIZATION & `7 × 7` ATG
    BLOCK-INTERSECTION MATRIX ADELIC COMPARISON)
    ============================================================================ -/

section PillarIV_Zone4ATGStructuralTransfer

/-- **Theorem 18.12 (100% Pure-Mathlib Unconditional — Zone 4 `k = 6` Four Cubic Elliptic
Quotients & Complete `k = 7` Symmetric Factorization + ATG `7 × 7` Block-Intersection Matrix
Adelic Transfer)**:
1. **`k = 6` Cubic Elliptic Reduction + Sharp Zone-4 Locks:**
   For EVERY disjoint `k = 6` collision `n + 6 ≤ m`, `blockLcm n 6 = blockLcm m 6`, setting
   `u := (n + 1) * (n + 6)` and `v := (m + 1) * (m + 6)`:
   - `518 ≤ m - n`, `¬ 20 ∣ (m - n)`, `4 * (m + 1) < 11 * (n + 6)`, and
   - `∃ p ∈ ratios6Pairs, p.1 * (v * (v + 4) * (v + 6)) = p.2 * (u * (u + 4) * (u + 6))`.
2. **`k = 7` Complete ATG & Zone-4 Transfer:**
   For EVERY disjoint `k = 7` collision `n + 7 ≤ m`, `blockLcm n 7 = blockLcm m 7`, setting
   `d := m - n`, `yn := n + 4`, `ym := m + 4`, `rowRough : Fin 7 → ℕ := fun i => roughPart 7 (n + i.1 + 1)`,
   and `M_row : Matrix (Fin 7) (Fin 7) ℝ := Matrix.diagonal (fun i => (rowRough i : ℝ))`:
   - **Height, Gap, Period & Sharp Ratio Locks:** `20760 ≤ n ∧ 1031 ≤ d ∧ ¬ 60 ∣ d ∧ 4 * (m + 1) < 11 * (n + 7)`,
   - **Symmetric Degree-7 Equation:** `∃ p ∈ ratios7Pairs, p.1 * (ym * (ym ^ 2 - 1) * (ym ^ 2 - 4) * (ym ^ 2 - 9)) = p.2 * (yn * (yn ^ 2 - 1) * (yn ^ 2 - 4) * (yn ^ 2 - 9))`,
   - **Universal Prime-Power Ceiling & `≥ 3` Rough-Row Floor:** every prime power `p ^ e` dividing
     any element of either block satisfies `p ^ e ≤ min (n + 7) (d + 6)`, every upper-block element
     is non-prime-power, AND at least `3` elements in each block carry nontrivial `> 7`-rough factors,
   - **Path 17 Sharp `k = 7` Gap Floor:** `48 * blockProd n 7 ≤ d * ∏ j ∈ Finset.Icc 1 6, (d ^ 2 - j ^ 2) ∧ 48 * blockProd n 7 < d ^ 13`,
   - **Path 17 `7 × 7` ATG Block-Intersection Rough Factorization & Tensor-Power Amplification:**
     `roughPart 7 (blockProd n 7) = ∏ i : Fin 7, ∏ j : Fin 7, roughInterMat n m 7 i j`, and for
     every finite prime set `S`, `lam > 0`, and `r ≥ 1`,
     `∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam = (r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p lam`
     and `frobeniusNorm (tensorPowMat M_row r) = (frobeniusNorm M_row) ^ r`! -/
theorem erdos677_k6_cubic_elliptic_and_k7_atg_zone4_transfer :
    (∀ {n m : ℕ}, n + 6 ≤ m → blockLcm n 6 = blockLcm m 6 →
      let u := (n + 1) * (n + 6)
      let v := (m + 1) * (m + 6)
      518 ≤ m - n ∧ ¬ 20 ∣ (m - n) ∧ 4 * (m + 1) < 11 * (n + 6) ∧
      ∃ p ∈ ratios6Pairs, p.1 * (v * (v + 4) * (v + 6)) = p.2 * (u * (u + 4) * (u + 6))) ∧
    (∀ {n m : ℕ}, n + 7 ≤ m → blockLcm n 7 = blockLcm m 7 →
      let d := m - n
      let yn := n + 4
      let ym := m + 4
      let rowRough : Fin 7 → ℕ := fun i => roughPart 7 (n + i.1 + 1)
      let M_row : Matrix (Fin 7) (Fin 7) ℝ := Matrix.diagonal (fun i => (rowRough i : ℝ))
      20760 ≤ n ∧ 1031 ≤ d ∧ ¬ 60 ∣ d ∧ 4 * (m + 1) < 11 * (n + 7) ∧
      (∃ p ∈ ratios7Pairs,
        p.1 * (ym * (ym ^ 2 - 1) * (ym ^ 2 - 4) * (ym ^ 2 - 9)) =
        p.2 * (yn * (yn ^ 2 - 1) * (yn ^ 2 - 4) * (yn ^ 2 - 9))) ∧
      (∀ p e x, p.Prime → 1 ≤ e →
        x ∈ Finset.Icc (n + 1) (n + 7) ∪ Finset.Icc (m + 1) (m + 7) →
        p ^ e ∣ x → p ^ e ≤ min (n + 7) (d + 6)) ∧
      (∀ y ∈ Finset.Icc (m + 1) (m + 7), ¬ IsPrimePow y) ∧
      3 ≤ ((Finset.Icc (n + 1) (n + 7)).filter (fun x => 1 < roughPart 7 x)).card ∧
      3 ≤ ((Finset.Icc (m + 1) (m + 7)).filter (fun x => 1 < roughPart 7 x)).card ∧
      48 * blockProd n 7 ≤ d * ∏ j ∈ Finset.Icc 1 6, (d ^ 2 - j ^ 2) ∧
      48 * blockProd n 7 < d ^ 13 ∧
      roughPart 7 (blockProd n 7) = ∏ i : Fin 7, ∏ j : Fin 7, roughInterMat n m 7 i j ∧
      (∀ (S : Finset ℕ), (∀ p ∈ S, p.Prime) → ∀ {lam : ℝ}, 0 < lam → ∀ {r : ℕ}, 1 ≤ r →
        ∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam =
          (r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p lam ∧
        frobeniusNorm (tensorPowMat M_row r) = (frobeniusNorm M_row) ^ r)) := by
  constructor
  · intro n m hdisj heq
    obtain ⟨hd6, hndvd6⟩ := erdos677_k6_k7_k8_unconditional_gap_clearance.1 n m hdisj heq
    have hrat6 := (Path17.erdos677_sharp_ratio_with_defect_cancellation (k := 6) (by decide)
      (by omega) heq).2.2.2.2.2.1 (by decide)
    obtain ⟨p, hp_mem, hP_eq, _, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.1 n m (by omega) heq
    refine ⟨hd6, hndvd6, hrat6, p, hp_mem, ?_⟩
    rw [← p6Fast_eq_blockProd, ← p6Fast_eq_blockProd] at hP_eq
    exact hP_eq
  · intro n m hdisj heq
    obtain ⟨hn_ge, hd_ge, hndvd7, _, _, _, _⟩ :=
      erdos677_k7_height_floor_and_ratio_by_ratio_clearance hdisj heq
    have hrat7 := (Path17.erdos677_sharp_ratio_with_defect_cancellation (k := 7) (by decide)
      (by omega) heq).2.2.2.2.2.1 (by decide)
    obtain ⟨p, hp_mem, _, hP_eq, _, _⟩ :=
      erdos677_k6_k7_k8_exact_defect_and_ratio_catalog.2.2.2.2.1 n m (by omega) heq
    have hsym : p.1 * ((m + 4) * ((m + 4) ^ 2 - 1) * ((m + 4) ^ 2 - 4) * ((m + 4) ^ 2 - 9)) =
        p.2 * ((n + 4) * ((n + 4) ^ 2 - 1) * ((n + 4) ^ 2 - 4) * ((n + 4) ^ 2 - 9)) := by
      rw [← p7Fast_eq_blockProd, ← p7Fast_eq_blockProd] at hP_eq
      unfold p7Fast at hP_eq
      simpa only [sq] using hP_eq
    obtain ⟨hceil, hno_pp, hrough_fn⟩ :=
      erdos677_upper_block_prime_power_ceiling_and_smooth_floor (k := 7) (by decide) hdisj heq
    have hfact6 : (7 - 1).factorial ≤ n := by
      have : (7 - 1).factorial = 720 := by decide
      omega
    obtain ⟨hrn, hrm⟩ := hrough_fn hfact6 (by decide)
    have hpi7 : 7 - ((Finset.Icc 1 7).filter Nat.Prime).card = 3 := by decide
    rw [hpi7] at hrn hrm
    have hgap7 := Path17.erdos677_k7_to_k12_exact_sharp_gap_floors.1 n m hdisj heq
    have hmat7 := (Path17.erdos677_blockIntersection_diagonal_rough_dvd (k := 7) (by decide) hdisj heq).2.2.2.2.1
    refine ⟨hn_ge, hd_ge, hndvd7, hrat7, ⟨p, hp_mem, hsym⟩, hceil, hno_pp, hrn, hrm,
      hgap7.1, hgap7.2, hmat7, fun S hS lam hlam r hr => ?_⟩
    have hatg := Path17.erdos677_blockIntersection_atg_adelic_transfer (k := 7) (by decide)
      hdisj heq S hS hlam hr
    exact ⟨hatg.2.2.1, hatg.2.2.2.1⟩

end PillarIV_Zone4ATGStructuralTransfer

end ATGBreakthroughs.Path18
