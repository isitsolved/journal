import Std

/-!
A one-step expansion can occur anywhere in an ordered list of classes.
No finiteness or conjugacy-class theory is needed for this implication.
The proof also works for elements of a monoid with an inverse operation.
-/
set_option autoImplicit false
namespace Rigidity

universe u
variable {G : Type u} [Mul G] [One G] [Inv G]

abbrev Classes (G : Type u) := List (G → Prop)

def Matches : Classes G → List G → Prop
  | [], [] => True
  | c :: cs, x :: xs => c x ∧ Matches cs xs
  | _, _ => False

def Closed (H : G → Prop) : Prop :=
  H 1 ∧ (∀ x y, H x → H y → H (x * y)) ∧ ∀ x, H x → H x⁻¹

def Generates (xs : List G) : Prop :=
  ∀ H : G → Prop, Closed H → (∀ x ∈ xs, H x) → ∀ g, H g

def Tuple (cs : Classes G) (xs : List G) : Prop :=
  Matches cs xs ∧ xs.foldr (· * ·) 1 = 1 ∧ Generates xs

def Aut (f : G → G) : Prop :=
  (∀ a b, f a = f b → a = b) ∧ (∀ b, ∃ a, f a = b) ∧
  ∀ a b, f (a * b) = f a * f b

def Separated (cs : Classes G) : Prop :=
  ∃ xs ys, Tuple cs xs ∧ Tuple cs ys ∧ ∀ f, Aut f → xs.map f ≠ ys

inductive Split : Nat → Classes G → Classes G → Prop where
  | head {c d e : G → Prop} {cs : Classes G}
      (h : ∀ x, c x → ∃ a b, d a ∧ e b ∧ a * b = x) :
      Split 0 (c :: cs) (d :: e :: cs)
  | tail {n : Nat} {cs ds : Classes G} {c : G → Prop}
      (s : Split n cs ds) : Split (n+1) (c :: cs) (c :: ds)

def contract : Nat → List G → List G
  | 0, a :: b :: xs => a * b :: xs
  | n+1, x :: xs => x :: contract n xs
  | _, xs => xs

omit [One G] [Inv G] in
theorem contract_map (n : Nat) (xs : List G) (f : G → G) (hf : Aut f) :
    contract n (xs.map f) = (contract n xs).map f := by
  induction n generalizing xs with
  | zero =>
    match xs with
    | [] => rfl
    | [_] => rfl
    | a :: b :: ys => simp [contract,hf.2.2]
  | succ n ih =>
    cases xs with
    | nil => rfl
    | cons x ys => simp [contract, ih]

omit [Inv G] in
theorem contract_product (assoc : ∀ a b c : G, (a * b) * c = a * (b * c))
    (n : Nat) (xs : List G) :
    (contract n xs).foldr (· * ·) 1 = xs.foldr (· * ·) 1 := by
  induction n generalizing xs with
  | zero =>
    match xs with
    | [] => rfl
    | [_] => rfl
    | a :: b :: ys => simp [contract,assoc]
  | succ n ih =>
    cases xs with
    | nil => rfl
    | cons x ys => simp [contract,ih]

theorem contract_closed (H : G → Prop) (h : Closed H) (n : Nat) (xs : List G)
    (hx : ∀ x ∈ xs, H x) : ∀ x ∈ contract n xs, H x := by
  induction n generalizing xs with
  | zero =>
    match xs with
    | [] => exact hx
    | [_] => exact hx
    | a :: b :: ys =>
      intro x hx'
      rcases List.mem_cons.mp hx' with rfl | m
      · exact h.2.1 a b (hx a (by simp)) (hx b (by simp))
      · exact hx x (by simp [m])
  | succ n ih =>
    cases xs with
    | nil => exact hx
    | cons a ys =>
      intro x hx'
      rcases List.mem_cons.mp hx' with rfl | m
      · exact hx x (by simp)
      · exact ih ys (fun y hy => hx y (by simp [hy])) x m

