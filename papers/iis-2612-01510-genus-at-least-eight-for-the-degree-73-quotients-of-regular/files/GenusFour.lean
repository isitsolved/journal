import Std

/-! Local formulas for the degree 1022 quotient of the (2,4,6) cover.
    The finite checks use the same binary matrix encoding as GraphChecks.
    No imported algebraic hierarchy and no native decision procedure. -/
set_option autoImplicit false
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
namespace GenusFour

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
def field := List.range 8

/-- For j = H(0) gamma, j² = U and j P(c,d) j⁻¹ = P(c,d+c²+c).
    The second identity is cleared of inverses by right multiplication. -/
theorem graph_action :
    mm U (trp (H 0)) = H 0 ∧ det (H 0) = 1 ∧
    (field.all fun c => field.all fun d =>
      mm (P c (d ^^^ gf c c ^^^ c)) (mm (H 0) (trp (P c d))) == H 0) = true := by
  decide +kernel

/-- In the inner case v² = P(0,c²). In the outer case v² = P(0,c) U,
    equivalently v = (P(0,c) U) vᵀ on the matrix parts. -/
theorem centralizer_squares :
    (field.all fun c => field.all fun d =>
      let v := mm (P c d) (H 0)
      det (P c d) == 1 && det v == 1 &&
      mm (P c d) (P c d) == P 0 (gf c c) &&
      mm (mm (P 0 c) U) (trp v) == v) = true := by
  decide +kernel

/-- Fixed counts on the vector set reduce to two homogeneous equations in
    coordinates (y,z). The first coordinate has eight possible values. -/
def fixed (p : Mat) : Nat :=
  8 * ((field.map fun y => (field.filter fun z =>
     (gf p.b y ^^^ gf p.c z) == 0 && gf p.f z == 0).length).sum) - 1

def averaged (r : Mat) :=
  fixed r + fixed (mm r U) + fixed (mm r (mm U U)) +
  fixed (mm r (mm (mm U U) U))

theorem regular_unipotent :
    fixed I = 511 ∧ fixed U = 7 ∧ fixed (mm U U) = 63 ∧
    fixed (mm (mm U U) U) = 7 ∧ averaged I = 4*147 := by
  decide +kernel

theorem fiber_four :
    (field.all fun d => averaged (P 0 d) ≥ 4*35) = true := by
  decide +kernel

theorem orbit_counts :
    (511+7+7)/3 = 175 ∧ (511+7+63+7)/4 = 147 ∧
    (1022 : Int) - (511+2*147+175) = 2*22-2 := by decide +kernel

/-- Final numerical contradiction, conditional on the three local counts,
    the genus identity, distinct fibers, and the Hasse-Weil inequality. -/
theorem contradiction_at_five (g n a b c : Nat)
    (genus : 2*g + (511+2*147+175) = 1022+2)
    (fiber2 : 7 ≤ a) (fiber4 : 2*35 ≤ b) (fiber6 : 175 ≤ c)
    (disjoint : a+b+c ≤ n) (weil : n ≤ 25+1+2*g*5) : False := by
  omega

end GenusFour
