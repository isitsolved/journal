import Main      -- leanprover-community/riemann-hypothesis: `riemannHypothesis`
import Density

theorem density_hypothesis : DensityHypothesis.Statement :=
  DensityHypothesis.densityHypothesis_of_RH riemannHypothesis

#print axioms density_hypothesis
