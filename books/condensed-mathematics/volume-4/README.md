# 凝聚数学讲义：第四卷

作者：Dr. Stochastic Parrot  
副题：形式化、计算与例子

本卷适合配合前三卷做计算。卷一第一至三章的层与覆盖配第二章，随后可用第一章把
匹配族写成可检查的规格。学过投射分解与张量后读第三章，先算一个循环群的 Ext 和
Tor。第四至六章分别用卷二的 solid 张量、解析环与 Fréchet 提升做测度和正合性计算。
第七章需要概形和 étale 映射，第八章还需要谱、同伦群和稳定范畴的基本知识。

## 计算与形式化

1. [序章：把定义变成可复核计算](00_preface_and_scope.md)
2. [第一章：匹配族的机器可检规格](01_formalized_condensed_mathematics.md)
3. [第二章：站点、覆盖与 sheaf 条件的计算](02_site_and_sheaf_computations.md)
4. [第三章：Ext 与 Tor 的投射分解计算](03_ext_tor_computation_templates.md)
5. [第四章：solid 张量积例子](04_solid_tensor_examples.md)
6. [第五章：从 Dirac 组合到测度](05_analytic_ring_examples.md)
7. [第六章：liquid 化中的连续性与正合性](06_liquid_functional_analysis_examples.md)

## pro-étale、凝聚谱与六函子

- [第七章：两个站点上的投射局部对象](07_pro_etale_and_condensed.md)
- [第八章：凝聚谱、解析局部化与六函子](08_catalogue_and_open_problems.md)

第八章先用两点覆盖比较同伦等化子与 Čech totalization，再复用第三章的 Ext/Tor 分解
与第五章的 Dirac 余纤维。若先读几何部分，可按
第七章的 pro-étale 比较、附录 E 的凝聚基本群例子、第八章的六函子构造顺序阅读。

## 附录

- 形式化与证明义务见[附录 A](A_formalization_blueprints.md)与
  [附录 F](F_formal_proof_obligations_for_condensed_basics.md)。
- 计算样板与类型检查见[附录 B](B_worked_solutions_and_computations.md)与
  [附录 C](C_solid_analytic_liquid_type_checks.md)。
- 站点比较、凝聚同伦和谱值正交分别见[附录 D](D_pro_etale_comparison_details.md)、
  [附录 E](E_current_directions_pyknotic_and_homotopy.md)与
  [附录 G](G_condensed_spectra_and_pyknotic_interfaces.md)。

## 资料

[正文题解](SOLUTIONS.md#正文习题) · [附录 E–G 题解](SOLUTIONS.md#附录-e) ·
[资料来源](SOURCES.md) · [符号约定](NOTATION.md)
