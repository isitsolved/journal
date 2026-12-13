theorem UpperTheory.V.X.propZ :
    HV.PropZ := by
  intro Ω _ _ _ l _ c e h5 h2 hev hd
  by_cases h : l - 1 ∣ e
  · exact UpperTheory.V.X.zOne Ω l c.O (by omega) e (by omega) h
  · exact UpperTheory.V.X.zQuad Ω l c.O h5 e hev hd h
