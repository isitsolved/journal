import Std
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 16384
set_option exponentiation.threshold 20000
namespace Cross73
def times (a b : Nat) : Nat :=
  let v := (a*(b%2)) ^^^ ((a*2)*(b/2%2)) ^^^ ((a*4)*(b/4%2))
  let v := if v ≥ 16 then v ^^^ 22 else v
  if v ≥ 8 then v ^^^ 11 else v
def orbit : Nat → Nat × Nat × Nat
  | 0 => (1,0,0)
  | j+1 => let (x,y,z) := orbit j
           (z, x ^^^ times 2 z, y)
def d : List Nat := [0,10,19,37,42,58,66,70,72]
def pt (i : Nat) := orbit ((73-i)%73)
def det (i j : Nat) : Nat :=
  let (x,y,_) := pt i
  let (u,v,_) := pt j
  times x v ^^^ times y u
theorem line : ((List.range 73).filter fun i => (pt i).2.2 == 0) = d ∧
   (d.all fun i => d.all fun j => i == j || det i j != 0) = true := by decide +kernel

abbrev Pairing := Nat × Nat × Nat × Nat
def pairs := d.flatMap fun a => (d.filter (a < ·)).map fun b => (a,b)
def blocks : List Pairing :=
  pairs.flatMap fun (a,b) =>
    (pairs.filter fun (c,e) => a < c && b != c && b != e).map fun (c,e) => (a,b,c,e)
def label (q : Pairing) : Nat :=
  let (a,b,c,e) := q
  let x := times (det a c) (det b e)
  let y := times (det a e) (det b c)
  let check := fun z => times x z == y || times y z == x
  if check 2 then 0 else if check 4 then 1 else if check 6 then 2 else 3
def row (j : Nat) := blocks.filter fun q => label q == j
theorem partition : blocks.length = 378 ∧ (row 0).length = 126 ∧
    (row 1).length = 126 ∧ (row 2).length = 126 ∧
    times 2 2 = 4 ∧ times 4 4 = 6 ∧ times 6 6 = 2 := by decide +kernel

def reps : List Nat := [1,3,5,9,11,13,17,25]
theorem support : (reps.flatMap (fun u => (List.range 9).map fun i => u*2^i%73)).Perm
   ((List.range 72).map (·+1)) := by decide +kernel
def radix : Nat := 2^24
def modC : Nat := 2^(24*293)-1
def period (i : Nat) :=
   ([1,138,155,292].map (fun h => (1:Nat) <<< (24*(h*3^(i%73)%293)))).sum
def unit (i : Nat) := period i + 2*period (i+1)
def term (u : Nat) (q : Pairing) : Nat :=
  let (a,b,c,e) := q
  let v := (unit (u*a) * unit (u*b)) % modC
  let w := (unit (u*c) * unit (u*e)) % modC
  ((v*w*(v+w))%modC)%radix
def score (u j : Nat) : Nat :=
  (2*((row j).map (term u)).sum)%3
def triple (u : Nat) := (score u 0,score u 1,score u 2)
theorem noCarry : 2*12^6 < radix - 1 ∧ 293%3=2 ∧ 4%3=1 := by decide +kernel
def dbl (i : Nat) := (2*i+72)%73
def twisted (q : Pairing) : Bool :=
  let (a,b,c,e) := q
  label (dbl a,dbl b,dbl c,dbl e) == (label q + 1) % 3
theorem doubling : (d.map dbl).Perm d ∧ blocks.all twisted = true := by decide +kernel
theorem ternary : ([(0:Nat),73,146,219].map (fun i => 3^i%293)).Perm [1,138,155,292]
  ∧ 3^292%293=1 ∧ 3^146%293=292 ∧ 3^4%293=81 := by decide +kernel
theorem value1 : triple 1 = (1,2,1) := by decide +kernel
theorem value3 : triple 3 = (0,1,0) := by decide +kernel
theorem value5 : triple 5 = (2,0,2) := by decide +kernel
theorem value9 : triple 9 = (1,2,0) := by decide +kernel
theorem value11 : triple 11 = (1,1,2) := by decide +kernel
theorem value13 : triple 13 = (0,2,0) := by decide +kernel
theorem value17 : triple 17 = (0,2,1) := by decide +kernel
theorem value25 : triple 25 = (1,2,1) := by decide +kernel
def nonconstant (q : Nat × Nat × Nat) : Bool :=
  let (x,y,z) := q
  x != y || y != z
theorem separation : (reps.map triple).all nonconstant = true := by
  change [triple 1,triple 3,triple 5,triple 9,triple 11,triple 13,triple 17,
    triple 25].all nonconstant = true
  rw [value1,value3,value5,value9,value11,value13,value17,value25]
  rfl
#print axioms line
#print axioms partition
#print axioms support
#print axioms doubling
#print axioms ternary
#print axioms noCarry
#print axioms value1
#print axioms value3
#print axioms value5
#print axioms value9
#print axioms value11
#print axioms value13
#print axioms value17
#print axioms value25
#print axioms separation
end Cross73
