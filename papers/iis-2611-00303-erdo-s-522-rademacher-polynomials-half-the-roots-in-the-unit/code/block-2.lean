-- Probability/RademacherSequence.lean L28–32
abbrev RademacherSequence := ℕ → Bool
def rademacherSequenceMeasure : Measure RademacherSequence :=
  Measure.infinitePi (fun _ : ℕ => (PMF.uniformOfFintype Bool).toMeasure)

-- Probability/LogMoments/FiniteFourier.lean L29
def sign (b : Bool) : ℂ := if b then 1 else -1

-- Basic/PolynomialPrefixes.lean L20–21
def polynomialPrefix (ξ c : ℕ → ℂ) (N : ℕ) : Polynomial ℂ :=
  ∑ k ∈ Finset.range (N + 1), C (ξ k * c k) * X ^ k

-- Basic/ZeroCount.lean L17–23
def zeroCountIn (P : Polynomial ℂ) (s : Set ℂ) : ℕ := by
  classical
  exact (P.roots.filter (fun z ↦ z ∈ s)).card
def closedZeroCount (P : Polynomial ℂ) (r : ℝ) : ℕ :=
  zeroCountIn P {z | ‖z‖ ≤ r}
