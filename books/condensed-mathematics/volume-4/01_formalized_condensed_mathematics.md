# 第一章：匹配族的机器可检规格

设 $\{0,1\}$ 与 $\{1,2\}$ 上各有一个函数，二者在 $\{1\}$ 上相同。要把这个粘合
写进证明器，可先构造“满足相容条件的函数对”，再给限制与粘合两个互逆映射。
本章用这个三点例子说明哪些类型与等式需要写明，并指出 Mathlib 中对应的层条件。

## 1.1 输入数据与大小层级

固定 Grothendieck universe $\mathcal U$。设 $\mathcal C$ 是
$\mathcal U$-小范畴，具有初对象和有限纤维积；设

$$
F:\mathcal C^{op}\to\mathbf{Set}_{\mathcal U}
$$

为预层。一个以有限类型 $I$ 索引的覆盖数据包括对象 $U$、对象族 $U_i$、态射
$p_i:U_i\to U$，以及该族属于给定预拓扑的证明。

对 $i,j\in I$，选择拉回方块

$$
\begin{matrix}
U_{ij}&\xrightarrow{\pi_2}&U_j\\
\downarrow\pi_1&&\downarrow p_j\\
U_i&\xrightarrow{p_i}&U .
\end{matrix}
$$

相容性依赖这两条投影，即使 $i=j$ 也仍有两个投影。记录拉回的泛性质后，给定
两条到 $U$ 复合相同的箭头，就能沿唯一的箭头进入交对象。

空索引 $I=\varnothing$ 也要保留。若空族覆盖初对象 $0$，sheaf 条件将强制
$F(0)$ 为单点集合，不能用“覆盖非空”的实现悄悄删掉。

## 1.2 匹配族与 restriction 映射

**定义 1.1.** 覆盖 $\mathfrak U=(U_i\to U)_{i\in I}$ 的匹配族集合为

$$
\operatorname{Match}_F(\mathfrak U)
=
\left\{
(s_i)\in\prod_iF(U_i):
F(\pi_1)(s_i)=F(\pi_2)(s_j)
\text{ in }F(U_{ij})\ \forall i,j
\right\}.
$$

预层函子性给 restriction

$$
\rho:F(U)\longrightarrow\operatorname{Match}_F(\mathfrak U),
\qquad
s\longmapsto(F(p_i)(s))_i.
$$

它确实落在 matching subtype，因为
$p_i\pi_1=p_j\pi_2$，施加反变函子后两条复合限制相等。

**命题 1.2.** $F$ 在覆盖 $\mathfrak U$ 上满足 sheaf 条件，当且仅当 $\rho$ 为双射。

**证明.** 若满足 sheaf 条件，每个匹配族有唯一粘合 $s\in F(U)$；令
$\operatorname{glue}$ 把匹配族送到该 $s$。粘合的限制条件给
$\rho\circ\operatorname{glue}=\operatorname{id}$，唯一性给
$\operatorname{glue}\circ\rho=\operatorname{id}$，所以 $\rho$ 双射。

反之，若 $\rho$ 双射，对匹配族 $m$ 取唯一原像 $\rho^{-1}(m)$；它的限制正是 $m$，
给出存在性。若两个全局截面粘合同一匹配族，它们在 $\rho$ 下像相同，由单射性相等，
给出唯一性。证毕。

形式化时，证明可拆成三个稳定接口：restriction 落在匹配族、glue 后再 restriction 为
恒等、restriction 后再 glue 为恒等。最后两项比直接操作“唯一存在”更容易被后续
等化子证明复用。

## 1.3 三点集合上的限制与粘合

在有限集合范畴中取

$$
U=\{0,1,2\},\qquad
U_0=\{0,1\},\qquad
U_1=\{1,2\},
$$

覆盖态射为包含。对固定有限集合 $T$，取可表预层

$$
h_T(A)=\operatorname{Map}(A,T).
$$

交 $U_{01}=\{1\}$。输入一个匹配族就是两个函数

$$
f_0:\{0,1\}\to T,
\qquad
f_1:\{1,2\}\to T
$$

满足 $f_0(1)=f_1(1)$。粘合步骤逐点定义

$$
f(0)=f_0(0),\qquad
f(1)=f_0(1)=f_1(1),\qquad
f(2)=f_1(2).
$$

输出是唯一函数 $f:U\to T$，并给出显式双射

$$
T^3
\xrightarrow{\sim}
T^2\times_TT^2.
$$

