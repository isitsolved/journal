import Local
open Septic.Local
open Fano8 (F)
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 8192
namespace Septic.Parallel

-- Numbers in base 256, coefficient at index zero initially zero.
def pack (w : List Nat) := w.foldr (fun a z => (z <<< 8) + a) 0 <<< 8
def mon (i : Nat) := 1 <<< (8*(i%7))
def sigma (j v : Nat) := (List.range' 1 5).foldl (fun w i =>
    w + digit v i * mon (i*j)) 0
def left (v : Nat) := reduce 3 (v + 2*sigma 3 v)
def right (v : Nat) := reduce 3 (sigma 2 v + 2*sigma 4 v)
def parallel (ab : Nat × Nat) :=
  reduce 3 (left ab.1 * right ab.2) == reduce 3 (left ab.2 * right ab.1)

def row (i j n : Nat) :=
  (List.range 5).foldl (fun w k =>
    if k<i || k==j then w
    else if k==i then w+mon (k+1)
    else w + (n/3^(k-i-1-(if j<k then 1 else 0))%3)*mon (k+1)) 0

def chart (i j : Nat) :=
  (List.range (3^(3-i))).flatMap fun a =>
    let u := row i j a
    (List.range (3^(4-j))).map fun b => (u,row j 5 b)

def planes := (List.range 4).flatMap fun i =>
    (List.range' (i+1) (4-i)).flatMap fun j => chart i j

def v := pack [0,1,2,1,0]
def w := pack [1,2,0,2,2]
def piece (i j start len : Nat) :=
  (List.range' start len).flatMap fun a =>
    let u := row i j a
    (List.range (3^(4-j))).map fun b => (u,row j 5 b)

theorem piece01_0 : (piece 0 1 0 4).filter parallel = [] := by decide +kernel
#print axioms piece01_0

theorem piece01_4 : (piece 0 1 4 4).filter parallel = [] := by decide +kernel
#print axioms piece01_4

theorem piece01_8 : (piece 0 1 8 4).filter parallel = [] := by decide +kernel
#print axioms piece01_8

theorem piece01_12 : (piece 0 1 12 4).filter parallel = [] := by decide +kernel
#print axioms piece01_12

theorem piece01_16 : (piece 0 1 16 4).filter parallel = [] := by decide +kernel
#print axioms piece01_16

theorem piece01_20 : (piece 0 1 20 4).filter parallel = [] := by decide +kernel
#print axioms piece01_20

theorem piece01_24 : (piece 0 1 24 3).filter parallel = [(pack [1,0,1,2,2],v)] := by decide +kernel
#print axioms piece01_24

theorem piece02_0 : (piece 0 2 0 4).filter parallel = [] := by decide +kernel
#print axioms piece02_0

theorem piece02_4 : (piece 0 2 4 4).filter parallel = [] := by decide +kernel
#print axioms piece02_4

theorem piece02_8 : (piece 0 2 8 4).filter parallel = [] := by decide +kernel
#print axioms piece02_8

theorem piece02_12 : (piece 0 2 12 4).filter parallel = [] := by decide +kernel
#print axioms piece02_12

theorem piece02_16 : (piece 0 2 16 4).filter parallel = [] := by decide +kernel
#print axioms piece02_16

theorem piece02_20 : (piece 0 2 20 4).filter parallel = [] := by decide +kernel
#print axioms piece02_20

theorem piece02_24 : (piece 0 2 24 3).filter parallel = [(w,pack [0,0,1,2,1])] := by decide +kernel
#print axioms piece02_24

theorem piece03_0 : (piece 0 3 0 4).filter parallel = [] := by decide +kernel
#print axioms piece03_0

theorem piece03_4 : (piece 0 3 4 4).filter parallel = [] := by decide +kernel
#print axioms piece03_4

theorem piece03_8 : (piece 0 3 8 4).filter parallel = [] := by decide +kernel
#print axioms piece03_8

theorem piece03_12 : (piece 0 3 12 4).filter parallel = [] := by decide +kernel
#print axioms piece03_12

theorem piece03_16 : (piece 0 3 16 4).filter parallel = [] := by decide +kernel
#print axioms piece03_16

theorem piece03_20 : (piece 0 3 20 4).filter parallel = [] := by decide +kernel
#print axioms piece03_20

theorem piece03_24 : (piece 0 3 24 3).filter parallel = [] := by decide +kernel
#print axioms piece03_24

theorem piece04_0 : (piece 0 4 0 4).filter parallel = [] := by decide +kernel
#print axioms piece04_0

theorem piece04_4 : (piece 0 4 4 4).filter parallel = [] := by decide +kernel
#print axioms piece04_4

theorem piece04_8 : (piece 0 4 8 4).filter parallel = [] := by decide +kernel
#print axioms piece04_8

theorem piece04_12 : (piece 0 4 12 4).filter parallel = [] := by decide +kernel
#print axioms piece04_12

theorem piece04_16 : (piece 0 4 16 4).filter parallel = [] := by decide +kernel
#print axioms piece04_16

theorem piece04_20 : (piece 0 4 20 4).filter parallel = [] := by decide +kernel
#print axioms piece04_20

theorem piece04_24 : (piece 0 4 24 3).filter parallel = [] := by decide +kernel
#print axioms piece04_24

theorem piece12_0 : (piece 1 2 0 4).filter parallel = [] := by decide +kernel
#print axioms piece12_0

theorem piece12_4 : (piece 1 2 4 4).filter parallel = [] := by decide +kernel
#print axioms piece12_4

theorem piece12_8 : (piece 1 2 8 1).filter parallel = [] := by decide +kernel
#print axioms piece12_8

theorem piece13_0 : (piece 1 3 0 4).filter parallel = [] := by decide +kernel
#print axioms piece13_0

theorem piece13_4 : (piece 1 3 4 4).filter parallel = [] := by decide +kernel
#print axioms piece13_4

theorem piece13_8 : (piece 1 3 8 1).filter parallel = [] := by decide +kernel
#print axioms piece13_8

theorem piece14_0 : (piece 1 4 0 4).filter parallel = [] := by decide +kernel
#print axioms piece14_0

theorem piece14_4 : (piece 1 4 4 4).filter parallel = [] := by decide +kernel
#print axioms piece14_4

theorem piece14_8 : (piece 1 4 8 1).filter parallel = [] := by decide +kernel
#print axioms piece14_8

theorem piece23_0 : (piece 2 3 0 3).filter parallel = [] := by decide +kernel
#print axioms piece23_0

theorem piece24_0 : (piece 2 4 0 3).filter parallel = [] := by decide +kernel
#print axioms piece24_0

theorem piece34_0 : (piece 3 4 0 1).filter parallel = [] := by decide +kernel
#print axioms piece34_0

theorem breakdown : planes = piece 0 1 0 4 ++
    piece 0 1 4 4 ++
    piece 0 1 8 4 ++
    piece 0 1 12 4 ++
    piece 0 1 16 4 ++
    piece 0 1 20 4 ++
    piece 0 1 24 3 ++
    piece 0 2 0 4 ++
    piece 0 2 4 4 ++
    piece 0 2 8 4 ++
    piece 0 2 12 4 ++
    piece 0 2 16 4 ++
    piece 0 2 20 4 ++
    piece 0 2 24 3 ++
    piece 0 3 0 4 ++
    piece 0 3 4 4 ++
    piece 0 3 8 4 ++
    piece 0 3 12 4 ++
    piece 0 3 16 4 ++
    piece 0 3 20 4 ++
    piece 0 3 24 3 ++
    piece 0 4 0 4 ++
    piece 0 4 4 4 ++
    piece 0 4 8 4 ++
    piece 0 4 12 4 ++
    piece 0 4 16 4 ++
    piece 0 4 20 4 ++
    piece 0 4 24 3 ++
    piece 1 2 0 4 ++
    piece 1 2 4 4 ++
    piece 1 2 8 1 ++
    piece 1 3 0 4 ++
    piece 1 3 4 4 ++
    piece 1 3 8 1 ++
    piece 1 4 0 4 ++
    piece 1 4 4 4 ++
    piece 1 4 8 1 ++
    piece 2 3 0 3 ++
    piece 2 4 0 3 ++
    piece 3 4 0 1 := by decide +kernel
#print axioms breakdown

theorem only : planes.length=1210 ∧
  planes.filter parallel = [(pack [1,0,1,2,2],v),(w,pack [0,0,1,2,1])] := by
  constructor
  · decide +kernel
  · rw [breakdown]
    simp only [List.filter_append,piece01_0,piece01_4,piece01_8,piece01_12,piece01_16,piece01_20,piece01_24,piece02_0,piece02_4,piece02_8,piece02_12,piece02_16,piece02_20,piece02_24,piece03_0,piece03_4,piece03_8,piece03_12,piece03_16,piece03_20,piece03_24,piece04_0,piece04_4,piece04_8,piece04_12,piece04_16,piece04_20,piece04_24,piece12_0,piece12_4,piece12_8,piece13_0,piece13_4,piece13_8,piece14_0,piece14_4,piece14_8,piece23_0,piece24_0,piece34_0,List.nil_append,List.append_nil]
    <;> rfl

def quartic (a b c d : Nat) (x : F) :=
    (((x+F.elt a)*x+F.elt b)*x+F.elt c)*x+F.elt d

theorem first : good 3 v ∧ value v 3 1=(true,4,7) ∧ value v 3 2=(true,0,1) ∧
    recover (F.elt 4) (F.elt 0) (F.elt 7) (F.elt 1)=(5,5,7,2) ∧
    ∀ x : F, quartic 5 5 7 2 x ≠ 0 := by decide +kernel
theorem second : good 3 w ∧ value w 3 1=(true,3,6) ∧ value w 3 2=(true,1,0) ∧
    recover (F.elt 3) (F.elt 1) (F.elt 6) (F.elt 0)=(2,3,3,7) ∧
    ∀ x : F, quartic 2 3 3 7 x ≠ 0 := by decide +kernel
#print axioms only
#print axioms first
#print axioms second
end Septic.Parallel
