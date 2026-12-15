import LargeIndex
import OrbitIndex
set_option autoImplicit false
namespace TorusIndex

def dL (q : Nat) := Nat.gcd 3 (q-1)
def dU (q : Nat) := Nat.gcd 3 (q+1)
def cL (q : Nat) := (q^2+q+1) / dL q
def cU (q : Nat) := (q^2-q+1) / dU q
def mL (q : Nat) := q^3 * (q-1) * dL q
def mU (q : Nat) := q^3 * (q+1) * dU q
def stepL (q : Nat) := cL q * (q+1)
def stepU (q : Nat) := if q=4 then cU q else cU q * (q-1)

theorem one_or_three (x : Nat) : Nat.gcd 3 x = 1 ∨ Nat.gcd 3 x = 3 := by
  let d := Nat.gcd 3 x
  have h : d ∣ 3 := Nat.gcd_dvd_left 3 x
  have b := Nat.le_of_dvd (by decide : 0 < 3) h
  change d = 1 ∨ d = 3
  have f : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 := by omega
  rcases f with e | e | e | e
  · rw [e] at h; exact False.elim ((by decide : ¬ 0 ∣ 3) h)
  · exact Or.inl e
  · rw [e] at h; exact False.elim ((by decide : ¬ 2 ∣ 3) h)
  · exact Or.inr e

theorem cdL {q : Nat} (h : 2 ≤ q) : cL q * dL q = q^2+q+1 := by
  unfold cL
  apply Nat.div_mul_cancel
  have e : q^2+q+1 = (q-1)*(q+2)+3 := by
    have t : q-1+1=q := by omega
    grind
  rw [e]
  exact Nat.dvd_add (Nat.dvd_mul_right_of_dvd (Nat.gcd_dvd_right _ _) _)
    (Nat.gcd_dvd_left _ _)

theorem cdU {q : Nat} (h : 2 ≤ q) : cU q * dU q = q^2-q+1 := by
  unfold cU
  apply Nat.div_mul_cancel
  have e : q^2-q+1 = (q+1)*(q-2)+3 := by
    have t : q-2+2=q := by omega
    have eq : q^2 = (q+1)*(q-2)+q+2 := by grind
    omega
  rw [e]
  exact Nat.dvd_add (Nat.dvd_mul_right_of_dvd (Nat.gcd_dvd_right _ _) _)
    (Nat.gcd_dvd_left _ _)

theorem linear {f j : Nat} (hf : 2 ≤ f)
    (dv : j ∣ mL (2^f)) (mod : j % stepL (2^f) = 1)
    (normalizer : 2^f = 4 → j ∣ 960) : j = 1 := by
  by_cases h : 6 ≤ f
  · have hq : 64 ≤ 2^f := Nat.pow_le_pow_right (by decide : 0 < 2) h
    exact LargeIndex.linear hq (one_or_three _) (cdL (by omega)) dv mod
  have small : f=2 ∨ f=3 ∨ f=4 ∨ f=5 := by omega
  rcases small with rfl | rfl | rfl | rfl
  · exact OrbitIndex.L4 j dv mod (normalizer rfl)
  · exact OrbitIndex.L8 j dv mod
  · exact OrbitIndex.L16 j dv mod
  · exact OrbitIndex.L32 j dv mod

theorem unitary_candidates {f j : Nat} (hf : 2 ≤ f)
    (dv : j ∣ mU (2^f)) (mod : j % stepU (2^f) = 1) :
    j = 1 ∨ (2^f = 4 ∧ j = 40) := by
  by_cases h : 6 ≤ f
  · have hq : 64 ≤ 2^f := Nat.pow_le_pow_right (by decide : 0 < 2) h
    unfold stepU at mod
    rw [if_neg (show 2^f ≠ 4 by omega)] at mod
    exact Or.inl (LargeIndex.unitary hq (one_or_three _) (cdU (by omega)) dv mod)
  have small : f=2 ∨ f=3 ∨ f=4 ∨ f=5 := by omega
  rcases small with rfl | rfl | rfl | rfl
  · exact (OrbitIndex.U4 j dv mod).imp id (fun e => ⟨rfl,e⟩)
  · exact Or.inl (OrbitIndex.U8 j dv mod)
  · exact Or.inl (OrbitIndex.U16 j dv mod)
  · exact Or.inl (OrbitIndex.U32 j dv mod)

theorem unitary {f j : Nat} (hf : 2 ≤ f)
    (dv : j ∣ mU (2^f)) (mod : j % stepU (2^f) = 1)
    (fixed : 2^f = 4 → j = 40 → ∃ k : Nat, k ∣ 8 ∧ k % 5 = 8 % 5 ∧ k ∣ 300) :
    j = 1 := by
  rcases unitary_candidates hf dv mod with e | ⟨h, e⟩
  · exact e
  obtain ⟨k, a, b, c⟩ := fixed h e
  have eq : k = 3 ∨ k = 8 := by
    have lim := Nat.le_of_dvd (by decide : 0 < 8) a
    omega
  rcases eq with rfl | rfl
  · exact False.elim ((by decide : ¬ 3 ∣ 8) a)
  · exact False.elim ((by decide : ¬ 8 ∣ 300) c)

end TorusIndex
