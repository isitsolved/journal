import Std
set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace Orbit73

theorem pointHeight (t : Nat) (ht : t ≤ 36) :
    73*745383 + 1000*t^2 < 764*73000 := by
  have h : t*t ≤ 36*36 := Nat.mul_le_mul ht ht
  rw [Nat.pow_two]
  omega

theorem lineHeight : 8*745383 + 18250 < 5982*1000 := by decide +kernel
theorem rms : 5982*100^2 < 72*912^2 ∧ 764*100^2 < 9*922^2 ∧
    764*100^2 < 64*346^2 := by decide +kernel
theorem digits :
    146*1012^72*1022^9 < 3^176*100^81 ∧
    146*1012^72*446^64 < 3^244*100^136 ∧
    2*1012^73 < 3^176*100^73 := by decide +kernel

theorem uniqueLift (x y b m : Int) (hm : 2*b < m)
    (hx : -b ≤ x ∧ x ≤ b) (hy : -b ≤ y ∧ y ≤ b)
    (cong : m ∣ x-y) : x = y := by
  obtain ⟨k,h⟩ := cong
  have pos : 0 < m := by omega
  by_cases z : k = 0
  · rw [z, Int.mul_zero] at h
    omega
  by_cases s : 0 < k
  · have l := Int.mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (show 0 ≤ m by omega)
    rw [Int.mul_one] at l
    omega
  · have l := Int.mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (show 0 ≤ m by omega)
    rw [Int.mul_neg_one] at l
    omega

theorem order : (8^3-1)*(8^3-8)*(8^3-64) = 7*(512*9*49*73) ∧
    512*9*49*73 = 16482816 ∧ (3*16482816)%71 ≠ 0 := by decide +kernel

private theorem possibilities : ∀ i : Fin 7, 441 % (1+73*i.val) = 0 →
    i.val = 0 ∨ i.val = 2 := by decide +kernel

theorem sylow (n : Nat) (div : n ∣ 441) (rem : n%73 = 1) :
    n = 1 ∨ (n = 147 ∧ 49 ∣ n) := by
  have le := Nat.le_of_dvd (by decide : 0 < 441) div
  have eq := Nat.mod_add_div n 73
  rw [rem] at eq
  have ok := possibilities ⟨n/73,by omega⟩
  change 441%(1+73*(n/73)) = 0 → n/73 = 0 ∨ n/73 = 2 at ok
  rw [eq] at ok
  have z := ok (Nat.mod_eq_zero_of_dvd div)
  omega

theorem flagSize (d e : Nat) (hd : 1 ≤ d ∧ d ≤ 3) (he : e ≤ 6)
    (card : 2^e - 1 = 9*(2^d - 1)) : d = 3 ∧ e = 6 := by
  have h : ∀ i : Fin 4, ∀ j : Fin 7, 1 ≤ i.val →
      2^j.val - 1 = 9*(2^i.val-1) → i.val = 3 ∧ j.val = 6 := by decide +kernel
  exact h ⟨d,by omega⟩ ⟨e,by omega⟩ hd.1 card

def units : List Nat := [1,3,5,9,11,13,17,25]
def cover := units.flatMap fun u => (List.range 9).map (fun i => (u*2^i)%73)
theorem orientations : cover.Perm ((List.range 72).map (·+1)) := by decide +kernel
theorem dilation : (8^2)%73=64 ∧ (8^3)%73=1 ∧ 8%73 ≠ 1 := by decide +kernel

#print axioms pointHeight
#print axioms lineHeight
#print axioms rms
#print axioms digits
#print axioms uniqueLift
#print axioms order
#print axioms sylow
#print axioms flagSize
#print axioms orientations
#print axioms dilation
end Orbit73
