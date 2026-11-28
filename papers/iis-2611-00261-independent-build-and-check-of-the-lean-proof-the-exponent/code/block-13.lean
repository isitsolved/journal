/-- The square matrix multiplication exponent over every field. -/
theorem square_exponent (F : Type*) [Field F] : formalOmega F 1 1 1 = (9 : ℝ) / 4 :=
  (formalOmega_square_eq_omega F).trans (MatrixExponent.omega_eq F)
