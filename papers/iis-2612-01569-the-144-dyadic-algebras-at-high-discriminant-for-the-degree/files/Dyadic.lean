import Field8
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 8192
open Fano8 (F)
namespace Dyadic
structure Code where
  a : F
  b : F
  c : F
  d : F
  e : F
  f : F
  g : F
  h : F

def comp (x y : Code) : Code :=
  ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d+x.a*y.a,x.e+y.e+x.b*y.b+x.c*y.a,
   x.f+y.f+x.b*y.a,x.g+y.g+x.c*y.b,x.h+y.h+x.c*y.c⟩
theorem assoc (x y z : Code) : comp (comp x y) z = comp x (comp y z) := by
  unfold comp
  congr 1 <;> grind

def left (u s : F) (x : Code) := x.a+u*x.b+s*x.c
def mid (v t : F) (x : Code) := x.a+v*x.b+t*x.c
def cen (u v s t : F) (x : Code) :=
  x.d+u*v*x.e+(u+v)*x.f+(u*t+v*s)*x.g+s*t*x.h+
    v*x.a*x.b+t*x.a*x.c+u*t*x.b*x.c

theorem lift (u v s t : F) (x y : Code) (hil : s+t=u*v) :
    cen u v s t (comp x y) = cen u v s t x + cen u v s t y + left u s x * mid v t y := by
  unfold cen comp left mid
  grind

theorem anomaly (u v s t : F) (x y : Code) :
    cen u v s t (comp x y) = cen u v s t x + cen u v s t y + left u s x * mid v t y +
      (s+t+u*v)*x.c*y.a := by
  unfold cen comp left mid
  grind

theorem sign (b c d e : F) :
    (b+c)*(d+e)+b*d+c*e=b*e+c*d := by grind

def wide (x y : F) := x ≠ 0 ∧ y ≠ 0
instance (x y : F) : Decidable (wide x y) := by unfold wide; infer_instance

def exp (u v s : F) : Nat :=
  let p := u*v
  let t := p+s
  let a := u+v
  let b := u*t+v*s
  let L := [0,1,p,p+1,a,a+1,p+a,p+a+1]
  let w := if L.contains b then L.eraseDups.length else 2*L.eraseDups.length
  let j := 1 + (if wide u v then 1 else 0) + (if wide (1+u) (1+v) then 1 else 0)
  let r := if a=0 ∨ a=1 then 2 else 4
  2*(64-16/w+2*j)+(68-32/L.eraseDups.length)+(32-32/r)+16

def row (k : Nat) : Nat :=
  let u := F.elt (k/64)
  let v := F.elt (k/8)
  let s := F.elt k
  if (u=0 ∧ v=0) ∨ (u=1 ∧ v=1) then 0 else exp u v s

def code (k : Nat) : Nat :=
  let n := row k
  if n<228 then 0 else if n=228 then 1 else if n=232 then 1024 else
    if n=236 then 1024^2 else if n=240 then 1024^3 else 1024^4

def block (u : Nat) := ((List.range 64).map (fun i => code (64*u+i))).sum
theorem block0 : block 0 = 24600 := by decide +kernel
theorem block1 : block 1 = 24600 := by decide +kernel
theorem block2 : block 2 = 17188274196 := by decide +kernel
theorem block3 : block 3 = 17188274188 := by decide +kernel
theorem block4 : block 4 = 17188274196 := by decide +kernel
theorem block5 : block 5 = 17188274188 := by decide +kernel
theorem block6 : block 6 = 17188274196 := by decide +kernel
theorem block7 : block 7 = 17188274188 := by decide +kernel
theorem combine (g : Nat → Nat)
    (h0 : g 0 = 24600) (h1 : g 1 = 24600)
    (h2 : g 2 = 17188274196) (h3 : g 3 = 17188274188)
    (h4 : g 4 = 17188274196) (h5 : g 5 = 17188274188)
    (h6 : g 6 = 17188274196) (h7 : g 7 = 17188274188) :
    ((List.range 8).map g).sum = 144+144*1024+48*1024^2+96*1024^3 := by
  rw [show List.range 8 = [0,1,2,3,4,5,6,7] by rfl]
  simp only [List.map_cons,List.map_nil,h0,h1,h2,h3,h4,h5,h6,h7]
  rfl

theorem census : ((List.range 8).map block).sum = 144+144*1024+48*1024^2+96*1024^3 :=
  combine block block0 block1 block2 block3 block4 block5 block6 block7
#print axioms census
#print axioms lift
end Dyadic
