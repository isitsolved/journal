import Std

/-! Perfect central lifts and joint surjectivity, with no external packages.
The group, subgroup and homomorphism structures below expose every hypothesis. -/

set_option autoImplicit false

namespace CentralLifts

universe u v w z

class Grp (A : Type u) extends Mul A, One A where
  inv : A → A
  assoc : ∀ a b c : A, (a * b) * c = a * (b * c)
  one_mul : ∀ a : A, 1 * a = a
  mul_one : ∀ a : A, a * 1 = a
  inv_mul : ∀ a : A, inv a * a = 1
  mul_inv : ∀ a : A, a * inv a = 1

open Grp

variable {A : Type u} {B : Type v} {C : Type w} [Grp A] [Grp B] [Grp C]

structure Sub (A : Type u) [Grp A] where
  mem : A → Prop
  unit : mem 1
  mul {a b : A} : mem a → mem b → mem (a * b)
  inverse {a : A} : mem a → mem (inv a)

def Normal (H : Sub A) : Prop :=
  ∀ a b : A, H.mem b → H.mem (a * b * inv a)

def Central (a : A) : Prop := ∀ b : A, a * b = b * a

def Simple (A : Type u) [Grp A] : Prop :=
  (∃ a : A, a ≠ 1) ∧
  ∀ H : Sub A, Normal H → (∃ a : A, H.mem a ∧ a ≠ 1) → ∀ a : A, H.mem a

def comm (a b : A) := a * b * inv (b * a)

/-- Equivalently, the commutator subgroup is the whole group. -/
def Perfect (A : Type u) [Grp A] : Prop :=
  ∀ H : Sub A, (∀ a b : A, H.mem (comm a b)) → ∀ a : A, H.mem a

theorem comm_spec (a b : A) : comm a b * (b * a) = a * b := by
  unfold comm
  rw [assoc, inv_mul, mul_one]

theorem comm_unique {a b c : A} (h : c * (b * a) = a * b) : comm a b = c := by
  unfold comm
  rw [← h, assoc, mul_inv, mul_one]

theorem comm_one {a b : A} (h : b * a = a * b) : comm a b = 1 :=
  comm_unique (by rw [one_mul, h])

theorem central_factors {a b r s : A} (hr : Central r) (hs : Central s) :
    comm (a * r) (b * s) = comm a b := by
  have swap (x y z t : A) (hy : Central y) :
      (x * y) * (z * t) = (x * z) * (y * t) := by
    rw [assoc, ← assoc y, hy z, assoc z, assoc x z]
  apply comm_unique
  rw [swap b s a r hs, swap a r b s hr, hs r, ← assoc, comm_spec]

/-- Every commutator has representatives in H, so perfection forces H = G. -/
theorem central_product {H Z : Sub A} (p : Perfect A)
    (central : ∀ a, Z.mem a → Central a)
    (factor : ∀ x : A, ∃ h r : A, H.mem h ∧ Z.mem r ∧ x = h * r) :
    ∀ x, H.mem x := by
  apply p H
  intro x y
  obtain ⟨a, r, ha, hr, rfl⟩ := factor x
  obtain ⟨b, s, hb, hs, rfl⟩ := factor y
  rw [central_factors (central r hr) (central s hs)]
  exact H.mul (H.mul ha hb) (H.inverse (H.mul hb ha))

structure Hom (A : Type u) (B : Type v) [Grp A] [Grp B] where
  toFun : A → B
  unit : toFun 1 = 1
  mul : ∀ a b, toFun (a * b) = toFun a * toFun b
  inverse : ∀ a, toFun (inv a) = inv (toFun a)

instance : CoeFun (Hom A B) (fun _ => A → B) := ⟨Hom.toFun⟩

def Hom.comp (g : Hom B C) (f : Hom A B) : Hom A C where
  toFun := fun a => g (f a)
  unit := by rw [f.unit, g.unit]
  mul := by intro a b; rw [f.mul, g.mul]
  inverse := by intro a; rw [f.inverse, g.inverse]

def Hom.ker (f : Hom A B) : Sub A where
  mem := fun x => f x = 1
  unit := f.unit
  mul := by intro x y hx hy; rw [f.mul, hx, hy, mul_one]
  inverse := by
    intro x hx
    have e := f.mul x (inv x)
    rw [mul_inv, f.unit, hx, one_mul] at e
    exact e.symm

def Hom.image (f : Hom A B) (H : Sub A) : Sub B where
  mem := fun y => ∃ a : A, H.mem a ∧ f a = y
  unit := ⟨1, H.unit, f.unit⟩
  mul := by
    rintro _ _ ⟨a, ha, rfl⟩ ⟨b, hb, rfl⟩
    exact ⟨a * b, H.mul ha hb, f.mul a b⟩
  inverse := by
    rintro _ ⟨a, ha, rfl⟩
    exact ⟨inv a, H.inverse ha, f.inverse a⟩

