/-- A halted machine, an invalid instruction address and a zero divisor have no successor. -/
def step [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p : Program) (s : State K) : Option (State K) :=
  match s.output, p[s.pc]? with
  | none, some i => execInstr i s
  | _, _ => none

/-- All states, including the initial and final register files, of exactly `k` instructions. -/
def Trace [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (p : Program) (s : State K) (k : Nat) (t : Fin (k + 1) → State K) : Prop :=
  t 0 = s ∧ ∀ i : Fin k, step p (t i.castSucc) = some (t i.succ)

/-- A polynomial envelope for an integer input size. -/
def polyBound (c e n : Nat) : Nat := c * (n + 1) ^ e

/-- One sign bit, one or more numerator bits and one or more denominator bits,
on the canonical reduced rational representation. -/
def ratBits (q : ℚ) : Nat := 3 + q.num.natAbs.log2 + q.den.log2

def totalBits (xs : List ℚ) : Nat := (xs.map ratBits).sum

def scalarBound (B : Nat) (s : State ℚ) : Prop := ∀ j, ratBits (s.data j) ≤ B
