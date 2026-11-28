import Mathlib.Data.Finset.Sum
import Mathlib.Data.Finset.Card

open scoped Classical

namespace SunflowerReplay

universe u

/-- The uniform sunflower bound implies the same bound for sets of size at most
`k`, with the same base `C`. The hypothesis quantifies over every ground type. -/
theorem atMost_of_uniform (r C : ℕ)
    (uniform : ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K)
    (k : ℕ) (α : Type u) (F : Finset (Finset α))
    (hsize : ∀ A ∈ F, A.card ≤ k) (hlarge : C ^ k < F.card) :
    ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
      ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K := by
  classical
  let pad (A : Finset α) := A.disjSum (Finset.range (k - A.card))
  have unpad (A : Finset α) : (pad A).toLeft = A := Finset.toLeft_disjSum ..
  have pad_injective : Function.Injective pad := by
    intro A B hab
    simpa only [unpad] using congrArg Finset.toLeft hab
  have uniform_size : ∀ X ∈ F.image pad, X.card = k := by
    intro X hx
    obtain ⟨A, hA, rfl⟩ := Finset.mem_image.mp hx
    simpa only [pad, Finset.card_disjSum, Finset.card_range] using
      Nat.add_sub_of_le (hsize A hA)
  have large_image : C ^ k < (F.image pad).card := by
    rwa [Finset.card_image_of_injective F pad_injective]
  obtain ⟨G, hG, hcard, K, hcore⟩ :=
    uniform k (α ⊕ ℕ) (F.image pad) uniform_size large_image
  have restore (X) (hx : X ∈ G) : pad X.toLeft = X := by
    obtain ⟨A, _, rfl⟩ := Finset.mem_image.mp (hG hx)
    rw [unpad]
  refine ⟨G.image Finset.toLeft, ?_, ?_, K.toLeft, ?_⟩
  · intro A ha
    obtain ⟨X, hx, rfl⟩ := Finset.mem_image.mp ha
    obtain ⟨A, hA, rfl⟩ := Finset.mem_image.mp (hG hx)
    rwa [unpad]
  · rw [Finset.card_image_of_injOn, hcard]
    intro X hx Y hy hxy
    simpa only [restore X hx, restore Y hy] using congrArg pad hxy
  · intro A ha B hb hab
    obtain ⟨X, hx, rfl⟩ := Finset.mem_image.mp ha
    obtain ⟨Y, hy, rfl⟩ := Finset.mem_image.mp hb
    have hxy : X ≠ Y := fun e => hab (congrArg Finset.toLeft e)
    ext x
    have hm := Finset.ext_iff.mp (hcore X hx Y hy hxy) (.inl x)
    simpa only [Finset.mem_inter, Finset.mem_toLeft] using hm

#print axioms atMost_of_uniform

end SunflowerReplay
