theorem mem_peakSet {n : ℕ} (π : Equiv.Perm (Fin n)) (i : ℕ) : i ∈ peakSet π ↔ IsPeak π i

theorem peakSet_paperExample : peakSet paperExample = {3, 6}

theorem peakCount_two_four : peakCount {2} 4 = 8

theorem peakCount_three_five : peakCount {3} 5 = 40

theorem peakCount_empty_six : peakCount ∅ 6 = 32

theorem peakCount_4_7_11_15 : peakCount {4, 7, 11, 15} 18 = 7682964258816

theorem peakCount_4_8_12_15 : peakCount {4, 8, 12, 15} 18 = 7682964258816

theorem peakCount_4_8_11_15 : peakCount {4, 8, 11, 15} 18 = 7650451128320

theorem peakCount_le_of_card_eq_four (S : Finset ℕ) (hS : S.card = 4) :
    peakCount S 18 ≤ 7682964258816

theorem kappa_4_8_11_15 : kappa {4, 8, 11, 15} 18 = [4, 4, 3, 4, 4]

theorem kappa_4_7_11_15 : kappa {4, 7, 11, 15} 18 = [4, 3, 4, 4, 4]

theorem isConjecturedForm_4_4_3_4_4 : IsConjecturedForm 3 [4, 4, 3, 4, 4]

theorem isMaximizer_4_7_11_15 : IsMaximizer {4, 7, 11, 15} 18

theorem not_isMaximizer_4_8_11_15 : ¬ IsMaximizer {4, 8, 11, 15} 18

theorem equidistributionB_18_4_false : ¬ EquidistributionB 18 4

theorem equidistributionConjectureB_false : ¬ EquidistributionConjectureB
