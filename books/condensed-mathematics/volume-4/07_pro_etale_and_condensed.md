# 第七章：两个站点上的投射局部对象

把有限集合 $I$ 看成离散紧空间，或看成域上有限 étale 对象
$\coprod_I\operatorname{Spec}k$ 的分支，两边的层条件都化为有限乘积。本章先算这个
等化子，再用分裂覆盖构造 Čech 收缩。对无限 profinite 参数，将连续 $k$-值函数组成的
环取谱，就能构造实际的比较函子。最后通过 Wolf 的定理进入一般概形上的高阶比较。

## 7.1 先固定两个不同的站点

凝聚侧取

$$
\mathbf{CHaus}_\kappa
$$

及其有限 jointly surjective 覆盖。凝聚集合或凝聚阿贝尔群是这个站点上的 sheaf；
测试对象只携带紧 Hausdorff 拓扑，没有到某个 scheme 的结构映射。

几何侧固定 scheme $X$，取 Bhatt--Scholze 的小 pro-etale 站点

$$
X_{\operatorname{proet}}.
$$

按 Bhatt--Scholze 的原始口径，对象是 weakly étale 态射 $U\to X$：该态射平坦，且
对角态射 $U\to U\times_XU$ 也平坦；覆盖取这些对象之间的 fpqc 覆盖。之所以能在
仿射图中使用 étale 代数的滤过余极限，是因为 weakly étale 的环映射
$A\to B$ 有忠实平坦的 ind-étale 延拓 $B\to C$，使 $A\to C$ 也是 ind-étale。
定义、小性约定和这项细化分别见 Bhatt–Scholze Definition 4.1.1、
Remark 4.1.2 与 Theorem 2.3.4。[原文](https://arxiv.org/abs/1309.1198)

两个函子类别分别是

$$
\operatorname{Shv}(\mathbf{CHaus}_\kappa)
\quad\text{与}\quad
\operatorname{Shv}(X_{\operatorname{proet}}).
$$

同样写成“取 sheaf”不会在它们之间自动产生函子。特别地，一个 profinite 集合 $S$
本身不是 $X$-scheme，而一个 pro-etale 对象 $U\to X$ 也没有自动成为紧 Hausdorff
空间。

## 7.2 Worked example：有限分支上的同一个等化子形状

令 $k$ 为代数闭域，$X=\operatorname{Spec}k$，并取有限集合 $I$。在 pro-etale 侧令

$$
U_I=\coprod_{i\in I}X\longrightarrow X.
$$

这是有限 étale 对象。各分支嵌入 $X_i\to U_I$ 构成覆盖，而且

$$
X_i\times_{U_I}X_j
\cong
\begin{cases}
X,&i=j,\\
\varnothing,&i\ne j.
\end{cases}
$$

若 $G$ 是集合值 pro-etale sheaf，sheaf 等化子为

$$
G(U_I)\longrightarrow
\prod_{i\in I}G(X_i)
\rightrightarrows
\prod_{(i,j)\in I^2}G(X_i\times_{U_I}X_j).
$$

非对角交为空，对角上的两条限制映射相同；再用 $G(\varnothing)=*$，得到

$$
G(U_I)\cong\prod_{i\in I}G(X).
$$

对阿贝尔群值 sheaf，空对象上的值换成 $0$，结论仍然相同。

凝聚侧把同一个有限集合 $I$ 赋予离散拓扑，以各单点
$\{i\}\to I$ 覆盖。交空间也满足

$$
\{i\}\times_I\{j\}
\cong
\begin{cases}
*,&i=j,\\
\varnothing,&i\ne j.
\end{cases}
$$

所以任意凝聚 sheaf $F$ 满足

$$
F(I)\cong\prod_{i\in I}F(*).
$$

这里的输入分别是 $G$ 与 $F$，步骤都是把覆盖代入 sheaf 等化子，输出都是有限乘积。
但没有额外指定 $G(X)\cong F(*)$，两个输出之间仍没有同构。这个例子证明的是下降计算
的共同形式，而不是两个 topos 的等价。

## 7.3 好测试对象怎样检测 sheaf

下面的命题与几何来源无关，因而可以同时用于两个站点。

**命题 7.3.1（覆盖检测）。** 设 $\mathcal C$ 是站点，
$\mathcal P\subset\mathcal C$ 是一族对象，并假设每个 $U\in\mathcal C$ 都有覆盖
$\{P_a\to U\}$，其中 $P_a\in\mathcal P$。若阿贝尔群值 sheaf $F$ 对所有
$P\in\mathcal P$ 都满足 $F(P)=0$，则 $F=0$。

**证明。** 对任意 $U$ 选上述覆盖。sheaf 的分离性给单射

$$
F(U)\hookrightarrow\prod_aF(P_a).
$$

右侧为零，故 $F(U)=0$。由于 $U$ 任意，$F$ 为零 sheaf。证毕。

凝聚站点中的投射提升与覆盖存在性见[卷一第六章](../volume-1/06_extremally_disconnected_spaces.md#62-投射性)。
在几何侧用 w-contractible 仿射对象。它们上的忠实平坦 weakly étale 态射有截面，
而每个仿射概形都有这类对象给出的覆盖。这里使用 Bhatt–Scholze
Definition 1.4、Theorem 1.5 及 Lemma 4.2.7。[原文](https://arxiv.org/abs/1309.1198)

## 7.4 分裂覆盖为什么杀死 Čech 障碍

投射局部对象最直接的用途，是把覆盖变成带截面的覆盖。设 $V\to P$ 是覆盖并有截面
$s:P\to V$。它的增广 Čech nerve 为

$$
\cdots
V\times_PV\times_PV
\rightrightarrows
V\times_PV
\rightrightarrows
V
\longrightarrow P.
$$

**命题 7.4.1（分裂 Čech 收缩）。** 设 $p:V\to P$ 有截面，且各重纤维积存在。
对任意阿贝尔群值预层 $F$，这个增广 Čech 上链复形可缩。

**证明。** 写 $V_q=V^{\times_P(q+1)}$、$V_{-1}=P$，并令
$a_q:V_q\to V_{q+1}$ 在已有坐标前插入它们在共同底点处的截面值，令 $a_{-1}=s$。
记删去第 $i$ 个坐标的面映射为 $\partial_i$。对 $q\ge0$，有
$\partial_0a_q=\operatorname{id}$，而 $i\ge1$ 时
$\partial_i a_q=a_{q-1}\partial_{i-1}$。记 $h^{q+1}=F(a_q)$，
并令 $d^q=\sum_{i=0}^{q+1}(-1)^i F(\partial_i)$。反变性给出

$$
h^{q+1}d^q
=\operatorname{id}-d^{q-1}h^q.
$$

$q=-1$ 时，$h^0d^{-1}=F(p\circ s)=\operatorname{id}$。这就给出整个增广复形的
链收缩。证毕。

卷一在极不连通测试对象 $T$ 上计算自由群值复形时，逐个为
$\operatorname{Cont}(T,E)\twoheadrightarrow\operatorname{Cont}(T,S)$
选取集合截面。逐个 $T$ 得到正合性，就足以检验层化后的复形。本节的截面是站点中的
态射 $s:P\to V$，因此插入截面给出的收缩对任意反变预层 $F$ 都适用。极不连通对象和
w-contractible 对象的共同作用，是为适当的覆盖提供这种截面。
[卷一附录 G §G.3](../volume-1/G_basic_ext_and_tor_calculations.md#g3-cech-型分解)

收缩的结论只涉及选定的覆盖。比如在圆周 $S^1$ 的通常开集站点上，恒等覆盖有截面，
它的正次 Čech 上同调全为零。但指数映射给出层的短正合列

$$
0\longrightarrow \mathbb Z_{S^1}\longrightarrow\mathcal C^0_\mathbb R
\xrightarrow{\exp(2\pi i-)}\mathcal C^0_{S^1}\longrightarrow0,
$$

其中 $\mathbb Z_{S^1}$ 是局部常值整系数层。恒等函数 $S^1\to S^1$ 没有连续的全局
对数。按全局截面的长正合列，它经连接同态给出
$H^1(S^1,\mathbb Z_{S^1})$ 的一个非零元。下一章回到凝聚站点，把导出截面写为
截面谱的负次同伦群。[指数映射的局部提升](../volume-1/L_boundary_examples_and_counterexamples.md#l1-sheaf-满射不是逐对象满射) · [§8.2](08_catalogue_and_open_problems.md#82-eilenberg--mac-lane-对象与导出截面)

## 7.5 无限 profinite 层需要真正的比较函子

固定域 $k$ 与 $X=\operatorname{Spec}k$。把 $k$ 视为离散空间，并在需要比较大小
截断时取 $\kappa>|k|$。

**命题 7.5.1（域上的 profinite 参数）。** 对 profinite 集合
$S=\varprojlim_iS_i$，其中 $S_i$ 取有限开闭商，令

$$
U_S=\varprojlim_i\coprod_{s\in S_i}X
\cong\operatorname{Spec}C(S,k),
\qquad C(S,k)=\varinjlim_i k^{S_i}.
$$

$S\mapsto U_S$ 定义到 $X_{\mathrm{proet}}$ 的函子，保持纤维积，并把有限联合满射族
送到覆盖。因此若 $G$ 是 $X_{\mathrm{proet}}$ 上的集合值层，则 $S\mapsto G(U_S)$
是 profinite 站点上的层。

**证明。** 每个连续函数 $S\to k$ 由其有限多个非空开闭纤维构成的商分解，因此
$C(S,k)=\varinjlim_i k^{S_i}$。右边是有限 étale $k$-代数的滤过余极限，故
$U_S\to X$ 为 weakly étale（Stacks Project，Tag 097N）。

对任意 $X$-概形 $Y$，到 $\coprod_{s\in S_i}X$ 的 $X$-态射等价于给出由 $S_i$
作下标的开闭分解（允许空部分），也就是给出连续映射 $|Y|\to S_i$。取极限得到自然双射

$$
\operatorname{Hom}_X(Y,U_S)\cong\operatorname{Cont}(|Y|,S).
$$

右边对 $S$ 函子化，并把空间的纤维积送到集合的纤维积，故由 Yoneda 得到所需
函子和纤维积比较。对任意扩域 $K/k$，$\operatorname{Spec}K$ 代入上式给出同一个
集合 $S$，且从 $k$ 的有理点扩域对应恒等。因此 $U_S$ 的每个点都来自一个 $k$-有理点
（可取该点的剩余域代入），其对应的标签 $s$ 唯一。连续映射 $P_i\to S$ 诱导的
$U_{P_i}\to U_S$ 在点上给原映射。基本开集 $D(f)$ 对应 $\{s:f(s)\ne0\}$，而每个
开闭集都可取其特征函数作 $f$。因此该点集双射是同胚。

任意两个 $X_{\mathrm{proet}}$ 对象之间的态射都是 weakly étale（Bhatt–Scholze
Lemma 4.1.7）。所以对于有限联合满射族 $P_i\to S$，源和目标均仿射，
$\coprod_i U_{P_i}\to U_S$ 是平坦拟紧满射，给出 fpqc 覆盖。覆盖和二重交相容性
将 $G$ 的等化子条件拉回到 profinite 站点。证毕。

当 $S=\mathbb N\cup\{\infty\}$ 时，$C(S,k)$ 是最终常值序列环。

**例 7.5.2（有限层截面的余极限）。** 取无限 profinite 空间 $S$，令 $G=h_{U_S}$。
可表预层满足 fpqc 下降，所以它是 pro-étale 层。[Stacks Project，Lemma 35.13.7](https://stacks.math.columbia.edu/tag/023Q)
由上面的同胚与态射公式，
$G(U_{S_i})$ 给出从有限商 $S_i$ 到 $S$ 的映射，沿 $U_S\to U_{S_i}$ 拉回就得到
经过该有限商的连续映射 $S\to S$。因此

$$
\varinjlim_i G(U_{S_i})\longrightarrow G(U_S)
$$

的像都对应有限像的连续映射。恒等态射对应 $\operatorname{id}_S$，它不在像中。

若 $k$ 可分闭，Bhatt–Scholze Example 4.1.10 还把 $\operatorname{Spec}k$ 的
拟紧拟分离 pro-étale 对象用 $U_S$ 完整刻画，覆盖对应有有限联合满射子族。
这给出了域上将 profinite 测试站点识别为几何站点中一组覆盖基的情形。
[原文](https://arxiv.org/abs/1309.1198)

## 7.6 已知的 pro-étale--pyknotic 比较

**外部输入定理 7.6.1（Wolf）.** 设 $X$ 是 coherent scheme，并令
$\operatorname{Gal}(X)$ 为 Barwick--Glasman--Haine 意义的 Galois category。则 $X$
的 hypercomplete pro-étale $\infty$-topos 等价于
$\operatorname{Gal}(X)$ 在 pyknotic spaces 中的连续表示范畴。

定理中的比较经过 $\operatorname{Gal}(X)$，并使用 $X$ 的 coherent 假设和左侧的
超完备性。上一节的 $S\mapsto G(U_S)$ 则由域上的显式比较函子定义，经 profinite
站点比较给出凝聚集合。将 Wolf 的等价稳定化可得到谱值接口；沿它比较 solid 或
analytic 局部化时，还须识别相应 Dirac–测度余纤维与幺半结构。

## 7.7 共同机制停在何处

本章得到的共同结论是形式性的：有限不交分支把 sheaf 值化为乘积；足够多的好测试
对象检测零 sheaf；带截面的覆盖使增广 Čech 复形收缩。这些命题在两个站点上都可
调用，因为证明只用覆盖与 sheaf 公理。两侧真正不同的内容，是好对象的几何构造、
pro-etale 逆极限的合法性以及可能的站点比较函子。附录 D 保留两个站点的对照表和
典型误用；本章的 finite worked example 与收缩证明则提供其数学主线。

## 练习

[查看本章解答](SOLUTIONS.md#第七章)

<div data-mb-exercise="v4-7-1">

**练习 7.1.** 对 $I=\{0,1,2\}$ 写出 7.2 节等化子的每一个非空交项，并直接构造
$G(U_I)\to G(X)^3$ 的逆映射。

</div>

<div data-mb-exercise="v4-7-2">

**练习 7.2.** 把命题 7.3.1 推广为：若 sheaf 态射在所有 $P\in\mathcal P$ 上为单射，
则它在所有对象上为单射。

</div>

<div data-mb-exercise="v4-7-3">

**练习 7.3.** 对带截面覆盖写出增广 Čech 复形前四项，并分别在 $F(V)$ 和
$F(V\times_P V)$ 上展开 $dh+hd=\operatorname{id}$。

</div>

<div data-mb-exercise="v4-7-4">

**练习 7.4.** 令 $S=\mathbb N\cup\{\infty\}$。证明
$C(S,k)$ 是最终常值的 $k$-值序列环，并写出它作为有限函数环 $k^{S_i}$ 的滤过余极限。

</div>

<div data-mb-exercise="v4-7-5">

**练习 7.5.** 取命题 7.5.1 的 $S$ 和一个二元联合满射覆盖 $P_0,P_1\to S$。
写出 $F_G(S)=G(U_S)$ 的粘合等化子，并指出哪一步用到 $U_{P_i\times_SP_j}$
与 $U_{P_i}\times_{U_S}U_{P_j}$ 的比较。

</div>

<div data-mb-exercise="v4-7-6">

**练习 7.6.** 逐项说明定理 7.6.1 为什么不是
$\operatorname{Shv}(X_{\operatorname{proet}})\simeq
\operatorname{Shv}(\mathbf{CHaus})$ 的断言。

</div>
