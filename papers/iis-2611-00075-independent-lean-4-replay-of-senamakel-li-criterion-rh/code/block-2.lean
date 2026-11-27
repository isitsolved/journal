def nontrivialPosZeros : Set ℂ := {z | 0 < z.re ∧ z.re < 1 ∧ 0 < z.im ∧ riemannZeta z = 0}

noncomputable def lambda (n : ℕ) : ℝ := ∑' ρ : nontrivialPosZeros, 2 * (1 - (1 - 1 / ρ.1) ^ n).re

/-- formal-conjectures `li_criterion` (`research solved`), as a `Prop`. -/
def LiCriterion : Prop := RiemannHypothesis ↔ ∀ n > 0, 0 < lambda n

/-- formal-conjectures `li_criterion_rhs` (`research open`), as a `Prop`. -/
def LiCriterionRHS : Prop := ∀ {n : ℕ} (_hn : 0 < n), 0 < lambda n