omit [One G] [Inv G] in
theorem expand_match {n : Nat} {cs ds : Classes G}
    (s : Split n cs ds) (xs : List G) (h : Matches cs xs) :
    ∃ ys, Matches ds ys ∧ contract n ys = xs := by
  induction s generalizing xs with
  | head hsplit =>
    cases xs with
    | nil => contradiction
    | cons x xs =>
      simp only [Matches] at h
      obtain ⟨a,b,ha,hb,e⟩ := hsplit x h.1
      exact ⟨a :: b :: xs, ⟨ha,hb,h.2⟩, by simp [contract,e]⟩
  | tail _ ih =>
    cases xs with
    | nil => contradiction
    | cons x xs =>
      simp only [Matches] at h
      obtain ⟨ys,hy,e⟩ := ih xs h.2
      exact ⟨x :: ys, ⟨h.1,hy⟩, by simp [contract,e]⟩

theorem expand_tuple (assoc : ∀ a b c : G, (a * b) * c = a * (b * c))
    {n : Nat} {cs ds : Classes G} (s : Split n cs ds)
    (xs : List G) (h : Tuple cs xs) :
    ∃ ys, Tuple ds ys ∧ contract n ys = xs := by
  obtain ⟨ys,hy,e⟩ := expand_match s xs h.1
  refine ⟨ys, ⟨hy, ?_, ?_⟩, e⟩
  · rw [← contract_product assoc n, e]
    exact h.2.1
  · intro H hh hx
    apply h.2.2 H hh
    rw [← e]
    exact contract_closed H hh n ys hx

theorem split_preserves_separation
    (assoc : ∀ a b c : G, (a * b) * c = a * (b * c))
    {n : Nat} {cs ds : Classes G} (s : Split n cs ds)
    (h : Separated cs) : Separated ds := by
  obtain ⟨xs,ys,hx,hy,hsep⟩ := h
  obtain ⟨us,hu,eu⟩ := expand_tuple assoc s xs hx
  obtain ⟨vs,hv,ev⟩ := expand_tuple assoc s ys hy
  refine ⟨us,vs,hu,hv,?_⟩
  intro f hf e
  apply hsep f hf
  rw [← eu, ← ev, ← contract_map n us f hf, e]

omit [One G] [Inv G] in
/-- Convert one class-product witness to factorizations of every member of c.
    The transport hypothesis is supplied in the application by conjugation. -/
theorem split_of_transport {c d e : G → Prop} {a b : G}
    (ha : d a) (hb : e b) (hc : c (a*b))
    (transport : ∀ u x, c u → c x → ∃ f : G → G,
      Aut f ∧ f u = x ∧ (∀ v, d v → d (f v)) ∧ ∀ v, e v → e (f v))
    (cs : Classes G) : Split 0 (c :: cs) (d :: e :: cs) := by
  apply Split.head
  intro x hx
  obtain ⟨f,hf,hx',hd,he⟩ := transport (a*b) x hc hx
  exact ⟨f a,f b,hd a ha,he b hb,(hf.2.2 a b).symm.trans hx'⟩

/-- Give the two rank types their centralizer codimensions. -/
theorem dimension_obstruction (a b : Nat) (rank : 6 ≤ a + 2*b) :
    18 + a ≤ 4*a + 6*b ∧ 16 < 4*a + 6*b := by omega

/-- An involution on an affine space over the field of three elements fixes
    the third point of the line through any point and its image. Here A is
    an additive group of characters and X the torsor of lifts. -/
theorem invariant_lift {A X : Type u} [Add A] [Neg A] [Zero A]
    (step : A → X → X) (T : X → X) (σ : A → A)
    (act : ∀ a b x, step a (step b x) = step (a+b) x)
    (unit : ∀ x, step 0 x = x)
    (free : ∀ a b x, step a x = step b x → a = b)
    (trans : ∀ x y, ∃ a, step a x = y)
    (neg : ∀ a b : A, b + a = 0 → b = -a)
    (negneg : ∀ a : A, - -a = a)
    (exp3 : ∀ a : A, a + a = -a)
    (invol : ∀ x, T (T x) = x)
    (twist : ∀ a x, T (step a x) = step (σ a) (T x))
    (linear : ∀ a, σ (-a) = -σ a)
    (x : X) : ∃ y, T y = y := by
  obtain ⟨a,move⟩ := trans x (T x)
  have inv : σ a = -a := by
    apply neg
    apply free _ _ x
    rw [← act,move,← twist,move,invol,unit]
  exact ⟨step (-a) x, by rw [twist,linear,inv,negneg,← move,act,exp3]⟩

end Rigidity
