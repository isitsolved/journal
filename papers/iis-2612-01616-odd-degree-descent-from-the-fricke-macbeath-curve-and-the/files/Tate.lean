import Std
namespace Tate77
set_option autoImplicit false
set_option maxHeartbeats 15000000
set_option maxRecDepth 8192
variable {K : Type} [Lean.Grind.CommRing K]
def c (t : K) := t*(t-1)
def b (t : K) := t*c t
def m (t : K) := 4*t^2-5*t-5
def p (t : K) := 49*b t+m t*(m t+7*(1-c t))
def q (t : K) := 343*b t*(m t+7*(1-c t))
def mul (t : K) (z w : K × K) : K × K :=
  (z.1*w.1+q t*z.2*w.2,z.1*w.2+z.2*w.1+p t*z.2*w.2)
def line (t k : K) : K × K := (343*b t,m t-7*k)
def vert (k : K) : K × K := (-49*k,1)
def N (t : K) :=
  mul t (mul t (line t 0) (line t 0))
    (mul t (mul t (line t (c t)) (line t (c t))) (line t (t-1)))
def W (t : K) :=
  mul t (mul t (vert (b t)) (vert (b t))) (mul t (vert (c t)) (vert (c t)))
def septic (t : K) := 25+175*t+224*t^2+56*t^3+140*t^4-224*t^5+672*t^6-96*t^7
def rest (t : K) := (2+2*t-3*t^2)^2*(2-5*t+4*t^2)^4*(-5+9*t-3*t^2)^3*septic t

theorem product (t u : K) (hu : u^2=p t*u+q t) (v w : K × K) :
    (mul t v w).1+(mul t v w).2*u = (v.1+v.2*u)*(w.1+w.2*u) := by
  unfold mul
  grind

theorem factor (t : K) : (N t).2*(W t).1-(N t).1*(W t).2 =
    11529602*t^6*(t-1)^4*(t-5)*rest t := by
  unfold N W mul line vert p q b c m rest septic
  grind

theorem derivative (t : K) :
    m t + 7*(1-c t) = 2*(1-c t)-t^2 := by
  unfold m c
  grind

theorem model (t : K) :
    ((1-c t)^2-4*b t)^2+24*(1-c t)*b t =
      t^8-12*t^7+42*t^6-56*t^5+35*t^4-14*t^2+4*t+1 := by
  unfold b c
  grind

#print axioms product
#print axioms factor
#print axioms derivative
#print axioms model
end Tate77
