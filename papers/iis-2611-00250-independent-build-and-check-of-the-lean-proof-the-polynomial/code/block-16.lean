abbrev Vertex (body : Set Space) := ↥(body.extremePoints ℝ)

def graph (body : Set Space) (moves : ℕ) : SimpleGraph (Vertex body) where
  Adj first last := first ≠ last ∧ ∃ face, IsFace body face ∧ dim face ≤ moves ∧
    first.val ∈ face ∧ last.val ∈ face
