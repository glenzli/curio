# 外部输入定理依赖图

本文档列出本书当前版本中明确作为外部输入使用的大型定理、来源和下游影响。若将来要把某个外部输入改为书内证明，应先在这里修改依赖状态。

## 依赖分级

- **核心依赖**：后续章节直接使用，若移除会改变正文结论。
- **结构依赖**：用于说明理论全貌或相干性，移除后正文仍可保留定义但会弱化结构。
- **背景依赖**：用于定位理论，不直接参与书内证明。

## 元理论假设（不编号为外部定理）

| 编号 | 假设 | 位置 | 来源/口径 | 下游影响 |
|---|---|---|---|---|
| META-01 | 存在 $\mathcal U\in\mathcal V\in\mathcal W$ 三个嵌套 Grothendieck universes | [附录 A](A_universes_and_size.md) | SGA 4, Exposé I；本书作为元理论假设 | 全书的 Hom、Nat、函子范畴、预层、逗号图形及“小极限”层级 |
| META-02 | 对 $\mathcal V$-小族使用选择公理 | [附录 A](A_universes_and_size.md), [第一章](01_categories_functors_natural_transformations.md), [第四章](04_adjoint_functors.md) | 通常集合论选择公理；不假设全局选择 | 从完全忠实且本质满构造拟逆；从逐对象存在的泛箭头选择左伴随对象值 |

这两项控制对象和选择的元语言，不作为正文中已经证明或从外部引用的数学定理。超出 $\mathcal V$ 的对象真类不在 META-02 的结论范围内。

## 普通与结构性范畴论

| 编号 | 外部输入 | 位置 | 分级 | 主要来源 | 下游影响 |
|---|---|---|---|---|---|
| EXT-01 | Beck 单子性定理 | [第七章](07_monads_and_algebras.md) | 结构依赖 | Mac Lane, Borceux, Riehl | 单子理论与代数范畴恢复 |
| EXT-02 | Mac Lane 相干性定理 | [第八章](08_monoidal_categories.md) | 核心依赖 | Mac Lane 第 2 版，§VII.2 和 §XI.3 | 幺半范畴中省略括号、Day 卷积相干性 |
| EXT-03 | Day 卷积完整相干性 | [第九章](09_closed_categories_and_day_convolution.md) | 结构依赖 | Day，§3 式 (3.1) 与定理 3.3 | 预层范畴上的幺半结构 |
| EXT-05 | Ind/可达范畴结构定理 | [第十二章](12_presentable_and_accessible_categories.md) | 结构依赖 | Adámek-Rosický, Borceux | presentable category 的高级应用 |
| EXT-06 | Gabriel-Popescu 定理 | [第十三章](13_exact_abelian_grothendieck_categories.md) | 背景依赖 | Popescu, Borceux | Grothendieck 范畴结构理论 |
| EXT-07 | sheaf 化的两次 plus 构造 | [第十四章](14_sites_sheaves_and_topoi.md) | 核心依赖 | Mac Lane–Moerdijk §III.5，Stacks Project 7.10.10、7.10.12 | sheaf 化存在、反射泛性质、书内左正合证明的输入 |
| EXT-08 | Giraud 定理 | [第十四章](14_sites_sheaves_and_topoi.md) | 结构依赖 | Johnstone，定理 0.45 | Grothendieck topos 内在刻画 |

## 同伦与高阶范畴论

