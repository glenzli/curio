# 第四十二章：因子化同调、$E_n$-代数与非阿贝尔 Poincare 对偶

给每个小圆盘赋一个代数值，怎样算出整个流形的值？圆周提供了最小的粘合例子。把圆周分成两个有两处交叠的开弧，两个交叠分量分别给出代数的左作用与右作用。下面用[第十八章](18_limits_adjunctions_in_infinity_categories.md)的高阶余极限写下构造，再用切割公式计算这个例子，得到 Hochschild 同调。

## 42.1 小圆盘范畴与 $E_n$-代数

**定义 42.1.** $\operatorname{Disk}^{fr}_n$ 是由有限个带标准 framing 的 $\mathbb R^n$ 的不交并组成的对称幺半 $\infty$-范畴，幺半结构为不交并。态射是光滑开嵌入，连同由其微分拉回的目标 framing 与源 framing 之间的指定相容同伦。下文简写为 $\operatorname{Disk}_n$；若改用其他切向结构，圆盘与流形范畴都采用该结构。

**定义 42.2.** 设 $C^\otimes$ 为对称幺半 $\infty$-范畴。$C$ 中的 $E_n$-代数是对称幺半函子

$$
A:\operatorname{Disk}_n\to C.
$$

记其 $\infty$-范畴为 $\operatorname{Alg}_{E_n}(C)$。

**命题 42.3.** 若 $A$ 是 $E_n$-代数，则 $A$ 在单个圆盘 $\mathbb R^n$ 上的值决定其在 $\operatorname{Disk}_n$ 对象上的值。

**证明.** 对称幺半性给出

$$
A\left(\bigsqcup_{i\in I}\mathbb R^n\right)\simeq\bigotimes_{i\in I}A(\mathbb R^n).
$$

空并对应张量单位。若要确定函子在态射上的值，还需给出多圆盘嵌入诱导的乘法及其相干性。$\square$

## 42.2 因子化同调的 Kan 延拓定义

**定义 42.4.** 记 $\operatorname{Mfld}^{fr}_n$ 为 framed $n$-维光滑流形与 framed 开嵌入组成的对称幺半 $\infty$-范畴。这里的态射仍含定义 42.1 的 framing 相容同伦。幺半结构为不交并，简写为 $\operatorname{Mfld}_n$。包含函子记作

$$
i:\operatorname{Disk}_n\hookrightarrow\operatorname{Mfld}_n.
$$

**定义 42.5.** 设 $C^\otimes$ 的底范畴可表现，且张量积分别保持小余极限。$E_n$-代数 $A:\operatorname{Disk}_n\to C$ 的因子化同调是 $A$ 沿 $i$ 的左 Kan 延拓，其在 $M$ 上的值为

$$
\int_M A\simeq\operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_{n/M}}A(U).
$$

指标对象是嵌入 $M$ 的有限圆盘并。每一个圆盘并给出一个张量值，指标图中的嵌入则给出各值之间的结构映射。下面从公式取得这个延拓的对称幺半结构。

**命题 42.6.** 对 $M=\mathbb R^n$，有自然等价

$$
\int_{\mathbb R^n}A\simeq A(\mathbb R^n).
$$

**证明.** 在 $\operatorname{Disk}_{n/\mathbb R^n}$ 中，恒等嵌入是终对象。从任何 $U\hookrightarrow\mathbb R^n$ 到它的映射空间可缩，所以点态余极限等于 $A(\mathbb R^n)$。$\square$

## 42.3 不交并与张量结构

**命题 42.7.** 因子化同调把不交并送到张量积

$$
\int_{M\sqcup N}A\simeq\left(\int_MA\right)\otimes\left(\int_NA\right).
$$

**证明.** 嵌入 $M\sqcup N$ 的每个连通圆盘落在唯一一侧。按这份分配把源分成圆盘并 $U_M,U_N$。切片中的态射及相容同伦也保持这份分配，因为 $M$ 与 $N$ 互为开闭补。拆分与取不交并互逆，给出

$$
\operatorname{Disk}_{n/(M\sqcup N)}
\simeq \operatorname{Disk}_{n/M}\times\operatorname{Disk}_{n/N}.
$$

在这个指标积上，系数由 $A$ 的对称幺半性写成 $A(U_M)\otimes A(U_N)$。先按一侧取余极限，再按另一侧取。张量分别保持这两次余极限，给出所求等价。有限不交并的任意括号和置换都按目标分量拆分同一圆盘并，故这些比较继承 $A$ 的幺半相干性。$\square$

**例子 42.8.** 若 $M=\varnothing$，则

$$
\int_{\varnothing}A\simeq\mathbb 1_C.
$$

空圆盘并是唯一能嵌入空流形的圆盘并，公式 42.5 因而取到 $A$ 的幺半单位值。

## 42.4 Excision

**定义 42.9.** 柱形粘合（collar-gluing）把 $M$ 写为

$$
M=M_-\cup_{N\times\mathbb R}M_+.
$$

