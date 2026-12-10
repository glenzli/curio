# 第三十四章：导出代数几何、cotangent complex 与 spectral stacks

原点和自身在仿射直线中相交，经典纤维积仍是一个点。换成导出纤维积，坐标环保留一个一次 Tor 项。同一个嵌入的相对余切复形也集中在移位的一份基域上。本章先固定计算这些对象所用的环模型，再把平方零扩张的映射空间用于一阶变形和形式模问题。

环与模沿用[第二十二章](22_higher_algebra_and_infinity_operads.md)的谱代数记号。阅读导出栈的定义可先回顾[第二十一章](21_higher_topos_theory.md)的 Čech 下降与超下降。两项仿射计算只用映射空间的泛性质和 $k[x]$ 上的两项自由分解。

## 34.1 派生环与仿射对象

**定义 34.1.** “派生交换环”有若干相关但不可无条件混同的模型：

1. simplicial commutative rings 给出 simplicial/derived algebraic geometry；
2. 特征零基域 $k$ 上，可以用非正上同调模型的交换 dg $k$-代数，也可以使用等价的连通 $E_\infty$-$Hk$ 代数；
3. connective $E_\infty$-rings 给出 spectral algebraic geometry。

一般的谱模型以球谱为底。本章用固定的宇宙取连通 $E_\infty$-环的 $\infty$-范畴 $\operatorname{CAlg}^{cn}$，在较大的宇宙取预层范畴与仿射图形的极限。形式模问题处另固定特征零基域。正特征的单纯交换环与谱交换环须保留各自的模型。

**定义 34.2.** 派生仿射概形定义为

$$
\operatorname{Spec}A
$$

其中 $A\in\operatorname{CAlg}^{cn}$。仿射对象组成的 $\infty$-范畴为

$$
\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}.
$$

**命题 34.3.** 普通交换环 $R$ 给出离散 $E_\infty$-ring，因此普通仿射概形嵌入派生仿射概形。

**证明.** 把 $R$ 看成只在 $\pi_0$ 非零的 Eilenberg-Mac Lane $E_\infty$-ring $HR$。映射空间从离散环到离散环时退化为普通环同态集合；因此 $R\mapsto HR$ 全忠实地把普通交换环嵌入 connective $E_\infty$-rings 的离散部分。取反范畴得到普通仿射概形到派生仿射概形的嵌入。$\square$

## 34.2 Derived stacks 与下降

**定义 34.4.** 一个 prestack 是函子

$$
F:\operatorname{dAff}^{op}\to\mathcal S.
$$

给定 Grothendieck 拓扑 $\tau$，本章以满足[定义 21.B](21_higher_topos_theory.md)超下降的 $F$ 为导出栈（derived stack）。另用 Čech 下降指只对覆盖的 Čech 神经检验的层条件。

**定义 34.5.** 派生仿射 $\operatorname{Spec}A$ 的 functor of points 为

$$
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,-):\operatorname{CAlg}^{cn}\to\mathcal S.
$$

**命题 34.6.** 派生仿射对象满足 Yoneda 型完全忠实性：

$$
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
$$

**证明.** 这是反范畴定义的直接结果。$\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$，所以左边按定义等于右边。作为 prestack 的完全忠实性进一步由 $\infty$-Yoneda 引理给出。$\square$

**外部输入定理 34.7.** 一个函子 $F:\operatorname{CAlg}^{cn}\to\mathcal S$ 可由谱概形表示，当且仅当其在离散环上的限制可由普通概形表示，并且满足以下三条。

1. $F$ 是幂零完备的，即 $F(A)\simeq\lim_{n\ge0}F(\tau_{\le n}A)$。
2. $F$ 是无穷小凝聚的，即把同伦拉回 $A\times_B A'$ 送到空间的拉回，条件是 $A\to B$ 与 $A'\to B$ 均在 $\pi_0$ 上为满射且核为幂零理想。
3. $F$ 具有余切复形，即各仿射点上沿连通模的平方零提升空间由与基变换相容的模表示。各表示模在足够低的同伦次数上为零。仿射例见 34.13–34.14。

