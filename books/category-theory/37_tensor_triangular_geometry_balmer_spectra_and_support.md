# 第三十七章：Tensor triangular geometry、Balmer spectrum 与支撑理论

第二十六章反演 $m$ 时，$\mathbb Z/m$ 在完美复形范畴中被送为零。本章给这个现象一个几何解释。对象的 Balmer 支撑记录它在哪些素点非零，扩张标量诱导谱之间反向的映射，反演 $m$ 恰好保留支撑之外的素点。在整数环的例子里，可逐个检查在哪些素理想处局部化后余纤维仍为非零，再与反演整数所得的开集比较。

## 37.1 Tensor triangulated categories

**定义 37.1.** 一个 tensor triangulated category，简称 tt-category，是一个本质小的幂等完备三角范畴 $T$，配有精确的对称幺半结构

$$
\otimes:T\times T\to T,\qquad \mathbb 1\in T,
$$

且 $\otimes$ 对每个变量都保持 distinguished triangles。

本章的 tt-函子指正合、强对称幺半函子，特别地保单位与张量积。若从小幂等完备的稳定对称幺半 $\infty$-范畴 $C$ 出发，则要求张量在每个变量中保持有限余极限，再取 $T=hC$。此时也简记 $\operatorname{Spc}(C)=\operatorname{Spc}(hC)$。

**定义 37.2.** $T$ 的 thick tensor ideal 是 full triangulated subcategory $I\subseteq T$，满足：

1. $I$ 对 direct summands 封闭；
2. 若 $x\in I$ 且 $t\in T$，则 $x\otimes t\in I$。

**命题 37.3.** 任意对象族 $S\subseteq T$ 生成最小 thick tensor ideal，记作 $\langle S\rangle_\otimes$。

**证明.** 取所有包含 $S$ 的 thick tensor ideals 的交。交仍对平移、锥、有限直和、直和项和与任意对象张量封闭，因此是 thick tensor ideal。按交的定义，它包含于任意一个包含 $S$ 的 thick tensor ideal，所以是最小者。$\square$

## 37.2 Prime ideals 与 Balmer spectrum

**定义 37.4.** Proper thick tensor ideal $\mathfrak p\subsetneq T$ 称为 prime，若

$$
x\otimes y\in\mathfrak p
$$

蕴含 $x\in\mathfrak p$ 或 $y\in\mathfrak p$。

**定义 37.5.** Balmer spectrum 定义为 prime thick tensor ideals 的集合

$$
\operatorname{Spc}(T)=\{\mathfrak p\subset T\mid \mathfrak p\text{ prime}\}.
$$

对 $x\in T$，定义其支撑

$$
\operatorname{supp}(x)=\{\mathfrak p\in\operatorname{Spc}(T)\mid x\notin\mathfrak p\}.
$$

