import Std
set_option autoImplicit false
namespace CapAudit
set_option maxHeartbeats 1500000

structure Row where
  a : Int
  b : Int
  c : Int

def size (p : Row) := p.a+p.b+p.c
def V (p : Row) := p.a^2+p.b^2+p.c^2-p.a*p.b-p.b*p.c-p.c*p.a
def H (p : Row) := (3*p.a-size p)*(3*p.b-size p)*(3*p.c-size p)
def pairs (p : Row) := p.a^2+p.b^2+p.c^2
def triples (p : Row) := p.a^3+p.b^3+p.c^3+6*p.a*p.b*p.c

theorem pointwise (p : Row) :
    2*V p = 3*pairs p - (size p)^2 ∧ H p = 3*triples p - (size p)^3 := by
  unfold V H size pairs triples
  constructor <;> grind

theorem balanced (p : Row) : 0 ≤ V p ∧ (V p = 0 → H p = 0) := by
  have he : 2*V p = (p.a-p.b)^2 + (p.b-p.c)^2 + (p.c-p.a)^2 := by
    unfold V
    grind
  have sq (x : Int) : 0 ≤ x^2 ∧ (x^2 = 0 → x=0) := by
    have hx : x^2=x*x := by grind
    rw [hx]
    by_cases h : x ≥ 0
    · by_cases z : x=0
      · simp [z]
      · have : 0 < x*x := Int.mul_pos (by omega) (by omega)
        omega
    · have h' : 0 < (-x)*(-x) := Int.mul_pos (by omega) (by omega)
      simp only [Int.neg_mul_neg] at h'
      omega
  have h1 := sq (p.a-p.b)
  have h2 := sq (p.b-p.c)
  have h3 := sq (p.c-p.a)
  refine ⟨by omega, fun h => ?_⟩
  have z : 3*p.a-size p = 0 := by unfold size; omega
  simp [H,z]

def total {α : Type} (l : List α) (f : α → Int) : Int := (l.map f).sum
theorem cons {α : Type} (x : α) (l : List α) (f : α → Int) :
    total (x::l) f = f x + total l f := by simp [total]

theorem projected (l : List Row) (n : Int) (hs : ∀ p ∈ l, size p = n) :
    2*total l V = 3*total l pairs - (l.length : Int)*n^2 ∧
    total l H = 3*total l triples - (l.length : Int)*n^3 := by
  induction l with
  | nil => simp [total]
  | cons p l ih =>
    have h := ih (fun q hq => hs q (List.mem_cons_of_mem _ hq))
    have h' := pointwise p
    rw [hs p (by simp)] at h'
    simp only [cons,List.length_cons,Int.natCast_add,Int.natCast_one]
    constructor <;> grind

-- Uniform incidence: a nonzero difference or sum lies in r kernels.
theorem moments (l : List Row) (n r q : Int)
    (hs : ∀ p ∈ l, size p = n) (hl : (l.length : Int) = 3*r+1) (hq : q=6*r+3)
    (hp : total l pairs = r*n^2+(2*r+1)*n)
    (ht : total l triples = r*n^3+(2*r+1)*n) :
    2*total l V = n*(q-n) ∧ total l H = n*(q-n^2) := by
  have h := projected l n hs
  rw [hp,ht,hl] at h
  subst q
  constructor <;> grind

theorem critical (l : List Row) (hv : total l V = 253836)
    (hh : total l H = -17822376) :
    ∃ p ∈ l, 0 < V p ∧ 641*H p + 45006*V p ≤ 0 := by
  have aux (s : List Row)
      (bad : ¬∃ p ∈ s, 0 < V p ∧ 641*H p + 45006*V p ≤ 0) :
      total s V = 0 ∧ total s H = 0 ∨ 0 < 641*total s H + 45006*total s V := by
    induction s with
    | nil => simp [total]
    | cons x s ih =>
      have t := ih (fun ⟨y,hy,h⟩ => bad ⟨y, List.mem_cons_of_mem _ hy,h⟩)
      have b : ¬(0 < V x ∧ 641*H x + 45006*V x ≤ 0) := fun h => bad ⟨x,by simp,h⟩
      have z := balanced x
      rw [cons,cons]
      omega
  exact Classical.byContradiction fun h => by have := aux l h; omega

abbrev Term (α : Type) := Int × (α → Int)
def price {α : Type} (w : List (Term α)) (x : α) := total w (fun z => z.1*z.2 x)

