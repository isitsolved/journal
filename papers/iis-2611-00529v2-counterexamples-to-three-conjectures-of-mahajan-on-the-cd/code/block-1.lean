@[expose] public section

namespace CdIndex

/-- The descent word of a permutation `π` of length `n`. The word has `n - 1` letters. The letter
at the index `i` is `b` if `π (i + 1) < π i`. If not, the letter is `a`. The value `true` is the
letter `b`. -/
def descentWord {n : ℕ} (π : Equiv.Perm (Fin n)) : List Bool :=
  List.ofFn fun i : Fin (n - 1) => decide (π ⟨i + 1, Nat.add_lt_of_lt_sub i.isLt⟩ < π ⟨i, Nat.lt_of_lt_of_le i.isLt (Nat.sub_le n 1)⟩)

/-- A polynomial in the non-commuting variables `a` and `b` with integer coefficients. -/
abbrev ABPoly := List Bool →₀ ℤ

/-- The ab-index of the Boolean lattice `B_n`: the sum of the descent words of all permutations of
length `n`. See `abIndex_apply`. -/
noncomputable def abIndex (n : ℕ) : ABPoly :=
  ∑ π : Equiv.Perm (Fin n), Finsupp.single (descentWord π) 1

/-- The letters `c` and `d`. -/
inductive CD where
  | c : CD
  | d : CD
  deriving DecidableEq

/-- A polynomial in the non-commuting variables `c` and `d` with integer coefficients. -/
abbrev CDPoly := List CD →₀ ℤ

/-- The product of the word `u` and the polynomial `F`. -/
noncomputable def mulLeft (u : List Bool) (F : ABPoly) : ABPoly :=
  F.mapDomain fun w => u ++ w

/-- The expansion of a cd-word with `c = a + b` and `d = a b + b a`. -/
noncomputable def expandWord : List CD → ABPoly
  | [] => Finsupp.single [] 1
  | CD.c :: v => mulLeft [false] (expandWord v) + mulLeft [true] (expandWord v)
  | CD.d :: v => mulLeft [false, true] (expandWord v) + mulLeft [true, false] (expandWord v)

/-- The expansion of a cd-polynomial. The expansion is linear. -/
noncomputable def expand (Φ : CDPoly) : ABPoly :=
  Φ.sum fun v k => k • expandWord v

/-- `Φ` is the cd-index of the Boolean lattice `B_n`. -/
def IsCdIndex (n : ℕ) (Φ : CDPoly) : Prop :=
  expand Φ = abIndex n

open Classical in
/-- The cd-index `Ψ(B_n)` of the Boolean lattice `B_n`. See `isCdIndex_cdIndex`. -/
noncomputable def cdIndex (n : ℕ) : CDPoly :=
  if h : ∃ Φ, IsCdIndex n Φ then Classical.choose h else 0

/-- The cd-word `c^{m_1} d c^{m_2} d … d c^{m_k}` of the list `(m_1, …, m_k)`. -/
def mono : List ℕ → List CD
  | [] => []
  | [m] => List.replicate m CD.c
  | m :: m' :: M => List.replicate m CD.c ++ CD.d :: mono (m' :: M)

/-- The degree of a cd-word. The letter `c` has the degree 1. The letter `d` has the degree 2. -/
def degree : List CD → ℕ
  | [] => 0
  | CD.c :: v => degree v + 1
  | CD.d :: v => degree v + 2

/-- The degree `m_1 + ⋯ + m_k + 2 (k - 1)` of the list `(m_1, …, m_k)`. See `degree_mono`. -/
def listDegree (M : List ℕ) : ℕ :=
  M.sum + 2 * (M.length - 1)

/-- The number `β(M)`: the coefficient of the cd-word of the list `M` in `Ψ(B_{n+1})`. Here `n` is
the degree of the list `M`. -/
noncomputable def beta (M : List ℕ) : ℤ :=
  cdIndex (listDegree M + 1) (mono M)

