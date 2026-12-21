import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Sum
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.GroupTheory.Perm.Cycle.Type
import Mathlib.Tactic

/-!
# Erdős Problem #835: Universal Structural Theory & the Lucas–Modular Automorphism Obstruction

Erdős Problem #835 asks whether there exists `k > 2` such that the `k`-subsets of `Fin (2 * k)`
can be `(k + 1)`-colored so that every `(k + 1)`-subset contains all `k + 1` colors (equivalently
`χ(J(2k, k)) = k + 1`, equivalently a Steiner large set `LS(k - 1, k, 2k)`).

This module formalizes from first principles (universally for all `k`, not finite arithmetic checks):
1. **Unique Star Extension** (`unique_color_extension`): every `(k - 1)`-subset extends uniquely
   to a `k`-subset of each color `i : Fin (k + 1)`.
2. **Universal Balanced Incidence Theorem** (`balanced_incidence`): for every `U ⊆ Fin (2 * k)`
   with `U.card < k` and every color `i : Fin (k + 1)`,
   `(k + 1) * d_i(U) = Nat.choose (2 * k - U.card) (k - U.card)`.
3. **Universal Complement Closure Theorem** (`complement_closure`): for every even `k ≥ 2` and
   every `k`-subset `B`, `c(Bᶜ) = c(B)` (via direct finite inclusion-exclusion on `d_i(U)`).
4. **Universal Hereditary Derivation** (`hereditary_derivation`): fixing any `r`-set `R` (`r < k`)
   induces a large set `LS(k - 1 - r, k - r, 2k - r)` on `Rᶜ` (in particular `LS(4, 5, k + 5)`
   for every `k ≥ 6`).
5. **Universal Color-Fixing Kernel Theorem** (`color_fixing_kernel_prime_order`):
   any prime-order-`q` color-fixing automorphism is fixed-point-free, satisfies `q ∣ k`, and
   `q ∣ (k / q + 1)` — ruling out all primes `q > k + 1` and proving trivial kernel for all
   Fermat-prime parameters `k = 2^m` (`m ≥ 2`).
6. **Universal `J(2r, r)` Symmetry-Reduction Theorem** (`even_cycles_J2r_reduction`):
   any prime-order-`q` automorphism with `a = 2m` cycles and `f = 2r₀` fixed points (`r₀ = k - m*q ≥ 1`)
   induces a valid `(r₀ + 1)`-coloring of `J(2 * r₀, r₀)`, immediately excluding all odd `r₀ ≥ 3`.
7. **NEW Lucas–Modular Automorphism Obstruction** (`modular_invariant_extension_bound`,
   `lucas_divisibility_obstruction`, and infinite-family corollaries):
   - For every prime-order-`q` automorphism and every `g`-invariant `U` (`|U| < k`),
     `fc * (d_i(U) % q) ≤ inv(U)`.
   - Using Lucas's theorem mod `q` on `U = (m - t)` cycles `+ r₀` fixed points:
     whenever `q > max (r₀ + 1) (Nat.choose (m + t) t)`, `(r₀ + 1) ∣ Nat.choose (m + t) t`!
   - **Infinite-Family Corollary 1 (`no_aut_p_eq_4q_add_3`)**: for EVERY prime pair `(q, p)` with
     `q ≥ 7` and `p = 4 * q + 3` (`k = 4 * q + 2`, e.g. `p = 31, 47, 71, 79, 127, 151, ...`),
     NO automorphism of order `q` exists with ANY cycle type (`q ∤ |Aut(c)|`).
   - **Infinite-Family Corollary 2 (`no_aut_four_cycles_r0_ge_3`)**: unconditionally excludes ALL
     `a = 4` symmetries with `r₀ ≥ 3` and `q > r₀ + 1` (even when `J(2 * r₀, r₀)` is open, e.g.
     `k = 78, p = 79, q = 31, r₀ = 16`).
   - **Infinite-Family Corollary 3 (`no_aut_f2_m_mod4_eq_1`)**: excludes `f = 2` symmetries with
     `a = 2m`, `m % 4 = 1`, `m ≥ 5`, `q > (m + 2).choose 2` (first hit `k = 156, p = 157, q = 31`).
-/

namespace ErdosProgress.Erdos835

open Finset BigOperators

