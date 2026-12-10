# 第三十九章：Goodwillie calculus、excisive functors 与函子导数

Goodwillie 塔用 $n$-excisive 函子近似同伦函子。先用方块和立方体定义近似的次数，再问其相邻层如何由导数决定、塔的极限何时恢复原函子。末尾的例子用 $\pi_0$ 构造一个每层近似都为零的塔。第一次遇到 excisive 条件时，可以先追踪一个输入的同伦推出方块，核对其像是否为同伦拉回。

## 39.1 Excisive functors

**定义 39.1.** 设 $C,D$ 为有有限极限和余极限的 pointed $\infty$-范畴。函子 $F:C\to D$ 称为 reduced，若 $F(0)\simeq0$。

**定义 39.2.** 函子 $F:C\to D$ 称为 $1$-excisive，若它把 homotopy pushout squares 送到 homotopy pullback squares。约化的 $1$-excisive 函子也称为线性函子。若 $D$ 稳定，则 $D$ 中的拉回方块同时是推出方块。

**命题 39.3.** 若 $D$ 稳定，保持推出的函子 $F:C\to D$ 是 $1$-excisive。特别地，稳定范畴之间的正合函子满足此条件。

**证明.** $C$ 中的推出方块经 $F$ 后仍为推出，而 $D$ 中的推出方块也是拉回。$\square$

**定义 39.4.** 对 $n\ge0$，函子 $F:C\to D$ 称为 $n$-excisive，若它把强余笛卡尔的 $(n+1)$ 维立方体送到笛卡尔立方体。强余笛卡尔要求每个二维面都是推出。笛卡尔要求初始顶点到其余顶点组成的图形的极限是等价。

**例子 39.5.** 当 $n=0$ 时，强余笛卡尔条件对单条态射自动成立。因此 $0$-excisive 函子把每条态射送为等价，在有终对象的定义域上它自然等价于常值函子。悬挂谱函子 $\Sigma^\infty:\mathcal S_*\to\mathbf{Sp}$ 保持推出，所以是约化 $1$-excisive 函子。

## 39.2 Taylor 近似与 Goodwillie tower

**外部输入定理 39.6.** 设 $C$ 有有限余极限和终对象，$D$ 有有限极限和序列余极限，且其序列余极限与有限极限可交换。例如 $D$ 可取 $\mathcal S_*$ 或 $\mathbf{Sp}$。则每个 $F:C\to D$ 有普适的 $n$-excisive 近似

$$
F\to P_nF,
$$

即对任意 $n$-excisive 函子 $G$，预合成诱导映射空间的等价 $\operatorname{Map}(P_nF,G)\simeq\operatorname{Map}(F,G)$。近似函子 $P_n$ 本身保持有限极限。[Lurie，HA，定理 6.1.1.10](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=1016)

对带基点空间上的函子，构造可写作 $T_nF(X)=\lim_{\varnothing\ne U\subseteq\{1,\ldots,n+1\}}F(X*U)$，其中 $X*U$ 是把 $U$ 中每个指标对应的一份锥沿 $X$ 粘起来。$P_nF$ 是 $F\to T_nF\to T_n^2F\to\cdots$ 的余极限。[Goodwillie，*Calculus III*，§1](https://arxiv.org/abs/math/0310481)

**定义 39.7.** Goodwillie tower 是自然塔

$$
\cdots\to P_nF\to P_{n-1}F\to\cdots\to P_1F\to P_0F.
$$

其中 $P_0F$ 是值为 $F(*)$ 的常值函子，$*$ 是定义域的终对象。当目标范畴有零对象且 $n\ge1$ 时，第 $n$ 层定义为纤维

$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F).
$$

**外部输入定理 39.8（Goodwillie 层的齐次性）.** 在定理 39.6 的假设下，若目标 $D$ 有零对象，则每个 $n\ge1$ 的第 $n$ 层

$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F)
$$

是 $n$-homogeneous；特别地它是 $n$-excisive，并满足

$$
P_{n-1}(D_nF)\simeq0.
$$

