# Lectures on Condensed Mathematics: Volume III

By Glen Li and GPT 6.2 Sol

This volume, **Complex Geometry and Coherent Duality**, studies coherent sheaves, derived global sections, and duality on complex analytic spaces. It states the external theorems it uses.

## Reading Order

The prologue computes on the projective line using polynomials, Laurent series, kernels, and cokernels. It gives the transition function for the line bundle first. One can look up affine acyclicity when needed. For Chapters 1–7, familiarity with stalks, exact sequences, complexes, and derived functors is helpful. Results in several complex variables and elliptic theory are used in the precise forms stated along the way.
[The algebraic Čech computation on the projective line](H_p1_line_bundle_cech_calculation.md) ·
[Classical inputs](F_classical_complex_geometry_prerequisites.md)

In §3.6, refer back to two results in Volume II, Chapter 5. Corollary 5.6 gives a liquid object for each Fréchet space, and Corollary 5.11 gives continuous parameter lifting along surjections. The projective-line calculation in Chapter 4 identifies such a surjection using two integrals. To follow the Clausen–Scholze analytic model, also consult complete modules, analytic base change, and adjunctions in Volume II. Chapter 8 uses the tensor–internal Hom adjunction.
[Condensed objects](../volume-1/03_condensed_sets.md) ·
[Continuous parameter lifting for Fréchet spaces](../volume-2/05_liquid_vector_spaces.md) ·
[Reading order for Volume II](../volume-2/README.md)

1. [Prologue: From Function Spaces to Theorems in Complex Geometry](00_preface_and_goals.md)
2. [Chapter 1: The Condensed Language of Complex Analytic Spaces](01_complex_analytic_spaces_condensed_language.md)
3. [Chapter 2: Coherent Sheaves, Perfect Complexes, and a Point-Supported Example](02_coherent_sheaves_and_derived_categories.md)
4. [Chapter 3: The Dolbeault Resolution and Liquid Complexes](03_dolbeault_complexes_and_liquid_modules.md)
5. [Chapter 4: Finiteness of Coherent Cohomology](04_finiteness_of_coherent_cohomology.md)
6. [Chapter 5: Serre Duality](05_serre_duality.md)
7. [Chapter 6: GAGA](06_gaga.md)
8. [Chapter 7: Grothendieck–Hirzebruch–Riemann–Roch](07_hirzebruch_riemann_roch.md)
9. [Chapter 8: Pushforward with Compact Support, Base Change, and Duality](08_six_functors_and_outlook.md)

## A Running Calculation: $\mathbb P^1$ and $\mathcal O(-3)$

