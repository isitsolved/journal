def IsLiftWt {n d : ℕ} (lam : DomWeight n) (mX mW : ℤ) (lam' : DomWeight d) : Prop :=
  ∀ k : Fin d, 2 * lam'.w k = (if h : (k : ℕ) < n then 2 * lam.w ⟨k, h⟩ - d - mW else 0) + n + mX
