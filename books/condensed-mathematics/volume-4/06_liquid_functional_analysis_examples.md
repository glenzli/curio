# 第六章：liquid 化中的连续性与正合性

把 Banach 或 Fréchet 空间送入凝聚范畴时，最容易混淆的两件事是“对象属于 liquid
子范畴”和“某条拓扑正合列仍然正合”。前者由测度对象的 Hom 判别控制，后者却要求
参数族能够局部连续提升。即使每一项都已经 liquid，也不能跳过这个提升问题；反过来，
只要有连续截面，正合性可以直接在每个测试空间上验证。

本章沿用第一卷固定的 $\kappa$-测试层级，并固定 $0<p\le1$。我们先计算 Banach 与
Fréchet 对象在紧参数空间上的取值，再把
$C^\infty([0,1])=\varprojlim_m C^m([0,1])$ 展开成可逐层检查的例子。最后对微分算子
$d/dx$ 写出连续积分截面，并以稠密嵌入 $\ell^1\hookrightarrow c_0$ 说明 Hausdorff
拓扑商与凝聚 cokernel 何时给出不同输出。

## 6.1 Banach 空间

Banach 空间 $V$ 的候选 liquid 对象就是凝聚化：

$$
\underline V(S)=\operatorname{Cont}(S,V),
\qquad S\in\mathbf{CHaus}_\kappa.
$$

凝聚化是构造，liquid 是该凝聚对象满足的额外性质：对每个
$S\in\mathbf{ProFin}_\kappa$，Dirac 映射应诱导同构

$$
\operatorname{Hom}_{\underline{\mathbb R}}(\mathcal M_{<p}[S],\underline V)
\xrightarrow{\sim}
\operatorname{Hom}_{\underline{\mathbb R}}(\underline{\mathbb R}[\underline S],\underline V)
\cong \underline V(S).
$$

这里 $\mathcal M_{<p}=\bigcup_{0<q<p}\mathcal M_q$；把它换成单个
$\mathcal M_p$ 或普通 Radon measures 会改变命题。

**外部输入定理 6.1.1（经典完备空间的 membership）.** 每个实 Banach 空间的
$\underline V$ 对所有 $0<p\le1$ 都是 $p$-liquid。更一般地，$p$-Banach
空间以及 complete locally $p$-convex 空间的凝聚化都是 $p$-liquid。

**来源与边界.** 这是第二卷输入 D.6，即 CS26 Theorem 2.14、Lemma 2.16 及其后的
逆极限推论。它判定单个凝聚化对象 $\underline V$ 是否 $p$-liquid。对于 Banach
空间之间的连续线性满射，§6.4 用开映射定理与参数提升单独证明凝聚化后的满射性。

**例 6.1.2。** 若 $S$ 是有限离散集合，则

$$
\underline V(S)\cong V^S.
$$

若 $S$ 是无限 profinite 集合，则 $\underline V(S)$ 是连续映射空间，不是所有集合映射 $S\to V$。

**证明。** 有限离散空间上的每个映射都连续，所以得到 $V^S$。对一般 profinite $S$，凝聚化按定义取连续映射；连续性要求 $S$ 的紧全不连通拓扑与 $V$ 的范数拓扑相容。例如映射必须把足够小的 clopen 分块送入 $V$ 的小邻域，远强于集合映射条件。证毕。

## 6.2 Fréchet 空间

全纯函数空间 $\mathcal O(U)$ 常为 Fréchet 空间。第三卷中，Dolbeault 复形的项应放入 liquid 范畴，以保留拓扑和连续性。

设

$$
V=\varprojlim_nV_n
$$

是 Banach 空间的可数逆极限表示，并赋予逆极限拓扑。对紧 Hausdorff $S$，自然映射

$$
\operatorname{Cont}(S,V)\to
\varprojlim_n\operatorname{Cont}(S,V_n)
$$

是同构。

**证明。** 映射 $f:S\to V$ 与坐标映射 $f_n:S\to V_n$ 相容，且每个 $f_n$ 连续。反过来，给定相容连续族 $(f_n)$，由逆极限的集合性质得到唯一映射 $f:S\to V$。逆极限拓扑的定义说明 $f$ 连续当且仅当所有坐标 $f_n$ 连续。证毕。