theorem exchange {α : Type} (l : List α) (w : List (Term α)) :
    total l (price w) = total w (fun z => z.1 * total l z.2) := by
  induction w with
  | nil =>
    induction l with
    | nil => rfl
    | cons x l ih =>
      rw [cons,ih]
      simp [price,total]
  | cons z w ih =>
    have aux (s : List α) :
        total s (price (z::w)) = z.1 * total s z.2 + total s (price w) := by
      induction s with
      | nil => simp [total]
      | cons x s h =>
        simp only [cons,h]
        have e : price (z::w) x = z.1*z.2 x + price w x := cons _ _ _
        rw [e,Int.mul_add]
        omega
    rw [aux,ih,cons]

theorem certificate {α : Type} (l : List α) (w : List (Term α))
    (ok : ∀ z ∈ w, total l z.2 = 0 ∨ (0 ≤ z.1 ∧ 0 ≤ total l z.2))
    (negative : ∀ x ∈ l, price w x < 0) : l = [] := by
  have pos : 0 ≤ total w (fun z => z.1 * total l z.2) := by
    clear negative
    induction w with
    | nil => simp [total]
    | cons z w ih =>
      rw [cons]
      apply Int.add_nonneg _ (ih (fun u hu => ok u (List.mem_cons_of_mem _ hu)))
      rcases ok z (by simp) with h | h
      · simp [h]
      · exact Int.mul_nonneg h.1 h.2
  rw [← exchange] at pos
  clear ok
  have aux (s : List α) (h : ∀ x ∈ s, price w x < 0) :
      total s (price w) ≤ -(s.length : Int) := by
    induction s with
    | nil => simp [total]
    | cons x s ih =>
      have b := h x (by simp)
      have c := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
      rw [cons,List.length_cons]
      omega
  have := aux l negative
  exact List.length_eq_zero_iff.mp (by omega)

#print axioms moments
#print axioms critical
#print axioms certificate
end CapAudit

set_option autoImplicit false
namespace CapAudit
set_option maxHeartbeats 2500000
def checkTable {α : Type} (domain : List α) (w : List (Term α)) : Bool :=
  domain.all (fun a => decide (price w a < 0))

theorem checkTable_sound {α : Type} (domain l : List α) (w : List (Term α))
    (cover : ∀ a ∈ l, a ∈ domain)
    (admissible : ∀ z ∈ w, total l z.2 = 0 ∨ (0 ≤ z.1 ∧ 0 ≤ total l z.2))
    (ok : checkTable domain w = true) : l = [] := by
  apply certificate l w admissible
  intro a ha
  exact of_decide_eq_true (List.all_eq_true.mp ok a (cover a ha))

theorem swapTotal {α β : Type} (l : List α) (b : List β) (f : α → β → Int) :
    total l (fun x => total b (f x)) = total b (fun y => total l (fun x => f x y)) := by
  have add (g h : β → Int) :
      total b (fun y => g y + h y) = total b g + total b h := by
    induction b with
    | nil => simp [total]
    | cons x s ih =>
      rw [cons,cons,cons,ih]
      omega
  induction l with
  | nil =>
    clear add
    induction b with
    | nil => rfl
    | cons x s ih =>
      rw [cons, ← ih]
      simp [total]
  | cons x l ih =>
    rw [cons,ih,← add]
    rfl

theorem incidence {α β : Type} (l : List α) (b : List β) (f : α → β → Int)
    (z : β → Int) (g : α → Int) (n r : Int)
    (rows : ∀ x ∈ l, g x = total b (f x))
    (columns : ∀ y ∈ b, total l (fun x => f x y) = r+(2*r+1)*z y)
    (zero : total b z = n) :
    total l g = r*(b.length : Int)+(2*r+1)*n := by
  have ext {γ : Type} (s : List γ) (p q : γ → Int) (h : ∀ i ∈ s, p i = q i) :
      total s p = total s q := by
    induction s with
    | nil => rfl
    | cons x s ih =>
      rw [cons,cons,h x (by simp),ih (fun u hu => h u (List.mem_cons_of_mem _ hu))]
  rw [ext l g _ rows, swapTotal l b f, ext b _ _ columns, ← zero]
  clear rows columns zero
  induction b with
  | nil => simp [total]
  | cons y s ih =>
    rw [cons,cons,ih,List.length_cons]
    simp only [Int.natCast_add,Int.natCast_one]
    grind

def good (p : Row) : Bool :=
  decide (0 < V p ∧ 641*H p + 45006*V p ≤ 0)

def sortedRows : List Row :=
  (List.range 25).flatMap fun i =>
    (List.range (i + i/2 + 1)).map fun (j : Nat) =>
      let a := 88 + (i : Int)
      let b := a - (j : Int)
      ⟨a,b,264-a-b⟩

