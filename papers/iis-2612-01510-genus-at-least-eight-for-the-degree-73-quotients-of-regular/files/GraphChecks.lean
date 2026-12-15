import Std

/-! Local order-eight computations in SL₃(8) extended by inverse transpose.
    Entries in F₂[t]/(t³+t+1) are stored as three binary digits, little endian.
    The finite checks use Lean kernel reduction only. -/
set_option autoImplicit false
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
namespace GraphChecks

def gf (x y : Nat) : Nat :=
  let v := (x*(y%2)) ^^^ ((2*x)*((y/2)%2)) ^^^ ((4*x)*(y/4))
  (v%8) ^^^ (v/8) ^^^ (2*(v/8))

structure Mat where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  e : Nat
  f : Nat
  g : Nat
  h : Nat
  i : Nat
  deriving DecidableEq, BEq

def trp (m : Mat) : Mat :=
  ⟨m.a, m.d, m.g, m.b, m.e, m.h, m.c, m.f, m.i⟩

def dot (a b c d e f : Nat) := gf a d ^^^ gf b e ^^^ gf c f
def mm (m n : Mat) : Mat :=
  ⟨dot m.a m.b m.c n.a n.d n.g, dot m.a m.b m.c n.b n.e n.h, dot m.a m.b m.c n.c n.f n.i,
   dot m.d m.e m.f n.a n.d n.g, dot m.d m.e m.f n.b n.e n.h, dot m.d m.e m.f n.c n.f n.i,
   dot m.g m.h m.i n.a n.d n.g, dot m.g m.h m.i n.b n.e n.h, dot m.g m.h m.i n.c n.f n.i⟩

def det (m : Mat) : Nat :=
  dot m.a m.b m.c (gf m.e m.i ^^^ gf m.f m.h)
                  (gf m.d m.i ^^^ gf m.f m.g) (gf m.d m.h ^^^ gf m.e m.g)

def H (b : Nat) : Mat := ⟨b,0,1,1,1,0,1,0,0⟩
def P (c d : Nat) : Mat := ⟨1,c,d,0,1,c,0,0,1⟩
def U := P 1 0
def I := P 0 0
def J : Mat := ⟨1,1,0,0,1,0,0,0,1⟩
def cg (p m : Mat) := mm (mm p m) (trp p)
def trace (b : Nat) :=
  let c := gf b b
  b ^^^ c ^^^ gf c c
def shift (b c : Nat) := b ^^^ c ^^^ gf c c
def field := List.range 8

theorem order_four :
    mm U U ≠ I ∧ mm (mm U U) (mm U U) = I := by decide +kernel

theorem square_and_det :
    (field.all fun b => det (H b) == 1 && mm U (trp (H b)) == H b) = true := by
  decide +kernel

theorem centralizer :
    (field.all fun c => field.all fun d =>
      det (P c d) == 1 && mm U (P c d) == mm (P c d) U) = true := by
  decide +kernel

theorem conjugation :
    (field.all fun b => field.all fun c => field.all fun d =>
      cg (P c d) (H b) == H (shift b c)) = true := by
  decide +kernel

theorem fifth :
    (field.all fun b => mm (mm U U) (H b) == H (b ^^^ 1)) = true := by
  decide +kernel

theorem inversion :
    (field.all fun b => det J == 1 && cg J (trp (H b)) == H b) = true := by
  decide +kernel

theorem trace_fibers :
    (field.all fun b => field.all fun a =>
      ((trace b == trace a) == (field.any fun c => shift b c == a))) = true := by
  decide +kernel

theorem trace_separation :
    (field.all fun b => trace b < 2 && trace (b ^^^ 1) != trace b &&
       (field.all fun c => trace (shift b c) == trace b)) = true := by
  decide +kernel

theorem unique_cube_root :
    (field.all fun b => (gf (gf b b) b == 1) == (b == 1)) = true := by
  decide +kernel

/-- The nontrivial entries of h = U hᵀ, in characteristic two. -/
def squareEntries (m : Mat) : Prop :=
  m.a = m.a ^^^ m.b ∧ m.b = m.d ^^^ m.e ∧ m.c = m.g ^^^ m.h ∧
  m.d = m.b ^^^ m.c ∧ m.e = m.e ^^^ m.f ∧ m.f = m.h ^^^ m.i ∧
  m.g = m.c ∧ m.h = m.f

theorem cancel_xor {a b : Nat} (e : a = a ^^^ b) : b = 0 := by
  calc b = a ^^^ (a ^^^ b) := by simp [← Nat.xor_assoc]
       _ = 0 := by rw [← e]; simp

theorem square_shape (m : Mat) (h : squareEntries m) :
    m = ⟨m.a,0,m.c,m.c,m.c,0,m.c,0,0⟩ := by
  obtain ⟨ab,be,_,dc,ef,fi,gc,hf⟩ := h
  have b := cancel_xor ab
  have f := cancel_xor ef
  have t := hf.trans f
  have i : m.i = 0 := by simpa [f,t] using fi.symm
  simp [b] at dc
  rw [b,dc] at be
  have e : m.e = m.c := by
    calc m.e = m.c ^^^ (m.c ^^^ m.e) := by simp [← Nat.xor_assoc]
         _ = m.c := by rw [← be]; simp
  calc m = ⟨m.a,m.b,m.c,m.d,m.e,m.f,m.g,m.h,m.i⟩ := rfl
       _ = _ := by rw [b,dc,e,f,gc,t,i]

/-- Entries of (U-I) p = p (U-I). -/
def centralEntries (m : Mat) : Prop :=
  m.d = 0 ∧ m.e = m.a ∧ m.f = m.b ∧ m.g = 0 ∧ m.h = m.d ∧ m.i = m.e

theorem central_shape (m : Mat) (h : centralEntries m) :
    m = ⟨m.a,m.b,m.c,0,m.a,m.b,0,0,m.a⟩ := by
  cases m
  simp [centralEntries] at h
  obtain ⟨_,_,_,_,_,_⟩ := h
  simp_all

end GraphChecks
