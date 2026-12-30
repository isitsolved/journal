import Mathlib

open Finset
open scoped Classical

namespace Erdos1011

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

lemma clone_sum {n : ℕ} (G : SimpleGraph (Fin n)) (v : Fin n) :
    ∑ x, (G.comap (Fin.cons v id : Fin (n + 1) → Fin n)).degree x =
      ∑ x, G.degree x + 2 * G.degree v := by
  have h : ∑ x, (if G.Adj x v then 1 else 0) = G.degree v := by
    rw [degree_sum]
    simp only [G.adj_comm]
  have hdeg : ∀ x, (G.comap (Fin.cons v id : Fin (n + 1) → Fin n)).degree x =
      ∑ y, if (G.comap (Fin.cons v id : Fin (n + 1) → Fin n)).Adj x y then 1 else 0 :=
    fun x => by
      rw [← SimpleGraph.card_neighborFinset_eq_degree,
          SimpleGraph.neighborFinset_eq_filter, Finset.card_filter]
  simp_rw [hdeg, SimpleGraph.comap_adj, Fin.sum_univ_succ,
    Fin.cons_zero, Fin.cons_succ, id, SimpleGraph.irrefl, if_false,
    Finset.sum_add_distrib]
  simp_rw [degree_sum] at h ⊢
  omega

theorem lift_46_45 (h46 : Forces5 46 406) : Forces5 45 388 := by
  intro G hT hC
  by_contra hlt
  push Not at hlt
  obtain ⟨v, hv⟩ : ∃ v, 18 ≤ G.degree v := by
    by_contra hno
    push Not at hno
    have hs : ∑ v, G.degree v ≤ ∑ _v : Fin 45, 17 :=
      Finset.sum_le_sum fun v _ => Nat.le_of_lt_succ (hno v)
    simp at hs
    omega
  have key := h46 (G.comap (Fin.cons v id : Fin 46 → Fin 45))
    (fun a b c hab hbc hac => hT _ _ _ hab hbc hac)
    (fun ⟨C⟩ => hC ⟨C.comp ⟨Fin.succ, fun {a b} hab => by simpa using hab⟩⟩)
  have hsub : ∑ x : Fin 46, (G.comap (Fin.cons v id : Fin 46 → Fin 45)).degree x =
      ∑ x, G.degree x + 2 * G.degree v := clone_sum G v
  have hkey_eq : ∑ x : Fin 46, (G.comap (Fin.cons v id : Fin 46 → Fin 45)).degree x < 2 * 406 := by
    convert key
  omega

end Erdos1011
