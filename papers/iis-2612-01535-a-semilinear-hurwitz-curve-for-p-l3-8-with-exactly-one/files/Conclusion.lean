import Bound
import Two
import Norm
set_option autoImplicit false
set_option maxHeartbeats 1500000
open Twist33 Common33
namespace Branch33

theorem local_three (a b y : Int) (hp : a.natAbs.Coprime b.natAbs)
    (e : hU a b*hW a b=y^2) :
    b%3 ≠ 0 ∧ (a-2*b)%3=0 := by
  have pm2 := primitive a b hp 2 (by decide)
  have pm3 := primitive a b hp 3 (by decide)
  have pm5 := primitive a b hp 5 (by decide)
  have u := two a b y pm2 e
  have un : hU a b ≠ 0 := by omega
  obtain ⟨d,r,s,hd,hu,hw⟩ := common _ _ _ un e (bound a b hp)
  rw [hu] at u
  rcases divisors hd (odd_part d r u) with h|h|h|h
  · exact condition3 a b (7*r) (7*s) pm3 (by grind) (by grind)
  · exact condition3 a b r s pm3 (by grind) (by grind)
  · exact (eliminate21 a b r s pm5 (by grind) (by grind)).elim
  · exact (eliminate21 a b (7*r) (7*s) pm5 (by grind) (by grind)).elim

def curve (a b : Int) : Int :=
  (2*b-a)*(3*a^11-30*a^10*b+96*a^9*b^2-36*a^8*b^3-370*a^7*b^4+
    816*a^6*b^5-716*a^5*b^6+132*a^4*b^7+219*a^3*b^8-594*a^2*b^9+
    324*a*b^10-216*b^11)

theorem homogeneous (a b : Int) : curve a b = hU a b*hW a b := by
  unfold curve hU hW hV
  grind

/-- On every primitive pair on the binary degree-twelve equation, the
associated norm conic has no integral solution primitive at three. -/
theorem obstruction (a b y : Int) (hp : a.natAbs.Coprime b.natAbs)
    (e : curve a b=y^2) :
    b%3 ≠ 0 ∧ (a-2*b)%3=0 ∧
    ¬ ∃ x v z : Int, (x%3≠0 ∨ v%3≠0 ∨ z%3≠0) ∧
      x^2+3*v^2 = 13176688*a*(a-4*b)*z^2 := by
  rw [homogeneous] at e
  obtain ⟨hb,ha⟩ := local_three a b y hp e
  exact ⟨hb,ha,nonsplit a b hb ha⟩

#print axioms local_three
#print axioms obstruction
end Branch33
