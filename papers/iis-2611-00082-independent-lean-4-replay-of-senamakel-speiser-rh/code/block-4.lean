import Main      -- leanprover-community/riemann-hypothesis: `riemannHypothesis`
import Speiser

theorem speiser_above : Speiser.SpeiserAbove 7 :=
  Speiser.speiserAbove_of_RH riemannHypothesis

theorem speiser_of_below (hB : Speiser.SpeiserBelow 7) : Speiser.SpeiserStatement :=
  Speiser.speiser_of_RH_of_below riemannHypothesis hB

theorem speiser_below : Speiser.SpeiserBelow (5 / 2) :=
  Speiser.speiserBelow_of_RH riemannHypothesis

theorem speiser_of_band (hM : Speiser.SpeiserBand (5 / 2) 7) : Speiser.SpeiserStatement :=
  Speiser.speiser_of_RH_of_band riemannHypothesis hM

theorem speiser : Speiser.SpeiserStatement :=
  Speiser.speiser_of_RH riemannHypothesis
