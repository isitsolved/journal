import Mathlib

/-!
# Erdős Problem 687: `Y(x) ≪ x² / ((log x)² (log log x)²)`, conditional on OpenAI's bound

`Y x` is the largest `y` such that `[1, y]` can be covered by one residue class `a_p mod p`
for each prime `p ≤ x`.

* `IsCoveredByResidues` and `Y` are copied verbatim from Formal Conjectures
  (`FormalConjectures/GreensOpenProblems/46.lean`, `Green46.IsCoveredByResidues`, and
  `FormalConjectures/ErdosProblems/687.lean`, `Erdos687.Y`).
* `IsJacobsthalBound` and `JacobsthalIteratedLog` are copied verbatim from openai/math
  (`lean/ComparatorChallenges/JacobsthalImproved.lean`). OpenAI's theorem
  `OAI.Erdos970.erdos_970_iterated_log : JacobsthalIteratedLog` proves the hypothesis.

Main result: `Y_isBigO`. It improves the bound `Y x ≪ (x+1)² / (log log 3(x+1))²` recorded in
Formal Conjectures (`Green46.green_46.improve_upper.answer`) by a factor `(log x)²`, by applying
OpenAI's bound with `k ≈ π(x)` instead of `k ≈ x`, together with Chebyshev's bound
`π(x) ≪ x / log x` (`Chebyshev.pi_le_log4_mul_div` in Mathlib).
-/

open Filter Asymptotics

namespace Erdos687Loglog

/-- Verbatim copy of `Green46.IsCoveredByResidues` (Formal Conjectures). -/
def IsCoveredByResidues (x y : ℕ) : Prop :=
  ∃ a : ℕ → ℕ, ∀ m ∈ Finset.Icc 1 y, ∃ p ≤ x, p.Prime ∧ m ≡ a p [MOD p]

/-- Verbatim copy of `Erdos687.Y` (Formal Conjectures). -/
noncomputable def Y (x : ℕ) : ℕ :=
  sSup {y : ℕ | IsCoveredByResidues x y}

/-- Verbatim copy of OpenAI's `IsJacobsthalBound`. -/
def IsJacobsthalBound (k m : ℕ) : Prop :=
  ∀ n : ℕ, 0 < n → n.primeFactors.card ≤ k →
    ∀ a : ℤ, ∃ i : ℕ, i < m ∧ (a + i).natAbs.Coprime n

/-- Verbatim copy of OpenAI's `JacobsthalIteratedLog` (proved as `erdos_970_iterated_log`). -/
def JacobsthalIteratedLog : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∀ k : ℕ, 0 < k →
    ∃ m : ℕ, IsJacobsthalBound k m ∧
      (m : ℝ) ≤ C * (k : ℝ) ^ 2 / (Real.log (Real.log (3 * (k : ℝ)))) ^ 2

theorem IsJacobsthalBound.mono {k k' m : ℕ} (h : IsJacobsthalBound k m) (hk : k' ≤ k) :
    IsJacobsthalBound k' m :=
  fun n hn hc a ↦ h n hn (hc.trans hk) a

