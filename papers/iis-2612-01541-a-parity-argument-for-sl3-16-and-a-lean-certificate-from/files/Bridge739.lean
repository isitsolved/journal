import Packed739
import Over739
set_option autoImplicit false
set_option maxHeartbeats 6000000
open Fano16 (F Mat SL)
open Hankel739 Hecke739 Packed739
open Line739Proof (W v zero iter OnLine)
namespace At739
universe u
variable {L : Type} [Lean.Grind.CommRing L] {G : Type u} [One G] [Mul G]

def Compatible (e : Base L) (m : M L) (T U : Nat) :=
  ∃ x : W, x≠zero ∧ (∃ i, 0<i ∧ iter directA i x=zero) ∧
  ∃ a b : F, op T x=Line739Proof.scale a x ∧ op U x=Line739Proof.scale b x ∧
    Characteristic m (e.ι a) (e.ι b) 1

theorem at_three {e : Base L} {m : M L} (c : Compatible e m codeT31 codeT32) :
    Match e m 8 6 := by
  obtain ⟨x,nx,hx,a,b,h,k,w⟩ := c
  have t := selected nx hx values.1 h
  have u := selected nx hx values.2.1 k
  unfold Match
  rw [t,u,e.one]
  exact w

theorem at_eleven {e : Base L} {m : M L} (c : Compatible e m codeT111 codeT112) :
    Match e m 2 7 := by
  obtain ⟨x,nx,hx,a,b,h,k,w⟩ := c
  have t := selected nx hx values.2.2.1 h
  have u := selected nx hx values.2.2.2 k
  unfold Match
  rw [t,u,e.one]
  exact w

def Covers {P : Type} (ρ : G → M L) (f : P → G) :=
  ∀ g, ∃ p, ∃ a b : M L, mul b a=unit ∧ ρ g=mul a (mul (ρ (f p)) b)

variable [Lean.Grind.IsCharP L 2]

theorem from_operators (e : Base L) (inv : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {ρ : G → M L} (h : OverRep ρ)
    {P : Type} {f : P → G} (cover : Covers ρ f)
    (tr : ∀ p, over e (trace (ρ (f p)))) (de : ∀ p, det (ρ (f p))=1)
    (x y : G) (a : Compatible e (ρ x) codeT31 codeT32)
    (b : Compatible e (ρ y) codeT111 codeT112) :
    (∀ z : W, (∃ i, 0<i ∧ iter directA i z=zero) ↔ OnLine v z) ∧
    ∃ B D : M L, ∃ t : M L → Mat, Descent e (valuesOf ρ) B D t ∧
      rangeOf (t ∘ ρ)=SL ∧
      ∀ z, (∃ g, mul D (mul (ρ g) B)=z) ↔ ∃ m : Mat, SL m ∧ liftMat e m=z := by
  refine ⟨isolated,linear_image e inv h ?_ ?_ x y (at_three a) (at_eleven b)⟩
  · intro g
    obtain ⟨p,r,s,i,k⟩ := cover g
    rw [k,←mul_assoc,trace_swap _ s,←mul_assoc,i,unit_mul]
    exact tr p
  · intro g
    obtain ⟨p,r,s,i,k⟩ := cover g
    rw [k,←mul_assoc,det_swap _ s,←mul_assoc,i,unit_mul]
    exact de p

#print axioms from_operators
end At739
