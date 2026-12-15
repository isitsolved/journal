import Std
set_option autoImplicit false
namespace Inversion
universe u v w
variable {A : Type u} {B : Type v} {C : Type w}

def total (l : List A) (f : A → Int) : Int :=
  match l with
  | [] => 0
  | a::r => f a + total r f

theorem distribute (l : List A) (f g : A → Int) :
    total l (fun a => f a + g a) = total l f + total l g := by
  induction l with
  | nil => rfl
  | cons a r ih => simp only [total, ih]; omega

theorem scale (l : List A) (k : Int) (f : A → Int) :
    total l (fun a => k*f a) = k*total l f := by
  induction l with
  | nil => simp [total]
  | cons a r ih => simp only [total, ih, Int.mul_add]

theorem switch (l : List A) (m : List B) (f : A → B → Int) :
    total l (fun a => total m (f a)) = total m (fun b => total l (fun a => f a b)) := by
  induction l with
  | nil =>
    simp only [total]
    induction m with
    | nil => rfl
    | cons b s ih => simp only [total]; omega
  | cons a r ih => simp only [total, ih, distribute]

theorem equal_on (l : List A) (f g : A → Int) (e : ∀ a ∈ l, f a = g a) :
    total l f = total l g := by
  induction l with
  | nil => rfl
  | cons a r ih =>
    simp only [total, e a (by simp)]
    rw [ih (fun b h => e b (by simp [h]))]

theorem zero_on (l : List A) : total l (fun _ => 0) = 0 := by
  induction l <;> simp_all [total]

theorem delta [DecidableEq A] (l : List A) (hn : l.Nodup) (a : A) (ha : a ∈ l) (v : Int) :
    total l (fun b => if b = a then v else 0) = v := by
  induction l with
  | nil => simp at ha
  | cons b r ih =>
    obtain ⟨nb,nr⟩ := List.nodup_cons.mp hn
    by_cases h : b = a
    · subst b
      have z := equal_on r (fun x => if x = a then v else 0) (fun _ => 0)
        (fun x hx => if_neg (by intro eq; subst x; exact nb hx))
      simp only [total, z, zero_on, if_true, Int.add_zero]
    · have h' : a ∈ r := by simpa [Ne.symm h] using ha
      simp only [total, if_neg h, ih nr h', Int.zero_add]

def applyRows (cols : List A) (M : B → A → Int) (v : A → Int) (i : B) : Int :=
  total cols (fun j => M i j * v j)

theorem reconstruct [DecidableEq A] (cols : List A) (rows : List B)
    (M : B → A → Int) (v : A → Int) (a : A) (c : B → Int) (k : Int)
    (nc : cols.Nodup) (ha : a ∈ cols)
    (h : ∀ j ∈ cols, total rows (fun i => c i * M i j) = if j=a then k else 0) :
    total rows (fun i => c i * applyRows cols M v i) = k * v a := by
  unfold applyRows
  simp only [← scale, ← Int.mul_assoc]
  rw [switch rows cols (fun i j => c i * M i j * v j)]
  refine Eq.trans (equal_on _ _ (fun j => if j=a then k*v a else 0) ?_) (delta cols nc a ha _)
  intro j hj
  have aux : total rows (fun i => c i * M i j * v j) =
      total rows (fun i => c i * M i j) * v j := by
    conv => rhs; rw [Int.mul_comm, ← scale]
    exact equal_on _ _ _ (fun _ _ => Int.mul_comm _ _)
  rw [aux,h j hj]
  split <;> simp_all

def Difference (f g : B → Int) := fun b => f b + (-1)*g b

theorem pencil [DecidableEq A] (cols : List A) (rows : List B)
    (M : B → A → Int) (v : A → Int) (a : A) (pos neg : B → Int)
    (nc : cols.Nodup) (ha : a ∈ cols)
    (counts : ∀ j ∈ cols, let p := total rows (fun i => pos i * M i j)
                           let n := total rows (fun i => neg i * M i j)
                           (j=a ∧ p=8 ∧ n=0) ∨ (j≠a ∧ p=n)) :
    total rows (fun i => Difference pos neg i * applyRows cols M v i) = 8 * v a := by
  apply reconstruct _ _ _ _ _ _ _ nc ha
  intro j hj
  simp only [Difference, Int.add_mul, Int.mul_assoc, distribute, scale]
  have h := counts j hj
  dsimp only at h
  rcases h with ⟨eq,h1,h2⟩ | ⟨ne,h1⟩
  · rw [if_pos eq]; omega
  · rw [if_neg ne]; omega

def Weight (pair fixed : B → Int) (m : B) : Int :=
  1 + 7 * pair m + (-7) * fixed m

theorem matching [DecidableEq A] (edges : List A) (rows : List B)
    (M : B → A → Int) (v : A → Int) (a : A) (fixed : B → Int)
    (nc : edges.Nodup) (ha : a ∈ edges)
    (regular : ∀ j ∈ edges, total rows (fun m => M m j) = 7)
    (counts : ∀ j ∈ edges, let p := total rows (fun m => M m a * M m j)
                            let n := total rows (fun m => fixed m * M m j)
                            (j=a ∧ p=7 ∧ n=0) ∨
                            (j≠a ∧ ((p=0 ∧ n=1) ∨ (p=1 ∧ n=2)))) :
    total rows (fun m => Weight (fun i => M i a) fixed m * applyRows edges M v m) =
      56 * v a := by
  apply reconstruct _ _ _ _ _ _ _ nc ha
  intro j hj
  simp only [Weight, Int.add_mul, Int.one_mul, Int.mul_assoc, distribute, scale, regular j hj]
  have h := counts j hj
  dsimp only at h
  rcases h with ⟨eq,h1,h2⟩ | ⟨ne,h1⟩
  · rw [if_pos eq]; omega
  · rw [if_neg ne]; rcases h1 with h1|h1 <;> omega

theorem injective [DecidableEq A] (edges : List A) (rows : List B)
    (M : B → A → Int) (x y : A → Int)
    (dual : A → B → Int) (k : Int) (hk : k ≠ 0) (nc : edges.Nodup)
    (h : ∀ a ∈ edges, ∀ j ∈ edges, total rows (fun i => dual a i * M i j) =
      if j=a then k else 0) (eq : ∀ i ∈ rows, applyRows edges M x i = applyRows edges M y i) :
    ∀ a ∈ edges, x a = y a := by
  intro a ha
  have hx := reconstruct edges rows M x a (dual a) k nc ha (h a ha)
  have hy := reconstruct edges rows M y a (dual a) k nc ha (h a ha)
  have e : k * x a = k * y a := by
    rw [← hx, ← hy]
    exact equal_on _ _ _ (fun i hi => by rw [eq i hi])
  exact Int.eq_of_mul_eq_mul_left hk e
end Inversion
