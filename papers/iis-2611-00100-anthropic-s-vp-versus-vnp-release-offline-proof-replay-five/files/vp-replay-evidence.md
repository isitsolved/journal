# VP versus VNP replay evidence

Project tree b076b4b081298c4e909bac3f87f0e4462d1fb2cb.
Local source db8472ee0fe3ebea21765160a6e3a04f5eaba4c5.
Published export source 11b6c7e3c927df2658f513b6b68ea7f8929c62c5.
Project Lean 4.33.1 (819816b2e0a3bf405af45ae5c7af2491d8f5bee6) and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.
Gruszka 0.2.4 at ef1dbf34d045a24d7cb37d0a9362f5c12dfb95e9 and Susz 0.5.0 were built offline.

```sh
gzip -dc vp-vnp-export-solution-theorems.ndjson.gz > solution.ndjson
susz pack solution.ndjson solution.susz --no-index --threads 1
gruszka solution.susz 1
lean --run ExactChallenge.lean Challenge.olean Solution.olean
lean --run ReadAxiomIndex.lean Solution.olean
```

Each command above ran with a network namespace with no routes and no host home mounted.

Proof export output, with temporary paths abbreviated.

```text
Fri Nov 27 20:32:47 UTC 2026
/certs/vp-vnp-export-solution-theorems.ndjson.gz: OK
60d25e1af9cede90e4a7ba2b2169b9d8eef2d540397cb5d3cdd6e319821b2bcc  solution.ndjson
names 396707, levels 3008, expressions 11161890 (MAIN 3162712, in blocks 7999178), declarations 60921 (blocks 42799); MAIN 24947485 bytes, PROOFS 36161521, INDEX 0, SOURCE 163; file 61109285 bytes
accepted
Fri Nov 27 20:33:44 UTC 2026
```

Exact theorem type comparison.

```text
MATCH Solution.mainTheorem
MATCH Solution.mainTheoremApprox
MATCH Solution.separation
MATCH Solution.separationClosure
MATCH Solution.permanent_over_real
```

Compiler-generated axiom records.

```text
Axiom index _private.Lean.Util.CollectAxioms.0.Lean.exportedAxiomsExt
Solution.mainTheorem [propext, Classical.choice, Quot.sound]
Solution.mainTheoremApprox [propext, Classical.choice, Quot.sound]
Solution.separation [propext, Classical.choice, Quot.sound]
Solution.separationClosure [propext, Classical.choice, Quot.sound]
Solution.permanent_over_real [propext, Classical.choice, Quot.sound]
```
