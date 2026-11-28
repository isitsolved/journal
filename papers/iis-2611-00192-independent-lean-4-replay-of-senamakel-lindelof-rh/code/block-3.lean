-- Lindelof/Main.lean
theorem lindelof_of_RH (hRH : RiemannHypothesis) : LindelofHypothesis := fun _ hε =>
  isBigO_rpow_of_logBounds (logBounds_riemannZeta hRH) hε

-- Lindelof/Dirichlet.lean
theorem riemannHypothesis_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf) :
    RiemannHypothesis

theorem dirichletLindelof_of_GRH (hGRH : Erdos985.DirichletLNonvanishingRightOfHalf) :
    DirichletLindelofHypothesis
