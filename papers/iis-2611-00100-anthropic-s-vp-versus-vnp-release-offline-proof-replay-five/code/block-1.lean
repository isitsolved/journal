theorem separation : Separation.{u} := fun F _ =>
  ⟨fun f hf => ((Paper.cor_allclasses F).1 (hf : toNc f ∈ Nc.VP F) : toNc f ∈ Nc.VNP F),
    fun h => (Paper.cor_allclasses F).2 fun g hg => (h (a := ofNc g) hg : ofNc g ∈ VP F)⟩

def Separation : Prop := ∀ (F : Type u) [Field F], VP F ⊂ VNP F
