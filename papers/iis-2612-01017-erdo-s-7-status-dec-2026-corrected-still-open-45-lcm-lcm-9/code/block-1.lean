theorem erdos_7 : ∃ (C : StrictCoveringSystem ℤ), ∀ i,
    ¬ C.moduli i ≤ Ideal.span {2} ∧ C.moduli i ≠ ⊤
