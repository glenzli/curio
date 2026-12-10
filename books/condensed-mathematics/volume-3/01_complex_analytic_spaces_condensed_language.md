# 第一章：复解析空间的凝聚语言

同一个原点可以由 $z=0$ 或 $z^2=0$ 定义。点集相同，后者的局部函数环还保存了
一个平方为零的元。复解析空间从局部函数层记录这部分信息。对函数作分析运算时，
还要记录它们怎样在紧子集上一致收敛。本章用圆盘上的 Fréchet 拓扑计算一族连续
变化的全纯函数，再引用 Clausen–Scholze 的结构层构造把局部模型放入解析几何。

## 1.1 局部零点模型

**定义 1.1（复解析空间）.** 复解析空间是一个局部环化空间
$(X,\mathcal O_X)$，使每个点 $x\in X$ 都有开邻域 $V$，以及开集
$U\subset\mathbb C^n$ 和局部有限生成的理想层
$\mathcal I\subset\mathcal O_U$，满足

$$
(V,\mathcal O_X|_V)
\cong
\bigl(Z(\mathcal I),\,
(\mathcal O_U/\mathcal I)|_{Z(\mathcal I)}\bigr).
$$

允许 $\mathcal I$ 为非根理想时，商结构层可含非零幂零元。经典复空间采用 Hausdorff、
第二可数的约定。若局部模型都可取 $\mathcal I=0$，则 $X$ 是复流形。

**例 1.2（双点）.** 在圆盘 $\Delta$ 上取理想 $(z^2)$。底层零点集只有原点，但局部环

$$
\mathbb C\{z\}/(z^2)
$$

含有非零幂零元 $\bar z$。连续函数的点值看不见 $\bar z$，结构层却能看见；因此复
解析空间不能只由底层拓扑空间定义。

复流形上的结构层截面为全纯函数。若 $E\to X$ 是秩 $r$ 全纯向量丛，其全纯截面层记为
$\mathcal O(E)$；在全纯平凡化上，它等于 $\mathcal O_X^{\oplus r}$。

## 1.2 全纯函数的 Fréchet 拓扑

令 $\Delta^n=\{z\in\mathbb C^n:|z_i|<1\}$。取递增数列
$0<r_1<r_2<\cdots<1$ 且 $r_m\to1$，在 $\mathcal O(\Delta^n)$ 上定义半范数

$$
p_m(f)=\sup_{|z_i|\le r_m}|f(z)|.
$$

**命题 1.3.** 这些半范数使 $\mathcal O(\Delta^n)$ 成为 Fréchet 空间；所得拓扑与
紧开一致收敛拓扑相同。

**证明.** 闭多圆盘 $\{|z_i|\le r_m\}$ 穷尽 $\Delta^n$ 的紧子集，因此这些半范数
生成紧开拓扑，并给出可数可度量局部凸结构。若 $(f_j)$ 对所有 $p_m$ 都是 Cauchy，
则它在每个闭小多圆盘上一致收敛到连续函数 $f_m$；不同 $m$ 的极限由唯一性相容，故
拼成 $f:\Delta^n\to\mathbb C$。Weierstrass 一致收敛定理说明紧集上一致极限 $f$
仍全纯，而且 $p_m(f_j-f)\to0$。所以空间完备。证毕。

同样的紧穷竭论证适用于复流形的开集。限制映射连续，且
$p_K(fg)\le p_K(f)p_K(g)$，所以乘法连续。给定开覆盖，限制把全局全纯函数
同胚地识别为相容的局部函数族。对任一紧集 $K$，逐点取闭包包含在某个覆盖项内
的相对紧开邻域，再挑出有限个。闭包记为 $K_a$，则粘合后的 $p_K$ 由有限个
图上的 $p_{K_a}$ 控制。

## 1.3 一个由测试空间参数化的函数族

对紧 Hausdorff 空间 $S$，定义

$$
\underline{\mathcal O(\Delta)}(S)
=
\operatorname{Cont}(S,\mathcal O(\Delta)).
$$

**例 1.4（输入、识别与输出）.** 输入一个连续映射
$\Phi:S\to\mathcal O(\Delta)$。令

$$
F:S\times\Delta\to\mathbb C,
\qquad
F(s,z)=\Phi(s)(z).
$$

则 $F$ 连续，且每个切片 $F(s,-)$ 全纯。反过来，任意有全纯切片的连续函数 $F$
都给出唯一的连续 $\Phi:S\to\mathcal O(\Delta)$。

