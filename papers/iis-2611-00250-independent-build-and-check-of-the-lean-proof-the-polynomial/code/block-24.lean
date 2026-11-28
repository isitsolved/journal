theorem adj_one_iff {body : Set E} (u v : Vertex body) :
    (graph body 1).Adj u v ↔ u ≠ v ∧ IsFace body (segment ℝ u.val v.val) := by
