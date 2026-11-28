def DirichletLZerosOnLine : Prop :=
  ? (N : N) [NeZero N] (? : DirichletCharacter C N) (s : C),
    0 < s.re ? s.re < 1 ? DirichletCharacter.LFunction ? s = 0 ? s.re = 1 / 2
