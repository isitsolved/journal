import CentralLifts

/-! Scalar lifting of a specified projective homomorphism in dimension three. -/
set_option autoImplicit false

open CentralLifts CentralLifts.Grp

namespace DeterminantTwist

universe u v w z

variable {G : Type u} {S : Type v} {U : Type w} {P : Type z}
    [Grp G] [Grp S] [Grp U] [Grp P]

/-- The projective map has precisely the scalar kernel. -/
structure Setup (scalar : Hom S U) (det : Hom U S) (proj : Hom U P) : Prop where
  faithful : ∀ a b, scalar a = scalar b → a = b
  central : ∀ a, Central (scalar a)
  kernel : ∀ b, proj b = 1 ↔ ∃ a, scalar a = b
  cube : ∀ a, det (scalar a) = power a 3

def Lift (ρ τ : Hom G U) (det : Hom U S) (proj : Hom U P) : Prop :=
  (∀ g, det (τ g) = 1) ∧ (∀ g, proj (ρ g) = proj (τ g))

def Root (ρ : Hom G U) (det : Hom U S) (χ : Hom G S) : Prop :=
  ∀ g, det (ρ g) = power (χ g) 3

def Rel (ρ τ : Hom G U) (scalar : Hom S U) (χ : Hom G S) : Prop :=
  ∀ g, ρ g = scalar (χ g) * τ g

theorem cancelL {a b c : U} (e : c * a = c * b) : a = b := by
  have t := congrArg (fun x => inv c * x) e
  change inv c * (c * a) = inv c * (c * b) at t
  rw [← assoc, ← assoc, inv_mul, one_mul, one_mul] at t
  exact t

theorem cancelR {a b c : U} (e : a * c = b * c) : a = b := by
  have t := congrArg (fun x => x * inv c) e
  change a * c * inv c = b * c * inv c at t
  rw [assoc, assoc, mul_inv, mul_one, mul_one] at t
  exact t

