def unitVec : Finset (ℤ × ℤ) := {(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)}

def cellDir : Finset (ℤ × ℤ) := {(2, -1), (1, 1), (-1, 2), (-2, 1), (-1, -1), (1, -2)}

def corners (c : ℤ × ℤ) : Finset (ℤ × ℤ) := unitVec.image fun d => c + d

def verts (H : Finset (ℤ × ℤ)) : Finset (ℤ × ℤ) := H.biUnion corners

def dedges (H : Finset (ℤ × ℤ)) : Finset ((ℤ × ℤ) × (ℤ × ℤ)) :=
  H.biUnion fun c => (corners c ×ˢ corners c).filter fun p => p.2 - p.1 ∈ unitVec

def IsHexagonalSystem (H : Finset (ℤ × ℤ)) : Prop :=
  H.Nonempty ∧ (∀ c ∈ H, (3 : ℤ) ∣ c.1 - c.2) ∧
    (∀ c ∈ H, ∀ d ∈ H, Relation.ReflTransGen (fun x y => y ∈ H ∧ y - x ∈ cellDir) c d) ∧
    2 * (verts H).card + 2 * H.card = (dedges H).card + 2

def IsClarCover (H S : Finset (ℤ × ℤ)) (M : Finset ((ℤ × ℤ) × (ℤ × ℤ))) : Prop :=
  S ⊆ H ∧ (∀ c ∈ S, ∀ d ∈ S, c ≠ d → Disjoint (corners c) (corners d)) ∧
    M ⊆ dedges H ∧ (∀ e ∈ M, (e.2, e.1) ∈ M) ∧ (∀ e ∈ M, e.1 ∉ verts S) ∧
    ∀ v ∈ verts H, v ∉ verts S → ∃! e, e ∈ M ∧ e.1 = v

noncomputable def clarCount (H : Finset (ℤ × ℤ)) (k : ℕ) : ℕ :=
  Set.ncard {p : Finset (ℤ × ℤ) × Finset ((ℤ × ℤ) × (ℤ × ℤ)) |
    IsClarCover H p.1 p.2 ∧ p.1.card = k}

def ClarLogConcaveConjecture : Prop :=
  ∀ H : Finset (ℤ × ℤ), IsHexagonalSystem H → 0 < clarCount H 0 →
    ∀ k : ℕ, clarCount H k * clarCount H (k + 2) ≤ clarCount H (k + 1) ^ 2

def C52 : Finset (ℤ × ℤ) := { the 52 centres of the list above }
