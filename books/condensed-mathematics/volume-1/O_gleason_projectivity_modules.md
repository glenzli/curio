# 附录 O：Gleason 投射性定理的证明模块

## O.0 目标

第一卷第六、七章使用 Gleason 定理。极不连通紧 Hausdorff 空间正是
$\mathbf{CHaus}$ 中关于满射的投射对象。O.3 给出 Stone 空间上的布尔代数证明。
O.4 从任意满射中取一个仍能满射的最小闭子空间，再用极不连通性证明它给出截面。

## O.1 Regular open algebra 的完备性

设 $X$ 为紧 Hausdorff 空间。记

$$
\operatorname{RO}(X)=\{U\subset X\mid U=\operatorname{int}\overline U\}.
$$

布尔运算定义为

$$
U\wedge V=U\cap V,\qquad
U^\complement=\operatorname{int}(X\setminus U),
$$

以及

$$
U\vee V=\operatorname{int}\overline{U\cup V}.
$$

**命题 O.1.** $\operatorname{RO}(X)$ 是完备 Boolean algebra。

**证明.** 有限布尔运算已在附录 J 证明。对任意族 $\{U_i\}_{i\in I}\subset\operatorname{RO}(X)$，定义

$$
\bigvee_{i\in I}U_i
=
\operatorname{int}\overline{\bigcup_{i\in I}U_i}.
$$

该集合 regular open。它含每个 $U_i$。若 $V\in\operatorname{RO}(X)$ 且 $U_i\subset V$ 对所有 $i$ 成立，则

$$
\bigcup_iU_i\subset V\subset\overline V,
$$

从而

$$
\overline{\bigcup_iU_i}\subset\overline V.
$$

取内部得 $\bigvee_iU_i\subset\operatorname{int}\overline V=V$。所以这是最小上界。任意 meet 由 De Morgan 公式定义：

$$
\bigwedge_iU_i=\left(\bigvee_iU_i^\complement\right)^\complement.
$$

证毕。

## O.2 极不连通时 regular open 等于 clopen

**命题 O.2.** 若 $E$ 是极不连通紧 Hausdorff 空间，则

$$
\operatorname{RO}(E)=\operatorname{Clop}(E).
$$

**证明.** 若 $C$ clopen，则 $\operatorname{int}\overline C=C$，故 $C\in\operatorname{RO}(E)$。反向，取 $U\in\operatorname{RO}(E)$。因 $E$ 极不连通，$\overline U$ 开。它又是闭集，所以 $\overline U$ clopen。由 regular open 性，

$$
U=\operatorname{int}\overline U=\overline U.
$$

因此 $U$ clopen。证毕。

**推论 O.3.** 若 $E$ 极不连通紧 Hausdorff，则 $\operatorname{Clop}(E)$ 是完备 Boolean algebra。

**证明.** 由 O.1 与 O.2。证毕。

## O.3 Sikorski extension 与 Stone 端

**输入定理 O.4（Sikorski extension theorem）.** 设 $B$ 是 Boolean algebra，$A\subset B$ 是子 Boolean algebra。若 $C$ 是完备 Boolean algebra，则任意 Boolean homomorphism

$$
\varphi:A\to C
$$

延拓为 Boolean homomorphism

$$
\widetilde\varphi:B\to C.
$$

用这个定理可在 Stone 空间范畴中直接构造提升。

**命题 O.5（Stone 空间中的投射性）.** 若 $E=\operatorname{Stone}(C)$，其中 $C$ 是完备 Boolean algebra，则 $E$ 在 Stone 空间范畴中关于满射投射。

**证明.** Stone 对偶把 Stone 空间中的连续满射

$$
p:Y\to X
$$

变为 Boolean algebra 的单射

$$
p^\ast:\operatorname{Clop}(X)\hookrightarrow\operatorname{Clop}(Y).
$$

给定 $f:E\to X$，对偶为

$$
f^\ast:\operatorname{Clop}(X)\to C.
$$

由 O.4，$f^\ast$ 沿 $p^\ast$ 延拓为

$$
g^\ast:\operatorname{Clop}(Y)\to C.
$$

再由 Stone 对偶，$g^\ast$ 对应 $g:E\to Y$，且

$$
p\circ g=f.
$$

证毕。

## O.4 紧 Hausdorff 空间的提升

