import Field8
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 8192
open Fano8 (F)
namespace Septic.Local

-- Polynomial in z, seven digits in base 256. Reduce by z^7-1 and
-- subtract the seventh coefficient times the cyclotomic polynomial.
def digit (v i : Nat) := (v >>> (8*i))%256
def foldDigit (v i : Nat) := digit v i + digit v (i+7)
def reduce (p v : Nat) :=
  let c := (foldDigit v 6)%p
  (List.range 6).foldl (fun w i =>
    w + (((foldDigit v i + p - c)%p) <<< (8*i))) 0

def x (p : Nat) := (1 <<< 32) + ((p-1) <<< 40)
def y : Nat := (1 <<< 24) + (1 <<< 40)
def eval (z p n m : Nat) :=
  (List.range m).foldl (fun w i => reduce p (w*z + (n / p^(m-1-i))%p)) 1

def exp (p a : Nat) : Nat → Nat
 | 0 => 1
 | n+1 =>
   let k := exp p a ((n+1)/2)
   let r := reduce p (k*k)
   if (n+1)%2=1 then reduce p (r*a) else r
termination_by n => n
decreasing_by omega

def symbol (z p n m : Nat) : Option Nat :=
  let v := exp p (eval z p n m) ((p^6-1)/7)
  (List.range 7).find? fun i => v == reduce p (1 <<< (8*i))

def value (z p m : Nat) :=
  let v := ((List.range (p^m)).map fun n => symbol z p n m)
  let s := v.foldl (fun (t : F × F) k =>
     match k with
     | none => t
     | some j => (t.1 + (F.elt 2)^j, t.2 + (F.elt 2)^(7-j))) (0,0)
  (v.all Option.isSome,s.1.code.val,s.2.code.val)

def good (p z : Nat) := exp p z (p^2) ≠ z ∧ exp p z (p^3) ≠ z
instance (p z : Nat) : Decidable (good p z) := by unfold good; infer_instance
theorem unramified : good 3 (x 3) ∧ good 5 (x 5) ∧ good 3 y := by decide +kernel
theorem at3 : value (x 3) 3 1=(true,2,5) ∧ value (x 3) 3 2=(true,1,6) := by decide +kernel
theorem at5 : value (x 5) 5 1=(true,0,1) ∧ value (x 5) 5 2=(true,3,3) := by decide +kernel
theorem other : value y 3 1=(true,1,2) ∧ value y 3 2=(true,2,6) := by decide +kernel

def ratio (a e b h : F) := (e+a+1)*F.inv (h+b+1)
def recover (a e b h : F) :=
  let d := ratio a e b h
  ((a+1).code.val,(e+a+1).code.val,(d*(b+1)).code.val,d.code.val)
theorem pair :
    recover (F.elt 2) (F.elt 1) (F.elt 5) (F.elt 6)=(3,2,4,1) ∧
    recover (F.elt 0) (F.elt 3) (F.elt 1) (F.elt 3)=(1,2,0,7) := by decide +kernel
theorem comparison :
    recover (F.elt 1) (F.elt 2) (F.elt 2) (F.elt 6)=(0,2,7,4) ∧
    (1 : F)+F.elt 2+F.elt 7+F.elt 4=0 := by decide +kernel
#print axioms unramified
#print axioms comparison
#print axioms other
#print axioms at3
#print axioms at5
#print axioms pair
end Septic.Local
