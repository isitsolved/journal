def LindelofHypothesis : Prop :=
  ∀ ε : ℝ, 0 < ε →
    (fun t : ℝ => ‖riemannZeta (1 / 2 + t * I)‖) =O[atTop] fun t : ℝ => t ^ ε

def DirichletLindelofHypothesis : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (ε : ℝ), 0 < ε →
    (fun t : ℝ => ‖DirichletCharacter.LFunction χ (1 / 2 + t * I)‖) =O[atTop]
      fun t : ℝ => t ^ ε
