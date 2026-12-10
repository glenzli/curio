# 第二十八章：六操作形式主义、基变换与投影公式

几何上的拉回、直接像、紧支撑直接像和异常拉回并非六个互不相关的函子；它们由伴随、基变换、投影公式、局部化与对偶性组成一套相干系统。六操作形式主义把每个几何对象 $X$ 关联到稳定闭幺半 $\infty$-范畴 $\mathcal D(X)$，并为态射 $f:X\to Y$ 提供

$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes_X-,\quad \underline{\operatorname{Hom}}_X(-,-).
$$

核心不在单个函子的存在，而在这些函子之间的相干性。本章先抽象规定适用的态射类别，再从 mate correspondence 解释基变换，从闭结构推出投影公式的型，并把局部化三角与 Verdier 对偶放进同一框架。Sheaf、etale sheaf、motivic sheaf、$D$-module 和 quasi-coherent sheaf 版本只在来源明确的假设下作为实例。

本章汇合伴随、闭幺半结构、Kan 延拓、topos、Cartesian fibration、presentable/stable $\infty$-范畴、Beck--Chevalley 与 dg enhancement。每个公式都会声明方形的性质、态射是否 proper/smooth 及使用 $*$ 还是 $!$，避免把不同几何理论中的六操作无条件合并。

## 28.1 六操作资料的抽象形式

**定义 28.1.** 设 $\mathcal B$ 是有拉回的 $\infty$-范畴，称为基范畴。一个稳定系数系统是一个反变函子

$$
\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}})
$$

其中 $\operatorname{Pr}^L_{\operatorname{st}}$ 表示稳定 presentable $\infty$-范畴和保持小余极限的正合函子组成的 $\infty$-范畴，$\operatorname{CAlg}$ 表示闭对称幺半结构中的交换代数对象。

对 $X\in\mathcal B$，写 $\mathcal D(X)$；对 $f:X\to Y$，写

$$
f^*:\mathcal D(Y)\to\mathcal D(X).
$$

**定义 28.2.** 若每个 $f^*$ 保持小余极限，则由 presentable 伴随函子定理有右伴随

$$
f^*:\mathcal D(Y)\rightleftarrows\mathcal D(X):f_*.
$$

称 $f_*$ 为直接像或普通推前。

**定义 28.3.** 一个六操作形式主义是在稳定系数系统上额外指定：

1. 对合适态射 $f:X\to Y$ 的左伴随
   $$
   f_!:\mathcal D(X)\rightleftarrows\mathcal D(Y):f^!;
   $$
2. 每个 $\mathcal D(X)$ 中的闭幺半结构
   $$
   -\otimes_X-,\qquad \underline{\operatorname{Hom}}_X(-,-);
   $$
3. 对 Cartesian 方块
   $$
   \begin{array}{c}
   X'\xrightarrow{g'}X\\
   \downarrow f'\quad\downarrow f\\
   Y'\xrightarrow{g}Y
   \end{array}
   $$
   的 Beck-Chevalley 等价；
4. 投影公式、单位相干、复合相干和局部化相干。

**注 28.4.** 这一章不把六操作当作一个已经自动存在的结构。具体几何语境中，$f_!$、$f^!$、基变换和投影公式的存在性是深定理，必须逐理论证明。

## 28.2 伴随与基本函子关系

**命题 28.5.** 若 $f^*$ 是强对称幺半函子，则其结构比较给出自然等价

$$
f^*\mathbb 1_Y\simeq\mathbb 1_X,\qquad
f^*(A\otimes_YB)\simeq f^*A\otimes_Xf^*B.
$$

**证明.** 这两条比较是强对称幺半结构的单位和二元张量约束。它们是等价，且满足幺半相干性。$\square$

**命题 28.6.** 设 $f^*\dashv f_*$ 且 $f^*$ 强对称幺半。对每个 $A\in\mathcal D(Y)$、$B\in\mathcal D(X)$，有自然等价

$$
f_*\,\underline{\operatorname{Hom}}_X(f^*A,B)\simeq
\underline{\operatorname{Hom}}_Y(A,f_*B).
$$

**证明.** 对任意 $C\in\mathcal D(Y)$，由闭结构和伴随有自然等价链

$$
\operatorname{Map}_Y(C,f_*\underline{\operatorname{Hom}}_X(f^*A,B))
\simeq
\operatorname{Map}_X(f^*C,\underline{\operatorname{Hom}}_X(f^*A,B))
$$

