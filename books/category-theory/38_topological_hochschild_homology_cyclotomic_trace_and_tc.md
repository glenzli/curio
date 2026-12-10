# 第三十八章：Topological Hochschild homology、cyclotomic trace 与 $TC$

第三十章的 $THH$ 把 Verdier 局部化送到谱的纤维序列。要进一步和 $K$-理论比较，需要用到 $THH$ 的圆作用，以及每个素数的 cyclotomic Frobenius。本章由这些数据写出 $TC$，并说明相对比较与有限系数各自需要什么条件。

## 38.1 $THH$ 作为谱值 trace

**定义 38.1.** 对小稳定幂等完备 $\infty$-范畴 $C$，topological Hochschild homology $THH(C)$ 是 $C$ 的谱值 Hochschild trace。若 $C=\operatorname{Perf}(R)$，也写作 $THH(R)$。

**例子 38.2.** 对 $E_1$-ring spectrum $R$，$THH(R)$ 可由 cyclic bar construction 计算：

$$
[n]\mapsto R^{\wedge(n+1)}.
$$

这里张量是在球谱上取的 smash product。面映射使用乘法，其中最后一个面把末项与首项相乘，退化映射插入单位。其几何实现给出 $THH(R)$。

**命题 38.3.** $THH$ 对 Morita equivalence 不变。

**证明.** $THH(C)$ 是稳定 Morita $(\infty,2)$-范畴中恒等 bimodule 的 trace。Morita equivalence 识别对象的双模 endomorphism theory 和恒等 bimodule，因此识别 trace。对 $R$ 与 $S$，若 $\operatorname{Perf}(R)\simeq\operatorname{Perf}(S)$，则 $THH(R)\simeq THH(S)$。$\square$

**外部输入定理 38.4.** $THH$ 是 localizing invariant：exact sequence

$$
A\to B\to C
$$

给出谱纤维序列

$$
THH(A)\to THH(B)\to THH(C).
$$

