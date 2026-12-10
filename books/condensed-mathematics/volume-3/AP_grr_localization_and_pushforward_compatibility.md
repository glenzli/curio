# 附录 AP：GRR 的局部化与推前相容

## AP.0 目标

附录 AK 把 deformation to the normal cone 作为 GRR 证明模块。本附录补充另一个组织层：$K$-理论局部化、Chow/cohomology 局部化、Chern character 与边界映射相容，以及 proper pushforward 的函子性。

本附录证明形式相容部分；deformation specialization、excess intersection 和 Chern character 的深层构造仍作为输入。

## AP.1 局部化序列

设 $i:Z\hookrightarrow X$ 是 closed immersion，$j:U=X\setminus Z\hookrightarrow X$ 为开补。

**输入定理 AP.1（$K$-理论局部化）.** 对 Noetherian 概形，完美复形的局部化序列有一段

$$
K_1(U)\xrightarrow{\partial_K}K_0^Z(X)
\longrightarrow K_0(X)
\xrightarrow{j^\ast}K_0(U).
$$

这里 $K_0^Z(X)$ 取自限制到 $U$ 为零的完美复形，到 $K_0(X)$ 的箭头忘却支集。
对相干层的 Grothendieck 群，闭补上的推前与开补上的限制给出右正合列

$$
G_0(Z)\xrightarrow{i_\ast}G_0(X)\xrightarrow{j^\ast}G_0(U)\to0
$$

