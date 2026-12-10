# 凝聚数学讲义：第二卷

作者：Glen Li 和 GPT 6.2 Sol

本卷讨论如何把 Dirac 组合延拓到测度对象，以及这个延拓条件怎样决定张量、换底与推前。
整值测度得到 solid 模。给凝聚底环指定测度，可以得到解析模。实系数的受控测度给出
liquid 向量空间。各章在首次需要时陈述外部输入的适用条件，形式推论与算例在书内展开。
[外部输入表](D_precise_input_theorem_register.md)

## 写作边界

共同先修是凝聚阿贝尔群、极不连通测试空间上的局部提升、投射分解与派生张量，以及
自由 solid 对象的 Dirac 映射。可在第一卷按下列位置补齐。

- 局部满射和投射生成元见第一卷[第四章](../volume-1/04_condensed_abelian_groups.md)及[第七章](../volume-1/07_free_objects_and_projectives.md)。
- 投射分解和 Tor 的计算见第一卷[第十一章](../volume-1/11_derived_tensor_and_tor.md)。Dirac 判别见[第十二章](../volume-1/12_solid_abelian_groups.md)。
- 余纤维、映射谱和稳定局部化的记号在本卷第一章与[附录 C](C_bousfield_localization_formalism.md)给出。涉及幺半局部化时可随第四章参照[附录 E](E_localization_technical_lemmas.md)。

## 阅读路线

| 授课路线 | 正文顺序 | 最小专题先修与随读附录 |
| --- | --- | --- |
| 泛函分析与复几何 | 序章 → 第 1 章 §1.1–1.4 → 第 3–5 章 → 第 7 章 §7.4–7.5 → 第 8 章 | 会使用 Banach 完备性、Fréchet 闭子空间商和开映射定理。随第 5 章读[附录 P](P_liquid_frechet_complexes_and_closed_range.md)并做 5.4、P.1，随对偶读[附录 F](F_adjoint_functor_and_projection_formula.md)及 F.3。复流形上的计算在[卷三](../volume-3/README.md)接续。 |
| Solid 与非阿基米德几何 | 序章 → 第 1–4 章 → 第 6–7 章 | 熟悉环的局部化和整闭包。赋值的定义在第 6 章给出。随第 4 章读[附录 E](E_localization_technical_lemmas.md)并做 E.3、E.4。随第 6 章读[附录 G](G_cech_descent_and_totalization.md)、[附录 Y](Y_rational_descent_proof_modules.md)并做 6.4、Y.3。 |

首次授课可把章末题用于课后核对。直接查附录答案可用[基础附录题解](SOLUTIONS.md#基础附录习题)。
各深层输入的证明模块和选读题可在完成对应章节后读。

## 正文

- [序章](00_preface_and_scope.md)
- [第 1 章 Solid 派生范畴](01_solid_derived_categories.md)
- [第 2 章 Solid 环与模](02_solid_rings_and_modules.md)
- [第 3 章 解析环的公理](03_analytic_rings_formal_conditions.md)
- [第 4 章 解析化与 Bousfield 局部化](04_analyticization_and_bousfield_localization.md)
- [第 5 章 Liquid 向量空间与 Fréchet 正合列](05_liquid_vector_spaces.md)
- [第 6 章 离散 Huber pair 与 rational 下降](06_discrete_huber_pairs_and_analytic_rings.md)
- [第 7 章 紧支撑推前、投影公式与相干对偶](07_coherent_duality_and_f_shriek.md)
- [第 8 章 复几何应用的范畴语言](08_complex_geometry_language.md)

## 查阅附录

- **外部定理与例子。** [A 证明路线](A_input_theorems_and_proof_roadmap.md)、
  [B 例子与类型检查](B_worked_examples_and_type_checks.md)、
  [D 输入定理登记](D_precise_input_theorem_register.md)、
  [AA 核心定理图谱](AA_scholze_clausen_scholze_core_theorem_atlas.md)。
- **通用范畴工具。** [C 局部化](C_bousfield_localization_formalism.md)、
  [E 局部化技术](E_localization_technical_lemmas.md)、
  [F 伴随与投影公式](F_adjoint_functor_and_projection_formula.md)、
  [G Čech nerve](G_cech_descent_and_totalization.md)、
  [H 紧生成](H_compact_generation_and_generator_tests.md)、
  [K 幺半局部化](K_monoidal_bousfield_localization_details.md)、
  [L 内部 Hom](L_closed_monoidal_localization_and_internal_hom.md)、
  [O 可展示稳定局部化](O_presentable_localization_and_exactness.md)。
- **Solid。** [M 生成核与反射](M_solid_localization_generation_and_completion.md)、
  [Q 主定理包](Q_solid_main_theorem_package.md)、
  [V 反射存在性的证明](V_solidification_reflection_proof.md)、
  [W 张量理想性](W_solid_tensor_ideal_proof_modules.md)。
- **Analytic。** [I 公理与反例](I_analytic_ring_axioms_and_failure_modes.md)、
  [N 解析下降与有理局部化](N_analytic_descent_and_rational_localization_obligations.md)、
  [R 主定理包](R_analytic_main_theorem_package.md)、
  [X 解析局部化](X_analytic_localization_proof_modules.md)、
  [Y Rational 下降证明](Y_rational_descent_proof_modules.md)。
- **Liquid。** [J Banach–Fréchet 对象](J_liquid_banach_frechet_boundaries.md)、
  [P 闭值域与上同调比较](P_liquid_frechet_complexes_and_closed_range.md)、
  [S 主定理包](S_liquid_main_theorem_package.md)、
  [Z 经典空间的凝聚化与正合性](Z_liquid_realization_proof_modules.md)。
- **跨卷依赖。** [T 主线定理的使用位置](T_mainline_closure_theorem.md)。

## 资料

正文习题按原题号查阅。[正文题解](SOLUTIONS.md#正文习题)

[资料来源](SOURCES.md) · [符号约定](NOTATION.md)
