  theorem no_rational_point_on_every_face (t : Fin 3 → ℝ) (s : ℝ) (hs : 0 < s)
      (R : Matrix (Fin 3) (Fin 3) ℝ) (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
      ¬ ∀ j : Fin 20, HasRatPoint t s R j
  