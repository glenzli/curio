# Lectures on Condensed Mathematics, Volume II: Solid, Analytic, and Liquid Structures

By Glen Li and GPT 6.2 Sol

This volume studies how to extend Dirac combinations to measure objects and how the extension condition determines tensor products, base change, and pushforward. Integer-valued measures give solid modules. Specifying measures on a condensed base ring gives analytic modules. Controlled measures with real coefficients give liquid vector spaces. Each chapter states the hypotheses of an external input at its first use. The book develops the formal consequences and works through the examples. [Register of external inputs](D_precise_input_theorem_register.md)

## Prerequisites

The shared prerequisites are condensed abelian groups, local lifting over extremally disconnected test spaces, projective resolutions and derived tensor products, and the Dirac maps for free solid objects. The following sections of Volume I supply this background.

- See [Chapter 4](../volume-1/04_condensed_abelian_groups.md) and [Chapter 7](../volume-1/07_free_objects_and_projectives.md) for local surjectivity and projective generators.
- See [Chapter 11](../volume-1/11_derived_tensor_and_tor.md) for projective resolutions and computations of Tor, and [Chapter 12](../volume-1/12_solid_abelian_groups.md) for the Dirac criterion.
- The notation for cofibres, mapping spectra, and stable localization is introduced in Chapter 1 of this volume and in [Appendix C](C_bousfield_localization_formalism.md). For monoidal localization, read [Appendix E](E_localization_technical_lemmas.md) alongside Chapter 4.

## Reading Paths

| Course path | Main chapters | Prerequisites and companion appendices |
| --- | --- | --- |
| Functional analysis and complex geometry | Prologue → Chapter 1, §§1.1–1.4 → Chapters 3–5 → Chapter 7, §§7.4–7.5 → Chapter 8 | The prerequisites are Banach completeness, quotients of Fréchet spaces by closed subspaces, and the open mapping theorem. Read [Appendix P](P_liquid_frechet_complexes_and_closed_range.md) and do 5.4 and P.1 alongside Chapter 5. For duality, read [Appendix F](F_adjoint_functor_and_projection_formula.md) and do F.3. The computations on complex manifolds continue in [Volume III](../volume-3/README.md). |
| Solid mathematics and non-Archimedean geometry | Prologue → Chapters 1–4 → Chapters 6–7 | Be familiar with localization of rings and integral closure. Chapter 6 defines valuations. Read [Appendix E](E_localization_technical_lemmas.md) and do E.3 and E.4 with Chapter 4. Read [Appendix G](G_cech_descent_and_totalization.md) and [Appendix Y](Y_rational_descent_proof_modules.md) and do 6.4 and Y.3 with Chapter 6. |

On a first pass, use the exercises at the end of each chapter to check your understanding. For answers to the introductory appendix exercises, see the [solutions](SOLUTIONS.md#exercises-from-the-foundational-appendices). The proof modules and optional exercises for deeper inputs can be read after the corresponding chapters.

## Main Chapters

- [Prologue](00_preface_and_scope.md)
- [Chapter 1. The solid derived category](01_solid_derived_categories.md)
- [Chapter 2. Solid rings and modules](02_solid_rings_and_modules.md)
- [Chapter 3. The axioms of an analytic ring](03_analytic_rings_formal_conditions.md)
- [Chapter 4. Analyticization and Bousfield localization](04_analyticization_and_bousfield_localization.md)
- [Chapter 5. Liquid vector spaces and exact sequences of Fréchet spaces](05_liquid_vector_spaces.md)
- [Chapter 6. Discrete Huber pairs and rational descent](06_discrete_huber_pairs_and_analytic_rings.md)
- [Chapter 7. Compactly supported pushforward, the projection formula, and coherent duality](07_coherent_duality_and_f_shriek.md)
- [Chapter 8. Categorical language for complex geometry](08_complex_geometry_language.md)

## Guide to the Appendices

- **External theorems and examples.** [A. Proof roadmap](A_input_theorems_and_proof_roadmap.md),
  [B. Worked examples and type checks](B_worked_examples_and_type_checks.md),
  [D. Register of input theorems](D_precise_input_theorem_register.md), and
  [AA. Guide to core theorems](AA_scholze_clausen_scholze_core_theorem_atlas.md).
- **Categorical tools.** [C. Localization](C_bousfield_localization_formalism.md),
  [E. Localization lemmas](E_localization_technical_lemmas.md),
  [F. Adjunctions and the projection formula](F_adjoint_functor_and_projection_formula.md),
  [G. The Čech nerve](G_cech_descent_and_totalization.md),
  [H. Compact generation](H_compact_generation_and_generator_tests.md),
  [K. Monoidal localization](K_monoidal_bousfield_localization_details.md),
  [L. Internal Hom](L_closed_monoidal_localization_and_internal_hom.md), and
  [O. Presentable stable localizations](O_presentable_localization_and_exactness.md).
- **Solid.** [M. Generating the kernel and the reflection](M_solid_localization_generation_and_completion.md),
  [Q. The main structure theorems](Q_solid_main_theorem_package.md),
  [V. Existence of the solid reflection](V_solidification_reflection_proof.md), and
  [W. The tensor-ideal property](W_solid_tensor_ideal_proof_modules.md).
- **Analytic.** [I. Axioms and counterexamples](I_analytic_ring_axioms_and_failure_modes.md),
  [N. Analytic descent and rational localization](N_analytic_descent_and_rational_localization_obligations.md),
  [R. The main structure theorems](R_analytic_main_theorem_package.md),
  [X. Analytic localization](X_analytic_localization_proof_modules.md), and
  [Y. Proof of rational descent](Y_rational_descent_proof_modules.md).
- **Liquid.** [J. Banach and Fréchet objects](J_liquid_banach_frechet_boundaries.md),
  [P. Closed range and cohomology comparison](P_liquid_frechet_complexes_and_closed_range.md),
  [S. The main structure theorems](S_liquid_main_theorem_package.md), and
  [Z. Condensation and exactness for classical spaces](Z_liquid_realization_proof_modules.md).
- **Dependencies across volumes.** [T. Where the main theorems are used](T_mainline_closure_theorem.md).

## Resources

Use the original problem numbers to find the [solutions to the chapter exercises](SOLUTIONS.md#main-chapter-exercises).

[Sources](SOURCES.md) · [Notation](NOTATION.md)