这里 $N$ 是横截的 $(n-1)$ 维流形，交集有指定的乘积坐标，两边的框架结构在交集相容。可用连续映射 $M\to[-1,1]$ 表示这份数据，要求它在开区间上的原像是沿 $N$ 的乘积柱形，$M_-$ 和 $M_+$ 分别是 $[-1,1)$ 和 $(-1,1]$ 的原像。

**外部输入定理 42.10（因子化同调 excision）.** 对 $E_n$-代数 $A$，上述分解诱导自然等价

$$
\int_MA\simeq
\left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
\left(\int_{M_+}A\right).
$$

**命题 42.11.** 若一个流形由已知值的局部块经过有限次柱形粘合得到，且各粘合处的代数值和两侧作用已知，则可逐步算出其因子化同调。

**证明.** 每次应用定理 42.10，用公共柱形值上的相对张量积代替这两块。起始块若为有限圆盘并，其值由命题 42.6 和 42.7 给出。$\square$

## 42.5 把两个开弧拼成圆周

**外部输入定理 42.12.** 设 $C$ 满足定义 42.5 的可表现性和张量条件。对 $A\in\operatorname{Alg}_{E_1}(C)$，带平移不变框架的圆周满足

$$
\int_{S^1}A\simeq A\otimes_{A^e}A\simeq HH(A),
\qquad A^e=A\otimes A^{op}.
$$