该纤维序列也可在 cyclotomic spectra 中读取：定理 38.7 给出正合函子上的自然提升，忘到谱是正合且保守的，故可在底层谱上检验该方块是余纤维方块。[Blumberg–Gepner–Tabuada，§10.1](https://arxiv.org/abs/1001.2282) [Nikolaus–Scholze，推论 II.1.6](https://arxiv.org/abs/1707.01799)

## 38.2 圆作用与 cyclotomic structure

**定义 38.5.** 设 $\mathbb T=S^1$。带圆作用的谱是函子

$$
B\mathbb T\to\mathbf{Sp}.
$$

由 cyclic bar construction 的循环对称性，$THH(C)$ 自然带 $\mathbb T$-作用。

**定义 38.6.** Cyclotomic spectrum 是带 $\mathbb T$-作用的谱 $X$，并对每个素数 $p$ 配有 Frobenius 型结构映射

$$
\varphi_p:X\to X^{tC_p}
$$

这里有限群 Tate 构造 $X^{tC_p}$ 是范数 $X_{hC_p}\to X^{hC_p}$ 的余纤维。它带有剩余 $\mathbb T/C_p$ 作用。沿 $\mathbb T\xrightarrow{\sim}\mathbb T/C_p$ 拉回这个作用，其中箭头是 $[z]\mapsto z^p$ 的逆，再要求 $\varphi_p$ 为 $\mathbb T$-等变映射。[Nikolaus–Scholze，定义 II.1.1](https://arxiv.org/abs/1707.01799)

**外部输入定理 38.7.** 对每个小稳定幂等完备 $\infty$-范畴 $C$，$THH(C)$ 自然提升为 cyclotomic spectrum；该提升对 exact functors 自然。

**命题 38.8.** 忘却 cyclotomic 结构后，$THH(C)$ 仍保留圆作用。

**证明.** Cyclotomic spectrum 的数据包含带 $\mathbb T$-作用的底层谱以及额外 Frobenius 映射。忘却额外 Frobenius 数据即得到带圆作用谱。$\square$

## 38.3 $TC$ 的定义形式

**定义 38.9.** 对带圆作用的谱 $X$，记

$$
TC^-(X)=X^{h\mathbb T},\qquad TP(X)=X^{t\mathbb T}.
$$

对 cyclotomic spectrum $X$，$TC(X)$ 是从带标准 cyclotomic 结构的球谱到 $X$ 的映射谱。其整系数公式为

$$
TC(X)\simeq\operatorname{fib}\left(
X^{h\mathbb T}
\xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
\prod_{p\text{ prime}}(X^{tC_p})^{h(\mathbb T/C_p)}
\right).
$$

第一条映射由 $\varphi_p$ 取同伦不动点得到。第二条 $\operatorname{can}_p$ 先用 $X^{h\mathbb T}\simeq (X^{hC_p})^{h(\mathbb T/C_p)}$，再施以 $X^{hC_p}\to X^{tC_p}$。这是对所有素数同时施加 Frobenius 相容条件。[Nikolaus–Scholze，命题 II.1.9](https://arxiv.org/abs/1707.01799)

若 $X$ 的底层谱下有界，则 Tate-orbit 识别在 $p$-完成后将该素数所在的靶项识别为 $TP(X)^\wedge_p$，并得到

$$
TC(X)^\wedge_p\simeq\operatorname{fib}\left(
TC^-(X)^\wedge_p\xrightarrow{\varphi_p^{h\mathbb T}-\operatorname{can}_p}
TP(X)^\wedge_p
\right)
$$

这里的两条映射使用上面的同伦不动点和比较映射。若还比较经典 genuine cyclotomic 谱与 Nikolaus–Scholze 的模型，也须保留底层谱下有界的假设。[Nikolaus–Scholze，定理 II.3.8 与备注 II.4.3](https://arxiv.org/abs/1707.01799)

**定义 38.10.** 对小稳定 $\infty$-范畴 $C$，定义

$$
TC(C)=TC(THH(C)).
$$

**命题 38.11.** 若 $THH(C)\simeq THH(D)$ 作为 cyclotomic spectra，则 $TC(C)\simeq TC(D)$。

**证明.** $TC$ 是 cyclotomic spectra 上的函子。等价对象在任意 $\infty$-范畴值函子下送为等价对象，故结论成立。$\square$

## 38.4 Cyclotomic trace

**外部输入定理 38.12（cyclotomic trace）.** 记 $K$ 为连通代数 $K$-理论。存在自然变换

$$
\operatorname{tr}_{cycl}:K(C)\to TC(C)
$$

从代数 $K$-理论到 topological cyclic homology，称为 cyclotomic trace。它对正合函子自然，并与 Morita 等价相容。该 trace 也有非连通 $K$-理论的扩张。[Blumberg–Gepner–Tabuada，§10](https://arxiv.org/abs/1001.2282)

**定义 38.13.** Dennis trace 是自然变换

$$
K(C)\to THH(C),
$$

它是 cyclotomic trace 与典范映射 $TC(C)\to THH(C)^{h\mathbb T}\to THH(C)$ 的复合。第一步忘掉 Frobenius 相容性，第二步忘掉圆作用。

**命题 38.14.** 若 $C\simeq D$ Morita equivalent，则 cyclotomic trace 的方块

$$
\begin{array}{c}
K(C)\to TC(C)\\
\downarrow\quad\downarrow\\
K(D)\to TC(D)
\end{array}
$$

交换且竖箭头为等价。

**证明.** $K$ 与 $TC$ 都是 Morita invariant，cyclotomic trace 对 exact/Morita functors 自然。因此 Morita equivalence 诱导两侧等价，自然性给出交换方块。$\square$

## 38.5 Dundas-Goodwillie-McCarthy 定理

**外部输入定理 38.15（Dundas-Goodwillie-McCarthy）.** 设 $A\to B$ 是 connective $E_1$-环谱的映射，且 $\pi_0(A)\to\pi_0(B)$ 是满射，其核理想的某个幂为零。相对 cyclotomic trace 给出整系数等价

$$
\operatorname{fib}(K(A)\to K(B))
\simeq
\operatorname{fib}(TC(A)\to TC(B)).
$$

因此对每个素数 $p$，两个相对谱的 $p$-完成也等价。例如第二十七章的 $k[\epsilon]/(\epsilon^2)\to k$ 的核平方为零，满足此比较的假设。[Dundas–Goodwillie–McCarthy，*The Local Structure of Algebraic K-Theory*](https://link.springer.com/book/10.1007/978-1-4471-4393-2) [Clausen–Mathew–Morrow，定理 1.2 及其注脚](https://arxiv.org/abs/1803.10897)

**命题 38.16.** 在定理 38.15 的假设下，若能计算 $TC(A)\to TC(B)$ 的纤维，则可计算相对 $K$-理论的 $p$-完成。

**证明.** 先取相对谱的纤维，再作谱的 $p$-完成。右侧的计算给出 $\pi_j(K(A,B)^\wedge_p)$；若由 $\lim_r K(A,B)/p^r$ 计算这个谱，逐次同伦群须用 Milnor 短正合列，可能有 $\lim^1$ 项。$\square$

## 38.6 Trace methods 的范畴论意义

**命题 38.17.** $TC$ 把定义 30.1 的精确序列送为谱的纤维序列。对于一般小稳定范畴，它可能不保持滤过余极限。

**证明.** 由定理 38.4，精确序列在 cyclotomic spectra 中给出纤维序列。从固定对象出发的映射谱保持极限，因此 $TC$ 保持该纤维序列。普通 $TC$ 不保持所有滤过余极限，因而缺少定义 30.10 的另一条公理。$\square$ [Blumberg–Gepner–Tabuada，定理 1.12 后的说明](https://arxiv.org/abs/1001.2282)

**注 38.18.** 在底层谱的负次同伦群全为零的 cyclotomic spectra 中，有限系数函子 $X\mapsto TC(X)/p$ 保持小余极限。特别地，它在 connective $E_1$-环谱上保持滤过余极限。这里 $/p$ 指乘以 $p$ 的余纤维。用 $TC(-)^\wedge_p$ 时还要取 $r$ 上的逆极限，因而不能直接套用这条有限系数结论。[Clausen–Mathew–Morrow，定理 2.7 与推论 2.15](https://arxiv.org/abs/1803.10897)

## 38.7 相对 trace 与形式后果

**定义 38.19.** 对 exact functor $F:C\to D$，定义相对 $K$-理论和相对 $TC$ 为纤维

$$
K(C,D)=\operatorname{fib}(K(C)\to K(D)),
\qquad
TC(C,D)=\operatorname{fib}(TC(C)\to TC(D)).
$$

**命题 38.20.** Cyclotomic trace 自然诱导相对 trace

$$
K(C,D)\to TC(C,D).
$$

**证明.** 自然变换 $K\to TC$ 给出交换方块

$$
\begin{array}{c}
K(C)\to K(D)\\
\downarrow\quad\downarrow\\
TC(C)\to TC(D).
\end{array}
$$

稳定 $\infty$-范畴中，交换方块诱导纤维之间的自然映射。因此得到

$$
\operatorname{fib}(K(C)\to K(D))\to
\operatorname{fib}(TC(C)\to TC(D)).
$$

这就是相对 cyclotomic trace。$\square$

**命题 38.21.** 若 $A\to B\to C$ 是 small stable idempotent-complete $\infty$-categories 的 exact sequence 且 $THH(A)\simeq0$，则

$$
THH(B)\simeq THH(C).
$$

若 $THH(C)\simeq0$，则 $THH(A)\simeq THH(B)$。

**证明.** 由外部输入定理 38.4，有纤维序列

$$
THH(A)\to THH(B)\to THH(C).
$$

在稳定范畴中，纤维为零的态射是等价，所以 $THH(A)\simeq0$ 蕴含 $THH(B)\to THH(C)$ 为等价。若 $THH(C)\simeq0$，则 $THH(B)\to0$ 的纤维为 $THH(B)$，而该纤维等价于 $THH(A)$，故 $THH(A)\simeq THH(B)$。$\square$

**命题 38.22.** 若 $C\to D$ 与 $C'\to D'$ 是 Morita 等价的 exact functors，即有交换到同伦的方块并且 $C\simeq C'$、$D\simeq D'$ 均为 Morita equivalences，则相对 $K$-理论和相对 $TC$ 分别等价。

**证明.** $K$ 和 $TC$ 都对 Morita equivalence 不变。于是得到纤维序列之间的竖向等价方块

$$
K(C)\to K(D),\qquad K(C')\to K(D')
$$

以及对应的 $TC$ 方块。稳定范畴中，两个可比较态射的源和靶均为等价时，其纤维也等价。因此相对 $K$ 与相对 $TC$ 均被识别。$\square$

## 38.8 用局部化传递比较

若精确序列 $A\to B\to C$ 满足 $THH(A)\simeq0$，则命题 38.21 识别 $THH(B)\to THH(C)$。这是一个 cyclotomic 谱映射，而忘却函子反映等价，故 $TC(B)\to TC(C)$ 也是等价。这个应用只用一次有限的纤维构造，因此不需要把 $TC$ 与滤过余极限交换。

## 练习

[查看本章题解](SOLUTIONS.md#第三十八章)

<div data-mb-exercise="ct-38-1">

**练习 38.1.** 定义 $THH(C)$ 的 trace 口径。

</div>

<div data-mb-exercise="ct-38-2">

**练习 38.2.** 对 $E_1$-ring $R$ 写出 cyclic bar construction。

</div>

<div data-mb-exercise="ct-38-3">

**练习 38.3.** 证明 $THH$ 对 Morita equivalence 不变。

</div>

<div data-mb-exercise="ct-38-4">

**练习 38.4.** 说明 $THH$ 为什么有圆作用。

</div>

<div data-mb-exercise="ct-38-5">

**练习 38.5.** 写出 cyclotomic Frobenius 的方向与剩余作用，并说明 $X^{tC_p}$ 是哪条映射的余纤维。

</div>

<div data-mb-exercise="ct-38-6">

**练习 38.6.** 陈述 $THH$ 的 cyclotomic refinement。

</div>

<div data-mb-exercise="ct-38-7">

**练习 38.7.** 写出整系数的 $TC$ 纤维公式。说明底层谱下有界时，在 $p$-完成后它如何用 $TC^-$ 和 $TP$ 写出。

</div>

<div data-mb-exercise="ct-38-8">

**练习 38.8.** 证明 cyclotomic 等价诱导 $TC$ 等价。

</div>

<div data-mb-exercise="ct-38-9">

**练习 38.9.** 陈述 cyclotomic trace。

</div>

<div data-mb-exercise="ct-38-10">

**练习 38.10.** 说明 Dennis trace 与 cyclotomic trace 的关系。

</div>

<div data-mb-exercise="ct-38-11">

**练习 38.11.** 陈述 Dundas-Goodwillie-McCarthy 定理。

</div>

<div data-mb-exercise="ct-38-12">

**练习 38.12.** 解释 trace methods 的范畴论意义。

</div>

<div data-mb-exercise="ct-38-13">

**练习 38.13.** 定义相对 $K$-理论和相对 $TC$。

</div>

<div data-mb-exercise="ct-38-14">

**练习 38.14.** 证明 cyclotomic trace 诱导相对 trace $K(C,D)\to TC(C,D)$。

</div>

<div data-mb-exercise="ct-38-15">

**练习 38.15.** 证明 exact sequence 中 $THH(A)=0$ 时 $THH(B)\simeq THH(C)$。

</div>
