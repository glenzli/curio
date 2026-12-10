# 第二章：站点、覆盖与 sheaf 条件的计算

用两个开子集覆盖空间时，只需比较它们在交集上的限制。有限联合满射覆盖允许每个
覆盖项把多个点送到同一点，因此还要比较该项沿自身两条投影的限制。本章先算出这个
额外条件，再说明它怎样进入 Čech 微分和连续映射的粘合。

固定有相应纤维积的小站点 $\mathcal C$。较大的测试站点按
[第一卷附录 A](../volume-1/A_universes_and_size.md)取小骨架。

## 2.1 覆盖的匹配族

设 $\{U_i\to U\}_{i\in I}$ 是站点 $\mathcal C$ 中的有限覆盖，且 $F:\mathcal C^{op}\to\mathbf{Set}$ 是预层。记

$$
U_{ij}=U_i\times_U U_j .
$$

一个匹配族是元素族 $(s_i)_{i\in I}$，其中 $s_i\in F(U_i)$，并满足

$$
s_i|_{U_{ij}}=s_j|_{U_{ij}}
\quad\text{in }F(U_{ij})
$$

对所有 $i,j$ 成立。

**命题 2.1.1（有限覆盖的等化子形式）。** 预层 $F$ 在覆盖 $\{U_i\to U\}$ 上满足 sheaf 条件，当且仅当自然映射

$$
F(U)\longrightarrow
\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_{ij})
$$

使 $F(U)$ 成为右侧两箭头的等化子。

