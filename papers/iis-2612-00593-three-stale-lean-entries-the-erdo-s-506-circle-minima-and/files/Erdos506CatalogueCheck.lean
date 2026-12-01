import Erdos506.Canonical
open EuclideanGeometry
abbrev Plane506 := EuclideanSpace ℝ (Fin 2)
namespace Independent506
noncomputable def count (P : Set Plane506) : ℕ :=
  Set.ncard { s : Sphere Plane506 | 3 ≤ {p ∈ P | p ∈ s}.ncard }
example : count = Erdos506.numCircles := rfl
def answer (n : ℕ) : ℕ :=
  if n=6 then 8 else if n=7 then 11 else if n=8 then 17
  else (n-1).choose 2 + 1 - (n-1)/2
theorem agree (n : ℕ) : answer n = Erdos506.v1Target n := by
  unfold answer Erdos506.v1Target Erdos506.v1UniformTarget
  split_ifs <;> omega
theorem full (n : ℕ) (hn : 4 ≤ n) :
    IsLeast {k : ℕ | ∃ P : Finset Plane506, P.card = n ∧
      ¬ Collinear ℝ (P : Set Plane506) ∧ ¬ Cospherical (P : Set Plane506) ∧
      count (P : Set Plane506) = k} (answer n) := by
  rw [agree]
  exact Erdos506.erdos_506 n hn
theorem small (n : ℕ) (hn : 4 ≤ n) (_ : n ≤ 393) :
    IsLeast {k : ℕ | ∃ P : Finset Plane506, P.card = n ∧
      ¬ Collinear ℝ (P : Set Plane506) ∧ ¬ Cospherical (P : Set Plane506) ∧
      count (P : Set Plane506) = k} (answer n) := full n hn
#print axioms Erdos506.erdos_506
#print axioms Independent506.full
#print axioms Independent506.small
end Independent506

namespace Upstream506
open EuclideanGeometry
local notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

noncomputable def numCircles (P : Set ℝ²) : ℕ :=
  Set.ncard { s : Sphere ℝ² | 3 ≤ {p ∈ P | p ∈ s}.ncard }
example : numCircles = Erdos506.numCircles := rfl
def erdos_506.answer := Independent506.answer
def erdos_506.variants.small_n.answer := Independent506.answer

theorem erdos_506 (n : ℕ) (hn : 4 ≤ n) :
    IsLeast { k : ℕ | ∃ P : Finset ℝ²,
        P.card = n ∧ ¬ Collinear ℝ (P : Set ℝ²) ∧ ¬ Cospherical (P : Set ℝ²) ∧
        numCircles (P : Set ℝ²) = k }
      (erdos_506.answer n) := by
  exact Independent506.full n hn
#print axioms erdos_506

theorem erdos_506.variants.small_n (n : ℕ) (hn : 4 ≤ n) (hn' : n ≤ 393) :
    IsLeast { k : ℕ | ∃ P : Finset ℝ²,
        P.card = n ∧ ¬ Collinear ℝ (P : Set ℝ²) ∧ ¬ Cospherical (P : Set ℝ²) ∧
        numCircles (P : Set ℝ²) = k }
      (erdos_506.variants.small_n.answer n) := by
  exact Independent506.small n hn hn'
#print axioms erdos_506.variants.small_n
end Upstream506