theorem Hom.map_comm (f : Hom A B) (a b : A) : f (comm a b) = comm (f a) (f b) := by
  unfold comm
  rw [f.mul, f.mul, f.inverse, f.mul]

def Onto (f : Hom A B) : Prop := ∀ b : B, ∃ a : A, f a = b

theorem Hom.ker_normal (f : Hom A B) : Normal f.ker := by
  intro a b hb
  change f b = 1 at hb
  change f _ = 1
  rw [f.mul, f.mul, hb, mul_one, f.inverse, mul_inv]

theorem Hom.image_normal {f : Hom A B} (hf : Onto f) {H : Sub A} (hn : Normal H) :
    Normal (f.image H) := by
  rintro a _ ⟨x, hx, rfl⟩
  obtain ⟨b, rfl⟩ := hf a
  exact ⟨_, hn b x hx, by rw [f.mul, f.mul, f.inverse]⟩

/-- A subgroup mapping onto a central quotient of a perfect group is full. -/
theorem central_lift {H : Sub A} {q : Hom A B} (p : Perfect A)
    (z : ∀ a : A, q a = 1 → Central a) (h : ∀ b : B, (q.image H).mem b) :
    ∀ a, H.mem a := by
  apply central_product (Z := q.ker) p z
  intro x
  obtain ⟨a, ha, e⟩ := h (q x)
  refine ⟨a, inv a * x, ha, ?_, ?_⟩
  · change q _ = 1
    rw [q.mul, q.inverse, e, inv_mul]
  · rw [← assoc, mul_inv, one_mul]


/-- The projective representations do not have the same kernel. -/
def Different (f : Hom A B) (g : Hom A C) : Prop :=
  ¬ (∀ x : A, f x = 1 ↔ g x = 1)

theorem simple_kernel_image {f : Hom A B} {g : Hom A C}
    (sf : Simple B) (hf : Onto f)
    (w : ∃ x : A, g x = 1 ∧ f x ≠ 1) :
    ∀ b : B, (f.image g.ker).mem b := by
  obtain ⟨x, e, n⟩ := w
  exact sf.2 _ (Hom.image_normal hf g.ker_normal) ⟨f x, ⟨x, e, rfl⟩, n⟩

theorem different_kernel_image {f : Hom A B} {g : Hom A C}
    (sf : Simple B) (sg : Simple C) (hf : Onto f) (hg : Onto g) (d : Different f g) :
    ∀ b : B, (f.image g.ker).mem b := by
  classical
  apply simple_kernel_image sf hf
  apply Classical.byContradiction
  intro e
  have sub : ∀ x : A, g x = 1 → f x = 1 := by
    intro x h
    apply Classical.byContradiction
    intro n
    exact e ⟨x, h, n⟩
  apply d
  intro x
  refine ⟨?_, sub x⟩
  intro hx
  apply Classical.byContradiction
  intro n
  have all := simple_kernel_image sg hg (g := f) ⟨x, hx, n⟩
  obtain ⟨b, nb⟩ := sf.1
  obtain ⟨a, ha⟩ := hf b
  obtain ⟨y, hy, ey⟩ := all (g a)
  change f y = 1 at hy
  have t := sub (a * inv y) (by rw [g.mul, g.inverse, ey, mul_inv])
  rw [f.mul, f.inverse, hy, ha, show inv (1 : B) = 1 by
    have m := inv_mul (1 : B)
    rw [mul_one] at m
    exact m, mul_one] at t
  exact nb t

/-- Convert a projective separating image into a linear one.
Two lifts with central coordinates have a commutator with trivial coordinate. -/
theorem remove_central_error {f : Hom A B} {g : Hom A C} (p : Perfect B)
    (h : ∀ b : B, ∃ x : A, Central (g x) ∧ f x = b) :
    ∀ b, (f.image g.ker).mem b := by
  apply p (f.image g.ker)
  intro a b
  obtain ⟨x, hx, rfl⟩ := h a
  obtain ⟨y, _, rfl⟩ := h b
  refine ⟨comm x y, ?_, f.map_comm x y⟩
  change g _ = 1
  rw [g.map_comm]
  exact comm_one (hx (g y)).symm

