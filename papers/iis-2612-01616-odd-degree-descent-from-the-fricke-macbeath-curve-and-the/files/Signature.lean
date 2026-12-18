import Std
namespace OddDegree
set_option autoImplicit false
set_option maxHeartbeats 9000000

theorem signature (a b c e d u v w k : Nat)
    (inv : a=1 ∨ a=3) (hd : d=2*k+1)
    (hb : b>0 → d=3*u) (hc : c>0 → d=7*v) (he : e>0 → d=9*w)
    (hyp : 252 < 63*a+84*b+108*c+112*e)
    (bound : d*(63*a+84*b+108*c+112*e-252) ≤ 189) :
    (a=1 ∧ b=1 ∧ c=1 ∧ e=0 ∧ (d=21 ∨ d=63)) ∨
    (a=1 ∧ b=1 ∧ c=0 ∧ e=1 ∧ (d=9 ∨ d=27)) ∨
    (a=1 ∧ b=0 ∧ c=2 ∧ e=0 ∧ d=7) ∨
    (a=1 ∧ b=3 ∧ c=0 ∧ e=0 ∧ d=3) ∨
    (a=3 ∧ b=1 ∧ c=0 ∧ e=0 ∧ (d=3 ∨ d=9)) := by
  let z := 63*a+84*b+108*c+112*e-252
  have sm : 3 ≤ d := by omega
  have f : 3*z ≤ 189 := Nat.le_trans (Nat.mul_le_mul_right z sm) bound
  have g : 0 < c → 7*z ≤ 189 := by
    intro h
    exact Nat.le_trans (Nat.mul_le_mul_right z (show 7 ≤ d by omega)) bound
  have h : 0 < e → 9*z ≤ 189 := by
    intro h
    exact Nat.le_trans (Nat.mul_le_mul_right z (show 9 ≤ d by omega)) bound
  have cases : (a=1 ∧ b=1 ∧ c=1 ∧ e=0) ∨ (a=1 ∧ b=1 ∧ c=0 ∧ e=1) ∨
      (a=1 ∧ b=0 ∧ c=2 ∧ e=0) ∨ (a=1 ∧ b=3 ∧ c=0 ∧ e=0) ∨ (a=3 ∧ b=1 ∧ c=0 ∧ e=0) := by
    clear bound hd hb hc he sm
    unfold z at *
    by_cases C : c=0
    · by_cases E : e=0
      · rcases inv with ha|ha
        · exact Or.inr (Or.inr (Or.inr (Or.inl (by omega))))
        · exact Or.inr (Or.inr (Or.inr (Or.inr (by omega))))
      · exact Or.inr (Or.inl (by omega))
    · by_cases B : b=0
      · exact Or.inr (Or.inr (Or.inl (by omega)))
      · exact Or.inl (by omega)
  change d*z ≤ 189 at bound
  clear g f h
  rcases cases with H|H|H|H|H
  · have V : z=3 := by unfold z; omega
    rw [V] at bound
    left; omega
  · have V : z=7 := by unfold z; omega
    rw [V] at bound
    right; left; omega
  · have V : z=27 := by unfold z; omega
    rw [V] at bound
    right; right; left; omega
  · have V : z=63 := by unfold z; omega
    rw [V] at bound
    right; right; right; left; omega
  · have V : z=21 := by unfold z; omega
    rw [V] at bound
    right; right; right; right; omega
#print axioms signature
end OddDegree