这个命题解释了 Fréchet 空间与凝聚测试对象相容的基本原因：紧 Hausdorff 参数族可以逐 Banach 层检查。

**推论 6.2.1.** 每个实 Fréchet 空间 $V$ 的凝聚化对所有
$0<p\le1$ 都是 $p$-liquid。

**证明.** 用定义拓扑的递增可数半范数 $r_n$，把 $V/\ker r_n$ 完备化为
Banach 空间 $V_n$。相容族可在各层用来自 $V$ 的向量近似，所得序列在每个半范数
下都是 Cauchy，所以完备性给出 $V\cong\varprojlim_n V_n$。逼近的具体做法见
[卷二推论 5.6](../volume-2/05_liquid_vector_spaces.md#53-banach-与-fréchet-对象确实-liquid)。
上面的逐测试对象同构给

$$
\underline V\cong\varprojlim_n\underline{V_n}.
$$

输入定理 6.1.1 说明每个 $\underline{V_n}$ 是 $p$-liquid，而 CS26 Theorem 3.11
说明 liquid 对象对逆极限封闭，故 $\underline V$ 也是 $p$-liquid。证毕。

### Worked example：$C^\infty([0,1])$ 的逐阶导数输入

对 $m\ge0$，令

$$
V_m=C^m([0,1]),
\qquad
\|f\|_m=\max_{0\le j\le m}\|f^{(j)}\|_\infty.
$$

$V_m$ 是 Banach 空间，忘掉最高阶导数给连续单射
$V_{m+1}\to V_m$，而且

$$
C^\infty([0,1])\cong\varprojlim_mV_m
$$

作为拓扑向量空间。给紧 Hausdorff 空间 $S$ 和映射
$F:S\to C^\infty([0,1])$，计算步骤如下：对每个 $m$ 取
$F_m:S\to C^m([0,1])$；检查 $F_m$ 连续；再检查
$F_{m+1}$ 忘掉最高阶导数后等于 $F_m$。全部检查通过时，逆极限拓扑给出唯一连续的
$F$，所以

$$
\underline{C^\infty([0,1])}(S)
\cong
\varprojlim_m\underline{C^m([0,1])}(S).
$$

输入是一族有限阶可微函数的连续参数族，输出是平滑函数的连续参数族。若相容性在某
一阶失败，就没有集合层面的逆极限元素；若把 $C^\infty$ 换成同一底层集合上的更细
拓扑，则逐坐标连续也不再自动推出目标拓扑下连续。故“逆极限拓扑”是计算输入的一
部分，而不是记号上的省略。

## 6.3 分布空间

连续微分会给凝聚对象上的态射。先取复流形 $X$ 上的光滑 Dolbeault 复形

$$
0\to\mathcal A_X^{r,0}\xrightarrow{\bar\partial}
\mathcal A_X^{r,1}\xrightarrow{\bar\partial}\cdots .
$$

全局截面带光滑拓扑，$\bar\partial$ 是连续线性算子。下面的构造只使用拓扑向量空间
与连续微分，也适用于带弱拓扑的分布。

**命题 6.3.1（凝聚化保持复形结构）。** 若 $V^\bullet$ 是拓扑向量空间复形，且每个微分 $d^n:V^n\to V^{n+1}$ 连续，则

$$
\underline{V^\bullet}(S)=\operatorname{Cont}(S,V^\bullet)
$$

逐次定义凝聚向量空间复形。

**证明。** 对每个紧 Hausdorff $S$，连续映射的复合仍连续，所以 $d^n$ 诱导

$$
\operatorname{Cont}(S,V^n)\to
\operatorname{Cont}(S,V^{n+1}).
$$

因为 $d^{n+1}\circ d^n=0$ 在 $V^\bullet$ 中成立，逐点复合后仍为零。对 $S$ 的反变
函子性来自连续映射的预合成，各项是[卷一命题 3.7](../volume-1/03_condensed_sets.md#33-拓扑空间给出的凝聚集合)
所构造的层，向量空间运算逐点给出。证毕。

**例 6.3.2（弱拓扑下的分布微分）。** 对开集 $U\subseteq\mathbb R^d$，
给分布空间 $\mathcal D'(U)$ 赋由各测试函数 $\phi\in C_c^\infty(U)$ 的取值
$u\mapsto u(\phi)$ 生成的弱拓扑。测试函数的偏导保持紧支撑，而且在每个固定支撑
的光滑半范数中只提高一阶。分布微分定义为 $(\partial_j u)(\phi)=-u(\partial_j\phi)$。
右端对 $u$ 连续，故 $\partial_j$ 对弱拓扑连续，逐项凝聚化可用于分布值的形式复形。

这个命题只输出一个复形；它没有声称逐项凝聚化与取 cohomology 交换。要得到后一个
结论，还必须控制像的拓扑和商映射的局部连续提升，下一节将直接计算这一点。

## 6.4 Exactness 与 cohomology 的边界

逐项 membership 不保证凝聚化保持 cokernel。设

$$
0\longrightarrow V'\longrightarrow V\xrightarrow{q}V''\longrightarrow0
$$

是底层向量空间正合的连续线性映射列，并假设左端态射给出 $V'$ 到 $\ker q$ 的
拓扑同构，其中 $\ker q$ 带子空间拓扑。
则左端 kernel 在凝聚化后仍正确；右端 cokernel 正确当且仅当：对每个
$S\in\mathbf{ProFin}_\kappa$ 和连续 $f:S\to V''$，存在有限联合满射覆盖
$S_i\to S$，使 $f|_{S_i}$ 有连续提升到 $V$。这是 sheaf 满射的局部提升判据在
profinite 站点上的形式。两个测试站点的比较见[卷一第五章](../volume-1/05_comparison_of_test_sites.md)。

**充分条件 6.4.1.** 若 $q$ 有连续截面（不要求线性），则上述局部提升条件成立，
所以凝聚短正合列正合。

**证明.** 对任意 $f:S\to V''$，截面 $s$ 给出全局连续提升 $s\circ f$。证毕。

若 $V,V''$ 都是 Fréchet 空间，连续线性满射 $q$ 由开映射定理为开。
[第二卷第五章](../volume-2/05_liquid_vector_spaces.md)证明，任意 profinite 参数映射
$f:S\to V''$ 都能沿这样的 $q$ 连续提升。证明逐次细化有限开闭分割，并在完备源
空间取一致极限。液态模的 membership 与这里的提升使用不同的输入。

**Worked example 6.4.2（微分与积分）。** 考虑 Fréchet 空间复形

$$
0\longrightarrow C^\infty([0,1])
\xrightarrow{D}
C^\infty([0,1])
\longrightarrow0,
\qquad Df=f'.
$$

输入函数 $g$ 的连续提升由

$$
(Ig)(x)=\int_0^xg(t)\,dt
$$

给出。逐阶半范数满足

$$
\|Ig\|_m\le \|g\|_{\max(m-1,0)}
$$

（其中用到区间长度为 $1$），故 $I$ 连续，且 $D\circ I=\mathrm{id}$。
对任意紧参数空间 $S$ 和连续族 $G:S\to C^\infty([0,1])$，步骤就是逐点积分，输出
$I\circ G$ 仍连续。因此凝聚化后的 $\underline D$ 是 epimorphism，并且

$$
H^0(\underline{C^\infty}\xrightarrow{\underline D}\underline{C^\infty})
\cong\underline{\mathbb R},
\qquad
H^1=0.
$$

第一式来自 $Df=0$ 当且仅当 $f$ 为常函数；第二式来自积分截面。这里输入、提升步骤与
cohomology 输出都已确定，不需要额外 liquid exactness 定理。

**失败例 6.4.3（稠密像不等于凝聚满射）。** 取连续稠密嵌入

$$
\ell^1\hookrightarrow c_0.
$$

其像不是全部 $c_0$；例如 $y=(1/n)_{n\ge1}$ 属于 $c_0$ 而不属于 $\ell^1$。把 $y$
看成点测试对象上的常截面。任意非空覆盖 $T\to *$ 上若有提升
$T\to\ell^1$，逐点复合到 $c_0$ 都必须等于 $y$，这将迫使 $y$ 位于 $\ell^1$ 的像中，
矛盾。因此

$$
\underline{\ell^1}\longrightarrow\underline{c_0}
$$

不是 epimorphism，其凝聚 cokernel 非零。另一方面，按闭包取 Hausdorff 拓扑 cokernel
会得到 $c_0/\overline{\ell^1}=0$。失败条件正是把“稠密”误当成“局部可提升”；两个
cokernel 的输出属于不同范畴。

应用到 Fréchet 复形 $V^\bullet$ 时，要比较

$$
H^q(\underline{V^\bullet})
\quad\text{与}\quad
\underline{\ker d^q/\operatorname{im}d^{q-1}},
$$

设 $\operatorname{im}d^{q-1}$ 在 $V^q$ 中闭。令
$Z^q=\ker d^q$、$B^q=\operatorname{im}d^{q-1}$，给二者子空间拓扑，
给 $H^q_{\mathrm{top}}=Z^q/B^q$ 商拓扑。$Z^q$ 和 $B^q$ 都是闭子空间，因而是
Fréchet 空间，$H^q_{\mathrm{top}}$ 也是 Fréchet 空间。连续满射
$V^{q-1}\twoheadrightarrow B^q$ 与 $Z^q\twoheadrightarrow H^q_{\mathrm{top}}$
都满足上述提升条件。所以凝聚像为 $\underline{B^q}$，凝聚核为 $\underline{Z^q}$，
从而 $H^q(\underline{V^\bullet})\cong\underline{H^q_{\mathrm{top}}}$。

## 6.5 Liquid 判别与 completion

$\mathcal M_{<p}[S]$ 的 Hom 判别控制对象对测度参数族的响应。这与 Banach 完备化
不同：Banach 完备化修补 Cauchy 列；liquidification 是 analytic ring 所定义的反射
局部化；而 $V\mapsto\underline V$ 只是经典空间的凝聚化。三者类型不同。

## 6.6 Dolbeault 复形中的闭值域

在 Dolbeault 的 Fréchet 全局截面复形里，若 Hodge 理论给出闭值域，6.4 节就能识别
相应次数的凝聚上同调。Hodge/Green 算子还可以提供连续分裂，用来构造调和代表。
若换成一般分布空间或其他拓扑向量空间，须检验相关商映射的局部提升。
Banach、Fréchet 空间的 liquid 归属仍由 6.1.1 的测度定理和 6.2 节的逆极限论证给出。

## 练习

[查看本章解答](SOLUTIONS.md#第六章)

<div data-mb-exercise="v4-6-1">

**练习 6.1.** 说明 Banach completion 与 liquid localization 的区别。

</div>

<div data-mb-exercise="v4-6-2">

**练习 6.2.** 写出 $p$-liquid 判别式，并指出其中的测试对象。

</div>

<div data-mb-exercise="v4-6-3">

**练习 6.3.** 取紧复流形上的光滑 Dolbeault 全局截面复形。用局部坐标中的
逐阶导数半范数解释 $\bar\partial$ 为什么诱导凝聚态射，并指出要使用 6.4 节的
Fréchet 判据来比较上同调，还须核对哪一项的值域。

</div>

<div data-mb-exercise="v4-6-4">

**练习 6.4.** 设 $V=\varprojlim_nV_n$ 是 Fréchet 空间表示。证明紧 Hausdorff $S$ 上连续映射 $S\to V$ 等价于相容的连续映射族 $S\to V_n$。

</div>

<div data-mb-exercise="v4-6-5">

**练习 6.5.** 设连续线性满射 $q:V\to W$ 有连续截面。证明凝聚化后 $\underline q$
是 epimorphism，并指出证明中为何不需要截面线性。

</div>

<div data-mb-exercise="v4-6-6">

**练习 6.6.** 完成 $I:C^\infty([0,1])\to C^\infty([0,1])$ 的逐半范数连续性估计。

</div>

<div data-mb-exercise="v4-6-7">

**练习 6.7.** 用 $y=(1/n)$ 证明
$\underline{\ell^1}\to\underline{c_0}$ 不是 epimorphism，并比较代数 cokernel、
Hausdorff 拓扑 cokernel 与凝聚 cokernel。

</div>
