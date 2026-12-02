import DoubleBroom
import Mathlib.Combinatorics.SimpleGraph.Acyclic

namespace DoubleBroom

variable {A B k : ℕ}

private abbrev EdgeIndex (A B k : ℕ) := Fin A ⊕ (Fin k ⊕ Fin B)

private def edgeCode : EdgeIndex A B k → Sym2 (Vertex A B k)
  | .inl i => s(left i, spine 0)
  | .inr (.inl j) => s(spine j.castSucc, spine j.succ)
  | .inr (.inr i) => s(right i, spine (Fin.last k))

private theorem edge_spine_ordered (i j : Fin (k+1)) (h : i.val+1=j.val) :
    ∃ e : EdgeIndex A B k, edgeCode e = s(spine i, spine j) := by
  have hj := j.isLt
  let t : Fin k := ⟨i.val, by omega⟩
  have h₁ : t.castSucc = i := Fin.ext rfl
  have h₂ : t.succ = j := Fin.ext h
  exact ⟨.inr (.inl t), by simp [edgeCode, h₁, h₂]⟩

private theorem code_swap {x y : Vertex A B k} :
    (∃ e : EdgeIndex A B k, edgeCode e = s(x,y)) →
    (∃ e : EdgeIndex A B k, edgeCode e = s(y,x)) := by
  rintro ⟨e, he⟩
  exact ⟨e, he.trans (Sym2.eq_swap ..)⟩

private theorem edge_left_spine (i : Fin A) (j : Fin (k+1))
    (h : route (left i : Vertex A B k) (spine j) = 1) :
    ∃ e : EdgeIndex A B k, edgeCode e = s(left i, spine j) := by
  rw [route_left_spine] at h
  have hj : j = 0 := Fin.ext (by change j.val = 0; omega)
  exact ⟨.inl i, by simp [edgeCode, hj]⟩

private theorem edge_right_spine (i : Fin B) (j : Fin (k+1))
    (h : route (right i : Vertex A B k) (spine j) = 1) :
    ∃ e : EdgeIndex A B k, edgeCode e = s(right i, spine j) := by
  rw [route_right_spine] at h
  have ht := j.isLt
  have hj : j = Fin.last k := Fin.ext (by change j.val = k; omega)
  exact ⟨.inr (.inr i), by simp [edgeCode, hj]⟩

private theorem edge_has_code (x y : Vertex A B k) (h : (graph A B k).Adj x y) :
    ∃ e : EdgeIndex A B k, edgeCode e = s(x,y) := by
  change route x y = 1 at h
  rcases x with i | (i | i) <;> rcases y with j | (j | j)
  · change route (left i : Vertex A B k) (left j) = 1 at h
    rw [route_left] at h
    split at h <;> omega
  · exact edge_left_spine i j h
  · change route (left i : Vertex A B k) (right j) = 1 at h
    rw [route_left_right] at h
    omega
  · exact code_swap (edge_left_spine j i ((route_comm _ _) ▸ h))
  · change route (spine i : Vertex A B k) (spine j) = 1 at h
    rw [route_spine, Nat.dist] at h
    by_cases he : i.val < j.val
    · exact edge_spine_ordered i j (by omega)
    · exact code_swap (edge_spine_ordered j i (by omega))
  · exact code_swap (edge_right_spine j i ((route_comm _ _) ▸ h))
  · change route (right i : Vertex A B k) (left j) = 1 at h
    rw [route_comm, route_left_right] at h
    omega
  · exact edge_right_spine i j h
  · change route (right i : Vertex A B k) (right j) = 1 at h
    rw [route_right] at h
    split at h <;> omega

/-- Every double broom, including the degenerate zero-length spine, is a tree. -/
theorem isTree (A B k : ℕ) : (graph A B k).IsTree := by
  classical
  refine SimpleGraph.isTree_iff_connected_and_card.mpr ⟨connected A B k, ?_⟩
  have hle := (connected A B k).card_vert_le_card_edgeSet_add_one
  apply Nat.le_antisymm _ hle
  let f : EdgeIndex A B k → Sym2 (Vertex A B k) := edgeCode
  have he : (graph A B k).edgeFinset ⊆ Finset.univ.image f := by
    intro e he
    induction e using Sym2.inductionOn with
    | hf x y =>
      have hxy : (graph A B k).Adj x y := (SimpleGraph.mem_edgeFinset.mp he)
      obtain ⟨j, hj⟩ := edge_has_code x y hxy
      exact Finset.mem_image.mpr ⟨j, Finset.mem_univ _, hj⟩
  have he' := (Finset.card_le_card he).trans Finset.card_image_le
  rw [Nat.card_eq_fintype_card, ← SimpleGraph.edgeFinset_card]
  simp [Vertex, EdgeIndex] at he' ⊢
  omega

end DoubleBroom

