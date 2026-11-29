/-- **Main inequality.** For the data `D` we have `m rem ≤ f a log⁵ b`. … -/
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
