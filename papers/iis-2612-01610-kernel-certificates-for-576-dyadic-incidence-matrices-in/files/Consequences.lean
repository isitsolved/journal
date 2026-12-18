import FieldRanks
set_option autoImplicit false
set_option maxHeartbeats 32000000
set_option maxRecDepth 8192
namespace RankConsequences
open LocalRank LocalRank.Coordinates

def removed (k : Fin 144) (j : Fin 4) (v : Vector73) :=
  KSpan (tables[4*k.val+j.val]'(by have n := count; omega)) v ∧
  coordSum (units (4*k.val+j.val)) v = nilC

theorem uniqueSize {p : Vector73 → Prop} {a b : Nat}
    (u : SpanSize p a) (v : SpanSize p b) : a = b := by
  obtain ⟨l,hl,el,sl⟩ := u
  obtain ⟨r,hr,er,sr⟩ := v
  have h := ((List.perm_ext_iff_of_nodup hl hr).mpr
    (fun x => (el x).trans (er x).symm)).length_eq
  rw [sl,sr] at h
  rcases Nat.lt_trichotomy a b with h'|h'|h'
  · exact False.elim ((Nat.ne_of_lt (Nat.pow_lt_pow_right (a:=16384) (by decide) h')) h)
  · exact h'
  · exact False.elim ((Nat.ne_of_lt (Nat.pow_lt_pow_right (a:=16384) (by decide) h')) h.symm)

def forward (k : Fin 144) := if k.val < 16 then 21 else 20

theorem restrictedSize (k : Fin 144) (j : Fin 4) :
    SpanSize (removed k j) (if j.val%2 = 1 then 21 else forward k) := by
  have h := (all_field_ranks k j).2.2.2.2
  have q : (if k.val < 16 ∨ j.val % 2 = 1 then 22 else 21) - 1 =
      (if j.val%2 = 1 then 21 else forward k) := by
    unfold forward
    by_cases v : j.val % 2 = 1 <;> by_cases t : k.val < 16 <;> simp [v,t]
  rw [q] at h
  exact h

/-- Inputs identify the extreme elementary-divisor multiplicities
    with the exponents in the two finite span cardinalities. -/
theorem smith (k : Fin 144) (j : Fin 2) (w x y z : Nat)
    (dim : w+x+y+z=72) (det : x+2*y+3*z=108)
    (left : SpanSize (removed k ⟨2*j.val, by omega⟩) w)
    (right : SpanSize (removed k ⟨2*j.val+1, by omega⟩) z) :
    w=forward k ∧ z=21 ∧ x=(if k.val < 16 then 15 else 17) ∧
      y=(if k.val < 16 then 15 else 14) := by
  have a := uniqueSize left (restrictedSize k _)
  have b := uniqueSize right (restrictedSize k _)
  simp only [show (2*j.val)%2 ≠ 1 by omega, if_false] at a
  simp only [show (2*j.val+1)%2 = 1 by omega, if_true] at b
  unfold forward at *
  by_cases t : k.val < 16 <;> simp only [t,if_true,if_false] at * <;> omega

def profile (k : Fin 144) :=
  if k.val < 16 then 190 else if k.val < 48 then 222 else 226

def orbits (k : Fin 144) := if k.val < 48 then 6 else 4

theorem exponent (k : Fin 144) (v : Nat) (hv : SpanSize (removed k 2) v) :
    profile k + 2*(orbits k - 1 + v) = (if k.val < 16 then 242 else 272) := by
  have a : v = forward k := uniqueSize hv (restrictedSize k 2)
  rw [a]
  unfold profile orbits forward
  by_cases h : k.val < 16
  · simp [h,show k.val < 48 by omega]
  · by_cases s : k.val < 48 <;> simp [h,s]

def fits (b t : Nat) (e : List Nat) : Bool :=
  ((List.range 72).map (·+2)).all fun j =>
    let d := 1 + (e.filter (· < j)).length
    decide (4*b^j*73^(73-j) < (2^d*3^t)^2*j^j*(73-j)^(73-j))

/-- The lists are the cumulative sums of the decreasing orbit sizes. -/
def costs (s b t u : Nat) (pt ln : List Nat) : Prop :=
  9493^72*73*2^s*157^32 < (1000*b)^72 ∧
  fits b t pt = true ∧ fits (2*b) u ln = true

theorem small : costs 242 980 87 109 [16,32,48,64,72,73] [64,66,68,70,72,73] := by
  unfold costs
  decide +kernel
theorem middle : costs 272 1308 96 118 [16,32,48,64,72,73] [64,66,68,70,72,73] := by
  unfold costs
  decide +kernel
theorem large : costs 272 1308 97 119 [32,64,72,73] [64,68,72,73] := by
  unfold costs
  decide +kernel

theorem allCosts (k : Fin 144) (v : Nat) (hv : SpanSize (removed k 2) v) :
    costs (profile k + 2*(orbits k - 1 + v))
      (if k.val < 16 then 980 else 1308)
      (if k.val < 16 then 87 else if k.val < 48 then 96 else 97)
      (if k.val < 16 then 109 else if k.val < 48 then 118 else 119)
      (if k.val < 48 then [16,32,48,64,72,73] else [32,64,72,73])
      (if k.val < 48 then [64,66,68,70,72,73] else [64,68,72,73]) := by
  rw [exponent k v hv]
  by_cases h : k.val < 16
  · simpa only [h,show k.val < 48 by omega, if_true] using small
  · by_cases s : k.val < 48
    · simpa only [h,s,if_false,if_true] using middle
    · simpa only [h,s,if_false] using large

#print axioms restrictedSize
#print axioms smith
#print axioms exponent
#print axioms allCosts
end RankConsequences
