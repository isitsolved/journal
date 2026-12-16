import Combined397
import Level397
set_option autoImplicit false
set_option maxHeartbeats 9600000
open Line397Proof Hankel397
namespace At397

variable {L : Type} [Lean.Grind.CommRing L]

structure CharacterPairs (S : M L → Prop) (R : M L → F → Prop) : Prop where
  identity : R unit 1
  product : ∀ {g h a b}, R g a → R h b → R (mul g h) (a*b)
  bound : ∀ {g a}, R g a → S g ∧ mu11 a
  matrix : ∀ g, S g → ∃ a, R g a
  character : ∀ a, mu11 a → ∃ g, R g a

def afterBaseChange (e : Base L) (R : M L → F → Prop) (B D : M L)
    (m : Matrix397.Mat) (a : F) :=
  ∃ g, R g a ∧ mul D (mul g B)=liftMat e m

def joint_images (e : Base L) (R : M L → F → Prop) (S : M L → Prop) :=
  ∃ B D : M L, mul D B=unit ∧ mul B D=unit ∧
    (∀ z, (∃ g, S g ∧ mul D (mul g B)=z) ↔
      ∃ m, D397 m ∧ liftMat e m=z) ∧
    (∀ m a, afterBaseChange e R B D m a ↔ D397 m ∧ mu11 a) ∧
    (∀ z, (∃ g a, R g a ∧ mul D (mul (scale (e.ι a) g) B)=z) ↔
      ∃ m, Hermitian397.Isometry m ∧ liftMat e m=z)

theorem lift_diagonal (e : Base L) (a : F) :
    liftMat e (Matrix397.diag a)=scale (e.ι a) unit := by
  apply mat_ext <;> apply vec_ext <;>
    simp only [liftMat,liftVec,Matrix397.diag,scale,sm,unit,e.zero] <;> grind

theorem joint_change (e : Base L) {S : M L → Prop} {R : M L → F → Prop}
    (pairs : CharacterPairs S R) (h : conjugate_image e S) : joint_images e R S := by
  obtain ⟨B,D,l,r,eq⟩ := h
  have act {g a} (u : R g a) : ∃ m, D397 m ∧ mul D (mul g B)=liftMat e m := by
    obtain ⟨m,hm,f⟩ := (eq _).mp ⟨_,(pairs.bound u).1,rfl⟩
    exact ⟨_,hm,f.symm⟩
  have j : Joint (afterBaseChange e R B D) := by
    constructor
    · exact ⟨_,pairs.identity,by rw [unit_mul,l,lift_unit]⟩
    · rintro x y a b ⟨g,u,f⟩ ⟨k,v,q⟩
      refine ⟨_,pairs.product u v,?_⟩
      rw [lift_mul,←f,←q,mul_assoc D (mul g B),mul_assoc g B,←mul_assoc B D,r,unit_mul,mul_assoc g k]
    · rintro x a ⟨g,u,f⟩
      obtain ⟨m,hm,q⟩ := act u
      have z := lift_inj e (f.symm.trans q)
      exact ⟨z.symm ▸ hm,(pairs.bound u).2⟩
    · intro m hm
      obtain ⟨g,hg,f⟩ := (eq _).mpr ⟨_,hm,rfl⟩
      obtain ⟨a,u⟩ := pairs.matrix _ hg
      exact ⟨a,_,u,f⟩
    · intro a ha
      obtain ⟨g,u⟩ := pairs.character a ha
      obtain ⟨m,_,q⟩ := act u
      exact ⟨_,_,u,q⟩
  refine ⟨B,D,l,r,eq,fun _ _ => j.product,?_⟩
  have move (g : M L) (a : F) (m : Matrix397.Mat) (f : mul D (mul g B)=liftMat e m) :
      mul D (mul (scale (e.ι a) g) B)=liftMat e (Matrix397.mm (Matrix397.diag a) m) := by
    rw [scale_mul,mul_scale,f,lift_mul,lift_diagonal,scale_mul,unit_mul]
  intro z
  rw [←j.full_twist]
  constructor
  · rintro ⟨g,a,u,rfl⟩
    obtain ⟨m,_,f⟩ := act u
    exact ⟨_,⟨m,a,⟨g,u,f⟩,rfl⟩,(move _ _ _ f).symm⟩
  · rintro ⟨_,⟨m,a,⟨g,u,f⟩,rfl⟩,rfl⟩
    exact ⟨g,a,u,move _ _ _ f⟩

variable [Lean.Grind.IsCharP L 2]

theorem level397_twist (e : Base L) (inverse : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {S : M L → Prop} {R : M L → F → Prop} (grp : MatrixGroup S)
    (pairs : CharacterPairs S R) (traces : ∀ g, S g → over e (trace g))
    (cube : ∀ g, S g → det g*det g*det g=1)
    (dual : ∀ g, S g → second g=det g*raising (trace g) 32)
    {Y X : M L} (sy : S Y) (sx : S X)
    (cy : coefficients e Y (scalar 368) (scalar 152) (scalar 237))
    (cx : coefficients e X (scalar 467) (scalar 485) (scalar 237)) :
    joint_images e R S ∧ U397.num Hermitian397.Ambient=1098471407616 := by
  obtain ⟨h,n⟩ := level397 e inverse grp traces cube dual sy sx cy cx
  exact ⟨joint_change e pairs h,n⟩

#print axioms level397_twist

def covers (C S : M L → Prop) :=
  ∀ g, S g → ∃ h P Q, C h ∧ mul P Q=unit ∧ mul Q P=unit ∧ mul Q (mul h P)=g

theorem class_data {C S : M L → Prop} (coverage : covers C S) (g : M L) (hg : S g) :
    ∃ h, C h ∧ trace g=trace h ∧ second g=second h ∧ det g=det h := by
  obtain ⟨h,P,Q,u,pq,_,rfl⟩ := coverage _ hg
  refine ⟨h,u,?_,?_,?_⟩
  · rw [trace_swap Q, mul_assoc,pq,mul_unit]
  · rw [second_swap Q, mul_assoc,pq,mul_unit]
  · rw [det_swap Q, mul_assoc,pq,mul_unit]

theorem from_classes397 (e : Base L) (inverse : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {S C : M L → Prop} {R : M L → F → Prop} (grp : MatrixGroup S)
    (pairs : CharacterPairs S R) (coverage : covers C S)
    (traces : ∀ g, C g → over e (trace g))
    (cube : ∀ g, C g → det g*det g*det g=1)
    (dual : ∀ g, C g → second g=det g*raising (trace g) 32)
    {Y X : M L} (sy : S Y) (sx : S X)
    (cy : coefficients e Y (scalar 368) (scalar 152) (scalar 237))
    (cx : coefficients e X (scalar 467) (scalar 485) (scalar 237)) :
    joint_images e R S ∧ U397.num Hermitian397.Ambient=1098471407616 := by
  refine level397_twist e inverse grp pairs ?_ ?_ ?_ sy sx cy cx
  · intro g hg
    obtain ⟨h,ch,t,_,_⟩ := class_data coverage _ hg
    rw [t]
    exact traces _ ch
  · intro g hg
    obtain ⟨h,ch,_,_,d⟩ := class_data coverage _ hg
    rw [d]
    exact cube _ ch
  · intro g hg
    obtain ⟨h,ch,t,s,d⟩ := class_data coverage _ hg
    rw [t,s,d]
    exact dual _ ch

#print axioms from_classes397
end At397