**证明。** 按[卷一的层条件](../volume-1/01_sites_and_sheaves.md#13-匹配族与-sheaf-条件)，
两条平行箭头的等化子就是匹配族集合。左侧的限制映射为双射，恰当每个匹配族有
唯一的全局原像。证毕。

若 $F$ 取值于阿贝尔群，等化子是两条箭头之差的核。层条件等价于下面的序列在
$F(U)$ 和 $\prod_i F(U_i)$ 处正合：

$$
0\to F(U)\to\prod_iF(U_i)
\xrightarrow{d^0}
\prod_{i,j}F(U_{ij}),
\qquad
d^0((s_i))=\bigl(\pi_2^*s_j-\pi_1^*s_i\bigr)_{i,j},
$$

其中 $\pi_1:U_{ij}\to U_i$ 和 $\pi_2:U_{ij}\to U_j$ 是两个投影。

## 2.2 二元覆盖的自身交叠与三重交

若 $\{U_1\to U,U_2\to U\}$ 是由单态射组成的覆盖，则
$U_i\times_U U_i\cong U_i$，两个投影都等于恒等。交换下标 $1,2$ 的条件也相同。
因此层条件等价于下列自然映射为同构。

$$
F(U)\cong F(U_1)\times_{F(U_1\times_U U_2)} F(U_2).
$$

下一级 Čech 微分使用三重纤维积，哪怕覆盖族本身只有一项。对阿贝尔群值预层 $F$，
令 $U_{ijk}=U_i\times_U U_j\times_U U_k$，下标允许重复，并定义

$$
C^0=\prod_iF(U_i),\qquad
C^1=\prod_{i,j}F(U_{ij}),\qquad
C^2=\prod_{i,j,k}F(U_{ijk})
$$

以及

$$
(d^0s)_{ij}=s_j|_{U_{ij}}-s_i|_{U_{ij}},
$$

$$
(d^1t)_{ijk}
=t_{jk}|_{U_{ijk}}
-t_{ik}|_{U_{ijk}}
+t_{ij}|_{U_{ijk}} .
$$

**例 2.2（自身交叠的 Čech 分量）。** 取[卷一例 1.6B](../volume-1/01_sites_and_sheaves.md#非单射覆盖的自身交叠)
的覆盖 $\{V,W\}$，把函数的值域 $\{0,1\}$ 视为加法群 $\mathbb Z/2$。在有限离散
测试站点取 $F(A)=\operatorname{Map}(A,\mathbb Z/2)$，令 $s=(f_V,f_W)\in C^0$。混合分量
$(d^0s)_{VW}$ 在 $(c,1)$ 上为零，而自身分量
在 $(a,b)$ 上给出

$$
(d^0s)_{VV}(a,b)=f_V(b)-f_V(a)=1\in\mathbb Z/2.
$$

所以 $s$ 不在 $\ker d^0$ 中。这个坐标正好检出同一覆盖项的两个原像取值不同。

**引理 2.2.1（Čech 微分平方为零）。** 对任意预层阿贝尔群 $F$，有 $d^1d^0=0$。

**证明。** 对 $s=(s_i)$，在 $U_{ijk}$ 上计算：

$$
\begin{aligned}
(d^1d^0s)_{ijk}
&=(s_k-s_j)-(s_k-s_i)+(s_j-s_i)\\
&=0.
\end{aligned}
$$

这里每一项都表示进一步限制到 $U_{ijk}$ 后的截面。限制映射的函子性保证三项确实处在同一个群中。证毕。

## 2.3 可表 sheaf 的检查

设 $T\in\mathbf{CHaus}$，令

$$
h_T(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,T).
$$

凝聚数学采用的紧 Hausdorff 站点上，覆盖可取为有限族 $\{S_i\to S\}$，其诱导映射 $\coprod_iS_i\to S$ 为满射。

**命题 2.3.1（紧 Hausdorff 站点的可表预层是 sheaf）。** 对任意 $T\in\mathbf{CHaus}$，$h_T$ 是 sheaf。

**证明。** 设 $\{S_i\to S\}$ 为覆盖，并给定匹配族 $f_i:S_i\to T$。因为 $\coprod_iS_i\to S$ 满射，至多存在一个集合映射 $f:S\to T$ 使 $f|_{S_i}=f_i$。匹配条件说明若 $x_i\in S_i$ 与 $x_j\in S_j$ 映到同一点 $x\in S$，则 $f_i(x_i)=f_j(x_j)$，所以 $f$ 良定义。

剩下证明 $f$ 连续。有限余并 $\coprod_iS_i$ 是紧 Hausdorff，映射

$$
q:\coprod_iS_i\to S
$$

是从紧空间到 Hausdorff 空间的连续满射，因此是闭映射，特别是商映射。复合 $f\circ q$ 在每个 $S_i$ 上等于 $f_i$，故连续。由 $q$ 为商映射，$f$ 连续。于是匹配族唯一粘合，$h_T$ 是 sheaf。证毕。

这个证明同时解释了为什么“可表对象为 sheaf”在凝聚数学中不是形式口号，而是紧性、Hausdorff 性和覆盖定义共同作用的结果。

## 2.4 基子站点比较

在较小测试站点上重建截面时，关键是怎样比较二重交上的限制。交对象若已在测试站点
里，可直接计算等化子。否则可用测试对象覆盖二重交，再逐个检查限制。

**定理 2.4.1（稳定基子站点比较，有限型版本）。** 设 $\mathcal C$ 有有限纤维积，
拓扑由有限覆盖族生成。设 $i:\mathcal D\hookrightarrow\mathcal C$ 是全子范畴，
带诱导拓扑，每个 $U\in\mathcal C$ 均有取自 $\mathcal D$ 的有限覆盖。
再设 $D_a\times_U D_b$ 对 $D_a,D_b\in\mathcal D$ 仍属于 $\mathcal D$。
则限制给出范畴等价

$$
i^\ast:\operatorname{Sh}(\mathcal C)\xrightarrow{\sim}
\operatorname{Sh}(\mathcal D).
$$

**证明。** 由第一卷[附录 B](../volume-1/B_site_comparison_theorem.md)的诱导拓扑
比较定理，覆盖条件给出等价，拟逆由 $\mathcal D/U$ 上的截面极限给出。
若 $\{D_a\to U\}$ 是选定的 $\mathcal D$-覆盖，则每个二重交也在 $\mathcal D$，
从而等价的拟逆 $\widetilde H$ 满足

$$
\widetilde H(U)
\cong
\operatorname{Eq}\left(
\prod_a H(D_a)
\rightrightarrows
\prod_{a,b}H(D_a\times_U D_b)
\right).
$$

这里用的是 $\widetilde H$ 在 $\mathcal C$ 上的 sheaf 条件，$H$ 则给出各测试对象
上的值。证毕。

例如取 $\mathcal C=\mathbf{CHaus}$、$\mathcal D=\mathbf{ProFin}$。二重交是
$D_a\times D_b$ 的闭子空间，因为 $U$ 是 Hausdorff，故仍为 profinite。对于
$\mathcal D=\mathbf{ED}$，使用附录 B 的一般比较：每个二重交选一个测试对象覆盖，
两支限制在该覆盖上相同就足以判定交上相同。理由是 $\widetilde H$ 对覆盖满足唯一性。

## 2.5 从局部匹配到较小测试站点

有限覆盖的 matching object 是一个等化子，Čech 微分平方为零来自限制映射的函子性；
紧 Hausdorff 可表预层的粘合还使用联合满射为 quotient map。稳定基比较再用覆盖、交
对象和共同细化从 $\mathcal D$ 上数据重建 $\mathcal C$-sheaf。极不连通对象一侧
可用额外覆盖比较交上的限制。第三章
将把同样的有限复形计算用于投射分解，并把输出从匹配族换成 Ext 与 Tor。

## 练习

[查看本章解答](SOLUTIONS.md#第二章)

<div data-mb-exercise="v4-2-1">

**练习 2.1.** 对三个对象的覆盖写出 $C^0,C^1,C^2$ 和两个 Čech 微分。

</div>

<div data-mb-exercise="v4-2-2">

**练习 2.2.** 在命题 2.3.1 中指出紧 Hausdorff 条件分别用在何处。

</div>

<div data-mb-exercise="v4-2-3">

**练习 2.3.** 设两个 $\mathcal D$-覆盖上的匹配族拉回到同一个共同细化后相等。
证明这两个匹配族给出 $\widetilde H(U)$ 中的同一个截面。

</div>

<div data-mb-exercise="v4-2-4">

**练习 2.4.** 在例 2.2 中，只把 $f_V(b)$ 改为 $0$。写出 $V\times_U V$
的元素，检查这次的粘合条件，并给出全局函数。

</div>
