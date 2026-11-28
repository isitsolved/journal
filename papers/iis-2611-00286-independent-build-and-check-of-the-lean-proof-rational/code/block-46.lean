theorem address_registers_stay_small {m d : ℕ} {input : List ℚ} {p : RAM.Program} {k : ℕ}
    {t : Fin (k + 1) → RAM.State ℚ} (htr : RAM.Trace p (RAM.start [m, d] input) k t)
    {B : ℕ} (hB : programAddressConst p ≤ B) (hm : m ≤ B) (hd : d ≤ B)
    (i : Fin (k + 1)) (j : ℕ) : (t i).index j ≤ B + i := by
