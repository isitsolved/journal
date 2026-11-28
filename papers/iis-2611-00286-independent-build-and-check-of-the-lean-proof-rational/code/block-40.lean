universe u
/-- One finite rational-constant program is selected before the input field. -/
def StronglyPolynomialOrderedFieldFeasibility : Prop :=
  ∃ (p : Program) (c e : Nat), ∀ (K : Type u) [Field K] [LinearOrder K] [IsStrictOrderedRing K],
    ∀ (m d : Nat), 0 < m → 0 < d → ∀ (A : Matrix (Fin m) (Fin d) K) (b : Fin m → K),
    ∃ (k : Nat) (t : Fin (k + 1) → State K),
      Trace p (start [m, d] (lpInput A b)) k t ∧ k ≤ polyBound c e (m + d) ∧
      NormalizedFeasibilityOutput A b (t (Fin.last k))
