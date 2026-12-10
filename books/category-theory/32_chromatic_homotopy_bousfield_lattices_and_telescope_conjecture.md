# 第三十二章：Chromatic homotopy、Bousfield lattice 与 telescope conjecture

一个稳定局部化在所有有限谱上的零检测，能否决定它在任意谱上的零检测？沿用[第二十六章的稳定商与紧生成](26_compact_generation_brown_representability_and_bousfield_localization.md)，本章用色层局部化回答这一问题。固定素数 $p$，先用同调理论的零对象确定局部化，再用 Moore 谱检验两个高度，最后比较由有限谱生成的局部化与 Johnson–Wilson 局部化。

## 32.1 由零对象比较同调理论

**定义 32.1.** 对谱 $E$，其 Bousfield class 定义为

$$
\langle E\rangle=\{X\in\mathbf{Sp}\mid E\wedge X\simeq0\}.
$$

若 $\langle E\rangle=\langle F\rangle$，则称 $E$ 与 $F$ Bousfield equivalent。

**定义 32.2.** Bousfield classes 上定义偏序

$$
\langle E\rangle\le \langle F\rangle
$$

若 $F$-acyclic 的谱必为 $E$-acyclic，即

$$
F\wedge X\simeq0\Rightarrow E\wedge X\simeq0.
$$

这个偏序按零对象类的反向包含排列。把两种同调理论合在一起检测时，零对象类取交。

**命题 32.3.** 若存在谱 $G$ 使 $E\simeq F\wedge G$，则 $\langle E\rangle\le\langle F\rangle$。

**证明.** 若 $F\wedge X\simeq0$，则

$$
E\wedge X\simeq F\wedge G\wedge X\simeq G\wedge F\wedge X\simeq0.
$$

故每个 $F$-acyclic 都是 $E$-acyclic，得到 $\langle E\rangle\le\langle F\rangle$。$\square$

**命题 32.4.** 对任意小族 $\{E_i\}$，楔和的 Bousfield class

$$
\left\langle\bigvee_iE_i\right\rangle
$$

是这些 $\langle E_i\rangle$ 的 join。

**证明.** 对任意 $X$，

$$
\left(\bigvee_iE_i\right)\wedge X\simeq\bigvee_i(E_i\wedge X).
$$

每个 $E_i\wedge X$ 都是右端的收缩子，因为可以用零态射把其他项投影掉。因此右端为零当且仅当所有 $E_i\wedge X$ 为零。于是 $\bigvee_iE_i$-acyclics 是所有 $E_i$-acyclics 的交。按定义 32.2，这给出最小的共同上界。$\square$

## 32.2 有限谱的高度与 Moore 谱

**外部输入定理 32.5.** 固定素数 $p$。零高度 Morava 理论为有理同调理论

$$
K(0)=H\mathbb Q,\qquad K(0)_*=\mathbb Q.
$$

对 $n\ge1$，存在 Morava $K$-theories $K(n)$，其系数环为

$$
K(n)_*\cong\mathbb F_p[v_n^{\pm1}],\qquad |v_n|=2(p^n-1),
$$

并且 $K(n)$ 是 graded field spectrum：$K(n)_*X$ 是 $K(n)_*$-向量空间。

**定义 32.6.** 谱 $X$ 的 chromatic support 定义为

$$
\operatorname{supp}_{chr}(X)=\{n\ge0\mid K(n)\wedge X\not\simeq0\}.
$$

有限非零 $p$-局部谱的 type 是这个集合的最小元。按惯例，零谱的 type 为 $\infty$。

**外部输入定理 32.7（厚子范畴定理）.** 在有限 $p$-局部谱的稳定同伦范畴中，每个非零厚子范畴恰由某个条件 $\mathrm{type}(F)\ge n$ 给出，其中 $n\ge0$。也就是说，该厚子范畴由满足下式的有限谱 $F$ 组成

$$
K(i)_*F=0\qquad(0\le i<n).
$$

零厚子范畴对应 $n=\infty$。这些厚子范畴随 $n$ 增大而递减。

**命题 32.8.** 若有限 $p$-local 谱 $F$ 的 type 为 $n$，则 $K(m)\wedge F\simeq0$ 对 $m<n$，且 $K(n)\wedge F\not\simeq0$。

**证明.** $K(m)_*F$ 是 $K(m)\wedge F$ 的同伦群。谱的同伦群检测零对象，结论由 type 的定义得到。$\square$

取 $M(p)$ 为 $p$-局部球谱上的乘 $p$ 态射的余纤维，即 Moore 谱。与 $K(n)$ 取 smash product 保持余纤维，因而

$$
K(n)\wedge M(p)\simeq\operatorname{cofib}\bigl(K(n)\xrightarrow{p}K(n)\bigr).
$$

当 $n=0$ 时，乘 $p$ 在 $\mathbb Q$ 上可逆，余纤维为零。当 $n\ge1$ 时，乘 $p$ 在 $\pi_0K(n)\cong\mathbb F_p$ 上是零。余纤维长正合序列于是给出 $\mathbb F_p\hookrightarrow\pi_0(K(n)\wedge M(p))$。所以 $M(p)$ 的色层支撑是 $\{1,2,\ldots\}$，type 为 $1$。

