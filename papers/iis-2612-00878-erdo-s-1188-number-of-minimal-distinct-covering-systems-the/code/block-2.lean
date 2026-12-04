abbrev CongruenceClass := ℕ × ℕ
def ValidClass (c : CongruenceClass) : Prop := 2 ≤ c.1 ∧ c.2 < c.1
def Satisfies (z : ℤ) (c : CongruenceClass) : Prop :=
  z % (c.1 : ℤ) = (c.2 : ℤ)
def Covers (S : Finset CongruenceClass) : Prop :=
  ∀ z : ℤ, ∃ c ∈ S, Satisfies z c
def HasDistinctModuli (S : Finset CongruenceClass) : Prop :=
  ∀ ⦃c₁⦄, c₁ ∈ S → ∀ ⦃c₂⦄, c₂ ∈ S → c₁.1 = c₂.1 → c₁ = c₂
def IsMinimalDistinctCoveringSystem (S : Finset CongruenceClass) : Prop :=
  (∀ c ∈ S, ValidClass c) ∧
  HasDistinctModuli S ∧
  Covers S ∧
  ∀ T : Finset CongruenceClass, T ⊂ S → ¬ Covers T
def ClassesUpTo (x : ℕ) : Finset CongruenceClass :=
  (Finset.Icc 2 x).biUnion fun n =>
    (Finset.range n).image fun a => (n, a)
noncomputable def MinimalDistinctCoveringSystemsUpTo (x : ℕ) :
    Finset (Finset CongruenceClass) := by
  classical
  exact (ClassesUpTo x).powerset.filter IsMinimalDistinctCoveringSystem
noncomputable def coveringCount (x : ℕ) : ℕ :=
  (MinimalDistinctCoveringSystemsUpTo x).card
