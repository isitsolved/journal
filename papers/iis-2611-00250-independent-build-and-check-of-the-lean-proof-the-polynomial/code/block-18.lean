abbrev body := poly.sys.body
abbrev V := Vertex poly.body
def dimension := dim poly.body
def facetCount := (facets poly.body).ncard
abbrev dist (moves : ℕ) := (graph poly.body moves).dist

instance : Nonempty poly.V := poly.compact.extremePoints_nonempty poly.nonempty |>.to_subtype
instance : Finite poly.V := poly.sys.finite_vertices.to_subtype