## 32.3 两种由高度规定的局部化

**定义 32.9.** 设 $F$ 是 type $n$ 有限谱。一个 $v_n$-self map 是映射

$$
v:\Sigma^dF\to F
$$

使得 $K(n)_*(v)$ 为同构，且对每个 $m\ne n$，$K(m)_*(v)$ 为幂零自同态。其 telescope 定义为

$$
T(F,v)=\operatorname{colim}(F\xrightarrow{\Sigma^{-d}v}\Sigma^{-d}F\to\Sigma^{-2d}F\to\cdots).
$$

**外部输入定理 32.10（周期性定理）.** 对任意 type $n$ 有限 $p$-local 谱，存在 $v_n$-self map，且不同选择的 telescope 在 Bousfield class 上只依赖 $n$。记该类为 $\langle T(n)\rangle$。

**定义 32.11.** 令

$$
L_n=L_{E(n)}
$$

为 Johnson--Wilson $E(n)$-局部化。令 $L_n^f$ 为把 type 至少为 $n+1$ 的有限谱所生成的局部化子范畴送为零的有限局部化。标准的 Bousfield 类计算给出

$$
L_n^f\simeq L_{T(0)\vee\cdots\vee T(n)},\qquad
L_n\simeq L_{K(0)\vee\cdots\vee K(n)}.
$$