/-- Chinese remainder step: a covering of `[1, y]` by classes modulo the primes `≤ x` gives `y`
consecutive integers none of which is coprime to the primorial of `x`, which has `π(x)` prime
factors. Hence `y < m` whenever `IsJacobsthalBound k m` with `π(x) ≤ k`. -/
theorem lt_of_isCoveredByResidues {x y k m : ℕ} (hk : Nat.primeCounting x ≤ k)
    (hJ : IsJacobsthalBound k m) (hc : IsCoveredByResidues x y) : y < m := by
  obtain ⟨a, ha⟩ := hc
  by_contra! hym
  have hs : ∀ p ∈ Nat.primesLE x, (fun p : ℕ ↦ p) p ≠ 0 :=
    fun p hp ↦ (Nat.mem_primesLE.1 hp).2.ne_zero
  have pp : Set.Pairwise (Nat.primesLE x : Set ℕ) (Function.onFun Nat.Coprime fun p : ℕ ↦ p) :=
    fun p hp q hq hpq ↦
      (Nat.coprime_primes (Nat.mem_primesLE.1 hp).2 (Nat.mem_primesLE.1 hq).2).2 hpq
  let N := Nat.chineseRemainderOfFinset (fun p ↦ a p) (fun p ↦ p) (Nat.primesLE x) hs pp
  have hcard : (primorial x).primeFactors.card ≤ k := by
    rw [primeFactors_primorial, Nat.primesLE_card_eq_primeCounting]
    exact hk
  obtain ⟨i, him, hcop⟩ := hJ (primorial x) (primorial_pos x) hcard (1 - ((N : ℕ) : ℤ))
  obtain ⟨p, hpx, hp, hpi⟩ := ha (i + 1) (Finset.mem_Icc.2 ⟨by omega, by omega⟩)
  have hpt : p ∈ Nat.primesLE x := Nat.mem_primesLE.2 ⟨hpx, hp⟩
  have hNp : (N : ℕ) ≡ a p [MOD p] := N.2 p hpt
  have h1 : i + 1 ≡ (N : ℕ) [MOD p] := hpi.trans hNp.symm
  have h2 : (p : ℤ) ∣ (1 - ((N : ℕ) : ℤ) + (i : ℤ)) := by
    have h := Nat.modEq_iff_dvd.1 h1
    have e : (1 - ((N : ℕ) : ℤ) + (i : ℤ)) = -(((N : ℕ) : ℤ) - ((i + 1 : ℕ) : ℤ)) := by
      push_cast
      ring
    rw [e]
    exact (dvd_neg).2 h
  have h3 : p ∣ (1 - ((N : ℕ) : ℤ) + (i : ℤ)).natAbs := by
    have := Int.natAbs_dvd_natAbs.2 h2
    simpa using this
  have h4 : p ∣ primorial x :=
    Nat.dvd_of_mem_primeFactors (by rw [primeFactors_primorial]; exact hpt)
  exact (Nat.Prime.not_coprime_iff_dvd.2 ⟨p, hp, h3, h4⟩) hcop

/-- `Y x ≤ m` whenever `IsJacobsthalBound k m` with `π(x) ≤ k`. -/
theorem Y_le {x k m : ℕ} (hk : Nat.primeCounting x ≤ k) (hJ : IsJacobsthalBound k m) :
    Y x ≤ m := by
  unfold Y
  apply csSup_le
  · refine ⟨0, fun _ ↦ 0, fun n hn ↦ ?_⟩
    simp only [Finset.mem_Icc] at hn
    omega
  · intro y hy
    exact (lt_of_isCoveredByResidues hk hJ hy).le

/-- Chebyshev, in the form used below: `π(x) + ⌊√x⌋ ≤ A x / log x` for `x ≥ 2`,
with `A = 2 log 4 + 4`. -/
theorem pi_add_sqrt_le {x : ℕ} (hx : 2 ≤ x) :
    ((Nat.primeCounting x + Nat.sqrt x : ℕ) : ℝ) ≤
      (2 * Real.log 4 + 4) * (x : ℝ) / Real.log x := by
  have hx1 : (1 : ℝ) < x := by exact_mod_cast hx
  have hx0 : (0 : ℝ) ≤ x := by positivity
  have hlog : 0 < Real.log x := Real.log_pos hx1
  have hcheb := Chebyshev.pi_le_log4_mul_div hx1
  rw [Nat.floor_natCast, Real.log_sqrt hx0] at hcheb
  have hsq : (Nat.sqrt x : ℝ) ≤ √(x : ℝ) := Real.nat_sqrt_le_real_sqrt
  -- `log x < 2 √x`, hence `√x ≤ 2 x / log x`
  have hsqrt_pos : 0 < √(x : ℝ) := Real.sqrt_pos.2 (by linarith)
  have hlogsqrt : Real.log x ≤ 2 * √(x : ℝ) := by
    have h := Real.log_le_sub_one_of_pos hsqrt_pos
    rw [Real.log_sqrt hx0] at h
    linarith
  have hsx : √(x : ℝ) * √(x : ℝ) = x := Real.mul_self_sqrt hx0
  have hsqrt_le : √(x : ℝ) ≤ 2 * (x : ℝ) / Real.log x := by
    rw [le_div_iff₀ hlog]
    nlinarith
  have e1 : Real.log 4 * (x : ℝ) / (Real.log x / 2) = 2 * Real.log 4 * (x : ℝ) / Real.log x := by
    field_simp
  push_cast
  calc (Nat.primeCounting x : ℝ) + (Nat.sqrt x : ℝ)
      ≤ (2 * Real.log 4 * (x : ℝ) / Real.log x + √(x : ℝ)) + √(x : ℝ) := by
        rw [← e1]; linarith
    _ ≤ 2 * Real.log 4 * (x : ℝ) / Real.log x + 2 * (x : ℝ) / Real.log x
          + 2 * (x : ℝ) / Real.log x := by linarith
    _ = (2 * Real.log 4 + 4) * (x : ℝ) / Real.log x := by ring

