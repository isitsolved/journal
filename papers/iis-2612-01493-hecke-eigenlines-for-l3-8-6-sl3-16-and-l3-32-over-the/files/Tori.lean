import Std
set_option autoImplicit false
set_option maxHeartbeats 16000000
set_option maxRecDepth 8192
namespace Tori

-- Residue of a binary polynomial in the basis 1,t,...,t^(d-1).
def dbl (q f x : Nat) : Nat := if 2*x < q then 2*x else (2*x) ^^^ f
def times (q f x y : Nat) : Nat :=
  let u := dbl q f x
  let v := dbl q f u
  let w := dbl q f v
  (x*(y%2)) ^^^ (u*(y/2%2)) ^^^ (v*(y/4%2)) ^^^ (w*(y/8%2)) ^^^ (dbl q f w*(y/16%2))

-- Base-q digits of a polynomial in X of degree at most two.
def shift (q f a b z : Nat) : Nat :=
  let w := z / (q*q)
  w + q * ((z%q) ^^^ (times q f w b)) + q*q * ((z/q%q) ^^^ (times q f w a))
def sq (q f a b z : Nat) : Nat :=
  let t := shift q f a b
  let h := times q f (z/(q*q)) (z/(q*q))
  (times q f (z%q) (z%q)) ^^^ (q*q*(times q f (z/q%q) (z/q%q))) ^^^ (t (t (h*q*q)))
def xp (q f a b : Nat) : Nat → Nat
 | 0 => 1
 | n+1 =>
   let z := sq q f a b (xp q f a b ((n+1)/2))
   if (n+1)%2 == 1 then shift q f a b z else z
termination_by n => n
def hasOrder (q f a b n : Nat) (pr : List Nat) : Bool :=
  xp q f a b n == 1 && pr.all (fun r => xp q f a b (n/r) != 1)

def ok (q r s j u v : Nat) : Bool :=
  let A := q*q+q+1
  let B := q*q-1
  let g := q^3*B*(q^3-1)
  let h := g/j
  let x := h/(A*u)
  let y := h/(B*v)
  h%(A*u)==0 && h%(B*v)==0 && x%r==1 && y%s==1 &&
    (q != 8 || 72*x+56*y < h)
def indices (maxPow : Nat) (odd : List Nat) : List Nat :=
  (List.range (maxPow+1)).flatMap fun i => odd.map fun t => 2^i*t
def survivors (q r s : Nat) (ds : List Nat) : List Nat :=
  ds.filter fun j => [1,3].any fun u => [1,2].any fun v => ok q r s j u v
theorem eight : survivors 8 73 3 (indices 9 [1,7]) = [1] := by decide +kernel
theorem sixteen : survivors 16 91 17 (indices 12 [1,3,5,9,15,45]) = [1] := by decide +kernel
theorem thirtytwo : survivors 32 1057 33 (indices 15 [1,31]) = [1] := by decide +kernel

-- Generated section
-- Field polynomials and the simple factors of the binary characteristic polynomials.
def remStep (f q : Nat) (r bit : Nat) : Nat := (dbl q f r) ^^^ bit
def horner (f q : Nat) (bits : List Nat) : Nat :=
  bits.foldl (remStep f q) 0
def simple (f q : Nat) (bits deriv : List Nat) : Bool :=
  horner f q bits == 0 && horner f q deriv != 0
def irreducible (f q : Nat) : Bool :=
  let step := fun x => times q f x x
  let z := step (step 2)
  if q == 8 then step z == 2 && step 2 != 2 else
  if q == 16 then step (step z) == 2 && z != 2 else
  step (step (step z)) == 2 && step 2 != 2

