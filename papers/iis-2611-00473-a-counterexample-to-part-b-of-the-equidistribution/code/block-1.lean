def IsPeak {n : ℕ} (π : Equiv.Perm (Fin n)) (i : ℕ) : Prop :=
  ∃ a b c : Fin n, (a : ℕ) + 1 = b ∧ (b : ℕ) + 1 = c ∧ (b : ℕ) + 1 = i ∧ π a < π b ∧ π c < π b

instance {n : ℕ} (π : Equiv.Perm (Fin n)) (i : ℕ) : Decidable (IsPeak π i) := by
  unfold IsPeak
  infer_instance

def peakSet {n : ℕ} (π : Equiv.Perm (Fin n)) : Finset ℕ :=
  (Finset.range n).filter fun i => IsPeak π i

def peakCount (S : Finset ℕ) (n : ℕ) : ℕ :=
  (Finset.univ.filter fun π : Equiv.Perm (Fin n) => peakSet π = S).card

def bounds (S : Finset ℕ) (n : ℕ) : List ℕ :=
  0 :: (S.sort (· ≤ ·) ++ [n + 1])

def kappa (S : Finset ℕ) (n : ℕ) : List ℕ :=
  List.zipWith (fun a b => b - a) (bounds S n) (bounds S n).tail

def IsTuran (κ : List ℕ) : Prop :=
  ∀ a ∈ κ, ∀ b ∈ κ, a ≤ b + 1

def IsConjecturedForm (q : ℕ) (κ : List ℕ) : Prop :=
  ∃ m₁ m₂ m₃ : ℕ,
    κ = List.replicate m₁ (q + 1) ++ List.replicate m₂ q ++ List.replicate m₃ (q + 1) ∧
    (2 ≤ m₁ + m₃ → 0 < m₁ ∧ 0 < m₃)

def IsMaximizer (S : Finset ℕ) (n : ℕ) : Prop :=
  S ⊆ Finset.Icc 1 n ∧
    ∀ T : Finset ℕ, T ⊆ Finset.Icc 1 n → T.card = S.card → peakCount T n ≤ peakCount S n

def EquidistributionB (n s : ℕ) : Prop :=
  ∀ S : Finset ℕ, S ⊆ Finset.Icc 1 n → S.card = s →
    (IsMaximizer S n ∧ IsTuran (kappa S n) ↔ IsConjecturedForm ((n + 1) / (s + 1)) (kappa S n))

def EquidistributionConjectureB : Prop :=
  ∀ n s : ℕ, 0 < n → 0 < s → EquidistributionB n s

def paperExample : Equiv.Perm (Fin 7) where
  toFun := ![0, 3, 4, 2, 1, 6, 5]
  invFun := ![0, 4, 3, 1, 2, 6, 5]
  left_inv := by decide
  right_inv := by decide
