def nextGeneration (A : Set ℕ) : Set ℕ :=
  {z : ℕ | ∃ x y, x ∈ A ∧ y ∈ A ∧ x ≠ y ∧ z = x * y - 1}

def sequenceSet (n : ℕ) : Set ℕ :=
  Nat.rec {2, 3} (fun _ previous => previous ∪ nextGeneration previous) n

def generatedSet : Set ℕ := ⋃ n : ℕ, sequenceSet n
