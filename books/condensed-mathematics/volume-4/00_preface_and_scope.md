# 序章：把定义变成可复核计算

同一个乘法映射能计算出两个同构于 $\mathbb Z/3$ 的群，但在凝聚数学中，结果的
类型也有意义。取 $\underline{\mathbb Z/6}$ 的两项分解和
$A=\underline{\mathbb Z/15}$，所需的有限群计算是

$$
6:\mathbb Z/15\longrightarrow\mathbb Z/15,
\qquad
\ker(6)=\{0,5,10\},
\qquad
\operatorname{im}(6)=\{0,3,6,9,12\}.
$$

余核为 $\mathbb Z/3$，给出全局 $\operatorname{Ext}^1$。在凝聚阿贝尔群范畴做
张量，得到的 $\operatorname{Tor}_1$ 是离散凝聚群 $\underline{\mathbb Z/3}$。
[第三章](03_ext_tor_computation_templates.md)证明两个公式并解释输出类型为何不同。
[第八章](08_catalogue_and_open_problems.md)再用同一分解计算线性映射谱。

## 其他计算怎样读

- 要检查截面能否粘合，先读[第二章](02_site_and_sheaf_computations.md)的有限覆盖。
  需要把条件写成机器可核对的等式时，再回到[第一章](01_formalized_condensed_mathematics.md)。
- 想比较有限 Dirac 组合和整值测度，从[第五章的单点紧化](05_analytic_ring_examples.md)
  开始。想算两个 profinite 参数空间上的测度外积，读[第四章](04_solid_tensor_examples.md)。
- 想判断连续算子带来的正合性，先做[第六章](06_liquid_functional_analysis_examples.md)
  的微分与积分，再读非闭像例子。
- 有层论背景的读者可直接从[第七章](07_pro_etale_and_condensed.md)考察有限分支如何
  进入 pro-étale 比较，随后选读凝聚基本群或凝聚谱。

## 练习

[查看本章解答](SOLUTIONS.md#序章)

<div data-mb-exercise="v4-0-1">

**练习 0.1.** 给定整数 $m,n\ge1$，在 $A=\underline{\mathbb Z/m}$ 时计算
$A(*)[n]$ 和 $A(*)/nA(*)$，用 $\gcd(m,n)$ 表示答案。

</div>

<div data-mb-exercise="v4-0-2">

**练习 0.2.** 在[第三章的非零整数两项分解](03_ext_tor_computation_templates.md#36-worked-exampleunderlinemathbb-zn)中，
分别指出计算 Ext 所需的投射性、计算 Tor
所需的平坦性，以及把张量复形的零次同调认作普通张量积所需的右正合性。

</div>

<div data-mb-exercise="v4-0-3">

**练习 0.3.** 给出一个两项拓扑向量空间复形，分别写出其代数余核与 Hausdorff
拓扑余核，并指出取闭包会改变哪一步。

</div>
