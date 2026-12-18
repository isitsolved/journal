import AllRanks
import Conclusions
set_option autoImplicit false
set_option maxHeartbeats 96000000
set_option maxRecDepth 16384
namespace LocalRank
-- Evaluate each existing 12-batch section separately. The append lemma
-- shifts both tests by the exact length of the left operand.
def BothChecks (i : Nat) (l : List Matrix) : Prop :=
  verifyUnits i l = true ∧ testCarry i l = true

theorem joinChecks (i : Nat) (x y : List Matrix)
    (h : BothChecks i x) (g : BothChecks (i+x.length) y) :
    BothChecks i (x++y) := by
  induction x generalizing i with
  | nil => simpa using g
  | cons a r ih =>
    have h' := h
    simp only [BothChecks, verifyUnits, testCarry, Bool.and_eq_true] at h'
    have htail := ih (i+1) ⟨h'.1.2,h'.2.2⟩
      (by rw [show i+1+r.length=i+(a::r).length by simp [Nat.add_comm 1,Nat.add_assoc]]; exact g)
    simp only [BothChecks, List.cons_append, verifyUnits, testCarry, Bool.and_eq_true]
    exact ⟨⟨h'.1.1,htail.1⟩,⟨h'.2.1,htail.2⟩⟩

theorem sectionCheck0 : BothChecks 0 section0 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck48 : BothChecks 48 section48 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck96 : BothChecks 96 section96 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck144 : BothChecks 144 section144 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck192 : BothChecks 192 section192 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck240 : BothChecks 240 section240 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck288 : BothChecks 288 section288 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck336 : BothChecks 336 section336 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck384 : BothChecks 384 section384 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck432 : BothChecks 432 section432 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck480 : BothChecks 480 section480 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem sectionCheck528 : BothChecks 528 section528 :=
  ⟨by decide +kernel, by decide +kernel⟩
theorem checks : BothChecks 0 tables :=
  joinChecks 0 section0 _ sectionCheck0 (joinChecks 48 section48 _ sectionCheck48 (joinChecks 96 section96 _ sectionCheck96 (joinChecks 144 section144 _ sectionCheck144 (joinChecks 192 section192 _ sectionCheck192 (joinChecks 240 section240 _ sectionCheck240 (joinChecks 288 section288 _ sectionCheck288 (joinChecks 336 section336 _ sectionCheck336 (joinChecks 384 section384 _ sectionCheck384 (joinChecks 432 section432 _ sectionCheck432 (joinChecks 480 section480 _ sectionCheck480 (sectionCheck528)))))))))))
theorem check_units : verifyUnits 0 tables = true := checks.1
theorem check_carry : testCarry 0 tables = true := checks.2
theorem all_reduced : restrictedSeries 0 tables :=
  restrict_all _ _ all_ranks check_units
theorem all_models (k : Fin 144) (j : Fin 4) :
    Conclusion (4*k.val+j.val) (tables[4*k.val+j.val]'(by have n := count; omega)) :=
  by_model tables count all_ranks check_units check_carry k j
#print axioms check_units
#print axioms check_carry
#print axioms all_reduced
#print axioms all_models
end LocalRank