theorem covered (p : Row) (hs : size p = 264)
    (ha : p.a ≤ 112) (hab : p.b ≤ p.a) (hbc : p.c ≤ p.b) :
    p ∈ sortedRows := by
  unfold size at hs
  unfold sortedRows
  apply List.mem_flatMap.mpr
  refine ⟨(p.a-88).toNat, List.mem_range.mpr (by omega), List.mem_map.mpr ?_⟩
  refine ⟨(p.a-p.b).toNat, List.mem_range.mpr (by omega), ?_⟩
  cases p
  simp only at *
  congr 1 <;> omega

set_option maxRecDepth 8192
theorem counts : sortedRows.length = 469 ∧ (sortedRows.filter good).length = 119 := by
  decide +kernel

theorem lastProfiles :
    ((sortedRows.filter good).filter (fun p => decide (p.a ≤ 101))).map
      (fun p => (p.a,p.b,p.c)) =
        [(100,100,64),(101,101,62),(101,100,63),(101,99,64)] := by
  decide +kernel

#print axioms checkTable_sound
#print axioms incidence
#print axioms covered
#print axioms counts
#print axioms lastProfiles

def rows102 : List Row :=
  (List.range 9).flatMap fun (i : Nat) =>
    (List.range (3*i/2+1)).map fun (j : Nat) =>
      let a := 34 + (i : Int)
      let b := a - (j : Int)
      ⟨a,b,102-a-b⟩

def eligible (p : Row) : Bool := decide (p.b ≤ 40)
def rich (p : Row) : Int := if 40 < p.a then 1 else 0
def pq (p : Row) : Int := if p.a = 40 ∧ 39 ≤ p.b then 1 else 0
def basePrice : List (Term Row) :=
  [(-15432099000,fun p => 364*V p - 31977),
   (-514403000,fun p => 364*H p + 986850),
   (2481481481000,fun p => 1-364*rich p),
   (1000000000,fun p => 11684-364000*pq p)]

theorem baseChecked : checkTable (rows102.filter eligible) basePrice = true := by
  decide +kernel

theorem affineTotal (l : List Row) (g : Row → Int) (a b : Int) :
    total l (fun p => a*g p+b) = a*total l g+b*(l.length : Int) := by
  induction l with
  | nil => simp [total]
  | cons p l ih =>
    rw [cons,cons,ih,List.length_cons]
    simp only [Int.natCast_add,Int.natCast_one]
    grind

theorem forcePQ (l : List Row) (hl : l.length = 364)
    (profiles : ∀ p ∈ l, size p = 102 ∧ p.a ≤ 42 ∧ p.b ≤ 40 ∧ p.b ≤ p.a ∧ p.c ≤ p.b)
    (hv : total l V = 31977) (hh : total l H = -986850)
    (hr : total l rich ≤ 1) : 12 ≤ total l pq := by
  apply Classical.byContradiction
  intro h
  have cov : ∀ p ∈ l, p ∈ rows102.filter eligible := by
    intro p hp
    obtain ⟨h0,h1,h2,h3,h4⟩ := profiles p hp
    unfold size at h0
    apply List.mem_filter.mpr
    refine ⟨List.mem_flatMap.mpr ?_,by simp [eligible,h2]⟩
    refine ⟨(p.a-34).toNat,List.mem_range.mpr (by omega),List.mem_map.mpr ?_⟩
    refine ⟨(p.a-p.b).toNat,List.mem_range.mpr (by omega),?_⟩
    cases p
    simp only at *
    congr 1 <;> omega
  have A := affineTotal l V 364 (-31977)
  have B := affineTotal l H 364 986850
  have C := affineTotal l rich (-364) 1
  have D := affineTotal l pq (-364000) 11684
  rw [hl,hv] at A
  rw [hl,hh] at B
  rw [hl] at C D
  have empty := checkTable_sound _ l basePrice cov (by
    intro z hz
    simp only [basePrice,List.mem_cons,List.not_mem_nil,or_false] at hz
    rcases hz with rfl | rfl | rfl | rfl
    · left
      change total l (fun p => 364*V p + (-31977)) = 0
      omega
    · left
      change total l (fun p => 364*H p + 986850) = 0
      omega
    · right
      constructor
      · decide
      have q : (fun p => 1-364*rich p) = (fun p => -364*rich p+1) := by
        funext p
        omega
      simp only [q]
      omega
    · right
      constructor
      · decide
      have q : (fun p => 11684-364000*pq p) = (fun p => -364000*pq p+11684) := by
        funext p
        omega
      simp only [q]
      omega) baseChecked
  simp [empty] at hl
#print axioms baseChecked
#print axioms forcePQ
end CapAudit
