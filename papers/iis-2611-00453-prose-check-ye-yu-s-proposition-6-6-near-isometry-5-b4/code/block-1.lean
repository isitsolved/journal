noncomputable def poincareScale : ℝ :=                                          -- line 143
  √(MeasureTheory.volume.real D.filling.stdPrincipalLevel.carrier * D.filling.unipotentCovolume)⁻¹
-- scaledPoincare (line 153): "The Poincaré map times D.poincareScale"
-- goodPoincare s := D.goodProjTranslate s ∘ₗ D.poincare (line 120): "#Ḡ · e₀ s P", P unscaled

theorem isNearIsometry_e₀_comp_scaledPoincare :                                 -- line 257
    IsNearIsometry ((D.principalRep (D.spaceY 0)).asAlgebraHom D.e₀ ∘ₗ D.scaledPoincare)
      (5 * (D.b ^ 4)⁻¹)

lemma targetDim_mul_sum_hilbertSchmidtNorm_sq_le [Fintype D.chosenGL] :          -- line 288
    D.targetDim * ∑ s : D.chosenGL,
        hilbertSchmidtNorm (D.scaledPoincare.adjoint ∘ₗ D.principalRep (D.spaceY 0) s ∘ₗ
          D.scaledPoincare) ^ 2 ≤
      card D.chosenGL * ((1 + 9 / D.b ^ 4) * D.filling.sourceDim ^ 2)

theorem isSpread_goodPoincare : IsSpread D.goodPoincare (3 / 2 * (8 * D.b ^ 2)⁻¹)  -- line 339
