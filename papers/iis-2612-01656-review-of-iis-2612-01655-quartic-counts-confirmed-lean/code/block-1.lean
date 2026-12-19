import LinSinghal.MC
open LS
example : ciTypes 0 4 [1] = [[],[2],[3]] := by decide +kernel
example : allLinks 0 4 [1] = [[1,0],[1,1,0]] := by decide +kernel
example {P : Nat → List Nat → Prop} (F : Facts 4 P)
    (h : P 0 [1]) : False := by
  have bad : P 0 [1,1,0] :=
    F.links h [1,1,0] (by decide +kernel) (by decide +kernel)
  have hle : 1 ≤ 0 := F.vars bad
  exact (by decide : ¬ (1 ≤ 0)) hle
