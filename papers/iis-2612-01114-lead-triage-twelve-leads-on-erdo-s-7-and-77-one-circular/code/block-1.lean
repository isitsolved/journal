axiom sieve_criterion
    {K : Nat} (cs : CoveringSystem K) (h_odd : CS_allOdd cs)
    (δs : List ℚ) (ca1 ca3 : ℚ)
    (hca1_ge : 1 ≤ ca1)
    (h_sum_lt : sieveSum ca1 ca3 (nonsfBlockSizes cs) δs < 1) : False
