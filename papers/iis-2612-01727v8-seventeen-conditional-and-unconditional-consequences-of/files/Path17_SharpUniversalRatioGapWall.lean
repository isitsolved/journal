import ATGBreakthroughs.Path13_ATGDeepTransferErdos677
import ATGBreakthroughs.Path14_UnconditionalATGErdos677
import ATGBreakthroughs.Path15_UnconditionalATGFrontiers
import Mathlib.Analysis.SpecialFunctions.Stirling
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Path 17: Breaking Wall #2 — Sharp Universal Ratio, Sub-`e^(2k)` Gap-Exponent Wall & ATG Block-Intersection Matrix Transfer for Erdős #677 (100% Pure-Mathlib Unconditional)

**Purity Guarantee:** Every single definition, lemma, and theorem in this file is **100%
pure-Mathlib unconditional** — ZERO ATG conjecture hypotheses, ZERO ERH, ZERO Baker, ZERO
`sorry`, ZERO custom axioms (`#print axioms` strictly within `[propext, Classical.choice,
Quot.sound]`), ZERO `set_option` workarounds, and ZERO warnings.

## Overview of the Four Pillars

- **PILLAR I — General Period-`D` Chebyshev–Sylvester Master Engine, Exact Stirling
  Floor-Cancellation & Sharp Global/Asymptotic LCM Bounds (Beating BOTH Hanson's `3^k`
  AND Nair's `2^k`):**
  1. `stirling_log_factorial_two_sided_and_floor_cancellation`: Proves two-sided Robbins–Stirling
     bounds `0 ≤ log(m!) - ((m + 1/2) log m - m + (1/2) log(2π)) ≤ 1/(12 m)` via Mathlib's
     `Stirling` AND the exact floor-cancellation theorem `-1/7 ≤ δ(m, r) ≤ 0` for all `m ≥ 1`,
     `r ∈ [0, 1]`, reducing the `log n` error in zero-slope Chebyshev identities by `10×`.
  2. `chebyshev_sylvester_period_symmetry_and_divisibility`: General pure-`ℕ` Legendre engine
     for any finite zero-slope weight pair `(pos, neg)` with divisors dividing `D`: proves
     periodicity mod `D`, exact reflection symmetry `f(t) + f(D - 1 - t) = cNeg - cPos`,
     exact upper divisibility `L_n^A · P_-(n) ∣ P_+(n) · L_{n/M}^A`, and exact lower
     divisibility `P_+(n) ∣ P_-(n) · L_n^B`.
  3. `blockLcm_zero_lt_sharp_global`: For **EVERY `k ≥ 1`**,
     `(blockLcm 0 k : ℝ) < (23 / 8 : ℝ) ^ k` (`2.875^k`) — strictly crushing Hanson's `3^k`
     across ALL `k ≥ 1` via Elkies's 48-term `D = 5040` identity + 32-bin prime-power log sieve.
     Also proves `(blockLcm 0 k / k : ℝ) < (11 / 4 : ℝ) ^ k` (`2.75^k`) for all `1 ≤ k ≤ 7680`!
  4. `blockLcm_zero_lt_sharp_asymptotic`: For **EVERY `k ≥ 480000`**,
     `(blockLcm 0 k : ℝ) < (2867 / 1000 : ℝ) ^ k` (`2.867^k`).
  5. `blockLcm_zero_gt_sharp_lower`: Strictly crushing Nair's `2^k` via Elkies's 41-term
     `D = 5040` lower identity: `(5 / 2)^k < L_k` for ALL `k ≥ 41`, `(51 / 20)^k < L_k` for
     ALL `k ≥ 97`, and `(64 / 25)^k < L_k` for ALL `k ≥ 15000`!

- **PILLAR II — Exact Defect Cancellation, Symmetric Block Pairing & Sharp Universal Ratio
  Exclusion (`m/n < 3 → 2.875`, `< 2.867` asymptotically, and `< 2.75` for `k ≤ 7680`):**
  6. `erdos677_sharp_ratio_with_defect_cancellation`

- **PILLAR III — Breaking the Universal Gap-Exponent Wall BELOW `e^(2k)` (Down to
  `(281 / 50)^k = (5.62)^k < (2.371)^(2k) ≪ e^(2k) ≈ (7.389)^k ≪ 9^k`) & Exact `k = 7..12`
  Unconditional Gap Floors (`48, 1440, 1440, 2880, 120960, 241920`):**
  7. `erdos677_exact_symmetric_difference_block_bound`
  8. `central_falling_factorial_stirling_lower`
  9. `erdos677_universal_gap_exponent_below_e_sq`
  10. `erdos677_k7_to_k12_exact_sharp_gap_floors`

- **PILLAR IV — ATG Block-Intersection Matrix `A_{i, j} = gcd(n + i + 1, m + j + 1)`,
  Diagonal Rough-Part Factorization & Adelic Tensor-Power Amplification:**
  11. `erdos677_blockIntersection_diagonal_rough_dvd`
  12. `erdos677_blockIntersection_atg_adelic_transfer`
-/

namespace ATGBreakthroughs.Path17

open scoped BigOperators
open ATGBreakthroughs.Path11
open ATGBreakthroughs.Path12
open ATGBreakthroughs.Path13
open ATGBreakthroughs.Path14
open ATGBreakthroughs.Path15

/-! ============================================================================
    PILLAR I: STIRLING FLOOR-CANCELLATION, GENERAL PERIOD-`D` CHEBYSHEV–SYLVESTER
    MASTER ENGINE & SHARP GLOBAL / ASYMPTOTIC LCM BOUNDS (`2.55^k < L_k < 2.875^k`)
    ============================================================================ -/

section PillarI_StirlingAndLogBounds

/-- 7-term Taylor lower bound for `Real.exp y` (`y ≥ 0`), turning `log x < y` into pure
rational arithmetic. -/
private lemma log_lt_of_taylor7 {x y : ℝ} (hx : 0 < x) (hy : 0 ≤ y)
    (h : x < 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 + y ^ 6 / 720) :
    Real.log x < y := by
  rw [Real.log_lt_iff_lt_exp hx]
  have hsum := Real.sum_le_exp_of_nonneg hy 7
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial] at hsum
  norm_num at hsum
  linarith

/-- 7-term Taylor upper bound for `Real.exp y` (`0 ≤ y ≤ 1`), turning `y < log x` into pure
rational arithmetic via `Real.exp_bound'`. -/
private lemma lt_log_of_taylor7 {x y : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (h : 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 + y ^ 6 / 720 +
      y ^ 7 * 8 / 35280 < x) :
    y < Real.log x := by
  have hx : 0 < x := by
    have h1 : 0 < 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 + y ^ 6 / 720 +
        y ^ 7 * 8 / 35280 := by positivity
    linarith
  rw [Real.lt_log_iff_exp_lt hx]
  have hbd := Real.exp_bound' hy0 hy1 (n := 7) (by decide)
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial] at hbd
  norm_num at hbd
  linarith

private lemma log_two_bounds : (693147 : ℝ) / 10 ^ 6 < Real.log 2 ∧
    Real.log 2 < (693148 : ℝ) / 10 ^ 6 := by
  have hlo := Real.log_two_gt_d9
  have hhi := Real.log_two_lt_d9
  constructor <;> linarith

private lemma log_three_bounds : (1098612 : ℝ) / 10 ^ 6 < Real.log 3 ∧
    Real.log 3 < (1098613 : ℝ) / 10 ^ 6 := by
  have h3 := Real.log_three_near_10
  have h1 := (abs_sub_le_iff.mp h3).1
  have h2 := (abs_sub_le_iff.mp h3).2
  constructor <;> linarith

