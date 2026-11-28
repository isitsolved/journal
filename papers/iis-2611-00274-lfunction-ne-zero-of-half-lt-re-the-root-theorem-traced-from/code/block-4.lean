def ramp (f : N ? C) (y : R) : C :=
  ? n ? Finset.range (?y?? + 1), (? n : C) * f n * ((max (y / n - 1) 0 : R) : C)

def Gchi {N : N} [NeZero N] (? : DirichletCharacter C N) (y : R) : C :=
  if ? = 1 then
    ramp (fun n => ? n) y - ((y * Real.log y : R) : C) + (((1 + Real.eulerMascheroniConstant) * y : R) : C)
  else
    ramp (fun n => ? n) y + (y : C) * (deriv (DirichletCharacter.LFunction ?) 1 / DirichletCharacter.LFunction ? 1)

def Gm (F : CharFamily) (y : R) : R := ? i, F.a i * (Gchi (F.? i) y).re

def ZeroFree (F : CharFamily) (? : R) : Prop :=
  ? i, ? s : C, ? < s.re ? DirichletCharacter.LFunction (F.? i) s ? 0
