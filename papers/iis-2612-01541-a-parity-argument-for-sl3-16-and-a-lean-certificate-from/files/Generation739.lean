import Tori739
set_option autoImplicit false
set_option maxHeartbeats 3000000
open Singer32
namespace At739
variable {P : Type} {D : Plane P} {H : (P → P) → Prop} {p : P} {L : P → Prop}

variable {G : (P → P) → Prop} {a b : P → P}

theorem order_91_85 (X : Plane16 D) (A : Action D G) (three : ThreeFix D G)
    (gen : Generated D G) (B : Action D H)
    (incl : ∀ f, H f → G f) (ha : H a) (hb : H b)
    (oa : pow a 91 = id) (n7 : ∀ p : P, pow a 7 p ≠ p) (n13 : ∀ p : P, pow a 13 p ≠ p)
    (ob : pow b 85 = id) (n5 : pow b 5 ≠ id) (n17 : pow b 17 ≠ id) :
    ∀ g, G g → H g := by
  obtain ⟨p,bp,free⟩ := point_five X A three (incl _ hb) ob n5
  have oc : pow (pow b 5) 17=id := by rw [iterate];exact ob
  have trans : ∀ q, ∃ f, H f ∧ f p=q := by
    refine transitive B X.size (pow_mem B ha 13) (pow_mem B ha 7) (pow_mem B hb 5)
      (by rw [iterate];exact oa) (by rw [iterate];exact oa) oc n13 n7 ?_
    intro x h
    exact unique_fixed17 X A three (pow_mem A (incl _ hb) 5) oc n5 h (fixed_pow bp 5)
  obtain ⟨rad,L,line,off,fix⟩ := homology17 X A (incl _ hb) ob n17 bp free
  have hh := pow_mem B hb 17
  have o5 : pow (pow b 17) 5=id := by rw [iterate];exact ob
  obtain ⟨t,ht,nt,rt,M,lm,mp,ft⟩ := first_elation X.toGeometry B trans line off
    (X.lineSize L line) (by decide) hh rad fix
  have all (w) (hw : G w) (ew : Elation D p w) : H w := by
    obtain ⟨rw',K,lk,kp,fw⟩ := ew
    obtain ⟨j,eq⟩ := rotate B (X.pencil p) (pow_mem B hb 5) oc (fixed_pow bp _) free lk kp M lm mp
    let u := pow (pow b 5) j
    have hu : H u := pow_mem B (pow_mem B hb 5) j
    obtain ⟨v,hv,i,r⟩ := inv_mem B hu
    have vp : v p=p := by
      have up : u p=p := fixed_pow (fixed_pow bp 5) j
      exact (congrArg v up).symm.trans (i p)
    have z := conjugate_flag A (incl _ hv) (incl _ hu) r i
      (show Flag D G p K w from ⟨hw,rw',fw⟩)
    change K ∘ u=M at eq
    rw [vp,eq] at z
    have yh := flag_filled X.toGeometry B line off hh rad o5 fix lm mp
      (show Flag D H p M t from ⟨ht,rt,ft⟩) nt X.lineSize A incl _ z
    exact untransport B hv hu r yh
  apply gen H B
  intro q w hw ew
  by_cases e : w=id
  · rw [e];exact identity_mem B ha
  obtain ⟨u,hu,rfl⟩ := trans q
  obtain ⟨v,hv,i,r⟩ := inv_mem B hu
  have z := (transfer A (incl _ hv) (incl _ hu) r i e ew).2
  rw [i] at z
  exact untransport B hv hu r (all _ (A.mul (incl _ hv) (A.mul hw (incl _ hu))) z)

#print axioms order_91_85
end At739
