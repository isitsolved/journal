import Std
set_option autoImplicit false
set_option maxHeartbeats 50000000
set_option maxRecDepth 8192
namespace Unitary

-- Residue of a binary polynomial in the basis 1,t,...,t^(d-1).
def dbl (q f x : Nat) : Nat := if 2*x < q then 2*x else (2*x) ^^^ f
def times (q f x y : Nat) : Nat :=
  let step := fun (t : Nat × Nat × Nat) (_ : Nat) =>
    (dbl q f t.1, t.2.1 / 2, t.2.2 ^^^ (t.1 * (t.2.1 % 2)))
  ((List.range (Nat.log2 q)).foldl step (x,y,0)).2.2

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

def iterateSq (q f x n : Nat) : Nat :=
  (List.range n).foldl (fun u _ => times q f u u) x

def remaining (q A B r t : Nat) (hs c : List Nat) : List Nat :=
  hs.filter fun h => [1,3].any fun u => [1,2].any fun v => c.any fun m =>
    let x := h / (A*u)
    let y := h / (m*v)
    h%(A*u)==0 && h%(m*v)==0 && x%r==1 && y%t==1 &&
      (A-A/r)*x + (m-m/t)*y < h && B%m==0 && q>0

def orders (n r t : Nat) (odd : List Nat) : List Nat :=
  (List.range (n+1)).flatMap fun i => odd.map fun b => 2^i*r*t*b
def remStep (f q : Nat) (r bit : Nat) : Nat := (dbl q f r) ^^^ bit
def horner (f q : Nat) (bits : List Nat) : Nat :=
  bits.foldl (remStep f q) 0
def simple (f q : Nat) (bits deriv : List Nat) : Bool :=
  horner f q bits == 0 && horner f q deriv != 0

theorem irr449 : iterateSq 64 91 2 6 = 2 ∧ iterateSq 64 91 2 3 ≠ 2 ∧ iterateSq 64 91 2 2 ≠ 2 := by decide +kernel
#print axioms irr449

theorem root449_trivial : simple 91 64 [1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0,0,1,0,0,0,1,1,0,0,0,0,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,1,0,1,1,0,1,1,0,0,0,1,0,1,0,1,0,0,1,1,0,1,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0]
 [1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0] = true := by decide +kernel
#print axioms root449_trivial