$$
\simeq
\operatorname{Map}_X(f^*C\otimes f^*A,B)
\simeq
\operatorname{Map}_X(f^*(C\otimes A),B)
\simeq
\operatorname{Map}_Y(C\otimes A,f_*B)
$$

$$
\simeq
\operatorname{Map}_Y(C,\underline{\operatorname{Hom}}_Y(A,f_*B)).
$$

两端对测试对象 $C$ 的映射空间自然等价，故由 Yoneda 得到对象等价。$\square$

## 28.3 基变换

**定义 28.7.** 对 Cartesian 方块

$$
\begin{array}{c}
X'\xrightarrow{g'}X\\
\downarrow f'\quad\downarrow f\\
Y'\xrightarrow{g}Y
\end{array}
$$

普通基变换态射是

$$
g^*f_*\to f'_*g'^*.
$$

非常基变换态射是

$$
g^*f_!\to f'_!g'^*.
$$

若相应态射为等价，则称该方块满足普通基变换或非常基变换。

**命题 28.8.** 普通基变换态射可由伴随单位和余单位自然构造。

**证明.** 从 $g^*f_*$ 出发，插入伴随单位 $\operatorname{id}\to f'_*f'^*$：

$$
g^*f_*\to f'_*f'^*g^*f_*.
$$

因方块 Cartesian，有相干等价 $f'^*g^*\simeq g'^*f^*$。于是得到

$$
g^*f_*\to f'_*g'^*f^*f_*.
$$

再用伴随余单位 $f^*f_*\to\operatorname{id}$，得到

$$
g^*f_*\to f'_*g'^*.
$$

自然性来自单位、余单位和伪函子相干。$\square$

**注 28.9.** 非常基变换是六操作形式主义另给的交换变换

$$
g^*f_!\longrightarrow f'_!g'^*
$$

及其与复合、单位和 mate 对应的相容性。按此方向，取两边复合的右伴随会反转比较，得到 $g'_*f'^!\to f^!g_*$。在具体层理论中可以用紧化或支撑条件构造交换变换，再证明它在指定方块上可逆。

**外部输入定理 28.10（两种标准基变换定理）.** 设 $f$ 是局部紧 Hausdorff 空间之间的 proper 映射，$g$ 是局部紧 Hausdorff 空间之间任意的连续基变换。对有界下方的阿贝尔层复形，命题 28.8 的比较给出

$$
g^*Rf_*\simeq Rf'_*g'^*.
$$

这里 $g^*,g'^*$ 表示层的逆像。对概形的 étale 站点，若 $f$ proper，则对挠阿贝尔层（以及有界下方且上同调层为挠的复形）也有相应等价。复形版本由高阶直像的基变换和有界下方超上同调谱序列得到。[Stacks Project, 拓扑 proper base change 与 étale proper base change](https://stacks.math.columbia.edu/tag/09V4) [étale 定理 59.91.11](https://stacks.math.columbia.edu/tag/095T)

## 28.4 投影公式

**定义 28.11.** 对 $f:X\to Y$，投影公式是自然态射

$$
f_!(A\otimes_X f^*B)\to f_!A\otimes_Y B
$$

为等价。对普通推前 $f_*$，由伴随直接构造的比较方向是

$$
f_*A\otimes_Y B\longrightarrow f_*(A\otimes_X f^*B).
$$

最后一个比较对应于先将 $f^*(f_*A\otimes_Y B)$ 写成 $f^*f_*A\otimes_X f^*B$，再应用 $f^*\dashv f_*$ 的余单位。若 $B$ 可对偶，强对称幺半的 $f^*$ 保持 $B$ 的对偶，命题 28.6 对 $B^\vee$ 的比较便给出这个投影比较的可逆性。

**命题 28.12.** 若 $f_!$ 带有 $\mathcal D(Y)$-线性结构，且投影比较取为该结构给出的映射，则投影公式成立。这里 $\mathcal D(X)$ 通过 $f^*$ 成为 $\mathcal D(Y)$-模范畴。

**证明.** $\mathcal D(Y)$-线性意味着对 $A\in\mathcal D(X)$ 和 $B\in\mathcal D(Y)$，结构等价

$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB
$$

是该模函子结构的一部分。该等价相容于 $\mathcal D(Y)$ 的张量结合律和单位律，因此正是投影公式。$\square$

