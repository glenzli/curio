# Index of Terms

This index gives the Chinese and English names of the book's core terms, their principal locations, and their uses. Consult the main text for formal definitions.

## Set Theory and Basic Size

| Chinese term | English | Location | Use |
|---|---|---|---|
| Grothendieck 宇宙 | Grothendieck universe | [Appendix A](A_universes_and_size.md) | Controlling the Size Hierarchy of Sets, Categories, and Categories of Categories |
| 小范畴 | small category | [Chapter 1](01_categories_functors_natural_transformations.md), [Appendix A](A_universes_and_size.md) | Object Sets and Total Morphism Sets are Small in a Given Universe |
| 局部小范畴 | locally small category | [Appendix A](A_universes_and_size.md) | Each Hom is Small in a Given Universe |
| 本质小范畴 | essentially small category | [Appendix A](A_universes_and_size.md) | Equivalence to Small Categories within a Given Universe |
| 换 universe | change of universe | [Appendix A](A_universes_and_size.md) | Passing to a larger universe for objects leaves the allowed sizes of limit and colimit diagrams to be specified separately |

## Ordinary Category Theory

| Chinese term | English | Location | Use |
|---|---|---|---|
| 范畴 | category | [Chapter 1](01_categories_functors_natural_transformations.md) | Objects, Morphisms, Composition, and Identity Morphisms |
| 函子 | functor | [Chapter 1](01_categories_functors_natural_transformations.md) | A map on objects and morphisms that preserves composition and identity morphisms |
| 自然变换 | natural transformation | [Chapter 1](01_categories_functors_natural_transformations.md) | A comparison between two functors with the same source and target. Variance determines the direction in its naturality square |
| 反范畴 | opposite category | [Chapter 1](01_categories_functors_natural_transformations.md) | Reversing Morphism Directions |
| 完全忠实 | fully faithful | [Chapter 1](01_categories_functors_natural_transformations.md) | Each induced map on hom-sets is a bijection |
| 本质满 | essentially surjective | [Chapter 1](01_categories_functors_natural_transformations.md) | Target Objects All Isomorphic to Objects in the Image |
| 范畴等价 | equivalence of categories | [Chapter 1](01_categories_functors_natural_transformations.md) | Fully Faithful and Essentially Surjective Functors |
| 骨架 | skeleton | [Chapter 1](01_categories_functors_natural_transformations.md) | Full Subcategories Selecting One Representative per Isomorphism Class |

## Representability, Limits, and Adjunctions

| Chinese term | English | Location | Use |
|---|---|---|---|
| 终对象 | terminal object | [Chapter 2](02_universal_properties_and_yoneda.md) | An object that receives exactly one morphism from every object |
| 始对象 | initial object | [Chapter 2](02_universal_properties_and_yoneda.md) | An object that has exactly one morphism to every object |
| 可表函子 | representable functor | [Chapter 2](02_universal_properties_and_yoneda.md) | Set-Valued Functors Represented by the Hom Functor |
| 泛元素 | universal element | [Chapter 2](02_universal_properties_and_yoneda.md) | An initial object in the category of elements of a covariant functor, or a terminal object for a contravariant functor |
| Yoneda 引理 | Yoneda lemma | [Chapter 2](02_universal_properties_and_yoneda.md) | Natural Bijection Between Elements and Natural Transformations |
| 结构化唯一同构 | unique structure-preserving isomorphism | [Chapter 2](02_universal_properties_and_yoneda.md), [Appendix C](C_universal_property_templates.md) | The unique isomorphism between universal objects that preserves their projections, universal elements, units, or structure maps |
| 极限 | limit | [Chapter 3](03_limits_and_colimits.md) | Terminal Object of the Cone Category |
| 余极限 | colimit | [Chapter 3](03_limits_and_colimits.md) | Initial Object of the Cocone Category |
| 创造极限 | creates limits | [Chapter 3](03_limits_and_colimits.md) | A limiting cone over the image diagram lifts uniquely to a cone in the source, and that lift is limiting |
| 共尾函子 | final functor | [Chapter 3](03_limits_and_colimits.md) | An indexing functor along which restriction leaves the colimit unchanged for every diagram |
| 始函子 | initial functor | [Chapter 3](03_limits_and_colimits.md) | An indexing functor along which restriction leaves the limit unchanged for every diagram |
| 伴随 | adjunction | [Chapter 4](04_adjoint_functors.md) | A natural bijection of hom-sets, equivalently the data of a unit and counit satisfying the triangle identities |
| Galois connection | Galois connection | [Chapter 4](04_adjoint_functors.md) | Adjunctions in Posetal Categories |
| 反射子范畴 | reflective subcategory | [Chapter 4](04_adjoint_functors.md) | A full subcategory whose inclusion has a left adjoint |
| 余反射子范畴 | coreflective subcategory | [Chapter 4](04_adjoint_functors.md) | A full subcategory whose inclusion has a right adjoint |
| Kan 延拓 | Kan extension | [Chapter 6](06_kan_extensions.md) | A universal construction for extending a functor along a change of domain |
| 单子 | monad | [Chapter 7](07_monads_and_algebras.md) | The unit and multiplication structure on an endofunctor. |
| 余单子 | comonad | [Chapter 7](07_monads_and_algebras.md) | Definition 7.17 gives the counit and comultiplication structure on an endofunctor |
| 幂等单子 | idempotent monad | [Chapter 7](07_monads_and_algebras.md) | A monad whose multiplication is a natural isomorphism, as arises from a reflective subcategory |
| Kleisli 范畴 | Kleisli category | [Chapter 7](07_monads_and_algebras.md) | The category of effectful morphisms for a monad |
| Eilenberg-Moore 范畴 | Eilenberg-Moore category | [Chapter 7](07_monads_and_algebras.md) | The category of algebras for a monad and their homomorphisms |

## Structural category theory.

