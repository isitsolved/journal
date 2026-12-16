import Over157
set_option autoImplicit false
set_option maxHeartbeats 6000000
open Fano8 (F Mat SL)
open Hankel157
open LineProof (W operator v col coord eigenvalues)
open Hecke157 (directOutput direct_output calc31 calc32 calc71 calc72)
namespace At157
universe u

variable {L : Type} [Lean.Grind.CommRing L] {G : Type u} [One G] [Mul G]

/-- Compatibility on the scalar extension of the computed line.
The scalar in this equation can be any element of L. -/
def OnLift (e : Base L) (c : List Nat) (a : L) :=
  ∀ i, e.ι (operator c v i) = a * e.ι (v i)

theorem read_scalar {e : Base L} {c : List Nat} {a : L} (h : OnLift e c a) :
    a = e.ι (operator c v col) := by
  have t := h col
  rw [coord,e.one] at t
  grind

theorem computed_scalar {e : Base L} {c : List Nat} {a : L} {b : F}
    (h : OnLift e c a) (k : operator c v = LineProof.scale b v) :
    a = e.ι b := by
  rw [read_scalar h,k]
  simp only [LineProof.scale,coord,e.times,e.one]
  grind

def LocalData (e : Base L) (m : M L) (p : Nat) :=
  OnLift e (directOutput p 1) (trace m) ∧
  OnLift e (directOutput p 2) (second m) ∧ det m=1

theorem three_input {e : Base L} {m : M L} (h : LocalData e m 3) : Match e m 0 2 := by
  refine ⟨computed_scalar h.1 ?_,computed_scalar h.2.1 ?_,h.2.2.trans e.one.symm⟩
  · rw [direct_output,Hecke157.output,calc31]
    exact eigenvalues.1
  · rw [direct_output,Hecke157.output,calc32]
    exact eigenvalues.2.1

theorem seven_input {e : Base L} {m : M L} (h : LocalData e m 7) : Match e m 5 0 := by
  refine ⟨computed_scalar h.1 ?_,computed_scalar h.2.1 ?_,h.2.2.trans e.one.symm⟩
  · rw [direct_output,Hecke157.output,calc71]
    exact eigenvalues.2.2.1
  · rw [direct_output,Hecke157.output,calc72]
    exact eigenvalues.2.2.2

/-- Only the finite consequence of density is needed. The indexing set P
may, for example, be the good primes outside a fixed finite set. -/
def CoversClasses {P : Type} (ρ : G → M L) (f : P → G) :=
  ∀ g, ∃ p, ∃ a b : M L, mul b a = unit ∧ ρ g = mul a (mul (ρ (f p)) b)

omit [One G] [Mul G] in
theorem traces_from_classes {P : Type} {e : Base L} {ρ : G → M L} {f : P → G}
    (cover : CoversClasses ρ f)
    (eig : ∀ p, ∃ c, OnLift e c (trace (ρ (f p)))) :
    ∀ g, over e (trace (ρ g)) := by
  intro g
  obtain ⟨p,a,b,i,k⟩ := cover g
  obtain ⟨c,h⟩ := eig p
  refine ⟨operator c v col,?_⟩
  rw [k,←mul_assoc,trace_swap _ b,←mul_assoc b a (ρ (f p)),i,unit_mul]
  exact read_scalar h

variable [Lean.Grind.IsCharP L 2]

theorem frobenius_image (e : Base L) (inv : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {ρ : G → M L} (h : OverRep ρ)
    {P : Type} {f : P → G} (cover : CoversClasses ρ f)
    (eig : ∀ p, ∃ c, OnLift e c (trace (ρ (f p))))
    (x y : G) (a : LocalData e (ρ x) 3) (b : LocalData e (ρ y) 7) :
    ∃ B D : M L, mul D B=unit ∧ mul B D=unit ∧
      ∀ z, (∃ g, mul D (mul (normalizeOver (ρ g)) B)=z) ↔
        ∃ m : Mat, SL m ∧ liftMat e m=z :=
  normalized_image e inv h (traces_from_classes cover eig) x y (three_input a) (seven_input b)

#print axioms frobenius_image

theorem unnormalized_image (e : Base L) (inv : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {ρ : G → M L} (h : OverRep ρ)
    {P : Type} {f : P → G} (cover : CoversClasses ρ f)
    (operators : P → List Nat)
    (eig : ∀ p, OnLift e (operators p) (trace (ρ (f p))))
    (detOne : ∀ p, det (ρ (f p))=1)
    (x y : G) (a : LocalData e (ρ x) 3) (b : LocalData e (ρ y) 7) :
    ∃ B D : M L, mul D B=unit ∧ mul B D=unit ∧
      ∀ z, (∃ g, mul D (mul (ρ g) B)=z) ↔
        ∃ m : Mat, SL m ∧ liftMat e m=z := by
  have ds (g : G) : det (ρ g)=1 := by
    obtain ⟨p,r,s,i,k⟩ := cover g
    rw [k,←mul_assoc,det_swap _ s,←mul_assoc,i,unit_mul,detOne]
  obtain ⟨B,D,l,r,w⟩ := frobenius_image e inv h cover (fun p => ⟨operators p,eig p⟩) x y a b
  refine ⟨B,D,l,r,?_⟩
  have fixed (g : G) : normalizeOver (ρ g)=ρ g := by
    have o : (1:L)*1=1 := by grind
    rw [normalizeOver,ds,o,scale_one]
  simp only [fixed] at w
  exact w

#print axioms unnormalized_image
end At157
