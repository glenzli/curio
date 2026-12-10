# 数学审查记录

本文档记录《范畴论》讲义各轮审校的范围、外部输入边界和审查证据。定理的现行陈述见相应正文。

## 2026-12-10 教材终稿审校

- 普通线逐章核对自然性、泛性质和例题的先修。补写富 Yoneda 的 Hom 箭头、自由模子范畴缺核的论证、集合滤过余极限保持有限极限，以及由两次 plus 推出层化左正合的证明。 [第十章](10_enriched_categories.md) · [第十三章](13_exact_abelian_grothendieck_categories.md) · [第十四章](14_sites_sheaves_and_topoi.md)
- 高阶线复核准范畴的代表元、填充选择、结合与单位，核对 Cartesian 提升在纤维内的比较。微分的精确偶补齐构造，装备中的基变换用双侧伴随转置给出，并有两点反例。不同模型公用的加权极限口径限定为柔性权。 [第十八章](18_limits_adjunctions_in_infinity_categories.md) · [第二十章](20_stable_infinity_categories_and_spectra.md) · [第二十五章](25_enriched_profunctors_equipments_and_base_change.md) · [第五十三章](53_infinity_cosmoi_model_independent_infinity_category_theory.md)
- 几何与下降线核对层的中间延拓、非正则联络、相干表示与紧性、经典解析环的完备条件、核偶商下的有效下降。Tannaka 章用特征二的循环群分别检验可对偶性与紧性，几何六操作按对应来源明定适用对象和操作。 [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) · [第三十六章](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md) · [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md) · [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md)
- 结合圆周同调、单纯空间的模态、Morita 的双 bar 以及多项式函子的初始链均补有可逐步检查的运算。独立审读复算了共轭轨道、单纯和双单纯结构映射、余离散函子前两层、二叉与三叉树的初始链。 [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) · [第四十六章](46_cohesive_toposes_modalities_and_differential_cohesion.md) · [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md) · [第五十二章](52_polynomial_functors_species_analytic_functors_and_w_types.md)
- 普通与高阶主线通过课程单元和配套综合题衔接。章末练习及综合题分别与相应题解互链。外部输入编号覆盖定理及有独立证明责任的外部推论。 [课程读法](README.md#课程读法) · [章末题解](SOLUTIONS.md) · [综合题](COMPREHENSIVE_EXERCISES.md) · [终稿验收](G_final_textbookization_audit.md)

## 2026-12-10 自学路线与题解复校

- 用自由幺半群贯通 Hom 双射、单位与余单位、列表单子的乘法，并用同一个 Yoneda 嵌入算出两个不同预层的点态 Kan 延拓及其诱导映射。删去点态公式中与泛箭头构造重复的证明。 [第四章](04_adjoint_functors.md) · [第六章](06_kan_extensions.md) · [第七章](07_monads_and_algebras.md)
- 将同一内角的两个球面填充接到右映射空间的基本群，用末角和唯一分解两种方式检查同一条边的 Cartesian 性。综合题再用三个对象算出两种截面范畴。 [第十七章](17_simplicial_sets_and_quasicategories.md) · [第十八章](18_limits_adjunctions_in_infinity_categories.md) · [第十九章](19_cartesian_fibrations_and_straightening.md) · [综合题 9](COMPREHENSIVE_EXERCISES.md#综合题-9)
- 专题加入同伦推出与底层推出、解析函子的弱拉回和幂等分裂前后的余等化子计算。三角结构定理按 Groth 的口径明确强性。 [第四十九章](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) · [第五十二章](52_polynomial_functors_species_analytic_functors_and_w_types.md) · [第五十六章](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)
- 将七道综合题改为可计算的实例，删去第 5 题残留的旧小问解答，按实际使用处重写第 11 题参考答案。题目与题解互链，校验覆盖题号、小问和回跳。 [综合题](COMPREHENSIVE_EXERCISES.md) · [综合题解](COMPREHENSIVE_SOLUTIONS.md)

## 2026-12-10 专题定理及适用假设复校

- 第十三章补出正则上满与核偶的关系，证明阿贝尔范畴的 Barr 正合性，用群范畴、幺半群上满和置换群的奇偶性算例区分三者。 [第十三章](13_exact_abelian_grothendieck_categories.md)
- 第四十八章按原文区分高阶 Morita 构造的两个层级、完全可对偶与对象对偶的两个环境。逐圆周 trace 保留积框架，校正将环面误写成球面的题解。结合 bar–cobar 等价给出具体的弱等价口径，平方零理想展示有限维系数也可能有多个非零同调次数的导出对偶。 [第四十八章](48_higher_morita_traces_and_en_koszul_duality.md)
- 稳定专题区分原始 dg 商与幂等完备化，核对 Balmer 谱的保单位条件、$TC$ 的整系数与 $p$-完成公式、DGM 的连通与幂零假设，以及 Goodwillie 链式法则的中间代数和收敛边界。 [第三十章](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md) · [第三十八章](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md) · [第三十九章](39_goodwillie_calculus_excisive_functors_and_derivatives.md)
- 几何专题按系数、方差和局部模型核对反常层、Riemann–Hilbert 与 exit-path 分类。用穿孔球比较延拓，用穿孔圆盘的 monodromy 算闭点余茎。派生几何的仿射切片取反范畴，并补上相对余切和形式模问题假设。 [第三十一章](31_perverse_sheaves_recollement_and_t_structures.md) · [第三十三章](33_d_modules_riemann_hilbert_and_de_rham_functors.md) · [第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) · [第四十七章](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md)
- 逻辑专题对齐四种逻辑的语法与模型，明确 tripos 的弱幂对象和 univalence 使用的规范映射。分别陈述两种正合完成，用像分解证明核偶商拉回稳定，并用混合 sketch 的有限反例限定可表现性。 [第四十一章](41_categorical_logic_dependent_type_theory_and_univalence.md) · [第四十四章](44_syntactic_categories_classifying_toposes_and_tripos.md) · [第四十五章](45_exact_completions_relations_allegories_and_regular_logic.md) · [第五十五章](55_sketches_doctrines_and_categorical_theories.md)

## 2026-12-10 跨章算例与综合题复校

- 同一个奇偶度数范畴贯穿张量、分次 coend、Day 卷积、内部 Hom 与富 Yoneda。改正富预层 end 的索引方差，并用逐度等化子显示自然性施加了哪些条件。 [第二编](README.md) · [富 Yoneda 算例](10_enriched_categories.md)
- 从稳定范畴的余纤维计算进入反演整数的局部化，再由紧对象进入完美模与 Ind 恢复。两分支环给出紧对象商确需分裂的幂等，双数环上的循环模给出有限生成而不完美的边界。左完备的表述按相容截断塔的比较等价统一。 [第二十六章](26_compact_generation_brown_representability_and_bousfield_localization.md) · [第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md)
- 三点到两点的有限满射贯穿 Čech 神经、分裂图形和切片下降。补齐余单子性转为 Čech 下降所需的全图形 Beck–Chevalley 条件。正则上满给出态射下降，Barr 正合性用于一般对象下降；Galois 分类区分一般单子扩张的预群胚与正规扩张的内部群胚。 [第三十五章](35_barr_beck_lurie_monadicity_and_descent.md) · [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md)
- 高阶代数先讲 active/inert 分解和普通代数的恢复，再进入模、bar 与 Morita 等价。二维拓扑场论与因子化同调集中为章末选读。复核同一双边 bar 在集合中给出单点、在空间中给出分类空间的计算，并直接由非退化配对推导 Frobenius 恒等式。 [第二十二章](22_higher_algebra_and_infinity_operads.md)
- 综合题增加按阅读进度查题的入口。第 3、5、6、10、12、17、30 题改为完整计算，分别检验预层自变换、Day 卷积、层下降、heart 中的核与余核、$E_2$ 乘法、有限滤过微分及实复标量下降。 [综合题](COMPREHENSIVE_EXERCISES.md) · [综合题解](COMPREHENSIVE_SOLUTIONS.md)

## 2026-12-10 教材结构与例题复校

- 主线分别取第一至第七章和第十七至第十九章。高阶路线先建立拟范畴、映射空间与纤维化。二维工具和模型比较集中供选读，walking adjunction 和带标记模型移到章内的主线之后。将第五十六章的幂等分裂置于第二十四章的 Cauchy 完备化之前。[总目录](README.md)
- 普通范畴部分用同一个 $[1]$ 上的预层计算 Yoneda 对应、逐点等化子、密度分解与沿 Yoneda 的 Kan 延拓。右 Kan 公式由左 Kan 证明对偶推出。高阶部分用同一个群胚 $BC_2$ 计算同伦拉回和 Cartesian 截面，并比较离散空间反射内外的推出。[第二章](02_universal_properties_and_yoneda.md) [第十八章](18_limits_adjunctions_in_infinity_categories.md) [第二十三章](23_presentable_infinity_categories_and_localizations.md)
- 增补了有限生成模未必为 $\omega$-紧对象、两次 plus 的作用不同、具右伴随的广义点可能不可表等边界算例。合并第二十四、五十六章的 Karoubi 论证，补足依赖和基变换的典范 mate 计算与普通右推前的映射空间判别。[第十二章](12_presentable_and_accessible_categories.md) [第十四章](14_sites_sheaves_and_topoi.md) [第二十四章](24_profunctors_cauchy_completion_and_correspondences.md) [第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)
- 精简第四十二章等应用专题的重复说明，改以可追踪的计算导入外部输入，并同步改写相应题解。第四十二章区分不交乘法、Weiss 下降、乘法性与局部常值，第四十三章用收敛列检验点值能否检测凝聚态射为同构。[第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md) [第四十三章](43_condensed_sets_solid_modules_and_analytic_categories.md)

## 2026-12-10 并行审校

- 按章节依赖将目录分为八编。原章号继续用于正文、题解和文献定位。目录将 end/coend 放在 Day 卷积和富范畴之前，将正交与弱因子化放在模型范畴之前，将可表现性放在高阶 topos 之前。见 [总目录](README.md)。
- 重新核对普通范畴部分的反例、左右伴随判别、局部有限可表现性的生成方式、模范畴的余极限及层化。附录补齐宇宙大小边界、普通 nerve 内角长边的一致性和 Cartesian 末角提升条件。
- 高阶层论分别陈述 Čech 下降、超下降、超完备化与 Postnikov 收敛。高阶代数区分一般 $\infty$-operad 的公理与对称幺半 $\infty$-范畴的额外提升要求。可达性的 Ind 刻画以等价于 $\operatorname{Ind}_\kappa(C)$ 表述。
- 统一第三十二章和题解对 telescope conjecture 的陈述。高度 $0,1$ 成立。对每个素数的每个高度 $n\ge2$，反例见 [Burklund–Hahn–Levy–Schlank，定理 A](https://arxiv.org/abs/2310.17459)。

## 逐轮审校项目

- [x] 在导言或具体回指处说明先修知识。
- [x] 所有新增符号是否进入 `NOTATION.md`。
- [x] 每个定义是否说明所在宇宙或范畴。
- [x] 每个非平凡命题是否带完整证明或外部输入来源。
- [x] 每个泛性质是否写成自然同构、终对象/始对象或表示性陈述。
- [x] 是否避免把“同构”“等价”“同伦”等词混用。
- [x] $\infty$-范畴章节是否说明模型口径。
- [x] 外部输入定理是否进入 `SOURCES.md` 或章节末尾来源表。
- [x] 每个练习是否在 `SOLUTIONS.md` 中有对应答案。
- [x] 综合题是否在 `COMPREHENSIVE_SOLUTIONS.md` 中有对应答案。
- [x] 新术语是否进入 `TERM_INDEX.md`。
- [x] 新外部输入定理是否进入 `THEOREM_DEPENDENCIES.md`。
- [x] 章节资料源是否进入 `CHAPTER_SOURCE_NOTES.md`。

## 既有审校覆盖与外部输入

- 附录 A 现把嵌套 Grothendieck universes 与 $\mathcal V$-小选择明确列为元理论假设，并证明 $\mathbf{Set}_{\mathcal U}$、$\mathbf{Cat}_{\mathcal U}$、$\operatorname{Nat}$、函子范畴、预层范畴、锥范畴和逗号范畴的大小结论；“所有小极限”固定指 $\mathcal U$-小索引，且已有 $\mathcal V$-小积失败的边界例子。
- 序章至第二章已完成 OET 基础重校：第一章补全“拟逆数据当且仅当完全忠实且本质满”的双向证明并隔离选择使用；第二章区分协变/反变泛元素，补全 Yoneda 在对象和预层两个变量上的自然性，明确表示只唯一到保持泛元素的同构，并用 $BC_2$ 表示给出真正的逐对象非自然反例。原先前置使用第三章余极限语言的“Yoneda 计算原则”已移除。
- 第三至第六章已完成泛性质证明责任重校：极限改写为锥范畴终对象并补全有限极限唯一性；伴随 Hom 双射的双变量自然性、单位余单位等价、泛箭头函子化和伴随结构相容唯一性均已展开证明；Kan 延拓明确泛映射、逗号投影、结构化唯一性、由泛性质强制的函子性，以及只要求特定点态图形（余）极限存在的最小假设。原有 Set 余等化子、创造极限、偏序伴随、密度和 Kan 边界例子继续保留。
- 第八至第十一章已进入终稿化第三轮：补入辫/对称幺半范畴、松幺半函子传代数对象、单子作为代数对象、非辫性例子、闭结构单位和指数律、非闭反例、Day 单位计算、富 Yoneda 全忠实、张量/余张量、集合值 coend 商公式、end/coend 形式 Yoneda 和存在性边界。第五章预层密度定理和第十一章 co-Yoneda 已补为正文证明。
- 第八章 Mac Lane 相干性、第十二章局部可表现范畴伴随函子定理、第十四章 sheaf 化/Giraud、第十六章模型范畴局部化、第十九章 straightening、第二十章稳定同伦范畴三角结构、第二十一章高阶 Giraud、第二十二章高阶代数存在性定理均为外部输入。
- 第十二至第十四章已进入终稿化第四轮：补入预层范畴局部可表现性、强生成子、紧生成对象检测自然同构、Set 有限生成与基数边界、image/coimage、核/余核判别单满、正合函子保持 image/coimage、模范畴 Grothendieck 性、阿贝尔非 Grothendieck 边界、separated 预层、plus 构造、sheaf 极限创建、sheaf 化反射泛性质和几何态射复合；plus 构造完整证明与 Giraud 定理仍作为外部输入。
- 第十五至第十九章已进入终稿化第五轮：补入 2-函子、伪函子、单对象 2-范畴/幺半范畴比较、$\mathbf{Cat}$ 中等价判别、相对范畴、离散模型结构、Quillen 伴随保持 cofibrant/fibrant 对象、nerve 全忠实、ordinary nerve 为 Kan 的群胚判别、标准单纯形计算、左右映射空间模型、ordinary nerve 中等价边判别。
- 同一轮还补入 correspondence 表示性口径、adjunction data 低维展开、walking adjunction、scaled nerve 低维口径、ordinary pullback 恢复、普通 Grothendieck construction、基为点/$[1]$/$[2]$ 的 straightening 低维模型、Cartesian 传输函子、纤维内态射判别和 Cartesian sections。
- 完整 scaled model structure 与 straightening 仍作为外部输入。
- 第二十至第二十三章已进入终稿化第六轮：第二十章补入有限余极限保持推出 exactness 判别和三角同伦范畴边界；第二十一章补入 sheaf 极限逐点计算、objectwise 离散 sheaf 恢复 ordinary sheaf；第二十二章补入普通幺半范畴中 $E_1$-代数恢复和幺半函子传递代数结构；第二十三章补入局部等价映射空间判别和局部对象极限创建。
- heart 阿贝尔性、一般谱序列收敛、hyperdescent 等价、高阶 Giraud、代数范畴 presentability、Ind 刻画、presentable 伴随函子定理和 $\operatorname{Pr}^L$ 幺半结构仍作为外部输入。
- 第二十四至第二十八章已进入终稿化第七轮：第二十四章补入右/左可表示 profunctor 的伴随判别、离散关系例子和完全忠实单位判别；第二十五章补入 mate 对应、低维 exact square 和 Beck-Chevalley 粘合直观；第二十六章补入局部等价的余纤维判别。
- 同一轮还在第二十七章补入 dg Yoneda 全忠实、单对象 dg category/dg algebra 比较和 $0$ 次集中边界；第二十八章补入恒等态射检查、proper compatibility 复合和 recollement 闭支撑恢复。
- $\mathbf{Prof}$ 双范畴相干性、高阶 equipment、Brown 表示性、presentable 稳定商、dg 模模型结构、dg nerve 稳定性、导出 Morita 定理、Hochschild 型 Morita 不变性以及具体几何理论中的六操作存在性仍为外部输入。
- 第二十九至第三十三章已进入终稿化第八轮：第二十九章补入 relative functor 的局部化导出、只倒置同构时的 nerve 恢复和 Dwyer-Kan equivalence 的 $2$-out-of-$3$；第三十章修正 flasque swindle 的加性证明，并补入 localizing invariant 的零判别、additive invariant 的直和公式和 derived Morita 不变性。
- 第三十一至第三十三章补入 recollement 闭支撑 heart、$E$-equivalence、Bousfield equivalent 谱、等价运输 t-结构、heart 和伴随的形式命题。
- Simplicial localization、hammock localization、Bergner-Joyal/Rezk 模型比较、Drinfeld quotient 构造、universal motives、K/HH/THH 局部化、perverse t-结构存在性、BBD gluing、Verdier 对偶 t-exactness、Morava $K$ 理论、Hopkins-Smith 定理、周期性定理、telescope conjecture 的反例定理、fracture square、Bernstein inequality、Riemann-Hilbert、$D$-module 六操作和 Kashiwara equivalence 仍为外部输入。
- 第三十四至第三十八章已进入终稿化第九轮：第三十四章补入派生仿射拉回公式、cotangent complex 零判别和点处切映射的表示性来源；第三十五章补入 comparison functor 与遗忘函子的关系、单子性在等价替换下不变和恒等 Cech descent；第三十六章补入由 $\operatorname{QCoh}$ 判别栈等价、由 $f^*$ 重构态射和 $BG$ 基点环路的张量自同构解释。
- 第三十七至第三十八章补入支撑对平移、三角、张量幂的形式性质、Balmer spectrum 对 tt-functor 的反变函子性、相对 $K/TC$、相对 cyclotomic trace、$THH$ exact sequence 的零判别和相对不变量的 Morita 不变性。
- Derived/spectral stack representability、QCoh compact generation、Lurie-Pridham formal moduli、IndCoh/singular support、Barr-Beck-Lurie、comonadic Barr-Beck、faithfully flat descent、经典/高阶 Tannaka、$\operatorname{QCoh}(BG)\simeq\operatorname{Rep}(G)$、Balmer 分类定理、$\operatorname{Spc}(\operatorname{Perf}(R))$ 计算、有限谱 Balmer spectrum、THH localizing 性、cyclotomic refinement、TC 公式、cyclotomic trace 和 DGM 定理仍为外部输入。
- 第三十九章已补 Goodwillie calculus、reduced/excisive functors、Goodwillie tower、cross-effects、derivatives、chain rule 和收敛入口；$P_nF$ 存在性、Goodwillie 层的齐次性、homogeneous functor 分类、chain rule 和 analytic convergence 仍为外部输入。
- 第四十章已补 motivic spaces、Nisnevich descent、$\mathbb A^1$-localization、$\mathbf{SH}(S)$、motivic 六操作、homotopy purity、Thom spaces、motivic $H\mathbb Z$ 和 compact generation 的生成子检测形式；Morel-Voevodsky 稳定化、复 realization 相容性、motivic 六操作、purity、motivic spectra 和 compact generation 仍为外部输入。
- 第四十一章已补子对象纤维化、regular existential、Heyting implication、locally Cartesian closed categories、$\Sigma_f\dashv f^*\dashv\Pi_f$、comprehension categories、groupoid 恒等类型、univalence 和几何逻辑；elementary topos 内部语言、weak factorization 语义、univalent universes 和 HoTT 的 $\infty$-topos 模型仍为外部输入。
- 第四十二章已补 $\operatorname{Disk}_n$、$E_n$-代数、因子化同调 Kan 延拓定义、圆盘计算、不交并公式、excision、圆周 Hochschild homology、非阿贝尔 Poincare 对偶和 factorization algebras；excision、$\int_{S^1}A\simeq HH(A)$、非阿贝尔 Poincare 对偶和局部常值 factorization algebra 分类仍为外部输入。
- 第四十三章已补 profinite 站点、condensed sets、离散嵌入全忠实、拓扑空间凝聚化、condensed abelian groups、solidification、solid tensor product、solid modules、solid derived categories 和 analytic rings；condensed topos 结构、投射生成元、solidification 存在性和 analytic rings 理论仍为外部输入。
- 第四十四章已补语法范畴、有限极限理论、coherent 逻辑、分类 topos、泛模型、泛模型中几何 sequent 的保持方向、tripos、generic predicate 和 tripos-to-topos；语法范畴泛性质、分类 topos 存在性、tripos-to-topos 和 PER 表示仍为外部输入。
- 第四十五章已补关系复合、函数图像关系、对角关系单位、反向 involution、关系复合结合律与单调性、regular/exact completion、effective equivalence relations、allegory 和 regular 公式的关系解释；regular completion、exact completion、allegory 与 exact category 表征仍为外部输入。
- 第四十六章已补 cohesive 伴随串、shape/flat/sharp 模态、left exact modality、局部对象有限极限闭性、modal type theory、differential cohesion、de Rham shape 和 cohesive cohomology；cohesive $\infty$-topos 实例、differential cohesion 和 modal HoTT 完整语义仍为外部输入。
- 第四十七章已补 conically stratified spaces、exit paths、exit-path $\infty$-category、单 stratum exit/singular 比较、constructible sheaves、exit 分类、recollement 粘合、perverse sheaf 组合骨架和层化因子化同调；exit simplicial set 的 quasi-category 性、constructible sheaves 分类和层化 excision 仍为外部输入。
- 第四十八章已补 higher Morita $(\infty,n)$-categories、Morita 等价的等价关系性、smooth/proper、Morita trace、HH 与因子化同调、higher traces、增广 $E_n$-代数、Koszul dual 和 factorization/Koszul 对偶；higher Morita 构造、fully dualizable 判别、higher trace 定理和 $E_n$-Koszul duality 仍为外部输入。
- 第四十九章已补 derivator、coproduct-product 后果、同伦 Kan 延拓、点态公式、stable derivator、与 $\infty$-范畴的比较；derivator 来源、点态公式完整定理、稳定 derivator 三角结构仍为外部输入。
- 第五十章已补 stacks、descent datum、isomorphism presheaf 的 sheaf 性、torsors、classifying stacks、gerbes、Cech cocycles 和 higher stacks；$BG$ stack 性、$H^1$ torsor 分类、$H^2$ gerbe 分类和 higher hyperdescent 仍为外部输入。
- 第五十一章已补 descent category、effective descent、effective descent 的同构不变性、monadicity 判别、categorical Galois structure、covering、normal extension、Galois groupoid 和有限 Galois descent；topos/regular effective descent、Galois structures 和 normal extensions/groupoid actions 对应仍为外部输入。
- 第五十二章已补 polynomial functors、containers、species、analytic functors、W-types、多项式单子、list monad 和 Set 一元多项式函子保 pullback；W-types 存在性、多项式单子与 operads 的一般等价仍为外部输入。
- 第五十三章已补 $\infty$-cosmos、homotopy 2-category、equivalences、equivalence 的 $2$-out-of-$3$、isofibrations、adjunctions、modules 和模型无关性；$\infty$-cosmos 例子、伴随定义等价、modules/weighted limits 理论仍为外部输入。
- 第五十四章已补正交性、正交因子化系统、Set 中 epi-mono 分解、局部对象、弱因子化系统、retract 闭包和 OFS 中同构与复合闭包；小对象论证和 cofibrantly generated weak factorization systems 仍为外部输入。
- 第五十五章已补 sketches、有限积理论、doctrines、essentially algebraic theories、小范畴的有限极限 sketch、模型 full subcategory 和模型对目标函子后合成稳定；sketch 模型范畴可表现性仍为外部输入。
- 第五十六章已补幂等分裂、Karoubi 包络、幂等完备、绝对余极限、分裂 coequalizer、Cauchy completion 和 Karoubi 包络幂等性；富 Cauchy completion 的一般绝对权重理论仍为外部输入。
- 全书统一审查已执行：编号引用解析无缺失、无重复编号，外部输入标签已统一为“外部输入定理”，综合答案中过期的第 12 章伴随函子定理引用已修为 12.16，正文和答案中的跳步表述已改为具体理由。
- 术语索引、章节来源注释和外部输入依赖图已经建立；若将来新增章节，必须同步维护这些文件。
- 范围边界已在附录 F 固定：修订范围控制在范畴论本体；外部领域深定理只登记为外部输入，不在本书内部闭合。
- 附录 G 已固定终稿化标准；本轮已按该附录完成统一审查。

## 既有题解与引用审校

1. 第三至第二十八章的短答案已抽查；第九至第十六章和第二十二、二十三、二十六章中最薄的核心条目已升级为逐步证明或可核查说明。
2. 可达、可表现、sketch、doctrine、局部化、正交/弱因子化系统、Karoubi/Cauchy completion 和 $\infty$-cosmos 的内部依赖链已保持在范畴论本体范围内，外部领域深定理继续作为外部输入。
3. 核心章节“例子/反例/边界条件”已经在正文中稳定；答案引用由 `validate.py` 覆盖检查。
4. `SOLUTIONS.md` 与 `COMPREHENSIVE_SOLUTIONS.md` 已覆盖全部章末练习和综合题；短答案保留在纯定义或直接计算题中。
5. `THEOREM_DEPENDENCIES.md` 已补入正文编号索引；术语索引、章节来源注释和外部输入依赖图之间的关系已稳定。除非发现范畴论本体缺口，不再横向扩展章节范围。
