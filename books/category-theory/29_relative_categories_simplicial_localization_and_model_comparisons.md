# 第二十九章：相对范畴、单纯局部化与模型比较

第十六章在普通范畴中反演一条箭头，靠的是局部化的泛性质。现在把测试目标换成 $\infty$-范畴，要求反演后连同自然变换及更高同伦一起比较。我们先看这一泛性质，再用单纯局部化和 Rezk 的构造呈示它，最后比较何时可直接使用模型范畴的纤维和余纤维替换来计算映射空间。

## 29.1 相对范畴与 $\infty$-局部化

**定义 29.1.** 相对范畴（relative category）是一对 $(\mathcal C,W)$，其中 $\mathcal C$ 是普通范畴，$W\subseteq\mathcal C$ 是含所有对象和恒等态射的宽子范畴。$W$ 中态射称为弱等价。

**定义 29.2.** $(\mathcal C,W)$ 的 $\infty$-categorical localization 是 $\infty$-范畴 $\mathcal C[W^{-1}]$ 连同函子

$$
\ell:N(\mathcal C)\to\mathcal C[W^{-1}]
$$

使得 $\ell(W)$ 中态射成为等价，并且对任意 $\infty$-范畴 $D$，预复合诱导全忠实嵌入

$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\hookrightarrow\operatorname{Fun}(N\mathcal C,D)
$$

其本质像为那些把 $W$ 送为等价的函子。

**命题 29.3.** 若 $\mathcal C[W^{-1}]$ 存在，则它在等价意义下唯一。

