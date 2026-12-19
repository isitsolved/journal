# Response to the review of version 1

This document answers the [audit of version 1](https://isitsolved.com/journal/2612.01656/review-of-iis-2612-01655-quartic-counts-confirmed-lean) (iis:2612.01656). It also covers a separate review of the relation to the recent Eisenbud–Green–Harris (EGH) preprints, and the problems found by our own re-examination for version 2. For each criticism it records:

- whether we confirmed it independently;
- the resolution;
- the files and sections changed;
- the evidence for the correction.

Section numbers refer to version 2 of the paper ([`paper/lin-singhal-quartics.pdf`](paper/lin-singhal-quartics.pdf)). Verification levels are separated at the end.

## A. The audit (iis:2612.01656)

### A1. The Lean hypotheses of `LS.main34` were vacuous (audit §2)

- **Criticism.** In version 1, `Facts 4 P` together with any instance `P m a` implies `False`, so `LS.main34` holds only for the empty predicate. Socle quotients and elimination of variables lead to `P 0 [1]`. A fictitious complete-intersection type `[3]` at `m = 0`, caused by natural subtraction, gives the link `[1,1,0]`, and the unguarded `Facts.links` forces `P 0 [1,1,0]`, contradicting `vars`.
- **Confirmed.** We rebuilt version 1 from scratch: `lake build`, Lean 4.24.0, exit 0, 1,186 s. The auditor's `Vacuity.lean` then compiles against it, and `QuarticReview.vacuous : Facts 4 P → P m a → False` depends on `[propext, Quot.sound]`. The Python verifier reproduces the defect independently: with the version-1 definitions, exactly 1 of 9,337 links leaves the quartic monomial model, namely `[1,1]` in zero variables.
- **Root cause.** `ciTypes` used `choose (e+m-1) (m-1)` for `dim R_e`. At `m = 0`, natural subtraction makes this `choose (e-1) 0 = 1`, although `R_e = 0`. That produced types `[2]` and `[3]` in zero variables. `Facts.links` had no guard.
- **Resolution.** These changes are in `lean/LinSinghal/Defs.lean`, `Facts.lean`, `MC.lean`, `V.lean` and `VDefs.lean`, and in §5 of the paper:
  1. Mixed types are generated only for `m ≥ 1`.
  2. `Facts.links` is required only for stripped lists with at least two entries, as `Facts.socle` already was. We adapted the auditor's repair in `chk_of_P` and `bound_of_cert_mc`.
  3. Two other fields are narrowed to their uses. `growth` is required at the single padding length that is used. `VFacts.split` is required for `2 ≤ m ≤ 5`, and `VFacts.mono` only into four variables. This weakens the hypotheses and so strengthens the theorems.
  4. The computable part of rule V moved to `VDefs.lean`, so the finite certificates no longer import the hypothesis packages.

  Either 1 or 2 alone removes the contradiction. The outcome of every finite test is unchanged, because `chk` never takes links in zero variables. The kernel nevertheless checked all certificates again.
- **Non-vacuity.** The hypotheses now hold for genuine members of the class (`Model*.lean`, `Model.lean`):
  - **Models.** For each certified case, Lean checks every field of `Facts`, and of `VFacts` for `(5,2)`, on the Hilbert functions of all monomial algebras with `x_i^d ∈ J`. Each Hilbert function has a kernel-checked order-ideal witness.
  - **Extremal instance.** The quartic model contains `[1,3,6,10,11,10,7,3,1]`, the Hilbert function of `(x⁴, y⁴, z⁴, yz³)`, of length 52 (`facts34`, `extremal34`, `satisfiable`).
  - **Construction.** The models are built from order ideals and do not use the bound.
  - **Consequence.** `main34_extremal` applies `main34` to this instance and gets length at most `H'_2(4,3) = 52`, which is attained.
- **Regression tests.** `lean/LinSinghal/Regression.lean` contains:
  - `ciTypes 0 d [1] = [[]]` for `d = 2, 3, 4`;
  - `allLinks 0 4 [1] = []`;
  - the unchanged mixed types for `m ≥ 1`;
  - `¬ ∀ P, Facts 4 P → ∀ k a, P k a → False` (`not_vacuous34`) and its analogues for the other three packages.

  Against version 2, the auditor's `Vacuity.lean` no longer compiles: the guarded `links` no longer applies without a length proof, and `allLinks 0 4 [1]` is now `[]`.
- **Disclosure.** §5 states that `LS.main34` of version 1 was vacuous, and that a successful build and a short axiom list did not detect this. It also says that the [version-1 receipt](https://isitsolved.com/lean/receipts/5b98075d76b2) covers the version-1 sources only.

### A2. The bound for four quartics was already known (audit §5)

- **Criticism.** For `r = 4` the value 52 follows from Caviglia–De Stefani, [arXiv:2006.14717v2](https://arxiv.org/abs/2006.14717v2), Corollary 2.10, and the general lower bound. The abstract and §1.4 of version 1 claimed it as new.
- **Confirmed.** In the arXiv PDF, Definition 2.3 (an almost complete intersection) and Corollary 2.10 (`e(S/a) ≤ d₁d₂d₃ − c₁c₂c₃` for `D ≤ d₁+d₂+d₃−3`) hold over any field. Theorem 2.7 reduces to infinite fields, and the paper states the example `(4,4,4;4) ↦ c = (1,3,4)` explicitly. The bound is `64 − 12 = 52`.
- **Resolution.**
  - The paper's §1.3 explains the derivation: three general combinations form a regular sequence; the fourth form lies outside their ideal; the result is an almost complete intersection of type `(4,4,4;4)`; and multiplicity equals scheme length.
  - The table no longer marks any entry as new.
  - Every priority claim is withdrawn from the paper, README, CITATION and the journal text.

### A3. Endpoint conventions and the digit description (audit §1)

- **Criticism.**
  - Admitting the empty locus needs stating.
  - `t_{N−m} = d^m` is an added endpoint outside the definition of admissible.
  - Digit terminology needs `d ≥ 2`.
- **Resolution.** §1.1 includes the empty locus. For `r < N` the lower bound is positive; at `r = N` only the empty locus occurs, in agreement with Lin–Singhal, Proposition 4.3. §1.2 assumes `d ≥ 2` and calls `t_{N−m} = d^m` an added endpoint.

### A4. Wording in Lemma 3.1(b) (audit §3)

- **Criticism.** The socle quotient needs positive top degree. For `A = 𝕜` and `z = 1` the quotient is zero.
- **Resolution.** Lemma 3.1(b) requires `s ≥ 1`, and the Lean field `Facts.socle` requires two entries after stripping.

### A5. The list of 25 functions for rule V (audit §3)

- **Criticism.** Rule V needs only the inclusion of `H(4,2)` in the list. The reverse inclusion needs a separate monomial justification.
- **Resolution.** The proof of Theorem 2.6 states that only the inclusion is used and that the reverse follows from the 25 monomial Hilbert functions (§6). The Lean `(4,2)` model contains exactly these 25 functions with order-ideal witnesses.

### A6. The independent computation (audit §4)

- **Criticism.** The audit reproduced all counts: 8,850 candidates, 949 passing, 5 violations, all excluded by shorter links.
- **Resolution.** We reran `verify/verify.py`, which still passes all checks. A separate script checked every number printed in the paper:
  - the 33 quartic values against `t_{N−r}` and `H'`;
  - every entry of the five-exceptions table;
  - `c(26) = 22` and `c(25) = 21`;
  - 979 passing, 17 violating and 4 possible minimal violations without the sectional rule.

  §4.2 now also says explicitly that the five lists are not counterexamples to the conjecture.

### A7. Limits of the audit

The audit did not check:

- priority for `5 ≤ r ≤ 15`;
- the EGH preprints;
- the González candidate, whose PDF returned HTTP 404;
- the realizability of the §7 lists.

Version 2 makes no claim on any of these. The bibliography says that the González preprint could not be retrieved, and §7 says that realizability is undetermined.

## B. The relation to the EGH preprints

### B1. Chi's and Wu–Peng's results would imply all four families

- **Criticism.** [Chi, v0.8, Theorem A(1)](https://doi.org/10.5281/zenodo.25142464) and [Wu–Peng, v2.1.0, Theorem A](https://doi.org/10.5281/zenodo.25395912) claim EGH results that, if valid, imply every bound in the four families.
- **Confirmed.** We checked both statements in the PDFs.
  - Chi's Zenodo record 25142464 has PDF MD5 `df38865d…`. Its Theorem A(1) is EGH for a homogeneous regular sequence of degrees `2 ≤ d₁ ≤ ⋯ ≤ d_r`, `r ≤ n`, over an arbitrary field.
  - Wu–Peng's Theorem A is EGH for `d₁ = ⋯ = d_n = d ≥ 2` over every field.
  - These are the latest versions on Zenodo as of 19 December 2026: Chi v0.8, after v0.7, and Wu–Peng 2.1.0, after 1.0.0 and 2.0.0.
- **Resolution.**
  - §1.3 describes both as claims and makes no assessment of their correctness.
  - The paragraph after Theorem 2.6 gives the implication. After Artinian reduction one uses `m` variables and a regular sequence of `m` forms of degree `d`. Chi's sequence length is `m`, not the number `r` of hypersurfaces. The monomial quotient's standard monomials form a down-set whose size is the length and whose degree-at-most-`d` count is `Σ_d`.
  - `verify/eg_hilbert.py` checks the needed minimum `c(L)` for every size in all four boxes, including algebras with linear forms. This avoids the embedding-dimension condition `h_A(1) = m` of Lin, [arXiv:2608.17771v2](https://arxiv.org/abs/2608.17771v2), Proposition 3.1.
  - Chi's Betti-number assertion A(2) is not needed.
  - Our proof uses neither preprint.

### B2. Priority

- **Resolution.** We found no earlier public argument computing the entire quartic table by a finite calculation in every characteristic. This does not establish priority or historical independence, and version 2 claims neither. We do not use the timing of records, or a citation gap in Chi's note, as evidence. The paper and the public texts no longer contain "previously open", "new values for r = 4 through 15", "first proof", "first computational proof" or "fully verified in Lean".

### B3. The smaller families were covered by known EGH cases

- **Resolution.** We checked the survey of Caviglia–De Stefani–Sbarra, [arXiv:2106.14759v2](https://arxiv.org/abs/2106.14759v2), §4. EGH is known for regular sequences of quadrics in at most five variables (Theorem 4.14; Güntürkün–Hochster) and for degrees `(3,3,3)` (Cooper; Proposition 4.15). So the cases `(4,2)`, `(5,2)` and `(3,3)` also follow from known results, at least over the fields treated there. §1.3 says so.
- **Credits.**
  - Lin, [arXiv:2611.01273v1](https://arxiv.org/abs/2611.01273v1), Theorem 1.5, covers `r ≥ 21` for quartics in every characteristic.
  - The earlier draft's range `r ≥ 16` is labeled as such.

## C. Problems found in our own re-examination

1. **Hypotheses quantified more widely than needed.** `Facts.growth` (every padding length) and `VFacts.split` and `VFacts.mono` (every number of variables) asked for more than the proofs use. We narrowed them (see A1). The finite models could not have satisfied the unrestricted `VFacts.mono`.
2. **The certificates imported the hypothesis packages.** They now depend only on the computable definitions (`VDefs.lean`), which separates the unconditional certificates from the conditional deductions.
3. **The Python verifier had a latent `m = 0` error.** `ci_types` would have called `comb` with a negative argument. It now mirrors the Lean fix explicitly.
4. **Wording about the remaining cases.** The verifier's output called the residual lists of §7 "open". They are now described as limits of the test, with realizability undetermined.
5. **Journal text out of step with the paper.** The draft journal body differed from the manuscript in §1.3. The version-2 body is generated from the final LaTeX source.
6. **Mathematical re-check.** Acting as a hostile referee, we rechecked:
   - Lemmas 3.1–3.7 and the proofs of Propositions 2.2, 2.3 and 2.5;
   - the soundness of the test (Proposition 4.2) and the certificate principle (Theorem 4.3);
   - the polynomial identities of Appendix A, which we expanded with SymPy, including the case totals;
   - the bridge to `H'`.

   We found no further mathematical error.

## D. The review of version 2 (iis:2612.01658)

[This review](https://isitsolved.com/journal/2612.01658/review-of-iis-2612-01655v2-quartic-proof-and-corrected-lean) found no error in Theorems 1.3 and 2.6 or in the corrected conditional Lean argument. It reproduced all 953,356 decisions with its own implementation, rebuilt the Lean project and reproduced the version-1 defect. It made two recommendations, both adopted in version 3.

### D1. Wording of §7

- **Criticism.** "Undetermined" could suggest that the printed residual examples might occur. The review gives short arguments that exclude all four:
  - Lemma 3.6 for every `m ≥ 2`, together with the case `(5,2)`, excludes the two `(6,2)` lists.
  - Two successive links, of types `(3,5,5)` and `(2,5,5)`, take `(1,3,6,6,6,6,5,2,1)` to `(1,3,2,1,2,2)`, which violates Macaulay's bound.
  - A Gorenstein quotient excludes `(1,4,4,4,2,1)`.
- **Confirmed.** We checked each argument by hand. Our own code reproduces the two links and the violation of Macaulay's bound.
- **Resolution.** §7 now says that the counts describe only where the test stops and are not evidence that any list occurs, and it cites the arguments for the printed examples. The verifier's output says "the test stops here".

### D2. Reference [6]

- **Criticism.** The González preprint has been withdrawn.
- **Confirmed.** The Hexagon record of 2612.02807v1 reads "Withdrawn by the submitter", because proof obligations remain unresolved.
- **Resolution.** §1.3 and the bibliography entry now say so.

Version 3 also gives every source on its isitsolved.com page a title.

## Verification levels

| Level | What |
|---|---|
| Machine-checked (Lean kernel, `decide +kernel`, no `native_decide`, axioms `propext`, `Classical.choice`, `Quot.sound`) | the four finite certificates; the bridges to `H'`; the deductions of the bounds from `Facts`/`VFacts` (`main34`, `main33`, `main42`, `main52`); satisfiability of the corrected hypotheses by monomial models with the extremal quartic instance |
| Mathematically verified (paper proofs, checked by us and by the audit) | that the hypotheses hold for the full class (Section 3, Appendix A); the Artinian reduction (Proposition 2.2); the lower bound (Proposition 2.5) |
| Computationally tested (Python, independent of Lean) | the certificates, counts and bridges; soundness on all monomial ideals; attainment on 80 grid configurations over finite fields; the hypotheses on the monomial models, and the version-1 defect; the EGH comparison enumeration |
| Not established | priority; the correctness of the EGH preprints; realizability of the residual lists of §7 |

## Clean verification of version 2

All checks were run on 19 December 2026 on a 4-core Linux machine with Lean 4.24.0 (elan), TeX Live (Ubuntu 24.04) and Python 3.13.

| Check | Command | Result |
|---|---|---|
| Lean, from scratch | `git archive` of `lean/` at the release commit, unpacked into an empty folder, then `lake build` | 102 jobs, exit 0, 1,267 s (about 21 minutes) on 4 cores, no warnings; log in `lean/lean-build-log.txt` |
| Axioms | `LinSinghal/Audit.lean`, printed during the build | every listed declaration depends only on `propext`, `Classical.choice` and `Quot.sound`, or on none; no `sorryAx` |
| Shortcuts | search of `lean/` for `sorry`, `native_decide`, `admit` and `axiom` | none in the code |
| Regression: the audit's derivation against version 1 | the auditor's `Vacuity.lean`, run with `lake env lean` against a fresh build of version 1 (1,186 s, exit 0) | compiles: `vacuous` depends on `[propext, Quot.sound]` (the defect reproduced) |
| Regression: the same file against version 2 | `lake env lean Vacuity.lean` | fails: `ciTypes 0 4 [1] = [[],[2],[3]]` and `allLinks 0 4 [1] = [[1,0],[1,1,0]]` are false, and `F.links` now needs the length guard |
| Python verifier | `python3 verify/verify.py` | all checks passed; output identical to `verify/verify_output.txt` |
| EGH comparison | `python3 verify/eg_hilbert.py`, `python3 verify/chi_checks.py` | outputs identical to the recorded logs |
| Lean models | `python3 verify/gen_lean_models.py` | reproduces all 41 model files byte for byte |
| The audit's own scripts | `quartic_audit.py` and `check_monomial_models.py` from the audit bundle | outputs identical to the auditor's logs: 8,850/949/5/0 for `(3,4)`; model sizes `[1,4,27,807]` with 9,322 guarded links |
| Paper | `pdflatex`, three passes, in a fresh clone | 16 pages, no undefined references, no warnings |
| Numbers in the paper | independent recomputation of every printed count and table | all agree |
| Independent build | Lean receipt [`ebf038fe76ae`](https://isitsolved.com/lean/receipts/ebf038fe76ae) on isitsolved.com, built from the release's `lean/` zip | ACCEPTED: built from source in 1,016 s; the 15 listed theorems use no `sorry`, no `native_decide` and no axioms beyond the standard three |