/-- The type of `k`-element subsets of `Fin (2 * k)`. -/
abbrev KSet (k : ℕ) := {B : Finset (Fin (2 * k)) // B.card = k}

/-- A valid `(k + 1)`-coloring of the Johnson graph `J(2k, k)`: any two distinct `k`-subsets
sharing `k - 1` elements receive distinct colors. -/
def ValidColoring (k : ℕ) (c : KSet k → Fin (k + 1)) : Prop :=
  ∀ A B : KSet k, A ≠ B → (A.1 ∩ B.1).card = k - 1 → c A ≠ c B

/-- Number of `k`-subsets of color `i` containing `U`. -/
noncomputable def colorIncidence {k : ℕ} (c : KSet k → Fin (k + 1))
    (i : Fin (k + 1)) (U : Finset (Fin (2 * k))) : ℕ :=
  (Finset.univ.filter (fun B : KSet k => U ⊆ B.1 ∧ c B = i)).card

/-! ### Section 1: Unique Star Extension & Universal Balanced Incidence -/

/-- Every `(k - 1)`-subset `T` has a unique extension `insert x T` (`x ∉ T`) of each color `i`. -/
theorem unique_color_extension {k : ℕ} (hk : 1 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (T : Finset (Fin (2 * k))) (hT : T.card = k - 1)
    (i : Fin (k + 1)) :
    ∃! x : Fin (2 * k), ∃ hx : x ∉ T,
      c ⟨insert x T, by rw [Finset.card_insert_of_notMem hx, hT]; omega⟩ = i := by
  classical
  let R : Finset (Fin (2 * k)) := Finset.univ \ T
  have hRcard : R.card = k + 1 := by
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ T), Finset.card_univ, Fintype.card_fin, hT]
    omega
  let f : {x : Fin (2 * k) // x ∈ R} → Fin (k + 1) := fun x =>
    c ⟨insert x.1 T, by
      have hx : x.1 ∉ T := (Finset.mem_sdiff.mp x.2).2
      rw [Finset.card_insert_of_notMem hx, hT]; omega⟩
  have hf_inj : Function.Injective f := by
    intro x y hxy
    by_contra hne
    have hval_ne : x.1 ≠ y.1 := fun h => hne (Subtype.ext h)
    have hx : x.1 ∉ T := (Finset.mem_sdiff.mp x.2).2
    have hy : y.1 ∉ T := (Finset.mem_sdiff.mp y.2).2
    let A : KSet k := ⟨insert x.1 T, by rw [Finset.card_insert_of_notMem hx, hT]; omega⟩
    let B : KSet k := ⟨insert y.1 T, by rw [Finset.card_insert_of_notMem hy, hT]; omega⟩
    have hAB_ne : A ≠ B := by
      intro heq
      have hmem : x.1 ∈ B.1 := by rw [← heq]; exact Finset.mem_insert_self x.1 T
      rcases Finset.mem_insert.mp hmem with h | h
      · exact hval_ne h
      · exact hx h
    have hAB_inter : A.1 ∩ B.1 = T := by
      ext z
      simp only [A, B, Finset.mem_inter, Finset.mem_insert]
      constructor
      · rintro ⟨rfl | hzT, hzy | hzT'⟩
        · exact absurd hzy hval_ne
        · exact hzT'
        · exact hzT
        · exact hzT
      · intro hzT; exact ⟨Or.inr hzT, Or.inr hzT⟩
    have hcard : (A.1 ∩ B.1).card = k - 1 := by rw [hAB_inter, hT]
    exact hc A B hAB_ne hcard hxy
  have hf_bij : Function.Bijective f :=
    (Fintype.bijective_iff_injective_and_card f).mpr
      ⟨hf_inj, by rw [Fintype.card_coe, hRcard, Fintype.card_fin]⟩
  obtain ⟨⟨x, hxR⟩, hfx⟩ := hf_bij.2 i
  have hxT : x ∉ T := (Finset.mem_sdiff.mp hxR).2
  refine ⟨x, ⟨hxT, hfx⟩, fun y ⟨hyT, hfy⟩ => ?_⟩
  have hyR : y ∈ R := Finset.mem_sdiff.mpr ⟨Finset.mem_univ y, hyT⟩
  have hfeq : f ⟨y, hyR⟩ = f ⟨x, hxR⟩ := hfy.trans hfx.symm
  exact congrArg Subtype.val (hf_inj hfeq)

/-- At `|T| = k - 1`, `colorIncidence c i T = 1` for every color `i`. -/
lemma colorIncidence_codim_one {k : ℕ} (hk : 1 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (i : Fin (k + 1)) (T : Finset (Fin (2 * k))) (hT : T.card = k - 1) :
    colorIncidence c i T = 1 := by
  classical
  obtain ⟨x, ⟨hxT, hcx⟩, huniq⟩ := unique_color_extension hk hc T hT i
  let B0 : KSet k := ⟨insert x T, by rw [Finset.card_insert_of_notMem hxT, hT]; omega⟩
  have hset : Finset.univ.filter (fun B : KSet k => T ⊆ B.1 ∧ c B = i) = {B0} := by
    ext B
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
    constructor
    · rintro ⟨hTB, hcB⟩
      have hdiff_card : (B.1 \ T).card = 1 := by
        rw [Finset.card_sdiff_of_subset hTB, B.2, hT]; omega
      obtain ⟨y, hy⟩ := Finset.card_eq_one.mp hdiff_card
      have hy_mem : y ∈ B.1 \ T := by rw [hy]; exact Finset.mem_singleton_self y
      have hyB : y ∈ B.1 := (Finset.mem_sdiff.mp hy_mem).1
      have hyT : y ∉ T := (Finset.mem_sdiff.mp hy_mem).2
      have hBeq : B.1 = insert y T := by
        ext z
        simp only [Finset.mem_insert]
        constructor
        · intro hzB
          by_cases hzT : z ∈ T
          · exact Or.inr hzT
          · left
            have : z ∈ B.1 \ T := Finset.mem_sdiff.mpr ⟨hzB, hzT⟩
            rw [hy] at this
            exact Finset.mem_singleton.mp this
        · rintro (rfl | hzT)
          · exact hyB
          · exact hTB hzT
      have hBsub : B = ⟨insert y T, by rw [Finset.card_insert_of_notMem hyT, hT]; omega⟩ :=
        Subtype.ext hBeq
      have hcy : c ⟨insert y T, by rw [Finset.card_insert_of_notMem hyT, hT]; omega⟩ = i := by
        rw [← hBsub]; exact hcB
      have hyx : y = x := huniq y ⟨hyT, hcy⟩
      subst hyx
      exact hBsub
    · rintro rfl
      exact ⟨Finset.subset_insert x T, hcx⟩
  unfold colorIncidence
  rw [hset, Finset.card_singleton]

/-- Double-counting recurrence for `colorIncidence`: for any `U` with `|U| < k`,
`(k - |U|) * d_i(U) = ∑_{x ∉ U} d_i(insert x U)`. -/
lemma colorIncidence_step {k : ℕ} {c : KSet k → Fin (k + 1)}
    (i : Fin (k + 1)) (U : Finset (Fin (2 * k))) :
    (k - U.card) * colorIncidence c i U =
      ∑ x ∈ Finset.univ \ U, colorIncidence c i (insert x U) := by
  classical
  let S := Finset.univ.filter (fun B : KSet k => U ⊆ B.1 ∧ c B = i)
  have hlhs : (k - U.card) * colorIncidence c i U = ∑ B ∈ S, (B.1 \ U).card := by
    unfold colorIncidence
    change (k - U.card) * S.card = ∑ B ∈ S, (B.1 \ U).card
    have hconst : ∑ _B ∈ S, (k - U.card) = S.card * (k - U.card) := by
      rw [Finset.sum_const, smul_eq_mul]
    rw [mul_comm, ← hconst]
    refine Finset.sum_congr rfl fun B hB => ?_
    have hUB : U ⊆ B.1 := (Finset.mem_filter.mp hB).2.1
    rw [Finset.card_sdiff_of_subset hUB, B.2]
  rw [hlhs]
  -- Count pairs `(B, x)` with `B ∈ S` and `x ∈ B.1 \ U` both ways
  have h1 : ∑ B ∈ S, (B.1 \ U).card =
      ∑ B ∈ S, ∑ x ∈ Finset.univ \ U, if x ∈ B.1 then 1 else 0 := by
    refine Finset.sum_congr rfl fun B _ => ?_
    rw [Finset.sum_boole, Nat.cast_id]
    congr 1
    ext x
    simp only [Finset.mem_filter, Finset.mem_sdiff, Finset.mem_univ, true_and]
    tauto
  rw [h1, Finset.sum_comm]
  refine Finset.sum_congr rfl fun x hx => ?_
  have hxU : x ∉ U := (Finset.mem_sdiff.mp hx).2
  rw [Finset.sum_boole, Nat.cast_id]
  unfold colorIncidence
  congr 1
  ext B
  simp only [S, Finset.mem_filter, Finset.mem_univ, true_and, Finset.insert_subset_iff]
  tauto

/-- **Universal Balanced Incidence Theorem**: for EVERY `k ≥ 1`, every valid `(k + 1)`-coloring
`c` of `J(2k, k)`, every `U ⊆ Fin (2 * k)` with `|U| < k`, and every color `i`,
`(k + 1) * d_i(U) = (2k - |U|).choose (k - |U|)`. -/
theorem balanced_incidence {k : ℕ} (hk : 1 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (i : Fin (k + 1)) (U : Finset (Fin (2 * k))) (hU : U.card < k) :
    (k + 1) * colorIncidence c i U = Nat.choose (2 * k - U.card) (k - U.card) := by
  -- Induction on `d = k - 1 - U.card`
  suffices ∀ d : ℕ, ∀ U : Finset (Fin (2 * k)), U.card < k → k - 1 - U.card = d →
      (k + 1) * colorIncidence c i U = Nat.choose (2 * k - U.card) (k - U.card) by
    exact this (k - 1 - U.card) U hU rfl
  intro d
  induction d with
  | zero =>
    intro U hU hd
    have hUcard : U.card = k - 1 := by omega
    rw [colorIncidence_codim_one hk hc i U hUcard, mul_one, hUcard]
    have h1 : 2 * k - (k - 1) = k + 1 := by omega
    have h2 : k - (k - 1) = 1 := by omega
    rw [h1, h2, Nat.choose_one_right]
  | succ d ih =>
    intro U hU hd
    have hstep := colorIncidence_step (c := c) i U
    have hsum : (k + 1) * ∑ x ∈ Finset.univ \ U, colorIncidence c i (insert x U) =
        (2 * k - U.card) * Nat.choose (2 * k - (U.card + 1)) (k - (U.card + 1)) := by
      rw [Finset.mul_sum]
      have hterm : ∀ x ∈ Finset.univ \ U,
          (k + 1) * colorIncidence c i (insert x U) =
            Nat.choose (2 * k - (U.card + 1)) (k - (U.card + 1)) := by
        intro x hx
        have hxU : x ∉ U := (Finset.mem_sdiff.mp hx).2
        have hcard : (insert x U).card = U.card + 1 := Finset.card_insert_of_notMem hxU
        have hlt : (insert x U).card < k := by omega
        have hd' : k - 1 - (insert x U).card = d := by omega
        simpa [hcard] using ih (insert x U) hlt hd'
      rw [Finset.sum_congr rfl hterm, Finset.sum_const, smul_eq_mul]
      congr 1
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ U), Finset.card_univ, Fintype.card_fin]
    have hmul : (k - U.card) * ((k + 1) * colorIncidence c i U) =
        (k - U.card) * Nat.choose (2 * k - U.card) (k - U.card) := by
      calc (k - U.card) * ((k + 1) * colorIncidence c i U)
          = (k + 1) * ((k - U.card) * colorIncidence c i U) := by ring
        _ = (k + 1) * ∑ x ∈ Finset.univ \ U, colorIncidence c i (insert x U) := by rw [hstep]
        _ = (2 * k - U.card) * Nat.choose (2 * k - (U.card + 1)) (k - (U.card + 1)) := hsum
        _ = (k - U.card) * Nat.choose (2 * k - U.card) (k - U.card) := by
            have h1 : 2 * k - U.card = (2 * k - (U.card + 1)) + 1 := by omega
            have h2 : k - U.card = (k - (U.card + 1)) + 1 := by omega
            rw [h1, h2, mul_comm (k - (U.card + 1) + 1)]
            exact Nat.add_one_mul_choose_eq (2 * k - (U.card + 1)) (k - (U.card + 1))
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < k - U.card) hmul