取两个开弧覆盖 $S^1$，让交集有两个区间分量，并用它们作柱形粘合。两侧开弧各给一个 $A$。沿柱形参数看，两个交叠分量的方向相反，故交叠的结合代数是 $A\otimes A^{op}$。两侧的作用是 $A$ 的左右乘法，所以 excision 给出上式中的相对张量积。$HH(A)$ 可用循环 bar 对象 $[m]\mapsto A^{\otimes(m+1)}$ 的几何实现计算。这个模型来自 $A$ 的双模 bar 分辨，其中外侧的两个自由因子在作相对张量后与另一份 $A$ 合并。见 [Ayala–Francis，*Factorization homology of topological manifolds*，Theorem 3.19](https://arxiv.org/pdf/1206.5522#page=19)。

**命题 42.13.** 在定理 42.12 的条件下，$HH(A)$ 带有由圆周旋转诱导的圆作用。

**证明.** 旋转保持圆周的框架，随参数给出 $\operatorname{Disk}_{1/S^1}$ 及其点态余极限上的相干作用。沿 42.12 的等价将此作用运输到 $HH(A)$。$\square$

**例子 42.A（圆周上的共轭类）.** 取离散群 $G$，分别把它看成空间范畴和普通集合范畴中笛卡尔积下的结合代数。在空间中，循环 bar 对象的实现是一个作用群胚的分类空间。这个群胚以 $G$ 的元素为对象，以带标签的共轭 $x\xrightarrow{h}h^{-1}xh$ 为态射。具体地，循环 bar 的 $m$-单纯形 $(g_0,\ldots,g_m)$ 对应到从 $x=g_1\cdots g_mg_0$ 出发、依次标为 $g_1,\ldots,g_m$ 的态射串。第一个面把起点改为 $g_1^{-1}xg_1$，中间面乘相邻标签，最后一个面去掉最后的标签并保持 $x$。插入单位对应退化，且可由起点和标签恢复 $g_0$，因此这在单纯集上给出同构。

每个共轭轨道对应一个连通分支。在 $x$ 的分支内，取对象 $x$ 的单对象子群胚，得到以中心化子 $C_G(x)=\{h\mid hx=xh\}$ 为自同构群的等价。特别地，$G=S_3$ 的代表可取恒等元、一个换位和一个三循环，中心化子分别是 $S_3,C_2,C_3$。故空间值因子化同调是 $BS_3\sqcup BC_2\sqcup BC_3$。改用集合值时，几何实现取普通余极限，按边识别顶点，只留下三个共轭类。

## 42.6 非阿贝尔 Poincare 对偶

**定义 42.14.** 对 $n\ge1$，$E_n$-空间 $A$ 称为 grouplike，若 $\pi_0(A)$ 在诱导的 $E_n$-乘法下为群。

**外部输入定理 42.15（非阿贝尔 Poincare 对偶）.** 若 $A$ 是 grouplike $E_n$-space，且 $M$ 是 framed $n$-manifold（允许非紧，但采用 compact support），则

$$
\int_MA\simeq \operatorname{Map}_c(M,B^nA),
$$

其中 $B^nA$ 为带基点的 $n$ 重 delooping，右侧按支撑紧集取同伦余极限，要求映射在该紧集外取基点。框架使一般切向结构下的截面空间写成这里的映射空间。见 [Ayala–Francis，Corollary 4.6](https://arxiv.org/pdf/1206.5522#page=27)。

**命题 42.16.** 当 $M=\mathbb R^n$ 时，非阿贝尔 Poincare 对偶与命题 42.6 相容。

**证明.** 命题 42.6 给出 $\int_{\mathbb R^n}A\simeq A$。按定义 42.14 取 $n\ge1$。闭球在紧支撑条件中共尾。要求映射在闭球外取基点，等价于从球盘把边界压到一点所得的球面作基点映射。扩大半径时，两个商球面之间的坍缩映射度数为一，所以相应的基点映射空间之间是等价。于是紧支撑映射空间为

$$
\Omega^nB^nA\simeq A,
$$

其中最后等价由 $A$ grouplike 且可 $n$ 重 delooping 得到。$\square$

## 42.7 因子化代数与局部常值性

**定义 42.17.** 流形 $M$ 上的预因子化代数为每个开集 $V$ 指定值 $F(V)$，并为有限个两两不交的开子集 $U_1,\ldots,U_k\subseteq V$ 给出相容于置换、单位和复合的结构映射

$$
F(U_1)\otimes\cdots\otimes F(U_k)\longrightarrow F(V).
$$

**定义 42.18.** 若上述数据的一元部分对 Weiss 覆盖满足余层下降，则称为因子化代数。非空开集的 Weiss 覆盖要求每个有限点集都包含于某一个覆盖元中，下降使用非空有限交及其一元包含形成的余极限。若每个圆盘间的包含诱导等价，则称局部常值。若不交并上的结构映射 $F(U_1)\otimes\cdots\otimes F(U_k)\to F(\bigsqcup_iU_i)$ 是等价，则称满足乘法性。

**外部输入定理 42.19.** 给 $\mathbb R^n$ 配标准框架，目标范畴满足定义 42.5 的可表现性和张量条件。采用有单位、满足乘法性的因子化代数模型时，$\mathbb R^n$ 上的局部常值因子化代数由 $E_n$-代数分类。比较把圆盘值送到代数对象，把多圆盘嵌入诱导的结构映射送到 $E_n$-运算。见 [Ginot，Theorem 9](https://arxiv.org/abs/1307.5213) 及 [Karlsson–Scheimbauer–Walde，Corollary 5.3.6](https://arxiv.org/abs/2403.19472)。

**命题 42.20.** 设 $M$ 是连通的带框架流形。对定理 42.19 所述比较给出的因子化代数，因子化同调识别为其在 $M$ 上的余全局截面。

**证明.** 带框架的 $M$ 上，$A$ 确定局部圆盘数据。比较定理用这些数据的同伦延拓计算余全局截面，这个延拓在 $M$ 上的点态余极限即定义 42.5。见 [Ginot，Theorem 8 及 Example 19](https://arxiv.org/abs/1307.5213)。$\square$

圆周计算中的两个作用会在[第四十八章](48_higher_morita_traces_and_en_koszul_duality.md)重现，那里把这次粘合写成 Morita trace。Weiss 下降的指标图及不交乘法在《Operad Theory：从代数运算到 infinity-operad》中有进一步说明。[第二十章因子化代数与几何应用](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/operad-theory/20_factorization_algebras_fukaya_categories_and_geometry.md)

## 练习

[查看本章题解](SOLUTIONS.md#第四十二章)

<div data-mb-exercise="ct-42-1">

**练习 42.1.** 定义 $\operatorname{Disk}_n$。

</div>

<div data-mb-exercise="ct-42-2">

**练习 42.2.** 定义 $E_n$-代数为对称幺半函子。

</div>

<div data-mb-exercise="ct-42-3">

**练习 42.3.** 证明 $E_n$-代数在有限不交并圆盘上的值由 $A(\mathbb R^n)$ 决定。

</div>

<div data-mb-exercise="ct-42-4">

**练习 42.4.** 写出因子化同调的左 Kan 延拓定义。

</div>

<div data-mb-exercise="ct-42-5">

**练习 42.5.** 证明 $\int_{\mathbb R^n}A\simeq A(\mathbb R^n)$。

</div>

<div data-mb-exercise="ct-42-6">

**练习 42.6.** 证明 $\int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA$。

</div>

<div data-mb-exercise="ct-42-7">

**练习 42.7.** 陈述因子化同调 excision。

</div>

<div data-mb-exercise="ct-42-8">

**练习 42.8.** 说明 excision 如何递归计算流形上的因子化同调。

</div>

<div data-mb-exercise="ct-42-9">

**练习 42.9.** 陈述 $\int_{S^1}A$ 与 Hochschild homology 的关系。依例 42.A 计算离散群 $C_2$ 的空间值与集合值因子化同调。

</div>

<div data-mb-exercise="ct-42-10">

**练习 42.10.** 说明 $HH(A)$ 的圆作用来源。

</div>

<div data-mb-exercise="ct-42-11">

**练习 42.11.** 定义 grouplike $E_n$-空间。

</div>

<div data-mb-exercise="ct-42-12">

**练习 42.12.** 陈述非阿贝尔 Poincare 对偶。

</div>

<div data-mb-exercise="ct-42-13">

**练习 42.13.** 验证非阿贝尔 Poincare 对偶在 $\mathbb R^n$ 上与局部计算相容。

</div>

<div data-mb-exercise="ct-42-14">

**练习 42.14.** 分别说明因子化代数的不交乘法、Weiss 下降和乘法性。陈述 $\mathbb R^n$ 上局部常值因子化代数与 $E_n$-代数的比较所用的假设。

</div>
