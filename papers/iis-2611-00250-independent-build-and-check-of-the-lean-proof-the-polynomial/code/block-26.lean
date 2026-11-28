theorem claim_of_theorem_1_1 :
    ∃ family : ℕ → Polytope,
      (∀ᶠ n in atTop, Simple (family n).body ∧ (graph (family n).body 1).Connected ∧
        (family n).facetCount = n) ∧
      Subpolynomial (fun n => (family n).dimension) ∧
      Superpolynomial (fun n => (graph (family n).body 1).diam) := by
  obtain ⟨family, h1, h2, h3, -⟩ :=
    OAI.Geometry.Hirsch.theorem_1_1 (fun _ => 1) (fun _ => Nat.zero_lt_one) one_subpolynomial
  refine ⟨fun n => (family n).poly, ?_, h2, h3⟩
  filter_upwards [h1] with n hn
  exact hn
