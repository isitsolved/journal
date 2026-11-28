theorem RamseyBounds.ramsey_4_5_3 : ∃ c : Finset (Fin 37) → Bool, IsRamseyColouring 3 4 5 c
theorem RamseyBounds.ramsey_4_6_3 : ∃ c : Finset (Fin 70) → Bool, IsRamseyColouring 3 4 6 c
theorem RamseyBounds.ramsey_5_5_3 : ∃ c : Finset (Fin 98) → Bool, IsRamseyColouring 3 5 5 c
theorem RamseyBounds.not_forall_exists_monochromatic_98 :
    ¬ ∀ c : Finset (Fin 98) → Bool, ∃ S : Finset (Fin 98), S.card = 5 ∧
      ∃ color : Bool, ∀ e : Finset (Fin 98), e ⊆ S → e.card = 3 → c e = color
