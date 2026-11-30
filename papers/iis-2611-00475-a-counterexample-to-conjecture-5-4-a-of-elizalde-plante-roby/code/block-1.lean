def Covers (a i j : ℕ) : Prop :=
  (j = i + 1 ∧ (i / a) % 2 = 0) ∨ (i = j + 1 ∧ (j / a) % 2 = 1)

def le (a i j : ℕ) : Prop :=
  i = j ∨ (i < j ∧ ∀ k < j, i ≤ k → (k / a) % 2 = 0) ∨ (j < i ∧ ∀ k < i, j ≤ k → (k / a) % 2 = 1)

instance (a i j : ℕ) : Decidable (le a i j) :=
  inferInstanceAs (Decidable
    (i = j ∨ (i < j ∧ ∀ k < j, i ≤ k → (k / a) % 2 = 0) ∨
      (j < i ∧ ∀ k < i, j ≤ k → (k / a) % 2 = 1)))

def ground (a t : ℕ) : Finset ℕ := Finset.Icc 1 (a * t - 1)

def Antichain (a t : ℕ) (A : Finset ℕ) : Prop :=
  A ⊆ ground a t ∧ ∀ x ∈ A, ∀ y ∈ A, le a x y → x = y

def down (a t : ℕ) (A : Finset ℕ) : Finset ℕ :=
  (ground a t).filter fun y => ∃ x ∈ A, le a y x

def minimal (a : ℕ) (U : Finset ℕ) : Finset ℕ :=
  U.filter fun x => ∀ y ∈ U, le a y x → y = x

def rho (a t : ℕ) (A : Finset ℕ) : Finset ℕ :=
  minimal a (ground a t \ down a t A)

def chi (A : Finset ℕ) : ℕ := A.card

noncomputable def chiOrbit (a t : ℕ) (A : Finset ℕ) : ℕ :=
  ∑ i ∈ Finset.range (Function.minimalPeriod (rho a t) A), chi ((rho a t)^[i] A)

def Homometric (a t : ℕ) : Prop :=
  ∀ A B : Finset ℕ, Antichain a t A → Antichain a t B →
    Function.minimalPeriod (rho a t) A = Function.minimalPeriod (rho a t) B →
    chiOrbit a t A = chiOrbit a t B

def Conjecture54a : Prop :=
  ∀ a t : ℕ, 2 ≤ a → 1 ≤ t → Homometric a t

def nth (O : List (List ℕ)) (i : ℕ) : Finset ℕ := (O.getD i []).toFinset

def IsOrbit (a t : ℕ) (O : List (List ℕ)) : Prop :=
  O ≠ [] ∧ ∀ i < O.length,
    Antichain a t (nth O i) ∧ rho a t (nth O i) = nth O ((i + 1) % O.length) ∧
      ∀ j < O.length, nth O i = nth O j → i = j
