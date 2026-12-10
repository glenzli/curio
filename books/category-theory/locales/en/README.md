# Category Theory: From Ordinary Categories to $\infty$-Categories

Authors: Glen Li and GPT 6.2 Sol

Starting with sets, posets, and presheaves, this book develops the Yoneda lemma, limits, adjunctions, and Kan extensions. It then uses quasi-categories to construct their higher-categorical counterparts. With these two strands in hand, readers can pursue questions in stable homotopy, geometry, algebra, or logic.

## How to Use This Book

The ordinary category theory strand starts with sets, functions, and posets. After limits and adjunctions, you can proceed to quasi-categories. Read the material on model categories and comparison theorems when you need to change models.

| Unit | Suggested order | Practice after reading |
|---|---|---|
| Universal Properties in Ordinary Categories | Chapters 1–4 | Construct finite limits from products and equalizers. Then use a two-element set to write down the unit and counit of an adjunction. [Comprehensive Problem 1](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-1) · [Comprehensive Problem 2](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-2) |
| Representability, Extensions, and Monads | Chapters 5–7 | Recover a presheaf from its category of elements, compute its endomorphisms, and then use comma categories to compute a pointwise extension. [Comprehensive Problem 3](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-3) · [Chapter 6 exercises](06_kan_extensions.md#exercises) |
| From Ordinary Categories to Quasi-Categories | Chapters 17 and 18, with details on simplices in Appendix B | Find a limit cone in an ordinary nerve. Then exhibit an outer horn with no filler. [Comprehensive Problem 7](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-7) · [Comprehensive Problem 8](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-8) |
| Fibrations and Coherent Diagrams | Chapter 19, with pointwise formulas in Chapter 6 | Identify the Cartesian edges of the total category and compute its Cartesian sections as a limit. [Comprehensive Problem 9](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-9) |

After completing the relevant units, follow a question into the specialized chapters. Chapters that draw on chain complexes, spectra, or geometry introduce the objects they need at the outset.

| Question | Suggested order |
|---|---|
| How do ends and coends help compute tensors and enriched structures? | Chapter 8 → Chapter 11 → Chapter 9 → Chapter 10 |
| How do sheaves glue, and what additional conditions do space-valued sheaves satisfy? | Chapter 14 → accessible localizations in Chapter 23 → Chapter 21 |
| How does stable category theory lead to derived Morita theory? | Chapter 18 → Chapter 20 → Chapter 26 → Chapter 27. Consult Chapter 23 for presentability. |
| How can local data recover modules, objects, and morphisms? | Chapter 14 → Chapter 21 → Chapter 35. Then choose between stacks in Chapter 50 and effective descent in Chapter 51. |
| How do different homotopy models express the same higher-categorical theory? | After Chapters 17 and 18, read lifting and factorization in Chapter 54 → Chapter 16 → Chapter 29. Chapter 53 gives a model-independent language for comparison. |
| How do generalized morphisms compose, and where does base change occur? | Coends in Chapter 11 and bicategories in Chapter 15 → Chapter 24 → Chapters 25 and 28. Read Sections 56.1–56.4 before the discussion of Cauchy completion in Chapter 24. |

The exercises in each chapter link to the chapter solutions. The comprehensive problems have entry points keyed to the chapters you have studied, and each problem links to its numbered solution. [Comprehensive problems](COMPREHENSIVE_EXERCISES.md) · [Solutions to the comprehensive problems](COMPREHENSIVE_SOLUTIONS.md)

Open this directory's `book.json` in Markdown Book. The reader follows the order of the contents and links every exercise to its solution and back.

For quick reference, consult the [notation guide](NOTATION.md), [index of terms](TERM_INDEX.md), [chapter solutions](SOLUTIONS.md), and [references](SOURCES.md).

## Contents

Each part lists its chapters in the suggested reading order. Chapter numbering is shared by the text, solutions, and indexes. Theorem 23.8, for example, appears in Chapter 23.

### Part I — Ordinary Categories and Universal Properties

- [Preface — Scope, Sources, and Standards of Rigor](00_preface_and_scope.md)
- [Chapter 1 — Categories, Functors, and Natural Transformations](01_categories_functors_natural_transformations.md)
- [Chapter 2 — Universal Properties and the Yoneda Lemma](02_universal_properties_and_yoneda.md)
- [Chapter 3 — Limits and Colimits](03_limits_and_colimits.md)
- [Chapter 4 — Adjoint Functors](04_adjoint_functors.md)
- [Chapter 5 — Representable Functors, Density, and Generators](05_representables_density_generators.md)
- [Chapter 6 — Kan Extensions](06_kan_extensions.md)
- [Chapter 7 — Monads, Comonads, and Algebras](07_monads_and_algebras.md)

### Part II — Tensors, Enrichment, and Sheaves

- [Chapter 8 — Monoidal Categories and Coherence](08_monoidal_categories.md)
- [Chapter 11 — Ends, Coends, and Fubini's Theorem](11_ends_and_coends.md)
- [Chapter 9 — Closed Categories, Tensor–Hom Adjunctions, and Day Convolution](09_closed_categories_and_day_convolution.md)
- [Chapter 10 — Enriched Categories, Weighted Limits, and Enriched Yoneda](10_enriched_categories.md)
- [Chapter 12 — Presentable and Accessible Categories](12_presentable_and_accessible_categories.md)
- [Chapter 13 — Regular, Barr-Exact, Abelian, and Grothendieck Categories](13_exact_abelian_grothendieck_categories.md)
- [Chapter 14 — Sites, Sheaves, and Grothendieck Toposes](14_sites_sheaves_and_topoi.md)

### Part III — Higher Universal Properties and Homotopy Models

- [Chapter 17 — Simplicial Sets and Quasi-Categories](17_simplicial_sets_and_quasicategories.md)
- [Chapter 18 — Equivalences, Limits, and Adjunctions in $\infty$-Categories](18_limits_adjunctions_in_infinity_categories.md)
- [Chapter 19 — Cartesian Fibrations and Straightening](19_cartesian_fibrations_and_straightening.md)

#### Two-Dimensional Tools and Model Comparisons

- [Chapter 15 — 2-Categories, Bicategories, and Weak Coherence](15_two_categories_and_bicategories.md)
- [Chapter 54 — Orthogonality, Factorization Systems, and Weak Factorization Systems](54_orthogonality_factorization_systems_and_weak_factorization.md)
- [Chapter 16 — Model Categories and Homotopy Categories](16_model_categories_and_homotopy_categories.md)
- [Chapter 29 — Relative Categories, Simplicial Localization, and Model Comparisons](29_relative_categories_simplicial_localization_and_model_comparisons.md)
- [Chapter 53 — $\infty$-Cosmoi and Model-Independent Higher Category Theory](53_infinity_cosmoi_model_independent_infinity_category_theory.md)

### Part IV — Presentability, Stability, and Higher Algebra

- [Chapter 23 — Presentable $\infty$-Categories, Accessible Localizations, and $\operatorname{Pr}^L$](23_presentable_infinity_categories_and_localizations.md)
- [Chapter 20 — Stable $\infty$-Categories and Spectra](20_stable_infinity_categories_and_spectra.md)
- [Chapter 21 — Higher Topos Theory](21_higher_topos_theory.md)
- [Chapter 22 — Higher Algebra, $\infty$-Operads, and Monoidal $\infty$-Categories](22_higher_algebra_and_infinity_operads.md)
- [Chapter 26 — Compact Generation, Brown Representability, and Bousfield Localization](26_compact_generation_brown_representability_and_bousfield_localization.md)
- [Chapter 49 — Derivators, Homotopy Kan Extensions, and Stable Derivators](49_derivators_homotopy_kan_extensions_and_stable_derivators.md)

### Part V — Generalized Morphisms, Base Change, and Descent

- [Chapter 56 — Idempotent Splittings, Karoubi Envelopes, and Absolute Colimits](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)
- [Chapter 24 — Profunctors, Cauchy Completion, and Correspondences](24_profunctors_cauchy_completion_and_correspondences.md)
- [Chapter 25 — Enriched Profunctors, Equipments, and the Beck–Chevalley Condition](25_enriched_profunctors_equipments_and_base_change.md)
- [Chapter 28 — The Six-Functor Formalism, Base Change, and the Projection Formula](28_six_functor_formalism_base_change_and_projection_formula.md)
- [Chapter 35 — Barr–Beck–Lurie Monadicity, Comonadic Descent, and Descent](35_barr_beck_lurie_monadicity_and_descent.md)
- [Chapter 50 — Stacks, Gerbes, and Nonabelian Cohomology](50_stacks_gerbes_and_nonabelian_cohomology.md)
- [Chapter 51 — Categorical Galois Theory, Descent, and Effective Descent](51_categorical_galois_theory_descent_and_effective_descent.md)

### Part VI — Computations and Invariants in Stable Categories (Selected Topics)

Choose a starting point according to the invariant you want to study. Chapter 37 treats the support of compact objects. Chapter 38 develops trace methods for spectra, and Chapter 39 constructs polynomial approximations to functors. For trace calculations on manifolds, start with the circle computation in Chapter 42 and continue to Chapter 48.

- [Chapter 27 — dg Categories, Stable Enhancements, and Derived Morita Theory](27_dg_categories_enhancements_and_derived_morita_theory.md)
- [Chapter 30 — dg Quotients, Localizing Invariants, and Noncommutative Motives](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md)
- [Chapter 32 — Chromatic Homotopy, the Bousfield Lattice, and the Telescope Conjecture](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md)
- [Chapter 37 — Tensor Triangular Geometry, Balmer Spectra, and Support](37_tensor_triangular_geometry_balmer_spectra_and_support.md)
- [Chapter 38 — Topological Hochschild Homology, the Cyclotomic Trace, and $TC$](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md)
- [Chapter 39 — Goodwillie Calculus, Excisive Functors, and Derivatives of Functors](39_goodwillie_calculus_excisive_functors_and_derivatives.md)
- [Chapter 42 — Factorization Homology, $E_n$-Algebras, and Nonabelian Poincaré Duality](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)
- [Chapter 48 — Higher Morita Theory, Traces, and $E_n$-Koszul Duality](48_higher_morita_traces_and_en_koszul_duality.md)

### Part VII — Sheaves, Six Operations, and Reconstruction in Geometry (Selected Topics)

For perverse sheaves and their comparison with $D$-modules, review the t-structures of Chapter 20 and the open–closed gluing of Chapter 28 before reading Chapters 31 and 33. For stratified homotopy models of constructible sheaves, proceed from hypercovers in Chapter 21 to Chapter 47. Chapters 40 and 43 offer independent introductions to motivic localization and condensed sheaves, respectively.

- [Chapter 31 — Perverse Sheaves, Recollement, and t-Structures](31_perverse_sheaves_recollement_and_t_structures.md)
- [Chapter 33 — $D$-Modules, Riemann–Hilbert, and the de Rham Functor](33_d_modules_riemann_hilbert_and_de_rham_functors.md)
- [Chapter 47 — Stratified Homotopy, Exit-Path Categories, and Constructible Sheaves](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md)
- [Chapter 34 — Derived Algebraic Geometry, the Cotangent Complex, and Spectral Stacks](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md)
- [Chapter 36 — Tannaka Duality, Affine Group Schemes, and Higher Reconstruction](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md)
- [Chapter 40 — Motivic Homotopy, $\mathbb A^1$-Localization, and the Six Operations](40_motivic_homotopy_a1_localization_and_six_operations.md)
- [Chapter 43 — Condensed Sets, Solid Modules, and Analytic Categories](43_condensed_sets_solid_modules_and_analytic_categories.md)

### Part VIII — Categorical Logic and Algebraic Theories (Selected Topics)

The kernel pairs and Barr exactness of Chapter 13 provide the starting point for Chapter 45. For classifying toposes, Chapter 44 shows how syntactic diagrams and coverings give a representation of models. Chapter 55 focuses on imposing prescribed limits or colimits on models.

- [Chapter 41 — Categorical Logic, Dependent Type Theory, and Univalence](41_categorical_logic_dependent_type_theory_and_univalence.md)
- [Chapter 45 — Exact Completions, Relations, Allegories, and Regular Logic](45_exact_completions_relations_allegories_and_regular_logic.md)
- [Chapter 44 — Syntactic Categories, Classifying Toposes, and Triposes](44_syntactic_categories_classifying_toposes_and_tripos.md)
- [Chapter 55 — Sketches, Doctrines, and Categorified Theories](55_sketches_doctrines_and_categorical_theories.md)
- [Chapter 52 — Polynomial Functors, Species, Analytic Functors, and W-Types](52_polynomial_functors_species_analytic_functors_and_w_types.md)
- [Chapter 46 — Cohesive Toposes, Modalities, and the de Rham Reflection](46_cohesive_toposes_modalities_and_differential_cohesion.md)

### Appendices

- [Appendix A — Set-Theoretic Universes and Size](A_universes_and_size.md)
- [Appendix B — The Simplex Category $\Delta$ and the Simplicial Identities](B_simplex_category_and_nerve_details.md)
- [Appendix C — Proof Templates for Common Universal Properties](C_universal_property_templates.md)
- [Appendix D — Theorem Reference Index](D_theorem_source_index.md)
- [Appendix E — Technical Models for Higher Category Theory](E_higher_categorical_technical_models.md)

## Proofs and References

The main text derives the results that this book undertakes to prove. For theorems labeled “External Theorem,” look up the hypotheses, source, and use by chapter number in the [chapter source notes](CHAPTER_SOURCE_NOTES.md), [theorem reference index](D_theorem_source_index.md), and [dependencies on external theorems](THEOREM_DEPENDENCIES.md).
