noncomputable def formalF (n : ℕ) : ℕ :=
  sInf {m : ℕ | ∃ k, ∃ g : ℕ → ℕ, StrictMono g ∧
    n < g 0 ∧ g (k - 1) = m ∧ ∏ i < k, g i = n.factorial}

theorem formalF_rhs :
    ∃ c,
      (fun n => formalF n - 2 * n : ℕ → ℝ) ~[atTop]
        (fun n => c * n / log (n : ℝ)) :=
  ⟨Erdos390.WholePaper.C0, formalF_isEquivalent_fixedC0⟩
