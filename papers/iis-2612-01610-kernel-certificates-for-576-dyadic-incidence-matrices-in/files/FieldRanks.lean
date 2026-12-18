import Complete
import Annihilator
namespace LocalRank
open Coordinates
set_option autoImplicit false
set_option maxHeartbeats 9600000
set_option maxRecDepth 8192

def SpanSize (L : Vector73 → Prop) (r : Nat) :=
  ∃ l : List Vector73, l.Nodup ∧ (∀ v, v ∈ l ↔ L v) ∧ l.length = 16384^r

def Statement (i : Nat) (m : Matrix) (r : Nat) :=
  m.length = 73 ∧ (∀ a ∈ m, tight a) ∧ Carries m i ∧
  SpanSize (KSpan m) r ∧
  SpanSize (fun v => KSpan m v ∧ coordSum (units i) v = nilC) (r-1)

theorem interpret {i : Nat} {m : Matrix} (h : Conclusion i m) :
    Statement i m (expected i) :=
  ⟨h.1.1,h.1.2.1,h.2.2,rankCardinality h.1,reducedCardinality h.1 h.2.1⟩

theorem all_field_ranks (k : Fin 144) (j : Fin 4) :
    Statement (4*k.val+j.val) (tables[4*k.val+j.val]'(by have n := count; omega))
      (if k.val < 16 ∨ j.val % 2 = 1 then 22 else 21) := by
  rw [← by_profile]
  exact interpret (all_models k j)

#print axioms all_field_ranks
end LocalRank
