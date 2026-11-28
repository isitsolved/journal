import Mathlib

-- The instance for `∩` on finite sets needs a decidable equality. The files of the claimant
-- have the same command.
open scoped Classical

/-!
# Padding

The claim speaks about sets of size at most `k`.
The Lean theorem of the claimant speaks about sets of size exactly `k`.
This file proves that the second statement gives the first statement.
The proof is mine. It uses Mathlib only.
-/

namespace CheckPad

universe u

/-- Two instances of a decidable equality give the same intersection of finite sets. -/
theorem inter_congr {γ : Type*} (I I' : DecidableEq γ) (s t : Finset γ) :
    @Inter.inter (Finset γ) (@Finset.instInter γ I) s t =
      @Inter.inter (Finset γ) (@Finset.instInter γ I') s t :=
  congrArg (fun J => @Inter.inter (Finset γ) (@Finset.instInter γ J) s t) (Subsingleton.elim I I')

/-- From the statement for sets of size `k` to the statement for sets of size at most `k`. -/
theorem atMost_of_uniform {r : ℕ}
    (H : ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type (max u 0)) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card ≤ k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K := by
  classical
  obtain ⟨C, hC, h⟩ := H
  refine ⟨C, hC, fun k α F hF hlarge => ?_⟩
  -- Each member `x` of `F` gets `k - card x` private elements of the form `(i, x)`.
  let d (x : {x // x ∈ F}) : ℕ := k - (x : Finset α).card
  let priv (x : {x // x ∈ F}) : Finset (Fin k × {x // x ∈ F}) :=
    Finset.univ.image fun i : Fin (d x) => ((⟨i.1, Nat.lt_of_lt_of_le i.2 (Nat.sub_le _ _)⟩ : Fin k), x)
  have hpriv (x : {x // x ∈ F}) : (priv x).card = d x := by
    have hinj : Set.InjOn
        (fun i : Fin (d x) => ((⟨i.1, Nat.lt_of_lt_of_le i.2 (Nat.sub_le _ _)⟩ : Fin k), x))
        ((Finset.univ : Finset (Fin (d x))) : Set (Fin (d x))) := by
      intro a _ b _ hab
      exact Fin.val_injective (congrArg (fun p : Fin k × {x // x ∈ F} => (p.1 : ℕ)) hab)
    have h1 := Finset.card_image_iff.mpr hinj
    rw [h1, Finset.card_univ, Fintype.card_fin]
  let pad (x : {x // x ∈ F}) : Finset (α ⊕ Fin k × {x // x ∈ F}) :=
    (x : Finset α).disjSum (priv x)
  have hpad (x : {x // x ∈ F}) : (pad x).card = k := by
    show ((x : Finset α).disjSum (priv x)).card = k
    rw [Finset.card_disjSum, hpriv x]
    exact Nat.add_sub_cancel' (hF x.1 x.2)

  have hleft (x : {x // x ∈ F}) : (pad x).toLeft = (x : Finset α) := by
    have h : (x : Finset α).disjSum (priv x) = pad x := rfl
    exact (Finset.disjSum_eq_iff.mp h).1.symm
  have hpad_inj : Function.Injective (fun x : {x // x ∈ F} => pad x) := by
    intro x y h
    apply Subtype.ext
    have h2 := congrArg Finset.toLeft h
    rwa [hleft x, hleft y] at h2
  let F' : Finset (Finset (α ⊕ Fin k × {x // x ∈ F})) := F.attach.image pad
  have hF'card : F'.card = F.card := by
    show (F.attach.image pad).card = F.card
    rw [Finset.card_image_of_injective _ hpad_inj, Finset.card_attach]
  obtain ⟨G', hG', hcard, K', hK'⟩ :=
    h k _ F' (fun X hX => by
      obtain ⟨x, rfl⟩ : ∃ x : {x // x ∈ F}, pad x = X := by
        obtain ⟨x, hx, h2⟩ := Finset.mem_image.mp hX
        exact ⟨x, h2⟩
      exact hpad x)
      (by rw [hF'card]; exact hlarge)
  -- Each member of the padded sunflower has the form `pad x`.
  have hmem (X : Finset (α ⊕ Fin k × {x // x ∈ F})) (hX : X ∈ G') :
      ∃ x : {x // x ∈ F}, pad x = X := by
    obtain ⟨x, hx, hXp⟩ := Finset.mem_image.mp (hG' hX)
    exact ⟨x, hXp⟩
  have htoLeft (X : Finset (α ⊕ Fin k × {x // x ∈ F})) (hX : X ∈ G') : X.toLeft ∈ F := by
    obtain ⟨x, hx⟩ := hmem X hX
    have h1 : X.toLeft = (x : Finset α) := by
      rw [← hx]
      exact hleft x
    rw [h1]
    exact x.2
  have hinj : ∀ X ∈ G', ∀ Y ∈ G', X.toLeft = Y.toLeft → X = Y := by
    intro X hX Y hY h
    obtain ⟨x, hx⟩ := hmem X hX
    obtain ⟨y, hy⟩ := hmem Y hY
    have hx1 : (x : Finset α) = (y : Finset α) := by
      rw [← hleft x, ← hleft y, hx, hy]
      exact h
    rw [← hx, ← hy, Subtype.ext hx1]
  have hsun : ∀ A ∈ G'.image Finset.toLeft, ∀ B ∈ G'.image Finset.toLeft, A ≠ B →
      A ∩ B = K'.toLeft := by
    intro A hA B hB hne
    obtain ⟨X, hX, hAX⟩ := Finset.mem_image.mp hA
    obtain ⟨Y, hY, hBY⟩ := Finset.mem_image.mp hB
    have hXY : X ≠ Y := by
      intro h
      apply hne
      rw [← hAX, ← hBY, h]
    have h1 : X.toLeft ∩ Y.toLeft = (X ∩ Y).toLeft := by
      rw [Finset.toLeft_inter]
    -- The same kernel fact, with the instance for `∩` of this proof context.
    have hK2 : ∀ A ∈ G', ∀ B ∈ G', A ≠ B → A ∩ B = K' := fun A hA B hB h =>
      (inter_congr _ _ A B).trans (hK' A hA B hB h)
    have h2 : (X ∩ Y).toLeft = K'.toLeft := congrArg Finset.toLeft (hK2 X hX Y hY hXY)
    rw [← hAX, ← hBY]
    exact h1.trans h2
  refine ⟨G'.image Finset.toLeft, ?_, ?_, K'.toLeft, hsun⟩
  · intro A hA
    obtain ⟨X, hX, rfl⟩ := Finset.mem_image.mp hA
    exact htoLeft X hX
  · exact (Finset.card_image_of_injOn (s := G') (f := Finset.toLeft)
      fun X hX Y hY h => hinj X hX Y hY h).trans hcard

end CheckPad
