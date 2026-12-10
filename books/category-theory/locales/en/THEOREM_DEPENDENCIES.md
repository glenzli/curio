# Dependencies on External Theorems

This document lists the major theorems, sources, and downstream effects explicitly designated as external inputs in the current version of this book. If an external input is later to be converted into an internal proof, the dependency status must first be modified here.

## Dependency Hierarchy

- **Core dependency**. Later chapters use this result directly, and removing it changes conclusions in the main text.
- **Structural dependency**. The result explains the overall theory or a coherence property. Its removal leaves the definitions available with less structural information.
- **Background dependency**. The result situates the theory and is used for context.

## Metatheoretic Assumptions

| Identifier | Assumption | Location | Source/Scope | Use in Later Chapters |
|---|---|---|---|---|
| META-01 | Existence of three nested Grothendieck universes $\mathcal U\in\mathcal V\in\mathcal W$ | [Appendix A](A_universes_and_size.md) | SGA 4, Exposé I (used here as a metatheoretic assumption) | Size levels of Hom, Nat, functor categories, presheaves, comma diagrams, and small limits throughout the book |
| META-02 | Use of the Axiom of Choice for $\mathcal V$-small families | [Appendix A](A_universes_and_size.md), [Chapter 1](01_categories_functors_natural_transformations.md), [Chapter 4](04_adjoint_functors.md) | The usual set-theoretic axiom of choice, with no global choice assumption | Constructing a quasi-inverse to a fully faithful and essentially surjective functor, and choosing values of a left adjoint from objectwise universal arrows |

These assumptions govern the metatheory of objects and choice. They are listed here as conventions governing the proofs. Proper classes of objects beyond $\mathcal V$ are outside the scope of META-02.

## Ordinary and Structural Category Theory

| Identifier | External Input | Location | Dependency Type | Primary Sources | Use in Later Chapters |
|---|---|---|---|---|---|
| EXT-01 | Beck's Monadicity Theorem | [Chapter 7](07_monads_and_algebras.md) | Structural Dependency | Mac Lane, Borceux, Riehl | Theory of monads and recovery of categories of algebras |
| EXT-02 | Mac Lane's Coherence Theorem | [Chapter 8](08_monoidal_categories.md) | Core Dependency | Mac Lane, 2nd Edition, §VII.2 and §XI.3 | Omission of parentheses in monoidal categories and Day convolution coherence |
| EXT-03 | Full coherence of Day convolution | [Chapter 9](09_closed_categories_and_day_convolution.md) | Structural Dependency | Day, §3, Formula (3.1) and Theorem 3.3 | Monoidal structure on the presheaf category |
| EXT-05 | Ind and Structure Theorems for Accessible Categories | [Chapter 12](12_presentable_and_accessible_categories.md) | Structural Dependency | Adámek-Rosický, Borceux | Advanced applications of presentable categories |
| EXT-06 | Gabriel-Popescu theorem | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | Background Dependency | Popescu, Borceux | Grothendieck category structure theory |
| EXT-07 | Sheafification by Two Applications of the Plus Construction | [Chapter 14](14_sites_sheaves_and_topoi.md) | Core Dependency | Mac Lane–Moerdijk §III.5，Stacks Project 7.10.10、7.10.12 | Existence of sheafification and its universal property as a reflection, used in the in-book proof of left exactness |
| EXT-08 | Giraud theorem | [Chapter 14](14_sites_sheaves_and_topoi.md) | Structural Dependency | Johnstone, Theorem 0.45 | Intrinsic characterization of Grothendieck topos |

## Homotopy and higher category theory.

