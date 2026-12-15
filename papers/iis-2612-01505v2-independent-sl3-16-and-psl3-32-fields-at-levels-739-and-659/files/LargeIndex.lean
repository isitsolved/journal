import Std
/-! Unbounded arithmetic index bounds for the two-torus criterion. -/
set_option autoImplicit false
set_option maxHeartbeats 2000000
namespace LargeIndex

theorem bounds {q v c w t d j r : Nat} (hq : 64 ≤ q)
    (hv : v+1 = q) (hw : v ≤ w) (ht : t ≤ q+1)
    (hd : d = 1 ∨ d = 3) (hc : q*v ≤ c*d)
    (hM : q^3 * t * d = j*r) (hj : c*w ≤ j) :
    21*q ≤ c ∧ r < 10*q := by
  have hc3 : q*v ≤ c*3 := Nat.le_trans hc (Nat.mul_le_mul_left c (by omega))
  have top : 21*q ≤ c := by
    have e := Nat.le_trans (Nat.mul_le_mul_left q (show 63 ≤ v by omega)) hc3
    omega
  refine ⟨top, ?_⟩
  have ine : 9*q*(q+1) < 10*v*v := by
    have h := Nat.mul_le_mul_left v (show 63 ≤ v by omega)
    have a : 9*q*(q+1) = 9*(v*v) + 27*v + 18 := by grind
    have b : 10*v*v = 10*(v*v) := by grind
    omega
  have strict := Nat.mul_lt_mul_of_pos_left ine (show 0 < q*q from Nat.mul_pos
    (by omega) (by omega))
  apply Nat.lt_of_not_ge
  intro hr
  have h : q*q * (10*v*v) ≤ q*q * (9*q*(q+1)) := by
    calc
      q*q * (10*v*v) = q*v * v * (10*q) := by grind
      _ ≤ c*3 * w * r := Nat.mul_le_mul (Nat.mul_le_mul hc3 hw) hr
      _ = c*w*r*3 := by grind
      _ ≤ j*r*3 := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hj)
      _ = q^3*t*d*3 := by rw [hM]
      _ ≤ q^3*(q+1)*3*3 := Nat.mul_le_mul_right _
        (Nat.mul_le_mul (Nat.mul_le_mul_left _ ht) (by omega))
      _ = q*q * (9*q*(q+1)) := by grind
  exact Nat.not_le_of_lt strict h

theorem step {j c w : Nat} (cong : j % (c*w) = 1) (ne : j ≠ 1) :
    c*w ≤ j := by
  apply Nat.le_of_not_gt
  intro lt
  exact ne ((Nat.mod_eq_of_lt lt).symm.trans cong)

theorem mod_reduction {j c w : Nat} (cong : j % (c*w) = 1) (r : Nat) :
    (j*r)%c = r%c := by
  have e := Nat.div_add_mod j (c*w)
  rw [cong] at e
  have red : j*r = r + c*(w*(j/(c*w))*r) := by
    calc
      j*r = (c*w*(j/(c*w))+1)*r := by rw [e]
      _ = r + c*(w*(j/(c*w))*r) := by grind
  rw [red, Nat.add_mul_mod_self_left]

theorem mod_reduction_add {j c w : Nat} (cong : j % (c*w) = 1)
    (r x : Nat) : (j*r+x)%c = (r+x)%c := by
  rw [Nat.add_mod, mod_reduction cong, ← Nat.add_mod]


/-- Linear case. The hypotheses do not require that q is a prime power. -/
theorem linear {q d c j : Nat} (hq : 64 ≤ q) (hd : d=1 ∨ d=3)
    (hc : c*d = q^2+q+1) (divides : j ∣ q^3*(q-1)*d)
    (cong : j % (c*(q+1)) = 1) : j = 1 := by
  let v := q-1
  have hv : v+1 = q := Nat.sub_add_cancel (by omega)
  obtain ⟨r, hr⟩ := divides
  change q^3*v*d = j*r at hr
  by_cases ne : j = 1
  · exact ne
  have clo : q*v ≤ c*d := by
    have e : q^2+q+1 = q*v+2*q+1 := by grind
    omega
  obtain ⟨hc0, hr0⟩ := bounds hq hv (show v ≤ q+1 by omega)
    (show v ≤ q+1 by omega) hd clo hr (step cong ne)
  have small : v*d < c := by rcases hd with h|h <;> rw [h] <;> omega
  have e : q^3 = c*d*v + 1 := by rw [hc]; grind
  have eq : r = v*d := by
    calc
      r = r%c := (Nat.mod_eq_of_lt (by omega)).symm
      _ = (j*r)%c := (mod_reduction cong r).symm
      _ = (v*d + c*(d*v*v*d))%c := by rw [← hr, e]; grind
      _ = v*d := by rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt small]
  have jp : j = q^3 := by
    apply Nat.eq_of_mul_eq_mul_right (show 0 < v*d from Nat.mul_pos
      (by omega) (by omega))
    rw [← eq, ← hr, eq, Nat.mul_assoc]
  have mh : j % (q+1) = 1 := by
    rw [← Nat.mod_mod_of_dvd j (Nat.dvd_mul_left (q+1) c), cong,
        Nat.mod_eq_of_lt (by omega)]
  have rem : (j+1) % (q+1) = 0 := by
    have k : j+1 = (q+1)*(q*v+1) := by rw [jp]; grind
    rw [k, Nat.mul_mod_right]
  rw [Nat.add_mod, mh, Nat.mod_eq_of_lt (show 1 < q+1 by omega),
      Nat.mod_eq_of_lt (show 1+1 < q+1 by omega)] at rem
  contradiction

/-- Unitary case, expressed with natural subtraction. -/
theorem unitary {q d c j : Nat} (hq : 64 ≤ q) (hd : d=1 ∨ d=3)
    (hc : c*d = q^2-q+1) (divides : j ∣ q^3*(q+1)*d)
    (cong : j % (c*(q-1)) = 1) : j = 1 := by
  let v := q-1
  have hv : v+1 = q := Nat.sub_add_cancel (by omega)
  obtain ⟨r, hr⟩ := divides
  by_cases ne : j = 1
  · exact ne
  have cp : c*d = q*v+1 := by
    have e : q^2 = q*v+q := by grind
    omega
  obtain ⟨hc0, hr0⟩ := bounds hq hv (Nat.le_refl v)
    (Nat.le_refl (q+1)) hd (by omega) hr (step cong ne)
  have small : r + (q+1)*d < c := by rcases hd with h|h <;> rw [h] <;> omega
  have e : q^3+1 = c*d*(q+1) := by rw [cp]; grind
  have eq : r + (q+1)*d = 0 := by
    calc
      r + (q+1)*d = (r+(q+1)*d)%c := (Nat.mod_eq_of_lt small).symm
      _ = (j*r+(q+1)*d)%c := (mod_reduction_add cong r _).symm
      _ = ((q^3+1)*(q+1)*d)%c := by rw [← hr]; grind
      _ = (c*(d*(q+1)*(q+1)*d))%c := by rw [e]; grind
      _ = 0 := Nat.mul_mod_right _ _
  rcases hd with h|h <;> rw [h] at eq <;> omega

end LargeIndex