/-- The list `L_{i,j}^k` of length `l`: the entry at the position `k` is `j`, and each other entry
is `i`. The position `k` counts from 1. -/
def spikeList (i j l k : ℕ) : List ℕ :=
  (List.replicate l i).set (k - 1) j

/-- The sequence `f 1, …, f l` decreases to a position `p` and then increases. The inequalities
are not strict. -/
def ReverseUnimodal (f : ℕ → ℤ) (l : ℕ) : Prop :=
  ∃ p, 1 ≤ p ∧ p ≤ l ∧ (∀ k, 1 ≤ k → k < p → f (k + 1) ≤ f k) ∧
    (∀ k, p ≤ k → k < l → f k ≤ f (k + 1))

/-- Conjecture 1 for the fixed numbers `i`, `j` and `l`. -/
def Conjecture1For (i j l : ℕ) : Prop :=
  ReverseUnimodal (fun k => beta (spikeList i j l k)) l

/-- Conjecture 1 of the paper. -/
def Conjecture1 : Prop :=
  ∀ i j l : ℕ, 0 < l → i < j → Conjecture1For i j l

/-- The pair `(m₁, n₁)` is strictly better balanced than the pair `(m₂, n₂)`. -/
def StrictlyBetterBalanced (m₁ n₁ m₂ n₂ : ℕ) : Prop :=
  m₁ + n₁ = m₂ + n₂ ∧ |(m₁ : ℤ) - n₁| < |(m₂ : ℤ) - n₂|

/-- Conjecture 3 of the paper. The list `(M, m, L, n, N)` is `M ++ m :: (L ++ n :: N)`. -/
def Conjecture3 : Prop :=
  ∀ m₁ n₁ m₂ n₂ : ℕ, StrictlyBetterBalanced m₁ n₁ m₂ n₂ → ∀ L M N : List ℕ,
    beta (M ++ m₂ :: (L ++ n₂ :: N)) < beta (M ++ m₁ :: (L ++ n₁ :: N))

/-- The special case in the theorem of Section 7.2 of the paper, for `n ≥ 1`. -/
def SpecialCase : Prop :=
  ∀ m n : ℕ, n ≤ m → 1 ≤ n → ∀ L M : List ℕ,
    beta (M ++ (n - 1) :: (L ++ [m + 1])) < beta (M ++ m :: (L ++ [n]))

end CdIndex

namespace CdIndex

/-- The coefficient of the word `w` in `abIndex n` is the number of the permutations of length `n`
with the descent word `w`. -/
theorem abIndex_apply (n : ℕ) (w : List Bool) :
    abIndex n w =
      ((Finset.univ.filter fun π : Equiv.Perm (Fin n) => descentWord π = w).card : ℤ)

theorem existsUnique_isCdIndex (n : ℕ) (hn : 1 ≤ n) : ∃! Φ : CDPoly, IsCdIndex n Φ

theorem isCdIndex_cdIndex (n : ℕ) (hn : 1 ≤ n) : IsCdIndex n (cdIndex n)

theorem beta_3_2_2_2_2 : beta [3, 2, 2, 2, 2] = 20985240240

theorem beta_2_3_2_2_2 : beta [2, 3, 2, 2, 2] = 18526714104

theorem beta_2_2_3_2_2 : beta [2, 2, 3, 2, 2] = 18599890400

theorem beta_0_5_0_7_5 : beta [0, 5, 0, 7, 5] = 1287894857340

theorem beta_0_4_0_7_6 : beta [0, 4, 0, 7, 6] = 1288645806880

theorem conjecture1_2_3_5_false : ¬ Conjecture1For 2 3 5

theorem conjecture1_false : ¬ Conjecture1

theorem beta_0_5_0_7_5_lt : beta [0, 5, 0, 7, 5] < beta [0, 4, 0, 7, 6]

theorem conjecture3_false : ¬ Conjecture3

theorem specialCase_false : ¬ SpecialCase
