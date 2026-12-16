import Field8
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 8192
open Fano8 (F)
namespace ThreeAB
def T0 : Nat := 0b010000110001000101001101000000011101
def S0 : Nat := 0b010000111000011011000000001011001010
def T2 : Nat := 0b000100000000000100101110000100000000
def S2 : Nat := 0b000100001011010001100111010111011110

def bit (a i j : Nat) := (a >>> (35-(6*i+j))) % 2
def entry (a b i j : Nat) : Nat :=
  (List.range 6).foldl (fun x k => x ^^^ (bit a i k * bit b k j)) 0

def mat (t : Bool) (i j : Nat) : Nat :=
  if t then entry S0 T0 i j ^^^ entry S2 T2 i j
  else entry T0 S0 i j ^^^ entry T2 S2 i j

/-- Laplace expansion over F2[X]. Column labels survive deletion.
The low bit represents the constant term. Signs disappear in characteristic two. -/
def laplace (a : Nat → Nat → Nat) : Nat → List Nat → Nat
  | 0, _ => 1
  | n+1, js =>
    let i := 6-(n+1)
    js.foldl (fun z j =>
      let r := laplace a n (js.erase j)
      z ^^^ (a i j * r) ^^^ (if i=j then 2*r else 0)) 0

def char (t : Bool) := laplace (mat t) 6 (List.range 6)

theorem coefficients : ∀ t : Bool, char t=65 := by decide +kernel

def eval (n : Nat) (x : F) :=
  F.nat n + F.nat (n>>>1)*x + F.nat (n>>>2)*x*x + F.nat (n>>>3)*x*x*x +
  F.nat (n>>>4)*x*x*x*x + F.nat (n>>>5)*x*x*x*x*x + F.nat (n>>>6)*x*x*x*x*x*x

theorem single : ∀ x : F, eval 65 x=0 → x=1 := by decide +kernel

def cubic (a b c x : F) := x*x*x+a*x*x+b*x+c

def split (n : Nat) (u v w a b c : F) :=
  ∀ x : F, eval n x=(x+u)*(x+v)*(x+w)*cubic a b c x

theorem no_three (t : Bool) (u v w a b c : F) :
    ¬split (char t) u v w a b c := by
  rw [coefficients]
  intro eq
  have U := single u (by rw [eq u]; grind)
  have V := single v (by rw [eq v]; grind)
  have W := single w (by rw [eq w]; grind)
  subst u v w
  have test : ∀ i j k : F, ¬split 65 1 1 1 i j k := by unfold split;decide +kernel
  exact test a b c eq

#print axioms coefficients
#print axioms no_three
end ThreeAB