谱 Deligne–Mumford 栈的对应判据保留这三条，并要求离散限制与某个谱 Deligne–Mumford 栈的离散限制等价。见 [Lurie，*Spectral Algebraic Geometry*，Theorems 18.1.0.1–18.1.0.2；余切与两项完备性条件见 §17.2.4、§17.3](https://people.math.harvard.edu/~lurie/papers/SAG-rootfile.pdf#page=1388)。

## 34.3 QCoh 与 perfect complexes

**定义 34.8.** 对派生仿射 $\operatorname{Spec}A$，定义

$$
\operatorname{QCoh}(\operatorname{Spec}A)=\operatorname{Mod}_A,
$$

即 $A$-module spectra 的稳定 presentable $\infty$-范畴。

**定义 34.9.** 对 derived stack $X$，$\operatorname{QCoh}(X)$ 定义为沿仿射对象映射到 $X$ 的 $\operatorname{QCoh}$ 的极限：

$$
\operatorname{QCoh}(X)=
\lim_{(\operatorname{Spec}A\to X)\in(\operatorname{dAff}_{/X})^{op}}
\operatorname{Mod}_A.
$$

对 $(\operatorname{dAff}_{/X})^{op}$ 中由 $\operatorname{Spec}B\to\operatorname{Spec}A$ 给出的箭头，过渡函子是拉回 $-\otimes_AB:\operatorname{Mod}_A\to\operatorname{Mod}_B$。极限取在 $\mathbf{Cat}_\infty$ 中。它的对象给出对每个测试仿射的一个模，连同上述拉回的相干识别。

**命题 34.10.** 若 $X=\operatorname{Spec}A$，定义 34.9 恢复 $\operatorname{Mod}_A$。

**证明.** 在 $\operatorname{dAff}_{/X}$ 中，恒等映射是终对象，所以在其反范畴中是初对象。以初对象为指标的图形之极限等于该初对象处的值，因此

$$
\operatorname{QCoh}(X)\simeq\operatorname{Mod}_A.
$$

$\square$

**定义 34.11.** Perfect complexes 是 $\operatorname{QCoh}(X)$ 中局部为 compact $A$-modules 的对象。记作

$$
\operatorname{Perf}(X)\subseteq\operatorname{QCoh}(X).
$$

**外部输入定理 34.12.** 若 $X$ 是拟紧拟分离的谱概形，更一般地是拟紧拟分离的谱代数空间，则 $\operatorname{QCoh}(X)$ 是稳定可表现 $\infty$-范畴，并由完美复形紧生成，紧对象恰是 $\operatorname{Perf}(X)$。对更一般的栈须另查完美性假设。见 [Lurie，*Spectral Algebraic Geometry*，Proposition 9.6.1.1 与 Corollary 9.1.5.5](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf#page=808)。

## 34.4 Cotangent complex

**定义 34.13.** 对 $A\in\operatorname{CAlg}^{cn}$，$A$-module $L_A$ 称为 cotangent complex，若对任意 $A$-module $M$，有自然等价

$$
\operatorname{Map}_{\operatorname{Mod}_A}(L_A,M)
\simeq
\operatorname{Der}(A,M),
$$

其中右边是平凡平方零扩张 $A\oplus M\to A$ 在谱交换环切片 $\operatorname{CAlg}_{/A}$ 中的截面空间。也就是说，映射 $A\to A\oplus M$ 配有其与投影的复合同伦于 $\operatorname{id}_A$ 的数据。一般 $M$ 在所有谱交换环中取这些映射，连通 $M$ 可在 $\operatorname{CAlg}^{cn}$ 中取。这里的绝对余切复形是相对球谱的 $L_{A/\mathbb S}$。

**定义 34.14.** 对映射 $A\to B$，relative cotangent complex $L_{B/A}$ 表示 $A$-线性导子：

$$
\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M)
\simeq
\operatorname{Der}_A(B,M).
$$

这里 $M$ 是 $B$-模，$\operatorname{Der}_A(B,M)$ 是 $B\oplus M\to B$ 在 $A$-代数上的截面空间，要求截面与 $A\to B$ 相容。余切复形的存在和构造见 [Lurie，*Higher Algebra*，§7.3](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

**命题 34.15（transitivity triangle）.** 对 $A\to B\to C$，存在自然余纤维序列

$$
C\otimes_B L_{B/A}\to L_{C/A}\to L_{C/B}.
$$

**证明.** 对任意 $C$-module $M$，通过 $B\to C$ 把 $M$ 看成 $B$-module。限制映射给出导子空间的纤维序列

$$
\operatorname{Der}_B(C,M)\to
\operatorname{Der}_A(C,M)\to
\operatorname{Der}_A(B,M).
$$

这里取右端零导子处的同伦纤维。限制时从 $C\oplus M\to C$ 沿 $B\to C$ 拉回，得到 $B\oplus M\to B$，其中 $M$ 已限制为 $B$-模。一个 $B$-线性导子正是一个 $A$-线性导子，连同其限制到 $B$ 后与零导子的指定同伦。各项用表示性及标量延拓伴随改写为

$$
\operatorname{Map}_{\operatorname{Mod}_C}(L_{C/B},M)\to
\operatorname{Map}_{\operatorname{Mod}_C}(L_{C/A},M)\to
\operatorname{Map}_{\operatorname{Mod}_C}(C\otimes_BL_{B/A},M).
$$

余纤维的映射空间泛性质及 $\infty$-Yoneda 给出所求自然余纤维序列。$\square$

在特征零基域 $k$ 的交换 dg 代数模型中，令 $A=k[x]$，沿 $x\mapsto0$ 得到 $A\to k$。因为选取 $k[x]$ 上的导子就是选取 $x$ 的像，$L_{A/k}\simeq A\,dx$。对 $k\to A\to k$ 应用 34.15，得 $k\,dx\to0\to L_{k/A}$，故 $L_{k/A}\simeq k[1]$，这里 $[1]$ 是上同调约定中的悬挂。几何上它是原点嵌入 $\mathbb A_k^1$ 的相对余切复形。

## 34.5 Formal moduli problems

**定义 34.16.** 设 $k$ 为特征零域。记 $\operatorname{Art}_k$ 为带增广 $A\to k$ 的连通 $E_\infty$-$k$ 代数中满足如下条件者组成的全子范畴：$\pi_0A$ 是剩余域为 $k$ 的局部 Artin 环，$\bigoplus_i\pi_iA$ 是有限维 $k$-向量空间。也可用非正上同调的交换 dg $k$-代数模型。形式模问题（formal moduli problem）是函子

$$
F:\operatorname{Art}_k\to\mathcal S
$$

满足 $F(k)\simeq *$，且对 $\operatorname{Art}_k$ 中的同伦拉回 $A'\times_A B$，当 $A'\to A$ 与 $B\to A$ 都在 $\pi_0$ 上满射时，自然比较

$$
F(A'\times_AB)\longrightarrow F(A')\times_{F(A)}F(B)
$$

是等价。这是 Schlessinger 条件的一种等价表述，见 [Lurie，*DAG X*，Propositions 1.1.11 与 1.1.19](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf)。

**外部输入定理 34.17（Lurie–Pridham）.** 设 $k$ 为特征零域。定义 34.16 的形式模问题组成的 $\infty$-范畴与 dg Lie $k$-代数在拟同构处的局部化等价。这里 dg Lie 代数可以无界。对应于 $F$ 的 dg Lie 代数，其底层复形给出 $T_F[-1]$，其中切谱 $T_F$ 的第 $n$ 个空间为 $F(k\oplus k[n])$（$n\ge0$）。见 [Lurie，*DAG X*，Theorem 2.0.2](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf#page=31)。

**原点的形式邻域.** 令 $F(A)$ 为 $\mathbb A^1_k(A)\to\mathbb A^1_k(k)$ 在原点的纤维。因为 $k[x]$ 是由一个零次生成元自由生成的交换 $k$-代数，向 $A$ 的代数映射空间是 $\Omega^\infty A$。故

$$
F(A)\simeq\Omega^\infty\operatorname{fib}(A\to k),
$$

其中纤维取在 $k$-模中。这个公式保持定义 34.16 的拉回，并在 $A=k$ 时可缩。对普通对偶数环 $A=k[\epsilon]/(\epsilon^2)$，其元素由坐标取值 $x\mapsto a\epsilon$（$a\in k$）给出。一般地，$F(k\oplus k[n])\simeq\Omega^\infty k[n]$，所以切谱是 $k$，与 §34.4 中 $k[x]$ 的余切复形在原点的对偶一致。

**命题 34.18.** 设 $X$ 是 $k$ 上的导出栈，具有相对余切复形 $L_{X/k}$。若 $k$-点 $x$ 处的 $x^*L_{X/k}$ 完美，则相对切复形由其对偶给出：

$$
T_xX:=\underline{\operatorname{RHom}}_k(x^*L_{X/k},k)\in\operatorname{Mod}_k.
$$

**证明.** 对连通 $k$-模 $M$，点 $x$ 的一阶变形空间是 $X(k\oplus M)\to X(k)$ 在 $x$ 处的同伦纤维，映射由增广诱导。相对余切复形的表示性给出变形空间

$$
\operatorname{Map}_{\operatorname{Mod}_k}(x^*L_{X/k},M).
$$

完美性给出 $x^*L_{X/k}$ 的对偶对象 $T_xX$，以及自然等价

$$
\operatorname{Map}_{\operatorname{Mod}_k}(x^*L_{X/k},M)
\simeq
\Omega^\infty(T_xX\otimes_kM).
$$

因此 $T_xX$ 线性控制这些一阶变形。一般的 $x^*L_{X/k}$ 仍可取内部导出对偶，要用张量公式计算全部导子空间需有可对偶性。$\square$

## 34.6 IndCoh 与奇异支撑入口

**定义 34.19.** 对特征零域 $k$ 上有限型的导出概形 $X$，记 $\operatorname{Coh}(X)$ 为有界且上同调相干的复形所成的范畴，并令 $\operatorname{IndCoh}(X)=\operatorname{Ind}(\operatorname{Coh}(X))$。若 $X$ 光滑，$\operatorname{Coh}(X)=\operatorname{Perf}(X)$，于是这一定义给出与 $\operatorname{QCoh}(X)$ 的等价。奇异情形保留一般有界相干复形，使其成为 $\operatorname{IndCoh}(X)$ 的紧对象。

**外部输入定理 34.20.** 在定义 34.19 的基域口径下，若 $X$ 拟光滑，即 $L_{X/k}$ 是 Tor 振幅在 $[-1,0]$ 的完美复形，记 $X_{\mathrm{cl}}$ 为经典截断，$T_X$ 为 $L_{X/k}$ 的对偶。奇异性空间是经典概形

$$
\operatorname{Sing}(X)=\operatorname{Spec}_{X_{\mathrm{cl}}}
\operatorname{Sym}_{\mathcal O_{X_{\mathrm{cl}}}}\bigl(H^1(T_X)\bigr).
$$

给定其中锥形闭子集 $\mathcal N$，有奇异支撑包含在 $\mathcal N$ 中的全子范畴 $\operatorname{IndCoh}_{\mathcal N}(X)$。取零截面时得到 $\operatorname{QCoh}(X)$ 在 $\operatorname{IndCoh}(X)$ 中的标准全忠实像。见 [Arinkin–Gaitsgory，§2.3、Theorem 4.2.6 与 §4.5.11](https://arxiv.org/abs/1201.6343)。该文也给出拟光滑 Artin 栈的版本。

**注 34.21.** 光滑 $X$ 的 $H^1(T_X)$ 为零，故此时整个 $\operatorname{Sing}(X)$ 就是零截面。对奇异 $X$，非零方向给出了按奇异支撑限制对象的条件。

## 34.7 仿射计算与一阶形式后果

**命题 34.22（仿射拉回）.** 给定 connective $E_\infty$-rings 的图形

$$
B\to A,\qquad B\to C,
$$

在 $\operatorname{dAff}$ 中有自然等价

$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C
\simeq
\operatorname{Spec}(A\otimes_B C).
$$

**证明.** 对任意测试对象 $\operatorname{Spec}T$，由反范畴定义与 $\operatorname{CAlg}^{cn}$ 中张量积的推出泛性质，

$$
\begin{aligned}
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}T,\operatorname{Spec}(A\otimes_BC))
&\simeq\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A\otimes_BC,T)\\
&\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,T)
\times_{\operatorname{Map}_{\operatorname{CAlg}^{cn}}(B,T)}
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(C,T).
\end{aligned}
$$

