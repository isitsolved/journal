theorem erdos_1112_int (k d₁ d₂ : ℕ) (hk : 3 ≤ k) (hd₁ : 1 ≤ d₁) (hd : d₁ < d₂) :
    QuestionInt k d₁ d₂ ↔ k + 1 ≤ d₂ :=
  (question_iff_questionInt k d₁ d₂).symm.trans (erdos_1112 k d₁ d₂ hk hd₁ hd)
