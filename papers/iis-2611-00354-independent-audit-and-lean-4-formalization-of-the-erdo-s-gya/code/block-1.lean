theorem Erdos64Diam3.exists_cycle_four_or_eight_of_edist_le_three
    {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hmin : G.minDegree ≥ 4) (hdiam : ∀ u v : V, G.edist u v ≤ 3) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = 4 ∨ c.length = 8)

theorem Erdos64Diam3.exists_cycle_four_or_eight_of_ediam_le_three
    {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hmin : G.minDegree ≥ 4) (hediam : G.ediam ≤ 3) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = 4 ∨ c.length = 8)

theorem Erdos64Diam3.exists_cycle_four_or_eight_of_connected_diam_le_three
    {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hmin : G.minDegree ≥ 4) (hconn : G.Connected) (hdiam : G.diam ≤ 3) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = 4 ∨ c.length = 8)

theorem Erdos64Diam3.erdos_64_of_minDegree_ge_four_ediam_le_three
    {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hmin : G.minDegree ≥ 4) (hediam : G.ediam ≤ 3) :
    ∃ (k : ℕ) (v : V) (c : G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k

theorem Erdos64Diam3.erdos_64_of_minDegree_ge_four_connected_diam_le_three
    {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hmin : G.minDegree ≥ 4) (hconn : G.Connected) (hdiam : G.diam ≤ 3) :
    ∃ (k : ℕ) (v : V) (c : G.Walk v v), k ≥ 2 ∧ c.IsCycle ∧ c.length = 2 ^ k
