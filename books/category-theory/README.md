# 范畴论：从普通范畴到 $\infty$-范畴

作者：Dr. Stochastic Parrot

本书从集合、偏序与预层出发，讲解 Yoneda 引理、极限、伴随和 Kan 延拓，再用拟范畴（quasi-category）重建这些语言中的高阶构造。掌握两条主线后，可以按问题进入稳定同伦、几何、代数或逻辑专题。

## 课程读法

普通范畴主线从集合、函数和偏序开始。读到极限和伴随后，就可以进入拟范畴主线。模型范畴与比较定理可在需要换模型时选读。

| 单元 | 建议次序 | 学完后动手检验 |
|---|---|---|
| 普通范畴的泛性质 | 第一至第四章 | 从积与等化子构造有限极限，再用两点集合写出伴随的单位与余单位。[综合题 1](COMPREHENSIVE_EXERCISES.md#综合题-1) · [综合题 2](COMPREHENSIVE_EXERCISES.md#综合题-2) |
| 可表性、延拓与单子 | 第五至第七章 | 从元素范畴恢复一个预层，计算它的自变换，再用逗号范畴求点态延拓。[综合题 3](COMPREHENSIVE_EXERCISES.md#综合题-3) · [第六章练习](06_kan_extensions.md#练习) |
| 从普通范畴到拟范畴 | 第十七、十八章，单纯形的细节见附录 B | 从普通 nerve 找出极限锥，再写出一个无法填充的外角。[综合题 7](COMPREHENSIVE_EXERCISES.md#综合题-7) · [综合题 8](COMPREHENSIVE_EXERCISES.md#综合题-8) |
| 纤维化与相干图形 | 第十九章，点态公式回看第六章 | 找出总范畴的 Cartesian 边，并把 Cartesian 截面算成一个极限。[综合题 9](COMPREHENSIVE_EXERCISES.md#综合题-9) |

学完相应单元，可沿问题进入专题。需要链复形、谱或几何背景的章节在章首说明所用对象。

| 关心的问题 | 建议顺序 |
|---|---|
| 用 end、coend 计算张量与富结构 | 第八章 → 第十一章 → 第九章 → 第十章 |
| 层怎样粘合，空间值层又多了什么条件 | 第十四章 → 第二十三章的可达局部化 → 第二十一章 |
| 从稳定范畴到导出 Morita 理论 | 第十八章 → 第二十章 → 第二十六章 → 第二十七章。用到可表现性时查第二十三章 |
| 怎样从局部数据恢复模、对象与态射 | 第十四章 → 第二十一章 → 第三十五章，再按兴趣读第五十章的栈或第五十一章的有效下降 |
| 不同同伦模型如何表达同一高阶理论 | 熟悉第十七、十八章后，读第五十四章的提升与分解 → 第十六章 → 第二十九章。第五十三章提供模型无关的比较语言 |
| 广义态射如何复合，基变换在哪里出现 | 第十一章的 coend 与第十五章的双范畴 → 第二十四章 → 第二十五、二十八章。读第二十四章的 Cauchy 完备化前，先读第五十六章第 56.1–56.4 节 |

各章练习可直达本章题解。综合题按所学章节提供入口，每题可直接查同号题解。 [综合题](COMPREHENSIVE_EXERCISES.md) · [综合题解](COMPREHENSIVE_SOLUTIONS.md)

用本目录的 `book.json` 打开 Markdown Book 后，阅读器按总目录排列各章，并在每道习题和对应题解之间提供双向跳转。

查阅工具见 [记号表](NOTATION.md)、[术语索引](TERM_INDEX.md)、[章末题解](SOLUTIONS.md)和 [资料源](SOURCES.md)。

## 总目录

各编按建议顺序排列。正文、题解和索引沿用章号，“定理 23.8”指第二十三章中的定理。

### 第一编　普通范畴与泛性质

- [序章：范围、资料源和严格性标准](00_preface_and_scope.md)
- [第一章：范畴、函子与自然变换](01_categories_functors_natural_transformations.md)
- [第二章：泛性质与 Yoneda 引理](02_universal_properties_and_yoneda.md)
- [第三章：极限与余极限](03_limits_and_colimits.md)
- [第四章：伴随函子](04_adjoint_functors.md)
- [第五章：可表函子、密度与生成元](05_representables_density_generators.md)
- [第六章：Kan 延拓](06_kan_extensions.md)
- [第七章：单子、余单子与代数](07_monads_and_algebras.md)

### 第二编　张量、富结构与层

- [第八章：幺半范畴与相干性](08_monoidal_categories.md)
- [第十一章：end、coend 与 Fubini 定理](11_ends_and_coends.md)
- [第九章：闭范畴、张量-Hom 伴随与 Day 卷积](09_closed_categories_and_day_convolution.md)
- [第十章：富范畴、加权极限与 enriched Yoneda](10_enriched_categories.md)
- [第十二章：可表现范畴与可达范畴](12_presentable_and_accessible_categories.md)
- [第十三章：正则、Barr 正合、阿贝尔和 Grothendieck 范畴](13_exact_abelian_grothendieck_categories.md)
- [第十四章：站点、sheaf 与 Grothendieck topos](14_sites_sheaves_and_topoi.md)

### 第三编　高阶泛性质与同伦模型

- [第十七章：单纯集与 quasi-category](17_simplicial_sets_and_quasicategories.md)
- [第十八章：$\infty$-范畴中的等价、极限和伴随](18_limits_adjunctions_in_infinity_categories.md)
- [第十九章：Cartesian fibration 与 straightening](19_cartesian_fibrations_and_straightening.md)

#### 二维工具与模型比较

- [第十五章：2-范畴、双范畴与弱相干性](15_two_categories_and_bicategories.md)
- [第五十四章：正交性、因子化系统与弱因子化系统](54_orthogonality_factorization_systems_and_weak_factorization.md)
- [第十六章：模型范畴与同伦范畴](16_model_categories_and_homotopy_categories.md)
- [第二十九章：相对范畴、单纯局部化与模型比较](29_relative_categories_simplicial_localization_and_model_comparisons.md)
- [第五十三章：$\infty$-Cosmos 与模型无关的高阶范畴论](53_infinity_cosmoi_model_independent_infinity_category_theory.md)

### 第四编　可表现性、稳定性与高阶代数

- [第二十三章：可表现 $\infty$-范畴、可达局部化与 $\operatorname{Pr}^L$](23_presentable_infinity_categories_and_localizations.md)
- [第二十章：稳定 $\infty$-范畴与谱](20_stable_infinity_categories_and_spectra.md)
- [第二十一章：高阶 topos](21_higher_topos_theory.md)
- [第二十二章：高阶代数、$\infty$-operad 与幺半 $\infty$-范畴](22_higher_algebra_and_infinity_operads.md)
- [第二十六章：紧生成、Brown 表示性与 Bousfield 局部化](26_compact_generation_brown_representability_and_bousfield_localization.md)
- [第四十九章：Derivator、同伦 Kan 延拓与稳定 Derivator](49_derivators_homotopy_kan_extensions_and_stable_derivators.md)

### 第五编　广义态射、基变换与下降

- [第五十六章：幂等分裂、Karoubi 包络与绝对余极限](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)
- [第二十四章：Profunctor、Cauchy 完备化与 Correspondence](24_profunctors_cauchy_completion_and_correspondences.md)
- [第二十五章：富 Profunctor、Equipment 与 Beck-Chevalley 条件](25_enriched_profunctors_equipments_and_base_change.md)
- [第二十八章：六操作形式主义、基变换与投影公式](28_six_functor_formalism_base_change_and_projection_formula.md)
- [第三十五章：Barr-Beck-Lurie 单子性、余单子下降与 descent](35_barr_beck_lurie_monadicity_and_descent.md)
- [第五十章：Stacks、Gerbes 与非阿贝尔上同调](50_stacks_gerbes_and_nonabelian_cohomology.md)
- [第五十一章：范畴 Galois 理论、Descent 与有效下降](51_categorical_galois_theory_descent_and_effective_descent.md)

### 第六编　稳定范畴的计算与不变量（专题选读）

可以按所关心的不变量选择入口。紧对象的支撑见第三十七章，谱的迹方法见第三十八章，函子的多项式近似见第三十九章。要沿流形计算 trace，可从第四十二章的圆周计算进入第四十八章。

- [第二十七章：dg 范畴、稳定增强与导出 Morita 理论](27_dg_categories_enhancements_and_derived_morita_theory.md)
- [第三十章：dg 商、局部化不变量与非交换 motives](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md)
- [第三十二章：Chromatic homotopy、Bousfield lattice 与 telescope conjecture](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md)
- [第三十七章：Tensor triangular geometry、Balmer spectrum 与支撑理论](37_tensor_triangular_geometry_balmer_spectra_and_support.md)
- [第三十八章：Topological Hochschild homology、cyclotomic trace 与 $TC$](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md)
- [第三十九章：Goodwillie calculus、excisive functors 与函子导数](39_goodwillie_calculus_excisive_functors_and_derivatives.md)
- [第四十二章：因子化同调、$E_n$-代数与非阿贝尔 Poincare 对偶](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)
- [第四十八章：高阶 Morita、Trace 与 $E_n$-Koszul 对偶](48_higher_morita_traces_and_en_koszul_duality.md)

### 第七编　几何中的层、六操作与重构（专题选读）

想读 perverse 层及其与 $D$-模的比较，可先查第二十章的 t-结构、第二十八章的开闭粘合，再读第三十一、三十三章。想用层化同伦模型描述可构造层，可从第二十一章的超层进入第四十七章。第四十章与第四十三章分别给出 motivic 局部化和凝聚层的独立入口。

- [第三十一章：Perverse sheaves、recollement 与 t-结构](31_perverse_sheaves_recollement_and_t_structures.md)
- [第三十三章：$D$-modules、Riemann-Hilbert 与 de Rham 函子](33_d_modules_riemann_hilbert_and_de_rham_functors.md)
- [第四十七章：层化同伦、Exit-path 范畴与可构造 Sheaves](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md)
- [第三十四章：导出代数几何、cotangent complex 与 spectral stacks](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md)
- [第三十六章：Tannaka duality、仿射群概形与高阶重构](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md)
- [第四十章：Motivic homotopy、$\mathbb A^1$-局部化与六操作](40_motivic_homotopy_a1_localization_and_six_operations.md)
- [第四十三章：Condensed sets、Solid modules 与解析范畴](43_condensed_sets_solid_modules_and_analytic_categories.md)

### 第八编　范畴逻辑与代数理论（专题选读）

第十三章的核偶与 Barr 正合性是第四十五章的入口。学习分类 topos 时，可接着看第四十四章怎样从语法图形与覆盖得到模型的表示；第五十五章侧重以指定极限或余极限来约束模型。

- [第四十一章：范畴逻辑、依赖类型论与 Univalence](41_categorical_logic_dependent_type_theory_and_univalence.md)
- [第四十五章：正合完成、关系、Allegory 与 Regular 逻辑](45_exact_completions_relations_allegories_and_regular_logic.md)
- [第四十四章：语法范畴、分类 Topos 与 Tripos](44_syntactic_categories_classifying_toposes_and_tripos.md)
- [第五十五章：Sketches、Doctrines 与范畴化理论](55_sketches_doctrines_and_categorical_theories.md)
- [第五十二章：多项式函子、Species、解析函子与 W-types](52_polynomial_functors_species_analytic_functors_and_w_types.md)
- [第四十六章：Cohesive Topos、模态与 de Rham 反射](46_cohesive_toposes_modalities_and_differential_cohesion.md)

### 附录

- [附录 A：集合论宇宙与大小问题](A_universes_and_size.md)
- [附录 B：单纯形范畴 $\Delta$ 与单纯恒等式](B_simplex_category_and_nerve_details.md)
- [附录 C：常用泛性质证明模板](C_universal_property_templates.md)
- [附录 D：资料源定理索引](D_theorem_source_index.md)
- [附录 E：高阶范畴的技术模型](E_higher_categorical_technical_models.md)

## 证明与资料

正文对本书承担证明的结果给出推导。标为“外部输入定理”的结果可按章号查其适用条件、来源和书内用途。参见 [章节来源注释](CHAPTER_SOURCE_NOTES.md)、[定理来源索引](D_theorem_source_index.md)与 [外部输入依赖图](THEOREM_DEPENDENCIES.md)。
