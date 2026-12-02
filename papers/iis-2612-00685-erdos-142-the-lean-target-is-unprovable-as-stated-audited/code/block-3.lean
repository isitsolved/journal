def Set.IsAPOfLengthWith (s : Set A) (l : ENat) (a d : A) : Prop :=
  ENat.card s = l /\ s = {a + n . d | (n : Nat) (_ : n < l)}
def Set.IsAPOfLengthFree (s : Set A) (l : ENat) : Prop :=
  forall t <= s, t.IsAPOfLength l -> l <= 1
noncomputable def Set.IsAPOfLengthFree.maxCard (k : Nat) (N : Nat) : Nat :=
  sSup {Finset.card S | (S) (_ : S <= Finset.Icc 1 N) (_ : (S : Set Nat).IsAPOfLengthFree k)}
