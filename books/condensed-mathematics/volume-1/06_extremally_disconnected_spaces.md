# 第六章：极不连通空间

取[序章](00_preface_and_plan.md)的收敛列空间
$S=\mathbb N_{\ge1}\cup\{\infty\}$。令 $S_{\rm e}$、$S_{\rm o}$ 分别由偶数点、
奇数点与各自的极限点组成。两者是 $S$ 的闭子空间，都有开闭基，因此是 profinite。
包含映射给出有限联合满射

$$
S_{\rm e}\sqcup S_{\rm o}\longrightarrow S.
$$

每个整数点只在一个分支上有原像。若有连续截面，含截面值 $\sigma(\infty)$ 的分支
沿截面拉回后就是 $\infty$ 的开邻域，因此必须包含所有充分大的整数。这与奇偶两支
都出现任意大的整数矛盾，所以该覆盖没有连续截面。

要把层满射在覆盖上的提升变成全局提升，需要测试对象上的覆盖具有截面。Gleason
定理用开集闭包的性质刻画了具有这种提升能力的紧 Hausdorff 空间。
同一个奇偶支覆盖在自由凝聚阿贝尔群中会有线性截面，
届时可追踪两个极限点的差如何参与粘合。[第七章的线性截面](07_free_objects_and_projectives.md#奇偶支覆盖的线性截面)

## 6.1 定义

**定义 6.1.** 拓扑空间 $E$ 称为极不连通（extremally disconnected），如果任意开集 $U\subset E$ 的闭包 $\overline U$ 仍是开集。

若 $E$ 同时是紧 Hausdorff 空间，则称 $E$ 为极不连通紧 Hausdorff 空间。
这类空间在固定截断内的骨架记为 $\mathbf{ED}_\kappa$，也简写为 $\mathbf{ED}$。

**例 6.2.** 有限离散空间极不连通。更一般地，任何离散空间极不连通。

**例 6.3.** 令 $C=\{0,1\}^{\mathbb N}$ 带积拓扑，令 $U$ 是首个 $1$ 出现在偶数位的序列集。
对每个指定位置，这一条件由一个有限长度的初始段确定，所以 $U$ 开。全零序列的任意
基本邻域同时含有首个 $1$ 在偶数位与奇数位的序列。后者有与 $U$ 不交的开邻域，
故全零序列在 $\overline U$ 内但不在其内部。这样得到一个非极不连通的 profinite 空间。

**注 6.4.** 紧 Hausdorff 极不连通空间常称为 Stonean space。若 $U$ 是其中一点
$x$ 的开邻域，由紧 Hausdorff 空间的正则性可取开集 $V$ 使
$x\in V\subseteq\overline V\subseteq U$。极不连通性保证 $\overline V$ 开闭，
所以该空间有开闭基，因而是 profinite。

## 6.2 投射性

极不连通空间的重要性来自下面的经典定理。

**定理 6.5（Gleason）.** 设 $E$ 是紧 Hausdorff 空间。以下条件等价：

1. $E$ 极不连通。
2. 对任意紧 Hausdorff 空间满射 $q:X\to Y$ 和任意连续映射 $f:E\to Y$，存在连续映射 $\tilde f:E\to X$ 使得
   $$
   q\circ \tilde f=f.
   $$

也就是说，极不连通紧 Hausdorff 空间正是 $\mathbf{CHaus}$ 中关于满射的投射对象。

**证明。** 附录 O 先在满射的定义域里取一个仍映满目标的极小闭子空间，再由极不连通性构造
截面。反方向把开集的闭包识别为截面下的开闭逆像。
[书内证明](O_gleason_projectivity_modules.md#o4-紧-hausdorff-空间的提升) ·
[Gleason, *Projective topological spaces*, Theorem 2.5](https://doi.org/10.1215/ijm/1255454110)

**推论 6.6.** 若 $E$ 极不连通，且 $q:X\to E$ 是紧 Hausdorff 空间满射，则 $q$ 有连续截面

$$
\sigma:E\to X,
\qquad q\circ\sigma=\operatorname{id}_E.
$$

**证明.** 在定理 6.5 中取 $Y=E$，$f=\operatorname{id}_E$。证毕。

## 6.3 覆盖在极不连通空间上分裂

**命题 6.7.** 设 $E$ 极不连通，且

$$
\{S_i\to E\}_{i=1}^n
$$

是有限联合满射覆盖。则诱导满射

$$
q:\coprod_i S_i\to E
$$

有连续截面。

**证明.** 有限不交并 $\coprod_i S_i$ 是紧 Hausdorff 空间，$q$ 是满射连续映射。由推论 6.6 得到截面。证毕。

截面 $\sigma:E\to\coprod_i S_i$ 等价于把 $E$ 分成有限个 clopen 部分，并在每部分上选择一个 $S_i$ 中的提升。因为 $\coprod_iS_i$ 的每个分量既开又闭，$\sigma^{-1}(S_i)$ 是 $E$ 的 clopen 子集。

**注 6.8.** 对一个有限联合满射覆盖，截面选择的是每个开闭块上的提升。
把局部截面先看作不交并上的截面，再沿这个选择拉回，就能在 $E$ 上得到一个提升。
第 6.5 节把这两步写成公式。

## 6.4 ED 测试对象足够多

**定理 6.9（极不连通覆盖）。** 对任意紧 Hausdorff 空间 $K$，存在极不连通紧 Hausdorff 空间 $E$ 和满射

$$
E\to K.
$$

**证明。** [附录 A 的命题 A.3](A_universes_and_size.md#a2-为什么要求强极限) 用离散空间
$|K|_{\mathrm{disc}}$ 的 Stone–Čech 紧化构造 $E$，并核对了固定基数截断。证毕。

若还要求源的任何真闭子集都无法映满 $K$，则称这个不可约覆盖为 Gleason 投射覆盖。
任意两个这样的覆盖在 $K$ 上有唯一同胚。[正则开集构造与唯一性](J_regular_open_and_gleason_cover_details.md)

**推论 6.9A（极不连通测试站点）.** 限制到 $\mathbf{ED}_\kappa$ 将凝聚集合
识别为把有限不交并送到乘积的反变集合值函子。空不交并对应终对象。凝聚阿贝尔群
也有同样的阿贝尔群值表述。

**证明.** 定理 6.9 给出覆盖密度，由[附录 B](B_site_comparison_theorem.md)定理
B.1 得到站点比较。命题 6.7 的截面使每个覆盖都能用一个有限开闭分割细化。
开闭部分仍极不连通，因而诱导拓扑的层条件归结为分割上的乘积条件，见推论 B.3。
这正是[命题 3.2A](03_condensed_sets.md#把覆盖族合成一个满射)在紧 Hausdorff
站点中单列出来的第一条。证毕。

**推论 6.10.** 若凝聚集合 $X$ 对每个非空极不连通测试空间 $E$ 都有

$$
X(E)=\varnothing,
$$

则 $X$ 是初始凝聚集合 $\underline\varnothing$。它在非空测试空间上的取值为空集，
在空测试空间上的取值为单点集。

**证明.** 若非空 $S\in\mathbf{CHaus}_\kappa$ 上存在 $x\in X(S)$，取极不连通满射
$q:E\to S$。则 $E$ 非空，且限制给出

$$
x|_E\in X(E),
$$

与假设矛盾。空覆盖给出 $X(\varnothing)\cong *$，所以
$X\cong\underline\varnothing$。对任意凝聚集合 $Y$，从 $\underline\varnothing$
到 $Y$ 的态射在非空测试空间上只能取空映射，在空测试空间上只能取单点集之间的映射。
这些约束给出唯一自然变换，故 $\underline\varnothing$ 初始。证毕。

极不连通对象检测态射的单射、满射和同构，见[附录 K](K_ed_cover_detection_and_effective_epimorphisms.md)。

## 6.5 凝聚阿贝尔群在 ED 上取值的正合性

**定理 6.11.** 设 $E$ 是极不连通紧 Hausdorff 空间。取值函子

$$
\operatorname{ev}_E:\mathbf{CondAb}\to\mathbf{Ab},
\qquad A\mapsto A(E)
$$

是正合函子。

**证明.** 左正合性来自 sheaf 范畴中核的逐点计算：若

$$
0\to A'\to A\to A''
$$

左正合，则对任意 $S$，序列

$$
0\to A'(S)\to A(S)\to A''(S)
$$

左正合。

需要证明满射在 $E$ 上仍满。设 $f:A\to B$ 是 $\mathbf{CondAb}$ 中的满射，取 $b\in B(E)$。sheaf 范畴中的满射具有局部提升性质：存在覆盖

$$
\{S_i\to E\}_{i=1}^n
$$

以及元素 $a_i\in A(S_i)$，使得

$$
f(a_i)=b|_{S_i}.
$$

令 $q:\coprod_iS_i\to E$。由命题 6.7，存在截面 $\sigma:E\to\coprod_iS_i$。
用有限不交并的乘积条件，把局部元素 $a_i$ 合成

$$
\tilde a\in A(\coprod_iS_i)
\cong \prod_i A(S_i).
$$

沿 $\sigma$ 限制，得

$$
a=\sigma^*(\tilde a)\in A(E).
$$

由于 $q\circ\sigma=\operatorname{id}_E$，并且 $f(\tilde a)=q^*b$，自然性给出

$$
f(a)=b.
$$

因此 $A(E)\to B(E)$ 满射，取值函子正合。证毕。

**注 6.12.** 例如单点极不连通，所以 $A\mapsto A(*)$ 正合。
在第四章练习 4.4 中，商映射 $\underline{\mathbb R}\to\underline{\mathbb R/\mathbb Z}$
是层满态，但圆周上的恒等截面没有提升。这给出一个取值函子不正合的紧 Hausdorff
参数。章首的奇偶支覆盖则具体表明，即使参数是 profinite，命题 6.7 所用的连续截面
也可能不存在。

## 6.6 分裂覆盖消除局部性

Gleason 投射性使每个覆盖极不连通空间的有限联合满射分裂。定理 6.9 保证
每个紧 Hausdorff 空间都能被这类对象覆盖。两项性质合在一起，一方面说明极不连通
空间足以检测凝聚对象，另一方面把 sheaf 满射的局部提升升级为逐点满射，故
$A\mapsto A(E)$ 对每个极不连通 $E$ 都正合。下一章把这一取值函子表示为 Hom，
从而把拓扑测试对象转化成真正的投射生成元。

## 练习

[查看本章解答](SOLUTIONS.md#第六章)

<div data-mb-exercise="v1-6-1">

**练习 6.1.** 证明任意离散空间是极不连通的。

</div>

<div data-mb-exercise="v1-6-2">

**练习 6.2.** 设 $E$ 极不连通，$\{S_i\to E\}$ 为有限联合满射覆盖。证明截面 $\sigma:E\to\coprod_iS_i$ 给出 $E$ 的有限 clopen 分解。

</div>

<div data-mb-exercise="v1-6-3">

**练习 6.3.** 在定理 6.11 的证明中，详细验证 $f(a)=b$ 的自然性计算。

</div>

<div data-mb-exercise="v1-6-4">

**练习 6.4.** 对章首的二元覆盖 $\{S_{\rm e}\to S,S_{\rm o}\to S\}$，写出凝聚集合
$F$ 在 $S$ 上的匹配族条件。哪一个交叠要求偶数支与奇数支的截面相容？

</div>
