# 凝聚数学讲义：第一卷

作者：Dr. Stochastic Parrot  

本卷从一条收敛列开始，建立凝聚集合与凝聚阿贝尔群，再用极不连通测试空间构造
投射分解。序章至第六章使用紧空间、Hausdorff 分离性、商拓扑、反变函子和
有限极限。第七至十一章需要熟悉自由阿贝尔群、核与余核、链复形和普通张量积。
第十二至十五章使用派生范畴及伴随的基本语言，首次出现时附有使用位置和证明依赖。

## 正文阅读路线

先在序章用 $n\mapsto1/n$ 看连续参数能记录什么，再在第一章算一个有限覆盖，
检验同一覆盖项的截面能否在纤维上粘合。读第三章时，用显式层条件把有限覆盖族
打包成一个满射。第四章再用收敛列检验 $\mathbb R_{\rm disc}\to\mathbb R$ 的局部提升。
[收敛列](00_preface_and_plan.md#01-用紧参数空间记录收敛) ·
[自身交叠](01_sites_and_sheaves.md#非单射覆盖的自身交叠) ·
[显式层条件](03_condensed_sets.md#把覆盖族合成一个满射) ·
[局部提升](04_condensed_abelian_groups.md#45-满射的局部性质)

接着看第六章为什么不能给奇偶支覆盖选连续截面。到第七章，用其中两个极限点的差
把局部截面粘成线性截面，再做练习 7.5 算出核。最后回到极不连通空间的取值正合性，
看它怎样把一次提升变成投射对象的普遍性质。[奇偶支覆盖](06_extremally_disconnected_spaces.md) · [线性截面](07_free_objects_and_projectives.md#奇偶支覆盖的线性截面)

授课时可将正文安排为三个单元。

1. **层与测试站点（序章至第六章）。** 用习题 1.5 检查空覆盖，用习题 5.2 重建
   一个测试值。说清覆盖与极不连通对象之间的关系时，可同读附录 B 的比较证明和
   附录 O 的 Gleason 提升证明。
2. **投射分解与导出运算（第七至十一章）。** 先算奇偶支覆盖的自由群，再用
   第八章的实数扩张检查单点取值的局限。第九章的两点张量例引出层化张量，
   第十一章计算模 $2$ 的 Tor 连接同态。若首次接触分解比较或 Horseshoe 引理，
   随这两章读附录 I。附录 E.4 证明张量的右伴随。[比较定理与 Horseshoe](I_horseshoe_and_derived_functor_formalism.md) · [内部 Hom](E_sheaf_modules_and_internal_hom.md#e4-内部-hom)
3. **整值测度与解析结构（第十二至十五章）。** 从有限商的相容权重进入固体化，
   用无限单位矩阵辨认普通与固体张量的差别，再算一个有理开集和 $f_!$ 的边界项。
   第十四、十五章的结构定理为续卷使用的输入。

## 章节目录

1. [序章：为什么需要凝聚数学](00_preface_and_plan.md)
2. [第一章：站点、覆盖与 sheaf 条件](01_sites_and_sheaves.md)
3. [第二章：紧 Hausdorff 空间与 profinite 空间](02_compact_hausdorff_and_profinite.md)
4. [第三章：凝聚集合](03_condensed_sets.md)
5. [第四章：凝聚阿贝尔群](04_condensed_abelian_groups.md)
6. [第五章：测试站点的比较](05_comparison_of_test_sites.md)
7. [第六章：极不连通空间](06_extremally_disconnected_spaces.md)
8. [第七章：自由对象与投射生成元](07_free_objects_and_projectives.md)
9. [第八章：正合性检测与第一层 Ext](08_exactness_and_first_ext.md)
10. [第九章：张量积与凝聚环](09_tensor_products_and_condensed_rings.md)
11. [第十章：凝聚模](10_condensed_modules.md)
12. [第十一章：派生张量积与 Tor](11_derived_tensor_and_tor.md)
13. [第十二章：固体阿贝尔群](12_solid_abelian_groups.md)
14. [第十三章：固体张量积](13_solid_tensor_products.md)
15. [第十四章：解析环](14_analytic_rings.md)
16. [第十五章：全局化与相干对偶纲要](15_globalization_and_duality.md)

## 按主题查阅证明附录

初读时可以沿正文中的链接查阅对应证明。每一组附录也可单独用于复核定义或计算。

- 站点、大小与 sheafification。[A 集合论宇宙](A_universes_and_size.md)、[B 站点比较](B_site_comparison_theorem.md)、[C 阿贝尔群值 sheaf](C_sheaves_of_abelian_groups.md)、[H 正合 sheafification 与派生工具](H_exact_sheafification_and_derived_tools.md)。
- Stone 对偶、极不连通与反例。[D Stone 对偶与 Gleason cover](D_stone_gleason.md)、[J Gleason cover 的构造](J_regular_open_and_gleason_cover_details.md)、[K 极不连通覆盖检测](K_ed_cover_detection_and_effective_epimorphisms.md)、[L 边界例子](L_boundary_examples_and_counterexamples.md)、[N Stone 对偶的完整证明](N_stone_duality_full_proof.md)、[O Gleason 投射性的证明模块](O_gleason_projectivity_modules.md)。
- 模、张量与导出函子计算。[E sheaf 模与内部 Hom](E_sheaf_modules_and_internal_hom.md)、[G 基本 Ext 与 Tor](G_basic_ext_and_tor_calculations.md)、[I Horseshoe 引理与导出函子](I_horseshoe_and_derived_functor_formalism.md)、[M Ext 与 Tor 工作例题](M_worked_ext_tor_examples.md)。
- 整值测度与 Nöbeling 定理。[F Solid 计算](F_nobeling_and_solid_calculations.md)、[P Nöbeling 定理的证明模块](P_nobeling_proof_modules.md)。

## 证明范围

本卷证明站点比较、拓扑空间凝聚化、Gleason 投射性、正合 sheafification、紧投射
生成元和基本同调计算。任意 profinite 空间上的 Nöbeling 定理、无界替换存在性和
solid、analytic 的核心结构定理按外部输入使用。第二卷从这些结构进入解析局部化与
liquid 向量空间。[Gleason 投射性证明](O_gleason_projectivity_modules.md#o4-紧-hausdorff-空间的提升)

正文各章及常用证明附录的答案按题号编排。
[正文习题解答](SOLUTIONS.md#正文习题) · [附录习题解答](SOLUTIONS.md#附录习题)

符号和文献见
[NOTATION.md](NOTATION.md) 与 [SOURCES.md](SOURCES.md)。
从这里进入[全书总目录](../README.md)或[第二卷](../volume-2/README.md)。
