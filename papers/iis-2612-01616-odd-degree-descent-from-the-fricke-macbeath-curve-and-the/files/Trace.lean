import Std
set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace TriangleTrace
variable {R : Type} [Lean.Grind.CommRing R]
abbrev V (R : Type) := R × R × R × R
def idm : V R := (1,0,0,1)
def mm (A B : V R) : V R :=
  let (a,b,c,d) := A
  let (e,f,g,h) := B
  (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def tr (A : V R) := A.1 + A.2.2.2
def det (A : V R) := A.1*A.2.2.2 - A.2.1*A.2.2.1
def sc (x : R) (A : V R) : V R :=
  (x*A.1,x*A.2.1,x*A.2.2.1,x*A.2.2.2)
def plus (A B : V R) : V R :=
  (A.1+B.1,A.2.1+B.2.1,A.2.2.1+B.2.2.1,A.2.2.2+B.2.2.2)
def linear (A B p : V R) : V R :=
  let (a,b,c,d) := p
  plus (plus (sc a idm) (sc b A)) (plus (sc c B) (sc d (mm A B)))
def step (t : R) (p : V R) (l : Bool) : V R :=
  let (a,b,c,d) := p
  if l then (-b+c*t-d,a+c+d*t,d,-c) else (-c,-d,a+c,b+d)
theorem transition (A B p : V R) (ha : det A=1) (hb : det B=1)
    (hx : tr A=0) (hy : tr B=1) (l : Bool) :
    linear A B (step (tr (mm A B)) p l)=mm (linear A B p) (if l then A else B) := by
  rcases A with ⟨a,b,c,d⟩
  rcases B with ⟨e,f,g,h⟩
  rcases p with ⟨i,j,k,m⟩
  cases l <;> simp [det,tr,step,linear,sc,idm,plus,mm] at * <;> grind

def coef (t : R) (w : List Bool) : V R := w.foldl (step t) (1,0,0,0)
def eval (A B : V R) (w : List Bool) : V R :=
  w.foldl (fun u l => mm u (if l then A else B)) idm
def traceWord (t : R) (w : List Bool) : R :=
  let (a,_,c,d) := coef t w
  2*a+c+t*d

theorem trace_all (A B : V R) (ha : det A=1) (hb : det B=1)
    (hx : tr A=0) (hy : tr B=1) (w : List Bool) :
    tr (eval A B w) = traceWord (tr (mm A B)) w := by
  have aux (ls : List Bool) (p : V R) :
      ls.foldl (fun u l => mm u (if l then A else B)) (linear A B p) =
      linear A B (ls.foldl (step (tr (mm A B))) p) := by
    induction ls generalizing p with
    | nil => rfl
    | cons l ls ih =>
      simp only [List.foldl_cons]
      rw [← transition A B p ha hb hx hy l,ih]
  have init : linear A B (1,0,0,0) = idm := by
    simp [linear,sc,plus,idm];grind
  have z := aux w (1,0,0,0)
  rw [init] at z
  unfold eval traceWord coef
  rw [z]
  generalize List.foldl _ _ w = p
  rcases p with ⟨i,j,k,m⟩
  simp [linear,sc,idm,plus,tr] at *
  grind

theorem cyclo7 (z : R) (h : z^6-z^5+z^4-z^3+z^2-z+1=0) :
    (z^2+1)^3-(z^2+1)^2*z-2*(z^2+1)*z^2+z^3=0 := by grind
theorem cyclo9 (z : R) (h : z^6-z^3+1=0) :
    (z^2+1)^3-3*(z^2+1)*z^2-z^3=0 := by grind
theorem binary : ∀ t : Fin 2, t^3+t^2+1 ≠ 0 ∧ t^3+t+1 ≠ 0 := by decide +kernel
theorem area : 2*63*(42-21-14-6)=3*42 ∧ 2*27*(18-9-6-2)=3*18 := by decide
#print axioms transition
#print axioms trace_all
#print axioms cyclo7
#print axioms cyclo9
#print axioms binary
#print axioms area
end TriangleTrace
