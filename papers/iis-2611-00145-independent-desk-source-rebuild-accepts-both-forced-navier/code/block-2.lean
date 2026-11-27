NavierStokes.Comparator.navier_stokes_breakdown_periodic :
∀ nu > 0,
  ∃ u₀ f,
    NavierStokes.Comparator.InitialVelocityConditionPeriodic u₀ ∧
      NavierStokes.Comparator.ForceConditionPeriodic f ∧
        ¬∃ v p, NavierStokes.Comparator.NavierStokesExistenceAndSmoothnessPeriodic nu u₀ f v p
