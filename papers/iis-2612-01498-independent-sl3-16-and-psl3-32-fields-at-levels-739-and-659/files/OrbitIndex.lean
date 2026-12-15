import Std
/-!
Arithmetic core for the low-field cases in TwoTori.md.
Only kernel reduction is used for the finite enumerations.
-/
set_option autoImplicit false
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
namespace OrbitIndex

def candidates (M step : Nat) : List Nat :=
  ((List.range (M / step + 1)).map fun k => k * step + 1).filter
    (fun j => M % j == 0)

theorem covered (M step j : Nat) (m : 0 < M) (_u : 0 < step)
    (divides : j ∣ M) (cong : j % step = 1) : j ∈ candidates M step := by
  have b := Nat.le_of_dvd m divides
  have c : j / step ≤ M / step := Nat.div_le_div_right b
  have e := Nat.div_add_mod j step
  rw [cong, Nat.mul_comm] at e
  apply List.mem_filter.mpr
  exact ⟨List.mem_map.mpr ⟨j / step, List.mem_range.mpr (by omega), e⟩,
         beq_iff_eq.mpr (Nat.mod_eq_zero_of_dvd divides)⟩

-- The modulus is c*w except for U4, where c alone suffices.
theorem L4 (j : Nat) (h : j ∣ 576) (k : j % 35 = 1) (normalizer : j ∣ 960) :
    j = 1 := by
  have e : candidates 576 35 = [1, 36] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simp at t
  rcases t with s|s
  · exact s
  · rw [s] at normalizer
    exact False.elim ((by decide : ¬(36 ∣ 960)) normalizer)

theorem U4 (j : Nat) (h : j ∣ 320) (k : j % 13 = 1) :
    j = 1 ∨ j = 40 := by
  have e : candidates 320 13 = [1, 40] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem L8 (j : Nat) (h : j ∣ 3584) (k : j % 657 = 1) : j = 1 := by
  have e : candidates 3584 657 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem U8 (j : Nat) (h : j ∣ 13824) (k : j % 133 = 1) : j = 1 := by
  have e : candidates 13824 133 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem L16 (j : Nat) (h : j ∣ 184320) (k : j % 1547 = 1) : j = 1 := by
  have e : candidates 184320 1547 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem U16 (j : Nat) (h : j ∣ 69632) (k : j % 3615 = 1) : j = 1 := by
  have e : candidates 69632 3615 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem L32 (j : Nat) (h : j ∣ 1015808) (k : j % 34881 = 1) : j = 1 := by
  have e : candidates 1015808 34881 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

theorem U32 (j : Nat) (h : j ∣ 3244032) (k : j % 10261 = 1) : j = 1 := by
  have e : candidates 3244032 10261 = [1] := by decide +kernel
  have t := covered _ _ _ (by decide) (by decide) h k
  rw [e] at t
  simpa using t

-- SU3(8): if the second torus meets K with index 3 then j = 115 mod 133.
theorem U8_partial (j : Nat) (h : j ∣ 41472) (k : j % 19 = 1)
    (l : j % 7 = 3) : False := by
  have e : ((List.range (41472 / 133 + 1)).map fun n => n * 133 + 115).filter
    (fun t => 41472 % t == 0) = [] := by decide +kernel
  have b := Nat.le_of_dvd (by decide : 0 < 41472) h
  have c : j / 133 ≤ 41472 / 133 := Nat.div_le_div_right b
  have z : j % 133 = 115 := by
    have a : ∀ t : Fin 133, t.val % 19 = 1 → t.val % 7 = 3 → t.val = 115 := by
      decide +kernel
    apply a ⟨j % 133, Nat.mod_lt _ (by decide)⟩
    · change j % 133 % 19 = 1
      rw [Nat.mod_mod_of_dvd _ (by decide : 19 ∣ 133), k]
    · change j % 133 % 7 = 3
      rw [Nat.mod_mod_of_dvd _ (by decide : 7 ∣ 133), l]
  have t := Nat.div_add_mod j 133
  rw [z, Nat.mul_comm] at t
  have f : j ∈ ([] : List Nat) := by
    rw [← e]
    exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨j / 133, List.mem_range.mpr (by omega), t⟩,
      beq_iff_eq.mpr (Nat.mod_eq_zero_of_dvd h)⟩
  simp at f

end OrbitIndex
