import CentralLifts
set_option autoImplicit false
open CentralLifts CentralLifts.Grp
namespace OneBit
universe u v w z
variable {A : Type u} {B : Type v} {C : Type w} [Grp A] [Grp B] [Grp C]

/-- Does the centralizer contain a nontrivial involution? -/
def Mark (x : B) : Prop :=
  ∃ t : B, t ≠ 1 ∧ t * t = 1 ∧ t * x = x * t

def conj (a x : B) := a * x * inv a

theorem conjugate_one (a : B) : conj a 1 = 1 := by
  unfold conj
  rw [mul_one, mul_inv]

theorem conjugate_mul (a x y : B) : conj a (x*y) = conj a x * conj a y := by
  unfold conj
  simp only [assoc, ← assoc (inv a) a, inv_mul, one_mul]

theorem undo (a x : B) : inv a * conj a x * a = x := by
  unfold conj
  rw [← assoc, ← assoc, inv_mul, one_mul, assoc, inv_mul, mul_one]

theorem conjugate_mark (a x : B) (h : Mark x) : Mark (conj a x) := by
  obtain ⟨t, ne, sq, eq⟩ := h
  refine ⟨conj a t, ?_, ?_, ?_⟩
  · intro e
    apply ne
    calc
      t = inv a * conj a t * a := (undo a t).symm
      _ = 1 := by rw [e, mul_one, inv_mul]
  · rw [← conjugate_mul, sq, conjugate_one]
  · rw [← conjugate_mul, eq, conjugate_mul]

theorem transfer {f : Hom A B} {g : Hom A C} (s : Onto f)
    (k : ∀ a, f a = 1 ↔ g a = 1) (x : A) (m : Mark (f x)) : Mark (g x) := by
  obtain ⟨t, ne, sq, eq⟩ := m
  obtain ⟨u, rfl⟩ := s t
  refine ⟨g u, fun e => ne ((k u).mpr e), ?_, ?_⟩
  · rw [← g.mul]
    exact (k _).mp (by rw [f.mul, sq])
  · have h : g (comm u x) = 1 := (k _).mp (by rw [f.map_comm]; exact comm_one eq.symm)
    rw [g.map_comm] at h
    have e := comm_spec (g u) (g x)
    rw [h, one_mul] at e
    exact e.symm

/-- All classes in the simultaneous image have a representative from the sample. -/
def Samples (f : Hom A B) (g : Hom A C) (good : A → Prop) : Prop :=
  ∀ x : A, ∃ y : A, good y ∧
    (∃ b : B, f y = conj b (f x)) ∧ (∃ c : C, g y = conj c (g x))

theorem different_iff {f : Hom A B} {g : Hom A C} (sf : Simple B) (sg : Simple C)
    (hf : Onto f) (hg : Onto g) (one : Mark (1 : C)) (off : ∃ t : B, ¬Mark t)
    {good : A → Prop} (cov : Samples f g good) :
    Different f g ↔ ∃ x, good x ∧ ¬Mark (f x) ∧ Mark (g x) := by
  constructor
  · intro d
    obtain ⟨t, nt⟩ := off
    obtain ⟨x, hx, e⟩ := different_kernel_image sf sg hf hg d t
    change g x = 1 at hx
    obtain ⟨y, hy, ⟨b, hb⟩, ⟨c, hc⟩⟩ := cov x
    rw [hx, conjugate_one] at hc
    refine ⟨y, hy, ?_, by rw [hc]; exact one⟩
    rw [hb, e]
    intro h
    apply nt
    have h' := conjugate_mark (inv b) _ h
    have i : inv (inv b) = b := by
      calc
        inv (inv b) = inv (inv b) * (inv b * b) := by rw [inv_mul, mul_one]
        _ = b := by rw [← assoc, inv_mul, one_mul]
    change Mark (inv b * conj b t * inv (inv b)) at h'
    rwa [i, undo] at h'
  · rintro ⟨x, _, n, m⟩ k
    exact n (transfer (g := f) hg (fun a => (k a).symm) x m)

section Family
variable {ι : Type z} {G : ι → Type v} {S : ι → Type w}
  [∀ i, Grp (G i)] [∀ i, Grp (S i)]

theorem joint_iff (f : ∀ i, Hom A (G i)) (q : ∀ i, Hom (G i) (S i))
    (p : ∀ i, Perfect (G i)) (z0 : ∀ i a, q i a = 1 → Central a)
    (s : ∀ i, Simple (S i)) (h : ∀ i, Onto ((q i).comp (f i)))
    (l : List ι) (covers : ∀ i, i ∈ l)
    (one : ∀ i, Mark (1 : S i)) (off : ∀ i, ∃ t : S i, ¬Mark t)
    (good : A → Prop)
    (cov : ∀ i j, i ≠ j → Samples ((q i).comp (f i)) ((q j).comp (f j)) good) :
    (∀ t : ∀ i, G i, ∃ x : A, ∀ i, f i x = t i) ↔
    (∀ i j, i ≠ j → ∃ x, good x ∧ ¬Mark (q i (f i x)) ∧ Mark (q j (f j x))) := by
  rw [independent_iff (f := f) q p z0 s h l covers]
  constructor
  · intro d i j ne
    exact (different_iff (s i) (s j) (h i) (h j) (one j) (off i) (cov i j ne)).mp (d i j ne)
  · intro d i j ne
    exact (different_iff (s i) (s j) (h i) (h j) (one j) (off i) (cov i j ne)).mpr (d i j ne)
end Family
end OneBit