**证明.** 记局部化函子为 $\ell:N\mathcal C\to L$ 与 $\ell':N\mathcal C\to L'$。由泛性质，$\ell'$ 因子化为 $u\ell$，$\ell$ 因子化为 $v\ell'$，其中 $u:L\to L'$、$v:L'\to L$，因子化在函子范畴中带有相应等价。于是 $(vu)\ell\simeq\ell$ 与 $(uv)\ell'\simeq\ell'$。沿各自的局部化函子预复合是全忠实的，故 $vu\simeq\operatorname{id}_L$、$uv\simeq\operatorname{id}_{L'}$。因此局部化在 $N\mathcal C$ 下等价。$\square$

**定义 29.4.** $W$ 称为 saturated，若态射 $f$ 属于 $W$ 当且仅当它在 ordinary localization $\mathcal C[W^{-1}]_{\operatorname{ord}}$ 中成为同构。

**命题 29.5.** 在 $\infty$-局部化中成为等价的原态射构成 $W$ 的饱和，即恰为普通局部化 $\mathcal C[W^{-1}]_{\operatorname{ord}}$ 中成为同构的那些态射。

**证明.** 令 $L=\mathcal C[W^{-1}]$。对普通目标 $A$，每个 $L\to N(A)$ 都通过 $hL$ 因子化，因 $N(A)$ 的映射空间离散。同一事实用于 $L\times\Delta^1$ 便给出自然变换的对应。故定义 29.2 对普通目标给出 $hL$ 的普通局部化泛性质。由定义 18.3，原态射在 $L$ 中成为等价，当且仅当其在 $hL$ 中成为同构。这给出所需识别。若将 $W$ 换成这个态射类，原局部化已经反演它，所以再局部化也得到同一普通局部化。$\square$

例如，第十六章反演 $[1]$ 的唯一非恒等箭头时，普通局部化是两对象群胚 $J$。本命题识别了相应高阶局部化的同伦范畴。接下来的模型给出普通局部化的 Hom 集未记录的映射空间。

## 29.2 单纯范畴与 Dwyer-Kan 等价

**定义 29.6.** 一个 simplicial category $\mathcal A$ 是 $\mathbf{sSet}$-富范畴。其对象为集合，Hom 对象为单纯集

$$
\operatorname{Map}_{\mathcal A}(x,y),
$$

复合为单纯集映射

$$
\operatorname{Map}_{\mathcal A}(y,z)\times\operatorname{Map}_{\mathcal A}(x,y)\to\operatorname{Map}_{\mathcal A}(x,z).
$$

**定义 29.7.** 若 $\mathcal A$ 是 simplicial category，其同伦范畴 $\pi_0\mathcal A$ 有同一对象，并定义

$$
\pi_0\mathcal A(x,y)=\pi_0\operatorname{Map}_{\mathcal A}(x,y).
$$

**定义 29.8.** simplicial functor $F:\mathcal A\to\mathcal B$ 称为 Dwyer-Kan equivalence，若：

1. 对所有 $x,y$，映射单纯集
   $$
   \operatorname{Map}_{\mathcal A}(x,y)\to\operatorname{Map}_{\mathcal B}(Fx,Fy)
   $$
   是弱同伦等价；
2. $\pi_0F:\pi_0\mathcal A\to\pi_0\mathcal B$ 本质满。

**命题 29.9.** Dwyer-Kan equivalence 诱导同伦范畴等价。

**证明.** 第一条件给出 $\pi_0$ 上 Hom 集同构，所以 $\pi_0F$ 完全忠实。第二条件给出本质满。因此 $\pi_0F$ 是范畴等价。$\square$

## 29.3 从单纯局部化到 quasi-category

**外部输入定理 29.15.** 存在 coherent nerve 函子

$$
N_{\operatorname{hc}}:\mathbf{sCat}\to\mathbf{sSet}
$$

它把映射对象为 Kan 复形的 simplicial category 送到 quasi-category。记其左伴随为 $\mathfrak C[-]$。在 $\mathfrak C[\Delta^n]$ 中，对象为 $0,\ldots,n$，从 $i$ 到 $j$（$i\le j$）的映射单纯集是所有包含端点 $i,j$ 的 $[i,j]$ 子集按包含排序所得偏序的 nerve；若 $i>j$，则为空。复合由子集取并给出。特别地，从 $0$ 到 $2$ 的两个顶点 $\{0,2\}\subset\{0,1,2\}$ 之间有一条边，比较直接边与两步复合。因此一个同伦相干 $2$-单纯形保留了比较本身。[Lurie, HTT, 定义 1.1.5.1 与命题 1.1.5.10](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**命题 29.16.** 若 $\mathcal A$ 的 Hom 单纯集全为离散单纯集，则有自然同构

$$
N_{\operatorname{hc}}(\mathcal A)\cong N(\pi_0\mathcal A).
$$

**证明.** 设 $A=\pi_0\mathcal A$。到 $\mathcal A$ 的单纯函子恰是从源的 $\pi_0$ 范畴到 $A$ 的普通函子。自由同伦相干范畴在 $\Delta^n$ 上取值时，取 $\pi_0$ 后为 $[n]$，因为每个从 $i$ 到 $j$（$i\le j$）的映射单纯集连通。因此 $N_{\operatorname{hc}}(\mathcal A)$ 的 $n$-单纯形就是 $[n]\to A$ 的函子。面和退化由预复合给出，于是得到逐维同构。$\square$

**外部输入定理 29.10（Dwyer--Kan 单纯局部化）.** 对任意 relative category $(\mathcal C,W)$，存在 simplicial category $L(\mathcal C,W)$，称为 simplicial localization。先在 Bergner 模型结构中取 fibrant replacement，使其映射单纯集成为 Kan 复形，再取 coherent nerve，所得 quasi-category 实现 $\mathcal C[W^{-1}]$ 的 $\infty$-categorical localization。Hammock localization 给出与之 Dwyer--Kan 等价的显式模型。

读这条构造时，可以追踪一次类型的变化：输入是带弱等价的普通范畴，$L(\mathcal C,W)$ 的每个 Hom 是单纯集，纤维替换把这些 Hom 换成 Kan 复形，再由 $N_{\operatorname{hc}}$ 把复合和相干资料组织成 quasi-category。

**外部输入定理 29.17（Bergner-Joyal 比较）.** Bergner 模型结构下的 simplicial categories 与 Joyal 模型结构下的 simplicial sets 由 $\mathfrak C[-]\dashv N_{\operatorname{hc}}$ 给出 Quillen 等价。弱等价分别是 Dwyer-Kan equivalences 与 categorical equivalences。[Lurie, HTT, 定理 2.2.5.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

## 29.4 模型范畴产生的 $\infty$-范畴

**定义 29.11.** 若 $\mathcal M$ 是模型范畴，记 $W_{\mathcal M}$ 为弱等价子范畴。其 underlying $\infty$-category 定义为

$$
\mathcal M_\infty=\mathcal M[W_{\mathcal M}^{-1}].
$$

**外部输入定理 29.12.** 若 $\mathcal M$ 是 simplicial model category，且 $x$ cofibrant、$y$ fibrant，则 $\mathcal M_\infty$ 中的映射空间等价于导出单纯映射空间

$$
\operatorname{Map}_{\mathcal M_\infty}(x,y)\simeq\operatorname{Map}_{\mathcal M}(x,y).
$$

一般模型范畴可用 cosimplicial/simplicial resolutions 或 hammock localization 计算导出映射空间。

**推论 29.13.** Quillen 等价诱导 underlying $\infty$-categories 的等价。

**证明.** 定理 16.9 给出局部化之间的高阶导出伴随，取同伦范畴后恢复定理 16.8 的伴随。若原伴随为 Quillen 等价，则普通导出单位和余单位的分量都是同构。由定义 18.3，高阶单位与余单位的分量都是等价，故两个导出函子互为等价。$\square$

**注 29.14.** 推论 29.13 检验的是已存在的高阶单位与余单位。只给出同伦范畴之间的等价并没有这样的数据，例子 18.18 计算了两种范畴有相同同伦范畴却有不同映射空间的情形。

## 29.5 Complete Segal spaces

**定义 29.18.** 一个 simplicial space 是函子

$$
X:\Delta^{op}\to\mathcal S.
$$

它满足 Segal 条件，若对 $n\ge2$，自然映射

$$
X_n\to X_1\times_{X_0}\cdots\times_{X_0}X_1
$$

为等价。

**定义 29.19.** Segal space $X$ 的同伦范畴有 $X_0$ 的点作为对象，从 $x$ 到 $y$ 的 Hom 集是 $(d_1,d_0):X_1\to X_0\times X_0$ 在 $(x,y)$ 上的同伦纤维的连通分支集，由 Segal 等价定义复合。记 $X_{\operatorname{eq}}\subseteq X_1$ 为代表同伦范畴中同构的那些边所在的连通分支的并。若退化映射

$$
X_0\to X_{\operatorname{eq}}
$$

为等价，则称 $X$ complete。Complete Segal space 简写为 CSS。

**命题 29.20.** Segal 条件使 $X_0$ 成为对象空间，$X_1$ 成为态射空间，并用 $X_2$ 编码复合。

**证明.** 当 $n=2$ 时，Segal 映射

$$
X_2\longrightarrow X_1\times_{X_0}X_1
$$

是等价。给定一对可复合边，它在这对边上的同伦纤维可缩，选其中一个 $2$-单纯形后取中间面 $d_1$，即得复合。$n=3$ 时的 Segal 等价把两种先复合的方式放进同一 $3$-单纯形的各个面，从而给出结合相干。$\square$

**外部输入定理 29.21（Rezk nerve 与 CSS 模型）.** 相对范畴的 Rezk 分类图在第 $n$ 层取 $[n]\to\mathcal C$ 的函子范畴，只保留逐点属于 $W$ 的自然变换，再取 nerve。一般分类图还须在完全 Segal 空间模型结构中作纤维替换，得到呈示 $\mathcal C[W^{-1}]$ 的完全 Segal 空间。对已经满足 Segal 条件的空间值图形，可直接用 Rezk 完备化。[Rezk, A model for the homotopy theory of homotopy theory, §3](https://arxiv.org/abs/math/9811037) [Mazel-Gee, The universality of the Rezk nerve, 定理 3.8](https://arxiv.org/abs/1510.03150)

Joyal–Tierney 比较把完全 Segal 空间与 Joyal quasi-category 模型相连。经 Barwick–Kan 比较可从相对范畴模型进入完全 Segal 空间模型，经定理 29.17 可从 Joyal 模型进入 Bergner 模型。[Joyal–Tierney, Quasi-categories vs Segal spaces](https://arxiv.org/abs/math/0607820) [Barwick–Kan, Relative categories: another model for the homotopy theory of homotopy theories](https://arxiv.org/abs/1011.1691)

## 29.6 模型选择原则

| 手头的数据或计算 | 对应的构造 |
| --- | --- |
| 已给普通范畴 $\mathcal C$ 和要反演的 $W$ | 先形成相对范畴，再用 29.10 或 29.21 取高阶局部化。 |
| 已有单纯模型范畴，要算给定两个对象之间的映射空间 | 按 29.12 换成余纤维源和纤维靶，读出富映射单纯集。 |
| 已有映射单纯集和严格富复合，要用本书的锥、切片与内角语言 | 按 29.15 取同伦相干 nerve。 |
| 要逐层查看对象、态射和可复合串的空间 | 用完全 Segal 空间及其各层 $X_n$，见定义 29.18–29.19。 |

**命题 29.22.** 若一个构造只依赖 $\infty$-categorical localization 的泛性质，则它在 relative categories、simplicial categories、quasi-categories 和 complete Segal spaces 的模型之间不变。

**证明.** 先把每个模型经相应 fibrant/cofibrant replacement 送到它所呈示的 $\infty$-范畴。定理 29.17 和 29.21 的导出等价识别这些呈示，而不要求原始模型对象逐字相同。若构造只由 $\mathcal C[W^{-1}]$ 的泛性质刻画，则模型替换后得到的对象满足同一泛性质；由命题 29.3 的唯一性，结果等价。$\square$

**例子 29.23.** Presentable $\infty$-categories 可用 combinatorial model categories 的左 Bousfield localizations 建模，也可直接用 accessible localizations of presheaf $\infty$-categories 建模。具体模型不同，左伴随、局部对象、映射空间和 Bousfield localization 的 $\infty$-范畴意义相同。

## 29.7 局部化的形式后果

**命题 29.24（相对函子的导出）.** 设

$$
F:(\mathcal C,W)\to(\mathcal D,V)
$$

是 relative functor，即 $F(W)\subseteq V$。若两个 $\infty$-categorical localizations 存在，则存在本质唯一的函子

$$
\overline F:\mathcal C[W^{-1}]\to\mathcal D[V^{-1}]
$$

使得图

$$
N\mathcal C\to\mathcal C[W^{-1}]\xrightarrow{\overline F}\mathcal D[V^{-1}]
$$

与

$$
N\mathcal C\xrightarrow{NF}N\mathcal D\to\mathcal D[V^{-1}]
$$

等价交换。该构造与复合相容，唯一性理解为选择空间可缩。

**证明.** 复合

$$
N\mathcal C\xrightarrow{NF}N\mathcal D\to\mathcal D[V^{-1}]
$$

把 $W$ 送为等价。它因此属于定义 29.2 的预复合函子的本质像。该函子与其本质像等价，所以在所显示的复合上取同伦纤维，得到的选择空间可缩。这个空间的点恰由 $\overline F$ 及所选的比较等价组成。对复合 $G\circ F$，直接导出和逐次导出都给出同一因子化问题的解，由此得到相容的自然等价。$\square$

**命题 29.25（只倒置同构时无变化）.** 若 $W$ 正是 $\mathcal C$ 中所有同构，则

$$
N\mathcal C\to\mathcal C[W^{-1}]
$$

是 $\infty$-范畴等价。

**证明.** 对任意 $\infty$-范畴 $D$，任意函子 $N\mathcal C\to D$ 自动把 $\mathcal C$ 中同构送为 $D$ 中等价。因此定义 29.2 中本质像条件没有限制，预复合给出

$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\simeq\operatorname{Fun}(N\mathcal C,D)
$$

对所有 $D$ 成立。由 $\infty$-范畴的 Yoneda 判别，$\mathcal C[W^{-1}]\simeq N\mathcal C$。$\square$

**命题 29.26.** 在映射空间为 Kan 复形的 simplicial categories 之间，Dwyer-Kan equivalences 满足 $2$-out-of-$3$。

**证明.** 设 $\mathcal A\xrightarrow{F}\mathcal B\xrightarrow{G}\mathcal C$ 为单纯函子。取 $\pi_0$ 后，普通范畴的等价满足 $2$-out-of-$3$，所以三种情形都已得到所需的本质满。对 $x,y\in\mathcal A$，有复合

$$
\operatorname{Map}_{\mathcal A}(x,y)\to
\operatorname{Map}_{\mathcal B}(Fx,Fy)\to
\operatorname{Map}_{\mathcal C}(GFx,GFy).
$$

单纯集弱等价的 $2$-out-of-$3$ 处理了 $F$ 与 $GF$ 的映射空间，并在需判别 $G$ 时给出第二箭头为弱等价。最后这种情形的已知条件包括 $\pi_0F$ 本质满，因此 $\mathcal B$ 的任意对象都可换成与某个 $Fx$ 同伦等价的对象。沿这样的等价前后复合给出映射空间的同伦等价，因为选取逆边后，两次复合分别与恒等诱导映射同伦。$G$ 与这些复合相容，故它在 $\mathcal B$ 全部对象对上的映射空间都给出弱等价。$\square$

## 练习

[查看本章题解](SOLUTIONS.md#第二十九章)

<div data-mb-exercise="ct-29-1">

**练习 29.1.** 定义 relative category。

</div>

<div data-mb-exercise="ct-29-2">

**练习 29.2.** 写出 $\infty$-categorical localization 的泛性质。

</div>

<div data-mb-exercise="ct-29-3">

**练习 29.3.** 证明满足泛性质的 localization 唯一。

</div>

<div data-mb-exercise="ct-29-4">

**练习 29.4.** 定义 saturated weak equivalences。

</div>

<div data-mb-exercise="ct-29-5">

**练习 29.5.** 定义 simplicial category。

</div>

<div data-mb-exercise="ct-29-6">

**练习 29.6.** 定义 Dwyer-Kan equivalence。

</div>

<div data-mb-exercise="ct-29-7">

**练习 29.7.** 证明 Dwyer-Kan equivalence 诱导同伦范畴等价。

</div>

<div data-mb-exercise="ct-29-8">

**练习 29.8.** 对模型范畴 $\mathcal M$ 定义 underlying $\infty$-category。

</div>

<div data-mb-exercise="ct-29-9">

**练习 29.9.** 解释为什么 Quillen 等价应比较映射空间而不只是同伦范畴。

</div>

<div data-mb-exercise="ct-29-10">

**练习 29.10.** 陈述 coherent nerve 的作用。

</div>

<div data-mb-exercise="ct-29-11">

**练习 29.11.** 说明 Hom 离散的 simplicial category 如何退化为普通 nerve。

</div>

<div data-mb-exercise="ct-29-12">

**练习 29.12.** 定义 simplicial space 的 Segal 条件。

</div>

<div data-mb-exercise="ct-29-13">

**练习 29.13.** 定义 complete Segal space。

</div>

<div data-mb-exercise="ct-29-14">

**练习 29.14.** 解释 Rezk nerve 的用途。

</div>

<div data-mb-exercise="ct-29-15">

**练习 29.15.** 说明为什么由 localization 泛性质刻画的构造与模型选择无关。

</div>

<div data-mb-exercise="ct-29-16">

**练习 29.16.** 证明 relative functor 诱导 localizations 之间的本质唯一函子。

</div>

<div data-mb-exercise="ct-29-17">

**练习 29.17.** 证明若只倒置普通同构，则 $\infty$-localization 等价于普通 nerve。

</div>

<div data-mb-exercise="ct-29-18">

**练习 29.18.** 证明 Dwyer-Kan equivalences 满足 $2$-out-of-$3$。

</div>