private lemma log_five_bounds : (1609437 : ℝ) / 10 ^ 6 < Real.log 5 ∧
    Real.log 5 < (1609438 : ℝ) / 10 ^ 6 := by
  -- Use `log (25 / 24) = 2 * log 5 - 3 * log 2 - log 3`
  have hlo2 := Real.log_two_gt_d9
  have hhi2 := Real.log_two_lt_d9
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have hhi3 : Real.log 3 < (1.098612289 : ℝ) := by linarith [(abs_sub_le_iff.mp h3).1]
  have h25_lo : (0.04082199 : ℝ) < Real.log (25 / 24 : ℝ) := by
    apply lt_log_of_taylor7 <;> norm_num
  have h25_hi : Real.log (25 / 24 : ℝ) < (0.04082200 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (25 / 24 : ℝ) = 2 * Real.log 5 - 3 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (25 : ℝ) = 5 ^ 2 by norm_num, Real.log_pow,
      show (24 : ℝ) = 2 ^ 3 * 3 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    push_cast; ring
  constructor <;> linarith

private lemma log_seven_bounds : (1945910 : ℝ) / 10 ^ 6 < Real.log 7 ∧
    Real.log 7 < (1945911 : ℝ) / 10 ^ 6 := by
  -- Use `log (49 / 48) = 2 * log 7 - 4 * log 2 - log 3`
  have hlo2 := Real.log_two_gt_d9
  have hhi2 := Real.log_two_lt_d9
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have hhi3 : Real.log 3 < (1.098612289 : ℝ) := by linarith [(abs_sub_le_iff.mp h3).1]
  have h49_lo : (0.02061928 : ℝ) < Real.log (49 / 48 : ℝ) := by
    apply lt_log_of_taylor7 <;> norm_num
  have h49_hi : Real.log (49 / 48 : ℝ) < (0.02061930 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (49 / 48 : ℝ) = 2 * Real.log 7 - 4 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (49 : ℝ) = 7 ^ 2 by norm_num, Real.log_pow,
      show (48 : ℝ) = 2 ^ 4 * 3 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    push_cast; ring
  constructor <;> linarith

private lemma log_two_pi_bounds : (183787 : ℝ) / 10 ^ 5 < Real.log (2 * Real.pi) ∧
    Real.log (2 * Real.pi) < (183788 : ℝ) / 10 ^ 5 := by
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < (3.141593 : ℝ) := Real.pi_lt_d6
  have hlo2 := Real.log_two_gt_d9
  have hhi2 := Real.log_two_lt_d9
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have hhi3 : Real.log 3 < (1.098612289 : ℝ) := by linarith [(abs_sub_le_iff.mp h3).1]
  have hrel : Real.log (2 * Real.pi) = Real.log 2 + Real.log 3 + Real.log (Real.pi / 3) := by
    rw [Real.log_div Real.pi_pos.ne' (by norm_num), Real.log_mul (by norm_num) Real.pi_pos.ne']
    ring
  have hq_lo : (0.046117 : ℝ) < Real.log (Real.pi / 3) := by
    have h1 : (0.046117 : ℝ) < Real.log (3.141592 / 3 : ℝ) := by
      apply lt_log_of_taylor7 <;> norm_num
    have h2 : Real.log (3.141592 / 3 : ℝ) < Real.log (Real.pi / 3) :=
      Real.log_lt_log (by norm_num) (by linarith)
    linarith
  have hq_hi : Real.log (Real.pi / 3) < (0.046118 : ℝ) := by
    have h1 : Real.log (Real.pi / 3) < Real.log (3.141593 / 3 : ℝ) :=
      Real.log_lt_log (by positivity) (by linarith)
    have h2 : Real.log (3.141593 / 3 : ℝ) < (0.046118 : ℝ) := by
      apply log_lt_of_taylor7 <;> norm_num
    linarith
  constructor <;> linarith

private lemma log_23_div_8_gt : (1056052 : ℝ) / 10 ^ 6 < Real.log (23 / 8 : ℝ) := by
  -- `23 / 8 = 3 / (24 / 23)` => `log (23 / 8) = log 3 - log (24 / 23)`
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have h24_hi : Real.log (24 / 23 : ℝ) < (0.042560 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (23 / 8 : ℝ) = Real.log 3 - Real.log (24 / 23 : ℝ) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    congr 1; norm_num
  linarith

private lemma log_23_div_8_lt : Real.log (23 / 8 : ℝ) < (1056053 : ℝ) / 10 ^ 6 := by
  have h3 := Real.log_three_near_10
  have hhi3 : Real.log 3 < (1.098612289 : ℝ) := by linarith [(abs_sub_le_iff.mp h3).1]
  have h24_lo : (0.0425595 : ℝ) < Real.log (24 / 23 : ℝ) := by
    apply lt_log_of_taylor7 <;> norm_num
  have hrel : Real.log (23 / 8 : ℝ) = Real.log 3 - Real.log (24 / 23 : ℝ) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    congr 1; norm_num
  linarith

private lemma log_2867_div_1000_gt : (1053266 : ℝ) / 10 ^ 6 < Real.log (2867 / 1000 : ℝ) := by
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have hq_hi : Real.log (3000 / 2867 : ℝ) < (0.0453462 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (2867 / 1000 : ℝ) = Real.log 3 - Real.log (3000 / 2867 : ℝ) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    congr 1; norm_num
  linarith

private lemma log_11_div_4_gt : (10116 : ℝ) / 10 ^ 4 < Real.log (11 / 4 : ℝ) := by
  have h3 := Real.log_three_near_10
  have hlo3 : (1.098612288 : ℝ) < Real.log 3 := by linarith [(abs_sub_le_iff.mp h3).2]
  have hq_hi : Real.log (12 / 11 : ℝ) < (0.087012 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (11 / 4 : ℝ) = Real.log 3 - Real.log (12 / 11 : ℝ) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    congr 1; norm_num
  linarith

private lemma log_5_div_2_lt : Real.log (5 / 2 : ℝ) < (9163 : ℝ) / 10 ^ 4 := by
  have h5 := log_five_bounds.2
  have h2 := log_two_bounds.1
  rw [Real.log_div (by norm_num) (by norm_num)]
  linarith

private lemma log_51_div_20_lt : Real.log (51 / 20 : ℝ) < (936094 : ℝ) / 10 ^ 6 := by
  -- `51 / 20 = (5 / 2) * (51 / 50)`
  have h5 := log_five_bounds.2
  have h2 := log_two_bounds.1
  have hq : Real.log (51 / 50 : ℝ) < (0.019803 : ℝ) := by
    apply log_lt_of_taylor7 <;> norm_num
  have hrel : Real.log (51 / 20 : ℝ) = Real.log 5 - Real.log 2 + Real.log (51 / 50 : ℝ) := by
    rw [← Real.log_div (by norm_num) (by norm_num), ← Real.log_mul (by norm_num) (by norm_num)]
    congr 1; norm_num
  linarith

private lemma log_64_div_25_lt : Real.log (64 / 25 : ℝ) < (940015 : ℝ) / 10 ^ 6 := by
  -- `64 / 25 = 2^6 / 5^2`
  have h2 := log_two_bounds.2
  have h5 := log_five_bounds.1
  have hrel : Real.log (64 / 25 : ℝ) = 6 * Real.log 2 - 2 * Real.log 5 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (64 : ℝ) = 2 ^ 6 by norm_num, show (25 : ℝ) = 5 ^ 2 by norm_num,
      Real.log_pow, Real.log_pow]
    push_cast; ring
  linarith

/-- Elementary logarithmic sandwich for `u ≥ 0`:
`2 * u / (2 + u) ≤ log (1 + u) ≤ u - u ^ 2 / (2 * (1 + u))`. -/
private lemma log_one_add_sharp_sandwich {u : ℝ} (hu : 0 ≤ u) :
    2 * u / (2 + u) ≤ Real.log (1 + u) ∧
      Real.log (1 + u) ≤ u - u ^ 2 / (2 * (1 + u)) := by
  constructor
  · -- `h(t) = log (1 + t) - 2t / (2 + t)` has `h(0) = 0`, `h'(t) = t^2 / ((1 + t)(2 + t)^2) ≥ 0`
    let h : ℝ → ℝ := fun t => Real.log (1 + t) - 2 * t / (2 + t)
    have hderiv : ∀ t ∈ Set.Ici (0 : ℝ), HasDerivAt h (t ^ 2 / ((1 + t) * (2 + t) ^ 2)) t := by
      intro t ht
      have h1 : 0 < 1 + t := by linarith [Set.mem_Ici.mp ht]
      have h2 : 0 < 2 + t := by linarith [Set.mem_Ici.mp ht]
      have hd1 : HasDerivAt (fun s => Real.log (1 + s)) (1 / (1 + t)) t := by
        simpa using ((hasDerivAt_id t).const_add 1).log h1.ne'
      have hd2 : HasDerivAt (fun s => 2 * s / (2 + s)) (4 / (2 + t) ^ 2) t := by
        have hnum : HasDerivAt (fun s => 2 * s) 2 t := by simpa using (hasDerivAt_id t).const_mul 2
        have hden : HasDerivAt (fun s => 2 + s) 1 t := by simpa using (hasDerivAt_id t).const_add 2
        convert hnum.div hden h2.ne' using 1
        field_simp [h2.ne']; ring
      convert hd1.sub hd2 using 1
      field_simp [h1.ne', h2.ne']; ring
    have hmono : MonotoneOn h (Set.Ici 0) :=
      monotoneOn_of_deriv_nonneg (convex_Ici 0)
        (fun t ht => (hderiv t ht).continuousAt.continuousWithinAt)
        (fun t ht => (hderiv t (interior_subset ht)).differentiableAt.differentiableWithinAt)
        (fun t ht => by
          rw [(hderiv t (interior_subset ht)).deriv]
          have ht0 : 0 ≤ t := Set.mem_Ici.mp (interior_subset ht)
          positivity)
    have h0 : h 0 ≤ h u := hmono (Set.mem_Ici.mpr le_rfl) hu hu
    simp only [h, add_zero, Real.log_one, mul_zero, zero_div, sub_zero] at h0
    linarith
  · -- `g(t) = t - t^2 / (2(1 + t)) - log(1 + t)` has `g(0) = 0`, `g'(t) = t^2 / (2(1 + t)^2) ≥ 0`
    let g : ℝ → ℝ := fun t => t - t ^ 2 / (2 * (1 + t)) - Real.log (1 + t)
    have hderiv : ∀ t ∈ Set.Ici (0 : ℝ), HasDerivAt g (t ^ 2 / (2 * (1 + t) ^ 2)) t := by
      intro t ht
      have h1 : 0 < 1 + t := by linarith [Set.mem_Ici.mp ht]
      have hd_id : HasDerivAt (fun s => s) 1 t := hasDerivAt_id t
      have hd_q : HasDerivAt (fun s => s ^ 2 / (2 * (1 + s)))
          ((2 * t + t ^ 2) / (2 * (1 + t) ^ 2)) t := by
        have hnum : HasDerivAt (fun s => s ^ 2) (2 * t) t := by
          simpa using hasDerivAt_pow 2 t
        have hden : HasDerivAt (fun s => 2 * (1 + s)) 2 t := by
          simpa using ((hasDerivAt_id t).const_add 1).const_mul 2
        convert hnum.div hden (by positivity : 2 * (1 + t) ≠ 0) using 1
        field_simp [h1.ne']; ring
      have hd_log : HasDerivAt (fun s => Real.log (1 + s)) (1 / (1 + t)) t := by
        simpa using ((hasDerivAt_id t).const_add 1).log h1.ne'
      convert (hd_id.sub hd_q).sub hd_log using 1
      field_simp [h1.ne']; ring
    have hmono : MonotoneOn g (Set.Ici 0) :=
      monotoneOn_of_deriv_nonneg (convex_Ici 0)
        (fun t ht => (hderiv t ht).continuousAt.continuousWithinAt)
        (fun t ht => (hderiv t (interior_subset ht)).differentiableAt.differentiableWithinAt)
        (fun t ht => by
          rw [(hderiv t (interior_subset ht)).deriv]
          have ht0 : 0 ≤ t := Set.mem_Ici.mp (interior_subset ht)
          positivity)
    have h0 : g 0 ≤ g u := hmono (Set.mem_Ici.mpr le_rfl) hu hu
    simp only [g, add_zero, Real.log_one, zero_pow (by decide : 2 ≠ 0), zero_div, sub_zero] at h0
    linarith

/-- **Theorem 17.1 (100% Pure-Mathlib Unconditional — Two-Sided Robbins–Stirling Bound &
Exact Stirling Floor-Cancellation Theorem)**:
1. For every `m ≥ 1`:
   `m * log m - m + log m / 2 + log (2 * π) / 2 ≤ log (m!) ≤ m * log m - m + log m / 2 + log (2 * π) / 2 + 1 / (12 * m)`.
2. For every `m ≥ 1` and fractional part `r ∈ [0, 1]`, setting `x := m + r`, the exact
   floor-cancellation residual
   `δ(m, r) := ((m + 1/2) * log m - m) - (x * log x - x + (1/2 - r) * log x)`
   satisfies `-1 / 7 ≤ δ(m, r) ≤ 0` uniformly in `m` and `r`! -/
theorem stirling_log_factorial_two_sided_and_floor_cancellation :
    (∀ m : ℕ, 1 ≤ m →
      (m : ℝ) * Real.log m - m + Real.log m / 2 + Real.log (2 * Real.pi) / 2 ≤
        Real.log (m.factorial : ℝ) ∧
      Real.log (m.factorial : ℝ) ≤
        (m : ℝ) * Real.log m - m + Real.log m / 2 + Real.log (2 * Real.pi) / 2 +
          1 / (12 * (m : ℝ))) ∧
    (∀ (m : ℕ) (r : ℝ), 1 ≤ m → 0 ≤ r → r ≤ 1 →
      let x : ℝ := (m : ℝ) + r;
      -(1 : ℝ) / 7 ≤
        (((m : ℝ) + 1 / 2) * Real.log m - m) - (x * Real.log x - x + (1 / 2 - r) * Real.log x) ∧
      (((m : ℝ) + 1 / 2) * Real.log m - m) - (x * Real.log x - x + (1 / 2 - r) * Real.log x) ≤
        0) := by
  constructor
  · intro m hm
    have hm_ne : m ≠ 0 := by omega
    have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr (by omega)
    constructor
    · exact Stirling.le_log_factorial_stirling hm_ne
    · -- Telescoping Robbins's bound `log (stirlingSeq n) - log (stirlingSeq (n+1)) ≤ 1/(12 n(n+1))`
      have htele : ∀ N : ℕ,
          Real.log (Stirling.stirlingSeq m) - Real.log (Stirling.stirlingSeq (m + N)) ≤
            1 / (12 * (m : ℝ)) := by
        intro N
        let f : ℕ → ℝ := fun k => Real.log (Stirling.stirlingSeq (m + k))
        let g : ℕ → ℝ := fun k => 1 / (12 * ((m + k : ℕ) : ℝ))
        have hstep : ∀ k ∈ Finset.range N, f k - f (k + 1) ≤ g k - g (k + 1) := by
          intro k _
          have h1 := Stirling.log_stirlingSeq_sdiff_le (m + k)
          have hmk_pos : (0 : ℝ) < ((m + k : ℕ) : ℝ) := Nat.cast_pos.mpr (by omega)
          have hmk1_pos : (0 : ℝ) < ((m + k : ℕ) : ℝ) + 1 := by positivity
          have hdiff : g k - g (k + 1) =
              1 / (12 * ((m + k : ℕ) : ℝ) * (((m + k : ℕ) : ℝ) + 1)) := by
            dsimp only [g]
            have hcast : ((m + (k + 1) : ℕ) : ℝ) = ((m + k : ℕ) : ℝ) + 1 := by
              rw [show m + (k + 1) = (m + k) + 1 by omega]; push_cast; ring
            rw [hcast]
            field_simp [hmk_pos.ne', hmk1_pos.ne']
            ring
          rw [hdiff]
          simpa [f, add_assoc] using h1
        have hsum := Finset.sum_le_sum hstep
        rw [Finset.sum_range_sub', Finset.sum_range_sub'] at hsum
        simp only [f, g, add_zero] at hsum
        have hgN : 0 ≤ 1 / (12 * ((m + N : ℕ) : ℝ)) := by positivity
        linarith
      have htend_seq : Filter.Tendsto (fun N => Stirling.stirlingSeq (m + N))
          Filter.atTop (nhds (Real.sqrt Real.pi)) := by
        simpa [Function.comp_def, add_comm] using
          Stirling.tendsto_stirlingSeq_sqrt_pi.comp (Filter.tendsto_add_atTop_nat m)
      have htend_log : Filter.Tendsto (fun N => Real.log (Stirling.stirlingSeq (m + N)))
          Filter.atTop (nhds (Real.log (Real.sqrt Real.pi))) :=
        (Real.continuousAt_log (Real.sqrt_pos.mpr Real.pi_pos).ne').tendsto.comp htend_seq
      have htend_diff : Filter.Tendsto
          (fun N => Real.log (Stirling.stirlingSeq m) - Real.log (Stirling.stirlingSeq (m + N)))
          Filter.atTop (nhds (Real.log (Stirling.stirlingSeq m) - Real.log (Real.sqrt Real.pi))) :=
        tendsto_const_nhds.sub htend_log
      have hlim : Real.log (Stirling.stirlingSeq m) - Real.log (Real.sqrt Real.pi) ≤
          1 / (12 * (m : ℝ)) :=
        le_of_tendsto' htend_diff htele
      have hform := Stirling.log_stirlingSeq_formula m
      -- Relate `log (stirlingSeq m) = log (m!) - (m + 1/2) log m + m - log 2 / 2`
      have hfac_eq : Real.log (m.factorial : ℝ) =
          Real.log (Stirling.stirlingSeq m) +
            ((m : ℝ) * Real.log m - m + Real.log m / 2 + Real.log 2 / 2) := by
        have hs_pos : 0 < Stirling.stirlingSeq m := by
          obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm_ne
          exact Stirling.stirlingSeq'_pos k
        have hst : Stirling.stirlingSeq m =
            (m.factorial : ℝ) / (Real.sqrt (2 * (m : ℝ)) * ((m : ℝ) / Real.exp 1) ^ m) := rfl
        have hden_pos : 0 < Real.sqrt (2 * (m : ℝ)) * ((m : ℝ) / Real.exp 1) ^ m := by positivity
        rw [hst, Real.log_div (Nat.cast_pos.mpr (Nat.factorial_pos m)).ne' hden_pos.ne',
          Real.log_mul (Real.sqrt_pos.mpr (by positivity)).ne' (by positivity),
          Real.log_sqrt (by positivity), Real.log_mul (by norm_num) hm_pos.ne',
          Real.log_pow, Real.log_div hm_pos.ne' (Real.exp_pos 1).ne', Real.log_exp]
        ring
      have h2pi : Real.log (2 * Real.pi) / 2 = Real.log (Real.sqrt Real.pi) + Real.log 2 / 2 := by
        rw [Real.log_mul (by norm_num) Real.pi_pos.ne', Real.log_sqrt Real.pi_pos.le]
        ring
      linarith
  · intro m r hm hr0 hr1
    dsimp only
    have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr (by omega)
    have hm_ge1 : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
    have hx_pos : 0 < (m : ℝ) + r := by linarith
    have hu0 : 0 ≤ r / (m : ℝ) := by positivity
    have hlog_eq : Real.log ((m : ℝ) + r) = Real.log (m : ℝ) + Real.log (1 + r / (m : ℝ)) := by
      have hmul : (m : ℝ) + r = (m : ℝ) * (1 + r / (m : ℝ)) := by field_simp [hm_pos.ne']
      rw [hmul, Real.log_mul hm_pos.ne' (by positivity)]
    have hsimp : (((m : ℝ) + 1 / 2) * Real.log m - m) -
        (((m : ℝ) + r) * Real.log ((m : ℝ) + r) - ((m : ℝ) + r) +
          (1 / 2 - r) * Real.log ((m : ℝ) + r)) =
        r - ((m : ℝ) + 1 / 2) * Real.log (1 + r / (m : ℝ)) := by
      rw [hlog_eq]; ring
    rw [hsimp]
    obtain ⟨hlo_log, hhi_log⟩ := log_one_add_sharp_sandwich hu0
    constructor
    · -- Lower bound `-1/7 ≤ r - (m + 1/2) * log(1 + r/m)`
      have hstep1 : r - ((m : ℝ) + 1 / 2) * Real.log (1 + r / (m : ℝ)) ≥
          r - ((m : ℝ) + 1 / 2) * (r / (m : ℝ) - (r / (m : ℝ)) ^ 2 / (2 * (1 + r / (m : ℝ)))) := by
        nlinarith
      have hden_pos : 0 < 2 * (m : ℝ) * ((m : ℝ) + r) := by positivity
      have halg : r - ((m : ℝ) + 1 / 2) * (r / (m : ℝ) - (r / (m : ℝ)) ^ 2 / (2 * (1 + r / (m : ℝ)))) =
          -(r * (1 - r) * (m : ℝ) + r ^ 2 / 2) / (2 * (m : ℝ) * ((m : ℝ) + r)) := by
        have h1 : 1 + r / (m : ℝ) = ((m : ℝ) + r) / (m : ℝ) := by field_simp [hm_pos.ne']
        rw [h1]
        field_simp [hm_pos.ne', hx_pos.ne']
        ring
      have hpoly : 7 * (r * (1 - r) * (m : ℝ) + r ^ 2 / 2) ≤ 2 * (m : ℝ) * ((m : ℝ) + r) := by
        have hq : 0 ≤ (7 * r - 5) ^ 2 + 3 := by positivity
        nlinarith [sq_nonneg (m - 1 : ℝ), sq_nonneg (2 * r - 1 : ℝ)]
      have hdiv : -(1 : ℝ) / 7 ≤ -(r * (1 - r) * (m : ℝ) + r ^ 2 / 2) / (2 * (m : ℝ) * ((m : ℝ) + r)) := by
        rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 7) hden_pos]
        linarith
      linarith
    · -- Upper bound `r - (m + 1/2) * log(1 + r/m) ≤ 0`
      have hden_pos : 0 < 2 + r / (m : ℝ) := by positivity
      have h1 : r ≤ ((m : ℝ) + 1 / 2) * (2 * (r / (m : ℝ)) / (2 + r / (m : ℝ))) := by
        rw [← mul_div_assoc, le_div_iff₀ hden_pos]
        have hmul : ((m : ℝ) + 1 / 2) * (2 * (r / (m : ℝ))) = 2 * r + r / (m : ℝ) := by
          field_simp [hm_pos.ne']
        rw [hmul]
        have hrr : r ^ 2 ≤ r := by nlinarith
        have hdiv_le : r * (r / (m : ℝ)) ≤ r / (m : ℝ) := by
          rw [show r * (r / (m : ℝ)) = r ^ 2 / (m : ℝ) by ring]
          exact div_le_div_of_nonneg_right hrr hm_pos.le
        linarith
      have h2 : ((m : ℝ) + 1 / 2) * (2 * (r / (m : ℝ)) / (2 + r / (m : ℝ))) ≤
          ((m : ℝ) + 1 / 2) * Real.log (1 + r / (m : ℝ)) :=
        mul_le_mul_of_nonneg_left hlo_log (by positivity)
      linarith

end PillarI_StirlingAndLogBounds

section PillarI_ChebyshevSylvesterEngine

/-- Weighted floor sum `∑_{(c, d) ∈ L} c * ⌊t / d⌋` for a list of `(coeff, divisor)` pairs. -/
def floorSum (L : List (ℕ × ℕ)) (t : ℕ) : ℕ :=
  (L.map (fun p => p.1 * (t / p.2))).sum

/-- Total coefficient sum `∑_{(c, d) ∈ L} c`. -/
def coeffSum (L : List (ℕ × ℕ)) : ℕ :=
  (L.map Prod.fst).sum

/-- Weighted factorial product `∏_{(c, d) ∈ L} ⌊n / d⌋! ^ c`. -/
def facProd (L : List (ℕ × ℕ)) (n : ℕ) : ℕ :=
  (L.map (fun p => (n / p.2).factorial ^ p.1)).prod

lemma facProd_pos (L : List (ℕ × ℕ)) (n : ℕ) : 0 < facProd L n := by
  induction L with
  | nil => simp [facProd]
  | cons hd tl ih =>
    simp only [facProd, List.map_cons, List.prod_cons]
    exact Nat.mul_pos (pow_pos (Nat.factorial_pos _) _) ih

private lemma floorSum_cons (hd : ℕ × ℕ) (tl : List (ℕ × ℕ)) (t : ℕ) :
    floorSum (hd :: tl) t = hd.1 * (t / hd.2) + floorSum tl t := rfl

private lemma coeffSum_cons (hd : ℕ × ℕ) (tl : List (ℕ × ℕ)) :
    coeffSum (hd :: tl) = hd.1 + coeffSum tl := rfl

private lemma facProd_cons (hd : ℕ × ℕ) (tl : List (ℕ × ℕ)) (n : ℕ) :
    facProd (hd :: tl) n = (n / hd.2).factorial ^ hd.1 * facProd tl n := rfl

private lemma floorSum_add_period (L : List (ℕ × ℕ)) {D : ℕ} (hD : ∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D)
    (t : ℕ) :
    floorSum L (t + D) = floorSum L t + floorSum L D := by
  induction L with
  | nil => simp [floorSum]
  | cons hd tl ih =>
    rw [floorSum_cons, floorSum_cons, floorSum_cons]
    obtain ⟨hd_pos, hd_dvd⟩ := hD hd (List.mem_cons_self ..)
    have htl := ih fun p hp => hD p (List.mem_cons_of_mem hd hp)
    have hdiv : (t + D) / hd.2 = t / hd.2 + D / hd.2 := by
      rcases hd_dvd with ⟨q, hq⟩
      rw [hq, Nat.add_mul_div_left t q hd_pos, Nat.mul_div_cancel_left q hd_pos]
    rw [hdiv, mul_add, htl]
    ring

private lemma floorSum_reflect (L : List (ℕ × ℕ)) {D : ℕ} (hD : ∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D)
    {t : ℕ} (ht : t < D) :
    floorSum L t + floorSum L (D - 1 - t) + coeffSum L = floorSum L D := by
  induction L with
  | nil => simp [floorSum, coeffSum]
  | cons hd tl ih =>
    rw [floorSum_cons, floorSum_cons, floorSum_cons, coeffSum_cons]
    obtain ⟨hd_pos, hd_dvd⟩ := hD hd (List.mem_cons_self ..)
    have htl := ih fun p hp => hD p (List.mem_cons_of_mem hd hp)
    rcases hd_dvd with ⟨q, hq⟩
    have hq_pos : 1 ≤ q := Nat.pos_of_ne_zero fun h0 => by rw [h0, mul_zero] at hq; omega
    have hrefl : t / hd.2 + (D - 1 - t) / hd.2 + 1 = D / hd.2 := by
      rw [hq, Nat.mul_div_cancel_left q hd_pos]
      set a := t / hd.2
      set r := t % hd.2
      have ht_eq : hd.2 * a + r = t := Nat.div_add_mod t hd.2
      have hr_lt : r < hd.2 := Nat.mod_lt t hd_pos
      have ha_lt : a < q := by
        by_contra hge
        have : hd.2 * q ≤ hd.2 * a := Nat.mul_le_mul_left hd.2 (by omega)
        omega
      have hsub : hd.2 * q - 1 - t = hd.2 * (q - 1 - a) + (hd.2 - 1 - r) := by
        have hmul_sub : hd.2 * (q - 1 - a) + hd.2 * a + hd.2 = hd.2 * q := by
          have : (q - 1 - a) + a + 1 = q := by omega
          calc
            hd.2 * (q - 1 - a) + hd.2 * a + hd.2
                = hd.2 * ((q - 1 - a) + a + 1) := by ring
            _ = hd.2 * q := by rw [this]
        omega
      rw [hsub, Nat.mul_add_div hd_pos, Nat.div_eq_of_lt (by omega : hd.2 - 1 - r < hd.2)]
      omega
    have hmul : hd.1 * (t / hd.2) + hd.1 * ((D - 1 - t) / hd.2) + hd.1 = hd.1 * (D / hd.2) := by
      calc
        hd.1 * (t / hd.2) + hd.1 * ((D - 1 - t) / hd.2) + hd.1
            = hd.1 * (t / hd.2 + (D - 1 - t) / hd.2 + 1) := by ring
        _ = hd.1 * (D / hd.2) := by rw [hrefl]
    omega

/-- Legendre's theorem for `facProd L n`:
`v_p(facProd L n) = ∑_{r ∈ Ico 1 b} floorSum L (n / p ^ r)` for every `b > Nat.log p n`. -/
private lemma factorization_facProd (L : List (ℕ × ℕ)) {p n b : ℕ} (hp : p.Prime)
    (hb : Nat.log p n < b) :
    (facProd L n).factorization p = ∑ r ∈ Finset.Ico 1 b, floorSum L (n / p ^ r) := by
  have : Fact p.Prime := ⟨hp⟩
  induction L with
  | nil => simp [facProd, floorSum]
  | cons hd tl ih =>
    rw [facProd_cons]
    simp_rw [floorSum_cons]
    rw [Nat.factorization_mul (pow_pos (Nat.factorial_pos _) _).ne' (facProd_pos tl n).ne',
      Finsupp.add_apply, Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, ih,
      Finset.sum_add_distrib, ← Finset.mul_sum]
    congr 1
    rw [Nat.factorization_def _ hp]
    have hlog_le : Nat.log p (n / hd.2) < b :=
      lt_of_le_of_lt (Nat.log_mono_right (Nat.div_le_self n hd.2)) hb
    rw [padicValNat_factorial hlog_le]
    congr 1
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, mul_comm]

/-- **Theorem 17.2 (100% Pure-Mathlib Unconditional — General Period-`D` Chebyshev–Sylvester
Master Legendre Engine)**:
For ANY finite zero-slope weight lists `pos neg : List (ℕ × ℕ)` whose divisors all divide `D ≥ 1`
with `floorSum pos D = floorSum neg D`, and ANY `A B M : ℕ` (`1 ≤ M`):
1. **Exact Periodicity:** `floorSum pos (t + D) + floorSum neg t = floorSum neg (t + D) + floorSum pos t`.
2. **Exact Reflection Symmetry:** For `t < D`,
   `floorSum pos t + floorSum pos (D - 1 - t) + coeffSum pos = floorSum neg t + floorSum neg (D - 1 - t) + coeffSum neg`.
3. **Master Upper LCM Divisibility:** If `floorSum neg t ≤ floorSum pos t` for all `t < D` and
   `floorSum neg t + A ≤ floorSum pos t` for all `1 ≤ t < M`, then for **EVERY `n : ℕ`**:
   `blockLcm 0 n ^ A * facProd neg n ∣ facProd pos n * blockLcm 0 (n / M) ^ A`.
4. **Master Lower LCM Divisibility:** If `floorSum pos t ≤ floorSum neg t + B` for all `t < D`,
   then for **EVERY `n : ℕ`**:
   `facProd pos n ∣ facProd neg n * blockLcm 0 n ^ B`. -/
theorem chebyshev_sylvester_period_symmetry_and_divisibility
    (pos neg : List (ℕ × ℕ)) {D A B M : ℕ} (hD_pos : 1 ≤ D) (hM_pos : 1 ≤ M)
    (hpos_dvd : ∀ p ∈ pos, 0 < p.2 ∧ p.2 ∣ D)
    (hneg_dvd : ∀ p ∈ neg, 0 < p.2 ∧ p.2 ∣ D)
    (hzero : floorSum pos D = floorSum neg D) :
    (∀ t, floorSum pos (t + D) + floorSum neg t = floorSum neg (t + D) + floorSum pos t) ∧
    (∀ t, t < D →
      floorSum pos t + floorSum pos (D - 1 - t) + coeffSum pos =
        floorSum neg t + floorSum neg (D - 1 - t) + coeffSum neg) ∧
    ((∀ t, t < D → floorSum neg t ≤ floorSum pos t) →
     (∀ t, 1 ≤ t → t < M → floorSum neg t + A ≤ floorSum pos t) →
      ∀ n, blockLcm 0 n ^ A * facProd neg n ∣ facProd pos n * blockLcm 0 (n / M) ^ A) ∧
    ((∀ t, t < D → floorSum pos t ≤ floorSum neg t + B) →
      ∀ n, facProd pos n ∣ facProd neg n * blockLcm 0 n ^ B) := by
  have hper : ∀ t, floorSum pos (t + D) + floorSum neg t =
      floorSum neg (t + D) + floorSum pos t := fun t => by
    rw [floorSum_add_period pos hpos_dvd t, floorSum_add_period neg hneg_dvd t, hzero]
    ring
  have hper_mod : ∀ t, floorSum pos t + floorSum neg (t % D) =
      floorSum neg t + floorSum pos (t % D) := by
    intro t
    have hq : ∀ q, floorSum pos (t % D + D * q) + floorSum neg (t % D) =
        floorSum neg (t % D + D * q) + floorSum pos (t % D) := by
      intro q
      induction q with
      | zero => simp [add_comm]
      | succ q ih =>
        have hstep := hper (t % D + D * q)
        rw [show t % D + D * (q + 1) = (t % D + D * q) + D by ring]
        omega
    have h := hq (t / D)
    rwa [Nat.mod_add_div t D] at h
  have hrefl : ∀ t, t < D →
      floorSum pos t + floorSum pos (D - 1 - t) + coeffSum pos =
        floorSum neg t + floorSum neg (D - 1 - t) + coeffSum neg := fun t ht => by
    rw [floorSum_reflect pos hpos_dvd ht, floorSum_reflect neg hneg_dvd ht, hzero]
  refine ⟨hper, hrefl, ?_, ?_⟩
  · -- Master Upper LCM Divisibility
    intro hnonneg hA n
    have hnonneg_all : ∀ t, floorSum neg t ≤ floorSum pos t := fun t => by
      have hm := hper_mod t
      have h0 := hnonneg (t % D) (Nat.mod_lt t (by omega))
      omega
    have hlhs_ne : blockLcm 0 n ^ A * facProd neg n ≠ 0 :=
      (Nat.mul_pos (pow_pos (blockLcm_pos 0 n) A) (facProd_pos neg n)).ne'
    have hrhs_ne : facProd pos n * blockLcm 0 (n / M) ^ A ≠ 0 :=
      (Nat.mul_pos (facProd_pos pos n) (pow_pos (blockLcm_pos 0 (n / M)) A)).ne'
    rw [← Nat.factorization_le_iff_dvd hlhs_ne hrhs_ne]
    intro p
    by_cases hp : p.Prime
    · rw [Nat.factorization_mul (pow_pos (blockLcm_pos 0 n) A).ne' (facProd_pos neg n).ne',
        Nat.factorization_mul (facProd_pos pos n).ne' (pow_pos (blockLcm_pos 0 (n / M)) A).ne',
        Finsupp.add_apply, Finsupp.add_apply,
        Nat.factorization_pow, Nat.factorization_pow,
        Finsupp.smul_apply, Finsupp.smul_apply, smul_eq_mul, smul_eq_mul]
      by_cases hn0 : n = 0
      · subst hn0; simp [blockLcm, facProd]
      · have hn1 : 1 ≤ n := by omega
        set b := Nat.log p n + 1
        rw [factorization_facProd neg hp (Nat.lt_succ_self _),
          factorization_facProd pos hp (Nat.lt_succ_self _),
          factorization_blockLcm_zero hp hn1]
        have hlogM_eq : (blockLcm 0 (n / M)).factorization p = Nat.log p (n / M) := by
          by_cases hq0 : n / M = 0
          · rw [hq0]; simp [blockLcm]
          · exact factorization_blockLcm_zero hp (Nat.pos_of_ne_zero hq0)
        rw [hlogM_eq]
        have hlog_le : Nat.log p (n / M) ≤ Nat.log p n :=
          Nat.log_mono_right (Nat.div_le_self n M)
        -- Split `Ico 1 (Nat.log p n + 1)` into `Ico 1 (Nat.log p (n/M) + 1)` and `Ico (Nat.log p (n/M) + 1) b`
        set a := Nat.log p (n / M) + 1
        have ha_le_b : a ≤ b := by omega
        have h1_le_a : 1 ≤ a := by omega
        have hsplit : ∀ g : ℕ → ℕ,
            ∑ r ∈ Finset.Ico 1 b, g r =
              (∑ r ∈ Finset.Ico 1 a, g r) + (∑ r ∈ Finset.Ico a b, g r) :=
          fun g => (Finset.sum_Ico_consecutive g h1_le_a ha_le_b).symm
        rw [hsplit (fun r => floorSum neg (n / p ^ r)), hsplit (fun r => floorSum pos (n / p ^ r))]
        have hpart1 : ∑ r ∈ Finset.Ico 1 a, floorSum neg (n / p ^ r) ≤
            ∑ r ∈ Finset.Ico 1 a, floorSum pos (n / p ^ r) :=
          Finset.sum_le_sum fun r _ => hnonneg_all _
        have hpart2 : ∑ r ∈ Finset.Ico a b, (floorSum neg (n / p ^ r) + A) ≤
            ∑ r ∈ Finset.Ico a b, floorSum pos (n / p ^ r) := by
          refine Finset.sum_le_sum fun r hr => ?_
          have hr_b := Finset.mem_Ico.mp hr
          have hge1 : 1 ≤ n / p ^ r := by
            have hpow_le : p ^ r ≤ n := Nat.pow_le_of_le_log hn0 (by omega)
            exact Nat.div_pos hpow_le (pow_pos hp.pos r)
          have hltM : n / p ^ r < M := by
            by_contra hgeM
            push Not at hgeM
            have h1 : M * p ^ r ≤ n := by
              have := Nat.mul_le_mul_right (p ^ r) hgeM
              exact le_trans this (Nat.div_mul_le_self n (p ^ r))
            have h2 : p ^ r ≤ n / M := (Nat.le_div_iff_mul_le (by omega)).mpr (by rwa [mul_comm])
            have h3 : r ≤ Nat.log p (n / M) := Nat.le_log_of_pow_le hp.one_lt h2
            omega
          exact hA (n / p ^ r) hge1 hltM
        rw [Finset.sum_add_distrib, Finset.sum_const, Nat.card_Ico, smul_eq_mul] at hpart2
        have hcard : b - a = Nat.log p n - Nat.log p (n / M) := by omega
        rw [hcard] at hpart2
        have hmul_sub : A * Nat.log p n = A * Nat.log p (n / M) + (Nat.log p n - Nat.log p (n / M)) * A := by
          have : Nat.log p n = Nat.log p (n / M) + (Nat.log p n - Nat.log p (n / M)) := by omega
          conv_lhs => rw [this]
          ring
        omega
    · simp [Nat.factorization_eq_zero_of_not_prime _ hp]
  · -- Master Lower LCM Divisibility
    intro hB n
    have hB_all : ∀ t, floorSum pos t ≤ floorSum neg t + B := fun t => by
      have hm := hper_mod t
      have h0 := hB (t % D) (Nat.mod_lt t (by omega))
      omega
    have hlhs_ne : facProd pos n ≠ 0 := (facProd_pos pos n).ne'
    have hrhs_ne : facProd neg n * blockLcm 0 n ^ B ≠ 0 :=
      (Nat.mul_pos (facProd_pos neg n) (pow_pos (blockLcm_pos 0 n) B)).ne'
    rw [← Nat.factorization_le_iff_dvd hlhs_ne hrhs_ne]
    intro p
    by_cases hp : p.Prime
    · rw [Nat.factorization_mul (facProd_pos neg n).ne' (pow_pos (blockLcm_pos 0 n) B).ne',
        Finsupp.add_apply, Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]
      by_cases hn0 : n = 0
      · subst hn0; simp [blockLcm, facProd]
      · have hn1 : 1 ≤ n := by omega
        set b := Nat.log p n + 1
        rw [factorization_facProd pos hp (Nat.lt_succ_self _),
          factorization_facProd neg hp (Nat.lt_succ_self _),
          factorization_blockLcm_zero hp hn1]
        have hsum : ∑ r ∈ Finset.Ico 1 b, floorSum pos (n / p ^ r) ≤
            ∑ r ∈ Finset.Ico 1 b, (floorSum neg (n / p ^ r) + B) :=
          Finset.sum_le_sum fun r _ => hB_all _
        rw [Finset.sum_add_distrib, Finset.sum_const, Nat.card_Ico, smul_eq_mul] at hsum
        have hcard : b - 1 = Nat.log p n := by omega
        rw [hcard, mul_comm] at hsum
        exact hsum
    · simp [Nat.factorization_eq_zero_of_not_prime _ hp]

end PillarI_ChebyshevSylvesterEngine

section PillarI_Elkies5040AnalyticBridge

/-- A `7`-smooth Chebyshev–Sylvester term `(c, d)` carrying its explicit prime exponents
`d = 2^e2 * 3^e3 * 5^e5 * 7^e7`. -/
private structure Term7 where
  c : ℕ
  d : ℕ
  e2 : ℕ
  e3 : ℕ
  e5 : ℕ
  e7 : ℕ
deriving DecidableEq

private def Term7.toPair (x : Term7) : ℕ × ℕ := (x.c, x.d)

private def Term7.valid (x : Term7) : Bool :=
  decide (0 < x.d) && decide (5040 % x.d = 0) &&
    decide (x.d = 2 ^ x.e2 * 3 ^ x.e3 * 5 ^ x.e5 * 7 ^ x.e7)

private def Term7.ldLo (x : Term7) : ℕ :=
  x.e2 * 693147 + x.e3 * 1098612 + x.e5 * 1609437 + x.e7 * 1945910

private def Term7.ldHi (x : Term7) : ℕ :=
  x.e2 * 693148 + x.e3 * 1098613 + x.e5 * 1609438 + x.e7 * 1945911

private lemma Term7.log_eq {x : Term7} (hx : x.valid = true) :
    Real.log (x.d : ℝ) =
      (x.e2 : ℝ) * Real.log 2 + (x.e3 : ℝ) * Real.log 3 +
      (x.e5 : ℝ) * Real.log 5 + (x.e7 : ℝ) * Real.log 7 := by
  have hd : x.d = 2 ^ x.e2 * 3 ^ x.e3 * 5 ^ x.e5 * 7 ^ x.e7 := by
    simp only [Term7.valid, Bool.and_eq_true, decide_eq_true_eq] at hx
    exact hx.2
  rw [hd]
  push_cast
  rw [Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow, Real.log_pow, Real.log_pow]

private lemma Term7.log_bounds {x : Term7} (hx : x.valid = true) :
    (x.ldLo : ℝ) / 10 ^ 6 ≤ Real.log (x.d : ℝ) ∧ Real.log (x.d : ℝ) ≤ (x.ldHi : ℝ) / 10 ^ 6 := by
  rw [Term7.log_eq hx]
  unfold Term7.ldLo Term7.ldHi
  push_cast
  obtain ⟨h2l, h2h⟩ := log_two_bounds
  obtain ⟨h3l, h3h⟩ := log_three_bounds
  obtain ⟨h5l, h5h⟩ := log_five_bounds
  obtain ⟨h7l, h7h⟩ := log_seven_bounds
  have he2 : (0 : ℝ) ≤ x.e2 := Nat.cast_nonneg _
  have he3 : (0 : ℝ) ≤ x.e3 := Nat.cast_nonneg _
  have he5 : (0 : ℝ) ≤ x.e5 := Nat.cast_nonneg _
  have he7 : (0 : ℝ) ≤ x.e7 := Nat.cast_nonneg _
  have a2l := mul_le_mul_of_nonneg_left h2l.le he2
  have a3l := mul_le_mul_of_nonneg_left h3l.le he3
  have a5l := mul_le_mul_of_nonneg_left h5l.le he5
  have a7l := mul_le_mul_of_nonneg_left h7l.le he7
  have a2h := mul_le_mul_of_nonneg_left h2h.le he2
  have a3h := mul_le_mul_of_nonneg_left h3h.le he3
  have a5h := mul_le_mul_of_nonneg_left h5h.le he5
  have a7h := mul_le_mul_of_nonneg_left h7h.le he7
  constructor <;> linarith

/-- Binary-tree structural checker over `[lo, lo + 2^depth)`. -/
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

/-- Exact Stirling expansion of `log (facProd L n)` for `n ≥ D` (`d ∣ D` for all terms in `L`),
yielding BOTH upper and lower bounds in terms of `t = n % D`! -/
private lemma log_facProd_stirling_bounds (L : List (ℕ × ℕ)) {D n : ℕ}
    (hD_pos : 0 < D) (hD : ∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D) (hn : D ≤ n) :
    let t := n % D
    let base : ℝ :=
      (L.map fun p => (p.1 : ℝ) * (((n : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) - (n : ℝ) / p.2 +
        (1 / 2 - ((t % p.2 : ℕ) : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) +
        Real.log (2 * Real.pi) / 2)).sum
    base - (coeffSum L : ℝ) / 7 ≤ Real.log (facProd L n : ℝ) ∧
    Real.log (facProd L n : ℝ) ≤ base + (coeffSum L : ℝ) / 12 := by
  induction L with
  | nil =>
    simp [facProd, coeffSum]
  | cons hd tl ih =>
    obtain ⟨hd_pos, hd_dvd⟩ := hD hd (List.mem_cons_self ..)
    obtain ⟨ih_lo, ih_hi⟩ := ih fun p hp => hD p (List.mem_cons_of_mem hd hp)
    rw [facProd_cons, coeffSum_cons]
    simp only [List.map_cons, List.sum_cons]
    rw [Nat.cast_mul, Nat.cast_pow, Real.log_mul (pow_pos (Nat.cast_pos.mpr (Nat.factorial_pos _)) _).ne'
      (Nat.cast_pos.mpr (facProd_pos tl n)).ne', Real.log_pow]
    set m := n / hd.2
    have hm1 : 1 ≤ m := by
      have hd_le_D : hd.2 ≤ D := Nat.le_of_dvd hD_pos hd_dvd
      exact Nat.div_pos (le_trans hd_le_D hn) hd_pos
    have hmod_eq : n % hd.2 = (n % D) % hd.2 := by
      rcases hd_dvd with ⟨q, hq⟩
      have h1 : n = (n / D) * (hd.2 * q) + n % D := by
        rw [← hq, mul_comm]; exact (Nat.div_add_mod n D).symm
      conv_lhs => rw [h1, show (n / D) * (hd.2 * q) + n % D =
        n % D + hd.2 * ((n / D) * q) by ring]
      exact Nat.add_mul_mod_self_left _ _ _
    set r : ℝ := (((n % D) % hd.2 : ℕ) : ℝ) / (hd.2 : ℝ)
    have hr0 : 0 ≤ r := by positivity
    have hr1 : r ≤ 1 := by
      have hlt : (n % D) % hd.2 < hd.2 := Nat.mod_lt _ hd_pos
      exact (div_le_one (Nat.cast_pos.mpr hd_pos)).mpr (by exact_mod_cast hlt.le)
    have hx_eq : (n : ℝ) / (hd.2 : ℝ) = (m : ℝ) + r := by
      have hdm : hd.2 * m + (n % D) % hd.2 = n := by
        rw [← hmod_eq]; exact Nat.div_add_mod n hd.2
      have hcast : (hd.2 : ℝ) * (m : ℝ) + (((n % D) % hd.2 : ℕ) : ℝ) = (n : ℝ) := by
        exact_mod_cast hdm
      have hd_ne : (hd.2 : ℝ) ≠ 0 := (Nat.cast_pos.mpr hd_pos).ne'
      dsimp only [r]
      field_simp [hd_ne]
      linarith
    obtain ⟨hst_lo, hst_hi⟩ := stirling_log_factorial_two_sided_and_floor_cancellation.1 m hm1
    obtain ⟨hfc_lo, hfc_hi⟩ :=
      stirling_log_factorial_two_sided_and_floor_cancellation.2 m r hm1 hr0 hr1
    have h12_le : (1 : ℝ) / (12 * (m : ℝ)) ≤ 1 / 12 := by
      have hm_ge1 : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm1
      have : (12 : ℝ) ≤ 12 * (m : ℝ) := by linarith
      exact one_div_le_one_div_of_le (by norm_num) this
    have hterm_lo :
        (((n : ℝ) / hd.2) * Real.log ((n : ℝ) / hd.2) - (n : ℝ) / hd.2 +
          (1 / 2 - r) * Real.log ((n : ℝ) / hd.2) + Real.log (2 * Real.pi) / 2) - 1 / 7 ≤
        Real.log (m.factorial : ℝ) := by
      rw [hx_eq] at *
      linarith
    have hterm_hi :
        Real.log (m.factorial : ℝ) ≤
        (((n : ℝ) / hd.2) * Real.log ((n : ℝ) / hd.2) - (n : ℝ) / hd.2 +
          (1 / 2 - r) * Real.log ((n : ℝ) / hd.2) + Real.log (2 * Real.pi) / 2) + 1 / 12 := by
      rw [hx_eq] at *
      linarith
    have hc0 : (0 : ℝ) ≤ (hd.1 : ℝ) := Nat.cast_nonneg _
    have hm_lo := mul_le_mul_of_nonneg_left hterm_lo hc0
    have hm_hi := mul_le_mul_of_nonneg_left hterm_hi hc0
    push_cast
    constructor <;> linarith

/-- Algebraic simplification of the Stirling `base` difference `base_pos - base_neg` for any
zero-slope pair `(pos, neg)` with divisors dividing `D`, anchored at a reference scale `n0 > 0`
(`n ≥ D`, `t = n % D`):
`base_pos - base_neg = n * α_raw + ((f(t) + (cPos - cNeg)/2)) * log(n / n0) + S_n0(t) + C_const`
where `S_n0(t) = ∑ c * (t / d) * log(n0 / d) - α_raw * t`! -/
private lemma stirling_base_diff_eq (pos neg : List (ℕ × ℕ)) {D n : ℕ} {n0 : ℝ}
    (hD_pos : 1 ≤ D) (hn : D ≤ n) (hn0 : 0 < n0)
    (hpos_dvd : ∀ p ∈ pos, 0 < p.2 ∧ p.2 ∣ D)
    (hneg_dvd : ∀ p ∈ neg, 0 < p.2 ∧ p.2 ∣ D)
    (hzero : floorSum pos D = floorSum neg D) :
    let t := n % D
    let baseOf : List (ℕ × ℕ) → ℝ := fun L =>
      (L.map fun p => (p.1 : ℝ) * (((n : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) - (n : ℝ) / p.2 +
        (1 / 2 - ((t % p.2 : ℕ) : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) +
        Real.log (2 * Real.pi) / 2)).sum
    let alphaRaw : ℝ :=
      ((neg.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum) -
      ((pos.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum)
    let wSum : List (ℕ × ℕ) → ℝ := fun L =>
      (L.map fun p => (p.1 : ℝ) * ((t / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum
    let logC : List (ℕ × ℕ) → ℝ := fun L =>
      (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum
    baseOf pos - baseOf neg =
      (n : ℝ) * alphaRaw +
      (((floorSum pos t : ℝ) - (floorSum neg t : ℝ)) +
        ((coeffSum pos : ℝ) - (coeffSum neg : ℝ)) / 2) * Real.log ((n : ℝ) / n0) +
      (wSum pos - wSum neg - alphaRaw * (t : ℝ)) +
      (((coeffSum pos : ℝ) - (coeffSum neg : ℝ)) / 2) * (Real.log n0 + Real.log (2 * Real.pi)) -
      (logC pos - logC neg) / 2 := by
  set t := n % D
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr (by omega)
  have hD_pos_r : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr (by omega)
  -- Helper: expand `baseOf L` linearly into 5 clean list sums
  have hexpand : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D) →
      (L.map fun p => (p.1 : ℝ) * (((n : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) - (n : ℝ) / p.2 +
        (1 / 2 - ((t % p.2 : ℕ) : ℝ) / p.2) * Real.log ((n : ℝ) / p.2) +
        Real.log (2 * Real.pi) / 2)).sum =
      ((n : ℝ) * (Real.log n - 1) - (t : ℝ) * Real.log n) *
        (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum +
      (-(n : ℝ) + (t : ℝ)) * (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum +
      ((floorSum L t : ℝ) + (coeffSum L : ℝ) / 2) * Real.log ((n : ℝ) / n0) +
      (L.map fun p => (p.1 : ℝ) * ((t / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum +
      ((coeffSum L : ℝ) / 2) * (Real.log n0 + Real.log (2 * Real.pi)) -
      (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum / 2 := by
    intro L hL
    induction L with
    | nil => simp [floorSum, coeffSum]
    | cons hd tl ih =>
      obtain ⟨hd_pos, _⟩ := hL hd (List.mem_cons_self ..)
      have htl := ih fun p hp => hL p (List.mem_cons_of_mem hd hp)
      have hd_pos_r : (0 : ℝ) < (hd.2 : ℝ) := Nat.cast_pos.mpr hd_pos
      have hmod_r : ((t % hd.2 : ℕ) : ℝ) / (hd.2 : ℝ) =
          (t : ℝ) / (hd.2 : ℝ) - ((t / hd.2 : ℕ) : ℝ) := by
        have hdm : hd.2 * (t / hd.2) + t % hd.2 = t := Nat.div_add_mod t hd.2
        have hcast : (hd.2 : ℝ) * ((t / hd.2 : ℕ) : ℝ) + ((t % hd.2 : ℕ) : ℝ) = (t : ℝ) := by
          exact_mod_cast hdm
        field_simp [hd_pos_r.ne']
        linarith
      have hlog_nd : Real.log ((n : ℝ) / (hd.2 : ℝ)) = Real.log n - Real.log hd.2 :=
        Real.log_div hn_pos.ne' hd_pos_r.ne'
      have hlog_nn0 : Real.log ((n : ℝ) / n0) = Real.log n - Real.log n0 :=
        Real.log_div hn_pos.ne' hn0.ne'
      have hlog_n0d : Real.log (n0 / (hd.2 : ℝ)) = Real.log n0 - Real.log hd.2 :=
        Real.log_div hn0.ne' hd_pos_r.ne'
      rw [floorSum_cons, coeffSum_cons]
      simp only [List.map_cons, List.sum_cons, Nat.cast_add, Nat.cast_mul]
      rw [htl, hmod_r, hlog_nd, hlog_nn0, hlog_n0d]
      ring
  -- Also prove `∑_{pos} c/d = ∑_{neg} c/d` from `floorSum pos D = floorSum neg D`!
  have hslope : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D) →
      (floorSum L D : ℝ) = (D : ℝ) * (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
    intro L hL
    induction L with
    | nil => simp [floorSum]
    | cons hd tl ih =>
      obtain ⟨hd_pos, hd_dvd⟩ := hL hd (List.mem_cons_self ..)
      have htl := ih fun p hp => hL p (List.mem_cons_of_mem hd hp)
      rw [floorSum_cons]
      simp only [List.map_cons, List.sum_cons, Nat.cast_add, Nat.cast_mul]
      rw [mul_add, ← htl]
      congr 1
      rcases hd_dvd with ⟨q, hq⟩
      have hd_pos_r : (0 : ℝ) < (hd.2 : ℝ) := Nat.cast_pos.mpr hd_pos
      rw [hq, Nat.mul_div_cancel_left q hd_pos]
      push_cast
      field_simp [hd_pos_r.ne']
  have hslope_eq : (pos.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum =
      (neg.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
    have h1 := hslope pos hpos_dvd
    have h2 := hslope neg hneg_dvd
    have hz : (floorSum pos D : ℝ) = (floorSum neg D : ℝ) := by exact_mod_cast hzero
    nlinarith
  dsimp only
  rw [hexpand pos hpos_dvd, hexpand neg hneg_dvd, hslope_eq]
  ring

/-! ### Exact Elkies `D = 5040` Upper (48-term) and Lower (41-term) Weight Tables -/

private def elkiesUpPos7 : List Term7 := [
  ⟨18, 1, 0, 0, 0, 0⟩, ⟨18, 6, 1, 1, 0, 0⟩, ⟨18, 10, 1, 0, 1, 0⟩, ⟨18, 15, 0, 1, 1, 0⟩,
  ⟨18, 21, 0, 1, 0, 1⟩, ⟨18, 28, 2, 0, 0, 1⟩, ⟨36, 36, 2, 2, 0, 0⟩, ⟨36, 60, 2, 1, 1, 0⟩,
  ⟨8, 80, 4, 0, 1, 0⟩, ⟨37, 90, 1, 2, 1, 0⟩, ⟨18, 126, 1, 2, 0, 1⟩, ⟨17, 144, 4, 2, 0, 0⟩,
  ⟨72, 210, 1, 1, 1, 1⟩, ⟨6, 280, 3, 0, 1, 1⟩, ⟨26, 315, 0, 2, 1, 1⟩, ⟨3, 336, 4, 1, 0, 1⟩,
  ⟨18, 360, 3, 2, 1, 0⟩, ⟨45, 504, 3, 2, 0, 1⟩, ⟨21, 560, 4, 0, 1, 1⟩, ⟨23, 840, 3, 1, 1, 1⟩
]

private def elkiesUpNeg7 : List Term7 := [
  ⟨18, 2, 1, 0, 0, 0⟩, ⟨18, 3, 0, 1, 0, 0⟩, ⟨18, 5, 0, 0, 1, 0⟩, ⟨18, 7, 0, 0, 0, 1⟩,
  ⟨18, 12, 2, 1, 0, 0⟩, ⟨18, 18, 1, 2, 0, 0⟩, ⟨18, 20, 2, 0, 1, 0⟩, ⟨36, 30, 1, 1, 1, 0⟩,
  ⟨18, 42, 1, 1, 0, 1⟩, ⟨18, 45, 0, 2, 1, 0⟩, ⟨18, 63, 0, 2, 0, 1⟩, ⟨18, 72, 3, 2, 0, 0⟩,
  ⟨9, 84, 2, 1, 0, 1⟩, ⟨36, 105, 0, 1, 1, 1⟩, ⟨18, 112, 4, 0, 0, 1⟩, ⟨7, 140, 2, 0, 1, 1⟩,
  ⟨9, 168, 3, 1, 0, 1⟩, ⟨55, 180, 2, 2, 1, 0⟩, ⟨8, 240, 4, 1, 1, 0⟩, ⟨27, 252, 2, 2, 0, 1⟩,
  ⟨46, 420, 2, 1, 1, 1⟩, ⟨31, 630, 1, 2, 1, 1⟩, ⟨8, 720, 4, 2, 1, 0⟩, ⟨36, 1008, 4, 2, 0, 1⟩,
  ⟨1, 1260, 2, 2, 1, 1⟩, ⟨30, 1680, 4, 1, 1, 1⟩, ⟨10, 2520, 3, 2, 1, 1⟩, ⟨39, 5040, 4, 2, 1, 1⟩
]

private def elkiesLoPos7 : List Term7 := [
  ⟨2, 1, 0, 0, 0, 0⟩, ⟨2, 6, 1, 1, 0, 0⟩, ⟨2, 14, 1, 0, 0, 1⟩, ⟨2, 20, 2, 0, 1, 0⟩,
  ⟨2, 24, 3, 1, 0, 0⟩, ⟨2, 35, 0, 0, 1, 1⟩, ⟨2, 36, 2, 2, 0, 0⟩, ⟨2, 56, 3, 0, 0, 1⟩,
  ⟨2, 84, 2, 1, 0, 1⟩, ⟨2, 126, 1, 2, 0, 1⟩, ⟨2, 144, 4, 2, 0, 0⟩, ⟨3, 210, 1, 1, 1, 1⟩,
  ⟨1, 240, 4, 1, 1, 0⟩, ⟨2, 280, 3, 0, 1, 1⟩, ⟨1, 336, 4, 1, 0, 1⟩, ⟨2, 360, 3, 2, 1, 0⟩,
  ⟨5, 504, 3, 2, 0, 1⟩, ⟨1, 630, 1, 2, 1, 1⟩, ⟨2, 840, 3, 1, 1, 1⟩, ⟨1, 1260, 2, 2, 1, 1⟩,
  ⟨2, 1680, 4, 1, 1, 1⟩, ⟨5, 5040, 4, 2, 1, 1⟩
]

private def elkiesLoNeg7 : List Term7 := [
  ⟨2, 2, 1, 0, 0, 0⟩, ⟨2, 3, 0, 1, 0, 0⟩, ⟨2, 5, 0, 0, 1, 0⟩, ⟨2, 7, 0, 0, 0, 1⟩,
  ⟨2, 12, 2, 1, 0, 0⟩, ⟨2, 18, 1, 2, 0, 0⟩, ⟨2, 28, 2, 0, 0, 1⟩, ⟨2, 40, 3, 0, 1, 0⟩,
  ⟨2, 42, 1, 1, 0, 1⟩, ⟨2, 70, 1, 0, 1, 1⟩, ⟨2, 72, 3, 2, 0, 0⟩, ⟨2, 168, 3, 1, 0, 1⟩,
  ⟨2, 180, 2, 2, 1, 0⟩, ⟨4, 252, 2, 2, 0, 1⟩, ⟨1, 315, 0, 2, 1, 1⟩, ⟨3, 420, 2, 1, 1, 1⟩,
  ⟨3, 560, 4, 0, 1, 1⟩, ⟨2, 1008, 4, 2, 0, 1⟩, ⟨1, 2520, 3, 2, 1, 1⟩
]

private def elkiesUpPos : List (ℕ × ℕ) := elkiesUpPos7.map Term7.toPair
private def elkiesUpNeg : List (ℕ × ℕ) := elkiesUpNeg7.map Term7.toPair
private def elkiesLoPos : List (ℕ × ℕ) := elkiesLoPos7.map Term7.toPair
private def elkiesLoNeg : List (ℕ × ℕ) := elkiesLoNeg7.map Term7.toPair

private lemma elkies_all_valid :
    elkiesUpPos7.all Term7.valid = true ∧ elkiesUpNeg7.all Term7.valid = true ∧
    elkiesLoPos7.all Term7.valid = true ∧ elkiesLoNeg7.all Term7.valid = true := by
  refine ⟨by decide, by decide, by decide, by decide⟩

private lemma elkies_zero_slope_and_coeffs :
    floorSum elkiesUpPos 5040 = floorSum elkiesUpNeg 5040 ∧
    floorSum elkiesLoPos 5040 = floorSum elkiesLoNeg 5040 ∧
    coeffSum elkiesUpPos = 474 ∧ coeffSum elkiesUpNeg = 604 ∧
    coeffSum elkiesLoPos = 47 ∧ coeffSum elkiesLoNeg = 40 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩

private lemma list_dvd_5040_of_valid (L : List Term7) (h : L.all Term7.valid = true) :
    ∀ p ∈ L.map Term7.toPair, 0 < p.2 ∧ p.2 ∣ 5040 := by
  intro p hp
  rcases List.mem_map.mp hp with ⟨x, hx, rfl⟩
  have hv := List.all_eq_true.mp h x hx
  simp only [Term7.valid, Bool.and_eq_true, decide_eq_true_eq] at hv
  exact ⟨hv.1.1, Nat.dvd_of_mod_eq_zero hv.1.2⟩

/-- Generic exact `7`-smooth evaluation of `∑ c * log d` and `5040 * ∑ c * log d / d`. -/
private lemma sum7_log_eq (L : List Term7) (h : L.all Term7.valid = true) :
    ((L.map Term7.toPair).map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum =
      ((L.map fun x => x.c * x.e2).sum : ℕ) * Real.log 2 +
      ((L.map fun x => x.c * x.e3).sum : ℕ) * Real.log 3 +
      ((L.map fun x => x.c * x.e5).sum : ℕ) * Real.log 5 +
      ((L.map fun x => x.c * x.e7).sum : ℕ) * Real.log 7 := by
  induction L with
  | nil => simp
  | cons x tl ih =>
    simp only [List.all_cons, Bool.and_eq_true] at h
    simp only [List.map_cons, List.sum_cons, Term7.toPair, Nat.cast_add, Nat.cast_mul]
    rw [ih h.2, Term7.log_eq h.1]
    ring

private lemma sum7_log_div_eq (L : List Term7) (h : L.all Term7.valid = true) :
    (5040 : ℝ) * ((L.map Term7.toPair).map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum =
      ((L.map fun x => x.c * (5040 / x.d) * x.e2).sum : ℕ) * Real.log 2 +
      ((L.map fun x => x.c * (5040 / x.d) * x.e3).sum : ℕ) * Real.log 3 +
      ((L.map fun x => x.c * (5040 / x.d) * x.e5).sum : ℕ) * Real.log 5 +
      ((L.map fun x => x.c * (5040 / x.d) * x.e7).sum : ℕ) * Real.log 7 := by
  induction L with
  | nil => simp
  | cons x tl ih =>
    simp only [List.all_cons, Bool.and_eq_true] at h
    simp only [List.map_cons, List.sum_cons, Term7.toPair, Nat.cast_add, Nat.cast_mul]
    rw [mul_add, ih h.2, Term7.log_eq h.1]
    have hv := h.1
    simp only [Term7.valid, Bool.and_eq_true, decide_eq_true_eq] at hv
    have hd_pos : (0 : ℝ) < (x.d : ℝ) := Nat.cast_pos.mpr hv.1.1
    have hd_dvd : x.d ∣ 5040 := Nat.dvd_of_mod_eq_zero hv.1.2
    have hmul : (x.d : ℝ) * ((5040 / x.d : ℕ) : ℝ) = (5040 : ℝ) := by
      exact_mod_cast Nat.mul_div_cancel' hd_dvd
    have hq : (5040 : ℝ) / (x.d : ℝ) = ((5040 / x.d : ℕ) : ℝ) := by
      field_simp [hd_pos.ne']; linarith
    have hterm : (5040 : ℝ) * ((x.c : ℝ) * ((x.e2 : ℝ) * Real.log 2 + (x.e3 : ℝ) * Real.log 3 +
        (x.e5 : ℝ) * Real.log 5 + (x.e7 : ℝ) * Real.log 7) / (x.d : ℝ)) =
        (x.c : ℝ) * ((5040 / x.d : ℕ) : ℝ) * ((x.e2 : ℝ) * Real.log 2 + (x.e3 : ℝ) * Real.log 3 +
        (x.e5 : ℝ) * Real.log 5 + (x.e7 : ℝ) * Real.log 7) := by
      rw [← hq]; ring
    rw [hterm]
    ring

/-- Generic `7`-smooth bounding of `10^6 * ∑ c * (t / d) * log (n0 / d)` by integer sums. -/
private lemma sum7_weighted_floor_bounds (L : List Term7) (h : L.all Term7.valid = true)
    {n0 : ℝ} (hn0_pos : 0 < n0) {l0Lo l0Hi : ℕ} (hl0 : (l0Lo : ℝ) / 10 ^ 6 ≤ Real.log n0 ∧
      Real.log n0 ≤ (l0Hi : ℝ) / 10 ^ 6)
    (hge : L.all (fun x => decide (x.ldHi ≤ l0Lo)) = true) (t : ℕ) :
    ((L.map fun x => x.c * (l0Lo - x.ldHi) * (t / x.d)).sum : ℕ) ≤
      (10 ^ 6 : ℝ) * ((L.map Term7.toPair).map fun p =>
        (p.1 : ℝ) * ((t / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum ∧
    (10 ^ 6 : ℝ) * ((L.map Term7.toPair).map fun p =>
        (p.1 : ℝ) * ((t / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum ≤
      ((L.map fun x => x.c * (l0Hi - x.ldLo) * (t / x.d)).sum : ℕ) := by
  induction L with
  | nil => simp
  | cons x tl ih =>
    simp only [List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h hge
    obtain ⟨ih_lo, ih_hi⟩ := ih h.2 hge.2
    simp only [List.map_cons, List.sum_cons, Term7.toPair, Nat.cast_add, Nat.cast_mul]
    rw [mul_add]
    have hv := h.1
    simp only [Term7.valid, Bool.and_eq_true, decide_eq_true_eq] at hv
    have hd_pos : (0 : ℝ) < (x.d : ℝ) := Nat.cast_pos.mpr hv.1.1
    obtain ⟨hxl, hxh⟩ := Term7.log_bounds h.1
    have hlo_le_hi : x.ldLo ≤ x.ldHi := by
      unfold Term7.ldLo Term7.ldHi; omega
    have hsub1 : ((l0Lo - x.ldHi : ℕ) : ℝ) = (l0Lo : ℝ) - (x.ldHi : ℝ) := Nat.cast_sub hge.1
    have hsub2 : ((l0Hi - x.ldLo : ℕ) : ℝ) = (l0Hi : ℝ) - (x.ldLo : ℝ) :=
      Nat.cast_sub (by
        have : l0Lo ≤ l0Hi := by
          have : (l0Lo : ℝ) ≤ (l0Hi : ℝ) := by linarith
          exact_mod_cast this
        omega)
    have hdiv : Real.log (n0 / (x.d : ℝ)) = Real.log n0 - Real.log (x.d : ℝ) :=
      Real.log_div hn0_pos.ne' hd_pos.ne'
    have hfac_nonneg : (0 : ℝ) ≤ (x.c : ℝ) * ((t / x.d : ℕ) : ℝ) := by positivity
    have h1 : ((l0Lo : ℝ) - (x.ldHi : ℝ)) ≤ (10 ^ 6 : ℝ) * (Real.log n0 - Real.log (x.d : ℝ)) := by
      linarith
    have h2 : (10 ^ 6 : ℝ) * (Real.log n0 - Real.log (x.d : ℝ)) ≤ ((l0Hi : ℝ) - (x.ldLo : ℝ)) := by
      linarith
    have hm1 := mul_le_mul_of_nonneg_left h1 hfac_nonneg
    have hm2 := mul_le_mul_of_nonneg_left h2 hfac_nonneg
    rw [hdiv, hsub1, hsub2]
    constructor <;> linarith

/-! #### Fast Inline Pure-`ℕ` Evaluators & Binary-Tree Kernel Certificates for `D = 5040` -/

private def elkiesUpFPos (t : ℕ) : ℕ :=
  18 * (t / 1) + 18 * (t / 6) + 18 * (t / 10) + 18 * (t / 15) +
  18 * (t / 21) + 18 * (t / 28) + 36 * (t / 36) + 36 * (t / 60) +
  8 * (t / 80) + 37 * (t / 90) + 18 * (t / 126) + 17 * (t / 144) +
  72 * (t / 210) + 6 * (t / 280) + 26 * (t / 315) + 3 * (t / 336) +
  18 * (t / 360) + 45 * (t / 504) + 21 * (t / 560) + 23 * (t / 840)

private def elkiesUpFNeg (t : ℕ) : ℕ :=
  18 * (t / 2) + 18 * (t / 3) + 18 * (t / 5) + 18 * (t / 7) +
  18 * (t / 12) + 18 * (t / 18) + 18 * (t / 20) + 36 * (t / 30) +
  18 * (t / 42) + 18 * (t / 45) + 18 * (t / 63) + 18 * (t / 72) +
  9 * (t / 84) + 36 * (t / 105) + 18 * (t / 112) + 7 * (t / 140) +
  9 * (t / 168) + 55 * (t / 180) + 8 * (t / 240) + 27 * (t / 252) +
  46 * (t / 420) + 31 * (t / 630) + 8 * (t / 720) + 36 * (t / 1008) +
  1 * (t / 1260) + 30 * (t / 1680) + 10 * (t / 2520) + 39 * (t / 5040)

private def elkiesUpWPosHi (t : ℕ) : ℕ :=
  161034894 * (t / 1) + 128783232 * (t / 6) + 119588382 * (t / 10) + 112290012 * (t / 15) +
  106233498 * (t / 21) + 101055222 * (t / 28) + 193063140 * (t / 36) + 174673440 * (t / 60) +
  36514864 * (t / 80) + 164523275 * (t / 90) + 73981836 * (t / 126) + 67601707 * (t / 144) +
  259147944 * (t / 210) + 19869570 * (t / 280) + 83039112 * (t / 315) + 9387819 * (t / 336) +
  55085058 * (t / 360) + 122571360 * (t / 504) + 54987408 * (t / 560) + 50898609 * (t / 840)

private def elkiesUpWNegLo (t : ℕ) : ℕ :=
  148558032 * (t / 2) + 141259662 * (t / 3) + 132064812 * (t / 5) + 126008298 * (t / 7) +
  116306334 * (t / 12) + 109007964 * (t / 18) + 107111484 * (t / 20) + 199626228 * (t / 30) +
  93756600 * (t / 42) + 92514744 * (t / 45) + 86458230 * (t / 63) + 84054636 * (t / 72) +
  40639968 * (t / 84) + 154526760 * (t / 105) + 76101642 * (t / 112) + 28033089 * (t / 140) +
  34401636 * (t / 168) + 206437660 * (t / 180) + 27725832 * (t / 240) + 92257353 * (t / 252) +
  133681244 * (t / 420) + 77520119 * (t / 630) + 18936928 * (t / 720) + 73103148 * (t / 1008) +
  1807501 * (t / 1260) + 45594540 * (t / 1680) + 11143530 * (t / 2520) + 16426995 * (t / 5040)

private def elkiesUpWPosLo (t : ℕ) : ℕ :=
  161034696 * (t / 1) + 128782998 * (t / 6) + 119588148 * (t / 10) + 112289778 * (t / 15) +
  106233264 * (t / 21) + 101054970 * (t / 28) + 193062600 * (t / 36) + 174672900 * (t / 60) +
  36514736 * (t / 80) + 164522720 * (t / 90) + 73981566 * (t / 126) + 67601418 * (t / 144) +
  259146864 * (t / 210) + 19869474 * (t / 280) + 83038722 * (t / 315) + 9387768 * (t / 336) +
  55084752 * (t / 360) + 122570595 * (t / 504) + 54987051 * (t / 560) + 50898218 * (t / 840)

private def elkiesUpWNegHi (t : ℕ) : ℕ :=
  148558248 * (t / 2) + 141259878 * (t / 3) + 132065028 * (t / 5) + 126008514 * (t / 7) +
  116306586 * (t / 12) + 109008216 * (t / 18) + 107111736 * (t / 20) + 199626732 * (t / 30) +
  93756852 * (t / 42) + 92514996 * (t / 45) + 86458482 * (t / 63) + 84054924 * (t / 72) +
  40640103 * (t / 84) + 154527264 * (t / 105) + 76101930 * (t / 112) + 28033194 * (t / 140) +
  34401780 * (t / 168) + 206438540 * (t / 180) + 27725968 * (t / 240) + 92257785 * (t / 252) +
  133681980 * (t / 420) + 77520615 * (t / 630) + 18937072 * (t / 720) + 73103796 * (t / 1008) +
  1807518 * (t / 1260) + 45595080 * (t / 1680) + 11143710 * (t / 2520) + 16427736 * (t / 5040)

private def elkiesLoFPos (t : ℕ) : ℕ :=
  2 * (t / 1) + 2 * (t / 6) + 2 * (t / 14) + 2 * (t / 20) +
  2 * (t / 24) + 2 * (t / 35) + 2 * (t / 36) + 2 * (t / 56) +
  2 * (t / 84) + 2 * (t / 126) + 2 * (t / 144) + 3 * (t / 210) +
  1 * (t / 240) + 2 * (t / 280) + 1 * (t / 336) + 2 * (t / 360) +
  5 * (t / 504) + 1 * (t / 630) + 2 * (t / 840) + 1 * (t / 1260) +
  2 * (t / 1680) + 5 * (t / 5040)

private def elkiesLoFNeg (t : ℕ) : ℕ :=
  2 * (t / 2) + 2 * (t / 3) + 2 * (t / 5) + 2 * (t / 7) +
  2 * (t / 12) + 2 * (t / 18) + 2 * (t / 28) + 2 * (t / 40) +
  2 * (t / 42) + 2 * (t / 70) + 2 * (t / 72) + 2 * (t / 168) +
  2 * (t / 180) + 4 * (t / 252) + 1 * (t / 315) + 3 * (t / 420) +
  3 * (t / 560) + 2 * (t / 1008) + 1 * (t / 2520)

private def elkiesLoWPosLo (t : ℕ) : ℕ :=
  17081814 * (t / 1) + 13498292 * (t / 6) + 11803696 * (t / 14) + 11090346 * (t / 20) +
  10725700 * (t / 24) + 9971116 * (t / 35) + 9914770 * (t / 36) + 9031104 * (t / 56) +
  8220174 * (t / 84) + 7409244 * (t / 126) + 7142178 * (t / 144) + 9581391 * (t / 210) +
  3060264 * (t / 240) + 5812228 * (t / 280) + 2723791 * (t / 336) + 5309598 * (t / 360) +
  11591630 * (t / 504) + 2095184 * (t / 630) + 3615002 * (t / 840) + 1402036 * (t / 1260) +
  2228706 * (t / 1680) + 78700 * (t / 5040)

private def elkiesLoWNegHi (t : ℕ) : ℕ :=
  15695542 * (t / 2) + 14884612 * (t / 3) + 13862962 * (t / 5) + 13190016 * (t / 7) +
  12112024 * (t / 12) + 11301094 * (t / 18) + 10417428 * (t / 28) + 9704080 * (t / 40) +
  9606498 * (t / 42) + 8584848 * (t / 70) + 8528506 * (t / 72) + 6833910 * (t / 168) +
  6695926 * (t / 180) + 12045960 * (t / 252) + 2788347 * (t / 315) + 7501995 * (t / 420) +
  6638949 * (t / 560) + 3250392 * (t / 1008) + 708906 * (t / 2520)

private def elkiesLoWPosHi (t : ℕ) : ℕ :=
  17081836 * (t / 1) + 13498318 * (t / 6) + 11803722 * (t / 14) + 11090374 * (t / 20) +
  10725730 * (t / 24) + 9971142 * (t / 35) + 9914800 * (t / 36) + 9031134 * (t / 56) +
  8220204 * (t / 84) + 7409274 * (t / 126) + 7142212 * (t / 144) + 9581436 * (t / 210) +
  3060281 * (t / 240) + 5812260 * (t / 280) + 2723808 * (t / 336) + 5309632 * (t / 360) +
  11591715 * (t / 504) + 2095200 * (t / 630) + 3615036 * (t / 840) + 1402053 * (t / 1260) +
  2228742 * (t / 1680) + 78795 * (t / 5040)

private def elkiesLoWNegLo (t : ℕ) : ℕ :=
  15695518 * (t / 2) + 14884588 * (t / 3) + 13862938 * (t / 5) + 13189992 * (t / 7) +
  12111996 * (t / 12) + 11301066 * (t / 18) + 10417400 * (t / 28) + 9704050 * (t / 40) +
  9606470 * (t / 42) + 8584820 * (t / 70) + 8528474 * (t / 72) + 6833878 * (t / 168) +
  6695894 * (t / 180) + 12045896 * (t / 252) + 2788332 * (t / 315) + 7501947 * (t / 420) +
  6638898 * (t / 560) + 3250356 * (t / 1008) + 708888 * (t / 2520)

private lemma floorSum_elkiesUpPos_eq (t : ℕ) : floorSum elkiesUpPos t = elkiesUpFPos t := by
  simp only [floorSum, elkiesUpPos, elkiesUpPos7, Term7.toPair, List.map, List.sum_cons,
    List.sum_nil, add_zero, elkiesUpFPos]
  ring

private lemma floorSum_elkiesUpNeg_eq (t : ℕ) : floorSum elkiesUpNeg t = elkiesUpFNeg t := by
  simp only [floorSum, elkiesUpNeg, elkiesUpNeg7, Term7.toPair, List.map, List.sum_cons,
    List.sum_nil, add_zero, elkiesUpFNeg]
  ring

private lemma floorSum_elkiesLoPos_eq (t : ℕ) : floorSum elkiesLoPos t = elkiesLoFPos t := by
  simp only [floorSum, elkiesLoPos, elkiesLoPos7, Term7.toPair, List.map, List.sum_cons,
    List.sum_nil, add_zero, elkiesLoFPos]
  ring

private lemma floorSum_elkiesLoNeg_eq (t : ℕ) : floorSum elkiesLoNeg t = elkiesLoFNeg t := by
  simp only [floorSum, elkiesLoNeg, elkiesLoNeg7, Term7.toPair, List.map, List.sum_cons,
    List.sum_nil, add_zero, elkiesLoFNeg]
  ring

private lemma elkiesUpW_eqs (t : ℕ) :
    (elkiesUpPos7.map fun x => x.c * (8946383 - x.ldLo) * (t / x.d)).sum = elkiesUpWPosHi t ∧
    (elkiesUpNeg7.map fun x => x.c * (8946372 - x.ldHi) * (t / x.d)).sum = elkiesUpWNegLo t ∧
    (elkiesUpPos7.map fun x => x.c * (8946372 - x.ldHi) * (t / x.d)).sum = elkiesUpWPosLo t ∧
    (elkiesUpNeg7.map fun x => x.c * (8946383 - x.ldLo) * (t / x.d)).sum = elkiesUpWNegHi t := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  · simp only [elkiesUpPos7, elkiesUpNeg7, Term7.ldLo, Term7.ldHi, List.map, List.sum_cons,
      List.sum_nil, add_zero, elkiesUpWPosHi, elkiesUpWNegLo, elkiesUpWPosLo, elkiesUpWNegHi]
    ring

private lemma elkiesLoW_eqs (t : ℕ) :
    (elkiesLoPos7.map fun x => x.c * (8540907 - x.ldHi) * (t / x.d)).sum = elkiesLoWPosLo t ∧
    (elkiesLoNeg7.map fun x => x.c * (8540918 - x.ldLo) * (t / x.d)).sum = elkiesLoWNegHi t ∧
    (elkiesLoPos7.map fun x => x.c * (8540918 - x.ldLo) * (t / x.d)).sum = elkiesLoWPosHi t ∧
    (elkiesLoNeg7.map fun x => x.c * (8540907 - x.ldHi) * (t / x.d)).sum = elkiesLoWNegLo t := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  · simp only [elkiesLoPos7, elkiesLoNeg7, Term7.ldLo, Term7.ldHi, List.map, List.sum_cons,
      List.sum_nil, add_zero, elkiesLoWPosLo, elkiesLoWNegHi, elkiesLoWPosHi, elkiesLoWNegLo]
    ring

/-- Combined half-period checker (`t < 2520`) for Elkies `D = 5040` upper identity:
verifies `0 ≤ f(t) ≤ 130` AND `-597e9 ≤ 5040 * S_7680(t) ≤ 2844e9` simultaneously! -/
private def checkElkiesUpHalf (t : ℕ) : Bool :=
  if 2520 ≤ t then true
  else
    decide (elkiesUpFNeg t ≤ elkiesUpFPos t) &&
    decide (elkiesUpFPos t ≤ elkiesUpFNeg t + 130) &&
    decide (5040 * elkiesUpWPosHi t ≤ 5040 * elkiesUpWNegLo t + 94587072738 * t + 2844000000000) &&
    decide (5040 * elkiesUpWNegHi t + 94587160146 * t ≤ 5040 * elkiesUpWPosLo t + 597000000000)

private lemma elkiesUpHalf_0 : checkTree checkElkiesUpHalf 8 0 = true := by decide
private lemma elkiesUpHalf_1 : checkTree checkElkiesUpHalf 8 256 = true := by decide
private lemma elkiesUpHalf_2 : checkTree checkElkiesUpHalf 8 512 = true := by decide
private lemma elkiesUpHalf_3 : checkTree checkElkiesUpHalf 8 768 = true := by decide
private lemma elkiesUpHalf_4 : checkTree checkElkiesUpHalf 8 1024 = true := by decide
private lemma elkiesUpHalf_5 : checkTree checkElkiesUpHalf 8 1280 = true := by decide
private lemma elkiesUpHalf_6 : checkTree checkElkiesUpHalf 8 1536 = true := by decide
private lemma elkiesUpHalf_7 : checkTree checkElkiesUpHalf 8 1792 = true := by decide
private lemma elkiesUpHalf_8 : checkTree checkElkiesUpHalf 8 2048 = true := by decide
private lemma elkiesUpHalf_9 : checkTree checkElkiesUpHalf 8 2304 = true := by decide

private lemma elkiesUp_M100 :
    checkTree (fun t => decide (t == 0 || 100 ≤ t || elkiesUpFNeg t + 18 ≤ elkiesUpFPos t)) 7 0 =
      true := by decide

/-- Combined half-period checker (`t < 2520`) for Elkies `D = 5040` lower identity:
verifies `-9 ≤ f(t) ≤ 2` AND `-115e9 ≤ 5040 * S_5120(t) ≤ 166e9` simultaneously! -/
private def checkElkiesLoHalf (t : ℕ) : Bool :=
  if 2520 ≤ t then true
  else
    decide (elkiesLoFPos t ≤ elkiesLoFNeg t + 2) &&
    decide (elkiesLoFNeg t ≤ elkiesLoFPos t + 9) &&
    decide (5040 * elkiesLoWNegHi t + 9492457631 * t ≤ 5040 * elkiesLoWPosLo t + 115000000000) &&
    decide (5040 * elkiesLoWPosHi t ≤ 5040 * elkiesLoWNegLo t + 9492449163 * t + 166000000000)

private lemma elkiesLoHalf_0 : checkTree checkElkiesLoHalf 8 0 = true := by decide
private lemma elkiesLoHalf_1 : checkTree checkElkiesLoHalf 8 256 = true := by decide
private lemma elkiesLoHalf_2 : checkTree checkElkiesLoHalf 8 512 = true := by decide
private lemma elkiesLoHalf_3 : checkTree checkElkiesLoHalf 8 768 = true := by decide
private lemma elkiesLoHalf_4 : checkTree checkElkiesLoHalf 8 1024 = true := by decide
private lemma elkiesLoHalf_5 : checkTree checkElkiesLoHalf 8 1280 = true := by decide
private lemma elkiesLoHalf_6 : checkTree checkElkiesLoHalf 8 1536 = true := by decide
private lemma elkiesLoHalf_7 : checkTree checkElkiesLoHalf 8 1792 = true := by decide
private lemma elkiesLoHalf_8 : checkTree checkElkiesLoHalf 8 2048 = true := by decide
private lemma elkiesLoHalf_9 : checkTree checkElkiesLoHalf 8 2304 = true := by decide

private lemma elkiesUpHalf_all {t : ℕ} (ht : t < 2520) :
    checkElkiesUpHalf t = true := by
  have h0 : t / 256 < 10 := by omega
  set q := t / 256
  have hlo : 256 * q ≤ t := Nat.mul_div_le t 256
  have hhi : t < 256 * q + 2 ^ 8 := by omega
  interval_cases q
  · exact checkTree_sound checkElkiesUpHalf 8 0 elkiesUpHalf_0 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 256 elkiesUpHalf_1 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 512 elkiesUpHalf_2 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 768 elkiesUpHalf_3 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 1024 elkiesUpHalf_4 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 1280 elkiesUpHalf_5 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 1536 elkiesUpHalf_6 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 1792 elkiesUpHalf_7 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 2048 elkiesUpHalf_8 t hlo hhi
  · exact checkTree_sound checkElkiesUpHalf 8 2304 elkiesUpHalf_9 t hlo hhi

private lemma elkiesLoHalf_all {t : ℕ} (ht : t < 2520) :
    checkElkiesLoHalf t = true := by
  have h0 : t / 256 < 10 := by omega
  set q := t / 256
  have hlo : 256 * q ≤ t := Nat.mul_div_le t 256
  have hhi : t < 256 * q + 2 ^ 8 := by omega
  interval_cases q
  · exact checkTree_sound checkElkiesLoHalf 8 0 elkiesLoHalf_0 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 256 elkiesLoHalf_1 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 512 elkiesLoHalf_2 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 768 elkiesLoHalf_3 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 1024 elkiesLoHalf_4 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 1280 elkiesLoHalf_5 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 1536 elkiesLoHalf_6 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 1792 elkiesLoHalf_7 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 2048 elkiesLoHalf_8 t hlo hhi
  · exact checkTree_sound checkElkiesLoHalf 8 2304 elkiesLoHalf_9 t hlo hhi

/-- Exact reflection symmetry of the weighted floor-sum residual `H(t) = S(t) + C_const`:
for ANY zero-slope pair `(pos, neg)` with divisors dividing `D`, for `t < D`:
`S(t) + S(D - 1 - t) = α_raw - (coeffSum pos - coeffSum neg) * log n0 + (logC pos - logC neg)`. -/
private lemma wSum_reflect (L : List (ℕ × ℕ)) {D : ℕ} {n0 : ℝ}
    (hD : ∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ D) (hn0 : 0 < n0) {t : ℕ} (ht : t < D) :
    (L.map fun p => (p.1 : ℝ) * ((t / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum +
    (L.map fun p => (p.1 : ℝ) * (((D - 1 - t) / p.2 : ℕ) : ℝ) * Real.log (n0 / (p.2 : ℝ))).sum =
    (D : ℝ) * (L.map fun p => (p.1 : ℝ) * Real.log (n0 / (p.2 : ℝ)) / (p.2 : ℝ)).sum -
    (coeffSum L : ℝ) * Real.log n0 +
    (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum := by
  induction L with
  | nil => simp [coeffSum]
  | cons hd tl ih =>
    obtain ⟨hd_pos, hd_dvd⟩ := hD hd (List.mem_cons_self ..)
    have htl := ih fun p hp => hD p (List.mem_cons_of_mem hd hp)
    rw [coeffSum_cons]
    simp only [List.map_cons, List.sum_cons, Nat.cast_add]
    rcases hd_dvd with ⟨q, hq⟩
    have hq_pos : 1 ≤ q := Nat.pos_of_ne_zero fun h0 => by rw [h0, mul_zero] at hq; omega
    have hd_pos_r : (0 : ℝ) < (hd.2 : ℝ) := Nat.cast_pos.mpr hd_pos
    have hrefl_n : t / hd.2 + (D - 1 - t) / hd.2 + 1 = q := by
      set a := t / hd.2
      set r := t % hd.2
      have ht_eq : hd.2 * a + r = t := Nat.div_add_mod t hd.2
      have hr_lt : r < hd.2 := Nat.mod_lt t hd_pos
      have ha_lt : a < q := by
        by_contra hge
        have : hd.2 * q ≤ hd.2 * a := Nat.mul_le_mul_left hd.2 (by omega)
        omega
      have hsub : hd.2 * q - 1 - t = hd.2 * (q - 1 - a) + (hd.2 - 1 - r) := by
        have hmul_sub : hd.2 * (q - 1 - a) + hd.2 * a + hd.2 = hd.2 * q := by
          have : (q - 1 - a) + a + 1 = q := by omega
          calc
            hd.2 * (q - 1 - a) + hd.2 * a + hd.2 = hd.2 * ((q - 1 - a) + a + 1) := by ring
            _ = hd.2 * q := by rw [this]
        omega
      rw [hq, hsub, Nat.mul_add_div hd_pos, Nat.div_eq_of_lt (by omega : hd.2 - 1 - r < hd.2)]
      omega
    have hrefl_r : ((t / hd.2 : ℕ) : ℝ) + (((D - 1 - t) / hd.2 : ℕ) : ℝ) = (q : ℝ) - 1 := by
      have : ((t / hd.2 : ℕ) : ℝ) + (((D - 1 - t) / hd.2 : ℕ) : ℝ) + 1 = (q : ℝ) := by
        exact_mod_cast hrefl_n
      linarith
    have hD_r : (D : ℝ) = (hd.2 : ℝ) * (q : ℝ) := by exact_mod_cast hq
    have hlog_div : Real.log (n0 / (hd.2 : ℝ)) = Real.log n0 - Real.log (hd.2 : ℝ) :=
      Real.log_div hn0.ne' hd_pos_r.ne'
    have hhead :
        (hd.1 : ℝ) * ((t / hd.2 : ℕ) : ℝ) * Real.log (n0 / (hd.2 : ℝ)) +
        (hd.1 : ℝ) * (((D - 1 - t) / hd.2 : ℕ) : ℝ) * Real.log (n0 / (hd.2 : ℝ)) =
        (D : ℝ) * ((hd.1 : ℝ) * Real.log (n0 / (hd.2 : ℝ)) / (hd.2 : ℝ)) -
        (hd.1 : ℝ) * Real.log n0 + (hd.1 : ℝ) * Real.log (hd.2 : ℝ) := by
      have h1 : (hd.1 : ℝ) * ((t / hd.2 : ℕ) : ℝ) * Real.log (n0 / (hd.2 : ℝ)) +
          (hd.1 : ℝ) * (((D - 1 - t) / hd.2 : ℕ) : ℝ) * Real.log (n0 / (hd.2 : ℝ)) =
          (hd.1 : ℝ) * (((t / hd.2 : ℕ) : ℝ) + (((D - 1 - t) / hd.2 : ℕ) : ℝ)) *
            Real.log (n0 / (hd.2 : ℝ)) := by ring
      rw [h1, hrefl_r, hD_r, hlog_div]
      field_simp [hd_pos_r.ne']
      ring
    rw [mul_add, add_mul]
    linarith

/-- Analytic Elkies `D = 5040` Upper Master Inequality:
for ALL `n ≥ 7680`:
`18 * Real.log (blockLcm 0 n) ≤ 18 * Real.log (blockLcm 0 (n / 100)) + (94587160146 / 5040e6) * n + 65 * Real.log (n / 7680) + 380.25`! -/
private lemma elkies_upper_log_master {n : ℕ} (hn : 7680 ≤ n) :
    18 * Real.log (blockLcm 0 n : ℝ) ≤
      18 * Real.log (blockLcm 0 (n / 100) : ℝ) +
      (94587160146 : ℝ) / (5040 * 10 ^ 6) * (n : ℝ) +
      65 * Real.log ((n : ℝ) / 7680) + (38025 : ℝ) / 100 := by
  have hval := elkies_all_valid
  have hzc := elkies_zero_slope_and_coeffs
  have hpos_dvd := list_dvd_5040_of_valid elkiesUpPos7 hval.1
  have hneg_dvd := list_dvd_5040_of_valid elkiesUpNeg7 hval.2.1
  obtain ⟨_, hrefl_f, hup_dvd, _⟩ := chebyshev_sylvester_period_symmetry_and_divisibility
    elkiesUpPos elkiesUpNeg (D := 5040) (A := 18) (B := 0) (M := 100)
    (by decide) (by decide) hpos_dvd hneg_dvd hzc.1
  have hf_bounds : ∀ t, t < 5040 →
      floorSum elkiesUpNeg t ≤ floorSum elkiesUpPos t ∧
      floorSum elkiesUpPos t ≤ floorSum elkiesUpNeg t + 130 := by
    intro t ht
    by_cases hlt : t < 2520
    · have hc := elkiesUpHalf_all hlt
      simp only [checkElkiesUpHalf, show ¬ 2520 ≤ t by omega, ↓reduceIte, Bool.and_eq_true,
        decide_eq_true_eq] at hc
      rw [floorSum_elkiesUpPos_eq, floorSum_elkiesUpNeg_eq]
      exact ⟨hc.1.1.1, hc.1.1.2⟩
    · have ht' : 5040 - 1 - t < 2520 := by omega
      have hc := elkiesUpHalf_all ht'
      simp only [checkElkiesUpHalf, show ¬ 2520 ≤ 5040 - 1 - t by omega, ↓reduceIte,
        Bool.and_eq_true, decide_eq_true_eq] at hc
      have hr := hrefl_f t ht
      simp only [hzc.2.2.1, hzc.2.2.2.1, floorSum_elkiesUpPos_eq, floorSum_elkiesUpNeg_eq] at hr
      rw [floorSum_elkiesUpPos_eq, floorSum_elkiesUpNeg_eq]
      omega
  have hf_M100 : ∀ t, 1 ≤ t → t < 100 → floorSum elkiesUpNeg t + 18 ≤ floorSum elkiesUpPos t := by
    intro t h1 h2
    have hc := checkTree_sound _ 7 0 elkiesUp_M100 t (by omega) (by omega)
    simp only [decide_eq_true_eq, Bool.or_eq_true, beq_iff_eq] at hc
    rw [floorSum_elkiesUpPos_eq, floorSum_elkiesUpNeg_eq]
    rcases hc with (h0 | hge) | hok
    · omega
    · omega
    · exact hok
  have hdvd := hup_dvd (fun t ht => (hf_bounds t ht).1) hf_M100 n
  have hle_nat : blockLcm 0 n ^ 18 * facProd elkiesUpNeg n ≤
      facProd elkiesUpPos n * blockLcm 0 (n / 100) ^ 18 :=
    Nat.le_of_dvd (Nat.mul_pos (facProd_pos _ _) (pow_pos (blockLcm_pos _ _) 18)) hdvd
  have hle_real : ((blockLcm 0 n ^ 18 * facProd elkiesUpNeg n : ℕ) : ℝ) ≤
      ((facProd elkiesUpPos n * blockLcm 0 (n / 100) ^ 18 : ℕ) : ℝ) := by exact_mod_cast hle_nat
  have hlog_le := Real.log_le_log
    (by exact_mod_cast Nat.mul_pos (pow_pos (blockLcm_pos 0 n) 18) (facProd_pos _ _)) hle_real
  rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_pow, Nat.cast_pow,
    Real.log_mul (pow_pos (Nat.cast_pos.mpr (blockLcm_pos 0 n)) 18).ne'
      (Nat.cast_pos.mpr (facProd_pos _ _)).ne',
    Real.log_mul (Nat.cast_pos.mpr (facProd_pos _ _)).ne'
      (pow_pos (Nat.cast_pos.mpr (blockLcm_pos 0 (n / 100))) 18).ne',
    Real.log_pow, Real.log_pow] at hlog_le
  have hst_pos := (log_facProd_stirling_bounds elkiesUpPos (by decide) hpos_dvd (by omega : 5040 ≤ n)).2
  have hst_neg := (log_facProd_stirling_bounds elkiesUpNeg (by decide) hneg_dvd (by omega : 5040 ≤ n)).1
  have hbase := stirling_base_diff_eq elkiesUpPos elkiesUpNeg (D := 5040) (n := n) (n0 := 7680)
    (by decide) (by omega) (by norm_num) hpos_dvd hneg_dvd hzc.1
  set t := n % 5040
  have ht_lt : t < 5040 := Nat.mod_lt n (by decide)
  have h7680_log : Real.log (7680 : ℝ) = 9 * Real.log 2 + Real.log 3 + Real.log 5 := by
    rw [show (7680 : ℝ) = 2 ^ 9 * 3 * 5 by norm_num,
      Real.log_mul (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity), Real.log_pow]
    push_cast; ring
  have h7680_bds : (8946372 : ℝ) / 10 ^ 6 ≤ Real.log (7680 : ℝ) ∧
      Real.log (7680 : ℝ) ≤ (8946383 : ℝ) / 10 ^ 6 := by
    rw [h7680_log]
    obtain ⟨h2l, h2h⟩ := log_two_bounds
    obtain ⟨h3l, h3h⟩ := log_three_bounds
    obtain ⟨h5l, h5h⟩ := log_five_bounds
    constructor <;> linarith
  set alphaRaw : ℝ :=
    ((elkiesUpNeg.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum) -
    ((elkiesUpPos.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum)
  have halpha_exact : (5040 : ℝ) * alphaRaw =
      40430 * Real.log 2 + 24609 * Real.log 3 + 11890 * Real.log 5 + 10479 * Real.log 7 := by
    have h1 := sum7_log_div_eq elkiesUpPos7 hval.1
    have h2 := sum7_log_div_eq elkiesUpNeg7 hval.2.1
    have hc1 : (elkiesUpPos7.map fun x => x.c * (5040 / x.d) * x.e2).sum = 59496 ∧
        (elkiesUpPos7.map fun x => x.c * (5040 / x.d) * x.e3).sum = 49513 ∧
        (elkiesUpPos7.map fun x => x.c * (5040 / x.d) * x.e5).sum = 23551 ∧
        (elkiesUpPos7.map fun x => x.c * (5040 / x.d) * x.e7).sum = 11354 :=
      ⟨by decide, by decide, by decide, by decide⟩
    have hc2 : (elkiesUpNeg7.map fun x => x.c * (5040 / x.d) * x.e2).sum = 99926 ∧
        (elkiesUpNeg7.map fun x => x.c * (5040 / x.d) * x.e3).sum = 74122 ∧
        (elkiesUpNeg7.map fun x => x.c * (5040 / x.d) * x.e5).sum = 35441 ∧
        (elkiesUpNeg7.map fun x => x.c * (5040 / x.d) * x.e7).sum = 21833 :=
      ⟨by decide, by decide, by decide, by decide⟩
    rw [hc1.1, hc1.2.1, hc1.2.2.1, hc1.2.2.2] at h1
    rw [hc2.1, hc2.2.1, hc2.2.2.1, hc2.2.2.2] at h2
    dsimp only [alphaRaw, elkiesUpPos, elkiesUpNeg]
    rw [mul_sub, h2, h1]
    push_cast; ring
  have halpha_bds : (94587072738 : ℝ) / (5040 * 10 ^ 6) ≤ alphaRaw ∧
      alphaRaw ≤ (94587160146 : ℝ) / (5040 * 10 ^ 6) := by
    obtain ⟨h2l, h2h⟩ := log_two_bounds
    obtain ⟨h3l, h3h⟩ := log_three_bounds
    obtain ⟨h5l, h5h⟩ := log_five_bounds
    obtain ⟨h7l, h7h⟩ := log_seven_bounds
    constructor <;> linarith
  set logCdiff : ℝ :=
    ((elkiesUpPos.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum) -
    ((elkiesUpNeg.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum)
  have hlogC_exact : logCdiff =
      -(335 * Real.log 2 + 204 * Real.log 3 + 78 * Real.log 5 + 103 * Real.log 7) := by
    have h1 := sum7_log_eq elkiesUpPos7 hval.1
    have h2 := sum7_log_eq elkiesUpNeg7 hval.2.1
    have hc1 : (elkiesUpPos7.map fun x => x.c * x.e2).sum = 815 ∧
        (elkiesUpPos7.map fun x => x.c * x.e3).sum = 582 ∧
        (elkiesUpPos7.map fun x => x.c * x.e5).sum = 283 ∧
        (elkiesUpPos7.map fun x => x.c * x.e7).sum = 250 :=
      ⟨by decide, by decide, by decide, by decide⟩
    have hc2 : (elkiesUpNeg7.map fun x => x.c * x.e2).sum = 1150 ∧
        (elkiesUpNeg7.map fun x => x.c * x.e3).sum = 786 ∧
        (elkiesUpNeg7.map fun x => x.c * x.e5).sum = 361 ∧
        (elkiesUpNeg7.map fun x => x.c * x.e7).sum = 353 :=
      ⟨by decide, by decide, by decide, by decide⟩
    rw [hc1.1, hc1.2.1, hc1.2.2.1, hc1.2.2.2] at h1
    rw [hc2.1, hc2.2.1, hc2.2.2.1, hc2.2.2.2] at h2
    dsimp only [logCdiff, elkiesUpPos, elkiesUpNeg]
    rw [h1, h2]; push_cast; ring
  set S : ℕ → ℝ := fun u =>
    (elkiesUpPos.map fun p => (p.1 : ℝ) * ((u / p.2 : ℕ) : ℝ) * Real.log (7680 / (p.2 : ℝ))).sum -
    (elkiesUpNeg.map fun p => (p.1 : ℝ) * ((u / p.2 : ℕ) : ℝ) * Real.log (7680 / (p.2 : ℝ))).sum -
    alphaRaw * (u : ℝ)
  have hge_up : elkiesUpPos7.all (fun x => decide (x.ldHi ≤ 8946372)) = true ∧
      elkiesUpNeg7.all (fun x => decide (x.ldHi ≤ 8946372)) = true := ⟨by decide, by decide⟩
  have hS_half : ∀ u, u < 2520 →
      -(597000000000 : ℝ) / (5040 * 10 ^ 6) ≤ S u ∧
      S u ≤ (2844000000000 : ℝ) / (5040 * 10 ^ 6) := by
    intro u hu
    have hc := elkiesUpHalf_all hu
    simp only [checkElkiesUpHalf, show ¬ 2520 ≤ u by omega, ↓reduceIte, Bool.and_eq_true,
      decide_eq_true_eq] at hc
    obtain ⟨hp_lo, hp_hi⟩ :=
      sum7_weighted_floor_bounds elkiesUpPos7 hval.1 (by norm_num : (0 : ℝ) < 7680) h7680_bds hge_up.1 u
    obtain ⟨hn_lo, hn_hi⟩ :=
      sum7_weighted_floor_bounds elkiesUpNeg7 hval.2.1 (by norm_num : (0 : ℝ) < 7680) h7680_bds hge_up.2 u
    obtain ⟨heq1, heq2, heq3, heq4⟩ := elkiesUpW_eqs u
    rw [heq3] at hp_lo; rw [heq1] at hp_hi
    rw [heq2] at hn_lo; rw [heq4] at hn_hi
    have hci1 : (5040 : ℝ) * (elkiesUpWPosHi u : ℝ) ≤
        (5040 : ℝ) * (elkiesUpWNegLo u : ℝ) + 94587072738 * (u : ℝ) + 2844000000000 := by
      exact_mod_cast hc.1.2
    have hci2 : (5040 : ℝ) * (elkiesUpWNegHi u : ℝ) + 94587160146 * (u : ℝ) ≤
        (5040 : ℝ) * (elkiesUpWPosLo u : ℝ) + 597000000000 := by
      exact_mod_cast hc.2
    have hu_nn : (0 : ℝ) ≤ (u : ℝ) := Nat.cast_nonneg _
    have hau1 := mul_le_mul_of_nonneg_right halpha_bds.1 hu_nn
    have hau2 := mul_le_mul_of_nonneg_right halpha_bds.2 hu_nn
    dsimp only [S, elkiesUpPos, elkiesUpNeg]
    constructor <;> linarith
  have hS_ub : S t ≤ (2844000000000 : ℝ) / (5040 * 10 ^ 6) := by
    by_cases hlt : t < 2520
    · exact (hS_half t hlt).2
    · have ht' : 5040 - 1 - t < 2520 := by omega
      have hlo := (hS_half (5040 - 1 - t) ht').1
      have hrp := wSum_reflect elkiesUpPos hpos_dvd (by norm_num : (0 : ℝ) < 7680) ht_lt
      have hrn := wSum_reflect elkiesUpNeg hneg_dvd (by norm_num : (0 : ℝ) < 7680) ht_lt
      have hdiv_log : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ 5040) →
          (L.map fun p => (p.1 : ℝ) * Real.log (7680 / (p.2 : ℝ)) / (p.2 : ℝ)).sum =
          Real.log 7680 * (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum -
          (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum := by
        intro L hL
        induction L with
        | nil => simp
        | cons hd tl ih =>
          obtain ⟨hd_pos, _⟩ := hL hd (List.mem_cons_self ..)
          have htl := ih fun p hp => hL p (List.mem_cons_of_mem hd hp)
          simp only [List.map_cons, List.sum_cons]
          rw [htl, Real.log_div (by norm_num) (Nat.cast_pos.mpr hd_pos).ne']
          ring
      have hslope_eq : (elkiesUpPos.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum =
          (elkiesUpNeg.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
        have h1 : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ 5040) →
            (floorSum L 5040 : ℝ) = 5040 * (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
          intro L hL
          induction L with
          | nil => simp [floorSum]
          | cons hd tl ih =>
            obtain ⟨hd_pos, hd_dvd⟩ := hL hd (List.mem_cons_self ..)
            rw [floorSum_cons]
            simp only [List.map_cons, List.sum_cons, Nat.cast_add, Nat.cast_mul]
            rw [mul_add, ← ih fun p hp => hL p (List.mem_cons_of_mem hd hp)]
            congr 1
            rcases hd_dvd with ⟨q, hq⟩
            rw [hq, Nat.mul_div_cancel_left q hd_pos]
            have hq_r : (5040 : ℝ) = (hd.2 : ℝ) * (q : ℝ) := by exact_mod_cast hq
            rw [hq_r]; field_simp [(Nat.cast_pos.mpr hd_pos).ne']
        have ha := h1 elkiesUpPos hpos_dvd
        have hb := h1 elkiesUpNeg hneg_dvd
        have hz : (floorSum elkiesUpPos 5040 : ℝ) = (floorSum elkiesUpNeg 5040 : ℝ) := by
          exact_mod_cast hzc.1
        linarith
      have hsum_t : (t : ℝ) + ((5040 - 1 - t : ℕ) : ℝ) = 5039 := by
        have : t + (5040 - 1 - t) = 5039 := by omega
        exact_mod_cast this
      have ht_mul : alphaRaw * (t : ℝ) + alphaRaw * ((5040 - 1 - t : ℕ) : ℝ) = 5039 * alphaRaw := by
        rw [← mul_add, hsum_t]; ring
      have hS_refl : S t + S (5040 - 1 - t) =
          alphaRaw + 130 * Real.log 7680 + logCdiff := by
        dsimp only [S, logCdiff]
        have hsub := congrArg₂ (· - ·) hrp hrn
        rw [hdiv_log elkiesUpPos hpos_dvd, hdiv_log elkiesUpNeg hneg_dvd, hslope_eq,
          hzc.2.2.1, hzc.2.2.2.1] at hsub
        dsimp only [alphaRaw] at ht_mul ⊢
        push_cast at hsub
        linarith
      obtain ⟨h2l, h2h⟩ := log_two_bounds
      obtain ⟨h3l, h3h⟩ := log_three_bounds
      obtain ⟨h5l, h5h⟩ := log_five_bounds
      obtain ⟨h7l, h7h⟩ := log_seven_bounds
      linarith
  have hlog_nn : 0 ≤ Real.log ((n : ℝ) / 7680) :=
    Real.log_nonneg ((one_le_div (by norm_num)).mpr (by exact_mod_cast hn))
  have hf_le130 : (floorSum elkiesUpPos t : ℝ) - (floorSum elkiesUpNeg t : ℝ) ≤ 130 := by
    have := (hf_bounds t ht_lt).2
    have hcast : (floorSum elkiesUpPos t : ℝ) ≤ (floorSum elkiesUpNeg t : ℝ) + 130 := by
      exact_mod_cast this
    linarith
  have hlog_term :
      (((floorSum elkiesUpPos t : ℝ) - (floorSum elkiesUpNeg t : ℝ)) +
        ((coeffSum elkiesUpPos : ℝ) - (coeffSum elkiesUpNeg : ℝ)) / 2) *
          Real.log ((n : ℝ) / 7680) ≤ 65 * Real.log ((n : ℝ) / 7680) := by
    rw [hzc.2.2.1, hzc.2.2.2.1]
    push_cast
    exact mul_le_mul_of_nonneg_right (by linarith) hlog_nn
  obtain ⟨h2l, h2h⟩ := log_two_bounds
  obtain ⟨h3l, h3h⟩ := log_three_bounds
  obtain ⟨h5l, h5h⟩ := log_five_bounds
  obtain ⟨h7l, h7h⟩ := log_seven_bounds
  obtain ⟨h2pi_l, _⟩ := log_two_pi_bounds
  have hn_nn : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg _
  have han : (n : ℝ) * alphaRaw ≤ (n : ℝ) * ((94587160146 : ℝ) / (5040 * 10 ^ 6)) :=
    mul_le_mul_of_nonneg_left halpha_bds.2 hn_nn
  rw [hzc.2.2.1] at hst_pos hbase hlog_term
  rw [hzc.2.2.2.1] at hst_neg hbase hlog_term
  push_cast at hst_pos hst_neg hbase hlog_le hlog_term
  dsimp only [alphaRaw, logCdiff, S] at hbase halpha_bds hlogC_exact hS_ub han
  linarith

/-- Analytic Elkies `D = 5040` Lower Master Inequality:
for ALL `n ≥ 5120`:
`2 * Real.log (blockLcm 0 n) ≥ (9492449163 / 5040e6) * n - (11 / 2) * Real.log (n / 5120) - 32.5`! -/
private lemma elkies_lower_log_master {n : ℕ} (hn : 5120 ≤ n) :
    (9492449163 : ℝ) / (5040 * 10 ^ 6) * (n : ℝ) -
      (11 / 2 : ℝ) * Real.log ((n : ℝ) / 5120) - (65 : ℝ) / 2 ≤
    2 * Real.log (blockLcm 0 n : ℝ) := by
  have hval := elkies_all_valid
  have hzc := elkies_zero_slope_and_coeffs
  have hpos_dvd := list_dvd_5040_of_valid elkiesLoPos7 hval.2.2.1
  have hneg_dvd := list_dvd_5040_of_valid elkiesLoNeg7 hval.2.2.2
  obtain ⟨_, hrefl_f, _, hlo_dvd⟩ := chebyshev_sylvester_period_symmetry_and_divisibility
    elkiesLoPos elkiesLoNeg (D := 5040) (A := 0) (B := 2) (M := 1)
    (by decide) (by decide) hpos_dvd hneg_dvd hzc.2.1
  have hf_bounds : ∀ t, t < 5040 →
      floorSum elkiesLoPos t ≤ floorSum elkiesLoNeg t + 2 ∧
      floorSum elkiesLoNeg t ≤ floorSum elkiesLoPos t + 9 := by
    intro t ht
    by_cases hlt : t < 2520
    · have hc := elkiesLoHalf_all hlt
      simp only [checkElkiesLoHalf, show ¬ 2520 ≤ t by omega, ↓reduceIte, Bool.and_eq_true,
        decide_eq_true_eq] at hc
      rw [floorSum_elkiesLoPos_eq, floorSum_elkiesLoNeg_eq]
      exact ⟨hc.1.1.1, hc.1.1.2⟩
    · have ht' : 5040 - 1 - t < 2520 := by omega
      have hc := elkiesLoHalf_all ht'
      simp only [checkElkiesLoHalf, show ¬ 2520 ≤ 5040 - 1 - t by omega, ↓reduceIte,
        Bool.and_eq_true, decide_eq_true_eq] at hc
      have hr := hrefl_f t ht
      simp only [hzc.2.2.2.2.1, hzc.2.2.2.2.2, floorSum_elkiesLoPos_eq, floorSum_elkiesLoNeg_eq] at hr
      rw [floorSum_elkiesLoPos_eq, floorSum_elkiesLoNeg_eq]
      omega
  have hdvd := hlo_dvd (fun t ht => (hf_bounds t ht).1) n
  have hle_nat : facProd elkiesLoPos n ≤ facProd elkiesLoNeg n * blockLcm 0 n ^ 2 :=
    Nat.le_of_dvd (Nat.mul_pos (facProd_pos _ _) (pow_pos (blockLcm_pos _ _) 2)) hdvd
  have hle_real : (facProd elkiesLoPos n : ℝ) ≤
      ((facProd elkiesLoNeg n * blockLcm 0 n ^ 2 : ℕ) : ℝ) := by exact_mod_cast hle_nat
  have hlog_le := Real.log_le_log (Nat.cast_pos.mpr (facProd_pos _ _)) hle_real
  rw [Nat.cast_mul, Nat.cast_pow,
    Real.log_mul (Nat.cast_pos.mpr (facProd_pos _ _)).ne'
      (pow_pos (Nat.cast_pos.mpr (blockLcm_pos 0 n)) 2).ne',
    Real.log_pow] at hlog_le
  have hst_pos := (log_facProd_stirling_bounds elkiesLoPos (by decide) hpos_dvd (by omega : 5040 ≤ n)).1
  have hst_neg := (log_facProd_stirling_bounds elkiesLoNeg (by decide) hneg_dvd (by omega : 5040 ≤ n)).2
  have hbase := stirling_base_diff_eq elkiesLoPos elkiesLoNeg (D := 5040) (n := n) (n0 := 5120)
    (by decide) (by omega) (by norm_num) hpos_dvd hneg_dvd hzc.2.1
  set t := n % 5040
  have ht_lt : t < 5040 := Nat.mod_lt n (by decide)
  have h5120_log : Real.log (5120 : ℝ) = 10 * Real.log 2 + Real.log 5 := by
    rw [show (5120 : ℝ) = 2 ^ 10 * 5 by norm_num,
      Real.log_mul (by positivity) (by positivity), Real.log_pow]
    push_cast; ring
  have h5120_bds : (8540907 : ℝ) / 10 ^ 6 ≤ Real.log (5120 : ℝ) ∧
      Real.log (5120 : ℝ) ≤ (8540918 : ℝ) / 10 ^ 6 := by
    rw [h5120_log]
    obtain ⟨h2l, h2h⟩ := log_two_bounds
    obtain ⟨h5l, h5h⟩ := log_five_bounds
    constructor <;> linarith
  set alphaRaw : ℝ :=
    ((elkiesLoNeg.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum) -
    ((elkiesLoPos.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum)
  have halpha_exact : (5040 : ℝ) * alphaRaw =
      3216 * Real.log 2 + 2868 * Real.log 3 + 1565 * Real.log 5 + 819 * Real.log 7 := by
    have h1 := sum7_log_div_eq elkiesLoPos7 hval.2.2.1
    have h2 := sum7_log_div_eq elkiesLoNeg7 hval.2.2.2
    have hc1 : (elkiesLoPos7.map fun x => x.c * (5040 / x.d) * x.e2).sum = 7022 ∧
        (elkiesLoPos7.map fun x => x.c * (5040 / x.d) * x.e3).sum = 3396 ∧
        (elkiesLoPos7.map fun x => x.c * (5040 / x.d) * x.e5).sum = 984 ∧
        (elkiesLoPos7.map fun x => x.c * (5040 / x.d) * x.e7).sum = 1596 :=
      ⟨by decide, by decide, by decide, by decide⟩
    have hc2 : (elkiesLoNeg7.map fun x => x.c * (5040 / x.d) * x.e2).sum = 10238 ∧
        (elkiesLoNeg7.map fun x => x.c * (5040 / x.d) * x.e3).sum = 6264 ∧
        (elkiesLoNeg7.map fun x => x.c * (5040 / x.d) * x.e5).sum = 2549 ∧
        (elkiesLoNeg7.map fun x => x.c * (5040 / x.d) * x.e7).sum = 2415 :=
      ⟨by decide, by decide, by decide, by decide⟩
    rw [hc1.1, hc1.2.1, hc1.2.2.1, hc1.2.2.2] at h1
    rw [hc2.1, hc2.2.1, hc2.2.2.1, hc2.2.2.2] at h2
    dsimp only [alphaRaw, elkiesLoPos, elkiesLoNeg]
    rw [mul_sub, h2, h1]; push_cast; ring
  have halpha_bds : (9492449163 : ℝ) / (5040 * 10 ^ 6) ≤ alphaRaw ∧
      alphaRaw ≤ (9492457631 : ℝ) / (5040 * 10 ^ 6) := by
    obtain ⟨h2l, h2h⟩ := log_two_bounds
    obtain ⟨h3l, h3h⟩ := log_three_bounds
    obtain ⟨h5l, h5h⟩ := log_five_bounds
    obtain ⟨h7l, h7h⟩ := log_seven_bounds
    constructor <;> linarith
  set logCdiff : ℝ :=
    ((elkiesLoPos.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum) -
    ((elkiesLoNeg.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ)).sum)
  have hlogC_exact : logCdiff =
      38 * Real.log 2 + 16 * Real.log 3 + 7 * Real.log 5 + 8 * Real.log 7 := by
    have h1 := sum7_log_eq elkiesLoPos7 hval.2.2.1
    have h2 := sum7_log_eq elkiesLoNeg7 hval.2.2.2
    have hc1 : (elkiesLoPos7.map fun x => x.c * x.e2).sum = 113 ∧
        (elkiesLoPos7.map fun x => x.c * x.e3).sum = 55 ∧
        (elkiesLoPos7.map fun x => x.c * x.e5).sum = 23 ∧
        (elkiesLoPos7.map fun x => x.c * x.e7).sum = 32 :=
      ⟨by decide, by decide, by decide, by decide⟩
    have hc2 : (elkiesLoNeg7.map fun x => x.c * x.e2).sum = 75 ∧
        (elkiesLoNeg7.map fun x => x.c * x.e3).sum = 39 ∧
        (elkiesLoNeg7.map fun x => x.c * x.e5).sum = 16 ∧
        (elkiesLoNeg7.map fun x => x.c * x.e7).sum = 24 :=
      ⟨by decide, by decide, by decide, by decide⟩
    rw [hc1.1, hc1.2.1, hc1.2.2.1, hc1.2.2.2] at h1
    rw [hc2.1, hc2.2.1, hc2.2.2.1, hc2.2.2.2] at h2
    dsimp only [logCdiff, elkiesLoPos, elkiesLoNeg]
    rw [h1, h2]; push_cast; ring
  set S : ℕ → ℝ := fun u =>
    (elkiesLoPos.map fun p => (p.1 : ℝ) * ((u / p.2 : ℕ) : ℝ) * Real.log (5120 / (p.2 : ℝ))).sum -
    (elkiesLoNeg.map fun p => (p.1 : ℝ) * ((u / p.2 : ℕ) : ℝ) * Real.log (5120 / (p.2 : ℝ))).sum -
    alphaRaw * (u : ℝ)
  have hge_lo : elkiesLoPos7.all (fun x => decide (x.ldHi ≤ 8540907)) = true ∧
      elkiesLoNeg7.all (fun x => decide (x.ldHi ≤ 8540907)) = true := ⟨by decide, by decide⟩
  have hS_half : ∀ u, u < 2520 →
      -(115000000000 : ℝ) / (5040 * 10 ^ 6) ≤ S u ∧
      S u ≤ (166000000000 : ℝ) / (5040 * 10 ^ 6) := by
    intro u hu
    have hc := elkiesLoHalf_all hu
    simp only [checkElkiesLoHalf, show ¬ 2520 ≤ u by omega, ↓reduceIte, Bool.and_eq_true,
      decide_eq_true_eq] at hc
    obtain ⟨hp_lo, hp_hi⟩ :=
      sum7_weighted_floor_bounds elkiesLoPos7 hval.2.2.1 (by norm_num : (0 : ℝ) < 5120) h5120_bds hge_lo.1 u
    obtain ⟨hn_lo, hn_hi⟩ :=
      sum7_weighted_floor_bounds elkiesLoNeg7 hval.2.2.2 (by norm_num : (0 : ℝ) < 5120) h5120_bds hge_lo.2 u
    obtain ⟨heq1, heq2, heq3, heq4⟩ := elkiesLoW_eqs u
    rw [heq1] at hp_lo; rw [heq3] at hp_hi
    rw [heq4] at hn_lo; rw [heq2] at hn_hi
    have hci1 : (5040 : ℝ) * (elkiesLoWNegHi u : ℝ) + 9492457631 * (u : ℝ) ≤
        (5040 : ℝ) * (elkiesLoWPosLo u : ℝ) + 115000000000 := by
      exact_mod_cast hc.1.2
    have hci2 : (5040 : ℝ) * (elkiesLoWPosHi u : ℝ) ≤
        (5040 : ℝ) * (elkiesLoWNegLo u : ℝ) + 9492449163 * (u : ℝ) + 166000000000 := by
      exact_mod_cast hc.2
    have hu_nn : (0 : ℝ) ≤ (u : ℝ) := Nat.cast_nonneg _
    have hau1 := mul_le_mul_of_nonneg_right halpha_bds.1 hu_nn
    have hau2 := mul_le_mul_of_nonneg_right halpha_bds.2 hu_nn
    dsimp only [S, elkiesLoPos, elkiesLoNeg]
    constructor <;> linarith
  have hS_lb : -(23 : ℝ) ≤ S t := by
    by_cases hlt : t < 2520
    · linarith [(hS_half t hlt).1]
    · have ht' : 5040 - 1 - t < 2520 := by omega
      have hhi := (hS_half (5040 - 1 - t) ht').2
      have hrp := wSum_reflect elkiesLoPos hpos_dvd (by norm_num : (0 : ℝ) < 5120) ht_lt
      have hrn := wSum_reflect elkiesLoNeg hneg_dvd (by norm_num : (0 : ℝ) < 5120) ht_lt
      have hdiv_log : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ 5040) →
          (L.map fun p => (p.1 : ℝ) * Real.log (5120 / (p.2 : ℝ)) / (p.2 : ℝ)).sum =
          Real.log 5120 * (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum -
          (L.map fun p => (p.1 : ℝ) * Real.log (p.2 : ℝ) / (p.2 : ℝ)).sum := by
        intro L hL
        induction L with
        | nil => simp
        | cons hd tl ih =>
          obtain ⟨hd_pos, _⟩ := hL hd (List.mem_cons_self ..)
          have htl := ih fun p hp => hL p (List.mem_cons_of_mem hd hp)
          simp only [List.map_cons, List.sum_cons]
          rw [htl, Real.log_div (by norm_num) (Nat.cast_pos.mpr hd_pos).ne']
          ring
      have hslope_eq : (elkiesLoPos.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum =
          (elkiesLoNeg.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
        have h1 : ∀ L : List (ℕ × ℕ), (∀ p ∈ L, 0 < p.2 ∧ p.2 ∣ 5040) →
            (floorSum L 5040 : ℝ) = 5040 * (L.map fun p => (p.1 : ℝ) / (p.2 : ℝ)).sum := by
          intro L hL
          induction L with
          | nil => simp [floorSum]
          | cons hd tl ih =>
            obtain ⟨hd_pos, hd_dvd⟩ := hL hd (List.mem_cons_self ..)
            rw [floorSum_cons]
            simp only [List.map_cons, List.sum_cons, Nat.cast_add, Nat.cast_mul]
            rw [mul_add, ← ih fun p hp => hL p (List.mem_cons_of_mem hd hp)]
            congr 1
            rcases hd_dvd with ⟨q, hq⟩
            rw [hq, Nat.mul_div_cancel_left q hd_pos]
            have hq_r : (5040 : ℝ) = (hd.2 : ℝ) * (q : ℝ) := by exact_mod_cast hq
            rw [hq_r]; field_simp [(Nat.cast_pos.mpr hd_pos).ne']
        have ha := h1 elkiesLoPos hpos_dvd
        have hb := h1 elkiesLoNeg hneg_dvd
        have hz : (floorSum elkiesLoPos 5040 : ℝ) = (floorSum elkiesLoNeg 5040 : ℝ) := by
          exact_mod_cast hzc.2.1
        linarith
      have hsum_t : (t : ℝ) + ((5040 - 1 - t : ℕ) : ℝ) = 5039 := by
        have : t + (5040 - 1 - t) = 5039 := by omega
        exact_mod_cast this
      have ht_mul : alphaRaw * (t : ℝ) + alphaRaw * ((5040 - 1 - t : ℕ) : ℝ) = 5039 * alphaRaw := by
        rw [← mul_add, hsum_t]; ring
      have hS_refl : S t + S (5040 - 1 - t) =
          alphaRaw - 7 * Real.log 5120 + logCdiff := by
        dsimp only [S, logCdiff]
        have hsub := congrArg₂ (· - ·) hrp hrn
        rw [hdiv_log elkiesLoPos hpos_dvd, hdiv_log elkiesLoNeg hneg_dvd, hslope_eq,
          hzc.2.2.2.2.1, hzc.2.2.2.2.2] at hsub
        dsimp only [alphaRaw] at ht_mul ⊢
        push_cast at hsub
        linarith
      obtain ⟨h2l, h2h⟩ := log_two_bounds
      obtain ⟨h3l, h3h⟩ := log_three_bounds
      obtain ⟨h5l, h5h⟩ := log_five_bounds
      obtain ⟨h7l, h7h⟩ := log_seven_bounds
      linarith
  have hlog_nn : 0 ≤ Real.log ((n : ℝ) / 5120) :=
    Real.log_nonneg ((one_le_div (by norm_num)).mpr (by exact_mod_cast hn))
  have hf_ge_neg9 : -(9 : ℝ) ≤ (floorSum elkiesLoPos t : ℝ) - (floorSum elkiesLoNeg t : ℝ) := by
    have := (hf_bounds t ht_lt).2
    have hcast : (floorSum elkiesLoNeg t : ℝ) ≤ (floorSum elkiesLoPos t : ℝ) + 9 := by
      exact_mod_cast this
    linarith
  have hlog_term :
      -(11 / 2 : ℝ) * Real.log ((n : ℝ) / 5120) ≤
      (((floorSum elkiesLoPos t : ℝ) - (floorSum elkiesLoNeg t : ℝ)) +
        ((coeffSum elkiesLoPos : ℝ) - (coeffSum elkiesLoNeg : ℝ)) / 2) *
          Real.log ((n : ℝ) / 5120) := by
    rw [hzc.2.2.2.2.1, hzc.2.2.2.2.2]
    push_cast
    exact mul_le_mul_of_nonneg_right (by linarith) hlog_nn
  obtain ⟨h2l, h2h⟩ := log_two_bounds
  obtain ⟨h3l, h3h⟩ := log_three_bounds
  obtain ⟨h5l, h5h⟩ := log_five_bounds
  obtain ⟨h7l, h7h⟩ := log_seven_bounds
  obtain ⟨h2pi_l, _⟩ := log_two_pi_bounds
  have hn_nn : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg _
  have han : (n : ℝ) * ((9492449163 : ℝ) / (5040 * 10 ^ 6)) ≤ (n : ℝ) * alphaRaw :=
    mul_le_mul_of_nonneg_left halpha_bds.1 hn_nn
  rw [hzc.2.2.2.2.1] at hst_pos hbase hlog_term
  rw [hzc.2.2.2.2.2] at hst_neg hbase hlog_term
  push_cast at hst_pos hst_neg hbase hlog_le hlog_term
  dsimp only [alphaRaw, logCdiff, S] at hbase halpha_bds hlogC_exact hS_lb han
  linarith

end PillarI_Elkies5040AnalyticBridge

section PillarI_PrimePowerLogSieveAndSharpBounds

/-- 8-term Taylor lower bound for `Real.exp y` (`y ≥ 0`). -/
private lemma log_lt_of_taylor8 {x y : ℝ} (hx : 0 < x) (hy : 0 ≤ y)
    (h : x < 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 +
      y ^ 6 / 720 + y ^ 7 / 5040) :
    Real.log x < y := by
  rw [Real.log_lt_iff_lt_exp hx]
  have hsum := Real.sum_le_exp_of_nonneg hy 8
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial] at hsum
  norm_num at hsum
  linarith

/-- 8-term Taylor upper bound for `Real.exp y` (`0 ≤ y ≤ 1`). -/
private lemma lt_log_of_taylor8 {x y : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (h : 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 +
      y ^ 6 / 720 + y ^ 7 / 5040 + y ^ 8 * 9 / 322560 < x) :
    y < Real.log x := by
  have hx : 0 < x := by
    have h1 : 0 < 1 + y + y ^ 2 / 2 + y ^ 3 / 6 + y ^ 4 / 24 + y ^ 5 / 120 +
        y ^ 6 / 720 + y ^ 7 / 5040 + y ^ 8 * 9 / 322560 := by positivity
    linarith
  rw [Real.lt_log_iff_exp_lt hx]
  have hbd := Real.exp_bound' hy0 hy1 (n := 8) (by decide)
  simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial] at hbd
  norm_num at hbd
  linarith

private def logqUp (q : ℕ) : ℕ :=
  match q with
  | 32 => 0 | 33 => 308 | 34 => 607 | 35 => 897 | 36 => 1178 | 37 => 1452
  | 38 => 1719 | 39 => 1979 | 40 => 2232 | 41 => 2479 | 42 => 2720 | 43 => 2955
  | 44 => 3185 | 45 => 3410 | 46 => 3630 | 47 => 3845 | 48 => 4055 | 49 => 4261
  | 50 => 4463 | 51 => 4661 | 52 => 4856 | 53 => 5046 | 54 => 5233 | 55 => 5416
  | 56 => 5597 | 57 => 5774 | 58 => 5948 | 59 => 6119 | 60 => 6287 | 61 => 6452
  | 62 => 6614 | _ => 6774

private def logqLo (q : ℕ) : ℕ :=
  match q with
  | 32 => 0 | 33 => 307 | 34 => 606 | 35 => 896 | 36 => 1177 | 37 => 1451
  | 38 => 1718 | 39 => 1978 | 40 => 2231 | 41 => 2478 | 42 => 2719 | 43 => 2954
  | 44 => 3184 | 45 => 3409 | 46 => 3629 | 47 => 3844 | 48 => 4054 | 49 => 4260
  | 50 => 4462 | 51 => 4660 | 52 => 4855 | 53 => 5045 | 54 => 5232 | 55 => 5415
  | 56 => 5596 | 57 => 5773 | 58 => 5947 | 59 => 6118 | 60 => 6286 | 61 => 6451
  | 62 => 6613 | _ => 6773

private lemma log_div_32_le_logqUp {q : ℕ} (h1 : 32 ≤ q) (h2 : q ≤ 63) :
    Real.log ((q : ℝ) / 32) ≤ (logqUp q : ℝ) / 10000 := by
  interval_cases q
  · norm_num [logqUp]
  all_goals
    exact (log_lt_of_taylor8 (by norm_num) (by norm_num [logqUp]) (by norm_num [logqUp])).le

private lemma logqLo_le_log_div_32 {q : ℕ} (h1 : 32 ≤ q) (h2 : q ≤ 63) :
    (logqLo q : ℝ) / 10000 ≤ Real.log ((q : ℝ) / 32) := by
  interval_cases q
  · norm_num [logqLo]
  all_goals
    exact (lt_log_of_taylor8 (by norm_num [logqLo]) (by norm_num [logqLo]) (by norm_num [logqLo])).le

private def log2Pow (n : ℕ) : ℕ → ℕ × ℕ
  | 0 => (0, 1)
  | fuel + 1 =>
    let (e, pw) := log2Pow n fuel
    if 2 * pw ≤ n then (e + 1, 2 * pw) else (e, pw)

private lemma log2Pow_spec_aux (n fuel : ℕ) (h1 : 1 ≤ n) :
    let res := log2Pow n fuel
    res.2 = 2 ^ res.1 ∧ res.2 ≤ n ∧ (n < 2 ^ (fuel + 1) → n < 2 * res.2) := by
  induction fuel with
  | zero =>
    exact ⟨rfl, h1, fun h => by dsimp only [log2Pow]; omega⟩
  | succ f ih =>
    dsimp only [log2Pow]
    set res := log2Pow n f
    obtain ⟨hpw, hle, hlt⟩ := ih
    split_ifs with h2
    · refine ⟨by rw [hpw, pow_succ'], h2, fun hlt2 => ?_⟩
      by_cases hprev : n < 2 ^ (f + 1)
      · have := hlt hprev; omega
      · have hreach : ∀ k, 2 ^ k ≤ n → (log2Pow n k).2 = 2 ^ k := by
          intro k
          induction k with
          | zero => intro _; rfl
          | succ k ihk =>
            intro hk
            have hk' : 2 ^ k ≤ n := le_trans (Nat.pow_le_pow_right (by decide) (by omega)) hk
            have hprev_eq := ihk hk'
            dsimp only [log2Pow]
            rw [hprev_eq]
            have h2k : 2 * 2 ^ k ≤ n := by rw [← pow_succ']; exact hk
            split_ifs
            exact (pow_succ' 2 k).symm
        have hf_eq : res.2 = 2 ^ f := hreach f (by
          have : 2 ^ f ≤ 2 ^ (f + 1) := Nat.pow_le_pow_right (by decide) (by omega)
          omega)
        rw [hf_eq]
        have hpow_eq : 2 * (2 * 2 ^ f) = 2 ^ (f + 1 + 1) := by ring
        omega
    · exact ⟨hpw, hle, fun _ => by omega⟩

private def logUp (p : ℕ) : ℕ :=
  let (e, pw) := log2Pow p 13
  let q := (32 * p) / pw
  let rem := 32 * p - q * pw
  let den := q * pw
  e * 6932 + logqUp q + (rem * 10000 + den - 1) / den

private def logLo (p : ℕ) : ℕ :=
  let (e, pw) := log2Pow p 13
  let q := (32 * p) / pw
  let rem := 32 * p - q * pw
  e * 6931 + logqLo q + (rem * 10000) / (32 * p)

private lemma log_le_logUp {p : ℕ} (h1 : 1 ≤ p) (h2 : p ≤ 7680) :
    Real.log (p : ℝ) ≤ (logUp p : ℝ) / 10000 := by
  unfold logUp
  have hspec := log2Pow_spec_aux p 13 h1
  generalize log2Pow p 13 = res at hspec ⊢
  obtain ⟨e, pw⟩ := res
  dsimp only at hspec ⊢
  have hpw : pw = 2 ^ e := hspec.1
  have hle : pw ≤ p := hspec.2.1
  have hlt : p < 2 * pw := hspec.2.2 (by omega)
  have hpw_pos : 0 < pw := by rw [hpw]; positivity
  set q := (32 * p) / pw
  set rem := 32 * p - q * pw
  set den := q * pw
  have hq_lo : 32 ≤ q := (Nat.le_div_iff_mul_le hpw_pos).mpr (by nlinarith)
  have hq_hi : q ≤ 63 := by
    have : 32 * p < 64 * pw := by omega
    have hq_lt : q < 64 := (Nat.div_lt_iff_lt_mul hpw_pos).mpr this
    omega
  have hden_pos : 0 < den := Nat.mul_pos (by omega) hpw_pos
  have hq_mul_le : q * pw ≤ 32 * p := by
    rw [mul_comm]; exact Nat.mul_div_le (32 * p) pw
  have hp_decomp : (p : ℝ) = ((2 : ℝ) ^ e) * ((q : ℝ) / 32) * (1 + (rem : ℝ) / (den : ℝ)) := by
    have hrem_nat : den + rem = 32 * p := by dsimp only [den, rem]; omega
    have hrem_r : (den : ℝ) + (rem : ℝ) = 32 * (p : ℝ) := by exact_mod_cast hrem_nat
    have hpw_r : (pw : ℝ) = (2 : ℝ) ^ e := by exact_mod_cast hpw
    have hden_r : (den : ℝ) = (q : ℝ) * (2 : ℝ) ^ e := by
      dsimp only [den]; push_cast; rw [hpw_r]
    have hden_ne : (den : ℝ) ≠ 0 := (Nat.cast_pos.mpr hden_pos).ne'
    have h1r : 1 + (rem : ℝ) / (den : ℝ) = (32 * (p : ℝ)) / (den : ℝ) := by
      field_simp [hden_ne]; linarith
    rw [h1r, hden_r]
    field_simp [(by positivity : (2 : ℝ) ^ e ≠ 0), (by positivity : (q : ℝ) ≠ 0)]
  have hlog_split : Real.log (p : ℝ) =
      (e : ℝ) * Real.log 2 + Real.log ((q : ℝ) / 32) + Real.log (1 + (rem : ℝ) / (den : ℝ)) := by
    rw [hp_decomp,
      Real.log_mul (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity),
      Real.log_pow]
  have hlog_tan : Real.log (1 + (rem : ℝ) / (den : ℝ)) ≤ (rem : ℝ) / (den : ℝ) := by
    have := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (rem : ℝ) / (den : ℝ))
    linarith
  have hceil : (rem : ℝ) / (den : ℝ) ≤ (((rem * 10000 + den - 1) / den : ℕ) : ℝ) / 10000 := by
    have hnat : rem * 10000 ≤ ((rem * 10000 + den - 1) / den) * den := by
      have hdiv := Nat.lt_mul_div_succ (rem * 10000 + den - 1) hden_pos
      have hexp : den * ((rem * 10000 + den - 1) / den + 1) =
          ((rem * 10000 + den - 1) / den) * den + den := by ring
      rw [hexp] at hdiv
      omega
    have hr : (rem : ℝ) * 10000 ≤ (((rem * 10000 + den - 1) / den : ℕ) : ℝ) * (den : ℝ) := by
      exact_mod_cast hnat
    rw [div_le_div_iff₀ (Nat.cast_pos.mpr hden_pos) (by norm_num : (0 : ℝ) < 10000)]
    linarith
  have h2 := log_two_bounds.2
  have hq_bd := log_div_32_le_logqUp hq_lo hq_hi
  have he_nn : (0 : ℝ) ≤ (e : ℝ) := Nat.cast_nonneg _
  have he2 : (e : ℝ) * Real.log 2 ≤ (e : ℝ) * ((6932 : ℝ) / 10000) :=
    mul_le_mul_of_nonneg_left (by linarith) he_nn
  simp only [Nat.cast_add, Nat.cast_mul]
  linarith

private lemma logLo_le_log {p : ℕ} (h1 : 1 ≤ p) (h2 : p ≤ 7680) :
    (logLo p : ℝ) / 10000 ≤ Real.log (p : ℝ) := by
  unfold logLo
  have hspec := log2Pow_spec_aux p 13 h1
  generalize log2Pow p 13 = res at hspec ⊢
  obtain ⟨e, pw⟩ := res
  dsimp only at hspec ⊢
  have hpw : pw = 2 ^ e := hspec.1
  have hle : pw ≤ p := hspec.2.1
  have hlt : p < 2 * pw := hspec.2.2 (by omega)
  have hpw_pos : 0 < pw := by rw [hpw]; positivity
  set q := (32 * p) / pw
  set rem := 32 * p - q * pw
  set den := q * pw
  have hq_lo : 32 ≤ q := (Nat.le_div_iff_mul_le hpw_pos).mpr (by nlinarith)
  have hq_hi : q ≤ 63 := by
    have : 32 * p < 64 * pw := by omega
    have hq_lt : q < 64 := (Nat.div_lt_iff_lt_mul hpw_pos).mpr this
    omega
  have hden_pos : 0 < den := Nat.mul_pos (by omega) hpw_pos
  have hq_mul_le : q * pw ≤ 32 * p := by
    rw [mul_comm]; exact Nat.mul_div_le (32 * p) pw
  have hrem_nat : den + rem = 32 * p := by dsimp only [den, rem]; omega
  have hrem_r : (den : ℝ) + (rem : ℝ) = 32 * (p : ℝ) := by exact_mod_cast hrem_nat
  have hp_decomp : (p : ℝ) = ((2 : ℝ) ^ e) * ((q : ℝ) / 32) * (1 + (rem : ℝ) / (den : ℝ)) := by
    have hpw_r : (pw : ℝ) = (2 : ℝ) ^ e := by exact_mod_cast hpw
    have hden_r : (den : ℝ) = (q : ℝ) * (2 : ℝ) ^ e := by
      dsimp only [den]; push_cast; rw [hpw_r]
    have hden_ne : (den : ℝ) ≠ 0 := (Nat.cast_pos.mpr hden_pos).ne'
    have h1r : 1 + (rem : ℝ) / (den : ℝ) = (32 * (p : ℝ)) / (den : ℝ) := by
      field_simp [hden_ne]; linarith
    rw [h1r, hden_r]
    field_simp [(by positivity : (2 : ℝ) ^ e ≠ 0), (by positivity : (q : ℝ) ≠ 0)]
  have hlog_split : Real.log (p : ℝ) =
      (e : ℝ) * Real.log 2 + Real.log ((q : ℝ) / 32) + Real.log (1 + (rem : ℝ) / (den : ℝ)) := by
    rw [hp_decomp,
      Real.log_mul (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity),
      Real.log_pow]
  have hlog_lb : (rem : ℝ) / (32 * (p : ℝ)) ≤ Real.log (1 + (rem : ℝ) / (den : ℝ)) := by
    have hpos : 0 < 1 + (rem : ℝ) / (den : ℝ) := by positivity
    have h1 := Real.one_sub_inv_le_log_of_pos hpos
    have heq : 1 - (1 + (rem : ℝ) / (den : ℝ))⁻¹ = (rem : ℝ) / (32 * (p : ℝ)) := by
      have hden_ne : (den : ℝ) ≠ 0 := (Nat.cast_pos.mpr hden_pos).ne'
      have hp_ne : (32 * (p : ℝ)) ≠ 0 := by positivity
      have hsum : 1 + (rem : ℝ) / (den : ℝ) = (32 * (p : ℝ)) / (den : ℝ) := by
        field_simp [hden_ne]; linarith
      rw [hsum, inv_div]
      field_simp [hp_ne]
      linarith
    linarith
  have hfl : (((rem * 10000) / (32 * p) : ℕ) : ℝ) / 10000 ≤ (rem : ℝ) / (32 * (p : ℝ)) := by
    have hnat : ((rem * 10000) / (32 * p)) * (32 * p) ≤ rem * 10000 := Nat.div_mul_le_self _ _
    have hr : (((rem * 10000) / (32 * p) : ℕ) : ℝ) * (32 * (p : ℝ)) ≤ (rem : ℝ) * 10000 := by
      exact_mod_cast hnat
    rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 10000) (by positivity : (0 : ℝ) < 32 * (p : ℝ))]
    linarith
  have h2 := log_two_bounds.1
  have hq_bd := logqLo_le_log_div_32 hq_lo hq_hi
  have he_nn : (0 : ℝ) ≤ (e : ℝ) := Nat.cast_nonneg _
  have he2 : (e : ℝ) * ((6931 : ℝ) / 10000) ≤ (e : ℝ) * Real.log 2 :=
    mul_le_mul_of_nonneg_left (by linarith) he_nn
  simp only [Nat.cast_add, Nat.cast_mul]
  linarith

private def smallDiv23 (n : ℕ) : ℕ :=
  if n % 2 == 0 then 2 else if n % 3 == 0 then 3 else if n % 5 == 0 then 5 else
  if n % 7 == 0 then 7 else if n % 11 == 0 then 11 else if n % 13 == 0 then 13 else
  if n % 17 == 0 then 17 else if n % 19 == 0 then 19 else if n % 23 == 0 then 23 else
  if n % 29 == 0 then 29 else if n % 31 == 0 then 31 else if n % 37 == 0 then 37 else
  if n % 41 == 0 then 41 else if n % 43 == 0 then 43 else if n % 47 == 0 then 47 else
  if n % 53 == 0 then 53 else if n % 59 == 0 then 59 else if n % 61 == 0 then 61 else
  if n % 67 == 0 then 67 else if n % 71 == 0 then 71 else if n % 73 == 0 then 73 else
  if n % 79 == 0 then 79 else if n % 83 == 0 then 83 else 0

private def stripPow (p : ℕ) : ℕ → ℕ → ℕ
  | 0, m => m
  | fuel + 1, m => if m % p == 0 then stripPow p fuel (m / p) else m

private def lamUp (n : ℕ) : ℕ :=
  if n < 2 then 0
  else
    let d := smallDiv23 n
    if d == 0 then logUp n
    else if stripPow d 13 n == 1 then logUp d
    else 0

private def lamLo (n : ℕ) : ℕ :=
  if n < 2 then 0
  else
    let d := smallDiv23 n
    if d == 0 then logLo n
    else if stripPow d 13 n == 1 then logLo d
    else 0

private def smallPrimes23 : List ℕ :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]

private def findDiv : List ℕ → ℕ → ℕ
  | [], _ => 0
  | p :: ps, n => if n % p == 0 then p else findDiv ps n

private lemma smallDiv23_eq_findDiv (n : ℕ) : smallDiv23 n = findDiv smallPrimes23 n := rfl

private lemma findDiv_spec (L : List ℕ) (n : ℕ) (hL : ∀ p ∈ L, p.Prime ∧ p ≤ 83) :
    (findDiv L n = 0 ∧ ∀ p ∈ L, ¬ p ∣ n) ∨
    ((findDiv L n).Prime ∧ findDiv L n ≤ 83 ∧ findDiv L n ∣ n) := by
  induction L with
  | nil => left; exact ⟨rfl, by simp⟩
  | cons p ps ih =>
    simp only [findDiv]
    have ⟨hp_pr, hp_le⟩ := hL p (List.mem_cons_self ..)
    by_cases hmod : n % p = 0
    · simp only [hmod, beq_self_eq_true, ↓reduceIte]
      right
      exact ⟨hp_pr, hp_le, Nat.dvd_of_mod_eq_zero hmod⟩
    · have hb : (n % p == 0) = false := beq_false_of_ne hmod
      simp only [hb, Bool.false_eq_true, ↓reduceIte]
      rcases ih fun q hq => hL q (List.mem_cons_of_mem p hq) with ⟨h0, hno⟩ | hhit
      · left
        refine ⟨h0, fun q hq hdvd => ?_⟩
        rcases List.mem_cons.mp hq with rfl | hq'
        · exact hmod (Nat.mod_eq_zero_of_dvd hdvd)
        · exact hno q hq' hdvd
      · right; exact hhit

private lemma smallDiv23_spec (n : ℕ) :
    (smallDiv23 n = 0 ∧ ∀ p < 89, p.Prime → ¬ p ∣ n) ∨
    ((smallDiv23 n).Prime ∧ smallDiv23 n ≤ 83 ∧ smallDiv23 n ∣ n) := by
  have hL : ∀ p ∈ smallPrimes23, p.Prime ∧ p ≤ 83 := by decide
  have htree : checkTree
      (fun p => decide (89 ≤ p) || !decide p.Prime || decide (p ∈ smallPrimes23)) 7 0 = true := by
    decide
  have hcov : ∀ p < 89, p.Prime → p ∈ smallPrimes23 := by
    intro p hp_lt hp_pr
    have hchk := checkTree_sound _ 7 0 htree p (Nat.zero_le p) (by omega)
    simp only [Bool.or_eq_true, Bool.not_eq_true', decide_eq_true_eq, decide_eq_false_iff_not] at hchk
    rcases hchk with (hge | hnotp) | hmem
    · omega
    · exact absurd hp_pr hnotp
    · exact hmem
  rw [smallDiv23_eq_findDiv]
  rcases findDiv_spec smallPrimes23 n hL with ⟨h0, hno⟩ | hhit
  · left
    exact ⟨h0, fun p hp_lt hp_pr => hno p (hcov p hp_lt hp_pr)⟩
  · right; exact hhit

private lemma stripPow_pow_eq_one {p r fuel : ℕ} (hp : 2 ≤ p) (hr : r ≤ fuel) :
    stripPow p fuel (p ^ r) = 1 := by
  induction fuel generalizing r with
  | zero =>
    have hr0 : r = 0 := by omega
    subst hr0; rfl
  | succ f ih =>
    cases r with
    | zero =>
      simp only [pow_zero, stripPow]
      have hne : (1 % p == 0) = false := by
        rw [Nat.mod_eq_of_lt (by omega : 1 < p)]; simp
      simp only [hne, Bool.false_eq_true, ↓reduceIte]
    | succ r =>
      simp only [stripPow, pow_succ]
      have hmod : (p ^ r * p % p == 0) = true := by simp [Nat.mul_mod_left]
      simp only [hmod, ↓reduceIte]
      rw [Nat.mul_div_cancel _ (by omega : 0 < p)]
      exact ih (by omega)

private lemma stripPow_eq_one_implies_pow {p fuel m : ℕ} (hp : 2 ≤ p) (hm : 1 ≤ m)
    (h : stripPow p fuel m = 1) : ∃ r, m = p ^ r := by
  induction fuel generalizing m with
  | zero =>
    simp only [stripPow] at h
    exact ⟨0, by rw [pow_zero]; exact h⟩
  | succ f ih =>
    simp only [stripPow] at h
    by_cases hmod : m % p = 0
    · simp only [hmod, beq_self_eq_true, ↓reduceIte] at h
      have hdiv_pos : 1 ≤ m / p := Nat.div_pos (Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero hmod)) (by omega)
      obtain ⟨r, hr⟩ := ih hdiv_pos h
      refine ⟨r + 1, ?_⟩
      have hmul := Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero hmod)
      rw [hr, mul_comm, ← pow_succ] at hmul
      exact hmul.symm
    · have hb : (m % p == 0) = false := beq_false_of_ne hmod
      rw [hb] at h
      simp only [Bool.false_eq_true, ↓reduceIte] at h
      exact ⟨0, by rw [pow_zero]; exact h⟩

/-- Exact prime-power characterization for `n ∈ [2, 7680]` via `smallDiv23` & `stripPow`. -/
private lemma lam_prime_pow_exact {n : ℕ} (hn2 : 2 ≤ n) (hn_le : n ≤ 7680) :
    (∀ p r, p.Prime → 1 ≤ r → n = p ^ r → Real.log (p : ℝ) ≤ (lamUp n : ℝ) / 10000) ∧
    (lamLo n ≠ 0 → ∃ p r, p.Prime ∧ 1 ≤ r ∧ n = p ^ r ∧ (lamLo n : ℝ) / 10000 ≤ Real.log (p : ℝ)) := by
  constructor
  · intro p r hp hr hpr
    have hnot_lt2 : ¬ n < 2 := by omega
    unfold lamUp
    simp only [hnot_lt2, ↓reduceIte]
    rcases smallDiv23_spec n with ⟨hz, hno⟩ | ⟨hd_pr, hd_le, hd_dvd⟩
    · simp only [hz, beq_self_eq_true, ↓reduceIte]
      have hp89 : 89 ≤ p := by
        by_contra hlt
        exact hno p (by omega) hp (by rw [hpr]; exact dvd_pow_self p (by omega))
      have hr1 : r = 1 := by
        by_contra hne
        have hr2 : 2 ≤ r := by omega
        have hge : 89 ^ 2 ≤ p ^ r := le_trans (Nat.pow_le_pow_left hp89 2)
          (Nat.pow_le_pow_right hp.pos hr2)
        omega
      have hnp : n = p := by rw [hpr, hr1, pow_one]
      rw [hnp]
      exact log_le_logUp hp.pos (by omega)
    · have hne0 : (smallDiv23 n == 0) = false := beq_false_of_ne hd_pr.ne_zero
      simp only [hne0, Bool.false_eq_true, ↓reduceIte]
      have hd_eq_p : smallDiv23 n = p := by
        have hd_dvd' : smallDiv23 n ∣ p ^ r := hpr ▸ hd_dvd
        exact (Nat.prime_dvd_prime_iff_eq hd_pr hp).mp (hd_pr.dvd_of_dvd_pow hd_dvd')
      rw [hd_eq_p]
      have hr13 : r ≤ 13 := by
        by_contra hgt
        have h14 : 2 ^ 14 ≤ p ^ r := le_trans (Nat.pow_le_pow_left hp.two_le 14)
          (Nat.pow_le_pow_right hp.pos (by omega))
        omega
      have hst : stripPow p 13 n = 1 := by rw [hpr]; exact stripPow_pow_eq_one hp.two_le hr13
      simp only [hst, beq_self_eq_true, ↓reduceIte]
      exact log_le_logUp hp.pos (by omega)
  · intro hne
    have hnot_lt2 : ¬ n < 2 := by omega
    unfold lamLo at hne ⊢
    simp only [hnot_lt2, ↓reduceIte] at hne ⊢
    rcases smallDiv23_spec n with ⟨hz, hno⟩ | ⟨hd_pr, hd_le, hd_dvd⟩
    · simp only [hz, beq_self_eq_true, ↓reduceIte] at hne ⊢
      have hn_pr : n.Prime := by
        by_contra hnot
        set q := n.minFac
        have hq_pr : q.Prime := Nat.minFac_prime (by omega)
        have hq_dvd : q ∣ n := Nat.minFac_dvd n
        have hq_sq : q ^ 2 ≤ n := Nat.minFac_sq_le_self (by omega) hnot
        have hq_lt89 : q < 89 := by nlinarith
        exact hno q hq_lt89 hq_pr hq_dvd
      exact ⟨n, 1, hn_pr, le_rfl, (pow_one n).symm, logLo_le_log (by omega) hn_le⟩
    · have hne0 : (smallDiv23 n == 0) = false := beq_false_of_ne hd_pr.ne_zero
      simp only [hne0, Bool.false_eq_true, ↓reduceIte] at hne ⊢
      by_cases hst : stripPow (smallDiv23 n) 13 n = 1
      · simp only [hst, beq_self_eq_true, ↓reduceIte] at hne ⊢
        obtain ⟨r, hr⟩ := stripPow_eq_one_implies_pow hd_pr.two_le (by omega) hst
        have hr1 : 1 ≤ r := by
          by_contra h0
          have hr0 : r = 0 := by omega
          rw [hr0, pow_zero] at hr
          omega
        exact ⟨smallDiv23 n, r, hd_pr, hr1, hr, logLo_le_log hd_pr.pos (by omega)⟩
      · have hbf : (stripPow (smallDiv23 n) 13 n == 1) = false := beq_false_of_ne hst
        simp only [hbf, Bool.false_eq_true, ↓reduceIte] at hne
        exact absurd rfl hne

/-- Exact prime-power bijection between `Real.log (blockLcm 0 k)` and `lamUp` / `lamLo` sums
for `1 ≤ k ≤ 7680`! -/
private lemma log_blockLcm_zero_sandwich_psi {k : ℕ} (hk : 1 ≤ k) (hle : k ≤ 7680) :
    ((∑ n ∈ Finset.Icc 1 k, lamLo n : ℕ) : ℝ) / 10000 ≤ Real.log (blockLcm 0 k : ℝ) ∧
    Real.log (blockLcm 0 k : ℝ) ≤ ((∑ n ∈ Finset.Icc 1 k, lamUp n : ℕ) : ℝ) / 10000 := by
  -- Express `log (blockLcm 0 k) = ∑_{p ∈ primeFactors (L_k)} ∑_{r ∈ Icc 1 (Nat.log p k)} log p`
  have hM_pos : 0 < blockLcm 0 k := blockLcm_pos 0 k
  have hlog_eq : Real.log (blockLcm 0 k : ℝ) =
      ∑ p ∈ (blockLcm 0 k).primeFactors,
        ∑ _r ∈ Finset.Icc 1 (Nat.log p k), Real.log (p : ℝ) := by
    have hprod := Nat.prod_factorization_pow_eq_self hM_pos.ne'
    conv_lhs => rw [← hprod]
    rw [Finsupp.prod, Nat.support_factorization, Nat.cast_prod,
      Real.log_prod fun p hp =>
        (Nat.cast_pos.mpr (pow_pos (Nat.prime_of_mem_primeFactors hp).pos _)).ne']
    refine Finset.sum_congr rfl fun p hp => ?_
    have hp_pr := Nat.prime_of_mem_primeFactors hp
    rw [Nat.cast_pow, Real.log_pow, factorization_blockLcm_zero hp_pr hk]
    simp [Finset.sum_const, Nat.card_Icc]
  -- Define the sigma-finset `S := (blockLcm 0 k).primeFactors.sigma (fun p => Finset.Icc 1 (Nat.log p k))`
  set S : Finset (Σ _p : ℕ, ℕ) :=
    (blockLcm 0 k).primeFactors.sigma (fun p => Finset.Icc 1 (Nat.log p k))
  have hlog_sigma : Real.log (blockLcm 0 k : ℝ) = ∑ x ∈ S, Real.log (x.1 : ℝ) := by
    rw [hlog_eq, Finset.sum_sigma]
  -- Map `φ(⟨p, r⟩) = p ^ r` injects `S` into `Finset.Icc 1 k`!
  let φ : (Σ _p : ℕ, ℕ) → ℕ := fun x => x.1 ^ x.2
  have hφ_mem : ∀ x ∈ S, φ x ∈ Finset.Icc 1 k := by
    intro x hx
    rw [Finset.mem_sigma] at hx
    have hp_pr := Nat.prime_of_mem_primeFactors hx.1
    have hr := Finset.mem_Icc.mp hx.2
    refine Finset.mem_Icc.mpr ⟨pow_pos hp_pr.pos _, ?_⟩
    exact Nat.pow_le_of_le_log (by omega) hr.2
  have hφ_inj : Set.InjOn φ S := by
    intro x hx y hy hxy
    simp only [Finset.mem_coe, S, Finset.mem_sigma] at hx hy
    have hpx := Nat.prime_of_mem_primeFactors hx.1
    have hpy := Nat.prime_of_mem_primeFactors hy.1
    have hrx := Finset.mem_Icc.mp hx.2
    have hry := Finset.mem_Icc.mp hy.2
    have hpx_eq : x.1 = y.1 := by
      have hdvd : x.1 ∣ y.1 ^ y.2 := by
        change x.1 ∣ φ y
        rw [← hxy]
        exact dvd_pow_self x.1 (by omega)
      exact (Nat.prime_dvd_prime_iff_eq hpx hpy).mp (hpx.dvd_of_dvd_pow hdvd)
    cases x with | mk px rx =>
    cases y with | mk py ry =>
    dsimp only at hpx_eq
    subst hpx_eq
    have hr_eq : rx = ry := Nat.pow_right_injective hpx.two_le hxy
    subst hr_eq; rfl
  constructor
  · -- Lower bound: every `n ∈ Icc 1 k` with `lamLo n ≠ 0` lies in `S.image φ`!
    rw [hlog_sigma, Nat.cast_sum, Finset.sum_div]
    have hsub : (Finset.Icc 1 k).filter (fun n => lamLo n ≠ 0) ⊆ S.image φ := by
      intro n hn
      obtain ⟨hn_icc, hne⟩ := Finset.mem_filter.mp hn
      have hn_b := Finset.mem_Icc.mp hn_icc
      have hn2 : 2 ≤ n := by
        by_contra hlt
        have hn1 : n = 1 := by omega
        subst hn1
        simp [lamLo] at hne
      obtain ⟨p, r, hp, hr, hpr, _⟩ := (lam_prime_pow_exact hn2 (le_trans hn_b.2 hle)).2 hne
      refine Finset.mem_image.mpr ⟨⟨p, r⟩, ?_, hpr.symm⟩
      rw [Finset.mem_sigma, Nat.mem_primeFactors, Finset.mem_Icc]
      have hpr_le_k : p ^ r ≤ k := by rw [← hpr]; exact hn_b.2
      have hp_le_k : p ≤ k := le_trans (Nat.le_self_pow (by omega) p) hpr_le_k
      have hp_mem : p ∈ Finset.Icc (0 + 1) (0 + k) := Finset.mem_Icc.mpr ⟨hp.pos, by omega⟩
      refine ⟨⟨hp, Finset.dvd_lcm hp_mem, hM_pos.ne'⟩, hr, Nat.le_log_of_pow_le hp.one_lt hpr_le_k⟩
    calc
      ∑ n ∈ Finset.Icc 1 k, ((lamLo n : ℝ) / 10000)
          = ∑ n ∈ (Finset.Icc 1 k).filter (fun n => lamLo n ≠ 0), ((lamLo n : ℝ) / 10000) := by
            symm; refine Finset.sum_subset (Finset.filter_subset _ _) fun n hn hnf => ?_
            simp only [Finset.mem_filter, hn, true_and, not_not] at hnf
            simp [hnf]
      _ ≤ ∑ n ∈ S.image φ, ((lamLo n : ℝ) / 10000) :=
            Finset.sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => by positivity
      _ = ∑ x ∈ S, ((lamLo (φ x) : ℝ) / 10000) := Finset.sum_image hφ_inj
      _ ≤ ∑ x ∈ S, Real.log (x.1 : ℝ) := by
            refine Finset.sum_le_sum fun x hx => ?_
            by_cases h0 : lamLo (φ x) = 0
            · rw [h0]; simp only [Nat.cast_zero, zero_div]
              rw [Finset.mem_sigma] at hx
              exact Real.log_nonneg (by exact_mod_cast (Nat.prime_of_mem_primeFactors hx.1).one_le)
            · have hmem := Finset.mem_Icc.mp (hφ_mem x hx)
              rw [Finset.mem_sigma] at hx
              have hp_pr := Nat.prime_of_mem_primeFactors hx.1
              have hr := Finset.mem_Icc.mp hx.2
              have h2le : 2 ≤ φ x := le_trans hp_pr.two_le (Nat.le_self_pow (by omega) x.1)
              obtain ⟨p', r', hp', hr', hpr', hbd⟩ :=
                (lam_prime_pow_exact h2le (le_trans hmem.2 hle)).2 h0
              have hp_eq : p' = x.1 := by
                have hdvd : p' ∣ x.1 ^ x.2 := by
                  change p' ∣ φ x; rw [hpr']; exact dvd_pow_self p' (by omega)
                exact (Nat.prime_dvd_prime_iff_eq hp' hp_pr).mp (hp'.dvd_of_dvd_pow hdvd)
              rwa [hp_eq] at hbd
  · -- Upper bound: `∑ x ∈ S, log x.1 ≤ ∑ x ∈ S, lamUp (φ x) / 10000 = ∑ n ∈ S.image φ, lamUp n / 10000 ≤ ∑ n ∈ Icc 1 k, lamUp n / 10000`
    rw [hlog_sigma, Nat.cast_sum, Finset.sum_div]
    calc
      ∑ x ∈ S, Real.log (x.1 : ℝ)
          ≤ ∑ x ∈ S, ((lamUp (φ x) : ℝ) / 10000) := by
            refine Finset.sum_le_sum fun x hx => ?_
            rw [Finset.mem_sigma] at hx
            have hp_pr := Nat.prime_of_mem_primeFactors hx.1
            have hr := Finset.mem_Icc.mp hx.2
            have hmem := Finset.mem_Icc.mp (hφ_mem x (Finset.mem_sigma.mpr hx))
            have h2le : 2 ≤ φ x := le_trans hp_pr.two_le (Nat.le_self_pow (by omega) x.1)
            exact (lam_prime_pow_exact h2le (le_trans hmem.2 hle)).1 x.1 x.2 hp_pr hr.1 rfl
      _ = ∑ n ∈ S.image φ, ((lamUp n : ℝ) / 10000) :=
            (Finset.sum_image (f := fun n => (lamUp n : ℝ) / 10000) hφ_inj).symm
      _ ≤ ∑ n ∈ Finset.Icc 1 k, ((lamUp n : ℝ) / 10000) :=
            Finset.sum_le_sum_of_subset_of_nonneg
              (Finset.image_subset_iff.mpr hφ_mem)
              (fun _ _ _ => by positivity)

/-- Binary-tree running-sum verifier for UPPER bounds on `[lo, lo + 2^d)`:
verifies BOTH `∑_{1..k} lamUp < 10560 * k` (`L_k < (23/8)^k`) AND
`∑_{1..k} lamUp < 10116 * k + logLo k` (`L_k / k < (11/4)^k`) simultaneously! -/
private def runPsiUpTree : ℕ → ℕ → ℕ → Option ℕ
  | 0, k, acc =>
      let acc' := acc + lamUp k
      if acc' < 10560 * k && (acc' < 10116 * k || acc' < 10116 * k + logLo k) then some acc' else none
  | d + 1, k, acc =>
      match runPsiUpTree d k acc with
      | none => none
      | some accMid => runPsiUpTree d (k + 2 ^ d) accMid

/-- Binary-tree running-sum verifier for LOWER bounds on `[lo, lo + 2^d)`:
verifies BOTH `9163 * k < ∑_{1..k} lamLo` (`k ≥ 41`, `(5/2)^k < L_k`) AND
`9361 * k < ∑_{1..k} lamLo` (`k ≥ 97`, `(51/20)^k < L_k`) simultaneously! -/
private def runPsiLoTree : ℕ → ℕ → ℕ → Option ℕ
  | 0, k, acc =>
      let acc' := acc + lamLo k
      if (k < 41 || 9163 * k < acc') && (k < 97 || 9361 * k < acc') then some acc' else none
  | d + 1, k, acc =>
      match runPsiLoTree d k acc with
      | none => none
      | some accMid => runPsiLoTree d (k + 2 ^ d) accMid

private lemma runPsiUpTree_sound (d lo acc accEnd : ℕ)
    (hlo : 1 ≤ lo) (hacc : acc = ∑ n ∈ Finset.Ico 1 lo, lamUp n)
    (hrun : runPsiUpTree d lo acc = some accEnd) :
    accEnd = ∑ n ∈ Finset.Ico 1 (lo + 2 ^ d), lamUp n ∧
    ∀ k, lo ≤ k → k < lo + 2 ^ d →
      (∑ n ∈ Finset.Icc 1 k, lamUp n) < 10560 * k ∧
      (∑ n ∈ Finset.Icc 1 k, lamUp n) < 10116 * k + logLo k := by
  induction d generalizing lo acc accEnd with
  | zero =>
    simp only [runPsiUpTree, pow_zero] at hrun ⊢
    by_cases hcond : (decide (acc + lamUp lo < 10560 * lo) &&
        (decide (acc + lamUp lo < 10116 * lo) ||
         decide (acc + lamUp lo < 10116 * lo + logLo lo))) = true
    · simp only [hcond, ↓reduceIte, Option.some.injEq] at hrun
      simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hcond
      have hsum_eq : ∑ n ∈ Finset.Ico 1 (lo + 1), lamUp n = acc + lamUp lo := by
        rw [hacc, Finset.sum_Ico_succ_top hlo]
      refine ⟨by rw [hsum_eq, ← hrun], fun k hk1 hk2 => ?_⟩
      have hkeq : k = lo := by omega
      subst hkeq
      have hicc : Finset.Icc 1 k = Finset.Ico 1 (k + 1) := rfl
      rw [hicc, hsum_eq]
      refine ⟨hcond.1, ?_⟩
      rcases hcond.2 with hlt1 | hlt2
      · exact lt_of_lt_of_le hlt1 (Nat.le_add_right _ _)
      · exact hlt2
    · simp only [hcond, Bool.false_eq_true, ↓reduceIte, reduceCtorEq] at hrun
  | succ d ih =>
    simp only [runPsiUpTree] at hrun
    cases hleft : runPsiUpTree d lo acc with
    | none => rw [hleft] at hrun; cases hrun
    | some accMid =>
      rw [hleft] at hrun
      obtain ⟨hmid_eq, hleft_bd⟩ := ih lo acc accMid hlo hacc hleft
      obtain ⟨hend_eq, hright_bd⟩ :=
        ih (lo + 2 ^ d) accMid accEnd (le_trans hlo (Nat.le_add_right lo (2 ^ d))) hmid_eq hrun
      have hpow : lo + 2 ^ d + 2 ^ d = lo + 2 ^ (d + 1) := by rw [pow_succ]; ring
      refine ⟨by rwa [hpow] at hend_eq, fun k hk1 hk2 => ?_⟩
      by_cases hlt : k < lo + 2 ^ d
      · exact hleft_bd k hk1 hlt
      · exact hright_bd k (by omega) (by omega)

private lemma runPsiLoTree_sound (d lo acc accEnd : ℕ)
    (hlo : 1 ≤ lo) (hacc : acc = ∑ n ∈ Finset.Ico 1 lo, lamLo n)
    (hrun : runPsiLoTree d lo acc = some accEnd) :
    accEnd = ∑ n ∈ Finset.Ico 1 (lo + 2 ^ d), lamLo n ∧
    ∀ k, lo ≤ k → k < lo + 2 ^ d →
      (41 ≤ k → 9163 * k < ∑ n ∈ Finset.Icc 1 k, lamLo n) ∧
      (97 ≤ k → 9361 * k < ∑ n ∈ Finset.Icc 1 k, lamLo n) := by
  induction d generalizing lo acc accEnd with
  | zero =>
    simp only [runPsiLoTree, pow_zero] at hrun ⊢
    by_cases hcond : ((decide (lo < 41) || decide (9163 * lo < acc + lamLo lo)) &&
        (decide (lo < 97) || decide (9361 * lo < acc + lamLo lo))) = true
    · simp only [hcond, ↓reduceIte, Option.some.injEq] at hrun
      simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hcond
      have hsum_eq : ∑ n ∈ Finset.Ico 1 (lo + 1), lamLo n = acc + lamLo lo := by
        rw [hacc, Finset.sum_Ico_succ_top hlo]
      refine ⟨by rw [hsum_eq, ← hrun], fun k hk1 hk2 => ?_⟩
      have hkeq : k = lo := by omega
      subst hkeq
      have hicc : Finset.Icc 1 k = Finset.Ico 1 (k + 1) := rfl
      rw [hicc, hsum_eq]
      exact ⟨fun h41 => by rcases hcond.1 with hlt | hok; omega; exact hok,
             fun h97 => by rcases hcond.2 with hlt | hok; omega; exact hok⟩
    · simp only [hcond, Bool.false_eq_true, ↓reduceIte, reduceCtorEq] at hrun
  | succ d ih =>
    simp only [runPsiLoTree] at hrun
    cases hleft : runPsiLoTree d lo acc with
    | none => rw [hleft] at hrun; cases hrun
    | some accMid =>
      rw [hleft] at hrun
      obtain ⟨hmid_eq, hleft_bd⟩ := ih lo acc accMid hlo hacc hleft
      obtain ⟨hend_eq, hright_bd⟩ :=
        ih (lo + 2 ^ d) accMid accEnd (le_trans hlo (Nat.le_add_right lo (2 ^ d))) hmid_eq hrun
      have hpow : lo + 2 ^ d + 2 ^ d = lo + 2 ^ (d + 1) := by rw [pow_succ]; ring
      refine ⟨by rwa [hpow] at hend_eq, fun k hk1 hk2 => ?_⟩
      by_cases hlt : k < lo + 2 ^ d
      · exact hleft_bd k hk1 hlt
      · exact hright_bd k (by omega) (by omega)

-- 30 depth-8 chunks covering `[1, 7680]` for UPPER `23/8` & `11/4` ratio!
private lemma psiUp_c0 : runPsiUpTree 8 1 0 = some 2515185 := by decide
private lemma psiUp_c1 : runPsiUpTree 8 257 2515185 = some 5148512 := by decide
private lemma psiUp_c2 : runPsiUpTree 8 513 5148512 = some 7661639 := by decide
private lemma psiUp_c3 : runPsiUpTree 8 769 7661639 = some 10251693 := by decide
private lemma psiUp_c4 : runPsiUpTree 8 1025 10251693 = some 12717041 := by decide
private lemma psiUp_c5 : runPsiUpTree 8 1281 12717041 = some 15314168 := by decide
private lemma psiUp_c6 : runPsiUpTree 8 1537 15314168 = some 18020669 := by decide
private lemma psiUp_c7 : runPsiUpTree 8 1793 18020669 = some 20410139 := by decide
private lemma psiUp_c8 : runPsiUpTree 8 2049 20410139 = some 23021458 := by decide
private lemma psiUp_c9 : runPsiUpTree 8 2305 23021458 = some 25613321 := by decide
private lemma psiUp_c10 : runPsiUpTree 8 2561 25613321 = some 28339343 := by decide
private lemma psiUp_c11 : runPsiUpTree 8 2817 28339343 = some 30735599 := by decide
private lemma psiUp_c12 : runPsiUpTree 8 3073 30735599 = some 33093099 := by decide
private lemma psiUp_c13 : runPsiUpTree 8 3329 33093099 = some 35904874 := by decide
private lemma psiUp_c14 : runPsiUpTree 8 3585 35904874 = some 38411817 := by decide
private lemma psiUp_c15 : runPsiUpTree 8 3841 38411817 = some 41070325 := by decide
private lemma psiUp_c16 : runPsiUpTree 8 4097 41070325 = some 43575079 := by decide
private lemma psiUp_c17 : runPsiUpTree 8 4353 43575079 = some 46055733 := by decide
private lemma psiUp_c18 : runPsiUpTree 8 4609 46055733 = some 48425113 := by decide
private lemma psiUp_c19 : runPsiUpTree 8 4865 48425113 = some 51392005 := by decide
private lemma psiUp_c20 : runPsiUpTree 8 5121 51392005 = some 53405164 := by decide
private lemma psiUp_c21 : runPsiUpTree 8 5377 53405164 = some 56074347 := by decide
private lemma psiUp_c22 : runPsiUpTree 8 5633 56074347 = some 59191804 := by decide
private lemma psiUp_c23 : runPsiUpTree 8 5889 59191804 = some 61455340 := by decide
private lemma psiUp_c24 : runPsiUpTree 8 6145 61455340 = some 64385383 := by decide
private lemma psiUp_c25 : runPsiUpTree 8 6401 64385383 = some 66417117 := by decide
private lemma psiUp_c26 : runPsiUpTree 8 6657 66417117 = some 69314065 := by decide
private lemma psiUp_c27 : runPsiUpTree 8 6913 69314065 = some 71705985 := by decide
private lemma psiUp_c28 : runPsiUpTree 8 7169 71705985 = some 73929515 := by decide
private lemma psiUp_c29 : runPsiUpTree 8 7425 73929515 = some 76787173 := by decide

-- 20 depth-8 chunks covering `[1, 5120]` for LOWER `5/2` (`k ≥ 41`) & `51/20` (`k ≥ 97`)!
private lemma psiLo_c0 : runPsiLoTree 8 1 0 = some 2514701 := by decide
private lemma psiLo_c1 : runPsiLoTree 8 257 2514701 = some 5147509 := by decide
private lemma psiLo_c2 : runPsiLoTree 8 513 5147509 = some 7660134 := by decide
private lemma psiLo_c3 : runPsiLoTree 8 769 7660134 = some 10249736 := by decide
private lemma psiLo_c4 : runPsiLoTree 8 1025 10249736 = some 12714586 := by decide
private lemma psiLo_c5 : runPsiLoTree 8 1281 12714586 = some 15311224 := by decide
private lemma psiLo_c6 : runPsiLoTree 8 1537 15311224 = some 18017236 := by decide
private lemma psiLo_c7 : runPsiLoTree 8 1793 18017236 = some 20406297 := by decide
private lemma psiLo_c8 : runPsiLoTree 8 2049 20406297 = some 23017084 := by decide
private lemma psiLo_c9 : runPsiLoTree 8 2305 23017084 = some 25608440 := by decide
private lemma psiLo_c10 : runPsiLoTree 8 2561 25608440 = some 28333939 := by decide
private lemma psiLo_c11 : runPsiLoTree 8 2817 28333939 = some 30729762 := by decide
private lemma psiLo_c12 : runPsiLoTree 8 3073 30729762 = some 33086841 := by decide
private lemma psiLo_c13 : runPsiLoTree 8 3329 33086841 = some 35898129 := by decide
private lemma psiLo_c14 : runPsiLoTree 8 3585 35898129 = some 38404642 := by decide
private lemma psiLo_c15 : runPsiLoTree 8 3841 38404642 = some 41062702 := by decide
private lemma psiLo_c16 : runPsiLoTree 8 4097 41062702 = some 43566967 := by decide
private lemma psiLo_c17 : runPsiLoTree 8 4353 43566967 = some 46047129 := by decide
private lemma psiLo_c18 : runPsiLoTree 8 4609 46047129 = some 48416047 := by decide
private lemma psiLo_c19 : runPsiLoTree 8 4865 48416047 = some 51382361 := by decide

private lemma psiUp_all_le_7680 {k : ℕ} (hk : 1 ≤ k) (hle : k ≤ 7680) :
    (∑ n ∈ Finset.Icc 1 k, lamUp n) < 10560 * k ∧
    (∑ n ∈ Finset.Icc 1 k, lamUp n) < 10116 * k + logLo k := by
  obtain ⟨e0, b0⟩ := runPsiUpTree_sound 8 1 0 2515185 (by decide) (by simp) psiUp_c0
  obtain ⟨e1, b1⟩ := runPsiUpTree_sound 8 257 _ _ (by decide) e0 psiUp_c1
  obtain ⟨e2, b2⟩ := runPsiUpTree_sound 8 513 _ _ (by decide) e1 psiUp_c2
  obtain ⟨e3, b3⟩ := runPsiUpTree_sound 8 769 _ _ (by decide) e2 psiUp_c3
  obtain ⟨e4, b4⟩ := runPsiUpTree_sound 8 1025 _ _ (by decide) e3 psiUp_c4
  obtain ⟨e5, b5⟩ := runPsiUpTree_sound 8 1281 _ _ (by decide) e4 psiUp_c5
  obtain ⟨e6, b6⟩ := runPsiUpTree_sound 8 1537 _ _ (by decide) e5 psiUp_c6
  obtain ⟨e7, b7⟩ := runPsiUpTree_sound 8 1793 _ _ (by decide) e6 psiUp_c7
  obtain ⟨e8, b8⟩ := runPsiUpTree_sound 8 2049 _ _ (by decide) e7 psiUp_c8
  obtain ⟨e9, b9⟩ := runPsiUpTree_sound 8 2305 _ _ (by decide) e8 psiUp_c9
  obtain ⟨e10, b10⟩ := runPsiUpTree_sound 8 2561 _ _ (by decide) e9 psiUp_c10
  obtain ⟨e11, b11⟩ := runPsiUpTree_sound 8 2817 _ _ (by decide) e10 psiUp_c11
  obtain ⟨e12, b12⟩ := runPsiUpTree_sound 8 3073 _ _ (by decide) e11 psiUp_c12
  obtain ⟨e13, b13⟩ := runPsiUpTree_sound 8 3329 _ _ (by decide) e12 psiUp_c13
  obtain ⟨e14, b14⟩ := runPsiUpTree_sound 8 3585 _ _ (by decide) e13 psiUp_c14
  obtain ⟨e15, b15⟩ := runPsiUpTree_sound 8 3841 _ _ (by decide) e14 psiUp_c15
  obtain ⟨e16, b16⟩ := runPsiUpTree_sound 8 4097 _ _ (by decide) e15 psiUp_c16
  obtain ⟨e17, b17⟩ := runPsiUpTree_sound 8 4353 _ _ (by decide) e16 psiUp_c17
  obtain ⟨e18, b18⟩ := runPsiUpTree_sound 8 4609 _ _ (by decide) e17 psiUp_c18
  obtain ⟨e19, b19⟩ := runPsiUpTree_sound 8 4865 _ _ (by decide) e18 psiUp_c19
  obtain ⟨e20, b20⟩ := runPsiUpTree_sound 8 5121 _ _ (by decide) e19 psiUp_c20
  obtain ⟨e21, b21⟩ := runPsiUpTree_sound 8 5377 _ _ (by decide) e20 psiUp_c21
  obtain ⟨e22, b22⟩ := runPsiUpTree_sound 8 5633 _ _ (by decide) e21 psiUp_c22
  obtain ⟨e23, b23⟩ := runPsiUpTree_sound 8 5889 _ _ (by decide) e22 psiUp_c23
  obtain ⟨e24, b24⟩ := runPsiUpTree_sound 8 6145 _ _ (by decide) e23 psiUp_c24
  obtain ⟨e25, b25⟩ := runPsiUpTree_sound 8 6401 _ _ (by decide) e24 psiUp_c25
  obtain ⟨e26, b26⟩ := runPsiUpTree_sound 8 6657 _ _ (by decide) e25 psiUp_c26
  obtain ⟨e27, b27⟩ := runPsiUpTree_sound 8 6913 _ _ (by decide) e26 psiUp_c27
  obtain ⟨e28, b28⟩ := runPsiUpTree_sound 8 7169 _ _ (by decide) e27 psiUp_c28
  obtain ⟨_, b29⟩ := runPsiUpTree_sound 8 7425 _ _ (by decide) e28 psiUp_c29
  have hq : (k - 1) / 256 < 30 := by omega
  set q := (k - 1) / 256
  have hlo : 1 + 256 * q ≤ k := by omega
  have hhi : k < 1 + 256 * q + 2 ^ 8 := by omega
  interval_cases q
  · exact b0 k hlo hhi
  · exact b1 k hlo hhi
  · exact b2 k hlo hhi
  · exact b3 k hlo hhi
  · exact b4 k hlo hhi
  · exact b5 k hlo hhi
  · exact b6 k hlo hhi
  · exact b7 k hlo hhi
  · exact b8 k hlo hhi
  · exact b9 k hlo hhi
  · exact b10 k hlo hhi
  · exact b11 k hlo hhi
  · exact b12 k hlo hhi
  · exact b13 k hlo hhi
  · exact b14 k hlo hhi
  · exact b15 k hlo hhi
  · exact b16 k hlo hhi
  · exact b17 k hlo hhi
  · exact b18 k hlo hhi
  · exact b19 k hlo hhi
  · exact b20 k hlo hhi
  · exact b21 k hlo hhi
  · exact b22 k hlo hhi
  · exact b23 k hlo hhi
  · exact b24 k hlo hhi
  · exact b25 k hlo hhi
  · exact b26 k hlo hhi
  · exact b27 k hlo hhi
  · exact b28 k hlo hhi
  · exact b29 k hlo hhi

private lemma psiLo_all_le_5120 {k : ℕ} (hk : 1 ≤ k) (hle : k ≤ 5120) :
    (41 ≤ k → 9163 * k < ∑ n ∈ Finset.Icc 1 k, lamLo n) ∧
    (97 ≤ k → 9361 * k < ∑ n ∈ Finset.Icc 1 k, lamLo n) := by
  obtain ⟨e0, b0⟩ := runPsiLoTree_sound 8 1 0 2514701 (by decide) (by simp) psiLo_c0
  obtain ⟨e1, b1⟩ := runPsiLoTree_sound 8 257 _ _ (by decide) e0 psiLo_c1
  obtain ⟨e2, b2⟩ := runPsiLoTree_sound 8 513 _ _ (by decide) e1 psiLo_c2
  obtain ⟨e3, b3⟩ := runPsiLoTree_sound 8 769 _ _ (by decide) e2 psiLo_c3
  obtain ⟨e4, b4⟩ := runPsiLoTree_sound 8 1025 _ _ (by decide) e3 psiLo_c4
  obtain ⟨e5, b5⟩ := runPsiLoTree_sound 8 1281 _ _ (by decide) e4 psiLo_c5
  obtain ⟨e6, b6⟩ := runPsiLoTree_sound 8 1537 _ _ (by decide) e5 psiLo_c6
  obtain ⟨e7, b7⟩ := runPsiLoTree_sound 8 1793 _ _ (by decide) e6 psiLo_c7
  obtain ⟨e8, b8⟩ := runPsiLoTree_sound 8 2049 _ _ (by decide) e7 psiLo_c8
  obtain ⟨e9, b9⟩ := runPsiLoTree_sound 8 2305 _ _ (by decide) e8 psiLo_c9
  obtain ⟨e10, b10⟩ := runPsiLoTree_sound 8 2561 _ _ (by decide) e9 psiLo_c10
  obtain ⟨e11, b11⟩ := runPsiLoTree_sound 8 2817 _ _ (by decide) e10 psiLo_c11
  obtain ⟨e12, b12⟩ := runPsiLoTree_sound 8 3073 _ _ (by decide) e11 psiLo_c12
  obtain ⟨e13, b13⟩ := runPsiLoTree_sound 8 3329 _ _ (by decide) e12 psiLo_c13
  obtain ⟨e14, b14⟩ := runPsiLoTree_sound 8 3585 _ _ (by decide) e13 psiLo_c14
  obtain ⟨e15, b15⟩ := runPsiLoTree_sound 8 3841 _ _ (by decide) e14 psiLo_c15
  obtain ⟨e16, b16⟩ := runPsiLoTree_sound 8 4097 _ _ (by decide) e15 psiLo_c16
  obtain ⟨e17, b17⟩ := runPsiLoTree_sound 8 4353 _ _ (by decide) e16 psiLo_c17
  obtain ⟨e18, b18⟩ := runPsiLoTree_sound 8 4609 _ _ (by decide) e17 psiLo_c18
  obtain ⟨_, b19⟩ := runPsiLoTree_sound 8 4865 _ _ (by decide) e18 psiLo_c19
  have hq : (k - 1) / 256 < 20 := by omega
  set q := (k - 1) / 256
  have hlo : 1 + 256 * q ≤ k := by omega
  have hhi : k < 1 + 256 * q + 2 ^ 8 := by omega
  interval_cases q
  · exact b0 k hlo hhi
  · exact b1 k hlo hhi
  · exact b2 k hlo hhi
  · exact b3 k hlo hhi
  · exact b4 k hlo hhi
  · exact b5 k hlo hhi
  · exact b6 k hlo hhi
  · exact b7 k hlo hhi
  · exact b8 k hlo hhi
  · exact b9 k hlo hhi
  · exact b10 k hlo hhi
  · exact b11 k hlo hhi
  · exact b12 k hlo hhi
  · exact b13 k hlo hhi
  · exact b14 k hlo hhi
  · exact b15 k hlo hhi
  · exact b16 k hlo hhi
  · exact b17 k hlo hhi
  · exact b18 k hlo hhi
  · exact b19 k hlo hhi

/-- **Theorem 17.3 (100% Pure-Mathlib Unconditional — Sharp Global LCM Upper Bound Crushing
Hanson's `3^k` Across ALL `k ≥ 1`)**:
1. For **EVERY `k ≥ 1`**: `(blockLcm 0 k : ℝ) < (23 / 8 : ℝ) ^ k` (`2.875^k`, strictly beating
   Hanson's `3^k` uniformly for ALL `k ≥ 1` via Elkies's 48-term `D = 5040` Chebyshev–Sylvester
   identity + Stirling floor-cancellation + 32-bin prime-power log sieve!).
2. For **EVERY `1 ≤ k ≤ 7680`**: `((blockLcm 0 k / k : ℕ) : ℝ) < (11 / 4 : ℝ) ^ k` (`2.75^k`,
   within `0.032` of Euler's `e`!). -/
theorem blockLcm_zero_lt_sharp_global :
    (∀ k : ℕ, 1 ≤ k → (blockLcm 0 k : ℝ) < (23 / 8 : ℝ) ^ k) ∧
    (∀ k : ℕ, 1 ≤ k → k ≤ 7680 → ((blockLcm 0 k / k : ℕ) : ℝ) < (11 / 4 : ℝ) ^ k) := by
  constructor
  · intro k hk
    induction k using Nat.strong_induction_on with
    | h n ih =>
      by_cases hle : n ≤ 7680
      · have hpsi := (log_blockLcm_zero_sandwich_psi hk hle).2
        have hchk := (psiUp_all_le_7680 hk hle).1
        have hchk_r : ((∑ m ∈ Finset.Icc 1 n, lamUp m : ℕ) : ℝ) < 10560 * (n : ℝ) := by
          exact_mod_cast hchk
        have hlog23 := log_23_div_8_gt
        have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr (by omega)
        have hmul := mul_lt_mul_of_pos_left (show (10560 : ℝ) / 10000 < Real.log (23 / 8 : ℝ) by linarith) hn_pos
        have hlog_lt : Real.log (blockLcm 0 n : ℝ) < Real.log ((23 / 8 : ℝ) ^ n) := by
          rw [Real.log_pow]
          linarith
        exact (Real.log_lt_log_iff (Nat.cast_pos.mpr (blockLcm_pos 0 n)) (by positivity)).mp hlog_lt
      · have hn_ge : 7680 ≤ n := by omega
        have hmast := elkies_upper_log_master hn_ge
        have hq_ge1 : 1 ≤ n / 100 := by omega
        have hq_lt : n / 100 < n := by omega
        have hih := ih (n / 100) hq_lt hq_ge1
        have hlog_ih : Real.log (blockLcm 0 (n / 100) : ℝ) < ((n / 100 : ℕ) : ℝ) * Real.log (23 / 8 : ℝ) := by
          have := Real.log_lt_log (Nat.cast_pos.mpr (blockLcm_pos 0 (n / 100))) hih
          rwa [Real.log_pow] at this
        have hq_le : ((n / 100 : ℕ) : ℝ) ≤ (n : ℝ) / 100 := by
          have h1 : (n / 100) * 100 ≤ n := Nat.div_mul_le_self n 100
          have h2 : ((n / 100 : ℕ) : ℝ) * 100 ≤ (n : ℝ) := by exact_mod_cast h1
          linarith
        have hlog23_pos : 0 < Real.log (23 / 8 : ℝ) := by linarith [log_23_div_8_gt]
        have hq_log : Real.log (blockLcm 0 (n / 100) : ℝ) < ((n : ℝ) / 100) * Real.log (23 / 8 : ℝ) := by
          have := mul_le_mul_of_nonneg_right hq_le hlog23_pos.le
          linarith
        have hlog_lin : Real.log ((n : ℝ) / 7680) ≤ (n : ℝ) / 7680 - 1 :=
          Real.log_le_sub_one_of_pos (by positivity)
        have hn_ge_r : (7680 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn_ge
        have hlog23_gt := log_23_div_8_gt
        have hslope_gt : (18 * 99 / 100 : ℝ) * ((1056052 : ℝ) / 10 ^ 6) * (n : ℝ) <
            (18 * 99 / 100 : ℝ) * Real.log (23 / 8 : ℝ) * (n : ℝ) := by
          have hn_pos : (0 : ℝ) < (n : ℝ) := by linarith
          have h1 := mul_lt_mul_of_pos_left hlog23_gt (by norm_num : (0 : ℝ) < 18 * 99 / 100)
          exact mul_lt_mul_of_pos_right h1 hn_pos
        have hlog_lt : Real.log (blockLcm 0 n : ℝ) < Real.log ((23 / 8 : ℝ) ^ n) := by
          rw [Real.log_pow]
          linarith
        exact (Real.log_lt_log_iff (Nat.cast_pos.mpr (blockLcm_pos 0 n)) (by positivity)).mp hlog_lt
  · intro k hk hle
    have hpsi := (log_blockLcm_zero_sandwich_psi hk hle).2
    have hchk := (psiUp_all_le_7680 hk hle).2
    have hchk_r : ((∑ m ∈ Finset.Icc 1 k, lamUp m : ℕ) : ℝ) < 10116 * (k : ℝ) + (logLo k : ℝ) := by
      exact_mod_cast hchk
    have hlo_k := logLo_le_log hk hle
    have hlog11 := log_11_div_4_gt
    have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
    have hmul := mul_lt_mul_of_pos_left hlog11 hk_pos
    have hdiv_le : ((blockLcm 0 k / k : ℕ) : ℝ) ≤ (blockLcm 0 k : ℝ) / (k : ℝ) := by
      have h1 : (blockLcm 0 k / k) * k ≤ blockLcm 0 k := Nat.div_mul_le_self _ _
      have h2 : ((blockLcm 0 k / k : ℕ) : ℝ) * (k : ℝ) ≤ (blockLcm 0 k : ℝ) := by exact_mod_cast h1
      exact (le_div_iff₀ hk_pos).mpr h2
    have hlog_lt : Real.log ((blockLcm 0 k : ℝ) / (k : ℝ)) < Real.log ((11 / 4 : ℝ) ^ k) := by
      rw [Real.log_div (Nat.cast_pos.mpr (blockLcm_pos 0 k)).ne' hk_pos.ne', Real.log_pow]
      linarith
    have hlt_real : (blockLcm 0 k : ℝ) / (k : ℝ) < (11 / 4 : ℝ) ^ k :=
      (Real.log_lt_log_iff (div_pos (Nat.cast_pos.mpr (blockLcm_pos 0 k)) hk_pos)
        (by positivity)).mp hlog_lt
    linarith

/-- **Theorem 17.4 (100% Pure-Mathlib Unconditional — Asymptotic Sharp LCM Upper Bound)**:
For **EVERY `k ≥ 480000`**: `(blockLcm 0 k : ℝ) < (2867 / 1000 : ℝ) ^ k` (`2.867^k`, matching
Elkies's `D = 5040` asymptotic exponent `2.86669` to within `0.00031`)! -/
theorem blockLcm_zero_lt_sharp_asymptotic {k : ℕ} (hk : 480000 ≤ k) :
    (blockLcm 0 k : ℝ) < (2867 / 1000 : ℝ) ^ k := by
  have hmast := elkies_upper_log_master (by omega : 7680 ≤ k)
  have hglob := blockLcm_zero_lt_sharp_global.1 (k / 100) (by omega)
  have hlog_q : Real.log (blockLcm 0 (k / 100) : ℝ) < ((k / 100 : ℕ) : ℝ) * Real.log (23 / 8 : ℝ) := by
    have := Real.log_lt_log (Nat.cast_pos.mpr (blockLcm_pos 0 (k / 100))) hglob
    rwa [Real.log_pow] at this
  have hq_le : ((k / 100 : ℕ) : ℝ) ≤ (k : ℝ) / 100 := by
    have h1 : (k / 100) * 100 ≤ k := Nat.div_mul_le_self k 100
    have h2 : ((k / 100 : ℕ) : ℝ) * 100 ≤ (k : ℝ) := by exact_mod_cast h1
    linarith
  have hk_ge_r : (480000 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
  have hk_pos : (0 : ℝ) < (k : ℝ) := by linarith
  have h23_lt := log_23_div_8_lt
  have h23_pos : 0 < Real.log (23 / 8 : ℝ) := by linarith [log_23_div_8_gt]
  have hq_bd : Real.log (blockLcm 0 (k / 100) : ℝ) < ((k : ℝ) / 100) * ((1056053 : ℝ) / 10 ^ 6) := by
    have h1 := mul_le_mul_of_nonneg_right hq_le h23_pos.le
    have h2 := mul_lt_mul_of_pos_left h23_lt (by positivity : (0 : ℝ) < (k : ℝ) / 100)
    linarith
  -- Bound `log (k / 7680) = log (480000 / 7680) + log (k / 480000) ≤ 6 * log 2 + (k / 480000 - 1)`
  have hlog_split : Real.log ((k : ℝ) / 7680) =
      Real.log (480000 / 7680 : ℝ) + Real.log ((k : ℝ) / 480000) := by
    rw [← Real.log_mul (by norm_num) (by positivity)]
    congr 1; ring
  have hlog_base : Real.log (480000 / 7680 : ℝ) ≤ 6 * Real.log 2 := by
    have hle64 : (480000 / 7680 : ℝ) ≤ (2 : ℝ) ^ 6 := by norm_num
    have h1 := Real.log_le_log (by norm_num) hle64
    rwa [Real.log_pow] at h1
  have hlog_tail : Real.log ((k : ℝ) / 480000) ≤ (k : ℝ) / 480000 - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have h2h := log_two_bounds.2
  have h2867 := log_2867_div_1000_gt
  have hslope_gt : 18 * ((1053266 : ℝ) / 10 ^ 6) * (k : ℝ) <
      18 * Real.log (2867 / 1000 : ℝ) * (k : ℝ) := by
    have h1 := mul_lt_mul_of_pos_left h2867 (by norm_num : (0 : ℝ) < 18)
    exact mul_lt_mul_of_pos_right h1 hk_pos
  have hlog_lt : Real.log (blockLcm 0 k : ℝ) < Real.log ((2867 / 1000 : ℝ) ^ k) := by
    rw [Real.log_pow]
    linarith
  exact (Real.log_lt_log_iff (Nat.cast_pos.mpr (blockLcm_pos 0 k)) (by positivity)).mp hlog_lt

/-- **Theorem 17.5 (100% Pure-Mathlib Unconditional — Sharp Global & Asymptotic LCM Lower Bounds
Crushing Nair's `2^k`)**:
Via Elkies's 41-term `D = 5040` lower Chebyshev–Sylvester identity + Stirling floor-cancellation
+ 32-bin prime-power log sieve:
1. For **EVERY `k ≥ 41`**: `(5 / 2 : ℝ) ^ k < (blockLcm 0 k : ℝ)` (`2.5^k`),
2. For **EVERY `k ≥ 97`**: `(51 / 20 : ℝ) ^ k < (blockLcm 0 k : ℝ)` (`2.55^k`),
3. For **EVERY `k ≥ 15000`**: `(64 / 25 : ℝ) ^ k < (blockLcm 0 k : ℝ)` (`2.56^k`, matching
   Elkies's `2.5644` barrier)! -/
theorem blockLcm_zero_gt_sharp_lower :
    (∀ k : ℕ, 41 ≤ k → (5 / 2 : ℝ) ^ k < (blockLcm 0 k : ℝ)) ∧
    (∀ k : ℕ, 97 ≤ k → (51 / 20 : ℝ) ^ k < (blockLcm 0 k : ℝ)) ∧
    (∀ k : ℕ, 15000 ≤ k → (64 / 25 : ℝ) ^ k < (blockLcm 0 k : ℝ)) := by
  -- Helper for `k ≥ 5120`: `(51/20)^k < L_k` (which also implies `(5/2)^k < L_k`!)
  have h51_ge : ∀ k : ℕ, 5120 ≤ k → (51 / 20 : ℝ) ^ k < (blockLcm 0 k : ℝ) := by
    intro k hk
    have hmast := elkies_lower_log_master hk
    have hlog_lin : Real.log ((k : ℝ) / 5120) ≤ (k : ℝ) / 5120 - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    have hk_ge_r : (5120 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    have hk_pos : (0 : ℝ) < (k : ℝ) := by linarith
    have h51_lt := log_51_div_20_lt
    have hslope_lt : 2 * Real.log (51 / 20 : ℝ) * (k : ℝ) <
        2 * ((936094 : ℝ) / 10 ^ 6) * (k : ℝ) := by
      have h1 := mul_lt_mul_of_pos_left h51_lt (by norm_num : (0 : ℝ) < 2)
      exact mul_lt_mul_of_pos_right h1 hk_pos
    have hlog_lt : Real.log ((51 / 20 : ℝ) ^ k) < Real.log (blockLcm 0 k : ℝ) := by
      rw [Real.log_pow]
      linarith
    exact (Real.log_lt_log_iff (by positivity) (Nat.cast_pos.mpr (blockLcm_pos 0 k))).mp hlog_lt
  refine ⟨?_, ?_, ?_⟩
  · intro k hk
    by_cases hle : k ≤ 5120
    · have hpsi := (log_blockLcm_zero_sandwich_psi (k := k) (by omega) (by omega)).1
      have hchk := (psiLo_all_le_5120 (by omega) hle).1 hk
      have hchk_r : 9163 * (k : ℝ) < ((∑ m ∈ Finset.Icc 1 k, lamLo m : ℕ) : ℝ) := by
        exact_mod_cast hchk
      have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
      have hmul := mul_lt_mul_of_pos_left log_5_div_2_lt hk_pos
      have hlog_lt : Real.log ((5 / 2 : ℝ) ^ k) < Real.log (blockLcm 0 k : ℝ) := by
        rw [Real.log_pow]; linarith
      exact (Real.log_lt_log_iff (by positivity) (Nat.cast_pos.mpr (blockLcm_pos 0 k))).mp hlog_lt
    · have h1 := h51_ge k (by omega)
      have h2 : (5 / 2 : ℝ) ^ k ≤ (51 / 20 : ℝ) ^ k :=
        pow_le_pow_left₀ (by norm_num) (by norm_num) k
      linarith
  · intro k hk
    by_cases hle : k ≤ 5120
    · have hpsi := (log_blockLcm_zero_sandwich_psi (k := k) (by omega) (by omega)).1
      have hchk := (psiLo_all_le_5120 (by omega) hle).2 hk
      have hchk_r : 9361 * (k : ℝ) < ((∑ m ∈ Finset.Icc 1 k, lamLo m : ℕ) : ℝ) := by
        exact_mod_cast hchk
      have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
      have h51_lt : Real.log (51 / 20 : ℝ) < (9361 : ℝ) / 10000 := by
        linarith [log_51_div_20_lt]
      have hmul := mul_lt_mul_of_pos_left h51_lt hk_pos
      have hlog_lt : Real.log ((51 / 20 : ℝ) ^ k) < Real.log (blockLcm 0 k : ℝ) := by
        rw [Real.log_pow]; linarith
      exact (Real.log_lt_log_iff (by positivity) (Nat.cast_pos.mpr (blockLcm_pos 0 k))).mp hlog_lt
    · exact h51_ge k (by omega)
  · intro k hk
    have hmast := elkies_lower_log_master (by omega : 5120 ≤ k)
    have hlog_split : Real.log ((k : ℝ) / 5120) =
        Real.log (15000 / 5120 : ℝ) + Real.log ((k : ℝ) / 15000) := by
      rw [← Real.log_mul (by norm_num) (by positivity)]
      congr 1; ring
    have hlog_base : Real.log (15000 / 5120 : ℝ) ≤ Real.log 3 :=
      Real.log_le_log (by norm_num) (by norm_num)
    have hlog_tail : Real.log ((k : ℝ) / 15000) ≤ (k : ℝ) / 15000 - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    have h3h := log_three_bounds.2
    have hk_ge_r : (15000 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
    have hk_pos : (0 : ℝ) < (k : ℝ) := by linarith
    have h64_lt := log_64_div_25_lt
    have hslope_lt : 2 * Real.log (64 / 25 : ℝ) * (k : ℝ) <
        2 * ((940015 : ℝ) / 10 ^ 6) * (k : ℝ) := by
      have h1 := mul_lt_mul_of_pos_left h64_lt (by norm_num : (0 : ℝ) < 2)
      exact mul_lt_mul_of_pos_right h1 hk_pos
    have hlog_lt : Real.log ((64 / 25 : ℝ) ^ k) < Real.log (blockLcm 0 k : ℝ) := by
      rw [Real.log_pow]
      linarith
    exact (Real.log_lt_log_iff (by positivity) (Nat.cast_pos.mpr (blockLcm_pos 0 k))).mp hlog_lt

end PillarI_PrimePowerLogSieveAndSharpBounds

/-! ============================================================================
    PILLAR II: EXACT DEFECT CANCELLATION, SYMMETRIC BLOCK PAIRING & SHARP
    UNIVERSAL RATIO EXCLUSION (`m/n < 3 → 2.875`, `< 2.867` ASYMPTOTICALLY,
    AND `< 2.75` FOR ALL `k ≤ 7680`)
    ============================================================================ -/

section PillarII_SharpUniversalRatioExclusion

/-- Exact symmetric product lower bound for any consecutive block:
`((x + 1) * (x + k)) ^ k ≤ (blockProd x k) ^ 2`. -/
lemma symmetric_blockProd_sq_ge (x k : ℕ) :
    ((x + 1) * (x + k)) ^ k ≤ (blockProd x k) ^ 2 := by
  rcases eq_or_ne k 0 with rfl | hk0
  · simp [blockProd]
  · rw [sq, blockProd_eq_range]
    have hrefl : ∏ i ∈ Finset.range k, (x + 1 + i) =
        ∏ i ∈ Finset.range k, (x + 1 + (k - 1 - i)) := by
      simpa using (Finset.prod_range_reflect (fun i => x + 1 + i) k).symm
    conv_rhs => rhs; rw [hrefl]
    rw [← Finset.prod_mul_distrib]
    calc
      ((x + 1) * (x + k)) ^ k
          = ∏ _i ∈ Finset.range k, ((x + 1) * (x + k)) := by simp
      _ ≤ ∏ i ∈ Finset.range k, ((x + 1 + i) * (x + 1 + (k - 1 - i))) := by
            refine Finset.prod_le_prod fun i hi => ?_
            have hi_lt : i < k := Finset.mem_range.mp hi
            have h1 : x + 1 + (k - 1 - i) = x + k - i := by omega
            rw [h1]
            have hmul : (x + 1 + i) * (x + k - i) = (x + 1) * (x + k) + i * (k - 1 - i) := by
              zify [show i ≤ x + k by omega, show i ≤ k - 1 by omega, show 1 ≤ k by omega]
              ring
            omega

/-- **Theorem 17.6 (100% Pure-Mathlib Unconditional — Exact Defect-Cancellation, Symmetric
Block Pairing & Sharp Universal Ratio Exclusion for Erdős #677)**:
For **EVERY `k ≥ 1`** and **EVERY** collision `blockLcm n k = blockLcm m k` with `n < m`:
1. **`2 ≤ k`** (no `k = 1` collision exists) and there exist coprime `1 ≤ A < B` with
   `A * B ∣ blockLcm 0 k / k`, `A * blockProd m k = B * blockProd n k`, and the
   **`A²`-sharpened power inequality**:
   `A ^ 2 * (m + 1) ^ k < (blockLcm 0 k / k) * (n + k) ^ k`.
2. **Symmetric Block Pairing:** `((n + 1) * (n + k)) ^ k ≤ (blockProd n k) ^ 2` and
   `((m + 1) * (m + k)) ^ k ≤ (blockProd m k) ^ 2`.
3. **Universal Factor-`23/8` Ratio Exclusion (ALL `k ≥ 1`):**
   `8 * (m + 1) < 23 * (n + k)` (i.e. `m + 1 < 2.875 * (n + k)`, strictly crushing
   Path 15's `m + 1 < 3 * (n + k)` across EVERY `k ≥ 1`!).
4. **Even Sharper Factor-`11/4` Ratio Exclusion (ALL `1 ≤ k ≤ 7680`):**
   `4 * (m + 1) < 11 * (n + k)` (i.e. `m + 1 < 2.75 * (n + k)`, within `0.032` of `e`!).
5. **Asymptotic Factor-`2867/1000` Ratio Exclusion (ALL `k ≥ 480000`):**
   `1000 * (m + 1) < 2867 * (n + k)` (`m + 1 < 2.867 * (n + k)`). -/
theorem erdos677_sharp_ratio_with_defect_cancellation {n m k : ℕ} (hk : 1 ≤ k) (hnm : n < m)
    (heq : blockLcm n k = blockLcm m k) :
    2 ≤ k ∧
    (∃ A B : ℕ, 1 ≤ A ∧ A < B ∧ Nat.Coprime A B ∧
      A * B ∣ blockLcm 0 k / k ∧
      A * blockProd m k = B * blockProd n k ∧
      A ^ 2 * (m + 1) ^ k < (blockLcm 0 k / k) * (n + k) ^ k) ∧
    ((n + 1) * (n + k)) ^ k ≤ (blockProd n k) ^ 2 ∧
    ((m + 1) * (m + k)) ^ k ≤ (blockProd m k) ^ 2 ∧
    8 * (m + 1) < 23 * (n + k) ∧
    (k ≤ 7680 → 4 * (m + 1) < 11 * (n + k)) ∧
    (480000 ≤ k → 1000 * (m + 1) < 2867 * (n + k)) := by
  obtain ⟨A, B, hA, hAB_lt, hcop, hAB_dvd, hP_eq, hmaster⟩ :=
    Path13.erdos677_master_quotient_divisibility hk hnm heq
  have hk2 : 2 ≤ k := by
    by_contra hlt
    have hk1 : k = 1 := by omega
    subst hk1
    have hL1 : blockLcm 0 1 / 1 = 1 := by decide
    rw [hL1] at hAB_dvd
    have h1 := Nat.eq_one_of_dvd_one hAB_dvd
    have := Nat.eq_one_of_mul_eq_one_left h1
    have := Nat.eq_one_of_mul_eq_one_right h1
    omega
  -- Strict inequality `blockProd n k < (n + k) ^ k` since `k ≥ 2`
  have hPn_lt : blockProd n k < (n + k) ^ k := by
    obtain ⟨r, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
    have hsplit : Finset.Icc (n + 1) (n + (r + 1)) =
        insert (n + 1) (Finset.Icc (n + 2) (n + (r + 1))) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    have hnotmem : n + 1 ∉ Finset.Icc (n + 2) (n + (r + 1)) := by
      simp only [Finset.mem_Icc]; omega
    have hrest_le : ∏ i ∈ Finset.Icc (n + 2) (n + (r + 1)), i ≤ (n + (r + 1)) ^ r := by
      calc
        ∏ i ∈ Finset.Icc (n + 2) (n + (r + 1)), i
          ≤ ∏ _i ∈ Finset.Icc (n + 2) (n + (r + 1)), (n + (r + 1)) :=
            Finset.prod_le_prod fun i hi => (Finset.mem_Icc.mp hi).2
        _ = (n + (r + 1)) ^ (Finset.Icc (n + 2) (n + (r + 1))).card := by simp
        _ = (n + (r + 1)) ^ r := by rw [Nat.card_Icc]; congr 1; omega
    unfold blockProd
    rw [hsplit, Finset.prod_insert hnotmem, pow_succ']
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hrest_le)
      (Nat.mul_lt_mul_of_pos_right (by omega) (pow_pos (by omega) r))
  have hLdiv_pos : 0 < blockLcm 0 k / k := by
    have hk_dvd := (Path13.erdos677_blockDefect_exact_sandwich_and_periodicity n hk).2.1
    exact Nat.div_pos (Nat.le_of_dvd (blockLcm_pos 0 k) hk_dvd) (by omega)
  have hAB_le : A * B ≤ blockLcm 0 k / k := Nat.le_of_dvd hLdiv_pos hAB_dvd
  have hA2_bound : A ^ 2 * (m + 1) ^ k < (blockLcm 0 k / k) * (n + k) ^ k := by
    calc
      A ^ 2 * (m + 1) ^ k ≤ A ^ 2 * blockProd m k :=
        Nat.mul_le_mul_left _ (pow_le_blockProd m k)
      _ = A * (A * blockProd m k) := by ring
      _ = A * (B * blockProd n k) := by rw [hP_eq]
      _ = (A * B) * blockProd n k := by ring
      _ < (A * B) * (n + k) ^ k := Nat.mul_lt_mul_of_pos_left hPn_lt (Nat.mul_pos (by omega) (by omega))
      _ ≤ (blockLcm 0 k / k) * (n + k) ^ k := Nat.mul_le_mul_right _ hAB_le
  -- Helper to extract `q * (m + 1) < p * (n + k)` from `((blockLcm 0 k / k : ℕ) : ℝ) < (p / q)^k`
  have hratio_of : ∀ (p q : ℕ), 0 < q → ((blockLcm 0 k / k : ℕ) : ℝ) < ((p : ℝ) / (q : ℝ)) ^ k →
      q * (m + 1) < p * (n + k) := by
    intro p q hq hLk
    have hmaster_r : ((m + 1 : ℝ)) ^ k < ((blockLcm 0 k / k : ℕ) : ℝ) * ((n + k : ℝ)) ^ k := by
      exact_mod_cast hmaster
    have hnk_pos : (0 : ℝ) < ((n + k : ℝ)) ^ k := pow_pos (by positivity) k
    have hpow_lt : ((m + 1 : ℝ)) ^ k < (((p : ℝ) / (q : ℝ)) * (n + k : ℝ)) ^ k := by
      rw [mul_pow]
      exact lt_trans hmaster_r (mul_lt_mul_of_pos_right hLk hnk_pos)
    have hlin : (m + 1 : ℝ) < ((p : ℝ) / (q : ℝ)) * (n + k : ℝ) := by
      by_contra hge
      push Not at hge
      have := pow_le_pow_left₀ (by positivity) hge k
      linarith
    have hq_pos_r : (0 : ℝ) < (q : ℝ) := Nat.cast_pos.mpr hq
    have hmul_r : (q : ℝ) * (m + 1 : ℝ) < (p : ℝ) * (n + k : ℝ) := by
      have := mul_lt_mul_of_pos_left hlin hq_pos_r
      field_simp [hq_pos_r.ne'] at this
      linarith
    exact_mod_cast hmul_r
  have hdiv_le_self : ((blockLcm 0 k / k : ℕ) : ℝ) ≤ (blockLcm 0 k : ℝ) := by
    exact_mod_cast Nat.div_le_self (blockLcm 0 k) k
  refine ⟨hk2, ⟨A, B, hA, hAB_lt, hcop, hAB_dvd, hP_eq, hA2_bound⟩,
    symmetric_blockProd_sq_ge n k, symmetric_blockProd_sq_ge m k, ?_, ?_, ?_⟩
  · exact hratio_of 23 8 (by decide) (lt_of_le_of_lt hdiv_le_self (blockLcm_zero_lt_sharp_global.1 k hk))
  · intro hle
    exact hratio_of 11 4 (by decide) (blockLcm_zero_lt_sharp_global.2 k hk hle)
  · intro hge
    exact hratio_of 2867 1000 (by decide)
      (lt_of_le_of_lt hdiv_le_self (blockLcm_zero_lt_sharp_asymptotic hge))

end PillarII_SharpUniversalRatioExclusion

/-! ============================================================================
    PILLAR III: BREAKING THE UNIVERSAL GAP-EXPONENT WALL BELOW `e^(2k)`
    (DOWN TO `(281/50)^k = (5.62)^k < (2.371)^(2k) ≪ e^(2k) ≪ 9^k`)
    AND EXACT `k = 7..12` UNCONDITIONAL GAP FLOORS (`48` TO `241,920`)
    ============================================================================ -/

section PillarIII_SubE2kGapWallAndExactFloors

/-- Exact symmetric pairing of a centered odd-length consecutive block:
for `1 ≤ k ≤ d`, `blockProd (d - k) (2 * k - 1) = d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2)`. -/
lemma symmetric_difference_block_prod_eq {k d : ℕ} (hk : 1 ≤ k) (hd : k ≤ d) :
    blockProd (d - k) (2 * k - 1) =
      d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) := by
  -- Induct on `r := k - 1` (`r < d`)
  obtain ⟨r, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
  have hr : r < d := by omega
  clear hk hd
  induction r with
  | zero =>
    unfold blockProd
    have h1 : d - 1 + 1 = d := by omega
    simp [h1]
  | succ r ih =>
    have ihr := ih (by omega)
    have hlo_eq : d - (r + 2) + 1 = d - (r + 1) := by omega
    have hhi_eq : d - (r + 2) + (2 * (r + 2) - 1) = d + (r + 1) := by omega
    have hlo_prev : d - (r + 1) + 1 = d - r := by omega
    have hhi_prev : d - (r + 1) + (2 * (r + 1) - 1) = d + r := by omega
    have hset : Finset.Icc (d - (r + 1)) (d + (r + 1)) =
        insert (d - (r + 1)) (insert (d + (r + 1)) (Finset.Icc (d - r) (d + r))) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    have hnm1 : d - (r + 1) ∉ insert (d + (r + 1)) (Finset.Icc (d - r) (d + r)) := by
      simp only [Finset.mem_insert, Finset.mem_Icc]; omega
    have hnm2 : d + (r + 1) ∉ Finset.Icc (d - r) (d + r) := by
      simp only [Finset.mem_Icc]; omega
    have hpair : (d - (r + 1)) * (d + (r + 1)) = d ^ 2 - (r + 1) ^ 2 := by
      zify [show r + 1 ≤ d by omega, show (r + 1) ^ 2 ≤ d ^ 2 by nlinarith]
      ring
    have hicc_step : Finset.Icc 1 (r + 1) = insert (r + 1) (Finset.Icc 1 r) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    have hnm3 : r + 1 ∉ Finset.Icc 1 r := by simp only [Finset.mem_Icc]; omega
    unfold blockProd at ihr ⊢
    simp only [Nat.succ_eq_add_one] at ihr ⊢
    rw [hlo_prev, hhi_prev] at ihr
    rw [show r + 1 + 1 = r + 2 by omega, hlo_eq, hhi_eq, hset,
      Finset.prod_insert hnm1, Finset.prod_insert hnm2, show r + 2 - 1 = r + 1 by omega,
      hicc_step, Finset.prod_insert hnm3]
    rw [show r + 1 - 1 = r by omega] at ihr
    calc
      (d - (r + 1)) * ((d + (r + 1)) * ∏ i ∈ Finset.Icc (d - r) (d + r), i)
          = ((d - (r + 1)) * (d + (r + 1))) * (∏ i ∈ Finset.Icc (d - r) (d + r), i) := by ring
      _ = (d ^ 2 - (r + 1) ^ 2) * (d * ∏ j ∈ Finset.Icc 1 r, (d ^ 2 - j ^ 2)) := by
            rw [hpair, ihr]
      _ = d * ((d ^ 2 - (r + 1) ^ 2) * ∏ j ∈ Finset.Icc 1 r, (d ^ 2 - j ^ 2)) := by ring

/-- **Theorem 17.7 (100% Pure-Mathlib Unconditional — Exact Symmetric Difference-Block &
Cofactor-2 Master Inequality for Erdős #677)**:
For **EVERY `k ≥ 1`** and **EVERY** disjoint collision `blockLcm n k = blockLcm m k` (`n + k ≤ m`),
setting `d := m - n`:
1. `2 ≤ blockCofactor n k` (from strict monotonicity of `blockProd` and `C(m, k) * P(m, k) = C(n, k) * P(n, k)`),
2. `blockProd (d - k) (2 * k - 1) = d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) < d ^ (2 * k - 1)`,
3. **Exact Master Difference-Block Inequality:**
   `2 * (2 * k - 1).factorial * blockProd n k ≤ blockCofactor n k * (2 * k - 1).factorial * blockProd n k ≤ (k - 1).factorial * blockLcm 0 (2 * k - 1) * (d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2))`,
   and strictly `< (k - 1).factorial * blockLcm 0 (2 * k - 1) * d ^ (2 * k - 1)`! -/
theorem erdos677_exact_symmetric_difference_block_bound {n m k : ℕ} (hk : 1 ≤ k)
    (hdisj : n + k ≤ m) (heq : blockLcm n k = blockLcm m k) :
    let d := m - n;
    2 ≤ blockCofactor n k ∧
    blockProd (d - k) (2 * k - 1) = d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) ∧
    d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) < d ^ (2 * k - 1) ∧
    2 * (2 * k - 1).factorial * blockProd n k ≤
      blockCofactor n k * (2 * k - 1).factorial * blockProd n k ∧
    blockCofactor n k * (2 * k - 1).factorial * blockProd n k ≤
      (k - 1).factorial * blockLcm 0 (2 * k - 1) *
        (d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2)) ∧
    2 * (2 * k - 1).factorial * blockProd n k <
      (k - 1).factorial * blockLcm 0 (2 * k - 1) * d ^ (2 * k - 1) := by
  set d := m - n
  have hnm : n < m := by omega
  have hd_ge : k ≤ d := by omega
  have hk2 : 2 ≤ k := (erdos677_sharp_ratio_with_defect_cancellation hk hnm heq).1
  -- 1. `2 ≤ blockCofactor n k`
  have hC_ge2 : 2 ≤ blockCofactor n k := by
    have hCm_pos : 1 ≤ blockCofactor m k := blockCofactor_pos m hk
    have hCP_eq : blockCofactor m k * blockProd m k = blockCofactor n k * blockProd n k := by
      have h1 := blockLcm_mul_blockDefect n k
      have h2 := blockLcm_mul_blockDefect m k
      have h3 := blockDefect_mul_blockCofactor n hk
      have h4 := blockDefect_mul_blockCofactor m hk
      calc
        blockCofactor m k * blockProd m k
            = blockCofactor m k * (blockLcm m k * blockDefect m k) := by rw [h2]
        _ = blockLcm m k * (blockDefect m k * blockCofactor m k) := by ring
        _ = blockLcm n k * (k - 1).factorial := by rw [heq, h4]
        _ = blockLcm n k * (blockDefect n k * blockCofactor n k) := by rw [← h3]
        _ = blockCofactor n k * (blockLcm n k * blockDefect n k) := by ring
        _ = blockCofactor n k * blockProd n k := by rw [h1]
    have hP_lt : blockProd n k < blockProd m k := blockProd_strictMono hk hnm
    have hC_lt : blockCofactor m k < blockCofactor n k := by
      by_contra hge
      push Not at hge
      have : blockCofactor n k * blockProd n k < blockCofactor m k * blockProd m k :=
        lt_of_le_of_lt (Nat.mul_le_mul_right _ hge) (Nat.mul_lt_mul_of_pos_left hP_lt (by omega))
      omega
    omega
  -- 2. Symmetric pairing + strict `< d^(2k-1)` since `k ≥ 2`
  have hsym := symmetric_difference_block_prod_eq hk hd_ge
  have hsym_lt : d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) < d ^ (2 * k - 1) := by
    have h1_mem : 1 ∈ Finset.Icc 1 (k - 1) := Finset.mem_Icc.mpr ⟨le_rfl, by omega⟩
    have hprod_lt : ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2) <
        ∏ _j ∈ Finset.Icc 1 (k - 1), d ^ 2 := by
      rw [← Finset.mul_prod_erase (Finset.Icc 1 (k - 1)) (fun j => d ^ 2 - j ^ 2) h1_mem,
        ← Finset.mul_prod_erase (Finset.Icc 1 (k - 1)) (fun _ => d ^ 2) h1_mem]
      have h1_lt : d ^ 2 - 1 ^ 2 < d ^ 2 := by
        have hd2 : 1 ≤ d ^ 2 := by nlinarith
        omega
      have hrest_le : ∏ j ∈ (Finset.Icc 1 (k - 1)).erase 1, (d ^ 2 - j ^ 2) ≤
          ∏ _j ∈ (Finset.Icc 1 (k - 1)).erase 1, d ^ 2 :=
        Finset.prod_le_prod fun _ _ => Nat.sub_le _ _
      have hrest_pos : 0 < ∏ _j ∈ (Finset.Icc 1 (k - 1)).erase 1, d ^ 2 :=
        Finset.prod_pos fun _ _ => pow_pos (by omega) 2
      exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hrest_le)
        (Nat.mul_lt_mul_of_pos_right h1_lt hrest_pos)
    have hrhs_eq : ∏ _j ∈ Finset.Icc 1 (k - 1), d ^ 2 = d ^ (2 * k - 2) := by
      rw [Finset.prod_const, Nat.card_Icc, ← pow_mul]
      congr 1; omega
    rw [hrhs_eq] at hprod_lt
    have hpow_eq : d * d ^ (2 * k - 2) = d ^ (2 * k - 1) := by
      rw [← pow_succ']
      congr 1; omega
    rw [← hpow_eq]
    exact Nat.mul_lt_mul_of_pos_left hprod_lt (by omega)
  -- 3. Master Difference-Block Inequality
  have hdvd_M : blockLcm n k ∣ blockLcm (d - k) (2 * k - 1) := by
    simpa [two_mul, d] using Path13.erdos677_difference_block_divisibility hk hk hdisj heq
  have hM_le : blockLcm n k ≤ blockLcm (d - k) (2 * k - 1) :=
    Nat.le_of_dvd (blockLcm_pos _ _) hdvd_M
  have h2k1_pos : 1 ≤ 2 * k - 1 := by omega
  have hsand := Path13.erdos677_blockDefect_exact_sandwich_and_periodicity (d - k) h2k1_pos
  have hCd_le : blockCofactor (d - k) (2 * k - 1) * (2 * k - 1) ≤ blockLcm 0 (2 * k - 1) := by
    have h1 : blockCofactor (d - k) (2 * k - 1) ≤ blockLcm 0 (2 * k - 1) / (2 * k - 1) :=
      Nat.le_of_dvd (Nat.div_pos (Nat.le_of_dvd (blockLcm_pos _ _) hsand.2.1) (by omega))
        hsand.2.2.2.1
    calc
      blockCofactor (d - k) (2 * k - 1) * (2 * k - 1)
          ≤ (blockLcm 0 (2 * k - 1) / (2 * k - 1)) * (2 * k - 1) := Nat.mul_le_mul_right _ h1
      _ ≤ blockLcm 0 (2 * k - 1) := Nat.div_mul_le_self _ _
  have hfac_2k1 : (2 * k - 1).factorial = (2 * k - 1) * (2 * k - 2).factorial := by
    have : 2 * k - 1 = (2 * k - 2) + 1 := by omega
    conv_lhs => rw [this, Nat.factorial_succ]
    rw [← this]
  have hD_d : blockDefect (d - k) (2 * k - 1) * blockCofactor (d - k) (2 * k - 1) =
      (2 * k - 2).factorial := by
    have := blockDefect_mul_blockCofactor (d - k) h2k1_pos
    rwa [show 2 * k - 1 - 1 = 2 * k - 2 by omega] at this
  have hmaster_le : blockCofactor n k * (2 * k - 1).factorial * blockProd n k ≤
      (k - 1).factorial * blockLcm 0 (2 * k - 1) *
        (d * ∏ j ∈ Finset.Icc 1 (k - 1), (d ^ 2 - j ^ 2)) := by
    rw [← hsym]
    calc
      blockCofactor n k * (2 * k - 1).factorial * blockProd n k
          = blockCofactor n k * ((2 * k - 1) * (2 * k - 2).factorial) *
              (blockLcm n k * blockDefect n k) := by rw [hfac_2k1, blockLcm_mul_blockDefect]
      _ = blockCofactor n k * ((2 * k - 1) *
              (blockDefect (d - k) (2 * k - 1) * blockCofactor (d - k) (2 * k - 1))) *
              (blockLcm n k * blockDefect n k) := by rw [hD_d]
      _ = (blockDefect n k * blockCofactor n k) *
            (blockCofactor (d - k) (2 * k - 1) * (2 * k - 1)) *
            (blockLcm n k * blockDefect (d - k) (2 * k - 1)) := by ring
      _ = (k - 1).factorial * (blockCofactor (d - k) (2 * k - 1) * (2 * k - 1)) *
            (blockLcm n k * blockDefect (d - k) (2 * k - 1)) := by
            rw [blockDefect_mul_blockCofactor n hk]
      _ ≤ (k - 1).factorial * blockLcm 0 (2 * k - 1) *
            (blockLcm (d - k) (2 * k - 1) * blockDefect (d - k) (2 * k - 1)) :=
            Nat.mul_le_mul (Nat.mul_le_mul_left _ hCd_le) (Nat.mul_le_mul_right _ hM_le)
      _ = (k - 1).factorial * blockLcm 0 (2 * k - 1) * blockProd (d - k) (2 * k - 1) := by
            rw [blockLcm_mul_blockDefect]
  have h2_le : 2 * (2 * k - 1).factorial * blockProd n k ≤
      blockCofactor n k * (2 * k - 1).factorial * blockProd n k :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hC_ge2)
  have hstrict : 2 * (2 * k - 1).factorial * blockProd n k <
      (k - 1).factorial * blockLcm 0 (2 * k - 1) * d ^ (2 * k - 1) :=
    lt_of_le_of_lt (le_trans h2_le hmaster_le)
      (Nat.mul_lt_mul_of_pos_left hsym_lt (Nat.mul_pos (Nat.factorial_pos _) (blockLcm_pos _ _)))
  exact ⟨hC_ge2, hsym, hsym_lt, h2_le, hmaster_le, hstrict⟩

/-- **Theorem 17.8 (100% Pure-Mathlib Unconditional — Sharp Central Falling-Factorial
Stirling Lower Bound for ALL `k ≥ 1`)**:
For **EVERY `k ≥ 1`**:
`(2 / 3 : ℝ) * (4 / Real.exp 1) ^ k * (k : ℝ) ^ k < ((2 * k - 1).factorial : ℝ) / ((k - 1).factorial : ℝ)`. -/
theorem central_falling_factorial_stirling_lower {k : ℕ} (hk : 1 ≤ k) :
    (2 / 3 : ℝ) * (4 / Real.exp 1) ^ k * (k : ℝ) ^ k <
      ((2 * k - 1).factorial : ℝ) / ((k - 1).factorial : ℝ) := by
  by_cases hk1 : k = 1
  · subst hk1
    have he_gt : (2.71828 : ℝ) < Real.exp 1 := by
      have := (abs_sub_le_iff.mp Real.exp_one_near_10).2
      linarith
    simp only [Nat.reduceSub, Nat.factorial_one, Nat.factorial_zero,
      Nat.cast_one, div_one, pow_one, mul_one]
    have h1 : (2 / 3 : ℝ) * (4 / Real.exp 1) < (2 / 3 : ℝ) * (4 / 2.71828) := by
      apply mul_lt_mul_of_pos_left _ (by norm_num)
      exact div_lt_div_of_pos_left (by norm_num) (by norm_num) he_gt
    linarith
  · have hk2 : 2 ≤ k := by omega
    have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
    -- Use `(2k - 1)! / (k - 1)! = (1/2) * (2k)! / k!`
    have hratio_eq : ((2 * k - 1).factorial : ℝ) / ((k - 1).factorial : ℝ) =
        ((2 * k).factorial : ℝ) / (2 * (k.factorial : ℝ)) := by
      have h1 : (2 * k).factorial = (2 * k) * (2 * k - 1).factorial := by
        have : 2 * k = (2 * k - 1) + 1 := by omega
        conv_lhs => rw [this, Nat.factorial_succ]; rw [← this]
      have h2 : k.factorial = k * (k - 1).factorial := by
        have : k = (k - 1) + 1 := by omega
        conv_lhs => rw [this, Nat.factorial_succ]; rw [← this]
      rw [h1, h2]
      push_cast
      field_simp [hk_pos.ne', (Nat.cast_pos.mpr (Nat.factorial_pos (k - 1))).ne']
    rw [hratio_eq]
    -- Take logs and apply Theorem 17.1!
    have hst_2k := (stirling_log_factorial_two_sided_and_floor_cancellation.1 (2 * k) (by omega)).1
    have hst_k := (stirling_log_factorial_two_sided_and_floor_cancellation.1 k hk).2
    have h24 : 1 / (12 * (k : ℝ)) ≤ (1 : ℝ) / 24 := by
      have hk_ge2 : (2 : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk2
      exact one_div_le_one_div_of_le (by norm_num) (by linarith)
    have hlog_2k : Real.log ((2 * k : ℕ) : ℝ) = Real.log 2 + Real.log (k : ℝ) := by
      rw [Nat.cast_mul, Nat.cast_ofNat, Real.log_mul (by norm_num) hk_pos.ne']
    have h2h := log_two_bounds.2
    have h3l := log_three_bounds.1
    have h2l := log_two_bounds.1
    have hlog_lhs : Real.log ((2 / 3 : ℝ) * (4 / Real.exp 1) ^ k * (k : ℝ) ^ k) =
        Real.log 2 - Real.log 3 + (k : ℝ) * (2 * Real.log 2 - 1) + (k : ℝ) * Real.log (k : ℝ) := by
      rw [Real.log_mul (by positivity) (by positivity),
        Real.log_mul (by norm_num) (by positivity),
        Real.log_div (by norm_num) (by norm_num),
        Real.log_pow, Real.log_div (by norm_num) (Real.exp_pos 1).ne',
        show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow, Real.log_exp, Real.log_pow]
      push_cast; ring
    have hlog_rhs : Real.log (((2 * k).factorial : ℝ) / (2 * (k.factorial : ℝ))) =
        Real.log ((2 * k).factorial : ℝ) - Real.log 2 - Real.log (k.factorial : ℝ) := by
      rw [Real.log_div (Nat.cast_pos.mpr (Nat.factorial_pos _)).ne' (by positivity),
        Real.log_mul (by norm_num) (Nat.cast_pos.mpr (Nat.factorial_pos _)).ne']
      ring
    have hlog_lt : Real.log ((2 / 3 : ℝ) * (4 / Real.exp 1) ^ k * (k : ℝ) ^ k) <
        Real.log (((2 * k).factorial : ℝ) / (2 * (k.factorial : ℝ))) := by
      rw [hlog_lhs, hlog_rhs]
      rw [hlog_2k] at hst_2k
      push_cast at hst_2k
      -- Check constant: `(log 2 - log 3) < -0.40546`, whereas `-(1/2)*log 2 - 1/24 > -0.38825`!
      linarith
    exact (Real.log_lt_log_iff (by positivity) (by positivity)).mp hlog_lt

/-- **Theorem 17.9 (100% Pure-Mathlib Unconditional — Breaking the Universal Gap-Exponent Wall
BELOW `e^(2k)` Across ALL `k ≥ 1`)**:
For **EVERY `k ≥ 1`** and **EVERY** disjoint Erdős #677 collision `blockLcm n k = blockLcm m k`
(`n + k ≤ m`), setting `d := m - n`:
1. **Universal Sub-`e^(2k)` Bound (ALL `k ≥ 1`):**
   `((k : ℝ) * (n + 1 : ℝ)) ^ k < (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k * (d : ℝ) ^ (2 * k - 1)`
   (base `281 / 50 = 5.62 < (2.371)^2 ≪ e^2 ≈ 7.389 ≪ 9 = 3^2`, AND replaces Path 15's
   `k^(k-1)` with `k^k` and `(d + k - 1)^(2k - 1)` with `d^(2k - 1)`!!).
2. **Explicit `e^(2k)`-Wall Breakthrough (ALL `k ≥ 1`):**
   `((k : ℝ) * (n + 1 : ℝ)) ^ k < (2371 / 1000 : ℝ) ^ (2 * k) * (d : ℝ) ^ (2 * k - 1)` AND
   `((k : ℝ) * (n + 1 : ℝ)) ^ k < (Real.exp 1) ^ (2 * k) * (d : ℝ) ^ (2 * k - 1)`!
3. **Asymptotic Sub-`5.59^k` Bound (ALL `k ≥ 240001`):**
   `((k : ℝ) * (n + 1 : ℝ)) ^ k < (559 / 100 : ℝ) ^ k * (d : ℝ) ^ (2 * k - 1)`! -/
theorem erdos677_universal_gap_exponent_below_e_sq {n m k : ℕ} (hk : 1 ≤ k)
    (hdisj : n + k ≤ m) (heq : blockLcm n k = blockLcm m k) :
    let d := m - n;
    ((k : ℝ) * (n + 1 : ℝ)) ^ k <
      (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k * (d : ℝ) ^ (2 * k - 1) ∧
    ((k : ℝ) * (n + 1 : ℝ)) ^ k <
      (2371 / 1000 : ℝ) ^ (2 * k) * (d : ℝ) ^ (2 * k - 1) ∧
    ((k : ℝ) * (n + 1 : ℝ)) ^ k <
      (Real.exp 1) ^ (2 * k) * (d : ℝ) ^ (2 * k - 1) ∧
    (240001 ≤ k →
      ((k : ℝ) * (n + 1 : ℝ)) ^ k < (559 / 100 : ℝ) ^ k * (d : ℝ) ^ (2 * k - 1)) := by
  set d := m - n
  have hd_pos : (0 : ℝ) < (d : ℝ) := Nat.cast_pos.mpr (by omega)
  have hfac_pos : (0 : ℝ) < ((k - 1).factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
  have hgap := (erdos677_exact_symmetric_difference_block_bound hk hdisj heq).2.2.2.2.2
  have hpow_le : (n + 1) ^ k ≤ blockProd n k := pow_le_blockProd n k
  have hgap_pow : 2 * (2 * k - 1).factorial * (n + 1) ^ k <
      (k - 1).factorial * blockLcm 0 (2 * k - 1) * d ^ (2 * k - 1) :=
    lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow_le) hgap
  have hgap_r : 2 * (((2 * k - 1).factorial : ℝ) / ((k - 1).factorial : ℝ)) * (n + 1 : ℝ) ^ k <
      (blockLcm 0 (2 * k - 1) : ℝ) * (d : ℝ) ^ (2 * k - 1) := by
    have hcast : (2 : ℝ) * ((2 * k - 1).factorial : ℝ) * (n + 1 : ℝ) ^ k <
        ((k - 1).factorial : ℝ) * (blockLcm 0 (2 * k - 1) : ℝ) * (d : ℝ) ^ (2 * k - 1) := by
      exact_mod_cast hgap_pow
    have hdiv := div_lt_div_of_pos_right hcast hfac_pos
    have hlhs : (2 : ℝ) * ((2 * k - 1).factorial : ℝ) * (n + 1 : ℝ) ^ k / ((k - 1).factorial : ℝ) =
        2 * (((2 * k - 1).factorial : ℝ) / ((k - 1).factorial : ℝ)) * (n + 1 : ℝ) ^ k := by ring
    have hrhs : ((k - 1).factorial : ℝ) * (blockLcm 0 (2 * k - 1) : ℝ) * (d : ℝ) ^ (2 * k - 1) /
        ((k - 1).factorial : ℝ) = (blockLcm 0 (2 * k - 1) : ℝ) * (d : ℝ) ^ (2 * k - 1) := by
      field_simp [hfac_pos.ne']
    rwa [hlhs, hrhs] at hdiv
  have hst := central_falling_factorial_stirling_lower hk
  have hcomb : (4 / 3 : ℝ) * (4 / Real.exp 1) ^ k * ((k : ℝ) * (n + 1 : ℝ)) ^ k <
      (blockLcm 0 (2 * k - 1) : ℝ) * (d : ℝ) ^ (2 * k - 1) := by
    have h1 := mul_lt_mul_of_pos_left hst (by norm_num : (0 : ℝ) < 2)
    have h2 := mul_lt_mul_of_pos_right h1 (by positivity : (0 : ℝ) < (n + 1 : ℝ) ^ k)
    have h3 : 2 * ((2 / 3 : ℝ) * (4 / Real.exp 1) ^ k * (k : ℝ) ^ k) * (n + 1 : ℝ) ^ k =
        (4 / 3 : ℝ) * (4 / Real.exp 1) ^ k * ((k : ℝ) * (n + 1 : ℝ)) ^ k := by
      rw [mul_pow]; ring
    linarith
  have he_lt : Real.exp 1 < (2.718282 : ℝ) := by
    have := (abs_sub_le_iff.mp Real.exp_one_near_10).1
    norm_num at this
    linarith
  have he_gt : (2.718 : ℝ) < Real.exp 1 := by
    have := (abs_sub_le_iff.mp Real.exp_one_near_10).2
    linarith
  -- Helper: from `L_{2k-1} < C^(2k-1)` (`C > 0`), deduce `(k*(n+1))^k < (3/(4*C)) * (e*C^2/4)^k * d^(2k-1)`
  have hmaster_C : ∀ C : ℝ, 0 < C → (blockLcm 0 (2 * k - 1) : ℝ) < C ^ (2 * k - 1) →
      ((k : ℝ) * (n + 1 : ℝ)) ^ k <
        (3 / (4 * C)) * (Real.exp 1 * C ^ 2 / 4) ^ k * (d : ℝ) ^ (2 * k - 1) := by
    intro C hC hLC
    have hC_split : C ^ (2 * k - 1) = (1 / C) * (C ^ 2) ^ k := by
      have h1 : C * C ^ (2 * k - 1) = C ^ (2 * k) := by
        rw [← pow_succ']; congr 1; omega
      rw [← pow_mul]
      field_simp [hC.ne']
      linarith
    have hlt1 : (4 / 3 : ℝ) * (4 / Real.exp 1) ^ k * ((k : ℝ) * (n + 1 : ℝ)) ^ k <
        (1 / C) * (C ^ 2) ^ k * (d : ℝ) ^ (2 * k - 1) := by
      rw [← hC_split]
      exact lt_trans hcomb (mul_lt_mul_of_pos_right hLC (by positivity))
    have hscale_pos : 0 < (3 / 4 : ℝ) * (Real.exp 1 / 4) ^ k := by positivity
    have hlt2 := mul_lt_mul_of_pos_left hlt1 hscale_pos
    have hlhs_eq : (3 / 4 : ℝ) * (Real.exp 1 / 4) ^ k *
        ((4 / 3 : ℝ) * (4 / Real.exp 1) ^ k * ((k : ℝ) * (n + 1 : ℝ)) ^ k) =
        ((k : ℝ) * (n + 1 : ℝ)) ^ k := by
      have hinv : (Real.exp 1 / 4) ^ k * (4 / Real.exp 1) ^ k = 1 := by
        rw [← mul_pow]; field_simp [(Real.exp_pos 1).ne']; simp
      calc
        (3 / 4 : ℝ) * (Real.exp 1 / 4) ^ k *
            ((4 / 3 : ℝ) * (4 / Real.exp 1) ^ k * ((k : ℝ) * (n + 1 : ℝ)) ^ k)
            = ((3 / 4 : ℝ) * (4 / 3 : ℝ)) *
                ((Real.exp 1 / 4) ^ k * (4 / Real.exp 1) ^ k) * ((k : ℝ) * (n + 1 : ℝ)) ^ k := by ring
        _ = ((k : ℝ) * (n + 1 : ℝ)) ^ k := by rw [hinv]; ring
    have hrhs_eq : (3 / 4 : ℝ) * (Real.exp 1 / 4) ^ k *
        ((1 / C) * (C ^ 2) ^ k * (d : ℝ) ^ (2 * k - 1)) =
        (3 / (4 * C)) * (Real.exp 1 * C ^ 2 / 4) ^ k * (d : ℝ) ^ (2 * k - 1) := by
      have hpow_m : (Real.exp 1 / 4) ^ k * (C ^ 2) ^ k = (Real.exp 1 * C ^ 2 / 4) ^ k := by
        rw [← mul_pow]; congr 1; ring
      calc
        (3 / 4 : ℝ) * (Real.exp 1 / 4) ^ k * ((1 / C) * (C ^ 2) ^ k * (d : ℝ) ^ (2 * k - 1))
            = (3 / (4 * C)) * ((Real.exp 1 / 4) ^ k * (C ^ 2) ^ k) * (d : ℝ) ^ (2 * k - 1) := by ring
        _ = (3 / (4 * C)) * (Real.exp 1 * C ^ 2 / 4) ^ k * (d : ℝ) ^ (2 * k - 1) := by rw [hpow_m]
    rwa [hlhs_eq, hrhs_eq] at hlt2
  have h1_bound : ((k : ℝ) * (n + 1 : ℝ)) ^ k <
      (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k * (d : ℝ) ^ (2 * k - 1) := by
    have hm := hmaster_C (23 / 8 : ℝ) (by norm_num) (blockLcm_zero_lt_sharp_global.1 (2 * k - 1) (by omega))
    have hbase_le : Real.exp 1 * (23 / 8 : ℝ) ^ 2 / 4 ≤ (281 / 50 : ℝ) := by linarith
    have hpow_le2 : (Real.exp 1 * (23 / 8 : ℝ) ^ 2 / 4) ^ k ≤ (281 / 50 : ℝ) ^ k :=
      pow_le_pow_left₀ (by positivity) hbase_le k
    have hpref : (3 : ℝ) / (4 * (23 / 8 : ℝ)) = 6 / 23 := by norm_num
    rw [hpref] at hm
    exact lt_of_lt_of_le hm (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left hpow_le2 (by norm_num)) (by positivity))
  refine ⟨h1_bound, ?_, ?_, ?_⟩
  · have h281_le : (281 / 50 : ℝ) ^ k ≤ (2371 / 1000 : ℝ) ^ (2 * k) := by
      rw [pow_mul]
      exact pow_le_pow_left₀ (by norm_num) (by norm_num) k
    have h623 : (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k ≤ (2371 / 1000 : ℝ) ^ (2 * k) := by
      have : (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k ≤ 1 * (281 / 50 : ℝ) ^ k :=
        mul_le_mul_of_nonneg_right (by norm_num) (by positivity)
      linarith
    exact lt_of_lt_of_le h1_bound (mul_le_mul_of_nonneg_right h623 (by positivity))
  · have h281_le : (281 / 50 : ℝ) ^ k ≤ (Real.exp 1) ^ (2 * k) := by
      rw [pow_mul]
      exact pow_le_pow_left₀ (by norm_num) (by nlinarith) k
    have h623 : (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k ≤ (Real.exp 1) ^ (2 * k) := by
      have : (6 / 23 : ℝ) * (281 / 50 : ℝ) ^ k ≤ 1 * (281 / 50 : ℝ) ^ k :=
        mul_le_mul_of_nonneg_right (by norm_num) (by positivity)
      linarith
    exact lt_of_lt_of_le h1_bound (mul_le_mul_of_nonneg_right h623 (by positivity))
  · intro hk_big
    have hm := hmaster_C (2867 / 1000 : ℝ) (by norm_num)
      (blockLcm_zero_lt_sharp_asymptotic (by omega : 480000 ≤ 2 * k - 1))
    have hbase_le : Real.exp 1 * (2867 / 1000 : ℝ) ^ 2 / 4 ≤ (559 / 100 : ℝ) := by linarith
    have hpow_le2 : (Real.exp 1 * (2867 / 1000 : ℝ) ^ 2 / 4) ^ k ≤ (559 / 100 : ℝ) ^ k :=
      pow_le_pow_left₀ (by positivity) hbase_le k
    have hpref_le : (3 : ℝ) / (4 * (2867 / 1000 : ℝ)) ≤ 1 := by norm_num
    have h1 : (3 : ℝ) / (4 * (2867 / 1000 : ℝ)) * (Real.exp 1 * (2867 / 1000 : ℝ) ^ 2 / 4) ^ k ≤
        (559 / 100 : ℝ) ^ k := by
      calc
        (3 : ℝ) / (4 * (2867 / 1000 : ℝ)) * (Real.exp 1 * (2867 / 1000 : ℝ) ^ 2 / 4) ^ k
            ≤ 1 * (559 / 100 : ℝ) ^ k := mul_le_mul hpref_le hpow_le2 (by positivity) (by norm_num)
        _ = (559 / 100 : ℝ) ^ k := one_mul _
    exact lt_of_lt_of_le hm (mul_le_mul_of_nonneg_right h1 (by positivity))

/-- **Theorem 17.10 (100% Pure-Mathlib Unconditional — Exact Sharp Pure-`ℕ` Unconditional Gap
Floors for `k = 7, 8, 9, 10, 11, 12`)**:
Directly dividing out `(k - 1)! * L_{2k - 1}` in Theorem 17.7 yields `217×` to `16,261×` sharper
pure-`ℕ` gap floors than Path 15 for every disjoint collision (`d := m - n`):
- `k = 7`:  `48 * blockProd n 7 ≤ d * ∏ j ∈ Icc 1 6, (d^2 - j^2) < d^13`,
- `k = 8`:  `1440 * blockProd n 8 ≤ d * ∏ j ∈ Icc 1 7, (d^2 - j^2) < d^15`,
- `k = 9`:  `1440 * blockProd n 9 ≤ d * ∏ j ∈ Icc 1 8, (d^2 - j^2) < d^17`,
- `k = 10`: `2880 * blockProd n 10 ≤ d * ∏ j ∈ Icc 1 9, (d^2 - j^2) < d^19`,
- `k = 11`: `120960 * blockProd n 11 ≤ d * ∏ j ∈ Icc 1 10, (d^2 - j^2) < d^21`,
- `k = 12`: `241920 * blockProd n 12 ≤ d * ∏ j ∈ Icc 1 11, (d^2 - j^2) < d^23`! -/
theorem erdos677_k7_to_k12_exact_sharp_gap_floors :
    (∀ n m, n + 7 ≤ m → blockLcm n 7 = blockLcm m 7 →
      48 * blockProd n 7 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 6, ((m - n) ^ 2 - j ^ 2) ∧
      48 * blockProd n 7 < (m - n) ^ 13) ∧
    (∀ n m, n + 8 ≤ m → blockLcm n 8 = blockLcm m 8 →
      1440 * blockProd n 8 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 7, ((m - n) ^ 2 - j ^ 2) ∧
      1440 * blockProd n 8 < (m - n) ^ 15) ∧
    (∀ n m, n + 9 ≤ m → blockLcm n 9 = blockLcm m 9 →
      1440 * blockProd n 9 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 8, ((m - n) ^ 2 - j ^ 2) ∧
      1440 * blockProd n 9 < (m - n) ^ 17) ∧
    (∀ n m, n + 10 ≤ m → blockLcm n 10 = blockLcm m 10 →
      2880 * blockProd n 10 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 9, ((m - n) ^ 2 - j ^ 2) ∧
      2880 * blockProd n 10 < (m - n) ^ 19) ∧
    (∀ n m, n + 11 ≤ m → blockLcm n 11 = blockLcm m 11 →
      120960 * blockProd n 11 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 10, ((m - n) ^ 2 - j ^ 2) ∧
      120960 * blockProd n 11 < (m - n) ^ 21) ∧
    (∀ n m, n + 12 ≤ m → blockLcm n 12 = blockLcm m 12 →
      241920 * blockProd n 12 ≤ (m - n) * ∏ j ∈ Finset.Icc 1 11, ((m - n) ^ 2 - j ^ 2) ∧
      241920 * blockProd n 12 < (m - n) ^ 23) := by
  have hhelper : ∀ (k C : ℕ), 1 ≤ k →
      2 * (2 * k - 1).factorial = C * ((k - 1).factorial * blockLcm 0 (2 * k - 1)) →
      ∀ n m, n + k ≤ m → blockLcm n k = blockLcm m k →
        C * blockProd n k ≤ (m - n) * ∏ j ∈ Finset.Icc 1 (k - 1), ((m - n) ^ 2 - j ^ 2) ∧
        C * blockProd n k < (m - n) ^ (2 * k - 1) := by
    intro k C hk hC n m hdisj heq
    obtain ⟨_, _, hsym_lt, h2_le, hmaster, _⟩ :=
      erdos677_exact_symmetric_difference_block_bound hk hdisj heq
    have hle_mul : ((k - 1).factorial * blockLcm 0 (2 * k - 1)) * (C * blockProd n k) ≤
        ((k - 1).factorial * blockLcm 0 (2 * k - 1)) *
          ((m - n) * ∏ j ∈ Finset.Icc 1 (k - 1), ((m - n) ^ 2 - j ^ 2)) := by
      have h1 : ((k - 1).factorial * blockLcm 0 (2 * k - 1)) * (C * blockProd n k) =
          2 * (2 * k - 1).factorial * blockProd n k := by
        rw [hC]; ring
      rw [h1]
      exact le_trans h2_le hmaster
    have hle := Nat.le_of_mul_le_mul_left hle_mul
      (Nat.mul_pos (Nat.factorial_pos _) (blockLcm_pos _ _))
    exact ⟨hle, lt_of_le_of_lt hle hsym_lt⟩
  exact ⟨hhelper 7 48 (by decide) (by decide),
         hhelper 8 1440 (by decide) (by decide),
         hhelper 9 1440 (by decide) (by decide),
         hhelper 10 2880 (by decide) (by decide),
         hhelper 11 120960 (by decide) (by decide),
         hhelper 12 241920 (by decide) (by decide)⟩

end PillarIII_SubE2kGapWallAndExactFloors

/-! ============================================================================
    PILLAR IV: ATG BLOCK-INTERSECTION MATRIX `A_{i, j} = gcd(n + i + 1, m + j + 1)`,
    DIAGONAL ROUGH-PART FACTORIZATION & ADELIC TENSOR-POWER AMPLIFICATION
    ============================================================================ -/

section PillarIV_ATGBlockIntersectionMatrix

/-- The `k × k` block-intersection matrix `A_{i, j} = gcd(n + i + 1, m + j + 1)`. -/
def blockInterMat (n m k : ℕ) (i j : Fin k) : ℕ :=
  Nat.gcd (n + i.1 + 1) (m + j.1 + 1)

/-- The `> k`-rough part of the block-intersection matrix `R_{i, j} = roughPart k A_{i, j}`. -/
def roughInterMat (n m k : ℕ) (i j : Fin k) : ℕ :=
  roughPart k (blockInterMat n m k i j)

/-- Exact multiplicativity of `roughPart k` on positive integers. -/
private lemma roughPart_mul (k : ℕ) {a b : ℕ} (ha : 0 < a) (hb : 0 < b) :
    roughPart k (a * b) = roughPart k a * roughPart k b := by
  have hne_ab : roughPart k (a * b) ≠ 0 := (roughPart_pos k (a * b)).ne'
  have hne_prod : roughPart k a * roughPart k b ≠ 0 :=
    (Nat.mul_pos (roughPart_pos k a) (roughPart_pos k b)).ne'
  apply Nat.eq_of_factorization_eq hne_ab hne_prod
  intro p
  have hfact : ∀ N : ℕ, 0 < N →
      (roughPart k N).factorization p = if k < p then N.factorization p else 0 := by
    intro N hN
    have hmul := smoothPart_mul_roughPart k hN
    have hcop := smoothPart_coprime_roughPart k N
    by_cases hp : p.Prime
    · have hadd : (smoothPart k N).factorization p + (roughPart k N).factorization p =
          N.factorization p := by
        have h := congrArg (fun x => x.factorization p) hmul
        rw [Nat.factorization_mul (smoothPart_pos k N).ne' (roughPart_pos k N).ne'] at h
        simpa using h
      by_cases hpk : k < p
      · simp only [hpk, ↓reduceIte]
        have hs0 : (smoothPart k N).factorization p = 0 := by
          apply Nat.factorization_eq_zero_of_not_dvd
          intro hdvd
          unfold smoothPart at hdvd
          obtain ⟨q, hq, hpq⟩ := (hp.prime.dvd_finsetProd_iff _).mp hdvd
          have hq_f := Finset.mem_filter.mp hq
          have hq_pr := Nat.prime_of_mem_primeFactors hq_f.1
          have hpeq := (Nat.prime_dvd_prime_iff_eq hp hq_pr).mp (hp.dvd_of_dvd_pow hpq)
          omega
        omega
      · simp only [hpk, ↓reduceIte]
        apply Nat.factorization_eq_zero_of_not_dvd
        intro hdvd
        unfold roughPart at hdvd
        obtain ⟨q, hq, hpq⟩ := (hp.prime.dvd_finsetProd_iff _).mp hdvd
        have hq_f := Finset.mem_filter.mp hq
        have hq_pr := Nat.prime_of_mem_primeFactors hq_f.1
        have hpeq := (Nat.prime_dvd_prime_iff_eq hp hq_pr).mp (hp.dvd_of_dvd_pow hpq)
        omega
    · simp [Nat.factorization_eq_zero_of_not_prime _ hp]
  rw [hfact (a * b) (Nat.mul_pos ha hb),
    Nat.factorization_mul (roughPart_pos k a).ne' (roughPart_pos k b).ne', Finsupp.add_apply,
    hfact a ha, hfact b hb, Nat.factorization_mul ha.ne' hb.ne', Finsupp.add_apply]
  split_ifs <;> simp

private lemma roughPart_finset_prod {ι : Type*} (s : Finset ι) (k : ℕ) (f : ι → ℕ)
    (hf : ∀ i ∈ s, 0 < f i) :
    roughPart k (∏ i ∈ s, f i) = ∏ i ∈ s, roughPart k (f i) := by
  classical
  induction s using Finset.induction with
  | empty => simp [roughPart]
  | insert a s has ih =>
    rw [Finset.prod_insert has, Finset.prod_insert has]
    have ha : 0 < f a := hf a (Finset.mem_insert_self a s)
    have hs : ∀ i ∈ s, 0 < f i := fun i hi => hf i (Finset.mem_insert_of_mem hi)
    rw [roughPart_mul k ha (Finset.prod_pos hs), ih hs]

private lemma roughPart_dvd_roughPart {k a b : ℕ} (ha : 0 < a) (hb : 0 < b) (hdvd : a ∣ b) :
    roughPart k a ∣ roughPart k b := by
  rcases hdvd with ⟨q, rfl⟩
  have hq : 0 < q := Nat.pos_of_ne_zero fun h0 => by rw [h0, mul_zero] at hb; omega
  rw [roughPart_mul k ha hq]
  exact dvd_mul_right _ _

private lemma roughPart_dvd_self_loc (k : ℕ) {N : ℕ} (hN : 0 < N) : roughPart k N ∣ N :=
  ⟨smoothPart k N, by rw [mul_comm]; exact (smoothPart_mul_roughPart k hN).symm⟩

private lemma finset_prod_dvd_of_nat_coprime {ι : Type*} {s : Finset ι} {f : ι → ℕ} {n : ℕ}
    (hcop : (s : Set ι).Pairwise fun i j => Nat.Coprime (f i) (f j))
    (hdvd : ∀ i ∈ s, f i ∣ n) : (∏ i ∈ s, f i) ∣ n := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert a s has ih =>
    rw [Finset.prod_insert has]
    have ha_dvd : f a ∣ n := hdvd a (Finset.mem_insert_self a s)
    have hs_dvd : (∏ i ∈ s, f i) ∣ n := ih
      (hcop.mono (by simp)) (fun i hi => hdvd i (Finset.mem_insert_of_mem hi))
    have ha_cop : Nat.Coprime (f a) (∏ i ∈ s, f i) :=
      Nat.Coprime.prod_right fun i hi =>
        hcop (Finset.mem_insert_self a s) (Finset.mem_insert_of_mem hi) (fun h => has (h ▸ hi))
    exact ha_cop.mul_dvd_of_dvd_of_dvd ha_dvd hs_dvd

private lemma roughPart_coprime_of_sub_lt {k a b : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hne : a ≠ b) (hdiff : a - b < k ∧ b - a < k) :
    Nat.Coprime (roughPart k a) (roughPart k b) := by
  rw [Nat.coprime_iff_gcd_eq_one]
  by_contra hne1
  set g := Nat.gcd (roughPart k a) (roughPart k b)
  have hg_pos : 0 < g := Nat.gcd_pos_of_pos_left _ (roughPart_pos k a)
  have hp_pr : g.minFac.Prime := Nat.minFac_prime hne1
  have hp_g : g.minFac ∣ g := Nat.minFac_dvd g
  have hp_ra : g.minFac ∣ roughPart k a := dvd_trans hp_g (Nat.gcd_dvd_left _ _)
  have hp_rb : g.minFac ∣ roughPart k b := dvd_trans hp_g (Nat.gcd_dvd_right _ _)
  have hp_gt : k < g.minFac := by
    unfold roughPart at hp_ra
    obtain ⟨q, hq, hpq⟩ := (hp_pr.prime.dvd_finsetProd_iff _).mp hp_ra
    have hq_f := Finset.mem_filter.mp hq
    have hq_pr := Nat.prime_of_mem_primeFactors hq_f.1
    have hpeq := (Nat.prime_dvd_prime_iff_eq hp_pr hq_pr).mp (hp_pr.dvd_of_dvd_pow hpq)
    omega
  have hp_a : g.minFac ∣ a := dvd_trans hp_ra (roughPart_dvd_self_loc k ha)
  have hp_b : g.minFac ∣ b := dvd_trans hp_rb (roughPart_dvd_self_loc k hb)
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hsub := Nat.dvd_sub hp_b hp_a
    have hle := Nat.le_of_dvd (by omega) hsub
    omega
  · have hsub := Nat.dvd_sub hp_a hp_b
    have hle := Nat.le_of_dvd (by omega) hsub
    omega

/-- **Theorem 17.11 (100% Pure-Mathlib Unconditional — Block-Intersection Matrix Toeplitz
Divisibility, Row/Column Rough Factorization & Diagonal Rough-Block Divisibility)**:
For **EVERY `k ≥ 1`** and **EVERY** disjoint collision `blockLcm n k = blockLcm m k` (`n + k ≤ m`),
setting `d := m - n`:
1. **Toeplitz Divisibility:** For every `i j : Fin k`,
   `blockInterMat n m k i j ∣ (m + j.1 + 1) - (n + i.1 + 1)` and
   `roughInterMat n m k i j ∣ roughPart k ((m + j.1 + 1) - (n + i.1 + 1))`.
2. **Exact Row & Column Rough Factorization:**
   `∀ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j = roughPart k (n + i.1 + 1)` and
   `∀ j : Fin k, ∏ i : Fin k, roughInterMat n m k i j = roughPart k (m + j.1 + 1)`.
3. **Exact Diagonal Rough Divisibility:** For every diagonal `s : Fin (2 * k - 1)`,
   the entries along diagonal `j + (k - 1) = i + s` are pairwise coprime and satisfy
   `∏ p ∈ Finset.univ.filter (fun p : Fin k × Fin k => p.2.1 + (k - 1) = p.1.1 + s.1), roughInterMat n m k p.1 p.2 ∣ roughPart k ((d - k) + 1 + s.1)`.
4. **Global Exact Rough-Block Divisibility:**
   `roughPart k (blockProd n k) = ∏ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j` AND
   `roughPart k (blockProd n k) ∣ roughPart k (blockProd (d - k) (2 * k - 1))`! -/
theorem erdos677_blockIntersection_diagonal_rough_dvd {n m k : ℕ} (hk : 1 ≤ k)
    (hdisj : n + k ≤ m) (heq : blockLcm n k = blockLcm m k) :
    let d := m - n;
    (∀ i j : Fin k,
      blockInterMat n m k i j ∣ (m + j.1 + 1) - (n + i.1 + 1) ∧
      roughInterMat n m k i j ∣ roughPart k ((m + j.1 + 1) - (n + i.1 + 1))) ∧
    (∀ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j = roughPart k (n + i.1 + 1)) ∧
    (∀ j : Fin k, ∏ i : Fin k, roughInterMat n m k i j = roughPart k (m + j.1 + 1)) ∧
    (∀ s : Fin (2 * k - 1),
      (∏ p ∈ (Finset.univ : Finset (Fin k × Fin k)).filter
        (fun p => p.2.1 + (k - 1) = p.1.1 + s.1), roughInterMat n m k p.1 p.2) ∣
      roughPart k ((d - k) + 1 + s.1)) ∧
    roughPart k (blockProd n k) = ∏ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j ∧
    roughPart k (blockProd n k) ∣ roughPart k (blockProd (d - k) (2 * k - 1)) := by
  set d := m - n
  -- 1. Toeplitz divisibility
  have htoep : ∀ i j : Fin k,
      blockInterMat n m k i j ∣ (m + j.1 + 1) - (n + i.1 + 1) ∧
      roughInterMat n m k i j ∣ roughPart k ((m + j.1 + 1) - (n + i.1 + 1)) := by
    intro i j
    have hdvd : blockInterMat n m k i j ∣ (m + j.1 + 1) - (n + i.1 + 1) :=
      Nat.dvd_sub (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_left _ _)
    have hpos1 : 0 < blockInterMat n m k i j := Nat.gcd_pos_of_pos_left _ (by omega)
    have hpos2 : 0 < (m + j.1 + 1) - (n + i.1 + 1) := by omega
    exact ⟨hdvd, roughPart_dvd_roughPart hpos1 hpos2 hdvd⟩
  -- Helper: symmetric row factorization for any two blocks with equal blockLcm
  have hrow_gen : ∀ (a b : ℕ), blockLcm a k = blockLcm b k →
      ∀ i : Fin k,
        ∏ j : Fin k, roughPart k (Nat.gcd (a + i.1 + 1) (b + j.1 + 1)) =
          roughPart k (a + i.1 + 1) := by
    intro a b hab i
    have hne1 : (∏ j : Fin k, roughPart k (Nat.gcd (a + i.1 + 1) (b + j.1 + 1))) ≠ 0 :=
      (Finset.prod_pos fun j _ => roughPart_pos k _).ne'
    have hne2 : roughPart k (a + i.1 + 1) ≠ 0 := (roughPart_pos k _).ne'
    apply Nat.eq_of_factorization_eq hne1 hne2
    intro p
    -- Compute `(roughPart k N).factorization p`
    have hrf : ∀ N : ℕ, 0 < N →
        (roughPart k N).factorization p = if k < p then N.factorization p else 0 := by
      intro N hN
      by_cases hp : p.Prime
      · have hadd : (smoothPart k N).factorization p + (roughPart k N).factorization p =
            N.factorization p := by
          have h := congrArg (fun x => x.factorization p) (smoothPart_mul_roughPart k hN)
          rw [Nat.factorization_mul (smoothPart_pos k N).ne' (roughPart_pos k N).ne'] at h
          simpa using h
        by_cases hpk : k < p
        · simp only [hpk, ↓reduceIte]
          have hs0 : (smoothPart k N).factorization p = 0 := by
            apply Nat.factorization_eq_zero_of_not_dvd; intro hdvd
            unfold smoothPart at hdvd
            obtain ⟨q, hq, hpq⟩ := (hp.prime.dvd_finsetProd_iff _).mp hdvd
            have hq_f := Finset.mem_filter.mp hq
            have hpeq := (Nat.prime_dvd_prime_iff_eq hp (Nat.prime_of_mem_primeFactors hq_f.1)).mp
              (hp.dvd_of_dvd_pow hpq)
            omega
          omega
        · simp only [hpk, ↓reduceIte]
          apply Nat.factorization_eq_zero_of_not_dvd; intro hdvd
          unfold roughPart at hdvd
          obtain ⟨q, hq, hpq⟩ := (hp.prime.dvd_finsetProd_iff _).mp hdvd
          have hq_f := Finset.mem_filter.mp hq
          have hpeq := (Nat.prime_dvd_prime_iff_eq hp (Nat.prime_of_mem_primeFactors hq_f.1)).mp
            (hp.dvd_of_dvd_pow hpq)
          omega
      · simp [Nat.factorization_eq_zero_of_not_prime _ hp]
    rw [Nat.factorization_prod (fun j _ => (roughPart_pos k _).ne'), Finsupp.finsetSum_apply]
    simp_rw [hrf _ (Nat.gcd_pos_of_pos_left _ (by omega : 0 < a + i.1 + 1))]
    rw [hrf _ (by omega : 0 < a + i.1 + 1)]
    by_cases hpk : k < p
    · simp only [hpk, ↓reduceIte]
      by_cases hp : p.Prime
      · by_cases hpa : (a + i.1 + 1).factorization p = 0
        · rw [hpa]
          refine Finset.sum_eq_zero fun j _ => ?_
          rw [Nat.factorization_gcd (by omega) (by omega), Finsupp.inf_apply, hpa, Nat.zero_min]
        · -- `p > k` divides `a + i + 1`, hence `p ^ e ∣ blockLcm a k = blockLcm b k`, hence divides a UNIQUE `b + j₀ + 1`!
          have hmem_a : a + i.1 + 1 ∈ Finset.Icc (a + 1) (a + k) := Finset.mem_Icc.mpr ⟨by omega, by omega⟩
          have hdvd_a : p ^ ((a + i.1 + 1).factorization p) ∣ blockLcm a k :=
            dvd_trans (Nat.ordProj_dvd _ _) (Finset.dvd_lcm hmem_a)
          rw [hab] at hdvd_a
          obtain ⟨y₀, hy₀_mem, hy₀_eq, _⟩ := exists_max_factorization_blockLcm (n := b) hk hp
          have hy₀_b := Finset.mem_Icc.mp hy₀_mem
          set j₀ : Fin k := ⟨y₀ - (b + 1), by omega⟩
          have hj₀_val : b + j₀.1 + 1 = y₀ := by dsimp only [j₀]; omega
          have hle_j₀ : (a + i.1 + 1).factorization p ≤ (b + j₀.1 + 1).factorization p := by
            rw [hj₀_val, ← hy₀_eq]
            exact (hp.pow_dvd_iff_le_factorization (blockLcm_pos b k).ne').mp hdvd_a
          rw [Finset.sum_eq_single j₀]
          · rw [Nat.factorization_gcd (by omega) (by omega), Finsupp.inf_apply]
            exact Nat.min_eq_left hle_j₀
          · intro j _ hne
            have hdiv_zero : (b + j.1 + 1).factorization p = 0 := by
              apply Nat.factorization_eq_zero_of_not_dvd; intro hpj
              have hpj₀ : p ∣ b + j₀.1 + 1 :=
                (hp.dvd_iff_one_le_factorization (by omega)).mpr (by omega)
              have hj_ne : j.1 ≠ j₀.1 := fun h => hne (Fin.ext h)
              rcases lt_or_gt_of_ne hj_ne with hlt | hgt
              · have hsub := Nat.dvd_sub hpj₀ hpj
                have hle := Nat.le_of_dvd (by omega) hsub
                omega
              · have hsub := Nat.dvd_sub hpj hpj₀
                have hle := Nat.le_of_dvd (by omega) hsub
                omega
            rw [Nat.factorization_gcd (by omega) (by omega), Finsupp.inf_apply, hdiv_zero, Nat.min_zero]
          · intro hnm; exact absurd (Finset.mem_univ j₀) hnm
      · simp [Nat.factorization_eq_zero_of_not_prime _ hp]
    · simp [hpk]
  have hrow : ∀ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j = roughPart k (n + i.1 + 1) :=
    hrow_gen n m heq
  have hcol : ∀ j : Fin k, ∏ i : Fin k, roughInterMat n m k i j = roughPart k (m + j.1 + 1) := by
    intro j
    have h1 := hrow_gen m n heq.symm j
    refine Eq.trans ?_ h1
    refine Finset.prod_congr rfl fun i _ => ?_
    unfold roughInterMat blockInterMat
    rw [Nat.gcd_comm]
  -- 3. Diagonal pairwise coprimality & divisibility
  have hdiag : ∀ s : Fin (2 * k - 1),
      (∏ p ∈ (Finset.univ : Finset (Fin k × Fin k)).filter
        (fun p => p.2.1 + (k - 1) = p.1.1 + s.1), roughInterMat n m k p.1 p.2) ∣
      roughPart k ((d - k) + 1 + s.1) := by
    intro s
    refine finset_prod_dvd_of_nat_coprime ?_ ?_
    · intro p hp q hq hpq
      have hpf := (Finset.mem_filter.mp hp).2
      have hqf := (Finset.mem_filter.mp hq).2
      have hi_ne : p.1 ≠ q.1 := by
        intro heq_i
        apply hpq
        ext
        · exact congrArg Fin.val heq_i
        · have : p.1.1 = q.1.1 := congrArg Fin.val heq_i
          omega
      have hcop_row := roughPart_coprime_of_sub_lt (k := k) (a := n + p.1.1 + 1) (b := n + q.1.1 + 1)
        (by omega) (by omega) (fun h => hi_ne (Fin.ext (by omega))) ⟨by omega, by omega⟩
      have hd1 : roughInterMat n m k p.1 p.2 ∣ roughPart k (n + p.1.1 + 1) :=
        roughPart_dvd_roughPart (Nat.gcd_pos_of_pos_left _ (by omega)) (by omega) (Nat.gcd_dvd_left _ _)
      have hd2 : roughInterMat n m k q.1 q.2 ∣ roughPart k (n + q.1.1 + 1) :=
        roughPart_dvd_roughPart (Nat.gcd_pos_of_pos_left _ (by omega)) (by omega) (Nat.gcd_dvd_left _ _)
      exact hcop_row.coprime_dvd_left hd1 |>.coprime_dvd_right hd2
    · intro p hp
      have hpf := (Finset.mem_filter.mp hp).2
      have hdiff_eq : (m + p.2.1 + 1) - (n + p.1.1 + 1) = (d - k) + 1 + s.1 := by omega
      have h1 := (htoep p.1 p.2).2
      rwa [hdiff_eq] at h1
  -- 4. Global rough product equality & divisibility
  have hblock_eq : roughPart k (blockProd n k) =
      ∏ i : Fin k, roughPart k (n + i.1 + 1) := by
    rw [blockProd_eq_range, roughPart_finset_prod _ k _ (fun i _ => by omega),
      ← Fin.prod_univ_eq_prod_range (fun i => roughPart k (n + 1 + i)) k]
    refine Finset.prod_congr rfl fun i _ => by ring_nf
  have hglob_eq : roughPart k (blockProd n k) =
      ∏ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j := by
    rw [hblock_eq]
    refine Finset.prod_congr rfl fun i _ => (hrow i).symm
  have hdiff_prod : roughPart k (blockProd (d - k) (2 * k - 1)) =
      ∏ s : Fin (2 * k - 1), roughPart k ((d - k) + 1 + s.1) := by
    rw [blockProd_eq_range, roughPart_finset_prod _ k _ (fun s _ => by omega),
      ← Fin.prod_univ_eq_prod_range (fun s => roughPart k ((d - k) + 1 + s)) (2 * k - 1)]
  have hpart_exact : ∏ i : Fin k, ∏ j : Fin k, roughInterMat n m k i j =
      ∏ s : Fin (2 * k - 1),
        ∏ p ∈ (Finset.univ : Finset (Fin k × Fin k)).filter
          (fun p => p.2.1 + (k - 1) = p.1.1 + s.1), roughInterMat n m k p.1 p.2 := by
    let g : Fin k × Fin k → Fin (2 * k - 1) := fun p => ⟨p.2.1 + (k - 1) - p.1.1, by omega⟩
    have hfib := Finset.prod_fiberwise_of_maps_to (s := (Finset.univ : Finset (Fin k × Fin k)))
      (t := (Finset.univ : Finset (Fin (2 * k - 1)))) (g := g)
      (f := fun p => roughInterMat n m k p.1 p.2) (fun _ _ => Finset.mem_univ _)
    rw [← Fintype.prod_prod_type', ← hfib]
    refine Finset.prod_congr rfl fun s _ => Finset.prod_congr ?_ fun _ _ => rfl
    ext p
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fin.ext_iff, g]
    omega
  have hglob_dvd : roughPart k (blockProd n k) ∣ roughPart k (blockProd (d - k) (2 * k - 1)) := by
    rw [hglob_eq, hpart_exact, hdiff_prod]
    exact Finset.prod_dvd_prod_of_dvd _ _ fun s _ => hdiag s
  exact ⟨htoep, hrow, hcol, hdiag, hglob_eq, hglob_dvd⟩

/-- **Theorem 17.12 (100% Pure-Mathlib Unconditional Core ATG — Block-Intersection Matrix
Simultaneous Adelic Comparison & Tensor-Power Amplification for Erdős #677)**:
For **EVERY `k ≥ 1`**, **EVERY** disjoint collision `blockLcm n k = blockLcm m k` (`n + k ≤ m`,
`d := m - n`), setting the row rough-factor vector `rowRough i := roughPart k (n + i.1 + 1)` and
its diagonal matrix `M_row := Matrix.diagonal (fun i : Fin k => (rowRough i : ℝ))`:
For **EVERY** finite set `S` of primes, **EVERY** scale `λ > 0`, and **EVERY** tensor power
`r ≥ 1`:
1. `∏ i : Fin k, rowRough i = roughPart k (blockProd n k)` and
   `(∏ i : Fin k, rowRough i : ℝ) = |M_row.det|`,
2. Exact `r`-fold tensor-power additivity & Frobenius/determinant laws via
   `Path15.atg_tensor_power_adelic_amplification`:
   `∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p λ = (r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p λ`,
   `frobeniusNorm (tensorPowMat M_row r) = (frobeniusNorm M_row) ^ r`,
3. **Sharp Difference-Block Adelic Comparison Bound:**
   `(r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p λ ≤ (r : ℝ) * (λ / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ)`
   `< (r : ℝ) * λ * ((2 * k - 1 : ℝ) / (k : ℝ)) * Real.log (d : ℝ)`, AND
   `∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p λ ≤ (r : ℝ) * λ * Real.log (frobeniusNorm M_row)`! -/
theorem erdos677_blockIntersection_atg_adelic_transfer {n m k : ℕ} (hk : 1 ≤ k)
    (hdisj : n + k ≤ m) (heq : blockLcm n k = blockLcm m k)
    (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) {lam : ℝ} (hlam : 0 < lam)
    {r : ℕ} (hr : 1 ≤ r) :
    let d := m - n;
    let rowRough : Fin k → ℕ := fun i => roughPart k (n + i.1 + 1);
    let M_row : Matrix (Fin k) (Fin k) ℝ := Matrix.diagonal (fun i => (rowRough i : ℝ));
    (∏ i : Fin k, rowRough i) = roughPart k (blockProd n k) ∧
    ((∏ i : Fin k, rowRough i : ℕ) : ℝ) = |M_row.det| ∧
    (∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam =
      (r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p lam) ∧
    frobeniusNorm (tensorPowMat M_row r) = (frobeniusNorm M_row) ^ r ∧
    (r : ℝ) * (∑ p ∈ S, matrixLocalLoss rowRough p lam) ≤
      (r : ℝ) * (lam / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) ∧
    (r : ℝ) * (∑ p ∈ S, matrixLocalLoss rowRough p lam) <
      (r : ℝ) * lam * ((2 * k - 1 : ℝ) / (k : ℝ)) * Real.log (d : ℝ) ∧
    ∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam ≤
      (r : ℝ) * lam * Real.log (frobeniusNorm M_row) := by
  set d := m - n
  let rowRough : Fin k → ℕ := fun i => roughPart k (n + i.1 + 1)
  let M_row : Matrix (Fin k) (Fin k) ℝ := Matrix.diagonal (fun i => (rowRough i : ℝ))
  have hd_pos_fn : ∀ i : Fin k, 0 < rowRough i := fun i => roughPart_pos k _
  have hprod_eq : (∏ i : Fin k, rowRough i) = roughPart k (blockProd n k) := by
    rw [blockProd_eq_range, roughPart_finset_prod _ k _ (fun i _ => by omega),
      ← Fin.prod_univ_eq_prod_range (fun i => roughPart k (n + 1 + i)) k]
    refine Finset.prod_congr rfl fun i _ => by dsimp only [rowRough]; ring_nf
  have hdet_eq : ((∏ i : Fin k, rowRough i : ℕ) : ℝ) = |M_row.det| := by
    rw [Matrix.det_diagonal, Nat.cast_prod, abs_of_nonneg (Finset.prod_nonneg fun i _ => by positivity)]
  have hamp := Path15.atg_tensor_power_adelic_amplification hk rowRough hd_pos_fn M_row
    hdet_eq.le S hS hlam hr
  have hsum_add : ∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam =
      (r : ℝ) * ∑ p ∈ S, matrixLocalLoss rowRough p lam := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun p hp => hamp.1 p (hS p hp)
  have hcomp := Path13.atg_simultaneous_matrix_adelic_comparison hk rowRough hd_pos_fn S hS hlam
  have hglob_dvd := (erdos677_blockIntersection_diagonal_rough_dvd hk hdisj heq).2.2.2.2.2
  have hrough_le : (∏ i : Fin k, rowRough i) ≤ roughPart k (blockProd (d - k) (2 * k - 1)) := by
    rw [hprod_eq]
    exact Nat.le_of_dvd (roughPart_pos k _) hglob_dvd
  have hlog_le : Real.log ((∏ i : Fin k, rowRough i : ℕ) : ℝ) ≤
      Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) :=
    Real.log_le_log (Nat.cast_pos.mpr (Finset.prod_pos fun i _ => hd_pos_fn i))
      (by exact_mod_cast hrough_le)
  have hsym := erdos677_exact_symmetric_difference_block_bound hk hdisj heq
  have hrough_lt_d : roughPart k (blockProd (d - k) (2 * k - 1)) < d ^ (2 * k - 1) := by
    have h1 : roughPart k (blockProd (d - k) (2 * k - 1)) ≤ blockProd (d - k) (2 * k - 1) :=
      Nat.le_of_dvd (blockProd_pos _ _) (roughPart_dvd_self_loc k (blockProd_pos _ _))
    exact lt_of_le_of_lt (le_trans h1 hsym.2.1.le) hsym.2.2.1
  have hlog_lt_d : Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) <
      (2 * k - 1 : ℝ) * Real.log (d : ℝ) := by
    have hcast : (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) < (d : ℝ) ^ (2 * k - 1) := by
      exact_mod_cast hrough_lt_d
    have h1 := Real.log_lt_log (Nat.cast_pos.mpr (roughPart_pos k _)) hcast
    rw [Real.log_pow] at h1
    have hsub_cast : ((2 * k - 1 : ℕ) : ℝ) = (2 * (k : ℝ) - 1) := by
      rw [Nat.cast_sub (by omega : 1 ≤ 2 * k)]; push_cast; ring
    rwa [hsub_cast] at h1
  have hr_pos : (0 : ℝ) < (r : ℝ) := Nat.cast_pos.mpr (by omega)
  have hk_pos : (0 : ℝ) < (k : ℝ) := Nat.cast_pos.mpr (by omega)
  have hbd1 : (r : ℝ) * (∑ p ∈ S, matrixLocalLoss rowRough p lam) ≤
      (r : ℝ) * (lam / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) := by
    have h1 : ∑ p ∈ S, matrixLocalLoss rowRough p lam ≤
        (lam / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) :=
      le_trans hcomp (mul_le_mul_of_nonneg_left hlog_le (by positivity))
    calc
      (r : ℝ) * (∑ p ∈ S, matrixLocalLoss rowRough p lam)
          ≤ (r : ℝ) * ((lam / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ)) :=
            mul_le_mul_of_nonneg_left h1 hr_pos.le
      _ = (r : ℝ) * (lam / (k : ℝ)) * Real.log (roughPart k (blockProd (d - k) (2 * k - 1)) : ℝ) := by
            ring
  have hbd2 : (r : ℝ) * (∑ p ∈ S, matrixLocalLoss rowRough p lam) <
      (r : ℝ) * lam * ((2 * k - 1 : ℝ) / (k : ℝ)) * Real.log (d : ℝ) := by
    have hmul := mul_lt_mul_of_pos_left hlog_lt_d (by positivity : (0 : ℝ) < (r : ℝ) * (lam / (k : ℝ)))
    have hrhs_eq : (r : ℝ) * (lam / (k : ℝ)) * ((2 * (k : ℝ) - 1) * Real.log (d : ℝ)) =
        (r : ℝ) * lam * ((2 * k - 1 : ℝ) / (k : ℝ)) * Real.log (d : ℝ) := by ring
    exact lt_of_le_of_lt hbd1 (by rwa [hrhs_eq] at hmul)
  have hbd3 : ∑ p ∈ S, matrixLocalLoss (tensorPowVec rowRough r) p lam ≤
      (r : ℝ) * lam * Real.log (frobeniusNorm M_row) := by
    rw [hsum_add]
    simpa [mul_assoc] using hamp.2.2.2.2
  exact ⟨hprod_eq, hdet_eq, hsum_add, hamp.2.1, hbd1, hbd2, hbd3⟩

end PillarIV_ATGBlockIntersectionMatrix

end ATGBreakthroughs.Path17