theorem irr11 : irreducible 11 8 = true := by decide +kernel
#print axioms irr11
theorem chi_157_8 : simple 11 8
  [1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_157_8
theorem ord_157_8_3 : hasOrder 8 11 0 2 73 [73] = true := by decide +kernel
#print axioms ord_157_8_3
theorem der_157_8_3 : ((times 8 11 0 2 == 1) == false) = true := by decide +kernel
#print axioms der_157_8_3
theorem ord_157_8_5 : hasOrder 8 11 2 7 73 [73] = true := by decide +kernel
#print axioms ord_157_8_5
theorem der_157_8_5 : ((times 8 11 2 7 == 1) == false) = true := by decide +kernel
#print axioms der_157_8_5
theorem ord_157_8_7 : hasOrder 8 11 5 0 63 [3, 7] = true := by decide +kernel
#print axioms ord_157_8_7
theorem der_157_8_7 : ((times 8 11 5 0 == 1) == false) = true := by decide +kernel
#print axioms der_157_8_7
theorem ord_157_8_11 : hasOrder 8 11 5 2 14 [2, 7] = true := by decide +kernel
#print axioms ord_157_8_11
theorem der_157_8_11 : ((times 8 11 5 2 == 1) == true) = true := by decide +kernel
#print axioms der_157_8_11
theorem chi_223_8 : simple 11 8
  [1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_223_8
theorem ord_223_8_3 : hasOrder 8 11 6 4 63 [3, 7] = true := by decide +kernel
#print axioms ord_223_8_3
theorem der_223_8_3 : ((times 8 11 6 4 == 1) == false) = true := by decide +kernel
#print axioms der_223_8_3
theorem ord_223_8_5 : hasOrder 8 11 0 6 73 [73] = true := by decide +kernel
#print axioms ord_223_8_5
theorem der_223_8_5 : ((times 8 11 0 6 == 1) == false) = true := by decide +kernel
#print axioms der_223_8_5
theorem ord_223_8_7 : hasOrder 8 11 5 7 63 [3, 7] = true := by decide +kernel
#print axioms ord_223_8_7
theorem der_223_8_7 : ((times 8 11 5 7 == 1) == false) = true := by decide +kernel
#print axioms der_223_8_7
theorem irr13 : irreducible 13 8 = true := by decide +kernel
#print axioms irr13
theorem chi_271_8 : simple 13 8
  [1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_271_8
theorem ord_271_8_3 : hasOrder 8 13 6 4 73 [73] = true := by decide +kernel
#print axioms ord_271_8_3
theorem der_271_8_3 : ((times 8 13 6 4 == 1) == false) = true := by decide +kernel
#print axioms der_271_8_3
theorem ord_271_8_5 : hasOrder 8 13 0 5 73 [73] = true := by decide +kernel
#print axioms ord_271_8_5
theorem der_271_8_5 : ((times 8 13 0 5 == 1) == false) = true := by decide +kernel
#print axioms der_271_8_5
theorem ord_271_8_7 : hasOrder 8 13 4 2 63 [3, 7] = true := by decide +kernel
#print axioms ord_271_8_7
theorem der_271_8_7 : ((times 8 13 4 2 == 1) == false) = true := by decide +kernel
#print axioms der_271_8_7
theorem ord_271_8_11 : hasOrder 8 13 4 5 73 [73] = true := by decide +kernel
#print axioms ord_271_8_11
theorem der_271_8_11 : ((times 8 13 4 5 == 1) == false) = true := by decide +kernel
#print axioms der_271_8_11
theorem chi_461_8 : simple 13 8
  [1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_461_8
theorem ord_461_8_3 : hasOrder 8 13 5 7 14 [2, 7] = true := by decide +kernel
#print axioms ord_461_8_3
theorem der_461_8_3 : ((times 8 13 5 7 == 1) == true) = true := by decide +kernel
#print axioms der_461_8_3
theorem ord_461_8_5 : hasOrder 8 13 6 2 14 [2, 7] = true := by decide +kernel
#print axioms ord_461_8_5
theorem der_461_8_5 : ((times 8 13 6 2 == 1) == true) = true := by decide +kernel
#print axioms der_461_8_5
theorem ord_461_8_7 : hasOrder 8 13 5 0 73 [73] = true := by decide +kernel
#print axioms ord_461_8_7
theorem der_461_8_7 : ((times 8 13 5 0 == 1) == false) = true := by decide +kernel
#print axioms der_461_8_7
theorem ord_461_8_17 : hasOrder 8 13 3 6 63 [3, 7] = true := by decide +kernel
#print axioms ord_461_8_17
theorem der_461_8_17 : ((times 8 13 3 6 == 1) == false) = true := by decide +kernel
#print axioms der_461_8_17
theorem chi_479_8 : simple 11 8
  [1,0,1,0,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_479_8
theorem ord_479_8_3 : hasOrder 8 11 4 6 63 [3, 7] = true := by decide +kernel
#print axioms ord_479_8_3
theorem der_479_8_3 : ((times 8 11 4 6 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_3
theorem ord_479_8_5 : hasOrder 8 11 4 6 63 [3, 7] = true := by decide +kernel
#print axioms ord_479_8_5
theorem der_479_8_5 : ((times 8 11 4 6 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_5
theorem ord_479_8_7 : hasOrder 8 11 3 3 9 [3] = true := by decide +kernel
#print axioms ord_479_8_7
theorem der_479_8_7 : ((times 8 11 3 3 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_7
theorem ord_479_8_11 : hasOrder 8 11 0 0 3 [3] = true := by decide +kernel
#print axioms ord_479_8_11
theorem der_479_8_11 : ((times 8 11 0 0 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_11
theorem ord_479_8_17 : hasOrder 8 11 5 6 73 [73] = true := by decide +kernel
#print axioms ord_479_8_17
theorem der_479_8_17 : ((times 8 11 5 6 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_17
theorem ord_479_8_23 : hasOrder 8 11 4 6 63 [3, 7] = true := by decide +kernel
#print axioms ord_479_8_23
theorem der_479_8_23 : ((times 8 11 4 6 == 1) == false) = true := by decide +kernel
#print axioms der_479_8_23
theorem irr19 : irreducible 19 16 = true := by decide +kernel
#print axioms irr19
theorem chi_479_16 : simple 19 16
  [1,0,1,0,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_479_16
theorem ord_479_16_3 : hasOrder 16 19 15 13 15 [3, 5] = true := by decide +kernel
#print axioms ord_479_16_3
theorem der_479_16_3 : ((times 16 19 15 13 == 1) == false) = true := by decide +kernel
#print axioms der_479_16_3
theorem ord_479_16_5 : hasOrder 16 19 6 0 21 [3, 7] = true := by decide +kernel
#print axioms ord_479_16_5
theorem der_479_16_5 : ((times 16 19 6 0 == 1) == false) = true := by decide +kernel
#print axioms der_479_16_5
theorem ord_479_16_7 : hasOrder 16 19 4 13 30 [2, 3, 5] = true := by decide +kernel
#print axioms ord_479_16_7
theorem der_479_16_7 : ((times 16 19 4 13 == 1) == true) = true := by decide +kernel
#print axioms der_479_16_7
theorem ord_479_16_11 : hasOrder 16 19 14 6 273 [3, 7, 13] = true := by decide +kernel
#print axioms ord_479_16_11
theorem der_479_16_11 : ((times 16 19 14 6 == 1) == false) = true := by decide +kernel
#print axioms der_479_16_11
theorem ord_479_16_17 : hasOrder 16 19 9 11 273 [3, 7, 13] = true := by decide +kernel
#print axioms ord_479_16_17
theorem der_479_16_17 : ((times 16 19 9 11 == 1) == false) = true := by decide +kernel
#print axioms der_479_16_17
theorem ord_479_16_23 : hasOrder 16 19 0 8 255 [3, 5, 17] = true := by decide +kernel
#print axioms ord_479_16_23
theorem der_479_16_23 : ((times 16 19 0 8 == 1) == false) = true := by decide +kernel
#print axioms der_479_16_23
theorem irr61 : irreducible 61 32 = true := by decide +kernel
#print axioms irr61
theorem chi_523_32 : simple 61 32
  [1,1,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_523_32
theorem ord_523_32_3 : hasOrder 32 61 24 26 1023 [3, 11, 31] = true := by decide +kernel
#print axioms ord_523_32_3
theorem der_523_32_3 : ((times 32 61 24 26 == 1) == false) = true := by decide +kernel
#print axioms der_523_32_3
theorem ord_523_32_5 : hasOrder 32 61 3 17 1057 [7, 151] = true := by decide +kernel
#print axioms ord_523_32_5
theorem der_523_32_5 : ((times 32 61 3 17 == 1) == false) = true := by decide +kernel
#print axioms der_523_32_5
theorem chi_593_8 : simple 11 8
  [1,1,0,0,0,0,1,0,0,1,0,0,1,0,0,0,1,0,1,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,0,0,1,1,1,0,1,0,1,0,0,0,0,1,0,1,0,0,1,1,0,1,0,1,1,0,0,1,1,0,0,0,1,1,0,0,1,1,0,1,0,1,1,0,1,0,0,1,1,1,1,0,0,0,1,1,0,0,0,0,1,0,1,0,1,1,1,0,0,1,0,1,0,0,1,1,0,1,0,1,1,0,0,1,0,1,0,0,0,0,0,1,0,1,1,1,0,0,1,0,1,1,0,1,1,0,1,0,0,1,0,0,0,1,1,1,0,1,0,0,1,1,1,0,1,0,1,0,0,0,0,1,0,1,1,1,0,0,1,0,1,1,0,1,0,1,0,1,1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
  [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms chi_593_8
theorem ord_593_8_3 : hasOrder 8 11 4 2 63 [3, 7] = true := by decide +kernel
#print axioms ord_593_8_3
theorem der_593_8_3 : ((times 8 11 4 2 == 1) == false) = true := by decide +kernel
#print axioms der_593_8_3
theorem ord_593_8_5 : hasOrder 8 11 4 2 63 [3, 7] = true := by decide +kernel
#print axioms ord_593_8_5
theorem der_593_8_5 : ((times 8 11 4 2 == 1) == false) = true := by decide +kernel
#print axioms der_593_8_5
theorem ord_593_8_7 : hasOrder 8 11 3 5 63 [3, 7] = true := by decide +kernel
#print axioms ord_593_8_7
theorem der_593_8_7 : ((times 8 11 3 5 == 1) == false) = true := by decide +kernel
#print axioms der_593_8_7
theorem ord_593_8_19 : hasOrder 8 11 2 5 14 [2, 7] = true := by decide +kernel
#print axioms ord_593_8_19
theorem der_593_8_19 : ((times 8 11 2 5 == 1) == true) = true := by decide +kernel
#print axioms der_593_8_19
theorem ord_593_8_31 : hasOrder 8 11 4 1 73 [73] = true := by decide +kernel
#print axioms ord_593_8_31
theorem der_593_8_31 : ((times 8 11 4 1 == 1) == false) = true := by decide +kernel
#print axioms der_593_8_31
#print axioms eight
#print axioms sixteen
#print axioms thirtytwo
end Tori
