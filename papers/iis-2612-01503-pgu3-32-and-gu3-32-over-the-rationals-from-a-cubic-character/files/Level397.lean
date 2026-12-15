import Std
set_option autoImplicit false
set_option maxHeartbeats 48000000
set_option maxRecDepth 8192
namespace Level397

-- Binary polynomial coefficients, t^10 = t^3 + 1.
def q : Nat := 1024
def dbl (x : Nat) : Nat := if 2*x < q then 2*x else (2*x) ^^^ 1033
def mul (x y : Nat) : Nat :=
  let a := dbl x
  let b := dbl a
  let c := dbl b
  let d := dbl c
  let e := dbl d
  let f := dbl e
  let g := dbl f
  let h := dbl g
  let i := dbl h
  (x*(y%2)) ^^^ (a*(y/2%2)) ^^^ (b*(y/4%2)) ^^^ (c*(y/8%2)) ^^^
  (d*(y/16%2)) ^^^ (e*(y/32%2)) ^^^ (f*(y/64%2)) ^^^ (g*(y/128%2)) ^^^
  (h*(y/256%2)) ^^^ (i*(y/512%2))

def pw (x : Nat) : Nat → Nat
 | 0 => 1
 | n+1 =>
   let z := pw x ((n+1)/2)
   let w := mul z z
   if (n+1)%2 == 1 then mul x w else w
termination_by n => n

theorem primitive : pw 2 1023 = 1 ∧ pw 2 341 = 237 ∧ pw 2 93 ≠ 1 ∧ pw 2 33 ≠ 1 :=
  by decide +kernel

theorem character : pw 237 2 = 236 ∧ pw 237 3 = 1 ∧ pw 237 32 = 236 :=
  by decide +kernel

-- Coefficients in ascending order from the 74 dimensional operator over F4.
def chi : List Nat :=
  [1,0,1,236,1,1,1,0,1,1,0,237,1,1,1,0,236,236,0,1,237,236,236,236,1,
   0,237,0,237,236,237,236,236,0,1,236,1,0,1,236,236,1,1,237,1,236,0,1,
   237,1,236,0,237,236,237,236,236,0,237,236,1,237,237,237,0,0,236,237,
   237,237,236,0,1,1,1]

def eval (x : Nat) : Nat × Nat :=
  let step := fun (t : Nat × Nat) (c : Nat) =>
    ((mul x t.1) ^^^ c, (mul x t.2) ^^^ t.1)
  chi.reverse.foldl step (0,0)

theorem over_F4 : chi.length = 75 ∧
    chi.all (fun c => [0,1,236,237].contains c) = true := by decide +kernel

theorem simple : (eval 368).1 = 0 ∧ (eval 368).2 ≠ 0 := by decide +kernel

theorem orbit : (List.range 6).map (fun i => pw 368 (4^i)) =
    [368,814,775,867,571,368] := by decide +kernel

theorem unitary3 : mul 237 (pw 368 32) = 152 ∧ mul 368 152 ≠ 237 := by decide +kernel
theorem unitary13 : mul 237 (pw 467 32) = 485 ∧ mul 467 485 ≠ 237 := by decide +kernel

-- Y^3 = aY^2 + bY + 237, coefficients packed by ascending degree.
def shift (a b z : Nat) : Nat :=
  let w := z / (q*q)
  mul w 237 + q * ((z%q) ^^^ (mul w b)) + q*q * ((z/q%q) ^^^ (mul w a))
def sq (a b z : Nat) : Nat :=
  let t := shift a b
  let h := mul (z/(q*q)) (z/(q*q))
  (mul (z%q) (z%q)) ^^^ (q*q*(mul (z/q%q) (z/q%q))) ^^^ (t (t (h*q*q)))
def xp (a b : Nat) : Nat → Nat
 | 0 => 1
 | n+1 =>
   let z := sq a b (xp a b ((n+1)/2))
   if (n+1)%2 == 1 then shift a b z else z
termination_by n => n

theorem torus3 : xp 368 152 1023 = 1 ∧ xp 368 152 341 ≥ q ∧
    xp 368 152 93 ≥ q ∧ xp 368 152 33 ≥ q := by decide +kernel

theorem torus13 : xp 467 485 2979 = 1 ∧ xp 467 485 993 = 237 ∧
    xp 467 485 331 ≥ q ∧ xp 467 485 3 ≥ q ∧ xp 467 485 9 ≠ 1 := by decide +kernel

def roots (a b : Nat) := (List.range q).filter fun x =>
  mul x ((mul x (x ^^^ a)) ^^^ b) == 237

theorem roots3 : roots 368 152 = [425,625,680] := by decide +kernel
theorem roots13 : roots 467 485 = [] := by decide +kernel

-- Local determinant character. Generator 5 of the group of order 396
-- maps to the inverse of t^341. Both exponents give t^341.
theorem generator397 : 5^396 % 397 = 1 ∧ 5^198 % 397 = 396 ∧
    5^132 % 397 = 362 ∧ 5^36 % 397 = 290 := by decide +kernel

theorem determinant397 :
    5^182 % 397 = 3 ∧ 5^101 % 397 = 13 ∧
    pw 236 182 = 237 ∧ pw 236 101 = 237 := by decide +kernel

end Level397

