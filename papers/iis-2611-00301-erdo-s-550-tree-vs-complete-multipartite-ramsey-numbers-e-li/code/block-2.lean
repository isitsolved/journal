noncomputable def ramsey {α β : Type*} (J : SimpleGraph α) (L : SimpleGraph β) : ℕ :=
  sInf {N | ∀ G : SimpleGraph (Fin N), J ⊑ G ∨ L ⊑ Gᶜ}

noncomputable def Kmult (k : ℕ) (m : Fin k → ℕ) :
    SimpleGraph ((i : Fin k) × Fin (m i)) :=
  completeMultipartiteGraph (fun i => Fin (m i))
