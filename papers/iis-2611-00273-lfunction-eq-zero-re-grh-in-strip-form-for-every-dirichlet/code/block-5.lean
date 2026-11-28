     lemma LFunction_changeLevel {M N : N} [NeZero M] [NeZero N] (hMN : M | N)
         (? : DirichletCharacter C M) {s : C} (h : ? ? 1 ? s ? 1) :
         LFunction (changeLevel hMN ?) s =
           LFunction ? s * ? p ? N.primeFactors, (1 - ? p * p ^ (-s))
     