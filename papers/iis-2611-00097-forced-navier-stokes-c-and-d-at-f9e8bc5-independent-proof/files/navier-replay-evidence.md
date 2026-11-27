# Forced Navier–Stokes replay evidence

Repository commit f9e8bc5b38b6e212696e8a30e3e91517af887bbd.
Lean v4.34.0-rc2, compiler commit 6a10ac8c22beadecabdbb0919c2b50214762f91d.
Mathlib commit 85e3a25e006c35636f0e53b0e9296caca2685bc0.
Standalone certificate repository commit 3b01518b6e33ab99b36a582219aa5c605be5268a.
Gruszka 0.2.4, commit ef1dbf34d045a24d7cb37d0a9362f5c12dfb95e9.
Susz 0.5.0.
Both checker binaries were built with Cargo 1.100.1 and `--locked --offline --release`.
The commands below ran in a separate network namespace with no network routes and no host home mount.

```bash
gzip -dc certificates/solution.ndjson.gz > solution.ndjson
sha256sum solution.ndjson
susz pack solution.ndjson solution.susz --no-index --threads 1
gruszka solution.susz 1
```

Exit 0. Output with the temporary directory abbreviated.

```text
Fri Nov 27 20:28:16 UTC 2026
solution.ndjson: OK
names 528190, levels 3212, expressions 19102329 (MAIN 4953741, in blocks 14148588), declarations 91747 (blocks 64396); MAIN 38786884 bytes, PROOFS 65346641, INDEX 0, SOURCE 167; file 104133808 bytes
accepted
Fri Nov 27 20:29:09 UTC 2026
```

From the attached inventory script.

```text
Uncompressed SHA-256: 588b9ac11da07f9dddbb16be962b25937f2c983dd867a2e6a917adc059962696
Exported theorem declarations: {"NavierStokes.Comparator.navier_stokes_breakdown_R3": 19079367, "NavierStokes.Comparator.navier_stokes_breakdown_periodic": 19102149}
All exported axiom declarations: Classical.choice, Quot.sound, propext
```

From the attached exported goal and definition comparison script.

```text
challenge: 31 target or project-level declarations
solution: 31 target or project-level declarations
Matching canonical fingerprints in 31 shared declarations
NavierStokes.Comparator.navier_stokes_breakdown_R3 b9baa21d253e5d1dd35a6452fc0ab76377f810d404ef56ebbde9e15c3844a717
NavierStokes.Comparator.navier_stokes_breakdown_periodic 5984958c5d31f1e9cb9d5336a024a6830d2764495a46d586ae8499dfae60c57d
Challenge-only local declarations: []
Solution-only local declarations: []
```

The source build stopped after NavierStokes.R3.ComparisonGronwall and NavierStokes.ProblemStatement completed. Loading the certificate into the standalone official Lean verifier ended with SIGKILL. The nanoda process was interrupted while under memory pressure. The completed Gruszka run checks the exported solution terms.