theorem root449_natural : simple 91 64 [1,1,1,0,0,0,0,0,0,1,0,1,1,1,0,0,0,0,0,1,1,0,0,1,0,0,1,1,0,1,0,1,0,1,1,1,1,1,1,0,1,0,0,0,0,0,1,0,1,1,1,1,0,0,0,1,1,1,1,1,1,0,0,1,1,0,0,0,0,1,1,1,1,1,0,1,0,0,0,0,1,1,1,0,0,0,1,1,0,0,1,1,0,0,0,0,0,1,1,0,0,1,0,0,0,0,0,0,1,1,0,1,0,1,1,0,0,1,1,1,0,1,0,1,1,0,0,1,0,0,1,1,0,1,0,1,0,1,0,0,1,0,1,1,1,1,0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
 [1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] = true := by decide +kernel
#print axioms root449_natural

theorem unitary449_2 : iterateSq 64 91 39 3 = 48 := by decide +kernel
#print axioms unitary449_2

theorem transfer449 : (times 64 91 48 48 ^^^ 39) = 33 := by decide +kernel
#print axioms transfer449

theorem unitary449_3 : iterateSq 64 91 2 3 = 55 := by decide +kernel
#print axioms unitary449_3

theorem separable449_3 : times 64 91 2 55 ≠ 1 := by decide +kernel
#print axioms separable449_3

theorem order449_3 : hasOrder 64 91 2 55 57 [3, 19] = true := by decide +kernel
#print axioms order449_3

theorem center449_3 : xp 64 91 2 55 19 = 15 := by decide +kernel
#print axioms center449_3

theorem unitary449_5 : iterateSq 64 91 36 3 = 6 := by decide +kernel
#print axioms unitary449_5

theorem separable449_5 : times 64 91 36 6 ≠ 1 := by decide +kernel
#print axioms separable449_5

theorem order449_5 : hasOrder 64 91 36 6 21 [3, 7] = true := by decide +kernel
#print axioms order449_5

theorem center449_5 : xp 64 91 36 6 7 = 15 := by decide +kernel
#print axioms center449_5

theorem unitary449_7 : iterateSq 64 91 31 3 = 60 := by decide +kernel
#print axioms unitary449_7

theorem separable449_7 : times 64 91 31 60 ≠ 1 := by decide +kernel
#print axioms separable449_7

theorem order449_7 : hasOrder 64 91 31 60 19 [19] = true := by decide +kernel
#print axioms order449_7

theorem center449_7 : xp 64 91 31 60 19 = 1 := by decide +kernel
#print axioms center449_7

theorem irr521 : iterateSq 16 19 2 4 = 2 ∧ iterateSq 16 19 2 2 ≠ 2 ∧ iterateSq 16 19 2 2 ≠ 2 := by decide +kernel
#print axioms irr521

theorem root521_trivial : simple 19 16 [1,1,0,1,1,0,1,0,1,1,0,1,0,1,0,0,1,0,1,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,0,1,1,0,0,0,1,1,1,1,1,1,1,0,1,1,1,0,0,1,0,1,0,1,1,0,0,1,1,1,1,1,0,1,0,0,1,1,1,0,1,1,0,0,1,0,1,1,0,1,0,0,1,0,1,1,0,1,1,0,0,0,1,1,1,0,0,0,1,0,0,0,0,0,0,1,1,0,1,0,1,1,0,1,0,0]
 [1,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0] = true := by decide +kernel
#print axioms root521_trivial

theorem root521_natural : simple 19 16 [1,1,0,1,0,1,1,1,0,1,1,0,0,1,0,1,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,1,0,0,0,0,0,0,0,0,1,1,0,1,1,0,0,1,1,0,1,0,0,0,1,0,1,0,0,0,0,1,0,0,1,1,0,1,1,0,0,1,0,1,0,0,1,1,0,1,1,0,0,1,0,1,1,1,1,0,0,0,0,1,0,0,0,0,1,1,1,0,0,0,1,0,1,0,1,1,1,1,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,0,1,1,0,1,0,0,0,0,1,0,0,1,1,1,0,1,1,1,1,0,0,0,1,0,0,0,0,0,0,1,1,0,1,0,1,1,1,1,0,0,0,0,1,0,0,0,0,1,1,1,0,1,1,0,0,0,1,0,0,0]
 [1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0] = true := by decide +kernel
#print axioms root521_natural

theorem unitary521_2 : iterateSq 16 19 7 2 = 7 := by decide +kernel
#print axioms unitary521_2

theorem transfer521 : (times 16 19 7 7 ^^^ 7) = 1 := by decide +kernel
#print axioms transfer521

theorem unitary521_3 : iterateSq 16 19 2 2 = 3 := by decide +kernel
#print axioms unitary521_3

theorem separable521_3 : times 16 19 2 3 ≠ 1 := by decide +kernel
#print axioms separable521_3

theorem order521_3 : hasOrder 16 19 2 3 15 [3, 5] = true := by decide +kernel
#print axioms order521_3

theorem unitary521_23 : iterateSq 16 19 13 2 = 11 := by decide +kernel
#print axioms unitary521_23

theorem separable521_23 : times 16 19 13 11 ≠ 1 := by decide +kernel
#print axioms separable521_23

theorem order521_23 : hasOrder 16 19 13 11 13 [13] = true := by decide +kernel
#print axioms order521_23

theorem irr691 : iterateSq 16384 26887 2 14 = 2 ∧ iterateSq 16384 26887 2 7 ≠ 2 ∧ iterateSq 16384 26887 2 2 ≠ 2 := by decide +kernel
#print axioms irr691

theorem root691_trivial : simple 26887 16384 [1,0,0,1,0,1,1,1,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,1,1,0,1,1,1,1,0,0,1,0,1,0,1,1,1,0,0,0,1,0,1,0,0,1,0,0,0,1,0,1,1,1,1,0,0,1,0,0,1,0,1,0,1,1,1,1,0,1,0,0,0,1,1,1,0,0,1,0,1,1,1,1,0,0,1,1,0,1,1,1,0,1,1,1,1,1,0,0,0,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,1,1,0,1,0,0,0,1,0,1,1,0,0,1,0,1,1,1,0,0,1,1,0,0,0,1,0,0,1,0,1,1,0,1,1,0,0,1,0,0,0,0,0,1,0,0,1,1,0,1,0,0,0,0,1,0,0,1,0,0]
 [1,0,1,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0] = true := by decide +kernel
#print axioms root691_trivial

theorem unitary691_2 : iterateSq 16384 26887 12305 7 = 1834 := by decide +kernel
#print axioms unitary691_2

theorem transfer691 : (times 16384 26887 1834 1834 ^^^ 12305) = 600 := by decide +kernel
#print axioms transfer691

theorem unitary691_3 : iterateSq 16384 26887 2 7 = 15151 := by decide +kernel
#print axioms unitary691_3

theorem separable691_3 : times 16384 26887 2 15151 ≠ 1 := by decide +kernel
#print axioms separable691_3

theorem order691_3 : hasOrder 16384 26887 2 15151 5419 [5419] = true := by decide +kernel
#print axioms order691_3

theorem center691_3 : xp 16384 26887 2 15151 5419 = 1 := by decide +kernel
#print axioms center691_3

theorem unitary691_7 : iterateSq 16384 26887 3296 7 = 11756 := by decide +kernel
#print axioms unitary691_7

theorem separable691_7 : times 16384 26887 3296 11756 ≠ 1 := by decide +kernel
#print axioms separable691_7

theorem order691_7 : hasOrder 16384 26887 3296 11756 16257 [3, 5419] = true := by decide +kernel
#print axioms order691_7

theorem center691_7 : xp 16384 26887 3296 11756 5419 = 8169 := by decide +kernel
#print axioms center691_7

theorem unitary691_13 : iterateSq 16384 26887 9042 7 = 12601 := by decide +kernel
#print axioms unitary691_13

theorem separable691_13 : times 16384 26887 9042 12601 ≠ 1 := by decide +kernel
#print axioms separable691_13

theorem order691_13 : hasOrder 16384 26887 9042 12601 16383 [3, 43, 127] = true := by decide +kernel
#print axioms order691_13

theorem center691_13 : xp 16384 26887 9042 12601 5461 = 8168 := by decide +kernel
#print axioms center691_13

theorem secondRoot691 : simple 26887 16384 [1,1,0,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,0,0,0,1,1,1,1,1,1,0,0,1,0,1,1,1,0,1,1,0,1,0,1,0,0,1,0,0,0,0,0,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,0,0,0,1,1,1,1,0,1,0,1,1,1,1,1,0,0,0,0,0,1,0,0,1,0,1,0,0,0,1,1,1,1,1,1,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,1,1,0,1,1,0,0,0,0,1,0,0,0,1,1,0,1,0,1,0,1,0,0,1,0,0,0,1,1,0,1,1,1,0,1,1,1,0,0,1,0,1,1,1,1,0,1,1,1,1,0,1,0,1,1,0,0,0,0,1,1,0,1,1,0,1,1,1,0,1,0,0,0,0,0,1,1,0,1,1,1,1,0,1,1,1,1,1,0,0,0,1,1,0,1,1,1,1,0,1,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,1,1,1,0,1,0,1,0,0,0,1,0,1,0,0,1,0,1,0,1,0,1,1,1,1,0,1,0,0,0,1,1,0,1,1,0,0,0,0]
 [1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,0] = true := by decide +kernel
#print axioms secondRoot691

theorem secondRoot839 : simple 11 8 [1,0,1,1,0,0,0,1,0,1,1,0,1,1,1,1,0,1,0,0,1,0,1,1,0,0,0,1,0,0,1,0,1,0,1,0,1,0,1,1,1,0,1,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,1,0,1,1,0,0,1,1,0,0,0,1,1,0,1,0,0,0,1,1,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1,0,1,1,0,1,0,0,0,0,1,1,0,1,0,0,1,1,1,1,0,1,0,0,1,0,1,0,0,1,1,1,0,0,1,0,1,0,1,1,0,0,1,1,1,0,0,1,1,1,1,0,1,0,1,1,0,1,1,0,0,1,0,0,1,1,0,1,0,1,0,1,0,1,0,1,0,0,1,1,1,1,0,0,1,0,0,0,0]
 [1,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,0] = true := by decide +kernel
#print axioms secondRoot839

theorem irr839 : iterateSq 8 11 2 3 = 2 ∧ iterateSq 8 11 2 1 ≠ 2 := by decide +kernel
#print axioms irr839

theorem order839_5 : hasOrder 8 11 4 2 63 [3,7] = true ∧ times 8 11 4 2 ≠ 1 := by decide +kernel
#print axioms order839_5

theorem order839_7 : hasOrder 8 11 4 0 73 [73] = true ∧ times 8 11 4 0 ≠ 1 := by decide +kernel
#print axioms order839_7

theorem field223 : iterateSq 64 97 2 6 = 2 ∧ iterateSq 64 97 2 3 ≠ 2 ∧ iterateSq 64 97 2 2 ≠ 2 := by decide +kernel
#print axioms field223

theorem codes223 : times 64 97 (iterateSq 64 97 2 4) 2 = 53 ∧ times 64 97 (iterateSq 64 97 2 3) (iterateSq 64 97 2 1) = 63 := by decide +kernel
#print axioms codes223

theorem atSeven223 : times 64 97 53 63 ≠ 1 ∧ xp 64 97 53 63 21 = 57 ∧ xp 64 97 53 63 7 ≥ 64 ∧ xp 64 97 53 63 3 ≥ 64 := by decide +kernel
#print axioms atSeven223

theorem four : remaining 4 13 15 13 3 (orders 6 13 3 [5,25]) [15] = [1560,62400] := by decide +kernel
#print axioms four

theorem exclude1560 : ((List.range 52).map (·+1) |>.filter fun n => 52%n==0 && n%5==1 && (52/n)%3==1) = [1] := by decide +kernel
#print axioms exclude1560

theorem eight : remaining 8 57 63 19 7 (orders 9 19 7 [3,9,27,81,243]) [21,63] = [16547328] := by decide +kernel
#print axioms eight

theorem large : remaining 128 16257 16383 5419 127 (orders 21 5419 127 [129, 5547, 387, 16641, 1161, 49923]) [16383] = [72053230349058048] := by decide +kernel
#print axioms large

end Unitary