**定理 O.6（Gleason 提升定理）。** 设 $E$ 是极不连通紧 Hausdorff 空间，
$p:Y\to X$ 是紧 Hausdorff 空间中的连续满射，$f:E\to X$ 连续。则存在连续
$g:E\to Y$，使 $p\circ g=f$。

**证明。** 先证任意连续满射 $q:W\to E$ 有截面。在 $W$ 中考虑所有映满 $E$ 的
闭子集。任意降链与固定纤维的交是一族嵌套的非空紧集，所以该链的交仍映满 $E$。
由 Zorn 引理可取极小的闭子集 $Z$。限制 $r=q|_Z:Z\to E$ 是不可约满射，即任一
真闭子集的像都不能覆盖 $E$。

对 $Z$ 的开子集 $U$，记

$$
U^\#=E\setminus r(Z\setminus U).
$$

这是那些整条纤维都落在 $U$ 里的点组成的开集，因为 $r$ 是闭映射。若 $U$ 非空，
不可约性给出 $U^\#\ne\varnothing$。此外 $r(U)\subseteq\overline{U^\#}$。
确实，若 $e=r(z)$ 且 $z\in U$，任取 $e$ 的开邻域 $O$，则
$U\cap r^{-1}(O)$ 含 $z$。这个非空开集的 $\#$ 落在 $U^\#\cap O$。

若同一纤维有两个不同点，给它们取不交开邻域 $U,V$。于是 $U^\#$ 与 $V^\#$ 不交。
$V^\#$ 为开集，故避开 $\overline{U^\#}$。极不连通性使 $\overline{U^\#}$ 也是开集，
所以它还避开 $\overline{V^\#}$。上一段却说明该纤维所对应的点同时在两个闭包里，
矛盾。故 $r$ 双射。紧 Hausdorff 条件使 $r$ 为同胚，其逆再复合
$Z\hookrightarrow W$ 给出 $q$ 的截面。

对给定的 $p,f$，取紧 Hausdorff 纤维积 $Y\times_X E$。它到 $E$ 的投影是满射，
所以有截面。再投影到 $Y$ 即得 $g$。证毕。

[Gleason 原文定理 2.5](https://doi.org/10.1215/ijm/1255454110) ·
[Stacks Project，命题 5.26.6](https://stacks.math.columbia.edu/tag/08YN)

## O.5 反向：投射推出极不连通

**定理 O.7（反向证明）.** 若 $E$ 是紧 Hausdorff 空间，并且 $E$ 关于紧 Hausdorff 满射投射，则 $E$ 极不连通。

**证明。** 对开集 $U\subset E$，两支包含映射给连续满射
$\overline U\sqcup(E\setminus U)\to E$。两支都是紧 Hausdorff 空间。由投射性，
取这个满射的连续截面 $s$。记不交并中对应 $\overline U$ 的第一支为 $C$，
它是开闭集，所以 $s^{-1}(C)$ 在 $E$ 中开闭。它包含 $U$，因为
$U$ 中的点只在第一支有原像。它又包含于 $\overline U$，由闭性可知它正是
$\overline U$。因此 $\overline U$ 为开集。证毕。

## O.6 本书使用形式

第一卷实际需要的是以下推论。

**推论 O.8.** 若 $E$ 极不连通紧 Hausdorff，则自由凝聚阿贝尔群

$$
\mathbb Z[\underline E]
$$

是 $\mathbf{CondAb}$ 中投射对象。

**证明.** 对 sheaf 满射 $A\to B$，待提升的态射 $\mathbb Z[\underline E]\to B$
对应 $b\in B(E)$。在一个有限联合满射覆盖 $\{E_i\to E\}_i$ 上选逐支提升。
命题 3.2A 把这些提升组成不交并 $E'=\coprod_i E_i$ 上的一个截面，
而定理 O.6 给 $E'\to E$ 取截面。沿它拉回即得在 $A(E)$ 中的提升。证毕。

## 练习

1. 证明 $\operatorname{RO}(X)$ 中任意 join 的公式满足最小上界性质。
2. 证明极不连通紧 Hausdorff 空间的 clopen algebra 完备。
3. 在 Stone 空间范畴中，说明满射对应 Boolean algebra 单射。
4. 检查 O.8 中 sheaf 满射到覆盖提升的使用位置。