| Chinese term | English | Location | Use |
|---|---|---|---|
| 幺半范畴 | monoidal category | [Chapter 8](08_monoidal_categories.md) | Internal tensor products and unit objects. |
| 辫幺半范畴 | braided monoidal category | [Chapter 8](08_monoidal_categories.md) | A monoidal category with a coherent braiding |
| 对称幺半范畴 | symmetric monoidal category | [Chapter 8](08_monoidal_categories.md) | A braided monoidal category in which swapping the factors twice gives the identity |
| 松幺半函子 | lax monoidal functor | [Chapter 8](08_monoidal_categories.md) | A functor with coherent comparison maps from the tensor of the images to the image of the tensor, and a unit comparison |
| 代数对象 | algebra object | [Chapter 8](08_monoidal_categories.md), [Chapter 22](22_higher_algebra_and_infinity_operads.md) | An internal associative multiplicative object in a monoidal or monoidal $\infty$-category, possessing a unit. |
| 闭幺半范畴 | closed monoidal category | [Chapter 9](09_closed_categories_and_day_convolution.md) | Tensor-Hom adjunction. |
| 笛卡尔闭范畴 | cartesian closed category | [Chapter 9](09_closed_categories_and_day_convolution.md) | A category with finite products in which taking the product with each fixed object has an exponential right adjoint |
| 评价态射 | evaluation morphism | [Chapter 9](09_closed_categories_and_day_convolution.md) | The evaluation map given by the counit of the tensor–internal Hom adjunction |
| Day 卷积 | Day convolution | [Chapter 9](09_closed_categories_and_day_convolution.md) | The left Kan extension of the external tensor product of two presheaves along the opposite of the base category's tensor functor. Example 9.16 gives a degree-by-degree calculation |
| 富范畴 | enriched category | [Chapter 10](10_enriched_categories.md) | Replacing the Hom set with the Hom object. |
| 富满忠实 | enriched fully faithful | [Chapter 10](10_enriched_categories.md) | An enriched functor that induces isomorphisms on hom-objects |
| 富自然变换 | enriched natural transformation | [Chapter 10](10_enriched_categories.md) | Enriched natural transformations are encoded by the enriched hom-object computed as an end |
| enriched Yoneda | enriched Yoneda lemma | [Chapter 10](10_enriched_categories.md) | The Yoneda lemma for enriched representable presheaves. |
| 加权极限 | weighted limit | [Chapter 10](10_enriched_categories.md) | A limit whose universal property represents cones with a given weight |
| 张量对象 | tensor of an enriched object | [Chapter 10](10_enriched_categories.md) | A special case of weighted colimits in an enriched category represented by $V\odot A$. |
| 余张量对象 | cotensor of an enriched object | [Chapter 10](10_enriched_categories.md) | A special case of weighted limits in an enriched category represented by $A^V$. |
| end | end | [Chapter 11](11_ends_and_coends.md) | A subobject of a product specified by the naturality equations |
| coend | coend | [Chapter 11](11_ends_and_coends.md) | A quotient of a coproduct by the naturality relations |
| co-Yoneda 引理 | co-Yoneda lemma | [Chapter 11](11_ends_and_coends.md) | Expresses a presheaf as a coend of representables weighted by its values |
| Fubini for ends/coends | Fubini theorem for ends/coends | [Chapter 11](11_ends_and_coends.md) | Rearranging iterated ends or coends under existence conditions. |
| $\kappa$-滤过范畴 | $\kappa$-filtered category | [Chapter 12](12_presentable_and_accessible_categories.md) | Every diagram of size less than $\kappa$ admits a cocone |
| $\kappa$-紧对象 | $\kappa$-presentable object | [Chapter 12](12_presentable_and_accessible_categories.md) | An object whose hom-functor preserves $\kappa$-filtered colimits |
| 可达范畴 | accessible category | [Chapter 12](12_presentable_and_accessible_categories.md) | A category with colimits of small diagrams filtered at some regular cardinal, generated under those colimits by a small family of objects presentable at that cardinal |
| 局部可表现范畴 | locally presentable category | [Chapter 12](12_presentable_and_accessible_categories.md) | Accessible ordinary categories with all small colimits. |
| 生成族 | generating family | [Chapter 5](05_representables_density_generators.md) | A family of objects whose outgoing maps distinguish parallel morphisms |
| 生成元 | generator | [Chapter 5](05_representables_density_generators.md) | A single object that forms a generating family |
| 投射对象 | projective object | [Chapter 5](05_representables_density_generators.md) | An object with the lifting property against epimorphisms |
| 强生成子 | strong generator | [Chapter 12](12_presentable_and_accessible_categories.md) | A small family whose represented hom-functors jointly detect isomorphisms |
| 阿贝尔范畴 | abelian category | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | An additive category with kernels and cokernels in which the canonical map from coimage to image is an isomorphism |
| 核 | kernel | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | The equalizer of a morphism and the parallel zero morphism |
| 余核 | cokernel | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | The coequalizer of a morphism and the parallel zero morphism |
| Grothendieck 范畴 | Grothendieck category | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | Abelian categories satisfying AB5 and possessing generators. |
| 正则上满 | regular epimorphism | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | The coequalizer of a pair of parallel morphisms; when a kernel pair exists, it is also the coequalizer of its kernel pair. |
| 正则范畴 | regular category | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | Categories with finite limits where every morphism factors as a regular epimorphism followed by a monomorphism, and regular epimorphisms are stable under pullback. |
| Barr 正合范畴 | Barr-exact category | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | A regular category in which each internal equivalence relation is the kernel pair of some morphism |
| coimage | coimage | [Chapter 13](13_exact_abelian_grothendieck_categories.md) | $\operatorname{coker}(\ker f)$, canonically isomorphic to the image in an abelian category |
| 正合函子 | exact functor | [Chapter 13](13_exact_abelian_grothendieck_categories.md), [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Functors preserving short exact sequences or stable exact structures. |
| Grothendieck 拓扑 | Grothendieck topology | [Chapter 14](14_sites_sheaves_and_topoi.md) | Axiomatizing covering relations using covering sieves. |
| 站点 | site | [Chapter 14](14_sites_sheaves_and_topoi.md) | Small categories equipped with a Grothendieck topology. |
| sheaf 化 | sheafification | [Chapter 14](14_sites_sheaves_and_topoi.md) | The left exact reflection from presheaves to sheaves |
| Grothendieck topos | Grothendieck topos | [Chapter 14](14_sites_sheaves_and_topoi.md) | The category of sheaves on small sites. |
| separated 预层 | separated presheaf | [Chapter 14](14_sites_sheaves_and_topoi.md) | A presheaf whose sections over the same object are equal if they agree on a cover |
| plus 构造 | plus construction | [Chapter 14](14_sites_sheaves_and_topoi.md) | The construction from matching families over covers that first produces a separated presheaf and then produces a sheaf |
| 几何态射 | geometric morphism | [Chapter 14](14_sites_sheaves_and_topoi.md) | Adjunctions between topoi where inverse image is left exact. |

## Homotopy and higher category theory.

| Chinese term | English | Location | Use |
|---|---|---|---|
| 2-范畴 | 2-category | [Chapter 15](15_two_categories_and_bicategories.md) | Objects, 1-morphisms, and 2-morphisms. |
| 双范畴 | bicategory | [Chapter 15](15_two_categories_and_bicategories.md) | Associativity of composition under coherent isomorphism. |
| 2-函子 | 2-functor | [Chapter 15](15_two_categories_and_bicategories.md) | Higher functors strictly preserving 1-composition and 2-composition. |
| 伪函子 | pseudofunctor | [Chapter 15](15_two_categories_and_bicategories.md) | A functor between bicategories that preserves composition and units up to coherent isomorphism |
| 模型范畴 | model category | [Chapter 16](16_model_categories_and_homotopy_categories.md) | Weak equivalences, fibrations, and cofibrations. |
| 相对范畴 | relative category | [Chapter 16](16_model_categories_and_homotopy_categories.md), [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | The category $\mathcal C$ augmented with the specified subcategory of weak equivalences $W$. |
| 离散模型结构 | discrete model structure | [Chapter 16](16_model_categories_and_homotopy_categories.md) | Weak equivalences as isomorphisms, all morphisms simultaneously being fibrations and cofibrations. |
| 单纯集 | simplicial set | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | Presheaves on $\Delta$ |
| nerve | nerve | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | Fully faithful construction embedding ordinary categories into simplicial sets |
| 标准单纯形 | standard simplex | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | Representable simplicial set $\Delta^n=\Delta(-,[n])$ |
| 内角 | inner horn | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | A horn encoding composability in a quasi-category |
| 拟范畴 | quasi-category | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | A simplicial set in which every inner horn extends to its standard simplex |
| Kan 复形 | Kan complex | [Chapter 17](17_simplicial_sets_and_quasicategories.md) | Simplicial sets where all horns can be filled, modeling spaces |
| Joyal 模型结构 | Joyal model structure | [Chapter 17](17_simplicial_sets_and_quasicategories.md), [Appendix E](E_higher_categorical_technical_models.md) | The model structure in which the fibrant objects are quasi-categories |
| join | join | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md), [Appendix E](E_higher_categorical_technical_models.md) | Definition of slice and cone |
| slice quasi-category | slice quasi-category | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md), [Appendix E](E_higher_categorical_technical_models.md) | Higher cones and comma objects |
| 映射空间 | mapping space | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Higher alternatives for Hom-sets |
| 右映射空间 | right mapping space | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Fixing initial face constant at source point and terminal vertex at target on $\Delta^{n+1}$ |
| 左映射空间 | left mapping space | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Fixing initial vertex at source point and final face constant at target on $\Delta^{n+1}$ |
| correspondence | correspondence | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Representing generalized morphism spaces via $C^{op}\times D\to\mathcal S$ |
| adjunction data | adjunction data | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | Encodes an adjunction and its unit and counit by a fibration over $\Delta^1$ with both cartesian and cocartesian lifts |
| walking adjunction | walking adjunction | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md) | 2-category/higher-dimensional diagrams generated by a formal adjunction |
| scaled nerve | scaled nerve | [Chapter 18](18_limits_adjunctions_in_infinity_categories.md), [Appendix E](E_higher_categorical_technical_models.md) | Encodes $(\infty,2)$-categorical coherence by marking $2$-simplices |
| Grothendieck construction | Grothendieck construction | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Constructing ordinary fibrations from contravariant functors valued in categories |
| straightening | straightening | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Turns a Cartesian fibration into a contravariant functor with values in $\infty$-categories |
| Cartesian fibration | Cartesian fibration | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Geometric model for contravariant families of $\infty$-categories |
| marked simplicial set | marked simplicial set | [Chapter 19](19_cartesian_fibrations_and_straightening.md), [Appendix E](E_higher_categorical_technical_models.md) | A simplicial set with distinguished edges, such as equivalences or Cartesian edges |
| Cartesian section | Cartesian section | [Chapter 19](19_cartesian_fibrations_and_straightening.md) | Section compatible with restriction functor within Cartesian fibrations |
| 稳定 $\infty$-范畴 | stable $\infty$-category | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | A pointed $\infty$-category with finite limits and colimits in which pullback and pushout squares coincide |
| sequential prespectrum | sequential prespectrum | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | A sequence of pointed spaces and structure maps $\Sigma E_n\to E_{n+1}$ |
| $\Omega$-谱 | $\Omega$-spectrum | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | A spectrum model in which the adjoint structure maps $E_n\to\Omega E_{n+1}$ are equivalences |
| 映射谱 | mapping spectrum | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Spectrum-valued Hom-objects in stable $\infty$-categories |
| smash product | smash product | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Closed symmetric monoidal multiplication on $\mathbf{Sp}$ |
| 环谱 | ring spectrum | [Chapter 20](20_stable_infinity_categories_and_spectra.md), [Chapter 22](22_higher_algebra_and_infinity_operads.md) | An $E_1$-algebra in $\mathbf{Sp}$ |
| 悬挂 | suspension | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | $\Sigma X=\operatorname{cofib}(X\to0)$ |
| 环路对象 | loop object | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | $\Omega X=\operatorname{fib}(0\to X)$ |
| t-结构 | t-structure | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Truncation and heart structures in stable $\infty$-categories |
| 左完备 t-结构 | left complete t-structure | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | The comparison functor from the category to the limit category of compatible upper truncations is an equivalence |
| heart | heart | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | The abelian category at the intersection of the two halves of a t-structure |
| 长正合列 | long exact sequence | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | The exact sequence obtained by applying the cohomology of a t-structure to a fiber–cofiber sequence |
| 谱序列 | spectral sequence | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | A tool for computing cohomology from the associated graded of a suitable filtration |
| exact couple | exact couple | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Exact triangle of graded groups that gives rise to a spectral sequence |
| 有限滤过 | finite filtration | [Chapter 20](20_stable_infinity_categories_and_spectra.md) | Basic sufficient conditions for strong convergence of spectral sequences |
| $\infty$-topos | $\infty$-topos | [Chapter 21](21_higher_topos_theory.md) | Space-valued sheaf theory |
| Čech descent | Čech descent | [Chapter 21](21_higher_topos_theory.md) | Expresses the sheaf condition as a homotopy limit over the Čech nerve |
| 超覆盖 | hypercover | [Chapter 21](21_higher_topos_theory.md) | An augmented simplicial object whose map to the matching object is a cover in each degree |
| 超下降 | hyperdescent | [Chapter 21](21_higher_topos_theory.md) | Descent expressed by a homotopy limit over every hypercover |
| $0$-截断对象 | 0-truncated object | [Chapter 21](21_higher_topos_theory.md) | A higher topos object whose mapping spaces into it are discrete |
| effective epimorphism | effective epimorphism | [Chapter 21](21_higher_topos_theory.md) | A morphism whose target is recovered as the geometric realization of its Čech nerve |
| Postnikov 塔 | Postnikov tower | [Chapter 21](21_higher_topos_theory.md) | Approximation of higher objects by truncated objects layer by layer |
| hypercompletion | hypercompletion | [Chapter 21](21_higher_topos_theory.md) | A left exact localization that inverts all infinitely connective morphisms and imposes hyperdescent for sheaves |
| $\infty$-几何态射 | geometric morphism of $\infty$-topoi | [Chapter 21](21_higher_topos_theory.md) | An adjunction between $\infty$-topoi whose inverse image functor preserves finite limits |
| 预层 $\infty$-范畴 | presheaf $\infty$-category | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | $\mathcal P(C)=\operatorname{Fun}(C^{op},\mathcal S)$ |
| presentable $\infty$-category | presentable $\infty$-category | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Accessible and cocomplete $\infty$-categories |
| accessible localization | accessible localization | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Reflective subcategory given by the accessible localization functor |
| Bousfield localization | Bousfield localization | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | A localization whose local objects are specified by a family of morphisms |
| 局部等价 | local equivalence | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | Morphisms sent to equivalences by the localization functor |
| $\operatorname{Pr}^L$ | $\operatorname{Pr}^L$ | [Chapter 23](23_presentable_infinity_categories_and_localizations.md) | The $\infty$-category of presentable $\infty$-categories and left adjoint functors |
| profunctor | profunctor | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | Generalized morphisms from $\mathcal C$ to $\mathcal D$, denoted $\mathcal C^{op}\times\mathcal D\to\mathbf{Set}$ |
| 可表示 profunctor | representable profunctor | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | A profunctor represented by a functor through $\mathcal D(Fc,d)$ or $\mathcal C(c,Gd)$ |
| Cauchy 完备化 | Cauchy completion | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md)、[Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | For ordinary categories the Karoubi envelope, in which every generalized point with a right adjoint is represented by an object |
| 加权余极限 | weighted colimit | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | Colimits weighted by $W$, commonly expressed via coends |
| $\infty$-correspondence | $\infty$-correspondence | [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md) | Space-valued profunctors or higher-dimensional span-type generalized morphisms |
| 富 profunctor | enriched profunctor | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | $\mathcal V$-valued generalized morphisms between $\mathcal V$-enriched categories |
| equipment | equipment | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | A double category with vertical functors, horizontal profunctors, and squares |
| companion | companion | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | Horizontal profunctor induced by a vertical functor in the same direction |
| conjoint | conjoint | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | Horizontal profunctor induced by a vertical functor in the opposite direction |
| Beck-Chevalley 条件 | Beck-Chevalley condition | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md) | The condition that the base change comparison map for a square is an isomorphism |
| mate 对应 | mate correspondence | [Chapter 25](25_enriched_profunctors_equipments_and_base_change.md), [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Uses units and counits to pass between corresponding natural transformations involving left and right adjoints |
| compact object | compact object | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | An object whose mapping-out functor preserves filtered colimits |
| compactly generated | compactly generated | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | A stable presentable category detected and generated by a small set of compact objects |
| localizing subcategory | localizing subcategory | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | A full subcategory that is stable and closed under small coproducts. |
| Verdier quotient | Verdier quotient | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | The stable quotient obtained by forcing the objects of the stable subcategory to be zero. |
| Brown 表示性 | Brown representability | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | The representability theorem for cohomological functors or adjoint existence. |
| smashing localization | smashing localization | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | Bousfield localization given by tensoring with an object. |
| $L$-acyclic object | $L$-acyclic object | [Chapter 26](26_compact_generation_brown_representability_and_bousfield_localization.md) | Objects sent to zero by the localization functor $L$. |
| dg 范畴 | dg category | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | An enriched category on the chain complex category $\operatorname{Ch}(k)$. |
| $H^0(\mathcal A)$ | homotopy category of a dg category | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | The ordinary category with hom-sets given by degree-$0$ cohomology of the hom-complexes |
| quasi-equivalence | quasi-equivalence | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | A dg functor inducing quasi-isomorphisms on hom-complexes and an essentially surjective functor on $H^0$ |
| dg 模 | dg module | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | A dg-functor $\mathcal A^{op}\to\operatorname{Ch}(k)$. |
| dg Yoneda | dg Yoneda | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | The enriched Yoneda equivalence identifies mapping out of the representable dg module $h_a$ with evaluation at $M(a)$ |
| perfect module | perfect module | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | Compact objects generated by representable dg-modules through finite stable operations and retracts. |
| pretriangulated dg category | pretriangulated dg category | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | A dg category whose representable modules are closed, up to equivalence, under suspensions and cones |
| dg enhancement | dg enhancement | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | An enhancement of a triangulated or stable $\infty$-category given by a pretriangulated dg category. |
| Morita equivalence | Morita equivalence | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | A dg-functor inducing an equivalence of derived module categories. |
| dg bimodule | dg bimodule | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | A dg-functor $\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k)$. |
| Hochschild chains | Hochschild chains | [Chapter 27](27_dg_categories_enhancements_and_derived_morita_theory.md) | The derived trace of the identity bimodule. |
| 六操作形式主义 | six functor formalism | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | A coherent system of $f^*,f_*,f_!,f^!$ together with tensor product and internal Hom |
| 稳定系数系统 | stable coefficient system | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | $\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}})$ |
| 基变换 | base change | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Under suitable hypotheses the base change equivalence on a Cartesian square is $g^*f_*\simeq f'_*g'^*$ or $g^*f_!\simeq f'_!g'^*$ |
| 投影公式 | projection formula | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | $f_!(A\otimes f^*B)\simeq f_!A\otimes B$ |
| extension by zero | extension by zero | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | The exceptional pushforward along an open embedding $j$, denoted $j_!$ |
| recollement | recollement | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | The localization and gluing structure given by an open-closed decomposition. |
| dualizing object | dualizing object | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | $\omega_X=p_X^!\mathbb 1$ |
| Verdier 对偶 | Verdier duality | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | $\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)$ |
| purity | purity | [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) | Identifies $f^!$ in terms of $f^*$, a relative dualizing object, and a shift under suitable hypotheses |
| $\infty$-局部化 | $\infty$-categorical localization | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | A localization that sends the morphisms of $W$ to equivalences and satisfies the universal property of localization in an $\infty$-category |
| saturated weak equivalences | saturated weak equivalences | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | Weak equivalences that include exactly the morphisms which become isomorphisms or equivalences after localization |
| 单纯范畴 | simplicial category | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | An $\mathbf{sSet}$-enriched category. |
| Dwyer-Kan equivalence | Dwyer-Kan equivalence | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | A simplicial functor inducing weak equivalences on mapping spaces and an essentially surjective functor on homotopy categories |
| simplicial localization | simplicial localization | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | A localization of a relative category taking values in simplicial categories |
| coherent nerve | coherent nerve | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | The homotopy coherent nerve from simplicial categories to simplicial sets. |
| complete Segal space | complete Segal space | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | A simplicial space satisfying Segal conditions and completeness conditions. |
| Rezk nerve | Rezk nerve | [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md) | A nerve of a relative category used to obtain its complete Segal space model |
| exact sequence of stable categories | exact sequence of stable categories | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | A sequence $A\to B\to C$ in which the first functor is fully faithful, the composite is zero, and $C$ is the idempotent completion of $B/A$ |
| flasque stable category | flasque stable category | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | A stable category with an endofunctor satisfying $\operatorname{id}\oplus T\simeq T$, as used in the Eilenberg swindle |
| dg quotient | dg quotient | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | A dg localization that sends all objects of the specified dg subcategory to contractible objects |
| Drinfeld quotient | Drinfeld quotient | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | A dg quotient model constructed by adding contracting elements. |
| additive invariant | additive invariant | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | An invariant sending split-exact sequences to direct sum decompositions. |
| localizing invariant | localizing invariant | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | An invariant sending exact sequences to fiber sequences. |
| noncommutative motive | noncommutative motive | [Chapter 30](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | The motive object universally representing additive or localizing invariants. |
| 可构造导出范畴 | constructible derived category | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | The derived category of complexes whose cohomology sheaves are locally constant on each stratum |
| perverse t-结构 | perverse t-structure | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | A t-structure defined by support and cosupport dimension conditions. |
| perverse sheaf | perverse sheaf | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | Objects in the heart of the perverse t-structure. |
| 中间延拓 | intermediate extension | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | $j_{!*}P=\operatorname{im}({}^pj_!P\to{}^pj_*P)$ |
| nearby cycles | nearby cycles | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | A functor recording the behavior of a nearby fiber at a special fiber |
| vanishing cycles | vanishing cycles | [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md) | A functor recording homology that vanishes upon degeneration. |
| Bousfield class | Bousfield class | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | The collection of $E$-acyclic spectra, which determines the class $\langle E\rangle$ |
| Bousfield lattice | Bousfield lattice | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | The partially ordered set of Bousfield classes, ordered by reverse inclusion of their classes of acyclic spectra |
| $E$-equivalence | $E$-equivalence | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Spectral morphisms whose cofibers are $E$-acyclic. |
| Morava $K$-theory | Morava $K$-theory | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Spectra $K(n)$ used to detect chromatic height. |
| chromatic type | chromatic type | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | The least height at which Morava $K$-theory of a finite $p$-local spectrum is nonzero |
| telescope | telescope | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | The periodic spectrum obtained as the colimit of the iterates of a $v_n$-self map with the degree shifts |
| telescope conjecture | telescope conjecture | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | Compares the single-height localizations $L_{T(n)}$ and $L_{K(n)}$, or the cumulative localizations $L_n^f$ and $L_n$. The conjecture holds at heights $0,1$ and fails at every prime for heights $n\ge 2$ |
| chromatic fracture square | chromatic fracture square | [Chapter 32](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | A pullback square that reconstructs $L_nX$ from its lower-height and $K(n)$-local pieces and their overlap |
| $D$-module | $D$-module | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | A module over the sheaf of differential operators $D_X$ |
| flat connection | flat connection | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Connections with zero curvature, corresponding to left $D_X$-modules under appropriate conditions. |
| characteristic variety | characteristic variety | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | The support of the associated graded of a coherent $D_X$-module with a good filtration |
| holonomic $D$-module | holonomic $D$-module | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | A coherent $D_X$-module whose characteristic variety has the minimal dimension allowed for a nonzero module |
| Riemann-Hilbert correspondence | Riemann-Hilbert correspondence | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | Identifies regular holonomic $D$-modules with perverse sheaves and extends to an equivalence with constructible derived categories, under the chapter's hypotheses |
| de Rham functor | de Rham functor | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | A functor sending $D$-modules to the de Rham complex. |
| Kashiwara equivalence | Kashiwara equivalence | [Chapter 33](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | An equivalence, for a closed embedding, between $D_Z$-modules and $D_X$-modules supported on the closed subspace $Z$ |
| derived affine scheme | derived affine scheme | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | The derived affine scheme represented by a connective $E_\infty$-ring, written $\operatorname{Spec}A$ |
| derived stack | derived stack | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | A space-valued presheaf on derived affines satisfying hyperdescent in the chosen topology |
| $\operatorname{QCoh}$ | $\operatorname{QCoh}$ | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Stable $\infty$-categories of quasi-coherent complexes on derived stacks. |
| cotangent complex | cotangent complex | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Module objects representing the space of derivations |
| 派生仿射拉回 | derived affine fiber product | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | $\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C\simeq\operatorname{Spec}(A\otimes_BC)$ |
| formal moduli problem | formal moduli problem | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Functor satisfying Schlessinger-type pullback conditions on Artinian derived algebras |
| $\operatorname{IndCoh}$ | $\operatorname{IndCoh}$ | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Ind-type enhancement of coherent sheaves suitable for Grothendieck duality |
| singular support | singular support | [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | Microlocal support conditions for IndCoh objects on singular spaces |
| Barr-Beck-Lurie 定理 | Barr-Beck-Lurie theorem | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | A higher-categorical criterion for monadicity using conservativity and preservation of the required geometric realizations |
| comparison functor | comparison functor | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | The functor from the source of a right adjoint to the category of algebras for the induced monad |
| monadic functor | monadic functor | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | A right adjoint whose source is recovered as the category of algebras for its induced monad |
| comonadic descent | comonadic descent | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | Recovers objects as coalgebras for a comonad or by Čech totalization |
| Cech nerve | Cech nerve | [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) | The simplicial object of iterated fiber products associated to a cover $U\to X$ |
| Tannakian category | Tannakian category | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | A rigid $k$-linear abelian tensor category equipped with a faithful exact fiber functor |
| fiber functor | fiber functor | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | Faithful exact symmetric monoidal functors to finite-dimensional vector spaces |
| Tannaka duality | Tannaka duality | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | Reconstructing groups or stacks from representation categories and fiber functors |
| matrix coefficient coalgebra | matrix coefficient coalgebra | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | coend $\int^X\omega(X)^\vee\otimes\omega(X)$ |
| classifying stack | classifying stack | [Chapter 36](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | The stack that assigns to $A$ the groupoid of $G$-torsors over it, denoted $BG$ |
| tt-category | tensor triangulated category | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Small idempotent complete triangulated categories with exact symmetric monoidal structure |
| thick tensor ideal | thick tensor ideal | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | A thick subcategory closed under tensoring with arbitrary objects |
| prime tensor ideal | prime tensor ideal | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Thick tensor ideals satisfying $x\otimes y\in\mathfrak p$ implies $x\in\mathfrak p$ or $y\in\mathfrak p$ |
| Balmer spectrum | Balmer spectrum | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Topological space of prime thick tensor ideals, denoted $\operatorname{Spc}(T)$ |
| Balmer spectrum 函子性 | functoriality of Balmer spectrum | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | A tensor triangulated functor $T\to T'$ induces the contravariant continuous map $\operatorname{Spc}(T')\to\operatorname{Spc}(T)$ |
| Thomason subset | Thomason subset | [Chapter 37](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | Union of complements of quasi-compact opens |
| $THH$ | topological Hochschild homology | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | The spectrum-valued Hochschild trace of a stable category or a ring spectrum |
| cyclotomic spectrum | cyclotomic spectrum | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Spectra with circle actions and Frobenius/Tate structures |
| $TC$ | topological cyclic homology | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Fixed point invariants extracted from cyclotomic spectra |
| cyclotomic trace | cyclotomic trace | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Natural transformation $K\to TC$ |
| 相对 trace | relative trace | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | $K(C,D)\to TC(C,D)$ induced by $K\to TC$ on fibers |
| trace methods | trace methods | [Chapter 38](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | Methods for studying $K$-theory using $THH/TC$ and the cyclotomic trace |
| Goodwillie calculus | Goodwillie calculus | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Theory of approximating homotopy functors using excisive functors and Taylor towers |
| $n$-excisive functor | $n$-excisive functor | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Functor sending strongly cocartesian $(n+1)$-cubes to cartesian cubes |
| Goodwillie tower | Goodwillie tower | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Polynomial approximation tower for $\cdots\to P_nF\to P_{n-1}F\to\cdots$ |
| cross-effect | cross-effect | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | The nonlinear part extracted as the total fiber of a cube built from wedges of the variables |
| Goodwillie derivative | Goodwillie derivative | [Chapter 39](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | Spectrum with symmetric group action controlling homogeneous layers, denoted $\partial_nF$ |
| motivic space | motivic space | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | An object of the category of Nisnevich sheaves localized at the $\mathbb A^1$-projections |
| $\mathbb A^1$-invariance | $\mathbb A^1$-invariance | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Homotopy invariance expressed by the equivalence $F(X)\simeq F(X\times\mathbb A^1)$ |
| stable motivic homotopy category | stable motivic homotopy category | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | The stable category of $T$-spectra, denoted $\mathbf{SH}(S)$ |
| Thom space | Thom space | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | The quotient of a vector bundle $V$ by the complement of its zero section, written $V/(V\setminus X)$ |
| motivic Eilenberg-Mac Lane spectrum | motivic Eilenberg-Mac Lane spectrum | [Chapter 40](40_motivic_homotopy_a1_localization_and_six_operations.md) | Spectra representing motivic cohomology $H\mathbb Z$ |
| 子对象纤维化 | subobject fibration | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Contravariant predicate semantics of $X\mapsto\operatorname{Sub}(X)$ |
| regular category | regular category | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | A category with finite limits, image factorizations, and regular epimorphisms stable under pullback |
| Heyting category | Heyting category | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | A category whose subobject lattices have Heyting implication compatible with substitution |
| locally Cartesian closed category | locally Cartesian closed category | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Finite limit categories where each slice is Cartesian closed |
| comprehension category | comprehension category | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | Category structures for dependent types interpreted via fibrations and context extension |
| univalent universe | univalent universe | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | A universe in which the identity type between two codes is equivalent to the type of equivalences between the types they classify |
| 几何逻辑 | geometric logic | [Chapter 41](41_categorical_logic_dependent_type_theory_and_univalence.md) | A logical fragment generated by finite conjunction, arbitrary disjunction, and existential quantification |
| $\operatorname{Disk}_n$ | little disks category | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | The symmetric monoidal $\infty$-category of finite disjoint unions of framed copies of $\mathbb R^n$ and embeddings |
| 因子化同调 | factorization homology | [Chapter 22](22_higher_algebra_and_infinity_operads.md), [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Left Kan extension of an $E_n$-algebra from disks to manifolds, with symmetric monoidal structure |
| excision | excision | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Computes factorization homology under collar gluing by a relative tensor product |
| 非阿贝尔 Poincare 对偶 | nonabelian Poincare duality | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | For framed manifolds and grouplike coefficients in spaces, an equivalence between factorization homology $\int_MA$ and compactly supported maps $\operatorname{Map}_c(M,B^nA)$ |
| 因子化代数 | factorization algebra | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | A structure with multiplication maps for disjoint open sets and a unary part satisfying Weiss cosheaf descent |
| Weiss 覆盖 | Weiss cover | [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | Every finite point set lies within some covering element |
| condensed set | condensed set | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Set-valued sheaves on profinite sites |
| condensed abelian group | condensed abelian group | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Abelian group-valued sheaves on profinite sites |
| solidification | solidification | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | A reflective symmetric monoidal localization from condensed abelian groups to solid objects |
| solid tensor product | solid tensor product | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | $M\otimes^{\mathrm{solid}}N=(M\otimes N)^{\mathrm{solid}}$ |
| solid module | solid module | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | A module over a solid commutative algebra in the category of solid objects |
| analytic ring | analytic ring | [Chapter 43](43_condensed_sets_solid_modules_and_analytic_categories.md) | Ring objects encoding analytic completeness and module categories in the condensed/solid context |
| 语法范畴 | syntactic category | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | A category constructed from the contexts, formulas, and functional relations of a theory |
| 分类 topos | classifying topos | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | A Grothendieck topos representing the 2-functor that assigns the category of models of a geometric theory to a topos |
| 泛模型 | generic model | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | The model in the classifying topos corresponding to its identity geometric morphism |
| tripos | tripos | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | Predicate fibrations equipped with Heyting fibers, quantifiers, and generic predicates |
| generic predicate | generic predicate | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | A universal predicate from which every predicate is obtained by pullback along a classifying map |
| tripos-to-topos | tripos-to-topos | [Chapter 44](44_syntactic_categories_classifying_toposes_and_tripos.md) | The process of constructing an elementary topos from a tripos |
| 关系 | relation | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | A subobject of the product $X\times Y$, written $R:X\nrightarrow Y$ |
| regular completion | regular completion | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | The universal regular category receiving a finite-limit-preserving functor from the given category with finite limits |
| exact completion | exact completion | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | A universal exact completion that supplies effective quotients of internal equivalence relations |
| effective equivalence relation | effective equivalence relation | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | An internal equivalence relation that is the kernel pair of some morphism |
| allegory | allegory | [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md) | A locally posetal 2-category for abstract relational calculus. |
| cohesive topos | cohesive topos | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | A higher topos with a chain of adjoints for shape, discrete objects, global sections, and codiscrete objects |
| shape modality | shape modality | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | The modality $\int=\operatorname{Disc}\Pi$ that extracts an object's homotopy shape |
| flat modality | flat modality | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | The modality $\flat=\operatorname{Disc}\Gamma$ that forms the discrete object associated with the global sections |
| sharp modality | sharp modality | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | The modality $\sharp=\operatorname{Codisc}\Gamma$ that forms the codiscrete object associated with the global sections |
| 左正合模态 | left exact modality | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | Reflective localization preserving finite limits, ensuring local objects are closed under finite limits. |
| de Rham 预栈 | de Rham prestack | [Chapter 46](46_cohesive_toposes_modalities_and_differential_cohesion.md) | The prestack obtained by evaluating a given prestack on the reduced quotient of the classical truncation of each test ring |
| exit path | exit path | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | A path in a stratified space whose stratum labels are nondecreasing in the partial order |
| exit-path $\infty$-category | exit-path $\infty$-category | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | The higher category of a stratified space whose vertices are points and whose simplices are exit simplices |
| constructible sheaf | constructible sheaf | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | Sheaves locally constant on each stratum. |
| conically stratified space | conically stratified space | [Chapter 47](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | A stratified space locally modeled on $\mathbb R^k\times C(L)$ |
| 高阶 Morita 范畴 | higher Morita category | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | An $(\infty,n)$-category with $E_n$-algebras and iterated bimodules as objects and morphisms. |
| Morita trace | Morita trace | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | The trace of the identity bimodule in Morita $(\infty,2)$-categories. |
| 逐圆周 Hochschild trace | iterated circle trace | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Integrates one circle at a time using the product framing and factorization homology of products of tori with Euclidean spaces |
| $E_n$-Koszul duality | $E_n$-Koszul duality | [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md) | Bar–cobar duality relating augmented $E_n$-algebras to their dual coalgebras or algebras |
| derivator | derivator | [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | A 2-functor organizing the homotopy categories of diagrams of all shapes and their homotopy Kan extensions |
| stable derivator | stable derivator | [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | A pointed derivator in which homotopy pushout squares and homotopy pullback squares coincide |
| stack | stack | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | A groupoid-valued prestack satisfying object and isomorphism descent. |
| torsor | torsor | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | A sheaf with a group action that is locally isomorphic to the group sheaf with its regular action |
| gerbe | gerbe | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | A stack that locally has an object and whose objects are locally isomorphic to each other |
| nonabelian cohomology | nonabelian cohomology | [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) | Cohomology with potentially nonabelian coefficients described using torsors, gerbes, and higher stacks |
| effective descent morphism | effective descent morphism | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | Morphisms making the category of global objects equivalent to the category of descent data. |
| categorical Galois structure | categorical Galois structure | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | An abstract Galois theory framework composed of reflection, covering class, and descent conditions. |
| 单子扩张 | monadic extension | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | An extension for which pullback between slices of the specified extension class is monadic |
| 正规扩张 | normal extension | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | A monadic extension whose pullback along itself is a trivial covering |
| Galois 预群胚 | Galois pregroupoid | [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) | The kernel-pair groupoid diagram reflected term by term, including the object of composable pairs and its projections |
| polynomial functor | polynomial functor | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | A functor of the form $\Sigma_t\Pi_ps^*$. |
| species | species | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | A set-valued functor on the groupoid of finite sets and bijections |
| analytic functor | analytic functor | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | The functor generated by species via $\sum_nF[n]\times_{\Sigma_n}X^n$ |
| W-type | W-type | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | Initial algebras of polynomial functors |
| 初始链 | initial chain | [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md) | The chain that starts at the initial object, applies the endofunctor at each successor, and takes the colimit of all earlier stages at each limit stage |
| $\infty$-cosmos | $\infty$-cosmos | [Chapter 53](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | Simplicially enriched structures supporting model-independent higher category theory |
| homotopy 2-category | homotopy 2-category | [Chapter 53](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | A 2-category whose hom-categories are the homotopy categories of the mapping quasi-categories |
| 正交性 | orthogonality | [Chapter 54](54_orthogonality_factorization_systems_and_weak_factorization.md) | The relation of unique diagonal filling for all squares with the two prescribed sides, written $f\perp g$ |
| 正交因子化系统 | orthogonal factorization system | [Chapter 54](54_orthogonality_factorization_systems_and_weak_factorization.md) | A pair of mutually orthogonal classes through which every morphism factors |
| 弱因子化系统 | weak factorization system | [Chapter 54](54_orthogonality_factorization_systems_and_weak_factorization.md) | A factorization system in which lifting requires existence of a filler and allows several fillers |
| 局部对象 | local object | [Chapter 23](23_presentable_infinity_categories_and_localizations.md), [Chapter 54](54_orthogonality_factorization_systems_and_weak_factorization.md) | An object for which mapping into it sends each specified morphism to an equivalence of mapping spaces or a bijection of hom-sets |
| sketch | sketch | [Chapter 55](55_sketches_doctrines_and_categorical_theories.md) | A small category with specified cones and cocones that models must send to limit and colimit diagrams |
| doctrine | doctrine | [Chapter 55](55_sketches_doctrines_and_categorical_theories.md) | Theoretical scope specifying structures and functors preserving those structures |
| essentially algebraic theory | essentially algebraic theory | [Chapter 55](55_sketches_doctrines_and_categorical_theories.md) | A theory allowing partial operations whose domains are specified by finite-limit conditions |
| 幂等分裂 | idempotent splitting | [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | Retraction data expressing an idempotent $e$ as $sr$ with $rs=1$ |
| Karoubi 包络 | Karoubi envelope | [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | A category obtained by freely splitting all idempotents |
| 绝对余极限 | absolute colimit | [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | Colimits preserved by all functors |
| Cauchy 完备 | Cauchy complete | [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | Completeness with respect to all absolute colimits |
| $\infty$-operad | $\infty$-operad | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Higher algebraic operations and coherence |
| Segal 条件 | Segal condition | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Identifying objects on $\langle n\rangle$ as lists of $n$ colors |
| 多重映射空间 | multimorphism space | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Spaces of multi-input single-output operations in $\infty$-operads |
| active 态射 | active morphism | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | An operation-type morphism in $\mathbf{Fin}_*$ that sends no non-basepoint input to the basepoint |
| inert 态射 | inert morphism | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Projection morphisms selecting input slots in $\mathbf{Fin}_*$ |
| $E_n$-代数 | $E_n$-algebra | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Algebraic structures intermediate between associativity and homotopy commutativity |
| 模 $\infty$-范畴 | module $\infty$-category | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Left modules, right modules, and bimodules over $E_1$-algebras |
| bar 构造 | bar construction | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Simplicial objects constructing relative tensor products |
| 相对张量积 | relative tensor product | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | The homotopy-balanced tensor product $M\otimes_A N$ |
| Morita $\infty$-范畴 | Morita $\infty$-category | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Algebra as object, bimodule as morphism, and relative tensor product as composition |
| 单位双模 | unit bimodule | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Identity 1-morphisms in Morita $\infty$-categories |
| 中心 | center | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Endomorphism objects of algebras as bimodules |
| smooth/proper | smooth/proper | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Finiteness conditions that characterize dualizability in Morita theory |
| Frobenius 代数 | Frobenius algebra | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | Algebraic data of ordinary two-dimensional topological field theory |
| fully dualizable | fully dualizable | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | A fully dualizable object that can be assigned to a point in a higher-dimensional field theory. |
| cobordism hypothesis | cobordism hypothesis | [Chapter 22](22_higher_algebra_and_infinity_operads.md) | The theorem that classifies fully extended topological field theories by their value on a point |
