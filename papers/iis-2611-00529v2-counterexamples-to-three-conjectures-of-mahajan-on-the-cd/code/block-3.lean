theorem beta_14_2_8_0_3 : beta [14, 2, 8, 0, 3] = 248291708643500760

theorem beta_14_3_8_0_2 : beta [14, 3, 8, 0, 2] = 248661783213228000

theorem beta_14_2_8_0_3_lt : beta [14, 2, 8, 0, 3] < beta [14, 3, 8, 0, 2]

theorem conjecture2_false : ¬ Conjecture2

theorem beta_rec (M : List ℕ) (hM : M ≠ []) (h0 : M ≠ [0]) :
    beta M = ((decrements M).map beta).sum + ((merges M).map beta).sum

theorem beta_zero : beta [0] = 1

theorem beta_2_j_2_2_2_lt (j : ℕ) (hj : 3 ≤ j) :
    beta [2, j, 2, 2, 2] < beta [2, 2, j, 2, 2]

theorem beta_2_2_2_j_2_lt (j : ℕ) (hj : 3 ≤ j) :
    beta [2, 2, 2, j, 2] < beta [2, 2, j, 2, 2]

theorem beta_j_2_8_0_3_lt (j : ℕ) (hj : 14 ≤ j) :
    beta [j, 2, 8, 0, 3] < beta [j, 3, 8, 0, 2]

theorem beta_0_5_0_j_5_lt (j : ℕ) (hj : 7 ≤ j) :
    beta [0, 5, 0, j, 5] < beta [0, 4, 0, j, 6]

theorem conjecture1_2_j_5_false (j : ℕ) (hj : 3 ≤ j) : ¬ Conjecture1For 2 j 5
