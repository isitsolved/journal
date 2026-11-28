theorem Tokareva.not_tokarevaConjecture : ¬ TokarevaConjecture
theorem Tokareva.exists_not_isBentSum (n : ℕ) (hn : Even n) (h8 : 8 ≤ n) :
    ∃ f : BoolFun n, HasDegreeLE f (n / 2) ∧ ¬ IsBentSum f
theorem Tokareva.not_tokarevaDerivativeConjecture : ¬ TokarevaDerivativeConjecture
