import Twist397
set_option autoImplicit false
open Line397Proof Matrix397 Hermitian397
namespace At397
def proj₁ (R : Mat → F → Prop) (x : Mat) := ∃ a, R x a

theorem from_two_polynomials {R : Mat → F → Prop} {m n : Mat}
    (unit : R I 1)
    (mul : ∀ {x y a b}, R x a → R y b → R (mm x y) (a*b))
    (bound : ∀ {x a}, R x a → D397 x ∧ mu11 a)
    (last : ∀ a, mu11 a → ∃ x, R x a)
    (hm : proj₁ R m) (hn : proj₁ R n)
    (first : Characteristic m a3 b3 d) (other : Characteristic n a13 b13 d) :
    proj₁ R=D397 ∧ projective (proj₁ R)=Ambient ∧ U397.num Ambient=1098471407616 ∧
    (∀ x a, R x a ↔ D397 x ∧ mu11 a) ∧ twisted R=Isometry := by
  have hc : Closed (proj₁ R) := by
    refine ⟨⟨1,unit⟩,?_⟩
    rintro x y ⟨a,u⟩ ⟨b,v⟩
    exact ⟨_,mul u v⟩
  have sub : ∀ x, proj₁ R x → D397 x := by
    rintro x ⟨a,h⟩
    exact (bound h).1
  obtain ⟨pg,ord⟩ := projective_full hc (fun x hx => (sub x hx).1) hm hn first other
  have full := full_lift hc sub hm hn first other
  have joint : Joint R := ⟨unit,mul,bound,by change ∀ x, D397 x → proj₁ R x;rw [full];exact fun _ hx => hx,last⟩
  exact ⟨full,pg,ord,fun _ _ => joint.product,joint.full_twist⟩
#print axioms from_two_polynomials
end At397