/-- If two central extensions of simple groups have distinct projective kernels,
each full factor can be generated with the other coordinate fixed to one. -/
theorem pair_separation {D : Type z} {E : Type _} [Grp D] [Grp E]
    {f : Hom A B} {g : Hom A C} {q : Hom B D} {r : Hom C E}
    (p : Perfect B) (z : ∀ a, q a = 1 → Central a) (z' : ∀ a, r a = 1 → Central a)
    (s : Simple D) (s' : Simple E) (h : Onto (q.comp f)) (h' : Onto (r.comp g))
    (d : Different (q.comp f) (r.comp g)) : ∀ b, (f.image g.ker).mem b := by
  have all := different_kernel_image s s' h h' d
  have lifted : ∀ b, (f.image (r.comp g).ker).mem b := by
    apply central_lift p z
    intro t
    obtain ⟨x, hx, he⟩ := all t
    exact ⟨f x, ⟨x, hx, rfl⟩, he⟩
  apply remove_central_error p
  intro b
  obtain ⟨x, hx, he⟩ := lifted b
  exact ⟨x, z' _ hx, he⟩



def whole (A : Type u) [Grp A] : Sub A where
  mem := fun _ => True
  unit := trivial
  mul := by intros; trivial
  inverse := by intros; trivial

theorem onto_lift {f : Hom A B} {q : Hom B C}
    (p : Perfect B) (z : ∀ a, q a = 1 → Central a) (h : Onto (q.comp f)) :
    Onto f := by
  have full : ∀ b, (f.image (whole A)).mem b := by
    apply central_lift p z
    intro c
    obtain ⟨a, ha⟩ := h c
    exact ⟨f a, ⟨a, trivial, rfl⟩, ha⟩
  intro b
  obtain ⟨a, _, ha⟩ := full b
  exact ⟨a, ha⟩

section Family

variable {ι : Type z} {G : ι → Type v} {S : ι → Type w}
  [∀ i, Grp (G i)] [∀ i, Grp (S i)]

def killed (f : ∀ i, Hom A (G i)) (l : List ι) : Sub A where
  mem := fun x => ∀ j ∈ l, f j x = 1
  unit := fun j _ => (f j).unit
  mul := by
    intro a b ha hb j hj
    rw [(f j).mul, ha j hj, hb j hj, one_mul]
  inverse := by
    intro a ha j hj
    exact (f j).ker.inverse (ha j hj)

variable {f : ∀ i, Hom A (G i)}

/-- The intersection of any finite number of other kernels still maps onto the
chosen perfect factor. Only a commutator is needed for each induction step. -/
theorem onto_off_list (p : ∀ i, Perfect (G i)) (h : ∀ i, Onto (f i))
    (pair : ∀ i j, i ≠ j → ∀ a, ((f i).image (f j).ker).mem a)
    (i : ι) (l : List ι) (hi : i ∉ l) :
    ∀ a, ((f i).image (killed f l)).mem a := by
  induction l with
  | nil =>
    intro a
    obtain ⟨x, hx⟩ := h i a
    exact ⟨x, by change ∀ j ∈ ([] : List ι), _; simp, hx⟩
  | cons j l ih =>
    have ne : i ≠ j := fun e => hi (List.mem_cons.mpr (.inl e))
    have no : i ∉ l := fun e => hi (List.mem_cons.mpr (.inr e))
    apply p i
    intro a b
    obtain ⟨x, hx, rfl⟩ := pair i j ne a
    obtain ⟨y, hy, rfl⟩ := ih no b
    refine ⟨comm x y, ?_, (f i).map_comm x y⟩
    change ∀ k ∈ j :: l, f k (comm x y) = 1
    intro k hk
    rw [(f k).map_comm]
    apply comm_one
    rcases List.mem_cons.mp hk with rfl | m
    · change f k x = 1 at hx
      rw [hx, mul_one, one_mul]
    · change ∀ k ∈ l, f k y = 1 at hy
      rw [hy k m, one_mul, mul_one]

/-- Joint realization for each finite list, even in an infinite family. -/
theorem simultaneous_on_list (p : ∀ i, Perfect (G i)) (h : ∀ i, Onto (f i))
    (pair : ∀ i j, i ≠ j → ∀ a, ((f i).image (f j).ker).mem a)
    (l : List ι) (t : ∀ i, G i) : ∃ x : A, ∀ i ∈ l, f i x = t i := by
  classical
  induction l with
  | nil => exact ⟨1, by simp⟩
  | cons j l ih =>
    obtain ⟨y, hy⟩ := ih
    by_cases hj : j ∈ l
    · exact ⟨y, fun i hi => hy i (by
        rcases List.mem_cons.mp hi with rfl | e
        · exact hj
        · exact e)⟩
    · obtain ⟨x, hx, hxj⟩ := onto_off_list p h pair j l hj (t j * inv (f j y))
      refine ⟨x * y, ?_⟩
      intro i hi
      rw [(f i).mul]
      rcases List.mem_cons.mp hi with rfl | e
      · rw [hxj, assoc, inv_mul, mul_one]
      · change ∀ k ∈ l, f k x = 1 at hx
        rw [hx i e, one_mul, hy i e]

/-- Direct product criterion for a finite family of perfect central extensions
of simple groups. The index list can have repetitions. -/
theorem independent_lifts (q : ∀ i, Hom (G i) (S i))
    (p : ∀ i, Perfect (G i)) (z0 : ∀ i a, q i a = 1 → Central a)
    (s : ∀ i, Simple (S i)) (h : ∀ i, Onto ((q i).comp (f i)))
    (d : ∀ i j, i ≠ j → Different ((q i).comp (f i)) ((q j).comp (f j)))
    (l : List ι) (covers : ∀ i, i ∈ l) (t : ∀ i, G i) :
    ∃ x : A, ∀ i, f i x = t i := by
  have each : ∀ i, Onto (f i) := fun i => onto_lift (p i) (z0 i) (h i)
  have pair : ∀ i j, i ≠ j → ∀ a, ((f i).image (f j).ker).mem a :=
    fun i j ne => pair_separation (p i) (z0 i) (z0 j) (s i) (s j) (h i) (h j) (d i j ne)
  obtain ⟨x, hx⟩ := simultaneous_on_list p each pair l t
  exact ⟨x, fun i => hx i (covers i)⟩


/-- Conversely, if one can prescribe all the linear coordinates then the
projective kernels must be distinct. The projective targets are nontrivial. -/
theorem kernels_necessary (q : ∀ i, Hom (G i) (S i))
    (s : ∀ i, Simple (S i)) (h : ∀ i, Onto ((q i).comp (f i)))
    (full : ∀ t : ∀ i, G i, ∃ x : A, ∀ i, f i x = t i) :
    ∀ i j, i ≠ j → Different ((q i).comp (f i)) ((q j).comp (f j)) := by
  classical
  intro i j ne eq
  obtain ⟨b, nb⟩ := (s i).1
  obtain ⟨a, ha⟩ := h i b
  change q i (f i a) = b at ha
  obtain ⟨x, hx⟩ := full (fun k => f k (if k = i then a else 1))
  have hi := hx i
  have hj := hx j
  rw [if_pos rfl] at hi
  rw [if_neg (Ne.symm ne), (f j).unit] at hj
  have e := eq x
  change q i (f i x) = 1 ↔ q j (f j x) = 1 at e
  rw [hi, hj, ha, (q j).unit] at e
  exact nb (e.mpr rfl)

theorem independent_iff (q : ∀ i, Hom (G i) (S i))
    (p : ∀ i, Perfect (G i)) (z0 : ∀ i a, q i a = 1 → Central a)
    (s : ∀ i, Simple (S i)) (h : ∀ i, Onto ((q i).comp (f i)))
    (l : List ι) (covers : ∀ i, i ∈ l) :
    (∀ t : ∀ i, G i, ∃ x : A, ∀ i, f i x = t i) ↔
    (∀ i j, i ≠ j → Different ((q i).comp (f i)) ((q j).comp (f j))) :=
  ⟨kernels_necessary q s h, fun d => independent_lifts q p z0 s h d l covers⟩

end Family

def power (a : A) : Nat → A
  | 0 => 1
  | n+1 => power a n * a

theorem Hom.map_power (f : Hom A B) (a : A) (n : Nat) :
    f (power a n) = power (f a) n := by
  induction n with
  | zero => exact f.unit
  | succ n ih => rw [power, f.mul, ih, power]

/-- A common Frobenius element can separate two kernels via a single exponent. -/
theorem separate_by_power {f : Hom A B} {g : Hom A C} (x : A) (n : Nat)
    (yes : power (f x) n = 1) (no : power (g x) n ≠ 1) : Different f g := by
  intro eq
  have e := eq (power x n)
  rw [f.map_power, g.map_power] at e
  exact no (e.mp yes)

def ExactOrder (x : A) (n : Nat) : Prop :=
  0 < n ∧ power x n = 1 ∧ ∀ m : Nat, 0 < m → m < n → power x m ≠ 1

theorem separate_by_orders {f : Hom A B} {g : Hom A C} (x : A) {m n : Nat}
    (hm : ExactOrder (f x) m) (hn : ExactOrder (g x) n) (ne : m ≠ n) :
    Different f g := by
  rcases Nat.lt_or_gt_of_ne ne with hlt | hgt
  · exact separate_by_power x m hm.2.1 (hn.2.2 m hm.1 hlt)
  · intro eq
    exact separate_by_power (f := g) (g := f) x n hn.2.1 (hm.2.2 n hn.1 hgt)
      (fun a => (eq a).symm)

end CentralLifts
