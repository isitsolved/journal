import OQP15.OrbitFailure
import OQP15.RankTwoPencil

/-!
# The rank-two lower spectral level in 3 by 3

Formal reconstruction of the local-filter argument of the supplied zeta7.pdf.
We use a proportional-row reduction and explicit two-row filters. All density,
PPT, product positivity and separability predicates are the ones in the supplied
OQP15 library by Romain Kocupyr (Apache-2.0). The imports supply the 2 by 3
PPT theorem, separation, Schmidt coordinates and elementary projection lemmas.
No rank-two endpoint theorem is assumed.

The public statements at the end use a real parameter a and the density
(I - a P)/(9 - 2 a), where P is any rank-two orthogonal projection.
-/

open scoped Matrix Kronecker ComplexOrder
open Matrix OpenQuantumProblem15
open OpenQuantumProblem15.PurityContact
open OpenQuantumProblem15.Maximal OpenQuantumProblem15.OrbitVariation
open OpenQuantumProblem15.Schmidt
namespace ZetaSeven
noncomputable section

/- Basic projection algebra. The smaller eigenvalue has multiplicity two. -/
def κ : ℝ := (1 + Real.sqrt 2) / 2

lemma kappa_gt : 1 < κ := by
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  unfold κ
  nlinarith [Real.sqrt_nonneg (2:ℝ)]

lemma kappa_pos : 0 < κ := lt_trans zero_lt_one kappa_gt

variable {n m : ℕ}

structure Plane (P : State n m) : Prop where
  herm : P.IsHermitian
  idem : P * P = P
  tr : P.trace = 2

def gap (P : State n m) : State n m := (κ:ℂ) • 1 - P

lemma Plane.psd {P : State n m} (hp : Plane P) : P.PosSemidef := by
  simpa only [hp.herm.eq,hp.idem] using posSemidef_self_mul_conjTranspose P

lemma Plane.compl {P : State n m} (hp : Plane P) : (1-P).PosSemidef := by
  have e : (1-P)*(1-P) = 1-P := by
    rw [sub_mul,mul_sub,mul_sub,mul_one,mul_one,one_mul,hp.idem]
    abel
  have hh : (1-P).IsHermitian := Matrix.isHermitian_one.sub hp.herm
  have hz := posSemidef_self_mul_conjTranspose (1-P)
  rw [show (1-P)ᴴ=1-P from hh.eq, e] at hz
  exact hz

lemma Plane.gap_pos {P : State n m} (hp : Plane P) : (gap P).PosSemidef := by
  have h : (0:ℂ) ≤ (κ:ℂ) - 1 := by exact_mod_cast sub_nonneg.mpr kappa_gt.le
  have hi := (Matrix.PosSemidef.one (n:=Fin n × Fin m) (R:=ℂ)).smul h
  rw [sub_smul,one_smul] at hi
  convert hi.add hp.compl using 1
  unfold gap
  abel

