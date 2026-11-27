import Mathlib.Combinatorics.SimpleGraph.Coloring
import Mathlib.Tactic.Cases
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.Copy
import Mathlib.Data.Nat.Lattice
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Basic definitions for Erdős Problem 550

This file sets up the basic objects used throughout the formalisation of
*A Resolution of Erdős Problem 550 on Tree versus Complete Multipartite
Ramsey Numbers* (E. Li).

We work with the standard graph-Ramsey-number convention: a red–blue colouring
of the complete graph `K_N` is modelled by a single simple graph `G` on `Fin N`
(the *red* graph), the *blue* graph being its complement `Gᶜ`.  A *red copy* of a
graph `J` is a graph-containment `J ⊑ G`, and a *blue copy* of `L` is
`L ⊑ Gᶜ`.

`SimpleGraph.IsContained` (notation `⊑`) is the (non-induced) subgraph-copy
relation from Mathlib.
-/

open SimpleGraph

namespace Erdos550

/-- The (two-colour) Ramsey number `R(J, L)`: the least `N` such that every
red–blue colouring of `K_N` (modelled by a red graph `G` on `Fin N`) contains a
red copy of `J` or a blue copy of `L`. -/
noncomputable def ramsey {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β) : ℕ :=
  sInf {N | ∀ G : SimpleGraph (Fin N), J ⊑ G ∨ L ⊑ Gᶜ}

/-- The set of `N` that "witness" `R(J,L)`: those `N` for which every colouring of
`K_N` already contains a red `J` or a blue `L`. -/
def RamseyGood {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β) : Set ℕ :=
  {N | ∀ G : SimpleGraph (Fin N), J ⊑ G ∨ L ⊑ Gᶜ}

/-- The complete multipartite graph `K_{m 0, …, m (k-1)}` whose `i`-th independent
class has order `m i`. -/
noncomputable def Kmult (k : ℕ) (m : Fin k → ℕ) :
    SimpleGraph ((i : Fin k) × Fin (m i)) :=
  completeMultipartiteGraph (fun i => Fin (m i))

/-- The complete bipartite graph `K_{a,b}`. -/
abbrev Kbip (a b : ℕ) : SimpleGraph (Fin a ⊕ Fin b) :=
  completeBipartiteGraph (Fin a) (Fin b)

/-- To bound a Ramsey number from above it suffices to exhibit a witness `N`. -/
theorem ramsey_le_of_mem {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β)
    {N : ℕ} (hN : N ∈ RamseyGood J L) : ramsey J L ≤ N :=
  Nat.sInf_le hN

/-- If the family of witnesses is nonempty, then `R(J,L)` is itself a witness:
every colouring of `K_{R(J,L)}` contains a red `J` or a blue `L`. -/
theorem ramsey_mem {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β)
    (hne : (RamseyGood J L).Nonempty) : ramsey J L ∈ RamseyGood J L :=
  Nat.sInf_mem hne

/-- Ramsey numbers against `Kmult k f` only depend on `f` (congruence under
function equality), avoiding dependent-type rewriting. -/
theorem ramsey_Kmult_congr {V : Type*} (T : SimpleGraph V) {k : ℕ}
    {f g : Fin k → ℕ} (h : f = g) : ramsey T (Kmult k f) = ramsey T (Kmult k g) := by
  subst h; rfl

end Erdos550

open SimpleGraph Finset
namespace Erdos550