左边一份 $T$ 对应 $U$ 中的一个点。右边的纤维积比较第一个函数的第二坐标与
第二个函数的第一坐标，因为它们都记录点 $1$ 的取值。

若 $f_0(1)\ne f_1(1)$，便无法构造匹配族所需的相等证明。第二章将检查含非单态射的
覆盖，此时同一个覆盖项上的函数还需要在自己的二重纤维积上相容。

## 1.4 等化子的范畴表述

若目标是有有限极限的普通范畴 $\mathcal E$，集合乘积可替换为 $\mathcal E$ 中的乘积。
两条箭头

$$
\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_{ij})
$$

分别由两个投影的限制诱导。限制映射 $F(U)\to\prod_iF(U_i)$ 给出一个锥。
层条件要求这个锥是极限锥。对谱值对象应使用整条 Čech 图的极限，
见[第八章](08_catalogue_and_open_problems.md)。

## 1.5 紧 Hausdorff 可表对象的新增义务

对紧 Hausdorff 空间的有限联合满射族 $S_i\to S$，令
$q:\coprod_iS_i\to S$。[第二章命题 2.3.1](02_site_and_sheaf_computations.md#23-可表-sheaf-的检查)
的证明可拆成四项。先证明有限余并紧，再证明 $q$ 由紧性和 Hausdorff 性而闭，
从而是商映射。把匹配族合成余并上的连续函数并检验它在 $q$ 的纤维上常值，
最后沿商映射得到唯一连续函数 $S\to T$。其中第三项只需在底层集合上检验相等。

## 1.6 基站点比较的可复用分解

在[第一卷附录 B](../volume-1/B_site_comparison_theorem.md)的覆盖稠密判据中，
全子站点 $\mathcal D\hookrightarrow\mathcal C$ 的延拓由切片范畴上的极限给定

$$
\widetilde H(U)
=
\varprojlim_{(D\to U)\in(\mathcal D/U)^{op}}H(D).
$$

形式化时先固定切片索引的 universe，再由复合函子 $\mathcal D/V\to\mathcal D/U$
给出限制。对于不在 $\mathcal D$ 中的交对象，匹配由交对象上的 $\mathcal D$-覆盖
检测。此时直接写 $H(D_i\times_U D_j)$ 会越出 $H$ 的定义域。

## 1.7 Mathlib 中已有的构件

以 2026 年 12 月可查的 Mathlib 文档为准。`Mathlib.Condensed.Basic` 在
`CompHaus` 的 coherent topology 上定义 `Condensed`，并通过 Lean 的 universe
层级管理对象大小。`Mathlib.Condensed.Equivalence` 已给出 `CompHaus`、
`Profinite` 与 `Stonean` 上 coherent 层的比较，目标范畴需要相应索引形状的
极限。[卷一命题 3.2A](../volume-1/03_condensed_sets.md#把覆盖族合成一个满射)
证明了有限不交并和单个满射这两项检验足以验证紧 Hausdorff 测试站点的层条件。
对应的 Mathlib 构造是 `Condensed.ofSheafCompHaus`。Nöbeling 定理可在
`LocallyConstant.freeOfProfinite` 查到。

`LightCondensed` 使用另一测试站点 `LightProfinite`。当前
`Mathlib.Condensed.Solid` 文档说明 `CondensedMod.IsSolid` 的谓词对一般系数
环仍有定义问题。在复用这些声明前，应核对站点、系数与定理假设。上面列的是已有库的
构件，本章对具体涵盖范围的核对依据是[资料表](SOURCES.md)中的公开声明文档。

## 练习

[查看本章解答](SOLUTIONS.md#第一章)

<div data-mb-exercise="v4-1-1">

**练习 1.1.** 对[三点集合的算例](#13-三点集合上的限制与粘合)写出 $\rho$ 和
$\operatorname{glue}$ 的两个复合，逐点验证
它们为恒等映射。

</div>

<div data-mb-exercise="v4-1-2">

**练习 1.2.** 在空族覆盖初对象 $0$ 的情形计算
$\operatorname{Match}_F(\varnothing)$，推出 sheaf 必须满足 $F(0)\cong *$。

</div>

<div data-mb-exercise="v4-1-3">

**练习 1.3.** 按第 1.5 节的四步写出各步的输入和输出，指出有限性、紧性、
Hausdorff 性和商拓扑分别用在哪一步。

</div>