| 编号 | 外部输入 | 位置 | 分级 | 主要来源 | 下游影响 |
|---|---|---|---|---|---|
| EXT-09 | 2-范畴等价严格化为伴随等价 | [第十五章](15_two_categories_and_bicategories.md) | 结构依赖 | Bénabou, Lack | 2-范畴中等价的伴随形式 |
| EXT-10 | 模型范畴同伦范畴计算 | [第十六章](16_model_categories_and_homotopy_categories.md) | 核心依赖 | Quillen, Hovey | cofibrant-fibrant 对象计算 Hom |
| EXT-11 | Quillen 伴随诱导导出函子 | [第十六章](16_model_categories_and_homotopy_categories.md) | 核心依赖 | Quillen, Hovey, Hirschhorn | 导出同伦论 |
| EXT-12 | Dwyer–Kan 局部化与高阶导出伴随 | [第十六章](16_model_categories_and_homotopy_categories.md) | 结构依赖 | Hinich §1，Mazel–Gee 定理 2.1 | 从模型范畴到 $\infty$-范畴、与普通导出伴随的比较 |
| EXT-13 | Joyal 模型结构 | [第十七章](17_simplicial_sets_and_quasicategories.md), [附录 E](E_higher_categorical_technical_models.md) | 核心依赖 | Joyal, Lurie, Cisinski | quasi-category 的同伦理论 |
| EXT-15 | 映射空间是 Kan 复形 | [第十八章](18_limits_adjunctions_in_infinity_categories.md) | 核心依赖 | Lurie, Kerodon | 映射空间判别、伴随保持性 |
| EXT-16 | $\infty$-伴随的映射空间刻画 | [第十八章](18_limits_adjunctions_in_infinity_categories.md) | 核心依赖 | Lurie, Riehl-Verity | 左伴随保持余极限 |
| EXT-17 | Cartesian model structure on marked simplicial sets | [第十九章](19_cartesian_fibrations_and_straightening.md), [附录 E](E_higher_categorical_technical_models.md) | 核心依赖 | Lurie HTT, Kerodon | Cartesian fibration 的模型结构 |
| EXT-18 | ordinary fibration nerve comparison | [第十九章](19_cartesian_fibrations_and_straightening.md), [附录 E](E_higher_categorical_technical_models.md) | 背景依赖 | Lurie HTT, Kerodon | 普通 Grothendieck fibration 与高阶版本比较 |
| EXT-19 | straightening/unstraightening | [第十九章](19_cartesian_fibrations_and_straightening.md) | 核心依赖 | Lurie HTT, Riehl-Verity | $\infty$-范畴族与 Cartesian fibrations 等价 |
| EXT-20 | presentable $\infty$-categories 中 Kan 延拓存在性 | [第十九章](19_cartesian_fibrations_and_straightening.md) | 结构依赖 | Lurie HTT | 高阶 Kan 延拓 |
| EXT-21 | 稳定 $\infty$-范畴的三角同伦范畴 | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA | 从 stable $\infty$-category 到 triangulated category |
| EXT-22 | 谱范畴稳定化泛性质 | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA | spectra 与稳定化 |
| EXT-23 | t-结构 heart 阿贝尔性 | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA | 稳定 $\infty$-范畴与阿贝尔范畴连接 |
| EXT-24 | 高阶 Giraud 定理 | [第二十一章](21_higher_topos_theory.md) | 结构依赖 | Lurie HTT, Rezk | $\infty$-topos 内在刻画 |
| EXT-25 | $\infty$-topos 的 0-截断 topos | [第二十一章](21_higher_topos_theory.md) | 核心依赖 | Lurie HTT | ordinary topos 与 higher topos 比较 |
| EXT-26 | Dunn additivity | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 背景依赖 | Dunn, Lurie, May | $E_n$-代数结构 |
| EXT-27 | $\operatorname{Alg}_{\mathcal O}(C)$ 的 presentability | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 结构依赖 | Lurie HA | 高阶代数范畴存在性 |
| EXT-28 | stable $\infty$-categories 的谱富化 | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA | 映射谱、稳定高阶信息 |
| EXT-29 | $\mathbf{Sp}$ 的闭对称幺半 smash product | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA, Hovey-Schwede-Shipley | 环谱、模谱、高阶代数 |
| EXT-30 | correspondence/表示性伴随刻画 | [第十八章](18_limits_adjunctions_in_infinity_categories.md) | 结构依赖 | Lurie HTT, Riehl-Verity | $\infty$-伴随的模型无关表述 |
| EXT-31 | 模 $\infty$-范畴和 bar 相对张量积存在性 | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 核心依赖 | [Lurie HA，§4.4.2](https://www.math.ias.edu/~lurie/papers/HA.pdf) | 模谱、相对张量积、导出代数 |
| EXT-32 | adjunction data 与其他伴随定义等价 | [第十八章](18_limits_adjunctions_in_infinity_categories.md) | 结构依赖 | Lurie HTT, Riehl-Verity | 单位余单位和高阶三角相干 |
| EXT-33 | t-结构 heart 阿贝尔性、cohomology 长正合列和滤过谱序列 | [第二十章](20_stable_infinity_categories_and_spectra.md) | 核心依赖 | Lurie HA, Beilinson-Bernstein-Deligne, Boardman | heart 正合性、长正合列、谱序列计算和收敛 |
| EXT-34 | 高阶 Deligne 中心定理 | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 结构依赖 | Lurie HA, Francis | $E_n$-代数中心与 $E_{n+1}$-结构 |
| EXT-35 | 因子化同调和 excision | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 结构依赖 | Lurie HA, Ayala-Francis | 拓扑场论、$E_n$-代数的流形积分 |
| EXT-36 | cobordism hypothesis | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 背景依赖 | Baez-Dolan, Lurie | fully dualizable objects 与 extended TFT |
| EXT-37 | smooth/proper Morita 可对偶性判别 | [第二十二章](22_higher_algebra_and_infinity_operads.md) | 结构依赖 | Toën, Lurie HA, Francis | Morita 理论中的 fully dualizable objects 和 TFT 点值 |
| EXT-38 | scaled simplicial sets 的 $(\infty,2)$ 模型结构 | [第十八章](18_limits_adjunctions_in_infinity_categories.md), [附录 E](E_higher_categorical_technical_models.md) | 结构依赖 | Lurie HTT, Gagna-Harpaz-Lanari, Riehl-Verity | walking adjunction、2-态射相干和高阶 Morita 结构 |
| EXT-39 | Cartesian sections as limits | [第十九章](19_cartesian_fibrations_and_straightening.md) | 核心依赖 | Lurie HTT, Kerodon | descent data、层化对象和参数化对象的极限描述 |
| EXT-40 | 局部可表现范畴伴随函子定理 | [第十二章](12_presentable_and_accessible_categories.md) | 核心依赖 | Adámek-Rosický, Borceux, Riehl | 可达且保持余极限的函子有右伴随 |
| EXT-41 | plus 构造给出 sheaf 化 | [第十四章](14_sites_sheaves_and_topoi.md) | 结构依赖 | SGA 4, Johnstone, Mac Lane-Moerdijk | sheaf 化存在性、separated 化和左正合性 |
| EXT-42 | $\infty$-topos 中 groupoid objects 有效 | [第二十一章](21_higher_topos_theory.md) | 核心依赖 | Lurie HTT, Rezk | effective epimorphisms、descent、higher Giraud |
| EXT-43 | hypercompletion 和 Postnikov 收敛 | [第二十一章](21_higher_topos_theory.md) | 结构依赖 | Lurie HTT | hyperdescent、截断塔和 left exact localization |
| EXT-44 | $\infty$-Yoneda 与预层 $\infty$-范畴 | [第二十三章](23_presentable_infinity_categories_and_localizations.md) | 核心依赖 | Lurie HTT, Riehl-Verity, Kerodon | 可表紧性、预层生成、presentable $\infty$-categories |
| EXT-45 | presentable $\infty$-category 伴随函子定理和 accessible localizations | [第二十三章](23_presentable_infinity_categories_and_localizations.md) | 核心依赖 | Lurie HTT | 左伴随判别、Bousfield localization、topos 和稳定局部化 |
| EXT-46 | $\operatorname{Pr}^L$ 的闭对称幺半结构 | [第二十三章](23_presentable_infinity_categories_and_localizations.md) | 结构依赖 | Lurie HA | presentable 幺半 $\infty$-范畴、高阶代数和模范畴 |
| EXT-47 | $\mathbf{Prof}$ 双范畴与 Cauchy completion 相干性 | [第二十四章](24_profunctors_cauchy_completion_and_correspondences.md) | 结构依赖 | Bénabou, Street, Kelly | profunctor 复合、加权余极限、Morita 观点 |
| EXT-48 | $\infty$-correspondence 的 $(\infty,2)$-范畴结构 | [第二十四章](24_profunctors_cauchy_completion_and_correspondences.md) | 结构依赖 | Lurie HTT, HA, Gaitsgory-Rozenblyum | 高阶 profunctor、Morita $\infty$-范畴、span/correspondence |
| EXT-49 | 富 profunctor 双范畴与 equipment 相干性 | [第二十五章](25_enriched_profunctors_equipments_and_base_change.md) | 结构依赖 | Kelly, Street, Shulman | 富 coend 复合、companion/conjoint、Beck-Chevalley |
| EXT-50 | 高阶 equipment/framed bicategory 模型 | [第二十五章](25_enriched_profunctors_equipments_and_base_change.md) | 结构依赖 | Lurie HA, Gaitsgory-Rozenblyum, Haugseng, Shulman | 高阶 correspondence、six functors、Morita $(\infty,2)$-结构 |
| EXT-51 | Brown 表示性 | [第二十六章](26_compact_generation_brown_representability_and_bousfield_localization.md) | 核心依赖 | Brown, Neeman, Lurie HA | 伴随存在性、表示对象、稳定同伦论 |
| EXT-52 | 稳定 presentable Verdier quotient 和 Bousfield localization 存在性 | [第二十六章](26_compact_generation_brown_representability_and_bousfield_localization.md) | 核心依赖 | Lurie HA, Neeman | localizing subcategory、稳定商、同调局部化 |
| EXT-53 | Neeman-Thomason 紧对象商定理 | [第二十六章](26_compact_generation_brown_representability_and_bousfield_localization.md) | 结构依赖 | Thomason, Neeman | compact objects、Verdier quotient、幂等完备化 |
| EXT-54 | dg 模范畴的模型结构和导出模 $\infty$-范畴 | [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md) | 核心依赖 | Keller, Tabuada, Lurie HA | $D(\mathcal A)$、perfect modules、导出 Morita 理论 |
| EXT-55 | dg nerve 与 pretriangulated dg category 的稳定性 | [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md) | 核心依赖 | Lurie HA, Keller | dg enhancement、稳定 $\infty$-范畴和三角范畴比较 |
| EXT-56 | $D(\mathcal A)$ 的 compact generation 与 perfect objects | [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md) | 核心依赖 | Keller, Neeman, Lurie HA | $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$ |
| EXT-57 | 导出 Morita 定理 | [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md) | 结构依赖 | Toën, Tabuada, Keller | dg categories 的 Morita 局部化和 bimodule 复合 |
| EXT-58 | Hochschild 型不变量的 Morita 不变性 | [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md) | 结构依赖 | Keller, Toën, Blumberg-Gepner-Tabuada | 非交换不变量、trace、THH 和 cyclic homology |
| EXT-59 | 具体几何理论中的六操作存在性 | [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md) | 核心依赖 | Grothendieck, Verdier, Deligne, Ayoub, Cisinski-Déglise | sheaf、étale sheaf、motivic sheaf、$D$-module 的六操作 |
| EXT-60 | 六操作基变换定理 | [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md) | 核心依赖 | SGA 4, Verdier, Deligne, Lurie, Gaitsgory-Rozenblyum | proper base change、smooth base change、非常基变换 |
| EXT-61 | 投影公式和 $\mathcal D(Y)$-线性 | [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md) | 核心依赖 | Grothendieck, Verdier, Ayoub, Cisinski-Déglise | tensor 与推前相容、dualizable object 计算 |
| EXT-62 | Recollement 和局部化三角 | [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md) | 结构依赖 | BBD, Verdier, Kashiwara-Schapira, Lurie | 开闭分解、extension by zero、局部-整体检测 |
| EXT-63 | Verdier 对偶、exceptional pullback 和 purity | [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md) | 结构依赖 | Verdier, Deligne, Ayoub, Cisinski-Déglise | $f^!$、dualizing object、proper duality、smooth purity |
| EXT-64 | Dwyer-Kan simplicial localization 和 hammock localization | [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md) | 核心依赖 | Dwyer-Kan, Hirschhorn, Cisinski | relative categories 到映射空间丰富模型 |
| EXT-65 | 模型范畴 underlying $\infty$-category 的映射空间计算 | [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md) | 核心依赖 | Dwyer-Kan, Hovey, Lurie HTT | cofibrant-fibrant derived mapping spaces |
| EXT-66 | Coherent nerve 与 simplicial categories | [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md) | 核心依赖 | Cordier-Porter, Lurie HTT, Riehl-Verity | simplicial category 与 quasi-category 比较 |
| EXT-67 | Bergner-Joyal Quillen 等价 | [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md) | 结构依赖 | Bergner, Joyal, Lurie HTT | $\mathbf{sCat}$ 与 quasi-categories 的模型比较 |
| EXT-68 | Rezk 分类图与模型比较 | [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md) | 结构依赖 | Rezk §3，Mazel–Gee 定理 3.8，Joyal–Tierney，Barwick–Kan | 相对范畴的局部化、完全 Segal 空间 |
| EXT-69 | Drinfeld dg quotient | [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | 核心依赖 | Drinfeld，定理 1.6.2 与 §3.1–3.3 | 拟等价局部化、对象收缩、同伦平坦替换 |
| EXT-70 | dg quotient 与稳定 Verdier quotient 的比较 | [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | 核心依赖 | Drinfeld §1.3，Blumberg–Gepner–Tabuada §5 | 预三角包络、稳定商、用幂等完备化恢复完美模 |
| EXT-71 | 非连通代数 $K$-理论的局部化定理 | [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | 核心依赖 | Thomason-Trobaugh, Waldhausen, Blumberg-Gepner-Tabuada | exact sequences 到谱纤维序列 |
| EXT-72 | Universal additive/localizing noncommutative motives | [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | 结构依赖 | Tabuada, Blumberg-Gepner-Tabuada | additive/localizing invariants 的普遍表示 |
| EXT-73 | Hochschild 与 THH 的 localizing 性 | [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) | 结构依赖 | Keller, Blumberg-Mandell, Blumberg-Gepner-Tabuada | trace 型不变量、Morita 不变性、局部化序列 |
| EXT-74 | Perverse t-structure 存在性 | [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) | 核心依赖 | BBD, Goresky-MacPherson, Kashiwara-Schapira | perverse heart、支撑/余支撑条件 |
| EXT-75 | BBD recollement gluing of t-structures | [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) | 核心依赖 | BBD | 层化归纳、perverse t-结构构造 |
| EXT-76 | 中间延拓的刻画 | [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) | 结构依赖 | BBD, Kashiwara-Schapira | simple perverse sheaves、闭支撑子商对象 |
| EXT-77 | Verdier 对偶对 perverse t-结构的 t-exactness | [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) | 核心依赖 | Verdier, BBD | perverse heart 反等价、中间延拓对偶 |
| EXT-78 | Nearby cycles 与 vanishing cycles 的 perverse t-exactness | [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) | 结构依赖 | Deligne，BBD，Maxim–Schürmann 4.22 | $[-1]$ 平移、专化、monodromy |
| EXT-79 | Morava $K$-theories 存在性和 graded field 性质 | [第三十二章](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | 核心依赖 | Morava, Ravenel, Hovey-Strickland | chromatic height、$K(n)$-localization |
| EXT-80 | Hopkins-Smith thick subcategory theorem | [第三十二章](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | 核心依赖 | Hopkins-Smith, Ravenel | finite spectra 的 chromatic type 分类 |
| EXT-81 | 周期性定理与 $v_n$-self maps | [第三十二章](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | 核心依赖 | Hopkins-Smith, Devinatz-Hopkins-Smith | telescope 谱和有限周期性 |
| EXT-82 | Telescope conjecture 的高度 $0,1$ 情形与高度 $n\ge 2$ 的反例 | [第三十二章，定理 32.13](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | 背景依赖 | Ravenel、[Burklund–Hahn–Levy–Schlank，定理 A](https://arxiv.org/abs/2310.17459) | 单高度与累计高度的 chromatic 比较 |
| EXT-83 | Chromatic fracture square | [第三十二章](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md) | 结构依赖 | Antolín-Camarena–Barthel，命题 3.2 后的两高度算例 | 高度分层和拉回粘合 |
| EXT-84 | Bernstein inequality 和 holonomic $D$-modules | [第三十三章](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | 核心依赖 | Bernstein, Kashiwara, Hotta-Takeuchi-Tanisaki | characteristic variety、holonomic 有限性 |
| EXT-85 | Riemann–Hilbert correspondence | [第三十三章](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | 核心依赖 | Hotta–Takeuchi–Tanisaki 7.2.1–7.2.5 | 正则 holonomic 条件、协变 de Rham 与反变解函子 |
| EXT-86 | $D$-module 运算与归一化的 $\operatorname{DR}$ | [第三十三章](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | 结构依赖 | Hotta–Takeuchi–Tanisaki 6.1.5、7.1.1 | 两对几何伴随、对偶、代数和解析直接像的范围 |
| EXT-87 | Kashiwara equivalence | [第三十三章](33_d_modules_riemann_hilbert_and_de_rham_functors.md) | 核心依赖 | Hotta–Takeuchi–Tanisaki 1.6.1，Schapira 2.5.6 | 代数准凝聚或解析相干版本、闭支撑 |
| EXT-88 | 谱概形与谱 Deligne–Mumford 栈的表示性 | [第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | 结构依赖 | Lurie SAG 18.1.0.1–18.1.0.2 | 离散限制、幂零完备、无穷小凝聚、余切复形 |
| EXT-89 | $\operatorname{QCoh}$ compact generation and perfect objects | [第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | 核心依赖 | Lurie SAG 9.6.1.1、9.1.5.5 | 拟紧拟分离的谱概形与谱代数空间 |
| EXT-90 | Lurie–Pridham formal moduli theorem | [第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | 核心依赖 | Lurie DAG X 1.1.11、1.1.19、2.0.2，Pridham | 特征零、增广 Artin 代数、无界 dg Lie 代数 |
| EXT-91 | IndCoh 和 singular support | [第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) | 结构依赖 | Gaitsgory-Rozenblyum, Arinkin-Gaitsgory | Grothendieck duality、奇异支撑、几何表示论 |
| EXT-92 | 分裂增广的绝对几何实现与 Barr–Beck–Lurie 单子性定理 | [第三十五章，定理 35.7 与 35.8](35_barr_beck_lurie_monadicity_and_descent.md) | 核心依赖 | Lurie HA，4.7.2.3–4.7.2.4、4.7.3.5 | 分裂单纯对象、单子重构、模范畴 |
| EXT-93 | Comonadic Barr-Beck 和 Cech descent | [第三十五章](35_barr_beck_lurie_monadicity_and_descent.md) | 核心依赖 | Lurie HA, Gaitsgory-Rozenblyum | descent data、余单子、覆盖重构 |
| EXT-94 | Faithfully flat descent for QCoh | [第三十五章](35_barr_beck_lurie_monadicity_and_descent.md) | 核心依赖 | SGA, Lurie SAG, Gaitsgory-Rozenblyum | QCoh 下降、fpqc descent |
| EXT-95 | 经典 Tannaka duality | [第三十六章](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | 核心依赖 | Saavedra, Deligne-Milne | neutral Tannakian categories、仿射群概形 |
| EXT-96 | 谱代数栈的 Tannaka 重构 | [第三十六章](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | 核心依赖 | Lurie SAG | Noetherian 与拟仿射对角线、保连通和伪相干的张量函子 |
| EXT-97 | $\operatorname{QCoh}(BG)\simeq\operatorname{Rep}(G)$ | [第三十六章](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) | 结构依赖 | Gaitsgory-Rozenblyum, Lurie SAG | classifying stacks、表示范畴 |
| EXT-98 | Balmer spectrum 分类定理 | [第三十七章](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | 核心依赖 | Balmer, Thomason | radical thick tensor ideals 与 Thomason subsets |
| EXT-99 | $\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R$ | [第三十七章](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | 核心依赖 | Balmer, Thomason | perfect complexes 的 tt-geometry |
| EXT-100 | 有限 $p$-局部谱的 Balmer spectrum 与 chromatic primes | [第三十七章](37_tensor_triangular_geometry_balmer_spectra_and_support.md) | 结构依赖 | Hopkins–Smith，Balmer–Sanders §1–2 | 有限高度的素点及零理想、点闭包的方向 |
| EXT-101 | $THH$ 的 localizing invariance | [第三十八章](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | 核心依赖 | Blumberg-Mandell, Blumberg-Gepner-Tabuada | exact sequences 到 THH 纤维序列 |
| EXT-102 | $THH$ 的 cyclotomic refinement | [第三十八章](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | 核心依赖 | Bökstedt, Nikolaus-Scholze | cyclotomic spectra、Frobenius、Tate construction |
| EXT-103 | Cyclotomic trace | [第三十八章](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | 核心依赖 | Bökstedt-Hsiang-Madsen, Dundas-McCarthy | $K\to TC$ 自然变换 |
| EXT-104 | Dundas–Goodwillie–McCarthy theorem | [第三十八章](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) | 结构依赖 | Dundas–Goodwillie–McCarthy，Clausen–Mathew–Morrow 1.2 | 连通 $E_1$ 环谱、$\pi_0$ 幂零满射、整系数相对 $K$ 与 $TC$ |
| EXT-105 | Goodwillie $n$-excisive approximation | [第三十九章](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | 核心依赖 | Goodwillie, Lurie HA | Taylor tower、$P_nF$ 泛性质 |
| EXT-106 | Goodwillie layers, derivatives and homogeneous functor classification | [第三十九章](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | 核心依赖 | Goodwillie, Arone-Ching | $D_nF$ 的齐次性、$\partial_nF$、$\Sigma_n$-spectra、homogeneous layers |
| EXT-107 | Goodwillie chain rule and operad structure | [第三十九章](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | 结构依赖 | Arone–Ching §21 | 约化函子、外层 finitary、导出的相对 bar |
| EXT-108 | Goodwillie tower convergence | [第三十九章](39_goodwillie_calculus_excisive_functors_and_derivatives.md) | 结构依赖 | Goodwillie | analytic functors、connectivity estimates |
| EXT-109 | Morel-Voevodsky motivic homotopy category and realization compatibility | [第四十章](40_motivic_homotopy_a1_localization_and_six_operations.md) | 核心依赖 | Morel-Voevodsky, Hoyois | $\mathbb A^1$-localization、motivic spaces、$\mathbf{SH}(S)$、复 realization 与局部化/稳定化相容 |
| EXT-110 | Motivic six functor formalism | [第四十章](40_motivic_homotopy_a1_localization_and_six_operations.md) | 核心依赖 | Ayoub, Cisinski-Déglise, Hoyois | $\mathbf{SH}(-)$、base change、projection formula、purity |
| EXT-111 | Homotopy purity theorem | [第四十章](40_motivic_homotopy_a1_localization_and_six_operations.md) | 核心依赖 | Morel-Voevodsky | Thom spaces、closed immersions、purity |
| EXT-112 | Motivic Eilenberg-Mac Lane spectra and motives | [第四十章](40_motivic_homotopy_a1_localization_and_six_operations.md) | 结构依赖 | Voevodsky, Cisinski-Déglise, Robalo | motives as modules、motivic cohomology |
| EXT-113 | Compact generation of $\mathbf{SH}(S)$ | [第四十章](40_motivic_homotopy_a1_localization_and_six_operations.md) | 结构依赖 | Morel-Voevodsky, Neeman, Hoyois | smooth schemes and Tate twists as generators |
| EXT-114 | Elementary topos internal logic | [第四十一章](41_categorical_logic_dependent_type_theory_and_univalence.md) | 核心依赖 | Lawvere, Johnstone, Mac Lane-Moerdijk | Heyting-valued semantics、higher-order intuitionistic logic |
| EXT-115 | Identity types from weak factorization systems | [第四十一章](41_categorical_logic_dependent_type_theory_and_univalence.md) | 结构依赖 | Awodey-Warren, Garner, Gambino | Martin-Lof identity types、path objects、comprehension categories |
| EXT-116 | Univalent universes and HoTT models | [第四十一章](41_categorical_logic_dependent_type_theory_and_univalence.md) | 核心依赖 | Voevodsky, Kapulkin-Lumsdaine, Shulman | univalence、simplicial sets、$\infty$-topos semantics |
| EXT-117 | Factorization homology excision | [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | 核心依赖 | Lurie HA, Ayala-Francis | collar-gluing、relative tensor products、local-to-global computation |
| EXT-118 | Circle factorization homology and Hochschild homology | [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | 核心依赖 | Ayala–Francis，定理 3.19 | trace、循环 bar、圆作用 |
| EXT-119 | Nonabelian Poincare duality | [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | 结构依赖 | Segal, May, Lurie, Ayala-Francis | grouplike $E_n$-spaces、mapping spaces、delooping |
| EXT-120 | Locally constant multiplicative factorization algebras and $E_n$-algebras | [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) | 结构依赖 | [Ginot, Theorem 9](https://arxiv.org/abs/1307.5213), [Karlsson–Scheimbauer–Walde, Corollary 5.3.6](https://arxiv.org/abs/2403.19472) | factorization algebras、Weiss descent、$E_n$-structures |
| EXT-121 | Condensed topos and condensed abelian groups | [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md) | 核心依赖 | Clausen-Scholze, Johnstone | condensed sets、Grothendieck topos、Grothendieck abelian category |
| EXT-122 | Topological spaces embedded in condensed sets | [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md) | 结构依赖 | Clausen-Scholze, Barwick-Haine | compactly generated spaces、finite limits、continuous maps |
| EXT-123 | Solidification and solid tensor product | [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md) | 核心依赖 | Clausen-Scholze | solid abelian groups、reflective localization、solid modules |
| EXT-124 | Analytic rings and solid derived categories | [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md) | 结构依赖 | Clausen-Scholze, Scholze | analytic rings、complete modules、stable presentable categories |
| EXT-125 | Syntactic category universal property | [第四十四章](44_syntactic_categories_classifying_toposes_and_tripos.md) | 核心依赖 | Lawvere, Makkai-Reyes | finite-limit theories、models as lex functors |
| EXT-126 | Existence of classifying toposes | [第四十四章](44_syntactic_categories_classifying_toposes_and_tripos.md) | 核心依赖 | Johnstone, Mac Lane-Moerdijk | geometric theories、generic models、sheaves on syntactic sites |
| EXT-127 | Tripos-to-topos construction | [第四十四章](44_syntactic_categories_classifying_toposes_and_tripos.md) | 核心依赖 | Hyland-Johnstone-Pitts, Johnstone | PER objects、elementary toposes、realizability |
| EXT-128 | Regular completion | [第四十五章](45_exact_completions_relations_allegories_and_regular_logic.md) | 结构依赖 | Carboni-Vitale, Makkai-Reyes | lex categories、regular categories、images |
| EXT-129 | Exact completion | [第四十五章](45_exact_completions_relations_allegories_and_regular_logic.md) | 核心依赖 | Hu–Tholen §2–3，Lack 3.3 与 §5 | $\mathrm{ex/reg}$ 的正则单位、$\mathrm{ex/lex}$ 的有限极限单位 |
| EXT-130 | Unitary tabular allegories 与正则范畴 | [第四十五章](45_exact_completions_relations_allegories_and_regular_logic.md) | 结构依赖 | Freyd–Ščedrov 2.148、2.154 | 关系范畴、tabulation、函子的图 |
| EXT-131 | 单纯形指标的对角共尾性 | [第四十六章](46_cohesive_toposes_modalities_and_differential_cohesion.md) | 结构依赖 | Lurie HTT，引理 5.5.8.4 | 几何实现保有限积、单纯空间的形状 |
| EXT-134 | Exit-path simplicial set is a quasi-category | [第四十七章](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | 核心依赖 | Lurie HA A.6.2、A.6.4 | 锥形层化、层标投影是内纤维化 |
| EXT-135 | 超可构造超层的 exit-path 分类 | [第四十七章](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | 核心依赖 | [Porta–Teyssier，定理 5.4.1](https://arxiv.org/abs/2211.05004) | 超可构造超层与 exit-path 函子范畴 |
| EXT-136 | Stratified factorization homology | [第四十七章](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md) | 结构依赖 | Ayala–Francis–Tanaka 2.14、2.43 | 锥形光滑基本模型、切向结构、层化领圈切除 |
| EXT-137 | 迭代双模的高阶 Morita 构造 | [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) | 核心依赖 | [Haugseng，Theorem 1.1](https://msp.org/gt/2017/21-3/gt-v21-n3-p05-s.pdf) | $(\infty,n+1)$ 模型、第 $n+1$ 层取等价、相对张量 |
| EXT-138 | 光滑且 proper 的可对偶性判据 | [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) | 结构依赖 | [Hoyois–Scherotzke–Sibilla，Proposition 4.23](https://kar.kent.ac.uk/60899/1/final-v3.pdf) | Morita 完全可对偶性、保持紧对象版本的对象对偶性 |
| EXT-139 | 逐圆周 trace 与积投影的因子化推前 | [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) | 核心依赖 | [Ayala–Francis，Proposition 3.23](https://math.montana.edu/dayala/documents/FactAlpha.pdf) | 积框架、逐圆周积分与相对张量 |
| EXT-140 | 结合 bar–cobar 等价 | [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) | 核心依赖 | [Loday–Vallette，Corollary 2.3.2 与 §2.4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-vallette.pdf) | 增广 dg 代数、余幂零余代数、cobar 弱等价 |
| EXT-141 | Factorization/Koszul Poincare duality | [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) | 结构依赖 | Francis, Ayala-Francis, Lurie HA | factorization homology/cohomology、Koszul dual coalgebras |
| EXT-142 | 拟范畴给出的强 derivator | [第四十九章](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | 核心依赖 | Lenz，推论 4.1 与引理 4.2 | 小极限与小余极限、图形同伦范畴、底层箭头函子 |
| EXT-143 | Derivator pointwise Kan extension formulas | [第四十九章](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | 核心依赖 | Groth, Maltsiniotis | homotopy Kan extensions、comma categories、homotopy limits |
| EXT-144 | 强稳定 derivator 赋予值范畴三角结构 | [第四十九章](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) | 结构依赖 | Groth，定义 1.8 与定理 4.16 | 强性、相干箭头、同伦余纤维 |
| EXT-145 | Classifying stack and torsor cohomology | [第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md) | 核心依赖 | Giraud, Jardine, Lurie HTT | $BG$、torsors、$H^1$ |
| EXT-146 | Gerbes classified by $H^2$ | [第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md) | 核心依赖 | Giraud, Breen | banded gerbes、nonabelian cohomology |
| EXT-147 | 群胚值栈与空间值一截断栈的比较 | [第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md) | 结构依赖 | Lurie HTT，Jardine | nerve、一截断、下降范畴 |
| EXT-148 | Barr 正合范畴的有效下降态射判别 | [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md) | 核心依赖 | [Janelidze–Sobral，定理 1.3](https://www.mat.uc.pt/preprints/ps/p0903.pdf) | 在 Barr 正合下恰为正则满，Grothendieck topos 中恰为满 |
| EXT-149 | Categorical Galois structures | [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md) | 结构依赖 | Janelidze-Kelly, Borceux-Janelidze | coverings、normal extensions、admissibility |
| EXT-150 | 单子扩张分裂的覆盖与 Galois 预群胚 | [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md) | 结构依赖 | [Duckerts-Antoine–Everaert，引言](https://arxiv.org/abs/1604.02604) | 内部离散纤维化、正规扩张的内部群胚 |
| EXT-152 | 多项式单子与非对称有色 operad | [第五十二章](52_polynomial_functors_species_analytic_functors_and_w_types.md) | 结构依赖 | Gambino–Kock，§4.1、§§5.15–5.18 | 笛卡尔单位与乘法、有限有序输入、代入 |
| EXT-153 | Analytic functors and species | [第五十二章](52_polynomial_functors_species_analytic_functors_and_w_types.md) | 结构依赖 | Joyal | species、symmetric group actions、combinatorial structures |
| EXT-154 | $\infty$-cosmos 的模型例子 | [第五十三章](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | 核心依赖 | Riehl–Verity | quasi-categories、完全 Segal 空间、自然标记拟范畴 |
| EXT-155 | $\infty$-cosmos 的伴随与 comma 对象判别 | [第五十三章](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | 核心依赖 | Riehl–Verity | 同伦二范畴伴随、comma 对象比较 |
| EXT-156 | $\infty$-cosmos 的模块与柔性加权极限 | [第五十三章](53_infinity_cosmoi_model_independent_infinity_category_theory.md) | 结构依赖 | Riehl–Verity | 柔性权、模块的虚双范畴、点态延拓条件 |
| EXT-157 | Cofibrantly generated weak factorization systems | [第五十四章](54_orthogonality_factorization_systems_and_weak_factorization.md) | 结构依赖 | Quillen, Hovey, Riehl | small object argument、weak factorization systems |
| EXT-158 | 纯极限 sketch 的局部可表现性 | [第五十五章](55_sketches_doctrines_and_categorical_theories.md) | 核心依赖 | Adámek–Rosický 1.39、1.40、1.54 | 小于 $\kappa$ 的指定锥、局部 $\kappa$-可表现目标、正交类 |
| EXT-159 | Enriched Cauchy completion and absolute weights | [第五十六章](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) | 结构依赖 | Kelly–Schmitt，定理 6.22 与 §7 | 绝对加权余极限的自由完备化、普通 Karoubi 包络 |

## 正文编号索引

本节按正文编号列出全部外部输入定理标签。上方 `EXT-*` 表给出主题、来源和依赖等级；本索引用于把正文中的编号直接追踪到相应主题依赖与附录 D 的资料源条目。

- 第 7 章：7.12。
- 第 8 章：8.5。
- 第 9 章：9.10。
- 第 12 章：12.10，12.16。
- 第 13 章：13.16。
- 第 14 章：14.8，14.14。
- 第 15 章：15.9。
- 第 16 章：16.5，16.8，16.9。
- 第 17 章：17.19。
- 第 18 章：18.5，18.H，18.14。
- 第 19 章：19.4，19.6，19.7，19.10，19.H，19.I。
- 第 20 章：20.5，20.7，20.D，20.F，20.13，20.J，20.R，20.L，20.X。
- 第 21 章：21.C，21.8，21.G，21.10，21.I，21.L，21.O。
- 第 22 章：22.12，22.13，22.F，22.J，22.M，22.P，22.V。
- 第 23 章：23.2，23.8，23.11，23.16，23.24。
- 第 24 章：24.6，24.16。
- 第 25 章：25.5，25.17。
- 第 26 章：26.7，26.10，26.20。
- 第 27 章：27.10，27.13，27.15，27.24，27.26，27.30。
- 第 28 章：28.10，28.17，28.21。
- 第 29 章：29.10，29.12，29.15，29.17，29.21。
- 第 30 章：30.6，30.8，30.13，30.14，30.15，30.17，30.18。
- 第 31 章：31.6，31.10，31.13，31.15，31.19。
- 第 32 章：32.5，32.7，32.10，32.13，32.14。
- 第 33 章：33.5，33.11，33.12，33.14。
- 第 34 章：34.7，34.12，34.17，34.20。
- 第 35 章：35.7，35.8，35.12，35.15。
- 第 36 章：36.3，36.10，36.15。
- 第 37 章：37.8，37.11，37.13。
- 第 38 章：38.4，38.7，38.12，38.15。
- 第 39 章：39.6，39.8，39.13，39.16，39.19。
- 第 40 章：40.9，40.10，40.11，40.13，40.16，40.18。
- 第 41 章：41.9，41.18，41.21。
- 第 42 章：42.10，42.12，42.15，42.19。
- 第 43 章：43.3，43.7，43.10，43.12，43.16，43.19。
- 第 44 章：44.3，44.10，44.16。
- 第 45 章：45.9，45.13，45.18。
- 第 46 章：46.2。
- 第 47 章：47.6，47.11，47.16。
- 第 48 章：48.2，48.6，48.9，48.12，48.16，48.18。
- 第 49 章：49.5，49.8，49.11，49.14。
- 第 50 章：50.8，50.12。
- 第 51 章：51.6，51.13。
- 第 52 章：52.13。
- 第 53 章：53.2，53.10，53.13。
- 第 55 章：55.12。
- 第 56 章：56.12。
- 附录 E：E.7，E.11，E.13，E.18。

## 依赖链示例

### 从 quasi-category 到 Cartesian fibration

1. EXT-13 给出 quasi-category 的同伦理论。
2. 第十八章由内角填充证明同伦范畴复合，EXT-15 给出映射空间的 Kan 性。
3. EXT-17 给出 marked simplicial sets over $S$ 的 Cartesian model structure。
4. EXT-19 把 Cartesian fibrations 与 $\operatorname{Fun}(S^{op},\mathcal{Cat}_\infty)$ 连接。
5. EXT-39 把 Cartesian sections 解释为 straightened functor 的极限。

### 从幺半范畴到高阶代数

1. EXT-02 允许幺半范畴中进行相干括号省略。
2. EXT-03 把小幺半范畴的结构延拓到预层。
3. 第十章的 enriched Yoneda 提供富范畴工具。
4. EXT-27 保证合适 presentable 幺半 $\infty$-范畴中代数对象范畴存在且可控。
5. EXT-29 和 EXT-31 给出谱上的环对象、模对象和相对张量积。
6. EXT-34 和 EXT-35 进入 $E_n$-中心、Morita 理论和因子化同调。
7. EXT-37 给出 Morita 语境下 fully dualizable objects 的可检验有限性条件。
8. EXT-36 把 fully dualizable objects 与 fully extended TFT 联系起来。

### 从 sheaf 到 higher topos

1. EXT-07 构造 ordinary sheaf topos。
2. EXT-08 给出 ordinary topos 的内在刻画。
3. 第 21 章把集合值 sheaf 条件替换为 space 值 descent。
4. EXT-24 给出 $\infty$-topos 的内在刻画，EXT-25 连接回 ordinary topos。
5. EXT-42 和 EXT-43 控制高阶覆盖、groupoid objects 与 hyperdescent 的技术边界。

### 从 presentable $\infty$-category 到 higher algebra

1. EXT-44 给出预层 $\infty$-范畴和 Yoneda 控制。
2. EXT-45 允许用 accessible localization 构造 sheaves、local objects 和稳定局部化。
3. EXT-46 给出 $\operatorname{Pr}^L$ 的张量积，从而支撑 presentable 幺半 $\infty$-category 和模范畴存在性。
4. EXT-47 和 EXT-48 把 profunctor/correspondence 复合连接到 Morita 理论的双模复合。
5. EXT-49 和 EXT-50 加入 companion/conjoint 与 Beck-Chevalley，支持 indexed categories 和高阶 base change。
6. EXT-51 至 EXT-53 控制稳定 presentable 范畴的局部化、商和紧对象行为。
7. EXT-54 至 EXT-58 把紧生成稳定 $k$-线性范畴落实为 dg 模范畴、dg enhancement 和 Morita 不变量。
8. EXT-59 至 EXT-63 把 base change、投影公式和对偶性组织为 sheaf 型几何理论中的六操作形式主义。
9. EXT-64 至 EXT-68 比较 relative categories、simplicial categories、quasi-categories 和 complete Segal spaces 的等价模型。
10. EXT-69 至 EXT-73 组织 dg quotient、localizing invariants 和 noncommutative motives。
11. EXT-74 至 EXT-78 把 recollement、t-结构和 Verdier 对偶落实为 perverse sheaves 理论。
12. EXT-79 至 EXT-83 把 Bousfield localization 专门化为 chromatic homotopy 的高度分层。
13. EXT-84 至 EXT-87 把 perverse sheaves 与 regular holonomic $D$-modules 通过 Riemann-Hilbert 对应起来。
14. EXT-88 至 EXT-91 把 presentable/stable $\infty$-范畴工具推进到 derived 和 spectral algebraic geometry。
15. EXT-92 至 EXT-94 给出 monadic/comonadic descent 的高阶重构机制。
16. EXT-95 至 EXT-97 给出经典和高阶 Tannaka 重构。
17. EXT-98 至 EXT-100 把 compact tensor triangulated categories 几何化为 Balmer spectra。
18. EXT-101 至 EXT-104 给出 trace methods 中 $THH$、$TC$ 和 $K$-theory 的桥梁。
19. EXT-105 至 EXT-108 把函子范畴中的非线性近似组织为 Goodwillie tower 和 derivatives。
20. EXT-109 至 EXT-113 把 $\mathbb A^1$-局部化、稳定化和六操作组织为 motivic homotopy theory。
21. EXT-114 至 EXT-116 把子对象纤维化、comprehension categories 和 $\infty$-topos 语义连接到依赖类型论与 univalence。
22. EXT-117 至 EXT-120 把 $E_n$-代数的局部结构通过因子化同调扩展到流形、trace 和非阿贝尔 Poincare 对偶。
23. EXT-121 至 EXT-124 把 sheaf/topos 技术推进到 condensed mathematics、solid tensor products 和解析 derived categories。
24. EXT-125 至 EXT-127 把逻辑语法、分类 topos 和 tripos-to-topos 组织为模型分类理论。
25. EXT-128 至 EXT-130 把 regular/exact completion 与关系 allegory 连接到 regular 逻辑。
26. EXT-131 供第四十六章检验单纯空间模型的形状保有限积，切片中的模态语义与 de Rham 反射在章内推导。
27. EXT-134 至 EXT-136 把层化空间的方向性编码为 exit-path $\infty$-categories，并分类 constructible sheaves。
28. EXT-137 至 EXT-141 把 higher Morita、trace、factorization homology 和 $E_n$-Koszul duality 连接为高阶代数的对偶性框架。
29. EXT-142 至 EXT-144 把模型范畴和 $\infty$-范畴的图形同伦范畴系统化为 derivator。
30. EXT-145 至 EXT-147 把 torsors、gerbes 和 higher stacks 接入非阿贝尔上同调。
31. EXT-148 至 EXT-150 把 effective descent、Galois structures 和 normal extensions 连接到抽象 Galois 对应。
32. EXT-152 与 EXT-153 把多项式单子、species 与 operad 相连。可达端函子的初代数由第五十二章的初始链证明。
33. EXT-154 至 EXT-156 把 quasi-categories、Segal spaces 等模型统一到 $\infty$-cosmos 的模型无关语言。
34. EXT-157 至 EXT-159 只记录范畴论内部大型构造：小对象论证、sketch 可表现性和富 Cauchy completion。
