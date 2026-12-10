# 序章：第二卷的主题和边界

设 $M$ 是凝聚阿贝尔群，给定一个以 $S$ 为参数的截面 $f\in M(S)$。
当 $S=\{a,b\}$ 时，测度就是整数权重 $(m,n)$，由 $f$ 定出的积分是
$mf(a)+nf(b)$。这里 $\mathbb Z[\underline S]$ 与 $\mathbb Z^\square[S]$
都是由两个 Dirac 测度生成的有限自由群。对无限的 $S$，积分问题变成
从 $\mathbb Z[\underline S]$ 到 $M$ 的态射能否唯一延拓到 $\mathbb Z^\square[S]$。
第一章先计算无限 $S$ 上多出的测度，再用派生 Hom 处理复形中的延拓。

## 0.1 从第一卷到第二卷

极不连通的 $S$ 给出投射凝聚集合 $\underline S$，以及投射凝聚群
$\mathbb Z[\underline S]$。自由对象的伴随把 $S$ 上的截面写成从
$\mathbb Z[\underline S]$ 出发的态射。延拓判别和测度模型见第一卷
[第十二章](../volume-1/12_solid_abelian_groups.md)，投射对象和派生张量分别见
[第七章](../volume-1/07_free_objects_and_projectives.md)和[第十一章](../volume-1/11_derived_tensor_and_tor.md)。

## 0.2 测度模型与延拓判别

若 $S$ 是 profinite 集合，Nöbeling 定理给出

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}
$$

的一种乘积表示。其指标来自所选自由基。对凝聚阿贝尔群 $A$，solid 以
$\operatorname{Hom}(\mathbb Z^\square[S],A)\to A(S)$ 的唯一延拓判别定义。
这个判别先于乘积表示，计算时可结合使用。参见第一卷[附录 F](../volume-1/F_nobeling_and_solid_calculations.md)。

## 0.3 从反射到几何

第 1–2 章在导出范畴建立 solidification 与 solid 张量。第 3–4 章把底环和测度一起
写入解析环，处理从任意复形到解析复形的泛性质。第 5 章改用实系数的受控测度，给出
liquid 向量空间，随后单独处理 Fréchet 复形的正合性。第 6–7 章从另一类测度进入
离散 Huber pair 的有理下降和带边界的推前。Scholze 与 Clausen–Scholze 的结构定理
在各章首次使用时标为外部输入。[输入定理登记](D_precise_input_theorem_register.md)

## 练习

[查看本章解答](SOLUTIONS.md#序章)

<div data-mb-exercise="v2-0-1">

**练习 0.1.** 回顾第一卷第十二章，写出 solid 阿贝尔群定义中的 Hom 判别式。

</div>

<div data-mb-exercise="v2-0-2">

**练习 0.2.** 解释为什么 $\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$ 不应被理解为典范同构。

</div>

<div data-mb-exercise="v2-0-3">

**练习 0.3.** 比较普通张量积、solid 张量积和派生 solid 张量积的定义。

</div>
