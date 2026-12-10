# 凝聚数学讲义：第三卷

作者：Dr. Stochastic Parrot  
状态：输入定理型严格教材稿
副题：复几何与相干对偶

本卷研究复解析空间上的相干层、导出全局截面和对偶。

## 正文阅读顺序

读序章的射影直线算例只需多项式、Laurent 级数和核与余核。序章先给出线丛的
转移函数，所用仿射无环性可随用随查。系统阅读第一至七章时，宜掌握层的茎、
正合列、链复形和导出函子。多复变与椭圆理论的深层结果按正文所写版本使用。
[射影直线的代数 Čech 计算](H_p1_line_bundle_cech_calculation.md) ·
[经典输入](F_classical_complex_geometry_prerequisites.md)

读到第三章 §3.6 时，可回查第二卷第五章的两个结果。推论 5.6 把每个 Fréchet
空间送入 liquid 范畴，推论 5.11 用连续参数提升处理满射。第四章的射影直线
算例用两个积分找出一条这样的满射。若要跟进 Clausen–Scholze 的解析模型，
另需第二卷的完备模、解析换底与伴随。第八章用到张量–内部 Hom 伴随。
[凝聚对象](../volume-1/03_condensed_sets.md) ·
[Fréchet 连续参数提升](../volume-2/05_liquid_vector_spaces.md) ·
[第二卷阅读顺序](../volume-2/README.md)

1. [序章：从函数空间到复几何定理](00_preface_and_goals.md)
2. [第一章：复解析空间的凝聚语言](01_complex_analytic_spaces_condensed_language.md)
3. [第二章：相干层、perfect 复形与点支撑例子](02_coherent_sheaves_and_derived_categories.md)
4. [第三章：Dolbeault resolution 与 liquid 复形](03_dolbeault_complexes_and_liquid_modules.md)
5. [第四章：相干上同调有限性](04_finiteness_of_coherent_cohomology.md)
6. [第五章：Serre 对偶](05_serre_duality.md)
7. [第六章：GAGA](06_gaga.md)
8. [第七章：Grothendieck-Hirzebruch-Riemann-Roch](07_hirzebruch_riemann_roch.md)
9. [第八章：紧支撑推前、换基与对偶](08_six_functors_and_outlook.md)

## 贯穿计算：$\mathbb P^1$ 上的 $\mathcal O(-3)$

