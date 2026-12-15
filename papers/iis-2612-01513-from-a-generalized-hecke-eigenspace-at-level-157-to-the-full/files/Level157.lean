import CalculatedImage
import ExactQuotient
import DirectImage
set_option autoImplicit false

open Fano8 LineProof
open Hecke157 (InSpan image sectionVec exact_presentation)
namespace At157

universe u

/-- All conclusions about the quotient and the line are unconditional.
Only the final image implication calls for two local compatibilities. -/
theorem finite_certificate :
    Hecke157.allMatrices = true ∧
    (∀ x : Nat, x < 2^3201 →
      (InSpan x ↔ image x = 0) ∧
      (image x < 2^54 ∧ InSpan (x ^^^ sectionVec (image x))) ∧
      (∀ y : Nat, y < 2^54 → (InSpan (x ^^^ sectionVec y) ↔ image x = y))) ∧
    (∀ x : W, (∃ n, 0 < n ∧ iter directShift n x = zero) ↔ OnLine v x) ∧
    (∀ {G : Type u} [One G] [Mul G] {ρ : G → Mat}, Multiplicative ρ →
      ∀ a b : G, DirectMatches (ρ a) 3 → DirectMatches (ρ b) 7 →
      ExactOrder (ρ a) 73 ∧ ExactOrder (ρ b) 63 ∧
      (rangeOf ρ = SL ∨ rangeOf ρ = GL) ∧
      Rep (normalized ∘ ρ) ∧ rangeOf (normalized ∘ ρ) = SL) := by
  refine ⟨Hecke157.checked_matrices, exact_presentation, direct_line, ?_⟩
  intro G _ _ ρ h a b fa fb
  have ha := (match_three _).mp ((direct_matches _ _).mp fa)
  have hb := (match_seven _).mp ((direct_matches _ _).mp fb)
  have sa := special_of_characteristic ((at_three _).mp ha)
  have sb := special_of_characteristic ((at_seven _).mp hb)
  have ord := orders_at sa sb ha hb
  exact ⟨ord.1, ord.2, direct_image h a b fa fb⟩

end At157
#print axioms At157.finite_certificate