右端正是从 $\operatorname{Spec}T$ 到拉回

$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C
$$

的映射空间。由 $\infty$-Yoneda 引理得到结论。$\square$

对 34.15 后的 $A=k[x]\to k$，用两项自由 $A$-模分解 $[A\xrightarrow{x}A]$ 计算 $k\otimes_A^{\mathbf L}k$ 的底层复形。张量后微分为零，所以 $\pi_0$ 与 $\pi_1$ 各为 $k$。在经典交点只取环的 $\pi_0$，导出拉回还记录 $\operatorname{Tor}^{k[x]}_1(k,k)$。

**命题 34.23.** 对映射 $A\to B$，$L_{B/A}\simeq0$ 当且仅当对所有 $B$-module $M$，导子空间 $\operatorname{Der}_A(B,M)$ 可缩。

**证明.** 由定义 34.14，

$$
\operatorname{Der}_A(B,M)\simeq
\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M).
$$

若 $L_{B/A}\simeq0$，则右侧为从零对象到 $M$ 的映射空间，故可缩。反过来，若这些映射空间对所有 $M$ 可缩，则 $L_{B/A}$ 与零对象表示同一函子；由稳定 $\infty$-范畴的 Yoneda 判别，$L_{B/A}\simeq0$。$\square$

**命题 34.24（切映射的形式来源）.** 设 $f:X\to Y$ 为域 $k$ 上具有相对余切复形的导出栈之间的态射，$x$ 是 $X$ 的 $k$-点，$y=f\circ x$，且 $x^*L_{X/k}$ 与 $y^*L_{Y/k}$ 完美。相对余切复形的函子性给出映射

