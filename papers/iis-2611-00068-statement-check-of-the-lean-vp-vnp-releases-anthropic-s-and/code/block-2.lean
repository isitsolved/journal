theorem vp_ne_vnp (F : Type u) [Field F] :
    (Valiant.Project.IsVP : Valiant.Project.Family F (fun n => Fin n × Bool) → Prop) ≠
      Valiant.Project.IsVNP
