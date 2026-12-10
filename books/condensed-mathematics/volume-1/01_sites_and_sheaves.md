# 第一章：站点、覆盖与 sheaf 条件

在序章的覆盖 $S_i\to S$ 上，若分别给出连续映射 $S_i\to T$，同一个参数在
两个覆盖源中可能有多个原像。局部映射必须在这些原像上取相同值，才可能定义
$S\to T$。纤维积 $S_i\times_S S_j$ 记录了需要比较的点对。

本章把覆盖的规则抽象成 Grothendieck 预拓扑，用一个等化子表达截面的唯一粘合。
第二章将验证紧 Hausdorff 空间的有限联合满射族符合这些规则。

## 1.0 大小与空覆盖约定

本章的 $\mathcal C$ 是第一卷附录 A 所固定 universe 中的小范畴，值域
$\mathbf{Set}$ 指同一工作层级的集合范畴。凝聚站点的基本覆盖族有限，**允许为空集**。
若 $\mathcal C$ 有初对象 $0$，空族覆盖 $0$ 时，sheaf 条件包含
$F(0)\cong *$。这个退化条件在 condensed site 上给出 $F(\varnothing)=*$，
不能从只检查非空覆盖的版本中省略。

## 1.1 预层

**定义 1.1.** 设 $\mathcal C$ 为上述小范畴。$\mathcal C$ 上的集合值预层
（presheaf）是反变函子

$$
F:\mathcal C^{\operatorname{op}}\to \mathbf{Set}.
$$

若 $f:V\to U$ 是 $\mathcal C$ 中的态射，则 $F$ 给出限制映射

$$
F(f):F(U)\to F(V).
$$

通常记 $f^*s=s|_V=F(f)(s)$。若有多条 $V\to U$，就用 $f^*s$ 指明所沿箭头。
预层之间的态射是自然变换。集合值预层及其态射构成范畴
$\widehat{\mathcal C}$，也记为 $\operatorname{PSh}(\mathcal C;\mathbf{Set})$。

**例 1.2.** 对任意对象 $U\in\mathcal C$，可表预层定义为

$$
h_U(V)=\operatorname{Hom}_{\mathcal C}(V,U).
$$

若 $g:V'\to V$，则限制映射为预合成：