**命题 28.13.** 若投影公式对 $f$ 和 $g$ 成立，则在复合 $gf$ 的六操作相干下，投影公式对 $gf$ 成立。

**证明.** 设 $f:X\to Y$、$g:Y\to Z$。对 $A\in\mathcal D(X)$ 和 $C\in\mathcal D(Z)$，

$$
(gf)_!(A\otimes f^*g^*C)\simeq
g_!f_!(A\otimes f^*g^*C).
$$

对 $f$ 用投影公式得

$$
g_!(f_!A\otimes g^*C).
$$

再对 $g$ 用投影公式得

$$
g_!f_!A\otimes C\simeq (gf)_!A\otimes C.
$$

这些等价由六操作复合相干保证自然。$\square$

## 28.5 Proper pushforward、open extension 与局部化

**定义 28.14.** 若基范畴中指定一类 proper morphisms，六操作形式主义通常要求 proper $f$ 满足自然等价

$$
f_!\simeq f_*.
$$

称为 proper pushforward compatibility。

**命题 28.15.** 设 $f,f'$ 都 proper，且两条 proper 识别 $f_!\simeq f_*$、$f'_!\simeq f'_*$ 把给定的非常基变换比较识别为命题 28.8 的普通比较。若非常比较可逆，则普通比较可逆。

**证明.** 在这两个相容的 proper 识别下，非常基变换等价

$$
g^*f_!\simeq f'_!g'^*
$$

在这些识别下即为

$$
g^*f_*\simeq f'_*g'^*.
$$

$\square$

**定义 28.16.** 对开嵌入 $j:U\hookrightarrow X$，$j_!$ 称为 extension by zero。对闭嵌入 $i:Z\hookrightarrow X$，$i_*$ 通常是闭支撑推前。

**外部输入定理 28.17（Recollement 局部化）.** 在经典 sheaf 型六操作理论中，若 $j:U\hookrightarrow X$ 是开嵌入，$i:Z\hookrightarrow X$ 是闭补，则存在自然余纤维序列

$$
j_!j^*K\to K\to i_*i^*K
$$

以及对偶形式

$$
i_*i^!K\to K\to j_*j^*K.
$$

这些序列组织为 recollement 结构。

**命题 28.18.** 若 recollement 序列成立，则 $K\simeq0$ 当且仅当 $j^*K\simeq0$ 且 $i^*K\simeq0$。

**证明.** 若 $K\simeq0$，则 $j^*K\simeq0$ 且 $i^*K\simeq0$，因为函子保持零对象。反过来，若 $j^*K\simeq0$ 且 $i^*K\simeq0$，则余纤维序列

$$
j_!j^*K\to K\to i_*i^*K
$$

两端为零，因此中间项 $K$ 为零。$\square$

## 28.6 Verdier 对偶与 exceptional pullback

**定义 28.19.** 若 $p_X:X\to *$ 是终对象上的结构态射，定义 dualizing object

$$
\omega_X=p_X^!\mathbb 1_*.
$$

Verdier duality functor 为

$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X).
$$

**命题 28.20.** 若 $K$ 在 $\mathcal D(X)$ 中可对偶，则对每个 $L$，由评价构造的自然映射

$$
\mathbb D_X(K)\otimes_X L\to\underline{\operatorname{Hom}}_X(K,L\otimes_X\omega_X)
$$

是等价，且 $\mathbb D_X(K)\simeq K^\vee\otimes_X\omega_X$。

**证明.** $K$ dualizable 意味着

$$
\underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM
$$

对所有 $M$ 自然成立。取 $M=\omega_X$ 得

$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)\simeq K^\vee\otimes_X\omega_X.
$$

所给映射在此识别下就是 $(K^\vee\otimes_X\omega_X)\otimes_XL\simeq K^\vee\otimes_X(L\otimes_X\omega_X)$，由张量的结合性和对称性给出，因而可逆。$\square$

**外部输入定理 28.21（Verdier 对偶公式）.** 在层的六操作语境中，设相关 $f_!\dashv f^!$ 和结构态射的异常拉回存在，且有异常推前的投影公式与 $p_X^!\simeq f^!p_Y^!$ 的复合相干。对 $K\in\mathcal D(Y)$ 和 $A\in\mathcal D(X)$ 有自然等价

