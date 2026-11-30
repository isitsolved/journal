theorem C52_card : C52.card = 52

theorem C52_verts_card : (verts C52).card = 210

theorem C52_dedges_card : (dedges C52).card = 522

theorem C52_isHexagonalSystem : IsHexagonalSystem C52

theorem clarCount_C52_zero_pos : 0 < clarCount C52 0

theorem clarCount_C52_27 : clarCount C52 27 = 1

theorem clarCount_C52_26_le : clarCount C52 26 ≤ 201

theorem le_clarCount_C52_25 : 57957 ≤ clarCount C52 25

theorem C52_not_logConcave : clarCount C52 26 ^ 2 < clarCount C52 25 * clarCount C52 27

theorem clarLogConcaveConjecture_false : ¬ ClarLogConcaveConjecture
