import Std
set_option autoImplicit false
set_option maxHeartbeats 32000000
set_option maxRecDepth 8192

namespace CubicChecks

-- f_t = X³ − tX² − (t+3)X − 1
def roots (p t : Nat) : List Nat :=
  (List.range p).filter fun r => r^3 % p == (t*r^2+(t+3)*r+1) % p

theorem noRoots223 : roots 223 0 = [] ∧ roots 223 1 = [] := by decide +kernel
theorem noRoots2 : roots 2 0 = [] ∧ roots 2 1 = [] := by decide +kernel

-- Coefficients of 1, X, X² are encoded as base-p digits.
def mul (p t x y : Nat) : Nat :=
  let a := x%p
  let b := x/p%p
  let c := x/(p*p)
  let d := y%p
  let e := y/p%p
  let f := y/(p*p)
  let hi := c*f
  let mid := b*f+c*e+t*hi
  let r := a*d+mid
  let s := a*e+b*d+(t+3)*mid+hi
  let u := a*f+b*e+c*d+t*mid+(t+3)*hi
  r%p + p*(s%p) + p*p*(u%p)

def xp (p t : Nat) : Nat → Nat
 | 0 => 1
 | n+1 =>
   let z := xp p t ((n+1)/2)
   let w := mul p t z z
   if (n+1)%2 == 1 then mul p t w p else w
termination_by n => n

theorem ninth_0 : xp 223 0 ((223^3-1)/9) = 183 := by decide +kernel
theorem ninth_1 : xp 223 1 ((223^3-1)/9) = 1 := by decide +kernel

def cubicResidues (p t : Nat) (rs : List Nat) : Bool :=
  ((roots p t).map fun x => x^((p-1)/3) % p) == rs

theorem at19 : roots 19 0 = [10,12,16] ∧
    cubicResidues 19 0 [11,1,7] = true := by decide +kernel

theorem at31 : roots 31 1 = [4,6,22] ∧
    cubicResidues 31 1 [1,25,5] = true := by decide +kernel

theorem at73 : roots 73 0 = [14,25,34] ∧
    cubicResidues 73 0 [64,64,64] = true := by decide +kernel

theorem inert3 : roots 3 1 = [] := by decide +kernel

theorem mod9 : xp 9 1 26 = 4 + 3*9^2 := by decide +kernel

theorem shifted (x : Int) :
    (1+x)^3 - 3*(1+x) - 1 = x^3 + 3*x^2 - 3 := by grind

def disc (t : Int) :=
  t^2*(t+3)^2 + 4*(t+3)^3 - 4*t^3 - 27 - 18*t*(t+3)

theorem discriminants : disc 0 = 9^2 ∧ disc 1 = 13^2 := by decide +kernel

#print axioms inert3
#print axioms mod9
#print axioms shifted
#print axioms discriminants
#print axioms noRoots223
#print axioms noRoots2
#print axioms ninth_0
#print axioms ninth_1
#print axioms at19
#print axioms at31
#print axioms at73
end CubicChecks