$$
f^!\mathbb D_Y(K)\simeq \mathbb D_X(f^*K),
$$

以及

$$
\mathbb D_Y f_!A\simeq f_*\mathbb D_XA.
$$

对第一个公式，取测试对象 $T\in\mathcal D(X)$。由 $f_!\dashv f^!$、闭结构、投影公式与 $f^!\omega_Y\simeq\omega_X$，

$$
\begin{aligned}
\operatorname{Map}_X(T,f^!\mathbb D_YK)
&\simeq \operatorname{Map}_Y(f_!T\otimes_Y K,\omega_Y)\\
&\simeq \operatorname{Map}_Y(f_!(T\otimes_X f^*K),\omega_Y)\\
&\simeq \operatorname{Map}_X(T\otimes_X f^*K,\omega_X)\\
&\simeq \operatorname{Map}_X(T,\mathbb D_X f^*K).
\end{aligned}
$$

对第二个公式，取 $S\in\mathcal D(Y)$，依次使用闭结构、投影公式和 $f_!\dashv f^!$，把 $\operatorname{Map}_Y(S,\mathbb D_Y f_!A)$ 变成 $\operatorname{Map}_X(f^*S\otimes_X A,\omega_X)$。再由闭结构与 $f^*\dashv f_*$，得到 $\operatorname{Map}_Y(S,f_*\mathbb D_XA)$。两次计算对测试对象自然，故由 Yoneda 给出相应等价。当 $f$ proper 且 $f_!\simeq f_*$ 时，第二式左边也可写为 $\mathbb D_Y f_*A$。把 $\mathbb D_X$ 用作反变等价还需该理论的双重对偶定理及其有限性假设。[Scholze, Six-Functor Formalisms, Lecture I](https://ncatlab.org/nlab/files/Scholze-SixOperations.pdf#page=9)

## 28.7 用映射空间检验普通基变换

**命题 28.22.** 固定定义 28.7 的方块和 $A\in\mathcal D(X)$。普通基变换在 $A$ 上的比较是等价，当且仅当对每个 $B\in\mathcal D(Y')$，映射空间之间的映射

$$
\operatorname{Map}_{Y'}(B,g^*f_*A)
\longrightarrow
\operatorname{Map}_{X'}(f'^*B,g'^*A)
$$

是等价。该映射把 $u:B\to g^*f_*A$ 送到以下复合

$$
f'^*B\xrightarrow{f'^*u}f'^*g^*f_*A
\simeq g'^* f^*f_*A\xrightarrow{g'^*\varepsilon_A}g'^*A,
$$

其中 $\varepsilon$ 是 $f^*\dashv f_*$ 的余单位。

**证明.** 对命题 28.8 的比较应用 $\operatorname{Map}_{Y'}(B,-)$，再对靶端应用 $f'^*\dashv f'_*$。由三角恒等式，命题 28.8 所插入的单位恰好被这一步伴随识别消去，给出所写复合。对所有 $B$ 测试比较的可逆性由高阶 Yoneda 引理保证。$\square$

**注 28.23.** 例子 25.12 的两侧比较都由同一个重索引方块取 mate。命题 25.13 算出其中依赖和一侧的典范比较，命题 28.22 则给出检验右推前一侧的方法。若使用非常推前，比较的构造与可逆条件由具体理论提供，见注 28.9。

## 28.8 形式相干的低维检查

**命题 28.24.** 对恒等态射 $\operatorname{id}_X:X\to X$，六操作资料中的

$$
\operatorname{id}_X^*,\quad \operatorname{id}_{X*},\quad \operatorname{id}_{X!},\quad \operatorname{id}_X^!
$$

都与恒等函子相容；相应基变换和投影公式退化为恒等比较。

**证明.** 稳定系数系统是反变函子，因此恒等态射被送到恒等函子。若 $f_!,f^!$ 作为额外六操作资料与复合相干，则恒等态射的左、右 adjoint 也由恒等函子给出。基变换方块若全为恒等，命题 28.8 的单位-余单位复合就是伴随三角恒等式，故为恒等；投影公式则为

$$
A\otimes_XB\simeq A\otimes_XB.
$$

$\square$

**命题 28.25.** 若 $f:X\to Y$ 与 $g:Y\to Z$ 都满足 proper compatibility，则复合 $gf$ 也满足 proper compatibility。

**证明.** Proper compatibility 给出 $f_!\simeq f_*$ 与 $g_!\simeq g_*$. 由六操作的复合相干，

$$
(gf)_!\simeq g_!f_!,\qquad (gf)_*\simeq g_*f_*.
$$

代入前两个等价得到

$$
(gf)_!\simeq g_!f_!\simeq g_*f_*\simeq(gf)_*.
$$

$\square$

**命题 28.26.** 若 recollement 序列

$$
j_!j^*K\to K\to i_*i^*K
$$

成立，则 $\ker(j^*)$ 由闭部分的本质像生成：若 $j^*K\simeq0$，则 $K\simeq i_*i^*K$。

**证明.** 在该余纤维序列中，若 $j^*K\simeq0$，则第一项 $j_!j^*K\simeq0$。因此余纤维序列退化为

$$
0\to K\to i_*i^*K,
$$

在稳定范畴中推出 $K\simeq i_*i^*K$。$\square$

## 28.9 六操作的相干骨架

六操作形式主义由稳定闭幺半 presentable $\infty$-范畴的参数化系统、伴随对、基变换、投影公式、proper compatibility、recollement 和 Verdier 对偶构成。它把 topos 和 sheaf 理论中的局部-整体原则，与稳定同伦论、Morita 理论和高阶 base change 相连。具体几何理论中的六操作存在性是大型外部输入；本章提供的是可检查的抽象结构和相干关系。

## 练习

[查看本章题解](SOLUTIONS.md#第二十八章)

<div data-mb-exercise="ct-28-1">

**练习 28.1.** 定义稳定系数系统 $\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}})$。

</div>

<div data-mb-exercise="ct-28-2">

**练习 28.2.** 解释为什么 $f^*$ 保持小余极限时有右伴随 $f_*$。

</div>

<div data-mb-exercise="ct-28-3">

**练习 28.3.** 列出六操作中的六个操作。

</div>

<div data-mb-exercise="ct-28-4">

**练习 28.4.** 证明强对称幺半的 $f^*$ 保持单位对象和张量积。

</div>

<div data-mb-exercise="ct-28-5">

**练习 28.5.** 构造普通基变换态射 $g^*f_*\to f'_*g'^*$。

</div>

<div data-mb-exercise="ct-28-6">

**练习 28.6.** 写出给定的非常基变换比较 $g^*f_!\to f'_!g'^*$ 的右 mate，并核对其方向。

</div>

<div data-mb-exercise="ct-28-7">

**练习 28.7.** 写出投影公式。

</div>

<div data-mb-exercise="ct-28-8">

**练习 28.8.** 证明若 $f_!$ 是 $\mathcal D(Y)$-线性的，则投影公式成立。

</div>

<div data-mb-exercise="ct-28-9">

**练习 28.9.** 证明投影公式对复合封闭。

</div>

<div data-mb-exercise="ct-28-10">

**练习 28.10.** 在 proper 识别与基变换比较相容时，说明如何把非常基变换等价转为普通基变换等价。

</div>

<div data-mb-exercise="ct-28-11">

**练习 28.11.** 对开闭分解 $U\hookrightarrow X\hookleftarrow Z$，写出 recollement 的两个余纤维序列。

</div>

<div data-mb-exercise="ct-28-12">

**练习 28.12.** 用 recollement 证明 $j^*$ 和 $i^*$ 联合保守。

</div>

<div data-mb-exercise="ct-28-13">

**练习 28.13.** 定义 dualizing object 和 Verdier duality functor。

</div>

<div data-mb-exercise="ct-28-14">

**练习 28.14.** 若 $K$ dualizable，证明 $\mathbb D_X(K)\simeq K^\vee\otimes\omega_X$。

</div>

<div data-mb-exercise="ct-28-15">

**练习 28.15.** 指出普通右推前的基变换比较是哪一个方块的 mate，并写出它在对象 $A\in\mathcal D(X)$ 处可逆的映射空间判据。非常推前的比较来自什么数据？

</div>

<div data-mb-exercise="ct-28-16">

**练习 28.16.** 对恒等态射验证投影公式退化为恒等同构。

</div>

<div data-mb-exercise="ct-28-17">

**练习 28.17.** 证明 proper compatibility 对复合封闭。

</div>

<div data-mb-exercise="ct-28-18">

**练习 28.18.** 若 $j^*K=0$，用 recollement 证明 $K\simeq i_*i^*K$。

</div>
