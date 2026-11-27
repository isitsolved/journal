def C0 : ℝ :=
  (4029639598 : ℝ) / 25970038185

def secondOrderScale (n : ℕ) : ℝ :=
  (n : ℝ) / Real.log (n : ℝ)

def mainError (n : ℕ) : ℝ :=
  (f n : ℝ) -
    (2 * (n : ℝ) + C0 * secondOrderScale n)

def MainAsymptotic : Prop :=
  (mainError =o[atTop] secondOrderScale)
