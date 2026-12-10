# Volume I — Foundations of Condensed Mathematics

By Glen Li and GPT 6.2 Sol

This volume starts with a convergent sequence, develops condensed sets and condensed abelian groups, and uses extremally disconnected test spaces to construct projective resolutions. The preface and Chapters 1–6 use compact spaces, the Hausdorff property, quotient topologies, contravariant functors, and finite limits. Chapters 7–11 require familiarity with free abelian groups, kernels and cokernels, chain complexes, and ordinary tensor products. Chapters 12–15 use basic derived categories and adjunctions. When introduced, these tools are accompanied by references to their use and proof dependencies.

## Reading the main chapters

Start in the preface with $n\mapsto1/n$ to see what continuous parameters record. In Chapter 1 compute a finite cover and test whether sections on a covering object agree on its fibers. In Chapter 3 use the explicit sheaf test to combine a finite covering family into one surjection. In Chapter 4 return to the convergent sequence to check local lifting for $\mathbb R_{\rm disc}\to\mathbb R$. [Convergent sequences](00_preface_and_plan.md#01-recording-convergence-with-a-compact-parameter-space) · [Self-overlaps](01_sites_and_sheaves.md#self-overlaps-for-noninjective-cover-maps) · [Explicit sheaf condition](03_condensed_sets.md#combining-a-covering-family-into-one-surjection) · [Local lifting](04_condensed_abelian_groups.md#45-the-local-criterion-for-epimorphisms)

Next see in Chapter 6 why the even–odd cover has no continuous section. In Chapter 7 use the difference of its two limit points to glue local sections into a linear section, then compute the kernel in Exercise 7.5. Finally, return to exactness of evaluation on extremally disconnected spaces and see how it promotes a specific lift to the general property of projective objects. [Even–odd cover](06_extremally_disconnected_spaces.md) · [Linear section](07_free_objects_and_projectives.md#a-linear-section-of-the-evenodd-cover)

For teaching, the main chapters can be arranged in three units.

1. **Sheaves and test sites (preface through Chapter 6).** Use Exercise 1.5 to examine the empty cover and Exercise 5.2 to
   reconstruct a value on a test space. To explain the relation between covers and extremally disconnected objects, read the comparison proof of Appendix B alongside the Gleason lifting proof of Appendix O.
2. **Projective resolutions and derived operations (Chapters 7–11).** Calculate the free group on the even–odd cover, and then use
   the real extension in Chapter 8 to see the limits of evaluation on a point. The two-point tensor example in Chapter 9 motivates the sheafified tensor. Chapter 11 computes the Tor connecting map modulo $2$. For a first encounter with comparison of resolutions or the horseshoe lemma, read Appendix I alongside these chapters. Appendix E.4 proves the right adjoint of tensoring. [Comparison and the horseshoe lemma](I_horseshoe_and_derived_functor_formalism.md) · [Internal Hom](E_sheaf_modules_and_internal_hom.md#e4-internal-hom)
3. **Integer-valued measures and analytic structures (Chapters 12–15).** Start from compatible weights on finite quotients to get solidification,
   use the infinite identity matrix to distinguish ordinary and solid tensors, then calculate a rational open and the boundary term in $f_!$. The structural theorems in Chapters 14 and 15 supply inputs to the following volumes.

## Contents

1. [Preface — Why Condensed Mathematics?](00_preface_and_plan.md)
2. [Chapter 1 — Sites, Covers, and the Sheaf Condition](01_sites_and_sheaves.md)
3. [Chapter 2 — Compact Hausdorff and Profinite Spaces](02_compact_hausdorff_and_profinite.md)
4. [Chapter 3 — Condensed Sets](03_condensed_sets.md)
5. [Chapter 4 — Condensed Abelian Groups](04_condensed_abelian_groups.md)
6. [Chapter 5 — Comparing Test Sites](05_comparison_of_test_sites.md)
7. [Chapter 6 — Extremally Disconnected Spaces](06_extremally_disconnected_spaces.md)
8. [Chapter 7 — Free Objects and Projective Generators](07_free_objects_and_projectives.md)
9. [Chapter 8 — Detecting Exactness and the First Ext Group](08_exactness_and_first_ext.md)
10. [Chapter 9 — Tensor Products and Condensed Rings](09_tensor_products_and_condensed_rings.md)
11. [Chapter 10 — Condensed Modules](10_condensed_modules.md)
12. [Chapter 11 — Derived Tensor Products and Tor](11_derived_tensor_and_tor.md)
13. [Chapter 12 — Solid Abelian Groups](12_solid_abelian_groups.md)
14. [Chapter 13 — Solid Tensor Products](13_solid_tensor_products.md)
15. [Chapter 14 — Analytic Rings](14_analytic_rings.md)
16. [Chapter 15 — An Outline of Globalization and Coherent Duality](15_globalization_and_duality.md)

## Proof appendices by topic

On a first reading, follow the links in the main chapters to individual proofs. Each group of appendices can also be read independently to check a definition or calculation.

- Sites, size, and sheafification. [A. Set-theoretic universes](A_universes_and_size.md), [B. Site comparison](B_site_comparison_theorem.md), [C. Abelian-group-valued sheaves](C_sheaves_of_abelian_groups.md), [H. Exact sheafification and derived tools](H_exact_sheafification_and_derived_tools.md).
- Stone duality, extremal disconnectedness, and counterexamples. [D. Stone duality and Gleason covers](D_stone_gleason.md), [J. Constructing Gleason covers](J_regular_open_and_gleason_cover_details.md), [K. Detection on extremally disconnected covers](K_ed_cover_detection_and_effective_epimorphisms.md), [L. Boundary examples](L_boundary_examples_and_counterexamples.md), [N. Full proof of Stone duality](N_stone_duality_full_proof.md), [O. Proofs for Gleason projectivity](O_gleason_projectivity_modules.md).
- Modules, tensors, and derived computations. [E. Sheaves of modules and internal Hom](E_sheaf_modules_and_internal_hom.md), [G. Basic Ext and Tor](G_basic_ext_and_tor_calculations.md), [I. The horseshoe lemma and derived functors](I_horseshoe_and_derived_functor_formalism.md), [M. Worked Ext and Tor examples](M_worked_ext_tor_examples.md).
- Integer-valued measures and Nöbeling's theorem. [F. Solid calculations](F_nobeling_and_solid_calculations.md), [P. Proofs related to Nöbeling's theorem](P_nobeling_proof_modules.md).

## Scope of the proofs

This volume proves site comparison, condensation of topological spaces, Gleason projectivity, exactness of sheafification, compact projective generation, and basic homological calculations. It uses Nöbeling's theorem for general profinite spaces, existence of unbounded replacements, and the central solid and analytic structure theorems as external inputs. Volume II applies these structures to analytic localization and liquid vector spaces. [Proof of Gleason projectivity](O_gleason_projectivity_modules.md#o4-lifting-for-compact-hausdorff-spaces)

Solutions to the chapters and to the commonly used proof appendices are arranged by exercise number. [Chapter solutions](SOLUTIONS.md#chapter-exercises) · [Appendix solutions](SOLUTIONS.md#appendix-exercises)

For notation and references, see [Notation](NOTATION.md) and [Sources](SOURCES.md). Continue to the [contents of the book](../README.md) or to [Volume II](../volume-2/README.md).
