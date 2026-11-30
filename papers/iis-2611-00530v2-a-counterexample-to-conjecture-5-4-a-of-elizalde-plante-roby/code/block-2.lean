theorem le_iff_reflTransGen (a i j : ℕ) : le a i j ↔ Relation.ReflTransGen (Covers a) i j

theorem rho_antichain (a t : ℕ) (A : Finset ℕ) : Antichain a t (rho a t A)

theorem isOrbit_minimalPeriod (a t : ℕ) (O : List (List ℕ)) (h : IsOrbit a t O) :
    Function.minimalPeriod (rho a t) (nth O 0) = O.length

theorem isOrbit_chiOrbit (a t : ℕ) (O : List (List ℕ)) (h : IsOrbit a t O) :
    chiOrbit a t (nth O 0) = ∑ i ∈ Finset.range O.length, chi (nth O i)

theorem rho_two_two_empty : rho 2 2 ∅ = {1, 3}

theorem rho_two_two_pair : rho 2 2 {1, 3} = {2}

theorem rho_two_two_top : rho 2 2 {2} = ∅

theorem rho_two_two_left : rho 2 2 {1} = {3}

theorem rho_two_two_right : rho 2 2 {3} = {1}

theorem orbit13_isOrbit : IsOrbit 3 4 orbit13

theorem orbit30_isOrbit : IsOrbit 3 4 orbit30

theorem orbit13_head : nth orbit13 0 = ∅

theorem orbit30_head : nth orbit30 0 = {1}

theorem minimalPeriod_three_four_empty : Function.minimalPeriod (rho 3 4) ∅ = 13

theorem chiOrbit_three_four_empty : chiOrbit 3 4 ∅ = 33

theorem minimalPeriod_three_four_one : Function.minimalPeriod (rho 3 4) {1} = 30

theorem chiOrbit_three_four_one : chiOrbit 3 4 {1} = 77

theorem ground_three_fourteen : ground 3 14 = Finset.Icc 1 41

theorem orbitA_isOrbit : IsOrbit 3 14 orbitA

theorem orbitB_isOrbit : IsOrbit 3 14 orbitB

theorem orbitA_head : nth orbitA 0 = {12, 24, 35}

theorem orbitB_head : nth orbitB 0 = {12, 19, 29, 36}

theorem antichain_A : Antichain 3 14 {12, 24, 35}

theorem antichain_B : Antichain 3 14 {12, 19, 29, 36}

theorem minimalPeriod_A : Function.minimalPeriod (rho 3 14) {12, 24, 35} = 90

theorem minimalPeriod_B : Function.minimalPeriod (rho 3 14) {12, 19, 29, 36} = 90

theorem chiOrbit_A : chiOrbit 3 14 {12, 24, 35} = 792

theorem chiOrbit_B : chiOrbit 3 14 {12, 19, 29, 36} = 798

theorem not_homometric_three_fourteen : ¬ Homometric 3 14

theorem conjecture54a_false : ¬ Conjecture54a