theorem interchange (a b c d : U) (h : Central c) :
    (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [assoc, ← assoc b, ← h b, assoc c, assoc a c]

/-- A multiplicative unital function respects inversion. -/
def bundle (f : G → U) (e : f 1 = 1) (m : ∀ x y, f (x*y) = f x * f y) :
    Hom G U where
  toFun := f
  unit := e
  mul := m
  inverse := by
    intro x
    apply cancelL (c := f x)
    rw [← m, mul_inv, e, mul_inv]

variable {scalar : Hom S U} {det : Hom U S} {proj : Hom U P} {ρ τ : Hom G U}
    {χ : Hom G S}

/-- Every lift, however obtained, differs by a character. -/
theorem necessity (D : Setup scalar det proj) (h : Lift ρ τ det proj) :
    ∃ χ : Hom G S, Rel ρ τ scalar χ ∧ Root ρ det χ := by
  have sep (g : G) : ∃ a : S, ρ g = scalar a * τ g := by
    obtain ⟨a, ha⟩ := (D.kernel (ρ g * inv (τ g))).mp (by
      rw [proj.mul, proj.inverse, h.2, mul_inv])
    exact ⟨a, by rw [ha, assoc, inv_mul, mul_one]⟩
  let c (g : G) := Classical.choose (sep g)
  have hc (g : G) : ρ g = scalar (c g) * τ g := Classical.choose_spec (sep g)
  have e : c 1 = 1 := by
    apply D.faithful
    have t := hc 1
    rw [τ.unit, mul_one, ρ.unit] at t
    rw [scalar.unit, t]
  have m (x y : G) : c (x*y) = c x * c y := by
    apply D.faithful
    apply cancelR (c := τ (x*y))
    rw [← hc, ρ.mul, hc x, hc y, scalar.mul, τ.mul,
        interchange _ _ _ _ (D.central _)]
  refine ⟨bundle c e m, hc, ?_⟩
  intro g
  change det (ρ g) = power (c g) 3
  rw [hc g, det.mul, h.1, mul_one, D.cube]

/-- The normalized representation sends g to scalar(χ(g))⁻¹ ρ(g). -/
theorem sufficiency (D : Setup scalar det proj) (h : Root ρ det χ) :
    ∃ τ : Hom G U, Rel ρ τ scalar χ ∧ Lift ρ τ det proj := by
  let t (g : G) := inv (scalar (χ g)) * ρ g
  have ht (g : G) : ρ g = scalar (χ g) * t g := by
    unfold t
    rw [← assoc, mul_inv, one_mul]
  have e : t 1 = 1 := by
    have l := ht 1
    rw [ρ.unit, χ.unit, scalar.unit, one_mul] at l
    exact l.symm
  have m (x y : G) : t (x*y) = t x * t y := by
    apply cancelL (c := scalar (χ (x*y)))
    rw [← ht, ρ.mul, ht x, ht y, χ.mul, scalar.mul,
        interchange _ _ _ _ (D.central _)]
  refine ⟨bundle t e m, ht, ?_, ?_⟩
  · intro g
    change det (t g) = 1
    unfold t
    rw [det.mul, det.inverse, D.cube, h g, inv_mul]
  · intro g
    change proj (ρ g) = proj (t g)
    rw [ht g, proj.mul, (D.kernel (scalar (χ g))).mpr ⟨_, rfl⟩, one_mul]

theorem lift_iff (D : Setup scalar det proj) (ρ : Hom G U) :
    (∃ τ, Lift ρ τ det proj) ↔ ∃ χ, Root ρ det χ := by
  constructor
  · rintro ⟨σ, h⟩
    obtain ⟨a, _, ha⟩ := necessity D h
    exact ⟨a, ha⟩
  · rintro ⟨a, ha⟩
    obtain ⟨σ, _, h⟩ := sufficiency D ha
    exact ⟨σ, h⟩


/-- A family of identity neighborhoods, closed under binary intersections.
For homomorphisms into discrete groups continuity is equivalent to triviality
on some such neighborhood. -/
structure Neighborhoods (G : Type u) where
  mem : (G → Prop) → Prop
  inter : ∀ A B, mem A → mem B → mem (fun t => A t ∧ B t)

def Continuous (N : Neighborhoods G) (f : Hom G U) : Prop :=
  ∃ V : G → Prop, N.mem V ∧ ∀ g, V g → f g = 1

variable {N : Neighborhoods G}

theorem continuous_difference (D : Setup scalar det proj)
    (r : Rel ρ τ scalar χ) (hρ : Continuous N ρ) (hτ : Continuous N τ) :
    Continuous N χ := by
  obtain ⟨A, a, ha⟩ := hρ
  obtain ⟨B, b, hb⟩ := hτ
  refine ⟨_, N.inter A B a b, ?_⟩
  intro g h
  have t := r g
  rw [ha g h.1, hb g h.2, mul_one] at t
  exact D.faithful _ _ (t.symm.trans scalar.unit.symm)

theorem continuous_twist (r : Rel ρ τ scalar χ)
    (hρ : Continuous N ρ) (hχ : Continuous N χ) : Continuous N τ := by
  obtain ⟨A, a, ha⟩ := hρ
  obtain ⟨B, b, hb⟩ := hχ
  refine ⟨_, N.inter A B a b, ?_⟩
  intro g h
  have t := r g
  rw [ha g h.1, hb g h.2, scalar.unit, one_mul] at t
  exact t.symm

theorem continuous_lift_iff (D : Setup scalar det proj) (hρ : Continuous N ρ) :
    (∃ τ, Continuous N τ ∧ Lift ρ τ det proj) ↔
    ∃ χ, Continuous N χ ∧ Root ρ det χ := by
  constructor
  · rintro ⟨σ, hσ, h⟩
    obtain ⟨a, e, ha⟩ := necessity D h
    exact ⟨a, continuous_difference D e hρ hσ, ha⟩
  · rintro ⟨a, ca, ha⟩
    obtain ⟨σ, e, h⟩ := sufficiency D ha
    exact ⟨σ, continuous_twist e hρ ca, h⟩

theorem power_add (x : S) (m n : Nat) :
    power x (m + n) = power x m * power x n := by
  induction n with
  | zero => rw [Nat.add_zero, power, mul_one]
  | succ n ih => rw [Nat.add_succ, power, ih, assoc, power]

theorem multiple {x : S} {m : Nat} (h : power x m = 1) (k : Nat) :
    power x (m * k) = 1 := by
  induction k with
  | zero => rw [Nat.mul_zero, power]
  | succ k ih => rw [Nat.mul_succ, power_add, ih, h, one_mul]

/-- Bézout-style obstruction, also valid for exponents beyond the example. -/
theorem annihilate_cube {x : S} {m n : Nat} (hm : power x m = 1)
    (hn : power x n = 1) (a b : Nat) (eq : m * a = n * b + 3) :
    power x 3 = 1 := by
  have t := multiple hm a
  rw [eq, power_add, multiple hn b, one_mul] at t
  exact t

theorem exponent_222 {x : S} (h9 : power x 9 = 1) (h222 : power x 222 = 1) :
    power x 3 = 1 := annihilate_cube h9 h222 25 1 rfl

/-- Only the values of continuous characters at t have bounded exponent.
No finite order requirement is placed on t in the source group. -/
theorem no_continuous_lift_223 (D : Setup scalar det proj) (hρ : Continuous N ρ)
    (t : G) (nontrivial : det (ρ t) ≠ 1)
    (mu9 : ∀ a : S, power a 9 = 1)
    (inertia : ∀ χ : Hom G S, Continuous N χ → power (χ t) 222 = 1) :
    ¬ ∃ τ : Hom G U, Continuous N τ ∧ Lift ρ τ det proj := by
  intro lift
  obtain ⟨χ, c, h⟩ := (continuous_lift_iff D hρ).mp lift
  exact nontrivial ((h t).trans (exponent_222 (mu9 _) (inertia χ c)))

end DeterminantTwist


