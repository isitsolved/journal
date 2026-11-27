theorem not_polynomialHirsch :
  � (? coeff power : N, ? poly : Polytope, Simple poly.body ? (graph poly.body 1).Connected ?
    ? first last : poly.V, poly.dist 1 first last = coeff * (poly.facetCount + 1) ^ power)

theorem superpolynomial_graph_diameter :
    ? family : N ? Polytope,
      (?? n in atTop, Simple (family n).body ? (graph (family n).body 1).Connected ?
        (family n).facetCount = n) ?
      Subpolynomial (fun n => (family n).dimension) ?
      Superpolynomial (fun n => (graph (family n).body 1).diam)