| Identifier | External Input | Location | Hierarchy | Primary Sources | Use in Later Chapters |
|---|---|---|---|---|---|
| EXT-09 | Strictification of 2-category equivalence as adjoint equivalence | [Chapter 15](15_two_categories_and_bicategories.md) | Structural Dependency | Bénabou, Lack | Adjoint form of equivalence in 2-categories |
| EXT-10 | Homotopy category computation via model categories | [Chapter 16](16_model_categories_and_homotopy_categories.md) | Core Dependency | Quillen, Hovey | Computing Hom sets from cofibrant sources to fibrant targets |
| EXT-11 | Quillen adjunctions induce derived functors | [Chapter 16](16_model_categories_and_homotopy_categories.md) | Core Dependency | Quillen, Hovey, Hirschhorn | Derived homotopy theory |
| EXT-12 | Dwyer–Kan localization and higher derived adjunctions | [Chapter 16](16_model_categories_and_homotopy_categories.md) | Structural Dependency | Hinich §1, Mazel-Gee Theorem 2.1 | Passage from model categories to $\infty$-categories and comparison with ordinary derived adjunctions |
| EXT-13 | Joyal model structure | [Chapter 17](17_simplicial_sets_and_quasicategories.md), [Appendix E](E_higher_categorical_technical_models.md) | Core Dependency | Joyal, Lurie, Cisinski | Homotopy theory of quasi-categories |
| EXT-15 | Mapping spaces as Kan complexes | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Core Dependency | Lurie, Kerodon | Mapping-space criteria and preservation properties of adjoint functors |
| EXT-16 | Mapping space characterization of $\infty$-adjunctions | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Core Dependency | Lurie, Riehl-Verity | Left adjoint preserves colimits |
| EXT-17 | Cartesian model structure on marked simplicial sets | [Chapter 19](19_cartesian_fibrations_and_straightening.md), [Appendix E](E_higher_categorical_technical_models.md) | Core Dependency | Lurie HTT, Kerodon | Cartesian model structure for Cartesian fibrations |
| EXT-18 | ordinary fibration nerve comparison | [Chapter 19](19_cartesian_fibrations_and_straightening.md), [Appendix E](E_higher_categorical_technical_models.md) | Background Dependency | Lurie HTT, Kerodon | Comparison between ordinary Grothendieck fibration and higher versions |
| EXT-19 | straightening/unstraightening | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Core Dependency | Lurie HTT, Riehl-Verity | Equivalence between diagrams of $\infty$-categories and Cartesian fibrations |
| EXT-20 | Existence of Kan extension in presentable $\infty$-categories | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Structural Dependency | Lurie HTT | Higher Kan extensions |
| EXT-21 | Triangulated homotopy category of stable $\infty$-categories | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA | From stable $\infty$-category to triangulated category |
| EXT-22 | Spectra and the universal property of stabilization | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA | Spectra and stabilization |
| EXT-23 | Abelianity of t-structure heart | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA | Connection between stable $\infty$-category and abelian category |
| EXT-24 | Higher Giraud theorem | [Chapter 21](21_higher_topos_theory.md) | Structural Dependency | Lurie HTT, Rezk | Intrinsic characterization of $\infty$-topos |
| EXT-25 | The topos of 0-truncated objects in an $\infty$-topos | [Chapter 21](21_higher_topos_theory.md) | Core Dependency | Lurie HTT | Comparison between ordinary topos and higher topos |
| EXT-26 | Dunn additivity | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Background Dependency | Dunn, Lurie, May | $E_n$-algebraic structure |
| EXT-27 | Presentability of $\operatorname{Alg}_{\mathcal O}(C)$ | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Structural Dependency | Lurie HA | Existence of higher algebraic category |
| EXT-28 | Spectral enrichment of stable $\infty$-categories | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA | Mapping spectra, stable higher information |
| EXT-29 | Closed symmetric monoidal smash product of $\mathbf{Sp}$ | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA, Hovey-Schwede-Shipley | Ring spectra, module spectra, higher algebras |
| EXT-30 | Correspondence/representability adjunction characterization | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Structural Dependency | Lurie HTT, Riehl-Verity | Model-independent formulation of $\infty$-adjunction |
| EXT-31 | Existence of module $\infty$-categories and of relative tensor products via the bar construction | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Core Dependency | [Lurie HA，§4.4.2](https://www.math.ias.edu/~lurie/papers/HA.pdf) | Module spectra, relative tensor product, derived algebra |
| EXT-32 | Equivalence of adjunction data with other adjunction definitions | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Structural Dependency | Lurie HTT, Riehl-Verity | Unit, counit, and higher triangular coherence |
| EXT-33 | The abelian heart of a t-structure, long exact cohomology sequences, and spectral sequences of filtrations | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Core Dependency | Lurie HA, Beilinson-Bernstein-Deligne, Boardman | Exactness in the heart, long exact sequences, and computation and convergence of spectral sequences |
| EXT-34 | Higher Deligne theorem on centers | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Structural Dependency | Lurie HA, Francis | Centers of $E_n$-algebras and their $E_{n+1}$-structures |
| EXT-35 | Factorization homology and excision | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Structural Dependency | Lurie HA, Ayala-Francis | Topological field theory and factorization homology on manifolds with $E_n$-algebra coefficients |
| EXT-36 | cobordism hypothesis | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Background Dependency | Baez-Dolan, Lurie | Fully dualizable objects and extended TFT |
| EXT-37 | Smooth/proper Morita duality criterion | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Structural Dependency | Toën, Lurie HA, Francis | fully dualizable objects and TFT point values in Morita theory |
| EXT-38 | Model structure on scaled simplicial sets presenting $(\infty,2)$-categories | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md), [Appendix E](E_higher_categorical_technical_models.md) | Structural Dependency | Lurie HTT, Gagna-Harpaz-Lanari, Riehl-Verity | walking adjunctions, 2-morphism coherence, and higher Morita structures |
| EXT-39 | Cartesian sections as limits | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Core Dependency | Lurie HTT, Kerodon | descent data, sheafified objects, and limit descriptions of parameterized objects |
| EXT-40 | the adjoint functor theorem for locally presentable categories | [Chapter 12](12_presentable_and_accessible_categories.md) | Core Dependency | Adámek-Rosický, Borceux, Riehl | Accessible functors preserving colimits have right adjoints |
| EXT-41 | plus constructions yield sheafification | [Chapter 14](14_sites_sheaves_and_topoi.md) | Structural Dependency | SGA 4, Johnstone, Mac Lane-Moerdijk | Existence of sheafification, construction of separated presheaves, and left exactness |
| EXT-42 | groupoid objects are effective in $\infty$-topos | [Chapter 21](21_higher_topos_theory.md) | Core Dependency | Lurie HTT, Rezk | effective epimorphisms、descent、higher Giraud |
| EXT-43 | hypercompletion and Postnikov convergence | [Chapter 21](21_higher_topos_theory.md) | Structural Dependency | Lurie HTT | Hyperdescent, truncation towers, and left exact localization |
| EXT-44 | $\infty$-Yoneda and presheaf $\infty$-categories | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Core Dependency | Lurie HTT, Riehl-Verity, Kerodon | Compactness of representables, generation of presheaves, and presentable $\infty$-categories |
| EXT-45 | the adjoint functor theorem for presentable $\infty$-categories and accessible localizations | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Core Dependency | Lurie HTT | left adjoint criteria, Bousfield localization, topos, and stable localization |
| EXT-46 | closed symmetric monoidal structures on $\operatorname{Pr}^L$ | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Structural Dependency | Lurie HA | presentable monoidal $\infty$-categories, higher algebra, and module categories |
| EXT-47 | coherence of $\mathbf{Prof}$ bicategories with Cauchy completion | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | Structural Dependency | Bénabou, Street, Kelly | profunctor composition, weighted colimits, and the Morita viewpoint |
| EXT-48 | the $(\infty,2)$-category structure on $\infty$-correspondence | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | Structural Dependency | Lurie HTT, HA, Gaitsgory-Rozenblyum | higher profunctors, Morita $\infty$-categories, and span/correspondence |
| EXT-49 | Bicategory of enriched profunctors and equipment coherence | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | Structural Dependency | Kelly, Street, Shulman | enriched coend composition, companion/conjoint, and Beck-Chevalley |
| EXT-50 | Models of higher equipments and framed bicategories | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | Structural Dependency | Lurie HA, Gaitsgory-Rozenblyum, Haugseng, Shulman | higher correspondence, six functors, and Morita $(\infty,2)$-structures |
| EXT-51 | Brown representability | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | Core Dependency | Brown, Neeman, Lurie HA | Existence of adjoints, representing objects, and stable homotopy theory |
| EXT-52 | Existence of Verdier quotients and Bousfield localizations in stable presentable categories | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | Core Dependency | Lurie HA, Neeman | localizing subcategories, stable quotients, and homological localization |
| EXT-53 | the Neeman-Thomason compact object quotient theorem | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | Structural Dependency | Thomason, Neeman | compact objects, Verdier quotients, and idempotent completion |
| EXT-54 | Model structure on dg modules and the derived $\infty$-category of modules | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Core Dependency | Keller, Tabuada, Lurie HA | $D(\mathcal A)$, perfect modules, and derived Morita theory |
| EXT-55 | The dg nerve and stability for pretriangulated dg categories | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Core Dependency | Lurie HA, Keller | Comparison between dg enhancements, stable $\infty$-categories, and triangulated categories |
| EXT-56 | Compact generation in $D(\mathcal A)$ and perfect objects | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Core Dependency | Keller, Neeman, Lurie HA | $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$ |
| EXT-57 | Derived Morita theorem | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Structural Dependency | Toën, Tabuada, Keller | Localization of dg categories at Morita equivalences and composition of bimodules |
| EXT-58 | Morita invariance of Hochschild-type invariants | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Structural Dependency | Keller, Toën, Blumberg-Gepner-Tabuada | Noncommutative invariants, trace, THH, and cyclic homology |
| EXT-59 | Existence of six operations in concrete geometric theory | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Core Dependency | Grothendieck, Verdier, Deligne, Ayoub, Cisinski-Déglise | Six operations for sheaves, étale sheaves, motivic sheaves, and $D$-modules |
| EXT-60 | Base change theorem for six operations | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Core Dependency | SGA 4, Verdier, Deligne, Lurie, Gaitsgory-Rozenblyum | Proper base change, smooth base change, and exceptional base change |
| EXT-61 | Projection formula and $\mathcal D(Y)$-linearity | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Core Dependency | Grothendieck, Verdier, Ayoub, Cisinski-Déglise | Compatibility of tensor products with pushforward and computations with dualizable objects |
| EXT-62 | Recollements and localization triangles | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Structural Dependency | BBD, Verdier, Kashiwara-Schapira, Lurie | Open-closed decomposition, extension by zero, and local-global detection |
| EXT-63 | Verdier duality, exceptional pullback, and purity | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Structural Dependency | Verdier, Deligne, Ayoub, Cisinski-Déglise | $f^!$、dualizing object、proper duality、smooth purity |
| EXT-64 | Dwyer-Kan simplicial localization and hammock localization | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Core Dependency | Dwyer-Kan, Hirschhorn, Cisinski | Passage from relative categories to models with mapping spaces |
| EXT-65 | Computation of mapping spaces in the $\infty$-category underlying a model category | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Core Dependency | Dwyer-Kan, Hovey, Lurie HTT | cofibrant-fibrant derived mapping spaces |
| EXT-66 | Coherent nerve and simplicial categories | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Core Dependency | Cordier-Porter, Lurie HTT, Riehl-Verity | Comparison between simplicial categories and quasi-categories |
| EXT-67 | Bergner-Joyal Quillen equivalence | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Structural Dependency | Bergner, Joyal, Lurie HTT | Model comparison between $\mathbf{sCat}$ and quasi-categories |
| EXT-68 | Rezk classification diagrams and model comparisons | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Structural Dependency | Rezk §3, Mazel–Gee theorem 3.8, Joyal–Tierney, and Barwick–Kan | Localization of relative categories and complete Segal spaces |
| EXT-69 | Drinfeld dg quotient | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | Core Dependency | Drinfeld, theorem 1.6.2, and §§3.1–3.3 | Localization at quasi-equivalences, contraction of objects, and homotopy-flat replacement |
| EXT-70 | Comparison of dg quotients and stable Verdier quotients | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | Core Dependency | Drinfeld §1.3，Blumberg–Gepner–Tabuada §5 | Pretriangulated envelopes, stable quotients, and recovery of perfect modules via idempotent completion |
| EXT-71 | Localization theorem for nonconnective algebraic $K$-theory | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | Core Dependency | Thomason-Trobaugh, Waldhausen, Blumberg-Gepner-Tabuada | Exact sequences to spectrum fiber sequences |
| EXT-72 | Universal additive/localizing noncommutative motives | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | Structural Dependency | Tabuada, Blumberg-Gepner-Tabuada | Universal representation of additive/localizing invariants |
| EXT-73 | Localizing property of Hochschild and THH | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | Structural Dependency | Keller, Blumberg-Mandell, Blumberg-Gepner-Tabuada | Trace-type invariants, Morita invariance, and localization sequences |
| EXT-74 | Existence of perverse t-structures | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Core Dependency | BBD, Goresky-MacPherson, Kashiwara-Schapira | Perverse heart and support/co-support conditions |
| EXT-75 | BBD recollement gluing of t-structures | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Core Dependency | BBD | Induction on strata and construction of perverse t-structures |
| EXT-76 | Characterization of intermediate extensions | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Structural Dependency | BBD, Kashiwara-Schapira | Simple perverse sheaves and subquotients supported on the closed complement |
| EXT-77 | t-exactness of Verdier duality for perverse t-structures | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Core Dependency | Verdier, BBD | Anti-equivalence of perverse hearts and duality of intermediate extensions |
| EXT-78 | Perverse t-exactness of nearby cycles and vanishing cycles | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Structural Dependency | Deligne，BBD，Maxim–Schürmann 4.22 | The shift $[-1]$, specialization, and monodromy |
| EXT-79 | Existence and graded field properties of Morava $K$-theories | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Core Dependency | Morava, Ravenel, Hovey-Strickland | chromatic height、$K(n)$-localization |
| EXT-80 | Hopkins-Smith thick subcategory theorem | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Core Dependency | Hopkins-Smith, Ravenel | Chromatic type classification of finite spectra |
| EXT-81 | Periodicity theorem and $v_n$-self maps | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Core Dependency | Hopkins-Smith, Devinatz-Hopkins-Smith | Telescope spectra and finite periodicity |
| EXT-82 | Height $0,1$ case of the telescope conjecture and counterexample at height $n\ge 2$ | [Chapter 32, Theorem 32.13](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Background Dependency | Ravenel, [Burklund–Hahn–Levy–Schlank, Theorem A](https://arxiv.org/abs/2310.17459) | Chromatic comparison of single height and cumulative heights |
| EXT-83 | Chromatic fracture square | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Structural Dependency | Two-height examples after Proposition 3.2 by Antolín-Camarena–Barthel | Height stratification and pullback gluing |
| EXT-84 | Bernstein inequality and holonomic $D$-modules | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Core Dependency | Bernstein, Kashiwara, Hotta-Takeuchi-Tanisaki | Characteristic variety and holonomic finiteness |
| EXT-85 | Riemann–Hilbert correspondence | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Core Dependency | Hotta–Takeuchi–Tanisaki 7.2.1–7.2.5 | Regular holonomic condition, covariant de Rham, and contravariant solution functors |
| EXT-86 | Operations on $D$-modules and the normalized $\operatorname{DR}$ functor | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Structural Dependency | Hotta–Takeuchi–Tanisaki 6.1.5、7.1.1 | Two pairs of geometric adjunctions, duality, and the scope of algebraic and analytic direct images |
| EXT-87 | Kashiwara equivalence | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Core Dependency | Hotta–Takeuchi–Tanisaki 1.6.1，Schapira 2.5.6 | Algebraic quasi-coherent or analytic coherent versions, closed support |
| EXT-88 | Representability of spectral schemes and spectral Deligne–Mumford stacks | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Structural Dependency | Lurie SAG 18.1.0.1–18.1.0.2 | Restriction to discrete rings, nilcompleteness, infinitesimal cohesiveness, and cotangent complexes |
| EXT-89 | $\operatorname{QCoh}$ compact generation and perfect objects | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Core Dependency | Lurie SAG 9.6.1.1、9.1.5.5 | Quasi-compact quasi-separated spectral schemes and spectral algebraic spaces |
| EXT-90 | Lurie–Pridham formal moduli theorem | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Core Dependency | Lurie DAG X 1.1.11、1.1.19、2.0.2，Pridham | Characteristic zero, augmented Artin algebras, unbounded dg Lie algebras |
| EXT-91 | IndCoh and singular support | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Structural Dependency | Gaitsgory-Rozenblyum, Arinkin-Gaitsgory | Grothendieck duality, singular support, geometric representation theory |
| EXT-92 | Absolute geometric realizations of split augmented simplicial objects and the Barr–Beck–Lurie monadicity theorem | [ Chapter 35, Theorem 35.7 and 35.8](35_barr_beck_lurie_monadicity_and_descent.md) | Core Dependency | Lurie HA，4.7.2.3–4.7.2.4、4.7.3.5 | Split simplicial objects, monadic reconstruction, module categories |
| EXT-93 | Comonadic Barr-Beck and Cech descent | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | Core Dependency | Lurie HA, Gaitsgory-Rozenblyum | descent data, comonads, covering reconstruction |
| EXT-94 | Faithfully flat descent for QCoh | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | Core Dependency | SGA, Lurie SAG, Gaitsgory-Rozenblyum | QCoh descent, fpqc descent |
| EXT-95 | Classical Tannaka duality | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | Core Dependency | Saavedra, Deligne-Milne | neutral Tannakian categories, affine group schemes |
| EXT-96 | Tannaka reconstruction of spectral algebraic stacks | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | Core Dependency | Lurie SAG | Noetherian hypotheses, quasi-affine diagonals, and tensor functors preserving connective and pseudocoherent objects |
| EXT-97 | $\operatorname{QCoh}(BG)\simeq\operatorname{Rep}(G)$ | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | Structural Dependency | Gaitsgory-Rozenblyum, Lurie SAG | classifying stacks, representation categories |
| EXT-98 | Balmer spectrum classification theorem | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Core Dependency | Balmer, Thomason | radical thick tensor ideals and Thomason subsets |
| EXT-99 | $\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R$ | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Core Dependency | Balmer, Thomason | tt-geometry of perfect complexes |
| EXT-100 | Balmer spectrum of finite $p$-local spectra and chromatic primes | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Structural Dependency | Hopkins–Smith，Balmer–Sanders §1–2 | prime points of finite height and zero ideal, direction of point closure |
| EXT-101 | localizing invariance of $THH$ | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Core Dependency | Blumberg-Mandell, Blumberg-Gepner-Tabuada | exact sequences to THH fiber sequences |
| EXT-102 | $THH$ cyclotomic refinement | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Core Dependency | Bökstedt, Nikolaus-Scholze | cyclotomic spectra、Frobenius、Tate construction |
| EXT-103 | Cyclotomic trace | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Core Dependency | Bökstedt-Hsiang-Madsen, Dundas-McCarthy | $K\to TC$ natural transformations |
| EXT-104 | Dundas–Goodwillie–McCarthy theorem | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Structural Dependency | Dundas–Goodwillie–McCarthy，Clausen–Mathew–Morrow 1.2 | Connective $E_1$-ring spectra, surjections on $\pi_0$ with nilpotent kernel, and integral relative $K$ and $TC$ |
| EXT-105 | Goodwillie $n$-excisive approximation | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Core Dependency | Goodwillie, Lurie HA | Taylor tower, $P_nF$ universal property |
| EXT-106 | Goodwillie layers, derivatives and homogeneous functor classification | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Core Dependency | Goodwillie, Arone-Ching | Homogeneity of $D_nF$, the derivative $\partial_nF$, spectra with $\Sigma_n$-action, and homogeneous layers |
| EXT-107 | Goodwillie chain rule and operad structure | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Structural Dependency | Arone–Ching §21 | Reduced functors, a finitary outer functor, and the derived relative bar construction |
| EXT-108 | Goodwillie tower convergence | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Structural Dependency | Goodwillie | analytic functors、connectivity estimates |
| EXT-109 | Morel-Voevodsky motivic homotopy category and realization compatibility | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Core Dependency | Morel-Voevodsky, Hoyois | $\mathbb A^1$-localization, motivic spaces, $\mathbf{SH}(S)$, and compatibility of complex Betti realization with localization and stabilization |
| EXT-110 | Motivic six functor formalism | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Core Dependency | Ayoub, Cisinski-Déglise, Hoyois | $\mathbf{SH}(-)$、base change、projection formula、purity |
| EXT-111 | Homotopy purity theorem | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Core Dependency | Morel-Voevodsky | Thom spaces、closed immersions、purity |
| EXT-112 | Motivic Eilenberg-Mac Lane spectra and motives | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Structural Dependency | Voevodsky, Cisinski-Déglise, Robalo | motives as modules、motivic cohomology |
| EXT-113 | Compact generation of $\mathbf{SH}(S)$ | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Structural Dependency | Morel-Voevodsky, Neeman, Hoyois | smooth schemes and Tate twists as generators |
| EXT-114 | Elementary topos internal logic | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Core Dependency | Lawvere, Johnstone, Mac Lane-Moerdijk | Heyting-valued semantics、higher-order intuitionistic logic |
| EXT-115 | Identity types from weak factorization systems | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Structural Dependency | Awodey-Warren, Garner, Gambino | Martin-Lof identity types、path objects、comprehension categories |
| EXT-116 | Univalent universes and HoTT models | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Core Dependency | Voevodsky, Kapulkin-Lumsdaine, Shulman | univalence、simplicial sets、$\infty$-topos semantics |
| EXT-117 | Factorization homology excision | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Core Dependency | Lurie HA, Ayala-Francis | collar-gluing、relative tensor products、local-to-global computation |
| EXT-118 | Circle factorization homology and Hochschild homology | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Core Dependency | Ayala–Francis, Theorem 3.19 | trace, cyclic bar, and circle actions |
| EXT-119 | Nonabelian Poincare duality | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Structural Dependency | Segal, May, Lurie, Ayala-Francis | grouplike $E_n$-spaces、mapping spaces、delooping |
| EXT-120 | Locally constant multiplicative factorization algebras and $E_n$-algebras | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Structural Dependency | [Ginot, Theorem 9](https://arxiv.org/abs/1307.5213), [Karlsson–Scheimbauer–Walde, Corollary 5.3.6](https://arxiv.org/abs/2403.19472) | factorization algebras、Weiss descent、$E_n$-structures |
| EXT-121 | Condensed topos and condensed abelian groups | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Core Dependency | Clausen-Scholze, Johnstone | condensed sets、Grothendieck topos、Grothendieck abelian category |
| EXT-122 | Topological spaces embedded in condensed sets | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Structural Dependency | Clausen-Scholze, Barwick-Haine | compactly generated spaces、finite limits、continuous maps |
| EXT-123 | Solidification and solid tensor product | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Core Dependency | Clausen-Scholze | solid abelian groups、reflective localization、solid modules |
| EXT-124 | Analytic rings and solid derived categories | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Structural Dependency | Clausen-Scholze, Scholze | analytic rings、complete modules、stable presentable categories |
| EXT-125 | Syntactic category universal property | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | Core Dependency | Lawvere, Makkai-Reyes | finite-limit theories、models as lex functors |
| EXT-126 | Existence of classifying toposes | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | Core Dependency | Johnstone, Mac Lane-Moerdijk | geometric theories、generic models、sheaves on syntactic sites |
| EXT-127 | Tripos-to-topos construction | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | Core Dependency | Hyland-Johnstone-Pitts, Johnstone | PER objects、elementary toposes、realizability |
| EXT-128 | Regular completion | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | Structural Dependency | Carboni-Vitale, Makkai-Reyes | lex categories、regular categories、images |
| EXT-129 | Exact completion | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | Core Dependency | Hu–Tholen §2–3, Lack 3.3 and §5 | Regular unit for $\mathrm{ex/reg}$ and finite-limit-preserving unit for $\mathrm{ex/lex}$ |
| EXT-130 | Unitary tabular allegories and regular categories | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | Structural Dependency | Freyd–Ščedrov 2.148、2.154 | Categories of relations, tabulation, and graphs of functors |
| EXT-131 | Cofinality of the diagonal for simplicial indexing | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | Structural Dependency | Lurie HTT, Lemma 5.5.8.4 | geometric realization preserving finite products and the shape of simplicial spaces |
| EXT-134 | Exit-path simplicial set is a quasi-category | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | Core Dependency | Lurie HA A.6.2、A.6.4 | Conical stratification and the inner fibration to the poset of strata |
| EXT-135 | Exit-path classification of hyperconstructible hypersheaves | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | Core Dependency | [Porta–Teyssier, Theorem 5.4.1](https://arxiv.org/abs/2211.05004) | Hyperconstructible hypersheaves and the exit-path functor category |
| EXT-136 | Stratified factorization homology | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | Structural Dependency | Ayala–Francis–Tanaka 2.14、2.43 | Conically smooth basic models, tangential structures, and stratified collar excision |
| EXT-137 | iterated bimodule higher-order Morita construction | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Core Dependency | [Haugseng，Theorem 1.1](https://msp.org/gt/2017/21-3/gt-v21-n3-p05-s.pdf) | $(\infty,n+1)$-models, taking equivalences at layer $n+1$, and relative tensor products |
| EXT-138 | Smoothness and properness criteria for dualizability | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Structural Dependency | [Hoyois–Scherotzke–Sibilla，Proposition 4.23](https://kar.kent.ac.uk/60899/1/final-v3.pdf) | Full dualizability in Morita theory and object duality in the compact-preserving version |
| EXT-139 | Iterated circle traces and factorization homology pushforward along product projections | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Core Dependency | [Ayala–Francis，Proposition 3.23](https://math.montana.edu/dayala/documents/FactAlpha.pdf) | Product framings, integration over successive circle factors, and relative tensor products |
| EXT-140 | Associative bar–cobar equivalence | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Core Dependency | [Loday–Vallette, Corollary 2.3.2 and §2.4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-vallette.pdf) | Augmented dg algebras, conilpotent coalgebras, and cobar weak equivalences |
| EXT-141 | Factorization/Koszul Poincare duality | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Structural Dependency | Francis, Ayala-Francis, Lurie HA | factorization homology/cohomology、Koszul dual coalgebras |
| EXT-142 | strong derivators given by quasi-categories | [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | Core Dependency | Lenz, Corollary 4.1 and Lemma 4.2 | small limits and colimits, homotopy category of diagrams, and the underlying arrow functor |
| EXT-143 | Derivator pointwise Kan extension formulas | [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | Core Dependency | Groth, Maltsiniotis | homotopy Kan extensions、comma categories、homotopy limits |
| EXT-144 | a strong stable derivator induces a triangulated structure on the value category | [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | Structural Dependency | Groth, Definition 1.8 and Theorem 4.16 | Strongness, coherent arrows, homotopy cofibers |
| EXT-145 | Classifying stack and torsor cohomology | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | Core Dependency | Giraud, Jardine, Lurie HTT | $BG$、torsors、$H^1$ |
| EXT-146 | Gerbes classified by $H^2$ | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | Core Dependency | Giraud, Breen | banded gerbes、nonabelian cohomology |
| EXT-147 | Comparison of groupoid-valued stacks and 1-truncated stacks of spaces | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | Structural Dependency | Lurie HTT，Jardine | Nerve, 1-truncation, and descent categories |
| EXT-148 | Effective descent morphism criterion in Barr exact categories | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | Core Dependency | [Janelidze–Sobral, Theorem 1.3](https://www.mat.uc.pt/preprints/ps/p0903.pdf) | Regular epimorphisms in Barr-exact categories and epimorphisms in Grothendieck topoi |
| EXT-149 | Categorical Galois structures | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | Structural Dependency | Janelidze-Kelly, Borceux-Janelidze | coverings、normal extensions、admissibility |
| EXT-150 | Coverings split by monadic extensions and Galois pregroupoids | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | Structural Dependency | [Duckerts-Antoine–Everaert, introduction](https://arxiv.org/abs/1604.02604) | Internal discrete fibrations, internal groupoids of normal extensions |
| EXT-152 | Polynomial monads and non-symmetric colored operads | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | Structural Dependency | Gambino–Kock，§4.1、§§5.15–5.18 | Cartesian unit and multiplication, finite ordered inputs, substitution |
| EXT-153 | Analytic functors and species | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | Structural Dependency | Joyal | species、symmetric group actions、combinatorial structures |
| EXT-154 | Model examples of $\infty$-cosmos | [Chapter 53](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | Core Dependency | Riehl–Verity | quasi-categories, complete Segal spaces, naturally marked quasi-categories |
| EXT-155 | Adjunctions and comma object criteria in $\infty$-cosmos | [Chapter 53](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | Core Dependency | Riehl–Verity | Homotopy 2-category adjunctions, comma object comparison |
| EXT-156 | Modules and flexible weighted limits in $\infty$-cosmos | [Chapter 53](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | Structural Dependency | Riehl–Verity | Flexible weights, the virtual double category of modules, and conditions for pointwise Kan extension |
| EXT-157 | Cofibrantly generated weak factorization systems | [Chapter 54](54_orthogonality_factorization_systems_and_weak_factorization.md) | Structural Dependency | Quillen, Hovey, Riehl | small object argument、weak factorization systems |
| EXT-158 | Local presentability of categories of models of limit-only sketches | [Chapter 55](55_sketches_doctrines_and_categorical_theories.md) | Core Dependency | Adámek–Rosický 1.39、1.40、1.54 | Specified cones of size less than $\kappa$, locally $\kappa$-presentable targets, and orthogonality classes |
| EXT-159 | Enriched Cauchy completion and absolute weights | [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | Structural Dependency | Kelly–Schmitt, Theorem 6.22 and §7 | Free completion of absolute weighted colimits, ordinary Karoubi envelopes |

## Statement Number Index

This index lists all external theorems by their statement numbers. The `EXT-*` table above gives the topic, source, and type of dependency. Use this index to find the thematic dependency and the entry in Appendix D for a numbered statement.

- Chapter 7: 7.12.
- Chapter 8: 8.5.
- Chapter 9: 9.10.
- Chapter 12: 12.10, 12.16.
- Chapter 13: 13.16.
- Chapter 14: 14.8, 14.14.
- Chapter 15: 15.9.
- Chapter 16: 16.5, 16.8, 16.9.
- Chapter 17: 17.19.
- Chapter 18: 18.5, 18.H, 18.14.
- Chapter 19: 19.4, 19.6, 19.7, 19.10, 19.H, 19.I.
- Chapter 20: 20.5, 20.7, 20.D, 20.F, 20.13, 20.J, 20.R, 20.L, 20.X.
- Chapter 21: 21.C, 21.8, 21.G, 21.10, 21.I, 21.L, 21.O.
- Chapter 22: 22.12, 22.13, 22.F, 22.J, 22.M, 22.P, 22.V.
- Chapter 23: 23.2, 23.8, 23.11, 23.16, 23.24.
- Chapter 24: 24.6, 24.16.
- Chapter 25: 25.5, 25.17.
- Chapter 26: 26.7, 26.10, 26.20.
- Chapter 27: 27.10, 27.13, 27.15, 27.24, 27.26, 27.30.
- Chapter 28: 28.10, 28.17, 28.21.
- Chapter 29: 29.10, 29.12, 29.15, 29.17, 29.21.
- Chapter 30: 30.6, 30.8, 30.13, 30.14, 30.15, 30.17, 30.18.
- Chapter 31: 31.6, 31.10, 31.13, 31.15, 31.19.
- Chapter 32: 32.5, 32.7, 32.10, 32.13, 32.14.
- Chapter 33: 33.5, 33.11, 33.12, 33.14.
- Chapter 34: 34.7, 34.12, 34.17, 34.20.
- Chapter 35: 35.7, 35.8, 35.12, 35.15.
- Chapter 36: 36.3, 36.10, 36.15.
- Chapter 37: 37.8, 37.11, 37.13.
- Chapter 38: 38.4, 38.7, 38.12, 38.15.
- Chapter 39: 39.6, 39.8, 39.13, 39.16, 39.19.
- Chapter 40: 40.9, 40.10, 40.11, 40.13, 40.16, 40.18.
- Chapter 41: 41.9, 41.18, 41.21.
- Chapter 42: 42.10, 42.12, 42.15, 42.19.
- Chapter 43: 43.3, 43.7, 43.10, 43.12, 43.16, 43.19.
- Chapter 44: 44.3, 44.10, 44.16.
- Chapter 45: 45.9, 45.13, 45.18.
- Chapter 46: 46.2.
- Chapter 47: 47.6, 47.11, 47.16.
- Chapter 48: 48.2, 48.6, 48.9, 48.12, 48.16, 48.18.
- Chapter 49: 49.5, 49.8, 49.11, 49.14.
- Chapter 50: 50.8, 50.12.
- Chapter 51: 51.6, 51.13.
- Chapter 52: 52.13.
- Chapter 53: 53.2, 53.10, 53.13.
- Chapter 55: 55.12.
- Chapter 56: 56.12.
- Appendix E: E.7, E.11, E.13, E.18.

## Examples of Dependency Chains

### From Quasi-Categories to Cartesian Fibrations

1. EXT-13 gives the homotopy theory of quasi-categories.
2. Chapter 18 proves composition in the homotopy category using inner horn fillers. EXT-15 gives the Kan property of mapping spaces.
3. EXT-17 gives the Cartesian model structure on marked simplicial sets over $S$.
4. EXT-19 relates Cartesian fibrations to $\operatorname{Fun}(S^{op},\mathcal{Cat}_\infty)$.
5. EXT-39 identifies Cartesian sections with the limit of the straightened functor.

### From Monoidal Categories to Higher Algebra

1. EXT-02 allows parentheses to be omitted coherently in monoidal categories.
2. EXT-03 extends the structure of a small monoidal category to its presheaves.
3. Enriched Yoneda in Chapter 10 supplies tools for enriched categories.
4. EXT-27 gives existence and structural properties for categories of algebra objects in suitable presentable monoidal $\infty$-categories.
5. EXT-29 and EXT-31 give ring and module objects in spectra and their relative tensor products.
6. EXT-34 and EXT-35 lead to the $E_n$-center, Morita theory, and factorization homology.
7. EXT-37 supplies finiteness criteria for full dualizability in the Morita setting.
8. EXT-36 relates fully dualizable objects to fully extended topological field theories.

### From Sheaves to Higher Toposes

1. EXT-07 constructs ordinary sheaf toposes.
2. EXT-08 gives the intrinsic characterization of an ordinary topos.
3. Chapter 21 replaces the set-valued sheaf condition by descent in spaces.
4. EXT-24 gives an intrinsic characterization of $\infty$-toposes. EXT-25 relates them back to ordinary toposes.
5. EXT-42 and EXT-43 specify the hypotheses governing higher covers, groupoid objects, and hyperdescent.

### From Presentable $\infty$-Categories to Higher Algebra

1. EXT-44 gives presheaf $\infty$-categories and the corresponding Yoneda results.
2. EXT-45 allows accessible localization to be used to construct sheaves, local objects, and stable localizations.
3. EXT-46 gives the tensor product on $\operatorname{Pr}^L$ underlying presentable monoidal $\infty$-categories and the existence of module categories.
4. EXT-47 and EXT-48 relate composition of profunctors and correspondences to composition of bimodules in Morita theory.
5. EXT-49 and EXT-50 add companions, conjoints, and the Beck–Chevalley condition for indexed categories and higher base change.
6. EXT-51 through EXT-53 describe localizations, quotients, and the behavior of compact objects in stable presentable categories.
7. EXT-54 through EXT-58 give dg-module models, dg enhancements, and Morita invariants for compactly generated stable $k$-linear categories.
8. EXT-59 through EXT-63 organize base change, the projection formula, and duality into the six-functor formalism for sheaf-theoretic geometry.
9. EXT-64 through EXT-68 compare the equivalent models of relative categories, simplicial categories, quasi-categories, and complete Segal spaces.
10. EXT-69 through EXT-73 relate dg quotients, localizing invariants, and noncommutative motives.
11. EXT-74 through EXT-78 apply recollement, t-structures, and Verdier duality in the theory of perverse sheaves.
12. EXT-79 through EXT-83 specialize Bousfield localization to the height stratification in chromatic homotopy.
13. EXT-84 through EXT-87 relate perverse sheaves and regular holonomic $D$-modules via the Riemann–Hilbert correspondence.
14. EXT-88 through EXT-91 extend the tools of presentable and stable $\infty$-categories to derived and spectral algebraic geometry.
15. EXT-92 through EXT-94 give reconstruction by higher monadic and comonadic descent.
16. EXT-95 through EXT-97 give classical and higher Tannaka reconstruction.
17. EXT-98 through EXT-100 associate Balmer spectra to compact tensor triangulated categories.
18. EXT-101 through EXT-104 connect $THH$, $TC$, and $K$-theory in trace methods.
19. EXT-105 through EXT-108 organize nonlinear approximations to functors into Goodwillie towers and their derivatives.
20. EXT-109 through EXT-113 bring $\mathbb A^1$-localization, stabilization, and the six operations together in motivic homotopy theory.
21. EXT-114 through EXT-116 connect subobject fibrations, comprehension categories, and $\infty$-topos semantics to dependent type theory and univalence.
22. EXT-117 through EXT-120 take the local structure of $E_n$-algebras to manifolds through factorization homology, giving traces and nonabelian Poincaré duality.
23. EXT-121 through EXT-124 apply sheaf and topos techniques to condensed mathematics, solid tensor products, and analytic derived categories.
24. EXT-125 through EXT-127 organize logical syntax, classifying toposes, and the tripos-to-topos construction as tools for classifying models.
25. EXT-128 through EXT-130 relate regular and exact completions and relational allegories to regular logic.
26. EXT-131 is used in Chapter 46 to check that shape in the simplicial-space model preserves finite products. Modal semantics in slices and the de Rham reflection are derived in that chapter.
27. EXT-134 through EXT-136 encode the direction of strata in exit-path $\infty$-categories and classify constructible sheaves.
28. EXT-137 through EXT-141 relate higher Morita theory, traces, factorization homology, and $E_n$-Koszul duality in a duality framework for higher algebra.
29. EXT-142 through EXT-144 organize the homotopy categories of diagrams in model categories and $\infty$-categories into derivators.
30. EXT-145 through EXT-147 relate torsors, gerbes, and higher stacks to nonabelian cohomology.
31. EXT-148 through EXT-150 connect effective descent, Galois structures, and normal extensions with the abstract Galois correspondence.
32. EXT-152 and EXT-153 relate polynomial monads, species, and operads. Chapter 52 proves the result on the initial algebra of an accessible endofunctor using its initial chain.
33. EXT-154 through EXT-156 give a common model-independent language for quasi-categories, Segal spaces, and other models through $\infty$-cosmoi.
34. EXT-157 through EXT-159 record three major constructions within category theory: the small object argument, presentability for sketches, and enriched Cauchy completion.