theorem exp_four_lt : Real.exp 4 < 100 := by
  have h1 : Real.exp 1 < 3 := by
    have := Real.exp_one_lt_d9
    linarith
  have h4 : Real.exp 4 = Real.exp 1 ^ 4 := by
    rw [← Real.exp_nat_mul]; norm_num
  rw [h4]
  have h0 : 0 ≤ Real.exp 1 := (Real.exp_pos 1).le
  have : Real.exp 1 ^ 4 < 3 ^ 4 := by gcongr
  linarith

theorem four_le_log {x : ℝ} (hx : 100 ≤ x) : 4 ≤ Real.log x := by
  rw [Real.le_log_iff_exp_le (by linarith)]
  linarith [exp_four_lt]

/-- For `x ≥ 100`: `log log x ≥ 2 log 2`, so `log (log x / 2) ≥ (log log x) / 2`. -/
theorem half_loglog_le {x : ℝ} (hx : 100 ≤ x) :
    Real.log (Real.log x) / 2 ≤ Real.log (Real.log x / 2) := by
  have hlogx : 4 ≤ Real.log x := four_le_log hx
  have hl0 : 0 < Real.log x := by linarith
  have hll : Real.log 4 ≤ Real.log (Real.log x) :=
    Real.log_le_log (by norm_num) hlogx
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  rw [Real.log_div hl0.ne' (by norm_num)]
  linarith

/-- **Main theorem.** Assuming OpenAI's bound `h(k) ≪ k² / (log log 3k)²`
(`JacobsthalIteratedLog`, proved in openai/math as `erdos_970_iterated_log`),
`Y(x) ≪ x² / ((log x)² (log log x)²)`. -/
theorem Y_isBigO (hJ : JacobsthalIteratedLog) :
    (fun x : ℕ ↦ (Y x : ℝ)) =O[atTop]
      (fun x : ℕ ↦ (x : ℝ) ^ 2 / (Real.log x ^ 2 * Real.log (Real.log x) ^ 2)) := by
  obtain ⟨C, hC, hJC⟩ := hJ
  set A : ℝ := 2 * Real.log 4 + 4 with hA
  have hA0 : 0 < A := by
    have : 0 < Real.log 4 := Real.log_pos (by norm_num)
    rw [hA]; linarith
  refine IsBigO.of_bound (4 * C * A ^ 2) ?_
  rw [eventually_atTop]
  refine ⟨100, fun x hx ↦ ?_⟩
  have hx100 : (100 : ℝ) ≤ x := by exact_mod_cast hx
  have hx1 : (1 : ℝ) < x := by linarith
  have hx0 : (0 : ℝ) ≤ x := by linarith
  have hlog : 4 ≤ Real.log x := four_le_log hx100
  have hlog0 : 0 < Real.log x := by linarith
  have hll0 : 0 < Real.log (Real.log x) := Real.log_pos (by linarith)
  -- `K = π(x) + ⌊√x⌋`
  set K : ℕ := Nat.primeCounting x + Nat.sqrt x with hK
  have hsqrt1 : 1 ≤ Nat.sqrt x := Nat.le_sqrt.2 (by omega)
  have hK0 : 0 < K := by omega
  obtain ⟨m, hm, hmle⟩ := hJC K hK0
  have hYm : (Y x : ℝ) ≤ m := by
    exact_mod_cast Y_le (by omega : Nat.primeCounting x ≤ K) hm
  -- upper bound on `K`
  have hKle : (K : ℝ) ≤ A * (x : ℝ) / Real.log x := by
    have := pi_add_sqrt_le (x := x) (by omega)
    simpa [hK, hA] using this
  -- lower bound on `log log (3K)`
  have h3K : √(x : ℝ) ≤ 3 * (K : ℝ) := by
    have h1 : √(x : ℝ) ≤ (Nat.sqrt x : ℝ) + 1 := Real.real_sqrt_le_nat_sqrt_succ
    have h2 : (1 : ℝ) ≤ Nat.sqrt x := by exact_mod_cast hsqrt1
    have h3 : (Nat.sqrt x : ℝ) ≤ K := by
      rw [hK]; push_cast; linarith [(Nat.cast_nonneg (Nat.primeCounting x) : (0 : ℝ) ≤ _)]
    linarith
  have hsqrt_pos : 0 < √(x : ℝ) := Real.sqrt_pos.2 (by linarith)
  have hlog3K : Real.log x / 2 ≤ Real.log (3 * (K : ℝ)) := by
    rw [← Real.log_sqrt hx0]
    exact Real.log_le_log hsqrt_pos h3K
  have hloglog : Real.log (Real.log x) / 2 ≤ Real.log (Real.log (3 * (K : ℝ))) :=
    (half_loglog_le hx100).trans (Real.log_le_log (by linarith) hlog3K)
  have hL0 : 0 < Real.log (Real.log x) / 2 := by linarith
  -- assemble
  have hnormY : ‖(Y x : ℝ)‖ = (Y x : ℝ) := Real.norm_of_nonneg (by positivity)
  have hnormg : ‖(x : ℝ) ^ 2 / (Real.log x ^ 2 * Real.log (Real.log x) ^ 2)‖ =
      (x : ℝ) ^ 2 / (Real.log x ^ 2 * Real.log (Real.log x) ^ 2) :=
    Real.norm_of_nonneg (by positivity)
  rw [hnormY, hnormg]
  calc (Y x : ℝ) ≤ m := hYm
    _ ≤ C * (K : ℝ) ^ 2 / (Real.log (Real.log (3 * (K : ℝ)))) ^ 2 := hmle
    _ ≤ C * (A * (x : ℝ) / Real.log x) ^ 2 / (Real.log (Real.log x) / 2) ^ 2 := by
        gcongr
    _ = 4 * C * A ^ 2 * ((x : ℝ) ^ 2 / (Real.log x ^ 2 * Real.log (Real.log x) ^ 2)) := by
        field_simp
        ring

/-- Consequence: `Y(x) = o(x² / (log x)²)`, conditional on OpenAI's bound. -/
theorem Y_isLittleO (hJ : JacobsthalIteratedLog) :
    (fun x : ℕ ↦ (Y x : ℝ)) =o[atTop] (fun x : ℕ ↦ (x : ℝ) ^ 2 / Real.log x ^ 2) := by
  refine (Y_isBigO hJ).trans_isLittleO ?_
  -- `x² / ((log x)² (log log x)²) = (x² / (log x)²) · (log log x)⁻²` and `(log log x)⁻² → 0`
  have hll : Tendsto (fun x : ℕ ↦ Real.log (Real.log x)) atTop atTop :=
    Real.tendsto_log_atTop.comp (Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop)
  have hinv : Tendsto (fun x : ℕ ↦ (Real.log (Real.log x) ^ 2)⁻¹) atTop (nhds 0) := by
    have h2 : Tendsto (fun x : ℕ ↦ Real.log (Real.log x) ^ 2) atTop atTop :=
      (tendsto_pow_atTop (by norm_num : (2 : ℕ) ≠ 0)).comp hll
    exact h2.inv_tendsto_atTop
  have hsmall : (fun x : ℕ ↦ (Real.log (Real.log x) ^ 2)⁻¹) =o[atTop] (fun _ : ℕ ↦ (1 : ℝ)) :=
    (isLittleO_one_iff ℝ).2 hinv
  have h := (isBigO_refl (fun x : ℕ ↦ (x : ℝ) ^ 2 / Real.log x ^ 2) atTop).mul_isLittleO hsmall
  refine (h.congr' ?_ ?_)
  · filter_upwards with x
    ring
  · filter_upwards with x
    ring

end Erdos687Loglog

#print axioms Erdos687Loglog.Y_isBigO
#print axioms Erdos687Loglog.Y_isLittleO
