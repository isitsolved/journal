theorem Erdos19.erdos_19.variants.le_ten :
    ∀ (V : Type) (n : ℕ) (C : EFLConfig V n), n ≤ 10 → C.graph.chromaticNumber = n
theorem Erdos19.erdos_19.variants.lt_ten :
    ∀ (V : Type) (n : ℕ) (C : EFLConfig V n), n < 10 → C.graph.chromaticNumber = n
