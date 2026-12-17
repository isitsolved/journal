import Profiles
set_option autoImplicit false
set_option maxHeartbeats 16000000
namespace Profiles

def sc : Nat := 10000000000
def m : Nat := 1000000
def odds := (List.range 17).map (fun i => 2*i+1)
def common := odds.prod * 35
def logFrac (p q : Nat) :=
  let v := (odds.map (fun k => 2*p^k*q^(35-k)*(common/k))).sum
  (v, common*q^35)
def lo (p q : Nat) :=
  let (v,d) := logFrac p q
  v*sc / d
def hi (p q : Nat) :=
  let (v,d) := logFrac p q
  let den := (q^2-p^2)
  ((v*den + 2*p^35*q^2*(common/35))*sc + d*den - 1)/(d*den)
theorem logs :
    lo 1 3 = 6931471805 ∧ hi 1 3 = 6931471806 ∧
    7 * hi 1 3 + hi 29 285 ≤ 50562458061 ∧
    4 * lo 1 3 + lo 31 191 ≥ 31000922884 ∧
    5 * lo 1 3 + lo 281 921 ≥ 40960098410 := by decide +kernel

-- Combine before rounding. All denominators are positive.
def joined (n p q : Nat) (up : Bool) :=
  let (a,b) := logFrac 1 3
  let (v,d) := logFrac p q
  let den := (q^2-p^2)
  let r := if up then 8 else 1
  let t := if up then den else 1
  let left := a*r + (if up then 18*(common/35) else 0)
  let right := v*t + (if up then 2*p^35*q^2*(common/35) else 0)
  let tot := b*r*d*t
  ((n*left*d*t+right*b*r)*sc + (if up then tot-1 else 0))/tot
theorem combinedLogs :
    joined 7 29 285 true = 50562458054 ∧
    joined 4 31 191 false = 31000922888 ∧
    joined 5 281 921 false = 40960098415 := by decide +kernel

-- Derivative index, 100 times the argument, 10^6 times the coefficient,
-- 10^6 times an upper bound on 2 raised to the argument.
abbrev T := Nat × Nat × Nat × Nat
def terms : List T := [
 (0,101,2000000,2013912),(1,200,1015000,4000000),
 (2,120,56400,2297397),(2,230,1974000,4924578),
 (3,170,1246000,3249010),(3,200,277600,4000000),
 (3,250,2588000,5656855),(4,120,7532,2297397),
 (4,140,86500,2639016),(4,160,200000,3031434),
 (4,225,2946000,4756829),(4,250,234000,5656855),
 (4,275,1464000,6727172)]
theorem powers : terms.all (fun (_,s,_,w) =>
  decide ((w-1)^100 < 2^s*m^100 ∧ 2^s*m^100 ≤ w^100)) = true := by decide +kernel

def amount (f : Nat) (t : T) : Nat :=
  let (j,_,c,w) := t
  let x := w^f
  let y := m^f
  let a := match j with
    | 0 => y
    | 1 => x*y
    | 2 => x*y*(x+y)
    | 3 => x*y*(x^2+4*x*y+y^2)
    | _ => x*y*(x^3+11*x^2*y+11*x*y^2+y^3)
  let fac := [1,1,2,6,24][j]!
  (c*6931471805^(j+1)*f^j*a)/(m*sc^j*(x-y)^(j+1)*fac)
def bound (f : Nat) := (terms.map (amount f)).sum
theorem corrections : [1,2,3,4,7,9,14].all
  (fun f => bound f == minimum f) = true := by decide +kernel
#print axioms logs
#print axioms combinedLogs
#print axioms powers
#print axioms corrections
end Profiles