两个近似 $P_nF$、$P_{n-1}F$ 都是 $n$-excisive，取纤维保持该性质。由定理 39.6，$P_{n-1}$ 保持纤维，而普适性给出 $P_{n-1}P_nF\simeq P_{n-1}F\simeq P_{n-1}P_{n-1}F$，所以 $P_{n-1}(D_nF)\simeq0$。[Goodwillie，*Calculus III*，命题 1.17](https://arxiv.org/abs/math/0310481)

**定义 39.9.** 设 $n\ge1$。函子 $H$ 称为 $n$-homogeneous，若它 $n$-excisive 且 $P_{n-1}H\simeq0$。

## 39.3 Cross-effects

**定义 39.10.** 对 reduced 函子 $F:C\to D$，二重 cross-effect 定义为

$$
\operatorname{cr}_2F(X,Y)=\operatorname{fib}\bigl(F(X\vee Y)\to F(X)\times F(Y)\bigr).
$$

更一般的 $\operatorname{cr}_nF(X_1,\dots,X_n)$ 是由 $F$ 在所有子集指标的楔和上的值形成的全纤维。立方图沿删去指标的方向使用楔和投影。

**命题 39.11.** 若 $F$ 是 $1$-excisive reduced，则 $\operatorname{cr}_2F\simeq0$。

**证明.** 两个投影与到零对象的映射给出推出方块

$$
\begin{array}{ccc}
X\vee Y &\longrightarrow & X\\
\downarrow &&\downarrow\\
Y &\longrightarrow & 0.
\end{array}
$$

确实，向任意 $Z$ 映射时，两条投影分别在 $\operatorname{Map}(X,Z)\times\operatorname{Map}(Y,Z)$ 中指定第二个和第一个分量为零，所得两个子图形的同伦拉回是一个点，即 $\operatorname{Map}(0,Z)$。因此 $1$-excisiveness 将上式送到拉回方块，给出

$$
F(X\vee Y)\simeq F(X)\times_{F(0)}F(Y).
$$

因 $F$ reduced，$F(0)=0$，所以 $F(X\vee Y)\simeq F(X)\times F(Y)$，纤维为零。$\square$

**命题 39.12.** Cross-effects 随变量的置换给出自然重排等价，特别地对角值 $\operatorname{cr}_nF(X,\dots,X)$ 带有自然 $\Sigma_n$-作用。

**证明.** $\operatorname{cr}_nF$ 由所有子集 $S\subseteq\{1,\dots,n\}$ 的楔和 $\bigvee_{i\in S}X_i$ 组成的立方图的全纤维定义。置换 $\{1,\dots,n\}$ 会置换该立方图，因全纤维对图形同构自然，得到 $\Sigma_n$-作用。$\square$

## 39.4 导数与 homogeneous functors

**外部输入定理 39.13.** 设 $n\ge1$，且 $F:\mathcal S_*\to\mathbf{Sp}$ 约化并保持滤过余极限（finitary）。其第 $n$ 齐次层由带 $\Sigma_n$ 作用的谱 $\partial_nF$ 给出

$$
D_nF(X)\simeq \bigl(\partial_nF\wedge (\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
$$

谱 $\partial_nF$ 称为 $F$ 的第 $n$ 个 Goodwillie 导数，群同时作用在系数谱和 $n$ 个 smash 因子上。若目标改为 $\mathcal S_*$，同样假设下在右端再取 $\Omega^\infty$。这个式子分类的是齐次层 $D_nF$，整个 $P_nF$ 还取决于各层之间的连接数据。[Goodwillie，*Calculus III*，定理 2.1、3.5 与 §5](https://arxiv.org/abs/math/0310481)

**例子 39.14.** 对 $\operatorname{id}_{\mathcal S_*}$，一阶导数是球谱，故 $D_1\operatorname{id}_{\mathcal S_*}(X)\simeq\Omega^\infty\Sigma^\infty X$。这些导数共同组成用于链式法则的 operad。[Arone–Ching，*Operads and Chain Rules for the Calculus of Functors*，§§14–15](https://arxiv.org/abs/0902.0399)

**命题 39.15.** 若 $F:\mathcal S_*\to\mathbf{Sp}$ 是保持滤过余极限的 $1$-homogeneous 函子，则存在谱 $E$ 使

$$
F(X)\simeq E\wedge \Sigma^\infty X.
$$

**证明.** 这是定理 39.13 在 $n=1$ 的特例。此时 $\Sigma_1$ 平凡，公式变为

$$
D_1F(X)\simeq \partial_1F\wedge\Sigma^\infty X.
$$

因 $F$ 已 $1$-homogeneous，$F\simeq D_1F$。令 $E=\partial_1F$，并把 pointed space 先稳定化为 $\Sigma^\infty X$，得到结论。$\square$

## 39.5 Chain rule 与 operad 结构

**外部输入定理 39.16（Goodwillie chain rule）.** 设 $\mathcal B,\mathcal C,\mathcal D$ 各为 $\mathcal S_*$ 或 $\mathbf{Sp}$，且 $G:\mathcal B\to\mathcal C$、$F:\mathcal C\to\mathcal D$ 都约化，外层函子 $F$ 保持滤过余极限。链式法则写为导出的相对 bar 构造

$$
\partial_*(F\circ G)
\simeq
B\bigl(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G\bigr),
$$

其中 $\partial_*\operatorname{id}_{\mathcal C}$ 是 operad，$\partial_*F$ 与 $\partial_*G$ 分别带相应右、左模结构。在中间范畴 $\mathcal C=\mathbf{Sp}$ 的情形，恒等函子的导数 operad 是 composition product 的单位，因此公式简化为

$$
\partial_*(F\circ G)\simeq\partial_*F\circ\partial_*G.
$$

**注 39.17.** 当 $\mathcal C=\mathcal S_*$ 时，中间的 operad 就是例子 39.14 中的导数。相对 bar 用 $\partial_*F$ 的右模作用和 $\partial_*G$ 的左模作用共同形成复合。[Arone–Ching，*Operads and Chain Rules for the Calculus of Functors*，§21](https://arxiv.org/abs/0902.0399)

## 39.6 收敛性

**定义 39.18.** 若自然映射

$$
F(X)\to\lim_nP_nF(X)
$$

为等价，则称 Goodwillie tower 在 $X$ 处收敛。

**外部输入定理 39.19.** 设 $F$ 从 $\mathcal S_*$ 到 $\mathcal S_*$ 或 $\mathbf{Sp}$，在 Goodwillie 的定量意义下为 $\rho$-analytic。若 $X$ 是 $\rho$-连通的带基点空间，即 $X\to *$ 为 $(\rho+1)$-连通映射，则比较映射 $F(X)\to P_nF(X)$ 的连通度随 $n\to\infty$ 趋于无穷，因而

$$
F(X)\simeq\lim_nP_nF(X).
$$

特别地，带基点空间上的恒等函子是 $1$-解析的，故在单连通空间上收敛。这条定理使用解析性给出的逐阶连通度估计。[Goodwillie，*Calculus II*，§4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/goodwillie-calc2.pdf) [Goodwillie，*Calculus III*，命题 1.5](https://arxiv.org/abs/math/0310481)

**命题 39.20.** 若 $F\simeq P_NF$ 为 $N$-excisive，则其 Goodwillie tower 从 $N$ 层起稳定，且对所有 $X$ 收敛。

**证明.** 若 $F$ 已 $N$-excisive，则对 $n\ge N$，$P_nF\simeq F$，因为 $F$ 本身满足 $n$-excisive 条件并由 universal property 接收 $F\to P_nF$ 的逆等价。因此塔从第 $N$ 层起常值为 $F$，其极限为 $F$。$\square$

## 39.7 塔取不到的信息

取 $F(X)=\Sigma^\infty(\pi_0X)$，将 $\pi_0X$ 视为带基点的离散空间。这个函子约化，也保持滤过余极限，因为空间的滤过余极限与 $\pi_0$ 相容，且离散空间的滤过余极限仍然离散。对每个非空 $U$，$X*U$ 是沿非空空间 $X$ 粘合的锥，因此连通。故 $F(X*U)\simeq0$，进而 $T_nF\simeq0$，由定理 39.6 后的构造知所有 $P_nF\simeq0$。但 $F(S^0)\simeq\mathbb S$，所以塔在 $S^0$ 处不收敛到 $F(S^0)$。

## 练习

[查看本章题解](SOLUTIONS.md#第三十九章)

<div data-mb-exercise="ct-39-1">

**练习 39.1.** 定义 reduced functor。

</div>

<div data-mb-exercise="ct-39-2">

**练习 39.2.** 定义 $1$-excisive functor。

</div>

<div data-mb-exercise="ct-39-3">

**练习 39.3.** 若 $D$ 稳定，证明每个保持推出的函子 $F:C\to D$ 都是 $1$-excisive。

</div>

<div data-mb-exercise="ct-39-4">

**练习 39.4.** 定义 $n$-excisive functor。

</div>

<div data-mb-exercise="ct-39-5">

**练习 39.5.** 陈述 $P_nF$ 的泛性质。

</div>

<div data-mb-exercise="ct-39-6">

**练习 39.6.** 定义 Goodwillie tower 和 $D_nF$。

</div>

<div data-mb-exercise="ct-39-7">

**练习 39.7.** 定义 $n$-homogeneous functor。

</div>

<div data-mb-exercise="ct-39-8">

**练习 39.8.** 写出 $\operatorname{cr}_2F$ 的定义。

</div>

<div data-mb-exercise="ct-39-9">

**练习 39.9.** 证明 reduced $1$-excisive 函子的二重 cross-effect 为零。

</div>

<div data-mb-exercise="ct-39-10">

**练习 39.10.** 说明 cross-effects 的 $\Sigma_n$-作用来源。

</div>

<div data-mb-exercise="ct-39-11">

**练习 39.11.** 对约化并保持滤过余极限的函子，分别在目标为谱和带基点空间时写出第 $n$ 齐次层的导数公式。

</div>

<div data-mb-exercise="ct-39-12">

**练习 39.12.** 陈述 Goodwillie chain rule。

</div>

<div data-mb-exercise="ct-39-13">

**练习 39.13.** 定义 Goodwillie tower 在对象处收敛。

</div>
