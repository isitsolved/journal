import Level223
import Bridge223
set_option autoImplicit false
set_option exponentiation.threshold 5000
open Line223Proof
open Hankel223 (M Base)
open Hecke223 (output T31 T32 T51 T52 FullSpan rankRow sectionVec)
namespace At223

/-- All statements through the generalized line are unconditional.
The last implication specifies the exact comparison and local data needed
to identify the full image over any extension of the coefficient field. -/
theorem certificate :
    (∀ x : Nat,
      (FullSpan x ↔ x < 2^4332 ∧ Hecke223.image x=0) ∧
      (FullSpan x ↔ ∃ y, y<2^(2*2125) ∧ rankRow y=x ∧ ∀ z, rankRow z=x → y=z) ∧
      (x<2^4332 →
        Hecke223.image x < 2^82 ∧ FullSpan (x ^^^ sectionVec (Hecke223.image x)) ∧
        ∀ y, y<2^82 → (FullSpan (x ^^^ sectionVec y) ↔ Hecke223.image x=y))) ∧
    (output 3 1=some T31 ∧ output 3 2=some T32 ∧ output 5 1=some T51 ∧ output 5 2=some T52) ∧
    v ≠ zero ∧ (∀ u : W, (∃ i, 0<i ∧ iter directShift i u=zero) ↔ OnLine v u) ∧
    (∀ {L : Type} [Lean.Grind.CommRing L] [Lean.Grind.IsCharP L 2]
      (e : Base L) (S : M L → Prop) (J : W → W) (X Y : M L),
      (∀ a : L, a ≠ 0 → ∃ b : L, b*a=1) →
      Input e S J → S X → S Y → local_match e X 3 → local_match e Y 5 →
      OnLine v (J v) ∧ conjugate_image e S ∧ Unital.num Hermitian223.Ambient=5515776) := by
  obtain ⟨_,q,_,_,ops,nv,line,_,_⟩ := finite_certificate
  refine ⟨q,ops,nv,line,?_⟩
  intro L _ _ e S J X Y inv h hx hy x y
  exact from_operators inv h hx hy x y

#print axioms certificate
end At223
