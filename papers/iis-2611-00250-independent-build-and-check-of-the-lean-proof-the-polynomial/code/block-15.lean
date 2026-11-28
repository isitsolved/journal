structure IsFace (body face : Set Space) : Prop where
  convex : Convex ℝ face
  extreme : IsExtreme ℝ body face

def dim (face : Set Space) : ℕ := finrank ℝ (vectorSpan ℝ face)

def facets (body : Set Space) : Set (Set Space) :=
  {face | IsFace body face ∧ face.Nonempty ∧ dim face + 1 = dim body}

def Simple (body : Set Space) : Prop :=
  ∀ point ∈ body.extremePoints ℝ, {face ∈ facets body | point ∈ face}.ncard = dim body

structure System (Space : Type) [AddCommGroup Space] [Module ℝ Space] (Row : Type) where
  normal : Row → Space →ₗ[ℝ] ℝ
  rhs : Row → ℝ
...
def body : Set Space := {point | ∀ row, sys.rhs row ≤ sys.normal row point}
