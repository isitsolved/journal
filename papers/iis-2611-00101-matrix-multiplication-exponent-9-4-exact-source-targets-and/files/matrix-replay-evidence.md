# Matrix multiplication exponent replay evidence

Registry source 3344da59991ed94f9ba711217b29c1d760badfa6.
Third-party build source 92b516ef8e2abf66c3db7aa31438d3010bc7956f.
The 593 project files in the solution and challenge import closure, toolchain, manifest, lakefile, and challenge JSON match.
Pinned toolchain Lean 4.34.1 (5045d0056413266e57c625dcd7c365b10e377c52), Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612.
Compiler flags kept autoImplicit off.

The proof-check commands ran without network access and with a fresh home. The attached inventory script consumes the two compressed exports in a directory named certificates.

```sh
zstd -dc certificates/export.ndjson.zst > solution.ndjson
susz pack solution.ndjson solution.susz --no-index --threads 1
gruszka solution.susz 1
```

The same commands ran for phase4-export.ndjson.zst. Both checker invocations exited 0.

Local offline source build so far.

```text
Fri Nov 27 21:03:42 UTC 2026
Lean (version 4.34.1, x86_64-unknown-linux-gnu, commit 5045d0056413266e57c625dcd7c365b10e377c52, Release)
✔ [2061/2061] Built OAI.LinearAlgebra.MatrixExponent.RationalCircuits (94s)
Build completed successfully (2061 jobs).
✔ [2062/2066] Built OAI.LinearAlgebra.MatrixExponent.Rectangle.Model (50s)
✔ [2063/2067] Built OAI.LinearAlgebra.MatrixExponent.Rectangle.Weights (45s)
```

Both offline export replays.

```text

export.ndjson.zst
Fri Nov 27 20:57:53 UTC 2026
solution.ndjson: OK
names 594496, levels 3240, expressions 21737166 (MAIN 6116573, in blocks 15620593), declarations 92673 (blocks 62370); MAIN 46887642 bytes, PROOFS 70349014, INDEX 0, SOURCE 163; file 117236935 bytes
accepted
Fri Nov 27 20:58:35 UTC 2026

phase4-export.ndjson.zst
Fri Nov 27 20:58:35 UTC 2026
solution.ndjson: OK
names 591042, levels 3284, expressions 21618348 (MAIN 6034645, in blocks 15583703), declarations 92099 (blocks 62092); MAIN 46333980 bytes, PROOFS 69606021, INDEX 0, SOURCE 163; file 115940280 bytes
accepted
Fri Nov 27 20:59:33 UTC 2026
```

Proof-target and axiom inventory.

```text
export.ndjson.zst
uncompressed SHA-256 90444ef2fcf006e9f6872bfff99bd7b77c68c8f85dcaefbb379da511308b5f44
theorem OAI.LinearAlgebra.MatrixExponent.omega_eq type expression 21556289
theorem OAI.LinearAlgebra.SpectralBooks.dual_exponent type expression 21729314
theorem OAI.LinearAlgebra.SpectralBooks.formalOmega_square_eq_omega type expression 3318325
theorem OAI.LinearAlgebra.SpectralBooks.rectangular_exponent type expression 21737053
theorem OAI.LinearAlgebra.SpectralBooks.square_exponent type expression 21556300
all exported axioms Classical.choice, Quot.sound, propext
phase4-export.ndjson.zst
uncompressed SHA-256 7738050c956fa845665ff0b456b25a4f6f04c10169b1a94a24af82d6bf54cbff
theorem PerN.asymptoticRank_holds type expression 21593539
theorem PerN.borderRankLower_holds type expression 21618336
theorem PerN.gatesPerNAll_holds type expression 21591994
theorem PerN.gatesPerN_holds type expression 21592041
all exported axioms Classical.choice, Quot.sound, propext
```

