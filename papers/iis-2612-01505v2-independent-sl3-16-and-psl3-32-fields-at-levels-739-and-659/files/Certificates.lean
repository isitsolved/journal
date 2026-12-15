import Std
set_option autoImplicit false
set_option maxHeartbeats 16000000
set_option maxRecDepth 8192
namespace Certificates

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

-- Arithmetic adapted from Tori.lean (iis:2612.01493).
-- X^n is scalar exactly when nonzero and of degree zero in the cubic basis.
def scalar (q z : Nat) : Bool := 0 < z && z < q

def hasProjectiveOrder (q f a b n : Nat) (pr : List Nat) : Bool :=
  scalar q (xp q f a b n) && pr.all (fun r => !(scalar q (xp q f a b (n/r))))

-- Simultaneous Horner evaluation for the polynomial and its formal derivative.
def simple (q f : Nat) (bits : List Nat) : Bool :=
  let step := fun (t : Nat × Nat) (bit : Nat) =>
    ((dbl q f t.1) ^^^ bit, (dbl q f t.2) ^^^ t.1)
  let v := bits.foldl step (0,0)
  v.1 == 0 && v.2 != 0

def irreducible (f q : Nat) : Bool :=
  let step := fun x => times q f x x
  let z := step (step 2)
  if q == 16 then step (step z) == 2 && z != 2 else
  q == 32 && step (step (step z)) == 2 && step 2 != 2

theorem field_59 : irreducible 59 32 = true := by decide +kernel
theorem chi_659 : simple 32 59
  [1,1,0,1,1,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
theorem separable_659_3 : (times 32 59 30 28 != 1) = true := by decide +kernel
theorem order_659_3 : hasOrder 32 59 30 28 1023 [3, 11, 31] = true := by decide +kernel
theorem projective_659_3 : hasProjectiveOrder 32 59 30 28 1023 [3, 11, 31] = true := by decide +kernel
theorem separable_659_5 : (times 32 59 4 2 != 1) = true := by decide +kernel
theorem order_659_5 : hasOrder 32 59 4 2 1023 [3, 11, 31] = true := by decide +kernel
theorem projective_659_5 : hasProjectiveOrder 32 59 4 2 1023 [3, 11, 31] = true := by decide +kernel
theorem separable_659_11 : (times 32 59 1 18 != 1) = true := by decide +kernel
theorem order_659_11 : hasOrder 32 59 1 18 1057 [7, 151] = true := by decide +kernel
theorem projective_659_11 : hasProjectiveOrder 32 59 1 18 1057 [7, 151] = true := by decide +kernel
theorem field_61 : irreducible 61 32 = true := by decide +kernel
theorem chi_523 : simple 32 61
  [1,1,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
theorem separable_523_5 : (times 32 61 3 17 != 1) = true := by decide +kernel
theorem order_523_5 : hasOrder 32 61 3 17 1057 [7, 151] = true := by decide +kernel
theorem projective_523_5 : hasProjectiveOrder 32 61 3 17 1057 [7, 151] = true := by decide +kernel
theorem field_19 : irreducible 19 16 = true := by decide +kernel
theorem chi_739 : simple 16 19
  [1,0,0,0,1,0,1,1,1,0,0,0,1,0,1,1,1,0,1,0,1,0,1,1,0,1,0,0,0,1,1,1,0,1,0,0,0,1,1,1,0,1,0,0,1,1,1,1,1,1,1,1,1,1,0,1,1,1,0,1,1,0,0,1,1,1,1,0,1,0,0,0,1,1,1,1,0,1,1,1,0,1,1,0,1,1,1,1,1,0,0,1,0,0,1,0,0,1,1,0,1,0,1,1,1,1,1,0,0,1,1,0,1,0,0,1,1,1,1,0,1,0,1,0,0,1,0,1,1,0,0,0,1,1,1,1,0,1,0,1,1,1,1,0,0,0,1,0,1,1,1,0,1,0,1,0,1,1,0,1,0,0,0,1,0,1,1,1,1,0,1,0,0,0,0,1,1,1,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,0,1,1,0,0,1,1,1,0,0,1,0,1,0,1,0,1,1,0,1,0,0,0,1,0,1,0,1,0,0,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
theorem separable_739_3 : (times 16 19 8 6 != 1) = true := by decide +kernel
theorem order_739_3 : hasOrder 16 19 8 6 273 [3, 7, 13] = true := by decide +kernel
theorem projective_739_3 : hasProjectiveOrder 16 19 8 6 91 [7, 13] = true := by decide +kernel
theorem separable_739_11 : (times 16 19 2 7 != 1) = true := by decide +kernel
theorem order_739_11 : hasOrder 16 19 2 7 255 [3, 5, 17] = true := by decide +kernel
theorem projective_739_11 : hasProjectiveOrder 16 19 2 7 85 [5, 17] = true := by decide +kernel
theorem chi_479 : simple 16 19
  [1,0,1,0,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
theorem separable_479_3 : (times 16 19 15 13 != 1) = true := by decide +kernel
theorem order_479_3 : hasOrder 16 19 15 13 15 [3, 5] = true := by decide +kernel
theorem projective_479_3 : hasProjectiveOrder 16 19 15 13 15 [3, 5] = true := by decide +kernel
theorem distinct_at_5 : (scalar 32 (xp 32 59 4 2 1023) && !(scalar 32 (xp 32 61 3 17 1023))) = true := by decide +kernel
theorem distinct_at_3 : (scalar 16 (xp 16 19 15 13 15) && !(scalar 16 (xp 16 19 8 6 15))) = true := by decide +kernel
end Certificates