按命题 32.4，右侧第二个楔和给出联合的 Morava $K$ 检测。因此 $L_0M(p)\simeq0$，$L_1M(p)\not\simeq0$。$L_n^f$ 与 $L_n$ 对有限谱给出同样的零检测，因为两者的有限无环谱都是 type 至少为 $n+1$ 的谱。两条计算及自然比较 $L_n^f\to L_n$ 见 [Wolcott，§2D](https://msp.org/pjm/2015/276-2/pjm-v276-n2-p14-p.pdf)。

**历史猜想 32.12（Telescope conjecture）.** 高度 $n$ 的 telescope conjecture 断言自然比较

$$
L_n^fX\longrightarrow L_nX
$$

对所有 $p$-局部谱 $X$ 都是等价。逐层版本主张

$$
\langle T(n)\rangle=\langle K(n)\rangle.
$$

截至高度 $n$ 的比较成立，当且仅当从 $0$ 到 $n$ 的逐层版本都成立。两种表述对所有高度同时量化时等价。见 [Wolcott，Theorem 3.2](https://msp.org/pjm/2015/276-2/pjm-v276-n2-p14-p.pdf)。

**外部输入定理 32.13（反例定理与低高度情形）.** 两种比较在高度 $0$ 与 $1$ 成立。Burklund、Hahn、Levy 与 Schlank 的 [Theorem A](https://arxiv.org/abs/2310.17459) 证明，对每个素数 $p$ 及每个 $n\ge2$，存在 $T(n)$-局部而非 $K(n)$-局部的谱。因此 $\langle T(n)\rangle\ne\langle K(n)\rangle$，并由 32.12 的比较得到

$$
L_n^f\not\simeq L_n.
$$

## 32.4 用拉回装配一层

**外部输入定理 32.14.** 对每个 $p$-局部谱 $X$ 与 $n\ge1$，存在 chromatic fracture square，把 $L_nX$ 由 $L_{n-1}X$ 与 $K(n)$-local 信息粘合：

$$
\begin{array}{ccc}
L_nX&\longrightarrow&L_{K(n)}X\\
\downarrow&&\downarrow\\
L_{n-1}X&\longrightarrow&L_{n-1}L_{K(n)}X.
\end{array}
$$

该方块为同伦拉回。两高度的这一记法是一般断裂立方的特例，取 $F(1)=E(n-1)$、$F(2)=K(n)$。见 [Antolín-Camarena–Barthel，*Chromatic Fracture Cubes*，Proposition 3.2 及其后算例](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/fracture-cubes.pdf#page=5)。

**命题 32.15.** 若 chromatic fracture square 是拉回方块，则 $L_nX\simeq0$ 当且仅当 $L_{n-1}X\simeq0$ 且 $L_{K(n)}X\simeq0$。

**证明.** 局部化之间有自然等价

$$
L_{n-1}L_n\simeq L_{n-1},\qquad
L_{K(n)}L_n\simeq L_{K(n)}.
$$

这是因为两种检测都包含在 $E(n)$ 的联合检测中。它们把 $L_nX\simeq0$ 送到零对象，给出正向。反向时，右侧和左下角都是零，右下角也为零，故 $L_nX\simeq0\times_00\simeq0$。$\square$

## 32.5 有限谱能决定哪些稳定商

**命题 32.16.** Chromatic localization 是第二十六章 Bousfield localization 的特例。

**证明.** 对 $E=K(n)$、$E(n)$、$T(n)$ 或前述楔和，局部化 $L_E$ 的核是 $E$-无环谱。第二十六章用这个核刻画局部对象，因而适用于这些同调局部化。$\square$

**命题 32.17.** 记 $C=\mathbf{Sp}_{(p)}$、$A=\ker L_n$。有限谱生成 $A$，当且仅当比较 $L_n^f\to L_n$ 为等价。在这一情形，Neeman–Thomason 型定理给出

$$
(C/A)^\omega\simeq\operatorname{Kar}\bigl(C^\omega/(A\cap C^\omega)\bigr).
$$

**证明.** 由 32.11，两种局部化的无环有限谱都是 $A\cap C^\omega$。$L_n^f$ 的核按定义由这批谱生成。两个稳定局部化等价当且仅当它们的核相同，给出第一条结论。当核由紧对象生成时，第二十六章的紧对象商定理给出公式。结合 32.13，对每个 $n\ge2$，$A$ 含有有限无环谱所不能生成的对象。$\square$

## 32.6 Bousfield 类决定的局部化

**定义 32.18.** 态射 $f:X\to Y$ 称为 $E$-equivalence，若其余纤维满足

$$
E\wedge\operatorname{cofib}(f)\simeq0.
$$

换言之，$f$ 的误差对象为 $E$-acyclic。

**命题 32.19.** 若 $\langle E\rangle=\langle F\rangle$，则 $E$-equivalences 与 $F$-equivalences 相同。特别地，若相应 Bousfield localizations 存在，则它们有相同的局部等价类和相同的 acyclic objects，因而表示同一个局部化问题。

**证明.** 定义 32.18 将同调等价判别为余纤维属于相应的 Bousfield 类。类相同给出同样的局部等价，再由局部化的泛性质比较。$\square$

**命题 32.20.** 若 $\langle E\rangle\le\langle F\rangle$，则每个 $F$-equivalence 都是 $E$-equivalence。

**证明.** 若 $f$ 是 $F$-等价，则 $\operatorname{cofib}(f)$ 属于 $\langle F\rangle\subseteq\langle E\rangle$，故 $f$ 是 $E$-等价。$\square$

有限谱的分类确定了 $L_n^f$ 的核，也为[第三十七章](37_tensor_triangular_geometry_balmer_spectra_and_support.md)的有限谱 Balmer 谱提供例子。色层收敛及反例的构造在本仓《Chromatic Homotopy Theory：高度、局部化与谱的色层》中展开。[第五章色层局部化与收敛](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/chromatic-homotopy-theory/05_chromatic_localization_fracture_and_convergence.md) · [第七章望远镜猜想与 redshift](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/chromatic-homotopy-theory/07_redshift_telescope_and_frontier_2026.md)

## 练习

[查看本章题解](SOLUTIONS.md#第三十二章)

<div data-mb-exercise="ct-32-1">

**练习 32.1.** 定义谱 $E$ 的 Bousfield class。

</div>

<div data-mb-exercise="ct-32-2">

**练习 32.2.** 证明若 $E\simeq F\wedge G$，则 $\langle E\rangle\le\langle F\rangle$。

</div>

<div data-mb-exercise="ct-32-3">

**练习 32.3.** 证明楔和给出 Bousfield classes 的 join。

</div>

<div data-mb-exercise="ct-32-4">

**练习 32.4.** 写出 Morava $K(n)$ 的系数环。

</div>

<div data-mb-exercise="ct-32-5">

**练习 32.5.** 定义有限 $p$-local 谱的 chromatic type。

</div>

<div data-mb-exercise="ct-32-6">

**练习 32.6.** 陈述厚子范畴定理。

</div>

<div data-mb-exercise="ct-32-7">

**练习 32.7.** 定义 $v_n$-self map 和 telescope。

</div>

<div data-mb-exercise="ct-32-8">

**练习 32.8.** 陈述历史上的 telescope conjecture，并说明其当前已知状态。

</div>

<div data-mb-exercise="ct-32-9">

**练习 32.9.** 区分无条件等价 $L_n^f\simeq L_{T(0)\vee\cdots\vee T(n)}$ 与历史猜想 $L_n^f\simeq L_n$。

</div>

<div data-mb-exercise="ct-32-10">

**练习 32.10.** 写出 chromatic fracture square。

</div>

<div data-mb-exercise="ct-32-11">

**练习 32.11.** 用 fracture square 证明零对象检测。

</div>

<div data-mb-exercise="ct-32-12">

**练习 32.12.** 说明 chromatic localization 是 Bousfield localization 的特例。

</div>

<div data-mb-exercise="ct-32-13">

**练习 32.13.** 解释 smashing localization 与 compact objects 商定理的关系。

</div>

<div data-mb-exercise="ct-32-14">

**练习 32.14.** 定义 $E$-equivalence，并证明 Bousfield equivalent 的谱给出相同的局部等价类。

</div>

<div data-mb-exercise="ct-32-15">

**练习 32.15.** 证明若 $\langle E\rangle\le\langle F\rangle$，则每个 $F$-equivalence 都是 $E$-equivalence。

</div>
