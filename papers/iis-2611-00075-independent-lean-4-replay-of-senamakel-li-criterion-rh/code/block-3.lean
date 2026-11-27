theorem li_criterion_rhs_of_RH (hRH : RiemannHypothesis) : LiCriterionRHS := by
  intro n hn
  obtain ⟨ρ, hρ, hR⟩ := exists_nontrivialPosZeros_norm_gt n
  exact (summable_lambda_summand_of_RH hRH n).tsum_pos
    (fun ρ => by rw [summand_eq_of_RH hRH]; positivity) ⟨ρ, hρ⟩
    (summand_pos_of_RH hRH hn ⟨ρ, hρ⟩ hR)

theorem li_criterion_forward : RiemannHypothesis → ∀ n > 0, 0 < lambda n :=
  fun hRH _ hn => li_criterion_rhs_of_RH hRH hn
