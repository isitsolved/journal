import Symmetry397
import JointDescent397
set_option autoImplicit false
set_option maxHeartbeats 9600000
open Line397Proof
open Hankel397 (Base M)
open Hecke397 (T31 T32 T131 T132)
namespace At397
variable {L : Type} [Lean.Grind.CommRing L] [Lean.Grind.IsCharP L 2]

def characterPower (j : Nat) := F.power (F.bar F.e) j
theorem character_at_primes : 5^182%397=3 ∧ 5^101%397=13 ∧
    characterPower 182=scalar 237 ∧ characterPower 101=scalar 237 := by decide +kernel

def local_match (e : Base L) (g : M L) (j : Nat) (t u : List Nat) :=
  ∃ x : W, x≠zero ∧ (∃ i, 0<i ∧ iter A i x=zero) ∧
    ∃ a b : F, operator t x=scale a x ∧ operator u x=scale b x ∧
      coefficients e g a b (characterPower j)

theorem local_iff {e : Base L} {g : M L} {j : Nat} {t u : List Nat} {a b : F}
    (ht : operator t v=scale a v) (hu : operator u v=scale b v) :
    local_match e g j t u ↔ coefficients e g a b (characterPower j) := by
  constructor
  · rintro ⟨x,nx,hx,p,q,tp,uq,k⟩
    obtain ⟨r,rfl⟩ := (simple_line _).mp hx
    have ep := scalar_faithful nx ((rescale (op_linear _) ht r).symm.trans tp)
    have eq := scalar_faithful nx ((rescale (op_linear _) hu r).symm.trans uq)
    rwa [ep,eq]
  · exact fun h => ⟨v,v_ne,⟨1,by decide,Av⟩,a,b,ht,hu,h⟩

theorem poly3 {e : Base L} {g : M L} :
    local_match e g 182 T31 T32 ↔ coefficients e g (scalar 368) (scalar 152) (scalar 237) := by
  rw [local_iff eigenvalues.1 eigenvalues.2.1,character_at_primes.2.2.1]

theorem poly13 {e : Base L} {g : M L} :
    local_match e g 101 T131 T132 ↔ coefficients e g (scalar 467) (scalar 485) (scalar 237) := by
  rw [local_iff eigenvalues.2.2.1 eigenvalues.2.2.2,character_at_primes.2.2.2]

structure MatchingFamily (e : Base L) (C : M L → Prop) (J : W → W) : Prop where
  nonzero : J v≠zero
  semi : ∀ a x, J (scale a x)=scale (F.bar a) (J x)
  swapped : Matches J (operator T32) (operator T31) (scalar 237)
  match_class : ∀ g, C g → ∃ (T U : W → W) (d : F),
    d*d*d=1 ∧ Compatible T ∧ Compatible U ∧ Matches J T U d ∧
    coefficients e g (eigen T) (eigen U) d

theorem from_operators (e : Base L) (inverse : ∀ a : L, a ≠ 0 → ∃ b : L, b*a=1)
    {S C : M L → Prop} {R : M L → F → Prop} {J : W → W} (grp : MatrixGroup S)
    (pairs : CharacterPairs S R) (coverage : covers C S) (input : MatchingFamily e C J)
    {Y X : M L} (sy : S Y) (sx : S X)
    (my : local_match e Y 182 T31 T32) (mx : local_match e X 101 T131 T132) :
    OnLine v (J v) ∧ joint_images e R S ∧ U397.num Hermitian397.Ambient=1098471407616 := by
  obtain ⟨line,relation⟩ := duality J input.nonzero input.semi input.swapped
  refine ⟨line,from_classes397 e inverse grp pairs coverage ?_ ?_ ?_ sy sx (poly3.mp my) (poly13.mp mx)⟩
  · intro g hg
    obtain ⟨T,_,_,_,_,_,_,c⟩ := input.match_class _ hg
    exact ⟨eigen T,c.1⟩
  · intro g hg
    obtain ⟨_,_,_,dd,_,_,_,c⟩ := input.match_class _ hg
    rw [c.2.2,←e.times,←e.times,dd,e.one]
  · intro g hg
    obtain ⟨T,U,d,_,ct,cu,h,c⟩ := input.match_class _ hg
    rw [c.1,c.2.1,c.2.2,relation T U d ct cu h,embeds_power,e.times]
#print axioms poly3
#print axioms poly13
#print axioms from_operators
end At397