$$
x^*f^*L_{Y/k}\simeq y^*L_{Y/k}\to x^*L_{X/k},
$$

取线性对偶得到切复形映射

$$
T_xX\to T_yY.
$$

**证明.** 对任意连通 $k$-模 $M$，$x$ 的提升 $\widetilde x:\operatorname{Spec}(k\oplus M)\to X$ 与 $f$ 复合，给出 $y$ 的提升 $f\circ\widetilde x$。因此变形空间的自然映射从 $X$ 一侧到 $Y$ 一侧。由相对余切复形的表示性，它是由 $y^*L_{Y/k}\to x^*L_{X/k}$ 预复合诱导的。对这个 $k$-模映射取内部 Hom 到 $k$，得到 $T_xX\to T_yY$。$\square$

## 34.8 保留交点与变形的高阶信息

同一个闭嵌入产生两项计算：仿射拉回在环侧是导出张量，平方零提升则由相对余切复形表示。把提升测试在整个 $\operatorname{Art}_k$ 上，才进入 34.17 的形式模问题。

## 练习

[查看本章题解](SOLUTIONS.md#第三十四章)

<div data-mb-exercise="ct-34-1">

**练习 34.1.** 列出派生交换环的三个常用模型。

</div>

<div data-mb-exercise="ct-34-2">

**练习 34.2.** 定义 derived affine scheme。

</div>

<div data-mb-exercise="ct-34-3">

**练习 34.3.** 证明普通仿射概形嵌入派生仿射概形。

</div>

<div data-mb-exercise="ct-34-4">

**练习 34.4.** 定义 prestack 与 derived stack。

</div>

<div data-mb-exercise="ct-34-5">

**练习 34.5.** 证明派生仿射对象的映射空间公式。

</div>

<div data-mb-exercise="ct-34-6">

**练习 34.6.** 定义 $\operatorname{QCoh}(\operatorname{Spec}A)$。

</div>

<div data-mb-exercise="ct-34-7">

**练习 34.7.** 说明 $\operatorname{QCoh}(X)$ 如何由仿射图形极限定义。

</div>

<div data-mb-exercise="ct-34-8">

**练习 34.8.** 证明 $X=\operatorname{Spec}A$ 时 $\operatorname{QCoh}(X)\simeq\operatorname{Mod}_A$。

</div>

<div data-mb-exercise="ct-34-9">

**练习 34.9.** 定义 cotangent complex 的表示性。

</div>

<div data-mb-exercise="ct-34-10">

**练习 34.10.** 证明余切复形的传递三角。用它计算特征零基域 $k$ 上由 $x\mapsto0$ 给出的 $L_{k/k[x]}$。

</div>

<div data-mb-exercise="ct-34-11">

**练习 34.11.** 定义 formal moduli problem。

</div>

<div data-mb-exercise="ct-34-12">

**练习 34.12.** 陈述 Lurie-Pridham 定理。

</div>

<div data-mb-exercise="ct-34-13">

**练习 34.13.** 说明点处切复形如何由 cotangent complex 对偶给出。

</div>

<div data-mb-exercise="ct-34-14">

**练习 34.14.** 比较 $\operatorname{QCoh}$ 与 $\operatorname{IndCoh}$ 的用途。

</div>

<div data-mb-exercise="ct-34-15">

**练习 34.15.** 证明派生仿射对象的拉回公式
$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C\simeq\operatorname{Spec}(A\otimes_BC).
$$

</div>

<div data-mb-exercise="ct-34-16">

**练习 34.16.** 证明 $L_{B/A}\simeq0$ 等价于所有 $A$-线性导子空间 $\operatorname{Der}_A(B,M)$ 可缩。

</div>

<div data-mb-exercise="ct-34-17">

**练习 34.17.** 说明态射 $X\to Y$ 如何诱导点处切复形的映射。

</div>
