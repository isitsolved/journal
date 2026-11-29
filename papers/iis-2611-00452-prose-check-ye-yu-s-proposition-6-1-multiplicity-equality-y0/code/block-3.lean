/-- **Dimension of the target.** For admissible data `D`, the dimension `D.targetDim` of the space
of good forms on `Y₀` is at most `#Ḡ · deg · mass_r`. -/
theorem targetDim_le_card_mul_besselDegree_mul_mass :
    D.targetDim ≤ Nat.card D.chosenGL * D.filling.besselDegree * mass D.E D.r