lemma Plane.conj {P U : State n m} (hp : Plane P) (hu : U ∈ unitaryGroup _ ℂ) :
    Plane (U * P * star U) := by
  refine ⟨(hp.psd.mul_mul_conjTranspose_same U).isHermitian,?_,?_⟩
  · simp only [Matrix.mul_assoc]
    rw [← Matrix.mul_assoc (star U) U, mem_unitaryGroup_iff'.mp hu, one_mul,
      ← Matrix.mul_assoc P P, hp.idem]
  · rw [trace_mul_cycle,mem_unitaryGroup_iff'.mp hu,one_mul,hp.tr]

lemma gap_conj {U : State n m} (hu : U ∈ unitaryGroup _ ℂ) (P : State n m) :
    gap (U*P*star U) = U*gap P*star U := by
  rw [gap,gap,mul_sub,Matrix.mul_smul,mul_one,sub_mul,Matrix.smul_mul,
    mem_unitaryGroup_iff.mp hu]

lemma rayleigh (a b : ℝ) : a^2+a*b ≤ κ*(a^2+b^2) := by
  have h : 4*κ*(κ-1) = 1 := by
    unfold κ
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  apply le_of_mul_le_mul_left _ (show 0 < 4*κ by have := kappa_pos; positivity)
  nlinarith only [sq_nonneg (a-2*κ*b),congrArg (fun x : ℝ => x*a^2) h]

lemma scalar (a b x y z : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (hz : x+y+z ≤ 2) :
    a^2*x+b^2*y+a*b*z ≤ κ*(a^2+b^2) := by
  have he := mul_le_mul_of_nonneg_left hz (mul_nonneg ha hb)
  rcases le_total b a with h|h
  · have hm := mul_le_mul_of_nonneg_left hx' (mul_nonneg ha (sub_nonneg.mpr h))
    have hn := mul_nonneg (mul_nonneg hb (sub_nonneg.mpr h)) hy
    linarith only [rayleigh a b,he,hm,hn]
  · have hm := mul_le_mul_of_nonneg_left hy' (mul_nonneg hb (sub_nonneg.mpr h))
    have hn := mul_nonneg (mul_nonneg ha (sub_nonneg.mpr h)) hx
    linarith only [rayleigh b a,he,hm,hn]

/- The 2 by 3 inequality. In Schmidt coordinates only the diagonal entries
   and the sum of the two off-diagonal entries at 01 and 10 remain. -/
lemma Plane.diag {P : State n m} (hp : Plane P) (i) :
    0 ≤ (P i i).re ∧ (P i i).re ≤ 1 := by
  refine ⟨(Complex.nonneg_iff.mp hp.psd.diag_nonneg).1,?_⟩
  have h := (Complex.nonneg_iff.mp (hp.compl.diag_nonneg (i:=i))).1
  simpa [sub_nonneg] using h

lemma Plane.cross {P : State 2 3} (hp : Plane P) :
    (P (0,0) (0,0)).re + (P (1,1) (1,1)).re +
    ((P (0,1) (1,0)).re + (P (1,0) (0,1)).re) ≤ 2 := by
  let v : Vec 2 3 := fun i => if i=(0,1) then 1 else if i=(1,0) then -1 else 0
  have h := (Complex.nonneg_iff.mp (hp.psd.dotProduct_mulVec_nonneg v)).1
  have ht := congrArg Complex.re hp.tr
  simp [v,Matrix.mulVec,dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ] at h
  simp [Matrix.trace,Fintype.sum_prod_type,Fin.sum_univ_succ] at ht
  linarith only [h,ht,(hp.diag (0,2)).1,(hp.diag (1,2)).1]

lemma Plane.diag_pt {P : State 2 3} (hp : Plane P)
    (s : Fin 2 → ℝ) (hs : ∀ i, 0 ≤ s i) :
    0 ≤ (form (partialTranspose (gap P)) (diagV Fin.castSuccEmb s)).re := by
  have h := scalar (s 0) (s 1) _ _ _ (hs 0) (hs 1)
    (hp.diag (0,0)).1 (hp.diag (0,0)).2 (hp.diag (1,1)).1 (hp.diag (1,1)).2 hp.cross
  simp [form,partialTranspose,gap,Matrix.mulVec,dotProduct,Fintype.sum_prod_type,
    Fin.sum_univ_succ,diagV,Matrix.one_apply,Complex.mul_re]
  linarith only [h]

lemma Plane.ppt {P : State 2 3} (hp : Plane P) : IsPPT (gap P) := by
  have hh := pt_hermitian hp.gap_pos.isHermitian
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hh (fun v => ?_)
  change 0 ≤ form (partialTranspose (gap P)) v
  rw [(form_real hh v).2]
  refine Complex.nonneg_iff.mpr ⟨?_,by simp⟩
  rw [Complex.ofReal_re]
  obtain ⟨B,hB,C,hC,s,hs,he⟩ := schmidt Fin.castSuccEmb v
  have h := (hp.conj (tensor_unit hB (conjB_unit hC))).diag_pt s hs
  rw [← he,gap_conj (tensor_unit hB (conjB_unit hC)),local_pt] at h
  have hv := tensor_unit hB hC
  unfold form at h ⊢
  rw [mulVec_mulVec,Matrix.mul_assoc,mem_unitaryGroup_iff'.mp hv,Matrix.mul_one,
    ← mulVec_mulVec,move_inner hv] at h
  exact h

/- Compression through an arbitrary first-factor filter. -/
abbrev RowFilter := Matrix (Fin 2) (Fin 3) ℂ
abbrev Lift := Matrix (Fin 2 × Fin 3) (Fin 3 × Fin 3) ℂ
def liftC (C : RowFilter) : Lift := C ⊗ₖ (1 : RankTwo.Factor)

lemma pull_product (C : RowFilter) (a : Fin 2 → ℂ) (b : Fin 3 → ℂ) :
    (liftC C)ᴴ *ᵥ Pair.prod a b = Pair.prod (Cᴴ *ᵥ a) b := by
  rw [liftC,conjTranspose_kronecker,conjTranspose_one]
  funext ⟨i,j⟩
  simp [Matrix.mulVec,dotProduct,Pair.prod,Fintype.sum_prod_type,
    kroneckerMap_apply,Matrix.one_apply,ite_mul,mul_ite]
  ring

lemma compress_bp {W : State 3 3} (hw : IsProductPositive W) (C : RowFilter) :
    IsProductPositive (liftC C * W * (liftC C)ᴴ) := by
  let T := liftC C
  refine ⟨?_,fun a b => ?_⟩
  · rw [IsHermitian,conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_mul,
      hw.1.eq,← Matrix.mul_assoc]
  · change 0 ≤ (star (Pair.prod a b) ⬝ᵥ (T * W * Tᴴ) *ᵥ Pair.prod a b).re
    have e : star (Tᴴ *ᵥ Pair.prod a b) = star (Pair.prod a b) ᵥ* T := by
      rw [star_mulVec,conjTranspose_conjTranspose]
    rw [← mulVec_mulVec,← mulVec_mulVec,dotProduct_mulVec,← e]
    unfold T
    rw [pull_product]
    exact hw.2 _ _

lemma Plane.compressed {P : State 3 3} (hp : Plane P) (T : Lift)
    (h : P * (Tᴴ*T) * P = P) : Plane (T * P * Tᴴ) := by
  refine ⟨(hp.psd.mul_mul_conjTranspose_same T).isHermitian,?_,?_⟩
  · calc
      _ = T * (P * (Tᴴ*T) * P) * Tᴴ := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [h]
  · calc
      _ = (Tᴴ*T*P).trace := trace_mul_cycle _ _ _
      _ = (P * (Tᴴ*T) * P).trace := by
        rw [trace_mul_cycle P, hp.idem,trace_mul_comm]
      _ = _ := by rw [h,hp.tr]

lemma filter_pay {W P : State 3 3} (hw : IsProductPositive W) (hp : Plane P)
    (C : RowFilter) (F : State 3 3) (hF : (liftC C)ᴴ * liftC C = F)
    (h : P * F * P = P) :
    0 ≤ (W * ((κ:ℂ) • F - F * P * F)).trace.re := by
  let T := liftC C
  have hp' := hp.compressed T (by rw [show Tᴴ*T=F from hF,h])
  have hh := OrbitWeight.ppt_pay (compress_bp hw C) hp'.gap_pos hp'.ppt
  have he : Tᴴ * gap (T * P * Tᴴ) * T = (κ:ℂ) • F - F * P * F := by
    rw [gap,Matrix.mul_sub,Matrix.mul_smul,Matrix.mul_one,Matrix.sub_mul,Matrix.smul_mul,
      show Tᴴ*T=F from hF]
    apply congrArg (fun Z : State 3 3 => (κ:ℂ) • F - Z)
    rw [← show Tᴴ*T=F from hF]
    simp only [Matrix.mul_assoc]
  rw [← he]
  change 0 ≤ (T * W * Tᴴ * gap (T * P * Tᴴ)).trace.re at hh
  rw [Matrix.mul_assoc T W,Matrix.mul_assoc T,trace_mul_comm T] at hh
  simpa only [Matrix.mul_assoc] using hh

/- A local operator supported on the last column. No eigenspaces of the filter have
   to be chosen. For the two roots of t^2 = 1 + 2 r t the displayed
   rectangular filter has Gram matrix I + t(D + D*). -/
abbrev Local := Fin 3 → ℂ
def col2 (z : Local) : RankTwo.Factor := Matrix.of fun i j => if j=2 then z i else 0
def D (z : Local) : State 3 3 := col2 z ⊗ₖ (1 : RankTwo.Factor)
def C (z : Local) (t : ℝ) : RowFilter :=
  !![1,0,(t:ℂ)*z 0; 0,1,(t:ℂ)*z 1]
def J (z : Local) : State 3 3 := D z + star (D z)
def UnitHead (z : Local) : Prop := star (z 0)*z 0 + star (z 1)*z 1 = 1

lemma gram_local {z : Local} (hz : UnitHead z) {t : ℝ}
    (ht : t^2 = 1 + 2*(z 2).re*t) :
    (C z t)ᴴ * C z t = 1 + (t:ℂ) • (col2 z + (col2 z)ᴴ) := by
  have h2 : (t:ℂ)^2 = 1 + (z 2 + star (z 2)) * (t:ℂ) := by
    rw [Complex.star_def,Complex.add_conj]
    exact_mod_cast ht
  unfold UnitHead at hz
  ext i j : 2
  fin_cases i <;> fin_cases j <;>
    simp [C,col2,Matrix.mul_apply,Fin.sum_univ_two]
  simp only [Complex.star_def] at hz h2
  linear_combination (t:ℂ)^2 * hz + h2

lemma gram {z : Local} (hz : UnitHead z) {t : ℝ}
    (ht : t^2 = 1 + 2*(z 2).re*t) :
    (liftC (C z t))ᴴ * liftC (C z t) = 1 + (t:ℂ) • J z := by
  rw [liftC,conjTranspose_kronecker,← mul_kronecker_mul,conjTranspose_one,one_mul,
    gram_local hz ht,add_kronecker,one_kronecker_one,smul_kronecker,add_kronecker]
  unfold J D
  rw [show star (col2 z ⊗ₖ (1 : RankTwo.Factor)) =
      (col2 z ⊗ₖ (1 : RankTwo.Factor))ᴴ from rfl,conjTranspose_kronecker,conjTranspose_one]

lemma two_roots (a b c r : ℝ)
    (h : ∀ t : ℝ, t^2 = 1 + 2*r*t → 0 ≤ a+t*b+t^2*c) : 0 ≤ a+c := by
  let s := Real.sqrt (1+r^2)
  have hs : s^2 = 1+r^2 := Real.sq_sqrt (by positivity)
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have h₁ : 0 < r+s := by nlinarith
  have h₂ : r-s < 0 := by nlinarith
  have step (t : ℝ) (ht : t^2 = 1 + 2*r*t) : 0 ≤ a+c+t*(b+2*r*c) := by
    have hh := h t ht
    rw [ht] at hh
    linarith only [hh]
  rcases le_total 0 (b+2*r*c) with hp|hn
  · linarith only [step (r-s) (by nlinarith only [hs]),mul_nonpos_of_nonpos_of_nonneg h₂.le hp]
  · linarith only [step (r+s) (by nlinarith only [hs]),mul_nonpos_of_nonneg_of_nonpos h₁.le hn]

lemma square_id (H P : State 3 3) (t : ℝ) :
    let F := 1 + (t:ℂ) • H
    (κ:ℂ) • F - F * P * F =
      gap P + (t:ℂ) • ((κ:ℂ) • H - H*P - P*H) - ((t^2:ℝ):ℂ) • (H*P*H) := by
  dsimp only [gap]
  simp only [Matrix.add_mul,Matrix.mul_add,Matrix.smul_mul,Matrix.mul_smul,
    Matrix.one_mul,Matrix.mul_one,Complex.ofReal_pow]
  module

lemma real_filter {P W : State 3 3} (hw : IsProductPositive W) (hp : Plane P)
    {z : Local} (hz : UnitHead z) (he : P * D z * P = 0) :
    0 ≤ (W * gap P).trace.re - (W * (J z * P * J z)).trace.re := by
  have hs : P * star (D z) * P = 0 := by
    have hh := congrArg star he
    rw [star_mul,star_mul,show star P=P from hp.herm.eq,star_zero,← Matrix.mul_assoc] at hh
    exact hh
  have hj : P * J z * P = 0 := by rw [J,mul_add,add_mul,he,hs,zero_add]
  rw [sub_eq_add_neg]
  refine two_roots _ (W * ((κ:ℂ) • J z - J z*P - P*J z)).trace.re _ (z 2).re ?_
  intro t ht
  have hh := filter_pay hw hp (C z t) _ (gram hz ht) (by
    rw [mul_add,mul_one,Matrix.mul_smul,add_mul,Matrix.smul_mul,hj,smul_zero,add_zero,hp.idem])
  rw [square_id,Matrix.mul_sub,Matrix.mul_add,Matrix.mul_smul,Matrix.mul_smul,
    trace_sub,trace_add,trace_smul,trace_smul,smul_eq_mul,smul_eq_mul,
    Complex.sub_re,Complex.add_re,Complex.re_ofReal_mul,Complex.re_ofReal_mul] at hh
  linarith only [hh]

lemma phase_D (z : Local) : D (Complex.I • z) = Complex.I • D z := by
  have h : col2 (Complex.I • z) = Complex.I • col2 z := by
    ext i j : 2
    simp [col2,mul_ite]
  rw [D,D,h,smul_kronecker]

lemma phase_unit {z : Local} (h : UnitHead z) : UnitHead (Complex.I • z) := by
  unfold UnitHead at *
  simp only [Pi.smul_apply,smul_eq_mul,star_mul,Complex.star_def,Complex.conj_I] at *
  linear_combination h - (z 0 * starRingEnd ℂ (z 0) + z 1 * starRingEnd ℂ (z 1)) * Complex.I_sq

lemma phase_sum (z : Local) (P : State 3 3) :
    J z * P * J z + J (Complex.I • z) * P * J (Complex.I • z) =
    (2:ℂ) • (D z * P * star (D z) + star (D z) * P * D z) := by
  unfold J
  rw [phase_D,star_smul,Complex.star_def,Complex.conj_I]
  rw [neg_smul,← sub_eq_add_neg,← smul_sub,Matrix.smul_mul,Matrix.smul_mul,
    Matrix.mul_smul,smul_smul,Complex.I_mul_I,neg_one_smul]
  simp only [Matrix.add_mul,Matrix.mul_add,Matrix.sub_mul,Matrix.mul_sub]
  module

/- The two remaining cross terms have positive product support. -/
def row₂ (x : Vec 3 3) : Local := fun j => x (2,j)

lemma D_apply (z : Local) (x : Vec 3 3) :
    D z *ᵥ x = Pair.prod z (row₂ x) := by
  funext ⟨i,j⟩
  simp [D,col2,row₂,Matrix.mulVec,dotProduct,Fintype.sum_prod_type,
    kroneckerMap_apply,Matrix.one_apply,ite_mul,mul_ite,Pair.prod]

lemma D_star_apply (z : Local) (x : Vec 3 3) :
    star (D z) *ᵥ x = Pair.prod (Pi.single 2 1)
      (fun j => ∑ i, star (z i) * x (i,j)) := by
  funext ⟨i,j⟩
  change ((D z)ᴴ *ᵥ x) _ = _
  rw [D,conjTranspose_kronecker,conjTranspose_one]
  by_cases hi : i=2
  · subst i
    simp [col2,mulVec,dotProduct,Fintype.sum_prod_type,kroneckerMap_apply,
      Matrix.one_apply,ite_mul,mul_ite,Pair.prod]
  · simp [col2,mulVec,dotProduct,kroneckerMap_apply,Matrix.one_apply,
      Pair.prod,hi]

lemma product_pay {W P : State 3 3} (hw : IsProductPositive W) (hp : Plane P)
    {M : State 3 3} (h : ∀ x, ∃ a b, M *ᵥ x = Pair.prod a b) :
    0 ≤ (W * (M * P * star M)).trace.re := by
  obtain ⟨x,y,_,e⟩ := RankTwo.split_projection hp.herm hp.idem hp.tr
  obtain ⟨a,b,ha⟩ := h x
  obtain ⟨c,d,hc⟩ := h y
  rw [e,mul_add,add_mul,proj_conj,proj_conj,RankTwo.plane_eval,ha,hc]
  exact add_nonneg (hw.2 _ _) (hw.2 _ _)

lemma combined {P W : State 3 3} (hw : IsProductPositive W) (hp : Plane P)
    {z : Local} (hz : UnitHead z) (he : P * D z * P = 0) :
    0 ≤ (W * gap P).trace.re := by
  have hm : P * D (Complex.I • z) * P = 0 := by
    rw [phase_D,Matrix.mul_smul,Matrix.smul_mul,he,smul_zero]
  have h₁ := real_filter hw hp hz he
  have h₂ := real_filter hw hp (phase_unit hz) hm
  have h₃ := product_pay hw hp (M:=D z) (fun x => ⟨_,_,D_apply z x⟩)
  have h₄ := product_pay hw hp (M:=star (D z)) (fun x => ⟨_,_,D_star_apply z x⟩)
  rw [star_star] at h₄
  have e := congrArg (fun X => (W * X).trace.re) (phase_sum z P)
  simp only [Matrix.mul_add,trace_add,Complex.add_re,Matrix.mul_smul,trace_smul,
    smul_eq_mul,two_mul] at e
  linarith only [h₁,h₂,h₃,h₄,e]

/- Two row constraints, followed by a single complex pencil reduction. -/
lemma orth2 (a b : ℂ) :
    ∃ u v : ℂ, star u*u+star v*v=1 ∧ a*u+b*v=0 := by
  by_cases h : a=0 ∧ b=0
  · exact ⟨1,0,by simp,by simp [h.1]⟩
  have hn : (![b,-a] : Fin 2 → ℂ) ≠ 0 := by
    intro he
    apply h
    constructor
    · simpa using congrFun he 1
    · simpa using congrFun he 0
  obtain ⟨c,_,hc⟩ := normalize_factor hn
  refine ⟨c*b,c*(-a),?_,by ring⟩
  simpa [dotProduct,Fin.sum_univ_two] using hc

lemma two_rows (a b : Local) (h : a 2 ≠ 0) :
    ∃ z, UnitHead z ∧ a ⬝ᵥ z = 0 ∧ b ⬝ᵥ z = 0 := by
  obtain ⟨u,v,hu,hv⟩ := orth2 (b 0 * a 2 - a 0 * b 2) (b 1 * a 2 - a 1 * b 2)
  let w := -(a 0*u+a 1*v)/a 2
  refine ⟨![u,v,w],hu,?_,?_⟩
  · simp [dotProduct,Fin.sum_univ_succ,w]
    field_simp
    ring
  · simp [dotProduct,Fin.sum_univ_succ,w]
    apply mul_right_cancel₀ h
    field_simp
    linear_combination hv

def coef (x : Vec 3 3) (f : Local) : Local :=
  fun i => star (fun j => x (i,j)) ⬝ᵥ f

lemma row_pair (x : Vec 3 3) (f z : Local) :
    star x ⬝ᵥ Pair.prod z f = coef x f ⬝ᵥ z := by
  simp only [dotProduct,Fintype.sum_prod_type,Pi.star_apply,Pair.prod,coef,Finset.sum_mul]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

lemma dyad_vanish {x y : Vec 3 3} {M : State 3 3}
    (h : star x ⬝ᵥ M *ᵥ y = 0) : proj x * M * proj y = 0 := by
  rw [proj,proj,Matrix.mul_assoc,Matrix.mul_vecMulVec,Matrix.mul_vecMulVec,dyad_vec,h]
  simp

lemma kill {x y : Vec 3 3} (c : ℂ) (he : row₂ y = c • row₂ x) :
    ∃ z, UnitHead z ∧ (proj x+proj y)*D z*(proj x+proj y) = 0 := by
  let a := coef x (row₂ x)
  let b := coef y (row₂ x)
  have hol : ∃ z, UnitHead z ∧ a ⬝ᵥ z=0 ∧ b ⬝ᵥ z=0 := by
    by_cases h : row₂ x=0
    · refine ⟨![1,0,0],by simp [UnitHead],?_,?_⟩ <;> simp [a,b,h,coef,dotProduct]
    · apply two_rows
      change star (row₂ x) ⬝ᵥ row₂ x ≠ 0
      exact mt dotProduct_star_self_eq_zero.mp h
  obtain ⟨z,hz,ha,hb⟩ := hol
  have h₁ : star x ⬝ᵥ D z *ᵥ x = 0 := by rw [D_apply,row_pair]; exact ha
  have h₂ : star y ⬝ᵥ D z *ᵥ x = 0 := by rw [D_apply,row_pair]; exact hb
  have hy : D z *ᵥ y = c • (D z *ᵥ x) := by
    rw [D_apply,D_apply,he]
    funext p
    simp only [Pair.prod,Pi.smul_apply,smul_eq_mul]
    ring
  have h₃ : star x ⬝ᵥ D z *ᵥ y = 0 := by rw [hy,dotProduct_smul,h₁,smul_zero]
  have h₄ : star y ⬝ᵥ D z *ᵥ y = 0 := by rw [hy,dotProduct_smul,h₂,smul_zero]
  refine ⟨z,hz,?_⟩
  rw [add_mul,add_mul,mul_add,mul_add,dyad_vanish h₁,dyad_vanish h₂,
    dyad_vanish h₃,dyad_vanish h₄]
  simp

/- As in the pencil argument of OQP15.RankTwoPencil, use a complex eigenvalue.
   We need proportional rows only, hence no change of orthonormal frame. -/
lemma pencil {P : State 3 3} (hp : Plane P) :
    ∃ x y : Vec 3 3, ∃ c : ℂ, P = proj x + proj y ∧ (mat y - c • mat x).det = 0 := by
  obtain ⟨x,y,_,e⟩ := RankTwo.split_projection hp.herm hp.idem hp.tr
  by_cases h : (mat x).det = 0
  · exact ⟨y,x,0,e.trans (add_comm _ _),by simpa⟩
  let L := (mat x)⁻¹ * mat y
  obtain ⟨a,ha⟩ := Module.End.exists_eigenvalue L.mulVecLin
  obtain ⟨v,hv⟩ := ha.exists_hasEigenvector
  have eq : L *ᵥ v = a • v := hv.apply_eq_smul
  have mul : mat x * L = mat y := by
    rw [show L = (mat x)⁻¹ * mat y from rfl,← Matrix.mul_assoc,
      Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr h),one_mul]
  refine ⟨x,y,a,e,exists_mulVec_eq_zero_iff.mp ⟨v,hv.2,?_⟩⟩
  rw [sub_mulVec,smul_mulVec,← mul,← mulVec_mulVec,eq,Matrix.mulVec_smul,sub_self]

lemma generic {W P : State 3 3} (hw : IsProductPositive W) (hp : Plane P) :
    0 ≤ (W * gap P).trace.re := by
  obtain ⟨x,y,c,e,hd⟩ := pencil hp
  obtain ⟨A,hA,hr⟩ := RankTwo.null_row hd
  let U := A ⊗ₖ (1 : RankTwo.Factor)
  have hu : U ∈ unitaryGroup _ ℂ := tensor_unit hA (Submonoid.one_mem _)
  have he : row₂ (U *ᵥ y) = c • row₂ (U *ᵥ x) := by
    funext j
    change mat ((A ⊗ₖ (1 : RankTwo.Factor)) *ᵥ y) 2 j =
      c * mat ((A ⊗ₖ (1 : RankTwo.Factor)) *ᵥ x) 2 j
    rw [mat_action,mat_action,transpose_one,mul_one,mul_one]
    have hh := hr j
    rw [Matrix.mul_sub,Matrix.mul_smul,Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul] at hh
    exact sub_eq_zero.mp hh
  obtain ⟨z,hz,hzero⟩ := kill c he
  have hf : U * P * star U = proj (U *ᵥ x) + proj (U *ᵥ y) := by
    rw [e,mul_add,add_mul,proj_conj,proj_conj]
  rw [← hf] at hzero
  have hW : IsProductPositive (U * W * star U) := rotated_bp A 1 hw
  have hh := combined hW (hp.conj hu) hz hzero
  rw [gap_conj hu,rotate_pair hu] at hh
  exact hh

/-- Sharp trace bound for every Hermitian product-positive operator. -/
theorem bp_rank_two_upper (P W : State 3 3) (hPh : P.IsHermitian)
    (hPi : P * P = P) (hPtr : P.trace = 2) (hw : IsProductPositive W) :
    (W * P).trace.re ≤ κ * W.trace.re := by
  have hh := generic hw (show Plane P from ⟨hPh,hPi,hPtr⟩)
  rw [gap,Matrix.mul_sub,Matrix.mul_smul,mul_one,trace_sub,trace_smul,smul_eq_mul,
    Complex.sub_re,Complex.re_ofReal_mul] at hh
  exact sub_nonneg.mp hh

def α : ℝ := 2 * (Real.sqrt 2 - 1)

lemma root : α * κ = 1 := by
  unfold α κ
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

lemma alpha_pos : 0 < α := by
  exact pos_of_mul_pos_left (show 0 < α * κ by rw [root]; norm_num) kappa_pos.le

lemma alpha_lt : α < 1 := by nlinarith [kappa_gt,alpha_pos,root]

def state (P : State 3 3) (a : ℝ) : State 3 3 :=
  ((9 - 2*a : ℝ) : ℂ)⁻¹ • (1 - (a:ℂ) • P)

lemma density {P : State 3 3} (hp : Plane P) {a : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1) :
    IsDensityMatrix (state P a) := by
  have h : 0 < 9 - 2*a := by linarith
  constructor
  · apply PosSemidef.smul _ (show (0:ℂ) ≤ ((9-2*a:ℝ):ℂ)⁻¹ by
      rw [← Complex.ofReal_inv]
      exact_mod_cast (inv_pos.mpr h).le)
    have ht := (PosSemidef.one (n:=Fin 3 × Fin 3) (R:=ℂ)).smul
      (show (0:ℂ) ≤ 1-(a:ℂ) by exact_mod_cast sub_nonneg.mpr hb)
    have hs := hp.compl.smul (show (0:ℂ) ≤ (a:ℂ) by exact_mod_cast ha)
    rw [sub_smul,one_smul] at ht
    rw [smul_sub] at hs
    convert ht.add hs using 1
    abel
  · rw [state,trace_smul,trace_sub,trace_one,trace_smul,hp.tr,smul_eq_mul,smul_eq_mul]
    have hn : ((9-2*a:ℝ):ℂ) ≠ 0 := by exact_mod_cast h.ne'
    convert inv_mul_cancel₀ hn using 2
    norm_num
    ring

lemma separable {P : State 3 3} (hp : Plane P) {a : ℝ} (ha : 0 ≤ a) (hb : a ≤ α) :
    OpenQuantumProblem15.IsSeparable (state P a) := by
  by_contra hn
  obtain ⟨W,hw,ht,hd⟩ := separate (by decide : 0<3) (by decide : 0<3)
    (density hp ha (hb.trans alpha_lt.le)) hn
  have hw' := bp_rank_two_upper _ W hp.herm hp.idem hp.tr hw
  rw [ht,mul_one] at hw'
  have h : 0 < 9-2*a := by linarith [alpha_lt]
  rw [state,Matrix.mul_smul,trace_smul,smul_eq_mul,← Complex.ofReal_inv,
    Complex.re_ofReal_mul,Matrix.mul_sub,mul_one,Matrix.mul_smul,trace_sub,trace_smul,
    smul_eq_mul,Complex.sub_re,Complex.re_ofReal_mul,ht] at hd
  exact hd.not_ge (mul_nonneg (inv_pos.mpr h).le
    (sub_nonneg.mpr ((mul_le_mul_of_nonneg_left hw' ha).trans
      ((mul_le_mul_of_nonneg_right hb kappa_pos.le).trans root.le))))

/-- All parameters up to and including the endpoint, on the full unitary orbit. -/
theorem zeta7_interval (P : State 3 3) (hPh : P.IsHermitian)
    (hPi : P * P = P) (hPtr : P.trace = 2) (a : ℝ) (ha : 0 ≤ a) (hb : a ≤ α) :
    IsAbsolutelySeparable (state P a) := by
  have hp : Plane P := ⟨hPh,hPi,hPtr⟩
  intro U hu
  have e : U * state P a * star U = state (U*P*star U) a := by
    rw [state,state,Matrix.mul_smul,Matrix.smul_mul,Matrix.mul_sub,mul_one,Matrix.mul_smul,
      sub_mul,Matrix.smul_mul,mem_unitaryGroup_iff.mp hu]
  rw [e]
  exact separable (hp.conj hu) ha hb

theorem zeta7_endpoint (P : Matrix (Fin 3 × Fin 3) (Fin 3 × Fin 3) ℂ)
    (hPh : P.IsHermitian) (hPi : P * P = P) (hPtr : P.trace = 2) :
    IsAbsolutelySeparable
      (((9 - 2 * (2 * (Real.sqrt 2 - 1)) : ℝ) : ℂ)⁻¹ •
        (1 - ((2 * (Real.sqrt 2 - 1) : ℝ) : ℂ) • P)) :=
  zeta7_interval P hPh hPi hPtr α alpha_pos.le le_rfl

/- The minor on 00 and 11 from the supplied draft. -/
namespace Example

def u : Vec 3 3 := fun i => if i=(0,0) then 1 else 0
def v : Vec 3 3 := fun i => if i=(0,1) ∨ i=(1,0) then 1 else 0
def E : State 3 3 := proj u + (1/2:ℂ) • proj v

lemma plane : Plane E := by
  have h₁ : star u ⬝ᵥ u = 1 := by
    norm_num [dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ,u]
  have h₂ : star v ⬝ᵥ v = 2 := by
    norm_num [dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ,v]
  have h₃ : star u ⬝ᵥ v = 0 := by
    norm_num [dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ,u,v]
  have h₄ : star v ⬝ᵥ u = 0 := by
    norm_num [dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ,u,v]
  constructor
  · exact (proj_hermitian _).add ((proj_hermitian _).smul (by simp [IsSelfAdjoint]))
  · change (dy u u + (1/2:ℂ) • dy v v) * (dy u u + (1/2:ℂ) • dy v v) =
      dy u u + (1/2:ℂ) • dy v v
    simp only [add_mul,mul_add,Matrix.smul_mul,Matrix.mul_smul,dy_mul,h₁,h₂,h₃,h₄,
      one_smul,zero_smul,smul_zero,add_zero,zero_add]
    module
  · rw [E,trace_add,trace_smul,proj,proj,trace_vecMulVec,trace_vecMulVec,
      dotProduct_comm,h₁,dotProduct_comm,h₂,smul_eq_mul]
    norm_num

def z (t : ℝ) : Vec 3 3 := fun i => if i=(0,0) then 1 else if i=(1,1) then t else 0

set_option maxHeartbeats 1000000 in
lemma minor (a : ℝ) :
    star (z (a/2)) ⬝ᵥ (partialTranspose (state E a)) *ᵥ z (a/2) =
      (((9-2*a)⁻¹ * (1-a-a^2/4) : ℝ) : ℂ) := by
  norm_num [z,state,E,proj,vecMulVec_apply,map_ofNat,partialTranspose,u,v,Matrix.one_apply,Matrix.mulVec,
    dotProduct,Fintype.sum_prod_type,Fin.sum_univ_succ]
  ring

end Example

theorem zeta7_sharp (a : ℝ) (ha : α < a) (hb : a ≤ 1) :
    ∃ P : State 3 3, P.IsHermitian ∧ P * P = P ∧ P.trace = 2 ∧
      IsDensityMatrix (state P a) ∧ ¬ IsAbsolutelyPPT (state P a) := by
  have hp := Example.plane
  have h := alpha_pos.trans ha
  refine ⟨Example.E,hp.herm,hp.idem,hp.tr,density hp h.le hb,?_⟩
  intro hall
  have ht := hall 1 (Submonoid.one_mem _)
  rw [one_mul,star_one,mul_one] at ht
  have hy := (Complex.nonneg_iff.mp (ht.dotProduct_mulVec_nonneg (Example.z (a/2)))).1
  rw [Example.minor,Complex.ofReal_re] at hy
  have hz : 1-α-α^2/4 = 0 := by
    unfold α
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  have hn : 1-a-a^2/4 < 0 := by nlinarith [alpha_pos]
  exact hy.not_gt (mul_neg_of_pos_of_neg (inv_pos.mpr (by linarith)) hn)

#check bp_rank_two_upper
#check zeta7_interval
#check zeta7_endpoint
#check zeta7_sharp
#print axioms bp_rank_two_upper
#print axioms density
#print axioms zeta7_interval
#print axioms zeta7_endpoint
#print axioms zeta7_sharp

end
end ZetaSeven