/-- Ramsey numbers are invariant under isomorphism of the second graph. -/
theorem ramsey_iso {VT : Type*} (T : SimpleGraph VT) {α β : Type*}
    (J : SimpleGraph α) (J' : SimpleGraph β) (e : J ≃g J') :
    ramsey T J = ramsey T J' := by
  unfold ramsey
  congr 1
  ext N
  constructor <;> intro h G <;> rcases h G with h1 | h2
  · exact Or.inl h1
  · exact Or.inr ((show J' ⊑ J from ⟨e.symm.toCopy⟩).trans h2)
  · exact Or.inl h1
  · exact Or.inr ((show J ⊑ J' from ⟨e.toCopy⟩).trans h2)

/-
`Kmult 2 g` is isomorphic to the complete bipartite graph `K_{g0,g1}`.
-/
theorem Kmult2_iso_Kbip (g : Fin 2 → ℕ) : Nonempty (Kmult 2 g ≃g Kbip (g 0) (g 1)) := by
  refine' ⟨ _, _ ⟩;
  refine' Equiv.ofBijective ( fun x => match x with | ⟨ 0, x ⟩ => Sum.inl x | ⟨ 1, x ⟩ => Sum.inr x ) ⟨ fun x y h => _, fun x => _ ⟩;
  all_goals norm_num [ Kbip, Kmult ];
  · rcases x with ⟨ i, x ⟩ ; rcases y with ⟨ j, y ⟩ ; fin_cases i <;> fin_cases j <;> simp +decide at h ⊢; all_goals exact h;
  · cases x <;> aesop;
  · intro a b; rcases a with ⟨ i, a ⟩ ; rcases b with ⟨ j, b ⟩ ; fin_cases i <;> fin_cases j <;> simp +decide ;

/-
Reindexing the parts of a complete multipartite graph along an index
equivalence preserves the Ramsey number.
-/
theorem ramsey_Kmult_reindex {VT : Type*} (T : SimpleGraph VT) {k k' : ℕ}
    (e : Fin k ≃ Fin k') (m : Fin k → ℕ) (m' : Fin k' → ℕ)
    (h : ∀ i, m i = m' (e i)) :
    ramsey T (Kmult k m) = ramsey T (Kmult k' m') := by
  apply Erdos550.ramsey_iso;
  refine' ⟨ Equiv.sigmaCongr e _, _ ⟩;
  exact fun i => Fintype.equivOfCardEq ( by simp +decide [ h i ] );
  simp +decide [ Kmult, SimpleGraph.completeMultipartiteGraph ];
  simp +decide [ Equiv.sigmaCongr ]

/-- `R(T, Kmult 2 g) = R(T, K_{g0,g1})`. -/
theorem ramsey_Kmult2_Kbip {VT : Type*} (T : SimpleGraph VT) (g : Fin 2 → ℕ) :
    ramsey T (Kmult 2 g) = ramsey T (Kbip (g 0) (g 1)) := by
  obtain ⟨e⟩ := Kmult2_iso_Kbip g
  exact ramsey_iso T _ _ e

theorem ramsey_symm {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β) :
    ramsey J L = ramsey L J := by
  unfold ramsey;
  congr! 3;
  constructor <;> intro h G <;> specialize h Gᶜ <;> aesop

/-
**Finite Ramsey theorem (clique form).**  For all `s t`, there is `N` such
that every finite graph on `≥ N` vertices has a clique of size `s` in `G` or a
clique of size `t` in `Gᶜ`.
-/
set_option maxHeartbeats 1000000 in
theorem exists_ramsey (s t : ℕ) :
    ∃ N : ℕ, ∀ {V : Type} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) [DecidableRel G.Adj],
      N ≤ Fintype.card V →
      (∃ K : Finset V, G.IsClique ↑K ∧ s ≤ K.card) ∨
        (∃ K : Finset V, Gᶜ.IsClique ↑K ∧ t ≤ K.card) := by
  induction' s with s ih generalizing t;
  · exact ⟨ 0, fun { V } _ _ G _ h => Or.inl ⟨ ∅, by simp +decide ⟩ ⟩;
  · induction' t with t ih';
    · exact ⟨ 0, fun { V } _ _ G _ h => Or.inr ⟨ ∅, by simp +decide ⟩ ⟩;
    · obtain ⟨ N₁, hN₁ ⟩ := ih ( t + 1 ) ; obtain ⟨ N₂, hN₂ ⟩ := ih' ; use N₁ + N₂ + 1 ; intros V _ _ G _ hV ; by_cases h : ∃ v : V, ( Finset.card ( Finset.filter ( fun w => G.Adj v w ) Finset.univ ) ) ≥ N₁ <;> simp_all +decide [  ] ;
      · obtain ⟨ v, hv ⟩ := h; specialize hN₁ ( G.induce { w | G.Adj v w } ) ; simp_all +decide [ Fintype.card_subtype ] ;
        rcases hN₁ with ( ⟨ K, hK₁, hK₂ ⟩ | ⟨ K, hK₁, hK₂ ⟩ );
        · refine Or.inl ⟨ Finset.image ( fun x : { x // G.Adj v x } => x.val ) K ∪ { v }, ?_, ?_ ⟩ <;> simp_all +decide [ SimpleGraph.IsClique, Finset.card_image_of_injective, Function.Injective ];
          intro x hx y hy hxy; obtain ⟨ u, hu, rfl ⟩ := hx; obtain ⟨ v, hv, rfl ⟩ := hy; specialize hK₁ hu hv; aesop;
        · refine Or.inr ⟨ K.image Subtype.val, ?_, ?_ ⟩ <;> simp_all +decide [ SimpleGraph.IsIndepSet ];
          · exact fun x hx y hy hxy => by obtain ⟨ u, hu, rfl ⟩ := hx; obtain ⟨ v, hv, rfl ⟩ := hy; exact hK₁ hu hv ( by aesop ) ;
          · rwa [ Finset.card_image_of_injective _ Subtype.coe_injective ];
      · obtain ⟨ v, hv ⟩ : ∃ v : V, ( Finset.card ( Finset.filter ( fun w => w ≠ v ∧ ¬G.Adj v w ) Finset.univ ) ) ≥ N₂ := by
          have h_card : ∀ v : V, (Finset.card (Finset.filter (fun w => w ≠ v ∧ ¬G.Adj v w) Finset.univ)) = (Fintype.card V - 1) - (Finset.card (Finset.filter (fun w => G.Adj v w) Finset.univ)) := by
            intro v; rw [ show ( Finset.univ.filter fun w => w ≠ v ∧ ¬G.Adj v w ) = Finset.univ \ ( { v } ∪ Finset.filter ( fun w => G.Adj v w ) Finset.univ ) by ext w; by_cases hw : w = v <;> aesop ] ; simp +decide [ Finset.card_sdiff, Finset.card_univ ] ;
            rw [ Nat.sub_sub, add_comm ];
          exact ⟨ Classical.choose ( Finset.card_pos.mp ( pos_of_gt hV ) ), by rw [ h_card ] ; exact le_tsub_of_add_le_left <| le_tsub_of_add_le_left <| by linarith [ h ( Classical.choose ( Finset.card_pos.mp ( pos_of_gt hV ) ) ) ] ⟩;
        specialize hN₂ ( G.induce { w : V | w ≠ v ∧ ¬G.Adj v w } ) ?_ <;> simp_all +decide [ SimpleGraph.IsClique, SimpleGraph.IsIndepSet ];
        · rw [ Fintype.card_subtype ] ; aesop;
        · rcases hN₂ with ( ⟨ K, hK₁, hK₂ ⟩ | ⟨ K, hK₁, hK₂ ⟩ );
          · refine Or.inl ⟨ K.image Subtype.val, ?_, ?_ ⟩ <;> simp_all +decide [ Finset.card_image_of_injective, Function.Injective ];
            exact Set.Pairwise.image hK₁;
          · refine Or.inr ⟨ Insert.insert v ( Finset.image Subtype.val K ), ?_, ?_ ⟩ <;> simp_all +decide [ Finset.card_image_of_injective, Function.Injective ];
            simp_all +decide [ Set.Pairwise ];
            exact fun a ha₁ ha₂ ha₃ => by rwa [ SimpleGraph.adj_comm ] ;

/-
The Ramsey witness set is nonempty: a sufficiently large complete graph,
however 2-coloured, contains a red `J` or a blue `L`.
-/
theorem ramseyGood_nonempty {α β : Type} [Fintype α] [Fintype β]
    (J : SimpleGraph α) (L : SimpleGraph β) [DecidableRel J.Adj] [DecidableRel L.Adj] :
    (RamseyGood J L).Nonempty := by
  -- Obtain `⟨N, HN⟩ := exists_ramsey s t`.
  obtain ⟨N, HN⟩ := exists_ramsey (Fintype.card α) (Fintype.card β);
  refine' ⟨ N, fun G => _ ⟩;
  simp +zetaDelta at *;
  specialize HN G ( by simp );
  rcases HN with ( ⟨ K, hK₁, hK₂ ⟩ | ⟨ K, hK₁, hK₂ ⟩ );
  · -- Since $K$ is a clique in $G$ and $|K| \geq |α|$, there exists an injective function $f : α → K$.
    obtain ⟨f, hf_inj⟩ : ∃ f : α → K, Function.Injective f := by
      have := Fintype.truncEquivFin K;
      obtain ⟨ e ⟩ := Trunc.exists_rep this;
      exact ⟨ fun x => e.symm ( Fin.castLE ( by simpa using hK₂ ) ( Fintype.equivFin α x ) ), fun x y hxy => by simpa [ Fin.ext_iff ] using Fintype.equivFin α |>.injective <| Fin.castLE_injective _ <| e.symm.injective hxy ⟩;
    refine' Or.inl ⟨ _, _ ⟩;
    use fun x => f x |>.1;
    exact fun { a b } hab => hK₁ ( f a |>.2 ) ( f b |>.2 ) ( by simpa [ hf_inj.eq_iff ] using hab.ne );
    exact fun x y hxy => hf_inj <| Subtype.ext hxy;
  · -- Since $K$ is an independent set in $G$, it is a clique in $Gᶜ$.
    have hK_clique : Gᶜ.IsClique ↑K := by
      intro u hu v hv huv; specialize hK₁ hu hv; aesop;
    -- Since $K$ is a clique in $Gᶜ$, we can find an injection $f : β → K$.
    obtain ⟨f, hf⟩ : ∃ f : β → Fin N, Function.Injective f ∧ ∀ i, f i ∈ K := by
      have := Finset.exists_subset_card_eq hK₂;
      obtain ⟨ t, ht₁, ht₂ ⟩ := this;
      have := Finset.equivOfCardEq ( by aesop : Finset.card t = Fintype.card β );
      exact ⟨ fun i => this.symm ⟨ i, Finset.mem_univ i ⟩ |>.1, fun i j hij => by simpa [ Subtype.ext_iff ] using this.symm.injective ( Subtype.ext hij ), fun i => ht₁ <| this.symm ⟨ i, Finset.mem_univ i ⟩ |>.2 ⟩;
    refine' Or.inr ⟨ _, _ ⟩;
    use f;
    exact fun { a b } hab => hK_clique ( hf.2 a ) ( hf.2 b ) ( hf.1.ne hab.ne );
    exact hf.1


/-- The part projection colors the graph, and one vertex from each part gives a k-clique. -/
theorem desk_chromatic (k : ℕ) (m : Fin k → ℕ) (hm : ∀ i, 0 < m i) :
    (Kmult k m).chromaticNumber = k := by
  apply le_antisymm
  · exact Colorable.chromaticNumber_le ⟨Coloring.mk (fun v => v.1) (fun h => h)⟩
  · let choosePart : (⊤ : SimpleGraph (Fin k)) →g Kmult k m :=
      { toFun := fun i => ⟨i, ⟨0, hm i⟩⟩
        map_rel' := fun h => h }
    simpa only [chromaticNumber_top, Fintype.card_fin] using
      chromaticNumber_mono_of_hom choosePart

/-- The exact final arithmetic and part restriction in the k = 2 proof branch. -/
theorem desk_two {V : Type} (T : SimpleGraph V) (hk : 2 ≤ 2) (m : Fin 2 → ℕ)
    (hpos : 1 ≤ m (0 : Fin 2)) :
    ramsey T (Kmult 2 m) ≤ (2 - 1) * (ramsey T (Kmult 2 (fun j => m (Fin.castLE hk j))) - 1)
      + m ⟨0, by omega⟩ := by
  have hcast : (fun j => m (Fin.castLE hk j)) = m := by
    funext j; simp
  rw [ramsey_Kmult_congr T hcast]
  have h0 : 1 ≤ m ⟨0, by omega⟩ := hpos
  omega

#print axioms ramsey_symm
#print axioms ramsey_Kmult2_Kbip
#print axioms ramseyGood_nonempty
#print axioms desk_chromatic
#print axioms desk_two
end Erdos550