[Thomason–Trobaugh，定理 7.4](https://www.preschema.com/teaching/2020-ss/kdescent/refs/Thomason-Trobaugh%20-%20Higher%20algebraic%20K-theory%20of%20schemes.pdf#page=119) ·
[Weibel，例 V.6.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=423)

**输入定理 AP.2（cohomology/Chow 局部化）.** 通常的 Chow 群有右正合列

$$
A_\ast(Z)\xrightarrow{i_\ast}A_\ast(X)
\xrightarrow{j^\ast}A_\ast(U)\to0
$$

高阶边界须使用相应的高阶 Chow 理论。复流形情形则可考虑带支集上同调的长正合列。

## AP.2 Chern character 与边界

**输入定理 AP.3（局部化 Chern character）.** 在光滑 $X$ 上，Riemann–Roch 变换写作

$$
\tau_X:K_0(X)\to A_\ast(X)_\mathbb Q,
\qquad
\tau_X(E)=\operatorname{ch}(E)\operatorname{td}(T_X)\cap[X]
$$

对在 $U$ 上正合的有界向量丛复形，局部化 Chern character 进一步给出作用到
$A_*(Z)_\mathbb Q$ 的带支集类。忘却支集得到通常的 Chern character 对应的作用。
比较变形族时需要这类带支集结果，见 [Fulton，§18](https://doi.org/10.1007/978-1-4612-1700-8)。

**命题 AP.4（局部相容推出闭开拼接）.** 设 $\Delta:G_0(X)\to B$ 是取值于同一
阿贝尔群的两个公式之差。若 $\Delta\circ i_*=0$，则 $\Delta$ 唯一经
$j^*:G_0(X)\to G_0(U)$ 因子化。若该诱导同态为零，则两个公式在 $G_0(X)$ 上相同。

**证明.** 由 AP.1，$G_0(U)$ 是 $i_*$ 的余核，因子化及其唯一性即为余核泛性质。
应用于推前公式时，两边的值都在靶空间的群中。源上的开补序列只提供上述因子化，
还须有适用于该靶的比较，才能判断诱导同态是否为零。证毕。

## AP.3 Proper pushforward 的函子性

**命题 AP.5（$K$-理论推前复合）.** 若

$$
X\xrightarrow{f}Y\xrightarrow{g}Z
$$

proper，且 $Rf_\ast$、$Rg_\ast$ 保持 perfect complex 或 bounded coherent complex 的指定类别，则

$$
R(g\circ f)_\ast=Rg_\ast Rf_\ast
$$

给出

$$
(g\circ f)_\ast=g_\ast f_\ast
$$

在 $K_0$ 或 $G_0$ 上的等式。

**证明.** 派生推前的复合由 derived category 的函子性给出。Grothendieck group 上推前定义为

$$
[E]\mapsto\sum_i(-1)^i[R^if_\ast E]
$$

或 perfect complex 的 $Rf_\ast$ 类。两种定义都与三角形可加性相容，因此从派生函子同构降到 $K$-群等式。证毕。

**命题 AP.6（cohomology 推前复合）.** 对 proper maps，在 Chow 群或已定义相应
Gysin 推前的紧支集上同调中，有

$$
(g\circ f)_\ast=g_\ast f_\ast
$$

在 Chow groups 或 compactly supported cohomology 上成立。

**证明.** Chow 情形中 proper pushforward 按闭子簇的函数域次数定义，复合时域扩张次数相乘。cohomology 情形中推前由 Poincare duality 或 trace 定义，trace/counit 的复合律给等式。证毕。

## AP.4 GRR 的因子分解证明

**命题 AP.7（因子分解）.** 按 AK.4 的整体相对射影嵌入约定，光滑复代数簇之间的
射影态射可分解为

$$
X\xrightarrow{i}\mathbb P^N_Y\xrightarrow{p}Y,
$$

其中 $i$ 是正则闭嵌入，$p$ 是射影空间丛投影。

**证明.** 直接用命题 AK.8 的分解，其两个因子正是 AP.8 所需的类型。
[相对射影嵌入](AK_deformation_to_normal_cone_and_grr_modules.md#ak4-一般-proper-morphism) 证毕。

**输入定理 AP.8（基本因子的 GRR）.** 使用下面两类基本因子的 GRR。

1. 射影丛投影。
2. 正则闭嵌入。法锥变形和带支集比较的使用见 AK.5–AK.7。

**定理 AP.9（GRR 复合证明模块）.** 接受 AP.5–AP.8 后，GRR 对光滑复代数簇之间的射影态射成立。

**证明.** 由 AP.7，把给定态射写成两个基本因子的复合，AP.8 给每个因子的 GRR。
若 $f:X\to Y$ 和 $g:Y\to Z$ 均满足 GRR，使用 AP.3 的变换 $\tau$，有

$$
\begin{aligned}
\tau_Z((g\circ f)_*\alpha)
&=\tau_Z(g_* f_*\alpha)\\
&=g_*\tau_Y(f_*\alpha)\\
&=g_*f_*\tau_X(\alpha)\\
&=(g\circ f)_*\tau_X(\alpha).
\end{aligned}
$$

第一步与最后一步分别由 AP.5 与 AP.6 给出，中间两步分别对 $g$ 和 $f$ 使用 GRR。
因此 GRR 对原态射成立。证毕。

## AP.5 与 condensed/analytic 追踪

第三卷在 condensed/analytic 框架中使用 GRR 时，应记录：

1. $K$-类所在范畴：perfect complex、coherent sheaf 的 $G_0$，或 analytic perfect object；
2. pushforward 是 $Rf_\ast$、$f_!$ 还是 compactly supported trace；
3. Todd class 使用真实 tangent bundle、virtual tangent bundle 或 dualizing complex；
4. Chern character 取值的 cohomology 理论。

没有这四项，Riemann-Roch 公式只是同形状表达式，不是定理。

## 练习

1. 写出 closed-open 分解 $Z\subset X$、$U=X\setminus Z$ 的 $G_0$ 右正合列。
2. 证明 AP.5 中 Grothendieck group 推前与三角形可加性相容。
3. 对 closed immersion $i:Z\hookrightarrow X$，说明 $i_\ast$ 在 Chow group 中如何作用于闭子簇。
4. 用 AP.9 解释为什么 AK 中的相对射影分解足以把 GRR 化为基本因子。
