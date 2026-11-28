package oaiLP where
  version := v!"0.1.0"
  leanOptions := #[⟨`autoImplicit, false⟩]

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "d13f23b723b8a846827a245b89c10fc7d3f11612"

require HexLLLMathlib from git
  "https://github.com/leanprover/hex-lll-theory.git" @ "761108380d7bdae23181785d52703b4883388da1"

-- src/OAI holds the modules of the claimant that the two solution modules import.
@[default_target]
lean_lib OAI where
  roots := #[`OAI.Optimization.LinearProgramming.Optimization, `OAI.Optimization.LinearProgramming.Feasibility]
  globs := #[.submodules `OAI]
  srcDir := "src"

-- The challenge file of the claimant, without a change. It has "sorry".
lean_lib ComparatorChallenges where
  roots := #[`ComparatorChallenges.LinearProgramming]
  globs := #[.submodules `ComparatorChallenges]
  srcDir := "src"