1. Compute algebraic cohomology in the prologue, then see in Chapter 4 why the same two Laurent coefficients survive in the infinite series of holomorphic functions.
   [Prologue](00_preface_and_goals.md) ·
   [Analytic calculation](04_finiteness_of_coherent_cohomology.md#45-worked-example-mathcal-od-on-mathbb-p1)
2. In Chapter 4, convert the Laurent representatives to smooth forms. Two continuous integrals give closed range, then yield the two cohomology coordinates of any family of forms with a profinite parameter.
   [From Laurent representatives to condensed cohomology](04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology)
3. Fix the order $([z^{-2}],[z^{-1}])$. Chapter 5 uses the basis $(1,z)$ of sections to read out the two residues, and Chapter 6 traces both representatives through analytification.
   [Integration and residues](05_serre_duality.md#normalizing-integration-and-residues) ·
   [Čech comparison](06_gaga.md#65-čech-analytification-on-mathbb-p1)
4. In Chapter 7 recover $\chi=-2$ as the top-degree integral of $\operatorname{ch}(\mathcal O(-3))\operatorname{td}(T_{\mathbb P^1})$.
   [Characteristic class computation](07_hirzebruch_riemann_roch.md#75-worked-example-two-ways-to-obtain-d1-on-mathbb-p1)

Calculations for other degrees and higher dimensions are in [Appendix H](H_p1_line_bundle_cech_calculation.md), [Appendix T](T_projective_space_serre_duality.md), and [Appendix U](U_hrr_for_projective_space_line_bundles.md).

## Appendices by Topic

### Theorem Sources and Dependencies

- [Appendix A: Proof Roadmap for the Complex Geometry Theorems](A_proof_roadmap_for_complex_geometry.md)
- [Appendix B: A Dictionary Between Classical and Condensed Geometry](B_classical_to_condensed_dictionary.md)
- [Appendix F: Classical Input Theorems in Complex Geometry](F_classical_complex_geometry_prerequisites.md)
- [Appendix G: Dependencies of the Main Complex Geometry Theorems](G_dependency_chain_for_complex_geometry.md)
- [Appendix AQ: How the Main Theorems of Complex Geometry Fit Together](AQ_main_theorem_package_and_condensed_closure.md)
- [Appendix AR: An Atlas of the Clausen–Scholze Theorems in Complex Geometry](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

### Projective Space and Duality Calculations

- [Appendix D: Computations with Dolbeault Cohomology and Serre Duality](D_dolbeault_and_serre_calculations.md)
- [Appendix E: GAGA and Riemann–Roch Examples](E_gaga_and_riemann_roch_examples.md)
- [Appendix H: Čech Cohomology of Line Bundles on $\mathbb P^1$](H_p1_line_bundle_cech_calculation.md)
- [Appendix S: Monomial Computations for Line Bundles on Projective Space](S_projective_space_cohomology_bott_basic.md)
- [Appendix T: Serre Duality for Line Bundles on Projective Space](T_projective_space_serre_duality.md)
- [Appendix U: Hirzebruch–Riemann–Roch for Line Bundles on Projective Space](U_hrr_for_projective_space_line_bundles.md)

### Stein Spaces, Local Analysis, and Sheaf Cohomology

- [Appendix C: Stein Spaces, Čech Cohomology, and Coherent Resolutions](C_stein_cech_and_coherent_resolutions.md)
- [Appendix I: Čech Hypercohomology and Spectral Sequences](I_cech_hypercohomology_and_spectral_sequences.md)
- [Appendix N: Fine Sheaves and the Dolbeault Resolution](N_fine_sheaves_and_dolbeault_resolution_details.md)
- [Appendix R: Local Exactness of the Dolbeault Complex](R_dolbeault_local_poincare_details.md)
- [Appendix V: Stein Spaces, Cartan's Theorems, and Coherent Sheaves](V_stein_cartan_and_coherent_sheaf_tools.md)
- [Appendix W: Regular Local Rings and Finite Resolutions of Coherent Sheaves](W_regular_local_rings_and_coherent_resolutions.md)
- [Appendix AB: Ingredients of the Proofs of Cartan's Theorems A and B](AB_cartan_theorems_proof_modules.md)
- [Appendix AF: Weierstrass Division and the Local Algebra of Oka Coherence](AF_weierstrass_oka_coherence_local_algebra.md)
- [Appendix AG: Runge Approximation, Cousin Problems, and Cartan's Theorem B](AG_runge_cousin_and_cartan_b_mechanism.md)
- [Appendix AH: Hörmander's $L^2$ Method and Stein Vanishing](AH_hormander_l2_and_stein_vanishing.md)
- [Appendix AL: Estimates for Weierstrass Division](AL_weierstrass_division_estimates.md)
- [Appendix AM: Hörmander's Basic Estimate and the Closed-Range Argument](AM_hormander_basic_estimate_and_closed_range.md)

### Coherent Finiteness, Duality, and the Six Operations

- [Appendix J: The Formal Argument for Serre Duality](J_serre_duality_formalism.md)
- [Appendix L: The Fredholm–Hodge Argument for Finiteness](L_fredholm_hodge_finiteness.md)
- [Appendix M: Finite Resolutions, Spectral Sequences, and Finiteness](M_finite_resolutions_and_spectral_sequence_finiteness.md)
- [Appendix O: From Vector Bundle Duality to the Ext Form for Coherent Sheaves](O_vector_bundle_to_coherent_serre_formal_reduction.md)
- [Appendix X: Passing Finiteness from Vector Bundles to Coherent Cohomology](X_finiteness_from_vector_bundle_cases.md)
- [Appendix Z: Elliptic Complexes and the Hodge Theorem](Z_elliptic_complexes_and_hodge_theorem.md)
- [Appendix AA: Serre Duality for Vector Bundles from Hodge Theory](AA_vector_bundle_serre_duality_from_hodge.md)
- [Appendix AC: Grauert's Direct Image Theorem and Finiteness](AC_grauert_direct_image_and_finiteness.md)
- [Appendix AD: Dualizing Complexes and General Serre Duality](AD_dualizing_complex_and_general_serre_duality.md)
- [Appendix AJ: Constructing the Functors in Grothendieck Duality](AJ_grothendieck_duality_construction_obligations.md)
- [Appendix AN: Banach Complexes in the Proof of Grauert's Theorem](AN_grauert_banach_complex_and_direct_images.md)

### GAGA and Riemann–Roch

- [Appendix K: Formal Consequences of GAGA and Riemann–Roch](K_gaga_and_riemann_roch_formal_consequences.md)
- [Appendix P: Characteristic Classes, the Chern Character, and Riemann–Roch](P_characteristic_classes_and_riemann_roch_algebra.md)
- [Appendix Q: Properness, Counterexamples, and Derived Comparison in GAGA](Q_gaga_properness_and_derived_comparison_details.md)
- [Appendix Y: The Proof of Projective GAGA](Y_projective_gaga_proof_architecture.md)
- [Appendix AE: The General Form of Grothendieck–Riemann–Roch](AE_grothendieck_riemann_roch_general_formalism.md)
- [Appendix AI: Graded Modules in Projective GAGA](AI_projective_gaga_graded_module_details.md)
- [Appendix AK: Deformation to the Normal Cone in the Proof of GRR](AK_deformation_to_normal_cone_and_grr_modules.md)
- [Appendix AO: Formal Functions, Formal GAGA, and Algebraization](AO_formal_functions_and_gaga_algebraization.md)
- [Appendix AP: Localization and Compatibility of Pushforward in GRR](AP_grr_localization_and_pushforward_compatibility.md)

## Resources

[Sources](SOURCES.md) · [Notation](NOTATION.md) · [Solutions for this volume](SOLUTIONS.md)

See [Volume IV](../volume-4/README.md) for formalization, further computations, and examples that test hypotheses.