1. 在序章算出代数上同调，再到第四章检查同样的两个 Laurent 系数为何从全纯函数的
   无穷级数中留下。[序章](00_preface_and_goals.md) ·
   [解析计算](04_finiteness_of_coherent_cohomology.md#45-worked-examplemathbb-p1-上的-mathcal-od)
2. 在第四章将两个 Laurent 代表换成光滑形式。两个连续积分给出闭值域，再为
   带 profinite 参数的任意形式族求出其两个上同调坐标。
   [从 Laurent 代表到凝聚上同调](04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调)
3. 固定 $([z^{-2}],[z^{-1}])$ 的顺序。在第五章用截面基 $(1,z)$ 读取两个留数，
   第六章逐个追踪两条代表。[积分与留数](05_serre_duality.md#积分与留数的归一化) ·
   [Čech 比较](06_gaga.md#65-mathbb-p1-上的-čech-解析化比较)
4. 在第七章用 $\operatorname{ch}(\mathcal O(-3))\operatorname{td}(T_{\mathbb P^1})$
   的顶次积分重新得到 $\chi=-2$。[特征类计算](07_hirzebruch_riemann_roch.md#75-worked-examplemathbb-p1-上的两种-d1)

一般次数及高维的展开见[附录 H](H_p1_line_bundle_cech_calculation.md)、
[附录 T](T_projective_space_serre_duality.md)和
[附录 U](U_hrr_for_projective_space_line_bundles.md)。

## 按主题查附录

### 定理来源与跨章依赖

- [附录 A：复几何定理的证明路线](A_proof_roadmap_for_complex_geometry.md)
- [附录 B：经典语言与凝聚语言对照](B_classical_to_condensed_dictionary.md)
- [附录 F：经典复几何输入定理的精确形式](F_classical_complex_geometry_prerequisites.md)
- [附录 G：复几何主定理的依赖链](G_dependency_chain_for_complex_geometry.md)
- [附录 AQ：复几何主定理包与凝聚闭包](AQ_main_theorem_package_and_condensed_closure.md)
- [附录 AR：Clausen-Scholze 复几何核心定理图谱](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

### 射影空间与对偶计算

- [附录 D：Dolbeault 与 Serre 对偶计算模型](D_dolbeault_and_serre_calculations.md)
- [附录 E：GAGA 与 Riemann-Roch 例子](E_gaga_and_riemann_roch_examples.md)
- [附录 H：$\mathbb P^1$ 上线丛上同调的 Čech 计算](H_p1_line_bundle_cech_calculation.md)
- [附录 S：射影空间上线丛上同调的单项式计算](S_projective_space_cohomology_bott_basic.md)
- [附录 T：射影空间上线丛的 Serre 对偶](T_projective_space_serre_duality.md)
- [附录 U：射影空间线丛的 Hirzebruch-Riemann-Roch](U_hrr_for_projective_space_line_bundles.md)

### Stein、局部解析与层上同调

- [附录 C：Stein、Cech 与相干分解](C_stein_cech_and_coherent_resolutions.md)
- [附录 I：Čech 超上同调与谱序列](I_cech_hypercohomology_and_spectral_sequences.md)
- [附录 N：Fine sheaf 与 Dolbeault resolution 细节](N_fine_sheaves_and_dolbeault_resolution_details.md)
- [附录 R：Dolbeault 局部正合的解析骨架](R_dolbeault_local_poincare_details.md)
- [附录 V：Stein、Cartan 定理与相干层工具](V_stein_cartan_and_coherent_sheaf_tools.md)
- [附录 W：正则局部环与相干层有限分解](W_regular_local_rings_and_coherent_resolutions.md)
- [附录 AB：Cartan A/B 的证明模块](AB_cartan_theorems_proof_modules.md)
- [附录 AF：Weierstrass 与 Oka coherence 的局部代数](AF_weierstrass_oka_coherence_local_algebra.md)
- [附录 AG：Runge、Cousin 与 Cartan B 的机制](AG_runge_cousin_and_cartan_b_mechanism.md)
- [附录 AH：Hörmander L2 方法与 Stein 消没](AH_hormander_l2_and_stein_vanishing.md)
- [附录 AL：Weierstrass 除法的估计形式](AL_weierstrass_division_estimates.md)
- [附录 AM：Hörmander 基本估计与闭值域步骤](AM_hormander_basic_estimate_and_closed_range.md)

### 相干有限性、对偶与六函子

- [附录 J：Serre 对偶的形式证明层](J_serre_duality_formalism.md)
- [附录 L：Fredholm-Hodge 有限性的形式证明层](L_fredholm_hodge_finiteness.md)
- [附录 M：有限分解、谱序列与有限性边界](M_finite_resolutions_and_spectral_sequence_finiteness.md)
- [附录 O：从向量丛对偶到相干层 Ext-Serre 形式](O_vector_bundle_to_coherent_serre_formal_reduction.md)
- [附录 X：从向量丛情形传播相干上同调有限性](X_finiteness_from_vector_bundle_cases.md)
- [附录 Z：椭圆复形与 Hodge 定理接口](Z_elliptic_complexes_and_hodge_theorem.md)
- [附录 AA：由 Hodge 理论推出向量丛 Serre 对偶](AA_vector_bundle_serre_duality_from_hodge.md)
- [附录 AC：Grauert 直接像定理与有限性](AC_grauert_direct_image_and_finiteness.md)
- [附录 AD：Dualizing complex 与一般 Serre 对偶](AD_dualizing_complex_and_general_serre_duality.md)
- [附录 AJ：Grothendieck duality 的构造义务](AJ_grothendieck_duality_construction_obligations.md)
- [附录 AN：Grauert 定理的 Banach 复形证明模块](AN_grauert_banach_complex_and_direct_images.md)

### GAGA 与 Riemann--Roch

- [附录 K：GAGA 与 Riemann-Roch 的形式推论](K_gaga_and_riemann_roch_formal_consequences.md)
- [附录 P：特征类、Chern character 与 Riemann-Roch 的形式代数](P_characteristic_classes_and_riemann_roch_algebra.md)
- [附录 Q：GAGA 的 properness、反例与导出比较细节](Q_gaga_properness_and_derived_comparison_details.md)
- [附录 Y：Projective GAGA 的证明结构](Y_projective_gaga_proof_architecture.md)
- [附录 AE：Grothendieck-Riemann-Roch 的一般形式](AE_grothendieck_riemann_roch_general_formalism.md)
- [附录 AI：Projective GAGA 的 graded module 细节](AI_projective_gaga_graded_module_details.md)
- [附录 AK：Deformation to the normal cone 与 GRR 证明模块](AK_deformation_to_normal_cone_and_grr_modules.md)
- [附录 AO：形式函数、形式 GAGA 与代数化](AO_formal_functions_and_gaga_algebraization.md)
- [附录 AP：GRR 的局部化与推前相容](AP_grr_localization_and_pushforward_compatibility.md)

## 资料

[资料来源](SOURCES.md) · [符号约定](NOTATION.md) · [分卷题解](SOLUTIONS.md)

形式化、更多计算与边界例子见 [第四卷](../volume-4/README.md)。
