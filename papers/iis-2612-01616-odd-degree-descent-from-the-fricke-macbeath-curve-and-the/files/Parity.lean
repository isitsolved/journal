import Std
namespace OddDegree
set_option autoImplicit false

theorem genus (b u v w y : Int)
    (h : y=1+252*(2*b-2)+126*u+168*v+216*w) : y%2=1 := by omega

theorem odd (m n y δ : Int) (hm : m%2=1) (hy : y%2=1)
    (hd : δ%2=0) (adj : δ=1+m*m+12*m-7*(n*n)-y) :
    n%2=1 := by
  have hm' : (m*m)%2=1 := by rw [Int.mul_emod, hm]; decide
  have hn' : (n*n)%2=1 := by omega
  by_cases he : n%2=1
  · exact he
  have ez : n%2=0 := by omega
  rw [Int.mul_emod, ez] at hn'
  simp at hn'

theorem localGenus (a b y : Nat)
    (hy : 43 ≤ y ∧ y ≤ 94) (h : y+503=126*a+168*b)
    (ha : a%2=1) : a=3 ∧ b=1 ∧ y=43 := by omega

theorem joint (m h : Nat) (he : m*h=9) :
    (m=1 ∧ h=9) ∨ (m=3 ∧ h=3) ∨ (m=9 ∧ h=1) := by
  have hm : m ≤ 9 := by
    have hh : h ≠ 0 := by intro z; rw [z] at he; simp at he
    calc
      m = m*1 := by omega
      _ ≤ m*h := Nat.mul_le_mul_left m (by omega)
      _ = 9 := he
  have c : m=0 ∨ m=1 ∨ m=2 ∨ m=3 ∨ m=4 ∨ m=5 ∨ m=6 ∨ m=7 ∨ m=8 ∨ m=9 := by omega
  obtain rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl := c <;> omega

theorem split (x : Int) (h : x%2=1) : ∃ k : Int, x^2=1+8*k := by
  have paired : (x/2*(x/2+1))%2=0 := by
    rw [Int.mul_emod]
    have h' : (x/2+1)%2=0 ∨ x/2%2=0 := by omega
    rcases h' with ha|ha <;> rw [ha] <;> simp
  refine ⟨x/2*(x/2+1)/2, ?_⟩
  have e : x = 2*(x/2)+1 := by omega
  have f : x/2*(x/2+1)=2*(x/2*(x/2+1)/2) := by omega
  grind

def count (p : Nat) (f : Int → Int → Int) : Nat :=
  ((List.range (p*p)).filter (fun i => (f (i/p:Nat) (i%p:Nat))%p == 0)).length+1
def top (x y : Int) := y^2-x^3-x^2+114*x+127
def tate (x y : Int) := y^2-19*x*y-100*y-x^3+100*x^2

theorem reductions : count 5 top=3 ∧ count 11 top=15 ∧ count 29 tate=21 := by
  decide +kernel

#print axioms genus
#print axioms odd
#print axioms localGenus
#print axioms joint
#print axioms split
#print axioms reductions
end OddDegree
