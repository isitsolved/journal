OAI.Geometry.Hirsch.not_polynomialHirsch : ¬∃ coeff power,
    ∀ (poly : OAI.Geometry.Hirsch.Polytope),
      OAI.Geometry.Hirsch.Simple poly.body →
        (OAI.Geometry.Hirsch.graph poly.body 1).Connected →
          ∀ (first last : poly.V), poly.dist 1 first last ≤ coeff * (poly.facetCount + 1) ^ power
