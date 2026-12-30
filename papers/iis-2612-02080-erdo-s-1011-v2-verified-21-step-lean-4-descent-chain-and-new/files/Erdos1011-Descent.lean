import Mathlib

open Finset
open scoped Classical

namespace Erdos1011.Descent

/-- Every triangle-free, non-4-colorable graph on `Fin n` has fewer than `m` edges
    (stated through the degree sum, which is twice the edge count). -/
def Forces5 (n m : ℕ) : Prop :=
  ∀ G : SimpleGraph (Fin n),
    (∀ a b c, G.Adj a b → G.Adj b c → ¬ G.Adj a c) →
    ¬ G.Colorable 4 →
    ∑ v, G.degree v < 2 * m

lemma degree_sum {n : ℕ} (G : SimpleGraph (Fin n)) (x : Fin n) :
    G.degree x = ∑ y, if G.Adj x y then 1 else 0 := by
  rw [← SimpleGraph.card_neighborFinset_eq_degree,
      SimpleGraph.neighborFinset_eq_filter, Finset.card_filter]

def dup {n : ℕ} (v : Fin n) : Fin (n + 1) → Fin n := Fin.cons v id

lemma clone_sum {n : ℕ} (G : SimpleGraph (Fin n)) (v : Fin n) :
    ∑ x, (G.comap (dup v)).degree x = ∑ x, G.degree x + 2 * G.degree v := by
  have h : ∑ x, (if G.Adj x v then 1 else 0) = G.degree v := by
    rw [degree_sum]
    exact Finset.sum_congr rfl fun x _ => by simp only [G.adj_comm]
  have hdeg : ∀ x, (G.comap (dup v)).degree x =
      ∑ y, if (G.comap (dup v)).Adj x y then 1 else 0 :=
    fun x => by
      rw [← SimpleGraph.card_neighborFinset_eq_degree,
          SimpleGraph.neighborFinset_eq_filter, Finset.card_filter]
  have h_expand : ∑ x, (G.comap (dup v)).degree x =
      (∑ y : Fin n, if G.Adj v y then 1 else 0) +
      ((∑ x : Fin n, if G.Adj x v then 1 else 0) +
       ∑ x : Fin n, ∑ y : Fin n, if G.Adj x y then 1 else 0) := by
    simp_rw [hdeg, SimpleGraph.comap_adj, Fin.sum_univ_succ, dup,
      Fin.cons_zero, Fin.cons_succ, id_eq, SimpleGraph.irrefl, if_false,
      zero_add, Finset.sum_add_distrib]
  rw [h_expand, ← degree_sum G v, h]
  have htot : ∑ x : Fin n, ∑ y : Fin n, (if G.Adj x y then 1 else 0) = ∑ x, G.degree x :=
    Finset.sum_congr rfl fun x _ => (degree_sum G x).symm
  rw [htot]
  omega

/-- One-vertex descent: the average degree forces a vertex of degree at least `k + 1`. -/
theorem clone_step {n M m k : ℕ} (h : Forces5 (n + 1) M)
    (hk : n * k < 2 * m) (hM : M ≤ m + k + 1) : Forces5 n m := by
  intro G hT hC
  by_contra hlt
  have hge : 2 * m ≤ ∑ v, G.degree v := not_lt.mp hlt
  obtain ⟨v, hv⟩ : ∃ v, k + 1 ≤ G.degree v := by
    by_contra hno
    have hs : ∑ v, G.degree v ≤ ∑ _v : Fin n, k :=
      Finset.sum_le_sum fun v _ => by
        by_contra hc
        exact hno ⟨v, by omega⟩
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hs
    exact absurd (lt_of_lt_of_le hk hge) (not_lt.mpr hs)
  have key := h (G.comap (dup v))
    (fun a b c hab hbc hac => hT _ _ _ hab hbc hac)
    (fun ⟨C⟩ => hC ⟨C.comp ⟨Fin.succ, fun {a b} hab => by simpa [dup] using hab⟩⟩)
  have hcl : ∑ x : Fin (n + 1), (G.comap (dup v)).degree x =
      ∑ x, G.degree x + 2 * G.degree v := clone_sum G v
  have hkey : ∑ x : Fin (n + 1), (G.comap (dup v)).degree x < 2 * M := by
    convert key
  omega

section
variable (h46 : Forces5 46 406)
include h46

theorem f45 : Forces5 45 388 := clone_step (k := 17) h46 (by norm_num) (by norm_num)
theorem f44 : Forces5 44 371 := clone_step (k := 16) (f45 h46) (by norm_num) (by norm_num)
theorem f43 : Forces5 43 354 := clone_step (k := 16) (f44 h46) (by norm_num) (by norm_num)
theorem f42 : Forces5 42 337 := clone_step (k := 16) (f43 h46) (by norm_num) (by norm_num)
theorem f41 : Forces5 41 321 := clone_step (k := 15) (f42 h46) (by norm_num) (by norm_num)
theorem f40 : Forces5 40 305 := clone_step (k := 15) (f41 h46) (by norm_num) (by norm_num)
theorem f39 : Forces5 39 290 := clone_step (k := 14) (f40 h46) (by norm_num) (by norm_num)
theorem f38 : Forces5 38 275 := clone_step (k := 14) (f39 h46) (by norm_num) (by norm_num)
theorem f37 : Forces5 37 260 := clone_step (k := 14) (f38 h46) (by norm_num) (by norm_num)
theorem f36 : Forces5 36 246 := clone_step (k := 13) (f37 h46) (by norm_num) (by norm_num)
theorem f35 : Forces5 35 232 := clone_step (k := 13) (f36 h46) (by norm_num) (by norm_num)
theorem f34 : Forces5 34 219 := clone_step (k := 12) (f35 h46) (by norm_num) (by norm_num)
theorem f33 : Forces5 33 206 := clone_step (k := 12) (f34 h46) (by norm_num) (by norm_num)
theorem f32 : Forces5 32 193 := clone_step (k := 12) (f33 h46) (by norm_num) (by norm_num)
theorem f31 : Forces5 31 181 := clone_step (k := 11) (f32 h46) (by norm_num) (by norm_num)
theorem f30 : Forces5 30 169 := clone_step (k := 11) (f31 h46) (by norm_num) (by norm_num)
theorem f29 : Forces5 29 158 := clone_step (k := 10) (f30 h46) (by norm_num) (by norm_num)
theorem f28 : Forces5 28 147 := clone_step (k := 10) (f29 h46) (by norm_num) (by norm_num)
theorem f27 : Forces5 27 136 := clone_step (k := 10) (f28 h46) (by norm_num) (by norm_num)
theorem f26 : Forces5 26 126 := clone_step (k := 9) (f27 h46) (by norm_num) (by norm_num)
theorem f25 : Forces5 25 116 := clone_step (k := 9) (f26 h46) (by norm_num) (by norm_num)

end

end Erdos1011.Descent