**证明.** 求值映射
$\mathcal O(\Delta)\times\Delta\to\mathbb C$ 对紧开拓扑连续，故第一方向由复合
得到。反方向固定 $s_0\in S$、一个闭小圆盘 $K\subset\Delta$ 及 $\varepsilon>0$。
映射 $(s,z)\mapsto F(s,z)-F(s_0,z)$ 在 $\{s_0\}\times K$ 上恒为零。对每个
$z\in K$，取 $(s_0,z)$ 的乘积邻域，使差的绝对值小于 $\varepsilon/2$。
由 $K$ 的紧性，有限个 $z$ 方向的邻域已覆盖 $K$。取对应的 $s_0$ 邻域的交，
便有 $\sup_{z\in K}|F(s,z)-F(s_0,z)|\le\varepsilon/2$。对生成 Fréchet 拓扑的
每个闭小圆盘应用此论证，得到 $\Phi$ 连续。复合两个构造后，逐点都有
$F(s,z)=\Phi(s)(z)$，故二者互逆。证毕。

当 $S=\{1,\ldots,k\}$ 有限离散时，输出退化为

$$
\underline{\mathcal O(\Delta)}(S)
\cong
\mathcal O(\Delta)^k.
$$

用卷一的收敛列 $S=\mathbb N\cup\{\infty\}$ 作测试空间，取
$\Phi(n)(z)=z^n$、$\Phi(\infty)=0$。对每个 $r_m<1$ 都有
$p_m(\Phi(n)-\Phi(\infty))=r_m^n\to0$，所以这族函数在 $\infty$ 处连续。
而 $\sup_{|z|<1}|z^n|=1$ 对每个 $n$ 都成立。收敛列在这里直接区分紧开拓扑和
整个圆盘上的一致收敛，并给出一个无限 profinite 参数的连续族。
[卷一的收敛列](../volume-1/00_preface_and_plan.md)

## 1.4 从逐开集凝聚化到解析结构层

对复流形 $X$，逐开集定义

$$
\underline{\mathcal O}_X(U)(S)
=
\operatorname{Cont}(S,\mathcal O_X(U)),
\qquad
S\in\mathbf{ProFin}_\kappa.
$$

对固定的 $U$，这是卷一的拓扑空间凝聚化。对固定的 $S$，§1.2 的拓扑粘合说明，
相容的局部连续族粘成连续族。这里可用 $\operatorname{Cont}(S,-)$ 保持拓扑积
和等化子直接验证。

**外部输入定理 1.5（Clausen--Scholze 解析建模）.** Clausen--Scholze 用
liquid 环与范畴化 locale 建模复解析空间。对其复解析空间 $X$，导出 liquid
拟相干层范畴 $C_X$ 满足开覆盖下降。在其局部 affinoid 模型 $\mathcal M(A)$ 上，
该范畴由 $D(\mathrm{Liq}_p(\mathbb C))$ 中的 $A$-模给出，拉回由沿环映射作相对
张量给出。结构层在局部来自模范畴的单位。见
[CS26 讲次 XI--XII](https://arxiv.org/pdf/2605.11731v1#page=101)。

本卷也以 $D_{\mathrm{an}}(X)$ 指这个解析派生范畴。第二章在其中实现点层的有限自由
复形，使用的是紧 Stein 局部模型中的相干比较。
[相干模型的出处](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 1.5 局部模型留下的问题

双点已经给出一个待处理的 $\mathcal O_X$-模：在结构层中进一步令 $\bar z=0$。
下一章比较这个剩余域与光滑圆盘的点层，检查各自所需的自由分解。

## 练习

[查看本章解答](SOLUTIONS.md#第一章)

<div data-mb-exercise="v3-1-1">

**练习 1.1.** 检查 $\mathbb C\{z\}/(z^2)$ 的唯一素理想为 $(\bar z)$，并说明其
底层点空间为何不能恢复幂零元。

</div>

<div data-mb-exercise="v3-1-2">

**练习 1.2.** 对有限离散 $S$ 证明
$\operatorname{Cont}(S,\mathcal O(\Delta))\cong\mathcal O(\Delta)^S$，并写出
乘法在两侧的对应。

</div>

<div data-mb-exercise="v3-1-3">

**练习 1.3.** 设 $S$ 为 profinite 空间。证明若
$\Phi:S\to\mathcal O(\Delta)$ 连续，则对每个 $0<r<1$，集合
$\{\Phi(s)|_{|z|\le r}:s\in S\}$ 在一致范数下紧。

</div>
