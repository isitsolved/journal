structure Polytope where
  Space : Type
  [group : NormedAddCommGroup Space]
  [moduleSpace : NormedSpace ℝ Space]
  [finiteDim : FiniteDimensional ℝ Space]
  Coord : Type
  basis : Basis Coord ℝ Space
  Row : Type
  [finiteRow : Finite Row]
  sys : System Space Row
  rationalNormal : ∀ row coord, ∃ value : ℚ, sys.normal row (basis coord) = value
  rationalRhs : ∀ row, ∃ value : ℚ, sys.rhs row = value
  compact : IsCompact sys.body
  nonempty : sys.body.Nonempty
