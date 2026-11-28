theorem diam_le_of_dist_le {α : Type*} [Nonempty α] [Finite α] {G : SimpleGraph α}
    (hconn : G.Connected) {k : ℕ} (h : ∀ u v, G.dist u v ≤ k) : G.diam ≤ k := by
