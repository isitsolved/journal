def PChar.ZeroFreeAbove (? : PChar) (? : R) : Prop :=
  ? s : C, ? < s.re ? DirichletCharacter.LFunction ?.? s ? 0

def ZeroFreeOn (Q : PChar ? Prop) : Prop := ? ? : PChar, Q ? ? ?.ZeroFreeAbove (1 / 2)

def ZeroFreeAll : Prop := ZeroFreeOn fun _ => True
