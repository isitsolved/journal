import Main      -- leanprover-community/riemann-hypothesis: `riemannHypothesis`
import LiCriterion

theorem li_criterion_rhs {n : ℕ} (hn : 0 < n) : 0 < RiemannHypothesis.lambda n :=
  RiemannHypothesis.li_criterion_rhs_of_RH riemannHypothesis hn

#print axioms li_criterion_rhs