$$
h_U(V)\to h_U(V'),\qquad
\varphi\mapsto \varphi\circ g.
$$

这给出 Yoneda 嵌入

$$
y:\mathcal C\to \widehat{\mathcal C},
\qquad U\mapsto h_U.
$$

由 Yoneda 引理，自然变换 $h_U\to F$ 由它在
$\operatorname{id}_U\in h_U(U)$ 处的值 $s\in F(U)$ 决定。它在
$g:V\to U$ 处的值必为 $g^*s$，反过来这个公式也总能定义自然变换。

## 1.2 覆盖族与预拓扑

**定义 1.3.** 设 $\mathcal C$ 有纤维积。一个 Grothendieck 预拓扑为每个对象 $U$ 指定若干覆盖族

$$
\{U_i\to U\}_{i\in I},
$$

并满足以下条件。

1. 由单个同构组成的族是覆盖。
2. 若 $\{U_i\to U\}$ 是覆盖，且 $V\to U$ 是任意态射，则拉回族
   $$
   \{V\times_U U_i\to V\}_{i\in I}
   $$
   是覆盖。
3. 若 $\{U_i\to U\}$ 是覆盖，且对每个 $i$，$\{U_{ij}\to U_i\}_j$ 是覆盖，则复合族
   $$
   \{U_{ij}\to U_i\to U\}_{i,j}
   $$
   是覆盖。

这里 $I=\varnothing$ 被允许；此时第 2、3 项按空族的通常范畴论约定解释。

配备预拓扑的范畴称为站点（site），记作 $(\mathcal C,J)$。

凝聚站点采用有限联合满射族作为基本覆盖。这里的定义也适用于无限覆盖，
例如下文的开集站点允许任意小的开覆盖。

## 1.3 匹配族与 sheaf 条件

设 $F$ 是 $\mathcal C$ 上的预层，$\{U_i\to U\}_{i\in I}$ 是覆盖族。一个匹配族（matching family）是满足下述条件的元素族

$$
(s_i)_{i\in I}\in \prod_i F(U_i)
$$

对每对指标 $i,j$，令 $\pi_1:U_i\times_U U_j\to U_i$、
$\pi_2:U_i\times_U U_j\to U_j$ 为两条投影。匹配条件是

$$
\pi_1^*s_i=\pi_2^*s_j\quad\text{于 }F(U_i\times_U U_j).
$$

匹配族集合就是以下两条箭头的等化子。两条箭头在 $(i,j)$ 坐标分别取上式的左、右两侧。

$$
\prod_i F(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j).
$$

**定义 1.4.** 预层 $F$ 是 separated presheaf，如果对每个覆盖族 $\{U_i\to U\}$，映射

$$
F(U)\to \prod_i F(U_i)
$$

是单射。限制的函子律保证它的像落在匹配族集合中。等价地，两个截面若在覆盖的每个部分上相等，则它们本身相等。

**定义 1.5.** 预层 $F$ 是 sheaf，如果对每个覆盖族 $\{U_i\to U\}$，序列

$$
F(U)\longrightarrow \prod_i F(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j)
$$

是 $\mathbf{Set}$ 中的等化子。

换句话说，每个匹配族存在唯一粘合（gluing）：

$$
s\in F(U),\qquad s|_{U_i}=s_i.
$$

**注 1.6.** sheaf 条件包含两个部分：存在性与唯一性。separated presheaf 只要求唯一性，不要求每个匹配族都能粘合。

**边界 1.6A（空对象）.** 假设 $\mathcal C$ 有初对象 $0$，且空族覆盖
$0$。定义 1.5 对该覆盖变成

$$
F(0)\longrightarrow \prod_{i\in\varnothing}F(U_i)=*.
$$

右侧第二个乘积也为单点集，所以等化子是 $*$。因此 sheaf 满足
$F(0)\cong *$。这个条件独立于非空覆盖族的层条件。取常值预层 $F(V)=\{0,1\}$
且所有限制均为恒等。任何非空覆盖的匹配条件都要求各分量取相同的值，故每个匹配族
有唯一粘合，但 $F(0)$ 有两个元素。

## 1.4 子典范性

**定义 1.7.** 若站点 $(\mathcal C,J)$ 上每个可表预层 $h_U$ 都是 sheaf，则称该拓扑是子典范的（subcanonical）。

sheaf 及其间的自然变换构成预层范畴的全子范畴 $\operatorname{Sh}(\mathcal C,J)$。
子典范性使 Yoneda 嵌入的每个像都落在这个全子范畴中，因而给出全忠实函子

$$
\mathcal C\hookrightarrow \operatorname{Sh}(\mathcal C,J).
$$

凝聚数学中，紧 Hausdorff 空间站点的有限联合满射拓扑是子典范的。证明会在第二章给出，因为它依赖紧 Hausdorff 空间中满射闭映射是商映射的事实。

## 1.5 等化子条件的展开

设 $\{U_1\to U,U_2\to U\}$ 是覆盖。此时 $F$ 的层条件是下式为等化子。

$$
F(U)\to F(U_1)\times F(U_2)
\rightrightarrows
F(U_1\times_U U_1)
\times F(U_1\times_U U_2)
\times F(U_2\times_U U_1)
\times F(U_2\times_U U_2)
$$

交换两个不同的指标给出同一条相容条件，所以每对不同指标检查一次即可。如果覆盖
映射是单态，例如开嵌入，则 $U_i\times_U U_i\simeq U_i$，自身交叠的两条投影
都是恒等。一般的有限联合满射覆盖还需要比较自身交叠上的两条限制。

### 非单射覆盖的自身交叠

**例 1.6B（自身交叠）.** 给 $U=\{0,1,2\}$、$V=\{a,b,c\}$ 和 $W=\{1,2\}$
赋离散拓扑。令 $V\to U$ 把 $a,b,c$ 分别送到 $0,0,1$，并取包含映射
$W\hookrightarrow U$。这是一个二元联合满射覆盖。考虑取值于 $\{0,1\}$ 的函数

$$
f_V(a)=0,\qquad f_V(b)=1,\qquad f_V(c)=0,\qquad f_W\equiv 0.
$$

两函数在混合交叠 $V\times_U W=\{(c,1)\}$ 上都取 $0$。自身交叠
$V\times_U V$ 却含有 $(a,b)$，两条投影拉回的值分别为 $0$ 和 $1$。
若有全局函数粘合它们，这两个值都应等于全局函数在 $0$ 的值。这个失败在卷四会
成为一个非零的 [Čech 微分分量](../volume-4/02_site_and_sheaf_computations.md#22-二元覆盖的自身交叠与三重交)。

## 1.6 例子：拓扑空间上的开覆盖 sheaf

设 $X$ 是拓扑空间，令 $\operatorname{Open}(X)$ 为开集按包含关系形成的范畴。覆盖族是开覆盖 $\{U_i\subset U\}$。则预层

$$
F:\operatorname{Open}(X)^{\operatorname{op}}\to \mathbf{Set}
$$

是通常意义上的 sheaf，当且仅当对每个开覆盖，局部截面能在交集上相容时唯一粘合。

测试空间站点的覆盖由紧 Hausdorff 空间之间的映射组成。例 1.6B 表明，允许非单射
覆盖项后，自身交叠会带来新的约束。

## 1.7 等化子等待一个具体站点

在紧 Hausdorff 站点上，匹配条件先给出底层集合上的粘合。下一章验证覆盖可以拉回，
并用商拓扑把这个粘合提升为连续映射。

## 练习

[查看本章解答](SOLUTIONS.md#第一章)

<div data-mb-exercise="v1-1-1">

**练习 1.1.** 证明：若 $F$ 是 sheaf，则 $F$ 是 separated presheaf。

</div>

<div data-mb-exercise="v1-1-2">

**练习 1.2.** 设 $\mathcal C$ 有纤维积。把三元覆盖 $\{U_1,U_2,U_3\}\to U$ 的 sheaf 条件完整写成等化子。

</div>

<div data-mb-exercise="v1-1-3">

**练习 1.3.** 设 $X$ 为拓扑空间。说明为什么通常开覆盖 sheaf 条件中的“交集”其实是纤维积 $U_i\times_U U_j$。

</div>

<div data-mb-exercise="v1-1-4">

**练习 1.4.** 给出一个预层在覆盖上满足唯一性但不满足存在性的例子。

</div>

<div data-mb-exercise="v1-1-5">

**练习 1.5.** 设 $F$ 是紧 Hausdorff 测试站点上的层。写出空覆盖的等化子，
证明 $F(\varnothing)\cong *$。读边界 1.6A 中的常值预层时，单独检查覆盖
$\{\operatorname{id}_{\varnothing}\}$，说明它对 $F(\varnothing)$ 施加什么条件。

</div>
