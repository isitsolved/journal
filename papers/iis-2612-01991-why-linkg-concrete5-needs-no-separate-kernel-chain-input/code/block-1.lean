theorem linkG_concrete5 (𝒞 : FamClass) (hT : Closed 𝒞 fun Fm _ => GroupCompatibilityFamily Fm) (h2 : Closed 𝒞 fun Fm _ => Adm2F Fm) :
    Closed 𝒞 fun Fm _ => LinkG Fm :=
  linkG_concrete_noKer 𝒞 loc_proved hT h2
