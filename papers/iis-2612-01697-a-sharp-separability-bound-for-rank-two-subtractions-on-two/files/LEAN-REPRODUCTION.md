# Lean companion to the zeta_7 note

Human attribution: SuEgg1207. Prepared with OpenAI Codex assistance.

`Zeta7.lean` is the submitted Lean companion. It uses the local-filter
argument through an equivalent witness-based reconstruction. The endpoints of
the analytic statement and its normalized Lean formulation agree on the
physical interval 0 <= alpha <= 1. Above 1 the unnormalized matrix is not
positive semidefinite, so that part of the analytic statement is elementary.

The source does not stand alone. It imports `OQP15.OrbitFailure` and
`OQP15.RankTwoPencil` from Romain Kocupyr's [OQP15 library](https://github.com/RoaminS/oqp15-separability-spectrum-lean4)
(Apache-2.0), whose dependencies include Lean 4.36.0 and mathlib.
For reproduction, use the pinned OQP15 revision
`4cb7e4f1951ff70402e5f04461e643a89a2e73bc`, put `Zeta7.lean` in the root
of the checkout, and run `lake build` followed by
`lake env lean Zeta7.lean`. The source prints the axiom lists.

Main declarations: `ZetaSeven.zeta7_interval`, `ZetaSeven.zeta7_endpoint`,
and `ZetaSeven.zeta7_sharp`. The submitted source is byte-identical to the
source listed in the project's local Lean-kernel replay audit. This posting
does not claim that Is it solved? has run its own Lean check or that the
manuscript has been peer reviewed. No priority claim is made.