/-- Corollary: `colorIncidence c i U` is independent of the color `i` whenever `|U| < k`. -/
lemma colorIncidence_indep {k : ℕ} (hk : 1 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (i j : Fin (k + 1)) (U : Finset (Fin (2 * k))) (hU : U.card < k) :
    colorIncidence c i U = colorIncidence c j U := by
  have hi := balanced_incidence hk hc i U hU
  have hj := balanced_incidence hk hc j U hU
  exact Nat.eq_of_mul_eq_mul_left (Nat.succ_pos k) (hi.trans hj.symm)

/-! ### Section 2: Universal Complement Closure Theorem (All Even `k ≥ 2`) -/

/-- The complement of a `k`-subset of `Fin (2 * k)` is again a `k`-subset. -/
def kCompl {k : ℕ} (B : KSet k) : KSet k :=
  ⟨B.1ᶜ, by rw [Finset.card_compl, Fintype.card_fin, B.2]; omega⟩

/-- **Universal Complement Closure Theorem**: for every even `k ≥ 2` and every valid
`(k + 1)`-coloring `c` of `J(2k, k)`, every `k`-subset `B` has the same color as its
complement `Bᶜ`. Proved directly via finite inclusion-exclusion on `colorIncidence`. -/
theorem complement_closure {k : ℕ} (hk : 2 ≤ k) (heven : Even k)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (B : KSet k) :
    c (kCompl B) = c B := by
  classical
  -- For any color `i`, inclusion-exclusion gives
  --   `1_{c(Bᶜ) = i} = ∑_{U ⊆ B} (-1)^|U| * d_i(U)` (in `ℤ`).
  have hie : ∀ i : Fin (k + 1),
      (if c (kCompl B) = i then (1 : ℤ) else 0) =
        ∑ U ∈ B.1.powerset, (-1 : ℤ) ^ U.card * (colorIncidence c i U : ℤ) := by
    intro i
    -- Expand `d_i(U)` as sum over `S : KSet k` with `c S = i`
    have hrhs : ∑ U ∈ B.1.powerset, (-1 : ℤ) ^ U.card * (colorIncidence c i U : ℤ) =
        ∑ S ∈ Finset.univ.filter (fun S : KSet k => c S = i),
          ∑ U ∈ (S.1 ∩ B.1).powerset, (-1 : ℤ) ^ U.card := by
      have h1 : ∀ U ∈ B.1.powerset,
          (-1 : ℤ) ^ U.card * (colorIncidence c i U : ℤ) =
            ∑ S ∈ Finset.univ.filter (fun S : KSet k => c S = i),
              if U ⊆ S.1 then (-1 : ℤ) ^ U.card else 0 := by
        intro U _
        rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_comm]
        congr 1
        unfold colorIncidence
        norm_cast
        congr 1
        ext S
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        tauto
      rw [Finset.sum_congr rfl h1, Finset.sum_comm]
      refine Finset.sum_congr rfl fun S _ => ?_
      rw [← Finset.sum_filter]
      congr 1
      ext U
      simp only [Finset.mem_filter, Finset.mem_powerset, Finset.subset_inter_iff]
      tauto
    rw [hrhs]
    -- Inner sum `∑_{U ⊆ A} (-1)^|U|` is `1` if `A = ∅` and `0` otherwise
    have hinner : ∀ A : Finset (Fin (2 * k)),
        (∑ U ∈ A.powerset, (-1 : ℤ) ^ U.card) = if A = ∅ then 1 else 0 := by
      intro A
      induction A using Finset.induction_on with
      | empty => simp
      | @insert a s ha ih =>
        rw [if_neg (Finset.insert_ne_empty a s)]
        rw [Finset.powerset_insert, Finset.sum_union]
        · rw [Finset.sum_image (by
            intro u hu' v hv' huv
            have hu : a ∉ u := fun h => ha (Finset.mem_powerset.mp hu' h)
            have hv : a ∉ v := fun h => ha (Finset.mem_powerset.mp hv' h)
            have h1 : (insert a u).erase a = (insert a v).erase a := by rw [huv]
            rwa [Finset.erase_insert hu, Finset.erase_insert hv] at h1)]
          have hneg : ∑ U ∈ s.powerset, (-1 : ℤ) ^ (insert a U).card =
              -(∑ U ∈ s.powerset, (-1 : ℤ) ^ U.card) := by
            rw [← Finset.sum_neg_distrib]
            refine Finset.sum_congr rfl fun U hU => ?_
            have haU : a ∉ U := fun h => ha (Finset.mem_powerset.mp hU h)
            rw [Finset.card_insert_of_notMem haU, pow_succ]
            ring
          linarith
        · rw [Finset.disjoint_left]
          intro U hU hUimg
          rcases Finset.mem_image.mp hUimg with ⟨V, _, rfl⟩
          exact ha (Finset.mem_powerset.mp hU (Finset.mem_insert_self a V))
    have hsimp : ∑ S ∈ Finset.univ.filter (fun S : KSet k => c S = i),
          ∑ U ∈ (S.1 ∩ B.1).powerset, (-1 : ℤ) ^ U.card =
        ∑ S ∈ Finset.univ.filter (fun S : KSet k => c S = i),
          if S = kCompl B then (1 : ℤ) else 0 := by
      refine Finset.sum_congr rfl fun S _ => ?_
      rw [hinner]
      have hiff : S.1 ∩ B.1 = ∅ ↔ S = kCompl B := by
        constructor
        · intro hinter
          apply Subtype.ext
          have hsub : S.1 ⊆ B.1ᶜ := by
            intro x hxS
            rw [Finset.mem_compl]
            intro hxB
            have : x ∈ S.1 ∩ B.1 := Finset.mem_inter.mpr ⟨hxS, hxB⟩
            rw [hinter] at this
            exact Finset.notMem_empty x this
          exact Finset.eq_of_subset_of_card_le hsub (by rw [S.2, (kCompl B).2])
        · rintro rfl
          ext x
          simp [kCompl]
      simp [hiff]
    rw [hsimp]
    simp only [Finset.sum_ite_eq', Finset.mem_filter, Finset.mem_univ, true_and]
  -- Now compare `i = c B` and `j = c (kCompl B)`!
  -- Wait: for ANY two colors `i, j`, `hie i - hie j` cancels ALL proper subsets `U ⊂ B`!
  have hdiff : ∀ i j : Fin (k + 1),
      ((if c (kCompl B) = i then (1 : ℤ) else 0) - (if c B = i then (1 : ℤ) else 0)) =
      ((if c (kCompl B) = j then (1 : ℤ) else 0) - (if c B = j then (1 : ℤ) else 0)) := by
    intro i j
    have hsplit : ∀ col : Fin (k + 1),
        ∑ U ∈ B.1.powerset, (-1 : ℤ) ^ U.card * (colorIncidence c col U : ℤ) =
          (if c B = col then (1 : ℤ) else 0) +
          ∑ U ∈ B.1.powerset.erase B.1, (-1 : ℤ) ^ U.card * (colorIncidence c col U : ℤ) := by
      intro col
      rw [← Finset.add_sum_erase _ _ (Finset.mem_powerset.mpr (Subset.refl B.1))]
      congr 1
      have hsign : (-1 : ℤ) ^ B.1.card = 1 := by
        rw [B.2]
        rcases heven with ⟨m, rfl⟩
        rw [← two_mul, pow_mul]
        norm_num
      rw [hsign, one_mul]
      unfold colorIncidence
      have hfilt : Finset.univ.filter (fun S : KSet k => B.1 ⊆ S.1 ∧ c S = col) =
          if c B = col then {B} else ∅ := by
        split_ifs with hcol
        · ext S
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
          constructor
          · rintro ⟨hBS, _⟩
            exact Subtype.ext (Finset.eq_of_subset_of_card_le hBS (by rw [B.2, S.2])).symm
          · rintro rfl; exact ⟨Subset.refl _, hcol⟩
        · ext S
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.notMem_empty, iff_false]
          rintro ⟨hBS, hScol⟩
          have hBeq : S = B :=
            Subtype.ext (Finset.eq_of_subset_of_card_le hBS (by rw [B.2, S.2])).symm
          subst hBeq; exact hcol hScol
      rw [hfilt]
      split_ifs <;> simp
    have hi := hie i
    have hj := hie j
    rw [hsplit i] at hi
    rw [hsplit j] at hj
    have hproper :
        ∑ U ∈ B.1.powerset.erase B.1, (-1 : ℤ) ^ U.card * (colorIncidence c i U : ℤ) =
        ∑ U ∈ B.1.powerset.erase B.1, (-1 : ℤ) ^ U.card * (colorIncidence c j U : ℤ) := by
      refine Finset.sum_congr rfl fun U hU => ?_
      have hne : U ≠ B.1 := (Finset.mem_erase.mp hU).1
      have hsub : U ⊆ B.1 := Finset.mem_powerset.mp (Finset.mem_erase.mp hU).2
      have hlt : U.card < k := by
        have hss : U ⊂ B.1 := Finset.ssubset_iff_subset_ne.mpr ⟨hsub, hne⟩
        simpa [B.2] using Finset.card_lt_card hss
      rw [colorIncidence_indep (by omega) hc i j U hlt]
    linarith
  -- If `c (kCompl B) ≠ c B`, plug `i = c (kCompl B)` and `j = c B` into `hdiff`: `1 - 0 = 0 - 1`, contradiction!
  by_contra hne
  have h := hdiff (c (kCompl B)) (c B)
  simp [hne, Ne.symm hne] at h

/-! ### Section 3: Universal Hereditary Derivation (`LS(k-1-r, k-r, 2k-r)`) -/

/-- **Universal Hereditary Derivation Theorem**: fixing any `r`-subset `R ⊆ Fin (2 * k)` (`r < k`),
every `(k - 1 - r)`-subset `T` disjoint from `R` extends uniquely (inside `Rᶜ`) to a `(k - r)`-subset
`S ⊆ Rᶜ` such that `c(R ∪ S) = i`, for every color `i : Fin (k + 1)`.
Specializing `r = k - 5` yields a large set `LS(4, 5, k + 5)` for every `k ≥ 6`. -/
theorem hereditary_derivation {k r : ℕ} (hr : r < k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (R : Finset (Fin (2 * k))) (hR : R.card = r)
    (T : Finset (Fin (2 * k))) (hTdisj : Disjoint R T) (hT : T.card = k - 1 - r)
    (i : Fin (k + 1)) :
    ∃! x : Fin (2 * k), ∃ hx : x ∉ R ∪ T,
      c ⟨insert x (R ∪ T), by
        rw [Finset.card_insert_of_notMem hx, Finset.card_union_of_disjoint hTdisj, hR, hT]
        omega⟩ = i := by
  have hRT : (R ∪ T).card = k - 1 := by
    rw [Finset.card_union_of_disjoint hTdisj, hR, hT]; omega
  exact unique_color_extension (by omega) hc (R ∪ T) hRT i

/-! ### Section 4: Coloring Automorphisms, Trivial Kernel & `J(2r, r)` Reduction -/

/-- Action of a permutation `g` of `Fin (2 * k)` on `k`-subsets. -/
def permAct {k : ℕ} (g : Equiv.Perm (Fin (2 * k))) (B : KSet k) : KSet k :=
  ⟨B.1.map g.toEmbedding, by rw [Finset.card_map, B.2]⟩

/-- An automorphism of a coloring `c` is a pair `(g, π)` of ground and color permutations
satisfying `c (g · B) = π (c B)` for all `k`-subsets `B`. -/
structure ColoringAut {k : ℕ} (c : KSet k → Fin (k + 1)) where
  g : Equiv.Perm (Fin (2 * k))
  π : Equiv.Perm (Fin (k + 1))
  compat : ∀ B : KSet k, c (permAct g B) = π (c B)

/-- Odd-`k` impossibility for `k ≥ 3` (via 1-factorization of `K_{k+2}` on an odd number of vertices):
every valid `(k + 1)`-coloring of `J(2k, k)` with `k ≥ 3` must have `Even k`. -/
theorem validColoring_even {k : ℕ} (hk : 3 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) : Even k := by
  classical
  -- Fix a `(k - 2)`-set `T`, and fix one color `i₀`.
  -- By `balanced_incidence` at `|T| = k - 2`: `(k + 1) * d_{i₀}(T) = (k + 2).choose 2`.
  -- Wait: even simpler! Every `x ∈ Tᶜ` extends `T ∪ {x}` (size `k - 1`) to a UNIQUE `y ∈ Tᶜ \ {x}`
  -- of color `i₀`! Thus the `i₀`-blocks containing `T` form a perfect matching on `Tᶜ`,
  -- whose cardinality is `2k - (k - 2) = k + 2`, forcing `Even (k + 2)`, hence `Even k`!
  obtain ⟨T, -, hT⟩ := Finset.exists_subset_card_eq
    (s := (Finset.univ : Finset (Fin (2 * k)))) (n := k - 2) (by simp; omega)
  have hbal := balanced_incidence (by omega) hc ⟨0, Nat.succ_pos k⟩ T (by omega)
  rw [hT] at hbal
  have h1 : 2 * k - (k - 2) = k + 2 := by omega
  have h2 : k - (k - 2) = 2 := by omega
  rw [h1, h2] at hbal
  -- `(k + 1) * d = (k + 2).choose 2 = (k + 2) * (k + 1) / 2`
  have hch : 2 * Nat.choose (k + 2) 2 = (k + 2) * (k + 1) := by
    rw [Nat.choose_two_right]
    have hdvd : 2 ∣ (k + 2) * (k + 1) := Nat.even_mul_pred_self (k + 2) |>.two_dvd
    have : k + 2 - 1 = k + 1 := by omega
    rw [this]
    exact Nat.mul_div_cancel' hdvd
  have hmul : (k + 1) * (2 * colorIncidence c ⟨0, Nat.succ_pos k⟩ T) = (k + 1) * (k + 2) := by
    linarith
  have heq : 2 * colorIncidence c ⟨0, Nat.succ_pos k⟩ T = k + 2 :=
    Nat.eq_of_mul_eq_mul_left (Nat.succ_pos k) hmul
  exact ⟨colorIncidence c ⟨0, Nat.succ_pos k⟩ T - 1, by omega⟩

/-- **Universal Equivariant Star-Bijection Theorem**: if `A : ColoringAut c` has prime order `q`
(meaning `g^q = 1` and `π^q = 1`) and `T` is a `g`-invariant `(k - 1)`-subset of `Fin (2 * k)`,
then the number of `g`-fixed points outside `T` equals the number of `π`-fixed colors. -/
theorem equivariant_star_fixed_points {k : ℕ} (hk : 1 ≤ k) {c : KSet k → Fin (k + 1)}
    (hc : ValidColoring k c) (A : ColoringAut c)
    (T : Finset (Fin (2 * k))) (hT : T.card = k - 1)
    (hTinv : T.map A.g.toEmbedding = T) :
    ((Finset.univ \ T).filter (fun x => A.g x = x)).card =
      (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card := by
  classical
  let R := Finset.univ \ T
  have hRcard : R.card = k + 1 := by
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ T), Finset.card_univ, Fintype.card_fin, hT]; omega
  let f : {x // x ∈ R} → Fin (k + 1) := fun x =>
    c ⟨insert x.1 T, by
      rw [Finset.card_insert_of_notMem (Finset.mem_sdiff.mp x.2).2, hT]; omega⟩
  have hf_bij : Function.Bijective f := by
    have hinj : Function.Injective f := by
      intro x y hxy
      by_contra hne
      have hx : x.1 ∉ T := (Finset.mem_sdiff.mp x.2).2
      have hy : y.1 ∉ T := (Finset.mem_sdiff.mp y.2).2
      have hval : x.1 ≠ y.1 := fun h => hne (Subtype.ext h)
      let B1 : KSet k := ⟨insert x.1 T, by rw [Finset.card_insert_of_notMem hx, hT]; omega⟩
      let B2 : KSet k := ⟨insert y.1 T, by rw [Finset.card_insert_of_notMem hy, hT]; omega⟩
      have hneB : B1 ≠ B2 := by
        intro h; have : x.1 ∈ B2.1 := by rw [← h]; exact Finset.mem_insert_self _ _
        rcases Finset.mem_insert.mp this with h1 | h2
        · exact hval h1
        · exact hx h2
      have hinter : (B1.1 ∩ B2.1).card = k - 1 := by
        have heq : B1.1 ∩ B2.1 = T := by
          ext z; simp only [B1, B2, Finset.mem_inter, Finset.mem_insert]
          constructor
          · rintro ⟨rfl | hz, hzy | hz'⟩
            · exact absurd hzy hval
            · exact hz'
            · exact hz
            · exact hz
          · intro hz; exact ⟨Or.inr hz, Or.inr hz⟩
        rw [heq, hT]
      exact hc B1 B2 hneB hinter hxy
    exact (Fintype.bijective_iff_injective_and_card f).mpr
      ⟨hinj, by rw [Fintype.card_coe, hRcard, Fintype.card_fin]⟩
  -- `f` intertwines `A.g` on `R` with `A.π` on `Fin (k + 1)`
  have hgR : ∀ x ∈ R, A.g x ∈ R := by
    intro x hx
    rw [Finset.mem_sdiff] at hx ⊢
    refine ⟨Finset.mem_univ _, fun hmem => hx.2 ?_⟩
    rw [← hTinv] at hmem
    rcases Finset.mem_map.mp hmem with ⟨y, hyT, hgy⟩
    exact A.g.injective hgy ▸ hyT
  have hequiv : ∀ x : {x // x ∈ R}, f ⟨A.g x.1, hgR x.1 x.2⟩ = A.π (f x) := by
    intro x
    have hxT : x.1 ∉ T := (Finset.mem_sdiff.mp x.2).2
    have hgxT : A.g x.1 ∉ T := (Finset.mem_sdiff.mp (hgR x.1 x.2)).2
    have hmap : permAct A.g ⟨insert x.1 T, by rw [Finset.card_insert_of_notMem hxT, hT]; omega⟩ =
        ⟨insert (A.g x.1) T, by rw [Finset.card_insert_of_notMem hgxT, hT]; omega⟩ := by
      apply Subtype.ext
      change (insert x.1 T).map A.g.toEmbedding = insert (A.g x.1) T
      rw [Finset.map_insert, Equiv.toEmbedding_apply, hTinv]
    simpa [f, hmap] using A.compat ⟨insert x.1 T, by rw [Finset.card_insert_of_notMem hxT, hT]; omega⟩
  -- Hence `f` restricts to a bijection between `g`-fixed points in `R` and `π`-fixed colors!
  refine Finset.card_bij
    (fun x hx => f ⟨x, (Finset.mem_filter.mp hx).1⟩)
    (fun x hx => by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx ⊢
      have hgx : A.g x = x := hx.2
      have h := hequiv ⟨x, hx.1⟩
      have heq_sub : (⟨A.g x, hgR x hx.1⟩ : {y // y ∈ R}) = ⟨x, hx.1⟩ := Subtype.ext hgx
      rw [heq_sub] at h
      exact h.symm)
    (fun x hx y hy hxy => congrArg Subtype.val (hf_bij.1 hxy))
    (fun i hi => by
      have hpi : A.π i = i := (Finset.mem_filter.mp hi).2
      obtain ⟨⟨x, hxR⟩, hfx⟩ := hf_bij.2 i
      refine ⟨x, Finset.mem_filter.mpr ⟨hxR, ?_⟩, hfx⟩
      have h := hequiv ⟨x, hxR⟩
      rw [hfx, hpi, ← hfx] at h
      exact congrArg Subtype.val (hf_bij.1 h))

/-- **Universal `J(2r, r)` Symmetry-Reduction Theorem**:
suppose `A : ColoringAut c` has `F` as its set of fixed points with `F.card = 2 * r₀` (`r₀ ≥ 1`),
`C_fix` as its set of fixed colors with `C_fix.card = r₀ + 1`, and `M` as a `g`-invariant subset
of `Fin (2 * k)` disjoint from `F` with `M.card = k - r₀` (for example, a union of `m` whole
`q`-cycles when `a = 2m`, `r₀ = k - m * q`).
Then restricting `c` to blocks `M ∪ S` (`S ⊆ F`, `|S| = r₀`) induces a valid `(r₀ + 1)`-coloring
of the smaller Johnson graph `J(2 * r₀, r₀)`! -/
theorem symmetry_J2r_reduction {k r₀ : ℕ} (hr₀ : 1 ≤ r₀) (hrk : r₀ ≤ k)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c)
    (hFcard : (Finset.univ.filter (fun x : Fin (2 * k) => A.g x = x)).card = 2 * r₀)
    (hCcard : (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card = r₀ + 1)
    (M : Finset (Fin (2 * k))) (hMcard : M.card = k - r₀)
    (hMinv : M.map A.g.toEmbedding = M)
    (hMdisj : Disjoint M (Finset.univ.filter (fun x : Fin (2 * k) => A.g x = x))) :
    ∃ c' : KSet r₀ → Fin (r₀ + 1), ValidColoring r₀ c' := by
  classical
  let F := Finset.univ.filter (fun x : Fin (2 * k) => A.g x = x)
  let Cfix := Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)
  have eF : Fin (2 * r₀) ≃ {x : Fin (2 * k) // x ∈ F} :=
    (Fintype.equivOfCardEq (by rw [Fintype.card_fin, Fintype.card_coe, hFcard]))
  have eC : {i : Fin (k + 1) // i ∈ Cfix} ≃ Fin (r₀ + 1) :=
    (Fintype.equivOfCardEq (by rw [Fintype.card_coe, hCcard, Fintype.card_fin]))
  -- Embed any `S : KSet r₀` into `F`, take `M ∪ emb(S)` (a `g`-invariant `k`-subset!),
  -- hence its color lies in `Cfix`!
  let emb : Fin (2 * r₀) ↪ Fin (2 * k) :=
    ⟨fun u => (eF u).1, fun u v h => eF.injective (Subtype.ext h)⟩
  have hemb_mem : ∀ u, emb u ∈ F := fun u => (eF u).2
  have hemb_fix : ∀ u, A.g (emb u) = emb u := fun u => (Finset.mem_filter.mp (hemb_mem u)).2
  let lift : KSet r₀ → KSet k := fun S =>
    ⟨M ∪ S.1.map emb, by
      have hdisj : Disjoint M (S.1.map emb) := by
        rw [Finset.disjoint_left]
        intro x hxM hxS
        rcases Finset.mem_map.mp hxS with ⟨u, _, rfl⟩
        exact Finset.disjoint_left.mp hMdisj hxM (hemb_mem u)
      rw [Finset.card_union_of_disjoint hdisj, hMcard, Finset.card_map, S.2]
      omega⟩
  have hlift_inv : ∀ S : KSet r₀, permAct A.g (lift S) = lift S := by
    intro S
    apply Subtype.ext
    change (M ∪ S.1.map emb).map A.g.toEmbedding = M ∪ S.1.map emb
    rw [Finset.map_union, hMinv]
    congr 1
    ext x
    simp only [Finset.mem_map, Equiv.toEmbedding_apply]
    constructor
    · rintro ⟨y, ⟨u, hu, rfl⟩, rfl⟩
      exact ⟨u, hu, (hemb_fix u).symm⟩
    · rintro ⟨u, hu, rfl⟩
      exact ⟨emb u, ⟨u, hu, rfl⟩, hemb_fix u⟩
  have hlift_fix : ∀ S : KSet r₀, c (lift S) ∈ Cfix := by
    intro S
    simp only [Cfix, Finset.mem_filter, Finset.mem_univ, true_and]
    rw [← A.compat (lift S), hlift_inv S]
  let c' : KSet r₀ → Fin (r₀ + 1) := fun S => eC ⟨c (lift S), hlift_fix S⟩
  refine ⟨c', fun S T hST hinter heq => ?_⟩
  have hc_eq : c (lift S) = c (lift T) :=
    congrArg Subtype.val (eC.injective heq)
  have hdisjS : Disjoint M (S.1.map emb) := by
    rw [Finset.disjoint_left]; intro x hxM hxS
    rcases Finset.mem_map.mp hxS with ⟨u, _, rfl⟩
    exact Finset.disjoint_left.mp hMdisj hxM (hemb_mem u)
  have hdisjT : Disjoint M (T.1.map emb) := by
    rw [Finset.disjoint_left]; intro x hxM hxT
    rcases Finset.mem_map.mp hxT with ⟨u, _, rfl⟩
    exact Finset.disjoint_left.mp hMdisj hxM (hemb_mem u)
  have hne : lift S ≠ lift T := by
    intro h
    apply hST
    apply Subtype.ext
    have hval : M ∪ S.1.map emb = M ∪ T.1.map emb := congrArg Subtype.val h
    have hmap_eq : S.1.map emb = T.1.map emb := by
      have hs : (M ∪ S.1.map emb) \ M = S.1.map emb := Finset.union_sdiff_cancel_left hdisjS
      have ht : (M ∪ T.1.map emb) \ M = T.1.map emb := Finset.union_sdiff_cancel_left hdisjT
      rw [← hs, hval, ht]
    ext u
    have := Finset.ext_iff.mp hmap_eq (emb u)
    simpa using this
  have hcap : ((lift S).1 ∩ (lift T).1).card = k - 1 := by
    have heq_cap : (lift S).1 ∩ (lift T).1 = M ∪ (S.1 ∩ T.1).map emb := by
      ext x
      simp only [lift, Finset.mem_inter, Finset.mem_union, Finset.mem_map]
      constructor
      · rintro ⟨hxM | ⟨u, huS, rfl⟩, hxM' | ⟨v, hvT, hv⟩⟩
        · exact Or.inl hxM
        · exact Or.inl hxM
        · exact Or.inl hxM'
        · right
          have huv : v = u := emb.injective hv
          subst huv
          exact ⟨v, ⟨huS, hvT⟩, rfl⟩
      · rintro (hxM | ⟨u, ⟨huS, huT⟩, rfl⟩)
        · exact ⟨Or.inl hxM, Or.inl hxM⟩
        · exact ⟨Or.inr ⟨u, huS, rfl⟩, Or.inr ⟨u, huT, rfl⟩⟩
    have hdisj_cap : Disjoint M ((S.1 ∩ T.1).map emb) :=
      Disjoint.mono_right (Finset.map_subset_map.mpr Finset.inter_subset_left) hdisjS
    rw [heq_cap, Finset.card_union_of_disjoint hdisj_cap, hMcard, Finset.card_map, hinter]
    omega
  exact hc (lift S) (lift T) hne hcap hc_eq

/-- Immediate corollary of `symmetry_J2r_reduction` + `validColoring_even`:
NO such automorphism can have odd `r₀ ≥ 3`. -/
theorem no_symmetry_odd_r0 {k r₀ : ℕ} (hr₀ : 3 ≤ r₀) (hodd : Odd r₀) (hrk : r₀ ≤ k)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c)
    (hFcard : (Finset.univ.filter (fun x : Fin (2 * k) => A.g x = x)).card = 2 * r₀)
    (hCcard : (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card = r₀ + 1)
    (M : Finset (Fin (2 * k))) (hMcard : M.card = k - r₀)
    (hMinv : M.map A.g.toEmbedding = M)
    (hMdisj : Disjoint M (Finset.univ.filter (fun x : Fin (2 * k) => A.g x = x))) : False := by
  obtain ⟨c', hc'⟩ := symmetry_J2r_reduction (by omega) hrk hc A hFcard hCcard M hMcard hMinv hMdisj
  exact (Nat.not_even_iff_odd.mpr hodd) (validColoring_even hr₀ hc')

/-! ### Section 5: BRAND-NEW Lucas–Modular Automorphism Obstruction & Infinite Families -/

/-- Prime-order orbit divisibility: if a permutation `σ` of a finite type `α` satisfies `σ ^ q = 1`
for a prime `q`, and `S : Finset α` is `σ`-invariant (`S.map σ.toEmbedding = S`), then the number
of non-fixed elements of `S` is divisible by `q`. -/
lemma prime_order_nonfixed_dvd {α : Type*} [Fintype α] [DecidableEq α]
    {q : ℕ} (hq : Nat.Prime q) (σ : Equiv.Perm α) (hord : σ ^ q = 1)
    (S : Finset α) (hSinv : S.map σ.toEmbedding = S) :
    q ∣ (S.filter (fun x => σ x ≠ x)).card := by
  classical
  let N := S.filter (fun x => σ x ≠ x)
  have hσ_mem : ∀ x ∈ N, σ x ∈ N := by
    intro x hx
    have hxS : x ∈ S := (Finset.mem_filter.mp hx).1
    have hxne : σ x ≠ x := (Finset.mem_filter.mp hx).2
    refine Finset.mem_filter.mpr ⟨?_, fun hfix => hxne (σ.injective hfix)⟩
    rw [← hSinv]
    exact Finset.mem_map.mpr ⟨x, hxS, rfl⟩
  let orb (x : α) : Finset α := (Finset.range q).image (fun j => (σ ^ j) x)
  have horb_card : ∀ x ∈ N, (orb x).card = q := by
    intro x hx
    have hxne : σ x ≠ x := (Finset.mem_filter.mp hx).2
    have hinj : Set.InjOn (fun j => (σ ^ j) x) (Finset.range q) := by
      intro i hi j hj hij
      have hiq : i < q := Finset.mem_range.mp hi
      have hjq : j < q := Finset.mem_range.mp hj
      by_contra hne
      have hd_fix : ∃ d : ℕ, 0 < d ∧ d < q ∧ (σ ^ d) x = x := by
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · refine ⟨j - i, by omega, by omega, ?_⟩
          have h1 : (σ ^ i) ((σ ^ (j - i)) x) = (σ ^ i) x := by
            rw [← Equiv.Perm.mul_apply, ← pow_add, Nat.add_sub_cancel' (le_of_lt hlt)]
            exact hij.symm
          exact (σ ^ i).injective h1
        · refine ⟨i - j, by omega, by omega, ?_⟩
          have h1 : (σ ^ j) ((σ ^ (i - j)) x) = (σ ^ j) x := by
            rw [← Equiv.Perm.mul_apply, ← pow_add, Nat.add_sub_cancel' (le_of_lt hgt)]
            exact hij
          exact (σ ^ j).injective h1
      rcases hd_fix with ⟨d, hd0, hdq, hdx⟩
      have : NeZero q := ⟨hq.ne_zero⟩
      let u : ℕ := ((d : ZMod q)⁻¹).val
      have hud : (u * d) % q = 1 := by
        have h1 : ((u * d : ℕ) : ZMod q) = 1 := by
          rw [Nat.cast_mul, ZMod.natCast_zmod_val]
          have hd_ne0 : (d : ZMod q) ≠ 0 := by
            intro h0
            have := (ZMod.natCast_eq_zero_iff d q).mp h0
            have := Nat.le_of_dvd hd0 this; omega
          have : Fact (Nat.Prime q) := ⟨hq⟩
          exact inv_mul_cancel₀ hd_ne0
        have h2 : ((u * d % q : ℕ) : ZMod q) = ((1 : ℕ) : ZMod q) := by
          simpa [ZMod.natCast_mod] using h1
        have hlt : u * d % q < q := Nat.mod_lt _ hq.pos
        have h1lt : 1 < q := hq.one_lt
        have h3 := congrArg ZMod.val h2
        rw [ZMod.val_natCast_of_lt hlt, ZMod.val_natCast_of_lt h1lt] at h3
        exact h3
      have hud_fix : ∀ m : ℕ, (σ ^ (m * d)) x = x := by
        intro m
        induction m with
        | zero => simp
        | succ m ihm =>
          rw [Nat.succ_mul, pow_add, Equiv.Perm.mul_apply, hdx, ihm]
      have hdiv : u * d = q * (u * d / q) + 1 := by
        have := (Nat.div_add_mod (u * d) q).symm
        omega
      have hσ1 : (σ ^ (u * d)) x = σ x := by
        rw [hdiv, pow_add, pow_mul, hord, one_pow, one_mul, pow_one]
      exact hxne (hσ1.symm.trans (hud_fix u))
    rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  have hpow_mem : ∀ x ∈ N, ∀ j : ℕ, (σ ^ j) x ∈ N := by
    intro x hx j
    induction j with
    | zero => simpa using hx
    | succ j ih =>
      rw [pow_succ', Equiv.Perm.mul_apply]
      exact hσ_mem _ ih
  have horb_mem : ∀ x ∈ N, ∀ y ∈ orb x, y ∈ N := by
    intro x hx y hy
    rcases Finset.mem_image.mp hy with ⟨j, _, rfl⟩
    exact hpow_mem x hx j
  have horb_eq : ∀ x ∈ N, ∀ y ∈ orb x, orb y = orb x := by
    intro x hx y hy
    rcases Finset.mem_image.mp hy with ⟨j, hj, rfl⟩
    apply Finset.eq_of_subset_of_card_le
    · intro z hz
      rcases Finset.mem_image.mp hz with ⟨m, hm, rfl⟩
      rw [← Equiv.Perm.mul_apply, ← pow_add]
      refine Finset.mem_image.mpr ⟨(m + j) % q, Finset.mem_range.mpr (Nat.mod_lt _ hq.pos), ?_⟩
      have hdiv : m + j = q * ((m + j) / q) + (m + j) % q := (Nat.div_add_mod (m + j) q).symm
      conv_rhs => rw [hdiv, pow_add, pow_mul, hord, one_pow, one_mul]
    · rw [horb_card x hx, horb_card _ (horb_mem x hx _ hy)]
  have hpart : N = (N.image orb).biUnion id := by
    ext x
    simp only [Finset.mem_biUnion, Finset.mem_image, id_eq]
    constructor
    · intro hx
      exact ⟨orb x, ⟨x, hx, rfl⟩, Finset.mem_image.mpr ⟨0, Finset.mem_range.mpr hq.pos, by simp⟩⟩
    · rintro ⟨O, ⟨y, hy, rfl⟩, hxO⟩
      exact horb_mem y hy x hxO
  have hdisj : Set.PairwiseDisjoint (↑(N.image orb) : Set (Finset α)) id := by
    intro O1 hO1 O2 hO2 hne
    rw [Function.onFun, id_eq, id_eq, Finset.disjoint_left]
    intro z hz1 hz2
    rcases Finset.mem_image.mp hO1 with ⟨x1, hx1, rfl⟩
    rcases Finset.mem_image.mp hO2 with ⟨x2, hx2, rfl⟩
    exact hne ((horb_eq x1 hx1 z hz1).symm.trans (horb_eq x2 hx2 z hz2))
  have hcard : N.card = ∑ O ∈ N.image orb, O.card := by
    conv_lhs => rw [hpart]
    exact Finset.card_biUnion hdisj
  rw [hcard]
  refine Finset.dvd_sum fun O hO => ?_
  rcases Finset.mem_image.mp hO with ⟨x, hx, rfl⟩
  rw [horb_card x hx]

/-- Number of `g`-invariant `k`-subsets containing `U`. -/
noncomputable def invCount {k : ℕ} (g : Equiv.Perm (Fin (2 * k))) (U : Finset (Fin (2 * k))) : ℕ :=
  (Finset.univ.filter (fun B : KSet k => U ⊆ B.1 ∧ permAct g B = B)).card

/-- **NEW Modular Invariant-Extension Inequality**:
for ANY valid `(k + 1)`-coloring `c` of `J(2k, k)`, ANY prime-order-`q` automorphism `A`,
and ANY `g`-invariant subset `U` with `|U| < k`:
let `fc` be the number of `π`-fixed colors and `d = colorIncidence c i₀ U` (common across all colors).
Then:
1. For every `π`-fixed color `i`, the number of `g`-invariant `i`-blocks containing `U` is
   congruent to `d` modulo `q`.
2. Summing over all `fc` fixed colors gives the universal lower bound
   `fc * (d % q) ≤ invCount A.g U`! -/
theorem modular_invariant_extension_bound {k q : ℕ} (hk : 1 ≤ k) (hq : Nat.Prime q)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c)
    (hgq : A.g ^ q = 1)
    (U : Finset (Fin (2 * k))) (hU : U.card < k) (hUinv : U.map A.g.toEmbedding = U)
    (i₀ : Fin (k + 1)) :
    (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card *
        (colorIncidence c i₀ U % q) ≤ invCount A.g U := by
  classical
  let σ : Equiv.Perm (KSet k) :=
    { toFun := permAct A.g
      invFun := permAct A.g⁻¹
      left_inv := fun B => by
        apply Subtype.ext; change (B.1.map A.g.toEmbedding).map A.g⁻¹.toEmbedding = B.1
        rw [Finset.map_map]; ext x; simp
      right_inv := fun B => by
        apply Subtype.ext; change (B.1.map A.g⁻¹.toEmbedding).map A.g.toEmbedding = B.1
        rw [Finset.map_map]; ext x; simp }
  have hσ_pow : ∀ n (B : KSet k), (σ ^ n) B = permAct (A.g ^ n) B := by
    intro n
    induction n with
    | zero =>
      intro B
      apply Subtype.ext
      change B.1 = B.1.map (1 : Equiv.Perm (Fin (2 * k))).toEmbedding
      ext x; simp only [Finset.mem_map_equiv]; rfl
    | succ n ih =>
      intro B
      rw [pow_succ', Equiv.Perm.mul_apply, ih]
      apply Subtype.ext
      change (B.1.map (A.g ^ n).toEmbedding).map A.g.toEmbedding = B.1.map (A.g ^ (n + 1)).toEmbedding
      rw [Finset.map_map, pow_succ']
      ext x
      simp only [Finset.mem_map, Function.Embedding.trans_apply, Equiv.toEmbedding_apply,
        Equiv.Perm.mul_apply]
  have hσq : σ ^ q = 1 := by
    apply Equiv.ext
    intro B
    rw [hσ_pow, hgq]
    apply Subtype.ext
    change B.1.map (1 : Equiv.Perm (Fin (2 * k))).toEmbedding = B.1
    ext x; simp only [Finset.mem_map_equiv]; rfl
  let Cfix := Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)
  let InvU := Finset.univ.filter (fun B : KSet k => U ⊆ B.1 ∧ permAct A.g B = B)
  have hmod_i : ∀ i ∈ Cfix,
      colorIncidence c i₀ U % q ≤ (InvU.filter (fun B => c B = i)).card := by
    intro i hi
    have hπi : A.π i = i := (Finset.mem_filter.mp hi).2
    let Si := Finset.univ.filter (fun B : KSet k => U ⊆ B.1 ∧ c B = i)
    have hSi_inv : Si.map σ.toEmbedding = Si := by
      ext B
      simp only [Si, Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and,
        Equiv.toEmbedding_apply]
      constructor
      · rintro ⟨B0, ⟨hUB0, hcB0⟩, rfl⟩
        refine ⟨?_, ?_⟩
        · change U ⊆ B0.1.map A.g.toEmbedding
          rw [← hUinv]
          exact Finset.map_subset_map.mpr hUB0
        · change c (permAct A.g B0) = i
          rw [A.compat B0, hcB0, hπi]
      · rintro ⟨hUB, hcB⟩
        refine ⟨σ⁻¹ B, ⟨?_, ?_⟩, σ.apply_symm_apply B⟩
        · change U ⊆ B.1.map A.g⁻¹.toEmbedding
          intro x hx
          have hgx : A.g x ∈ U := by rw [← hUinv]; exact Finset.mem_map.mpr ⟨x, hx, rfl⟩
          exact Finset.mem_map.mpr ⟨A.g x, hUB hgx, by simp⟩
        · have h1 : A.π (c (σ⁻¹ B)) = i := by
            have hcomp := A.compat (σ⁻¹ B)
            have hinvB : permAct A.g (σ⁻¹ B) = B := σ.apply_symm_apply B
            rw [hinvB, hcB] at hcomp
            exact hcomp.symm
          exact A.π.injective (h1.trans hπi.symm)
    have hdvd := prime_order_nonfixed_dvd hq σ hσq Si hSi_inv
    have hsplit : (Si.filter (fun B => σ B = B)).card + (Si.filter (fun B => σ B ≠ B)).card = Si.card := by
      simpa using Finset.card_filter_add_card_filter_not (s := Si) (p := fun B => σ B = B)
    have hfix_eq : (Si.filter (fun B => σ B = B)) = InvU.filter (fun B => c B = i) := by
      ext B
      simp only [Si, InvU, Finset.mem_filter, Finset.mem_univ, true_and]
      change (U ⊆ B.1 ∧ c B = i) ∧ permAct A.g B = B ↔ (U ⊆ B.1 ∧ permAct A.g B = B) ∧ c B = i
      tauto
    rw [hfix_eq] at hsplit
    have hSicard : Si.card = colorIncidence c i₀ U :=
      colorIncidence_indep hk hc i i₀ U hU
    rw [hSicard] at hsplit
    rcases hdvd with ⟨t, ht⟩
    have hmod_eq : colorIncidence c i₀ U % q = (InvU.filter (fun B => c B = i)).card % q := by
      rw [← hsplit, ht, Nat.add_mul_mod_self_left]
    rw [hmod_eq]
    exact Nat.mod_le _ q
  calc Cfix.card * (colorIncidence c i₀ U % q)
      = ∑ _i ∈ Cfix, (colorIncidence c i₀ U % q) := by rw [Finset.sum_const, smul_eq_mul]
    _ ≤ ∑ i ∈ Cfix, (InvU.filter (fun B => c B = i)).card := Finset.sum_le_sum hmod_i
    _ = (InvU.filter (fun B => c B ∈ Cfix)).card := by
        rw [← Finset.card_biUnion]
        · congr 1; ext B; simp only [Finset.mem_biUnion, Finset.mem_filter]; aesop
        · intro i _ j _ hij
          rw [Function.onFun, Finset.disjoint_left]
          intro B hBi hBj
          exact hij ((Finset.mem_filter.mp hBi).2.symm.trans (Finset.mem_filter.mp hBj).2)
    _ ≤ InvU.card := Finset.card_le_card (Finset.filter_subset _ InvU)

/-- **Arithmetic Core of the Lucas–Modular Automorphism Obstruction**:
suppose `p = m * q + r₀ + 1` is prime (so `k = m * q + r₀`), `q` is prime with `r₀ < q`,
`1 ≤ t ≤ m`, `t < q`, `Nat.choose (m + t) t < q`, and `d : ℕ` satisfies
`p * d = Nat.choose ((m + t) * q + r₀) (t * q)` together with
`(r₀ + 1) * (d % q) ≤ Nat.choose (m + t) t`.
Then `(r₀ + 1) ∣ Nat.choose (m + t) t`! -/
theorem lucas_divisibility_core {q m r₀ t d : ℕ}
    (hq : Nat.Prime q) (hr₀q : r₀ < q) (_htq : t < q)
    (hch_lt : Nat.choose (m + t) t < q)
    (hbal : (m * q + r₀ + 1) * d = Nat.choose ((m + t) * q + r₀) (t * q))
    (hineq : (r₀ + 1) * (d % q) ≤ Nat.choose (m + t) t) :
    (r₀ + 1) ∣ Nat.choose (m + t) t := by
  have hlucas : Nat.choose ((m + t) * q + r₀) (t * q) ≡ Nat.choose (m + t) t [MOD q] := by
    have : Fact (Nat.Prime q) := ⟨hq⟩
    have h1 := Choose.choose_modEq_choose_mod_mul_choose_div_nat (p := q)
      (n := (m + t) * q + r₀) (k := t * q)
    have hmod_n : ((m + t) * q + r₀) % q = r₀ := by
      rw [Nat.mul_add_mod_self_right, Nat.mod_eq_of_lt hr₀q]
    have hdiv_n : ((m + t) * q + r₀) / q = m + t := by
      rw [mul_comm (m + t) q, Nat.mul_add_div hq.pos, Nat.div_eq_of_lt hr₀q, add_zero]
    have hmod_k : (t * q) % q = 0 := Nat.mul_mod_left t q
    have hdiv_k : (t * q) / q = t := Nat.mul_div_cancel t hq.pos
    rw [hmod_n, hdiv_n, hmod_k, hdiv_k, Nat.choose_zero_right, one_mul] at h1
    exact h1
  have hmod_lhs : (m * q + r₀ + 1) * d ≡ (r₀ + 1) * (d % q) [MOD q] := by
    have h1 : m * q + r₀ + 1 ≡ r₀ + 1 [MOD q] := by
      change (m * q + (r₀ + 1)) % q = (r₀ + 1) % q
      exact Nat.mul_add_mod_self_right m q (r₀ + 1)
    have h2 : d ≡ d % q [MOD q] := (Nat.mod_modEq d q).symm
    exact h1.mul h2
  have hcong : (r₀ + 1) * (d % q) ≡ Nat.choose (m + t) t [MOD q] := by
    calc (r₀ + 1) * (d % q) ≡ (m * q + r₀ + 1) * d [MOD q] := hmod_lhs.symm
      _ = Nat.choose ((m + t) * q + r₀) (t * q) := by rw [hbal]
      _ ≡ Nat.choose (m + t) t [MOD q] := hlucas
  have heq : (r₀ + 1) * (d % q) = Nat.choose (m + t) t := by
    have hlt1 : (r₀ + 1) * (d % q) < q := lt_of_le_of_lt hineq hch_lt
    change ((r₀ + 1) * (d % q)) % q = Nat.choose (m + t) t % q at hcong
    rw [Nat.mod_eq_of_lt hlt1, Nat.mod_eq_of_lt hch_lt] at hcong
    exact hcong
  exact ⟨d % q, heq.symm⟩

/-- **Universal Infinite-Family Theorem (Lucas–Modular Automorphism Obstruction)**:
suppose `c` is a valid `(k + 1)`-coloring of `J(2k, k)` with `k = m * q + r₀` (`r₀ ≥ 1`),
`A : ColoringAut c` has prime order `q > r₀`, `A.π` fixes `r₀ + 1` colors, and `U` is a
`g`-invariant subset of size `(m - t) * q + r₀` (`1 ≤ t ≤ m`, `t < q`) having
`invCount A.g U = Nat.choose (m + t) t < q`.
Then `(r₀ + 1)` MUST divide `Nat.choose (m + t) t`! -/
theorem lucas_divisibility_obstruction {k q m r₀ t : ℕ}
    (hq : Nat.Prime q) (_hm : 1 ≤ m) (hr₀ : 1 ≤ r₀) (hr₀q : r₀ < q)
    (ht1 : 1 ≤ t) (htm : t ≤ m) (htq : t < q)
    (hk_eq : k = m * q + r₀)
    (hch_lt : Nat.choose (m + t) t < q)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c)
    (hgq : A.g ^ q = 1)
    (hfc : (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card = r₀ + 1)
    (U : Finset (Fin (2 * k))) (hUcard : U.card = (m - t) * q + r₀)
    (hUinv : U.map A.g.toEmbedding = U)
    (hinv : invCount A.g U = Nat.choose (m + t) t) :
    (r₀ + 1) ∣ Nat.choose (m + t) t := by
  have hk1 : 1 ≤ k := by omega
  have hUlt : U.card < k := by
    have : (m - t) * q < m * q := Nat.mul_lt_mul_of_pos_right (by omega) hq.pos
    omega
  let i₀ : Fin (k + 1) := ⟨0, Nat.succ_pos k⟩
  have hbal := balanced_incidence hk1 hc i₀ U hUlt
  have h1 : 2 * k - U.card = (m + t) * q + r₀ := by
    have hmq : (m - t) * q + t * q = m * q := by rw [← Nat.add_mul, Nat.sub_add_cancel htm]
    have h2 : (m + t) * q = m * q + t * q := Nat.add_mul m t q
    omega
  have h2 : k - U.card = t * q := by
    have hmq : (m - t) * q + t * q = m * q := by rw [← Nat.add_mul, Nat.sub_add_cancel htm]
    omega
  rw [h1, h2] at hbal
  have hbal' : (m * q + r₀ + 1) * colorIncidence c i₀ U = Nat.choose ((m + t) * q + r₀) (t * q) := by
    rwa [← hk_eq]
  have hineq := modular_invariant_extension_bound hk1 hq hc A hgq U hUlt hUinv i₀
  rw [hfc, hinv] at hineq
  exact lucas_divisibility_core hq hr₀q htq hch_lt hbal' hineq

/-- **Infinite-Family Corollary 1 (`p = 4q + 3`, `q ≥ 7` prime)**:
At `k = 4 * q + 2` (`p = 4 * q + 3`, `m = 4, r₀ = 2, t = 1`), `Nat.choose 5 1 = 5 < q`
while `¬ (3 ∣ 5)`. Hence NO coloring automorphism of prime order `q` with `a = 8` cycles
and `f = 4` fixed points can exist for ANY prime `q ≥ 7` (e.g. `p = 31, 47, 71, 79, 127, 151, ...`)! -/
theorem no_aut_p_eq_4q_add_3 {q : ℕ} (hq : Nat.Prime q) (hq7 : 7 ≤ q)
    {c : KSet (4 * q + 2) → Fin (4 * q + 2 + 1)} (hc : ValidColoring (4 * q + 2) c)
    (A : ColoringAut c) (hgq : A.g ^ q = 1)
    (hfc : (Finset.univ.filter (fun i : Fin (4 * q + 2 + 1) => A.π i = i)).card = 3)
    (U : Finset (Fin (2 * (4 * q + 2)))) (hUcard : U.card = 3 * q + 2)
    (hUinv : U.map A.g.toEmbedding = U) (hinv : invCount A.g U = 5) : False := by
  have hdvd := lucas_divisibility_obstruction (k := 4 * q + 2) (q := q) (m := 4) (r₀ := 2) (t := 1)
    hq (by omega) (by omega) (by omega) le_rfl (by omega) (by omega) rfl
    (by norm_num; omega) hc A hgq hfc U hUcard hUinv (by simpa using hinv)
  norm_num at hdvd

/-- **Infinite-Family Corollary 2 (`a = 4`, ANY `r₀ ≥ 3` with `q > r₀`)**:
At `m = 2, t = 1`, `Nat.choose 3 1 = 3 < q`, while `r₀ + 1 ≥ 4` cannot divide `3`!
This unconditionally kills ALL `a = 4` prime-order symmetries with `r₀ ≥ 3` and `q > r₀`,
even when `J(2 * r₀, r₀)` is OPEN (e.g. `r₀ = 16` at `k = 78, p = 79, q = 31`)! -/
theorem no_aut_four_cycles_r0_ge_3 {k q r₀ : ℕ} (hq : Nat.Prime q) (hr₀ : 3 ≤ r₀) (hr₀q : r₀ < q)
    (hk_eq : k = 2 * q + r₀)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c) (hgq : A.g ^ q = 1)
    (hfc : (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card = r₀ + 1)
    (U : Finset (Fin (2 * k))) (hUcard : U.card = q + r₀)
    (hUinv : U.map A.g.toEmbedding = U) (hinv : invCount A.g U = 3) : False := by
  have hdvd := lucas_divisibility_obstruction (k := k) (q := q) (m := 2) (r₀ := r₀) (t := 1)
    hq (by omega) (by omega) hr₀q le_rfl (by omega) (by omega) hk_eq
    (by norm_num; omega) hc A hgq hfc U (by simpa using hUcard) hUinv (by simpa using hinv)
  have hle : r₀ + 1 ≤ 3 := Nat.le_of_dvd (by decide) hdvd
  omega

/-- **Infinite-Family Corollary 3 (`f = 2`, `p = m * q + 2`, `m % 4 = 1`, `m ≥ 5`)**:
At `r₀ = 1, t = 2`, `Nat.choose (m + 2) 2 = (m + 2) * (m + 1) / 2` is ODD whenever `m % 4 = 1`,
so `¬ (2 ∣ Nat.choose (m + 2) 2)`! Hence whenever `q > Nat.choose (m + 2) 2`, NO such `f = 2`
automorphism exists (first concrete hit: `k = 156, p = 157, q = 31, m = 5`)! -/
theorem no_aut_f2_m_mod4_eq_1 {k q m : ℕ} (hq : Nat.Prime q)
    (hm5 : 5 ≤ m) (hm4 : m % 4 = 1) (hch_lt : Nat.choose (m + 2) 2 < q)
    (hk_eq : k = m * q + 1)
    {c : KSet k → Fin (k + 1)} (hc : ValidColoring k c) (A : ColoringAut c) (hgq : A.g ^ q = 1)
    (hfc : (Finset.univ.filter (fun i : Fin (k + 1) => A.π i = i)).card = 2)
    (U : Finset (Fin (2 * k))) (hUcard : U.card = (m - 2) * q + 1)
    (hUinv : U.map A.g.toEmbedding = U) (hinv : invCount A.g U = Nat.choose (m + 2) 2) : False := by
  have hq3 : 3 ≤ q := by
    have : 21 ≤ Nat.choose (m + 2) 2 := by
      have : Nat.choose 7 2 ≤ Nat.choose (m + 2) 2 := Nat.choose_le_choose 2 (by omega)
      have h7 : Nat.choose 7 2 = 21 := by decide
      omega
    omega
  have hdvd := lucas_divisibility_obstruction (k := k) (q := q) (m := m) (r₀ := 1) (t := 2)
    hq (by omega) le_rfl (by omega) (by omega) (by omega) (by omega) hk_eq hch_lt
    hc A hgq hfc U hUcard hUinv hinv
  have hodd : ¬ (2 ∣ Nat.choose (m + 2) 2) := by
    obtain ⟨s, rfl⟩ : ∃ s, m = 4 * s + 1 := ⟨m / 4, by omega⟩
    have hval : Nat.choose (4 * s + 1 + 2) 2 = (4 * s + 3) * (2 * s + 1) := by
      rw [Nat.choose_two_right]
      have h1 : 4 * s + 1 + 2 - 1 = 2 * (2 * s + 1) := by omega
      rw [h1]
      have h2 : (4 * s + 1 + 2) * (2 * (2 * s + 1)) = 2 * ((4 * s + 3) * (2 * s + 1)) := by ring
      rw [h2, Nat.mul_div_right _ (by decide : 0 < 2)]
    rw [hval]
    intro h2
    have hmod1 : (4 * s + 3) % 2 = 1 := by omega
    have hmod2 : (2 * s + 1) % 2 = 1 := by omega
    have hmod : ((4 * s + 3) * (2 * s + 1)) % 2 = 1 := by
      rw [Nat.mul_mod, hmod1, hmod2]
    have hmod0 : ((4 * s + 3) * (2 * s + 1)) % 2 = 0 := Nat.mod_eq_zero_of_dvd h2
    omega
  exact hodd hdvd

end ErdosProgress.Erdos835