Balmer 拓扑的闭集是这些支撑的任意交。等价地，$U(x)=\{\mathfrak p\mid x\in\mathfrak p\}$ 构成一组拟紧开基。[Balmer，定义 2.1 与推论 2.7](https://arxiv.org/abs/math/0409360)

**命题 37.6.** 对 $x,y\in T$，有

$$
\operatorname{supp}(0)=\varnothing,\qquad
\operatorname{supp}(\mathbb 1)=\operatorname{Spc}(T),
$$

$$
\operatorname{supp}(x\oplus y)=\operatorname{supp}(x)\cup\operatorname{supp}(y),
$$

且

$$
\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
$$

**证明.** $0$ 属于所有 thick tensor ideals，故支撑为空。若 $\mathbb 1\in\mathfrak p$，则对任意 $t$ 有 $t\simeq\mathbb 1\otimes t\in\mathfrak p$，从而 $\mathfrak p=T$，与 proper 矛盾，因此 $\mathbb 1$ 不在任何 prime 中。对直和，thick 子范畴对直和与直和项封闭，所以 $x\oplus y\in\mathfrak p$ 当且仅当 $x,y\in\mathfrak p$，取补得到并。对张量，prime 条件给出 $x\otimes y\in\mathfrak p$ 当且仅当 $x\in\mathfrak p$ 或 $y\in\mathfrak p$；取补得到交。$\square$

## 37.3 Thomason subsets 与分类定理

**定义 37.7.** 拓扑空间 $X$ 的 Thomason subset 是形如

$$
\bigcup_{\lambda\in\Lambda}Z_\lambda
$$

的子集，其中每个 $Z_\lambda$ 为闭集且 $X\setminus Z_\lambda$ quasi-compact open。若 $X$ Noetherian，这恰好是 specialization-closed subsets；对一般 spectral space，不能删去 quasi-compact-complement 条件。

**外部输入定理 37.8（Balmer 分类定理）.** 对 tt-category $T$，radical thick tensor ideals（定义 37.9）与 $\operatorname{Spc}(T)$ 的 Thomason subsets 之间有互逆的包含保持对应

$$
I\longmapsto\bigcup_{x\in I}\operatorname{supp}(x),\qquad
Y\longmapsto\{x\in T\mid\operatorname{supp}(x)\subseteq Y\}.
$$

见 [Balmer，*The Spectrum of Prime Ideals in Tensor Triangulated Categories*，Theorem 4.10](https://math.ucla.edu/~balmer/Pubfile/Spectrum.pdf)。

**定义 37.9.** Thick tensor ideal $I$ 的 radical 定义为

$$
\sqrt I=\{x\in T\mid x^{\otimes n}\in I\text{ for some }n\ge1\}.
$$

若 $T$ 中每个对象都可对偶，则每个厚张量理想都是 radical。因为由评价和余评价的三角恒等式，$x$ 是 $x^{\otimes n}\otimes(x^\vee)^{\otimes(n-1)}$ 的 retract。故在这一情形，分类定理适用于全部厚张量理想，特别地空支撑检测零对象。[Balmer，备注 4.3 与定理 4.10](https://arxiv.org/abs/math/0409360)

**命题 37.10.** 若 $I$ 为 radical thick tensor ideal，则

$$
x\in I\quad\Longleftrightarrow\quad
\operatorname{supp}(x)\subseteq\bigcup_{y\in I}\operatorname{supp}(y).
$$

**证明.** 正向来自并集的定义。反向由定理 37.8 中 $I$ 对应的 Thomason 子集的逆像公式给出。$\square$

## 37.4 例子：交换环与 perfect complexes

**外部输入定理 37.11.** 若 $R$ 是交换环，则

$$
\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
$$

在该同胚下，perfect complex $P$ 的 Balmer support 对应于

$$
\{\mathfrak p\in\operatorname{Spec}R\mid P_{\mathfrak p}\not\simeq0\}.
$$

具体地，环的素理想 $\mathfrak p$ 对应厚张量理想 $\{P\mid P_{\mathfrak p}\simeq0\}$。[Balmer，推论 5.6；Thomason 的完美复形分类](https://arxiv.org/abs/math/0409360)

**命题 37.12.** 对任意交换环 $R$ 与 perfect $R$-complex $P$，有

$$
P\simeq0\quad\Longleftrightarrow\quad\operatorname{supp}(P)=\varnothing.
$$

**证明.** 若 $P\simeq0$，各局部化 $P_{\mathfrak p}$ 均为零。反过来，若 $P_{\mathfrak p}\simeq0$ 对所有素理想成立，由局部化正合，每个 $H^i(P)$ 在所有素理想处局部化为零。若某个 $H^i(P)$ 含非零元，取包含该元的零化理想的素理想，则该元在相应局部化中仍非零。故所有 $H^i(P)$ 为零，从而 $P\simeq0$。$\square$

## 37.5 例子：有限谱与 chromatic primes

**外部输入定理 37.13.** 在有限 $p$-局部谱的范畴中，素厚张量理想为 $\mathcal C_{p,n}=\{F\mid K(n-1)_*F=0\}$（$1\le n<\infty$）及 $\mathcal C_{p,\infty}=\{0\}$。这里 $K(0)=H\mathbb Q$，$\mathcal C_{p,n}$ 由 chromatic type 至少为 $n$ 的谱组成。理想随 $n$ 增大而递减，而 $\mathfrak p$ 的点闭包由所有 $\mathfrak q\subseteq\mathfrak p$ 组成。[Balmer–Sanders，§§1–2](https://arxiv.org/abs/1508.03969)

**命题 37.14.** 设 $0\le n<\infty$。若有限 $p$-局部谱 $F$ 的 type 至少为 $n$，则它属于任一恰为 type $n$ 的有限 $p$-局部谱所生成的厚张量理想。

**证明.** 这是厚子范畴定理的直接应用。有限 $p$-local spectra 的 thick subcategories 按 type 线性排列；type 至少为 $n$ 的对象正构成相应厚子范畴。该子范畴对 smash product 封闭，因此是 thick tensor ideal。$\square$

## 37.6 Tensor triangular geometry 与局部化

**命题 37.15.** 若 $I\subseteq T$ 是 thick tensor ideal，则 Verdier quotient $T/I$ 典范继承张量结构。其幂等完备化 $\operatorname{Kar}(T/I)$ 是 tt-category，且复合 $T\to T/I\to\operatorname{Kar}(T/I)$ 是 tt-functor。

**证明.** 因 $I$ 是 tensor ideal，若 $x\to x'$ 的锥在 $I$ 中，则对任意 $y$，$x\otimes y\to x'\otimes y$ 的锥也在 $I$ 中。故张量由 Verdier 商的泛性质下降到 $T/I$，对称幺半相干也由 $T$ 中的相干下降得到。张量再按 $(x,e)\otimes(y,f)=(x\otimes y,e\otimes f)$ 延伸到幂等完备化。这里采用三角范畴幂等完备化的三角结构，使原商的精确张量延伸为精确张量。$\square$

**注 37.16.** 记 $q:T\to\operatorname{Kar}(T/I)$ 为这条商函子。其谱映射把 $\operatorname{Spc}(\operatorname{Kar}(T/I))$ 同胚到由 $\mathfrak p\supseteq I$ 组成的子空间。这个子空间是 $\bigcup_{x\in I}\operatorname{supp}(x)$ 的补；若 $I$ 由单个对象 $x$ 生成，它就是基本开集 $U(x)$。[Balmer，命题 3.11 与 3.13](https://arxiv.org/abs/math/0409360)

## 37.7 支撑的形式性质与函子性

**命题 37.17.** 对 $T$ 中任意 distinguished triangle

$$
x\to y\to z\to \Sigma x
$$

有

$$
\operatorname{supp}(\Sigma x)=\operatorname{supp}(x),
\qquad
\operatorname{supp}(y)\subseteq\operatorname{supp}(x)\cup\operatorname{supp}(z).
$$

**证明.** Thick 子范畴对平移封闭，所以 $x\in\mathfrak p$ 当且仅当 $\Sigma x\in\mathfrak p$，第一式成立。若 $\mathfrak p$ 不属于 $\operatorname{supp}(x)\cup\operatorname{supp}(z)$，则 $x,z\in\mathfrak p$。由于 $\mathfrak p$ 是 triangulated subcategory，三角中两项属于 $\mathfrak p$ 蕴含第三项 $y$ 也属于 $\mathfrak p$。故 $\mathfrak p\notin\operatorname{supp}(y)$，得到包含关系。$\square$

**命题 37.18.** 对任意 $n\ge1$，

$$
\operatorname{supp}(x^{\otimes n})=\operatorname{supp}(x).
$$

因此 Balmer 支撑只看对象的 tensor-nilpotence radical。

**证明.** 由命题 37.6，

$$
\operatorname{supp}(x^{\otimes n})
=\underbrace{\operatorname{supp}(x)\cap\cdots\cap\operatorname{supp}(x)}_{n\text{ 次}}
=\operatorname{supp}(x).
$$

这说明把对象替换为正张量幂不改变其支撑。$\square$

**命题 37.19（谱的函子性）.** 若 $F:T\to T'$ 正合且强对称幺半，则对任意 prime $\mathfrak q\in\operatorname{Spc}(T')$，原像

$$
F^{-1}(\mathfrak q)=\{x\in T\mid F(x)\in\mathfrak q\}
$$

是 $T$ 的 prime thick tensor ideal。因而 $F$ 诱导连续映射

$$
\operatorname{Spc}(T')\to\operatorname{Spc}(T).
$$

**证明.** 因 $F$ 保三角、直和项和张量，$F^{-1}(\mathfrak q)$ 是 thick tensor ideal。它 proper，因为 $F(\mathbb 1_T)\simeq\mathbb 1_{T'}$，而 prime ideal $\mathfrak q$ 不含单位。若 $x\otimes y\in F^{-1}(\mathfrak q)$，则

$$
F(x)\otimes F(y)\simeq F(x\otimes y)\in\mathfrak q.
$$

由 $\mathfrak q$ prime，$F(x)\in\mathfrak q$ 或 $F(y)\in\mathfrak q$，即 $x\in F^{-1}(\mathfrak q)$ 或 $y\in F^{-1}(\mathfrak q)$。连续性由

$$
\operatorname{Spc}(F)^{-1}(\operatorname{supp}(x))=\operatorname{supp}(F(x))
$$

得到，因为支撑的补集构成拓扑的一组开基。$\square$ [Balmer，命题 3.6](https://arxiv.org/abs/math/0409360)

这里保单位用于保证原像为真理想。取 $T=T'=\operatorname{Perf}(k)$，其中 $k$ 是域。零函子正合，且有 $F(x\otimes y)\simeq F(x)\otimes F(y)$，但把单位也送为零。零理想是 $T'$ 的素理想，因为域上的两个非零完美复形的张量仍非零。它的原像却是整个 $T$。

## 37.8 反演整数与开子空间

给定整数 $m\ge2$，$\operatorname{Perf}(\mathbb Z)$ 中 $\mathbb Z/m$ 的支撑为 $V(m)=\{(p)\mid p\text{ 是素数且 }p\mid m\}$，因为局部化后它为零恰当且仅当 $m$ 可逆。$\operatorname{Perf}(\mathbb Z)$ 由单位 $\mathbb Z$ 作有限稳定运算和取 retract 得到，故 $\mathbb Z/m$ 生成的厚子范畴已对与完美复形张量封闭。于是定理 26.20 的局部化是对此厚张量理想取商再幂等完备化。注 37.16 给出谱映射的像 $U(\mathbb Z/m)=D(m)$，它包含泛点 $(0)$ 和所有 $p\nmid m$ 的素点。这就是环的局部化 $\mathbb Z\to\mathbb Z[1/m]$ 所诱导的开嵌入。

## 练习

[查看本章题解](SOLUTIONS.md#第三十七章)

<div data-mb-exercise="ct-37-1">

**练习 37.1.** 定义 tt-category。

</div>

<div data-mb-exercise="ct-37-2">

**练习 37.2.** 定义 thick tensor ideal。

</div>

<div data-mb-exercise="ct-37-3">

**练习 37.3.** 证明对象族生成最小 thick tensor ideal。

</div>

<div data-mb-exercise="ct-37-4">

**练习 37.4.** 定义 prime thick tensor ideal。

</div>

<div data-mb-exercise="ct-37-5">

**练习 37.5.** 定义 Balmer spectrum 和对象支撑。

</div>

<div data-mb-exercise="ct-37-6">

**练习 37.6.** 证明 $\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y)$。

</div>

<div data-mb-exercise="ct-37-7">

**练习 37.7.** 定义 Thomason subset。

</div>

<div data-mb-exercise="ct-37-8">

**练习 37.8.** 陈述 Balmer 分类定理。

</div>

<div data-mb-exercise="ct-37-9">

**练习 37.9.** 说明 $\operatorname{Spc}(\operatorname{Perf}(R))$ 与 $\operatorname{Spec}R$ 的关系。

</div>

<div data-mb-exercise="ct-37-10">

**练习 37.10.** 证明 noetherian 情形中 perfect complex 支撑为空则对象为零。

</div>

<div data-mb-exercise="ct-37-11">

**练习 37.11.** 说明有限谱的 tt-geometry 与 chromatic type 的关系。

</div>

<div data-mb-exercise="ct-37-12">

**练习 37.12.** 解释 thick tensor ideal 为什么允许张量结构下降到 Verdier quotient。

</div>

<div data-mb-exercise="ct-37-13">

**练习 37.13.** 证明三角 $x\to y\to z\to\Sigma x$ 给出 $\operatorname{supp}(y)\subseteq\operatorname{supp}(x)\cup\operatorname{supp}(z)$。

</div>

<div data-mb-exercise="ct-37-14">

**练习 37.14.** 证明 $\operatorname{supp}(x^{\otimes n})=\operatorname{supp}(x)$。

</div>

<div data-mb-exercise="ct-37-15">

**练习 37.15.** 证明 tt-函子 $F:T\to T'$ 诱导 $\operatorname{Spc}(T')\to\operatorname{Spc}(T)$。指出证明在哪一步用了保单位，以及第 37.7 节的零函子在哪一步失败。

</div>
