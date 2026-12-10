# 第三十五章：Barr-Beck-Lurie 单子性、余单子下降与 descent

[第二十一章](21_higher_topos_theory.md)用 Čech 神经重建截面空间。本章把每一级的取值换成范畴，问覆盖上的对象与相容态射何时都来自整体。模的拉回通常作为 $f^*\dashv f_*$ 的左伴随使用，相关结构是余单子 $f^*f_*$。先把[第七章](07_monads_and_algebras.md)的单子放入 $\infty$-范畴，再用 $k\to k\times k$ 写出具体的下降数据。

## 35.1 $\infty$-范畴中的 monad

**定义 35.1.** 设 $C$ 为 $\infty$-范畴。Monad 是幺半 $\infty$-范畴 $\operatorname{Fun}(C,C)$（乘法为函子复合）中的结合代数对象。展开后，它含函子 $T:C\to C$、单位

$$
\eta:\operatorname{id}_C\to T
$$

和乘法

$$
\mu:T^2\to T
$$

以及所有高阶结合与单位相干。只给出 $\eta,\mu$ 而不指定这些相干数据，不能在任意 $\infty$-范畴中完整定义 monad。

**定义 35.2.** $T$-algebra 是对象 $X\in C$ 连同作用

$$
TX\to X
$$

并满足相干结合律和单位律。$T$-algebras 组成的 $\infty$-范畴记作

$$
\operatorname{Alg}_T(C).
$$

**命题 35.3.** 若 $F:C\rightleftarrows D:G$ 是伴随，则 $T=GF$ 是 $C$ 上的 monad。

**证明.** 单位 $\eta:\operatorname{id}_C\to GF$ 是伴随单位。乘法

$$
GFGF\xrightarrow{G\varepsilon F}GF
$$

由伴随余单位 $\varepsilon:FG\to\operatorname{id}_D$ 给出。单位律来自三角恒等式，结合性来自余单位的自然性，二者沿用伴随的相干数据。$\square$

**定义 35.4.** 伴随 $F\dashv G$ 的 comparison functor 为

$$
K:D\to\operatorname{Alg}_{GF}(C),
$$

把 $Y\in D$ 送到 $GY$，其 $GF$-作用由

$$
GFGY\xrightarrow{G\varepsilon_Y}GY
$$

给出。

## 35.2 Split simplicial objects 与几何实现

**定义 35.5.** $C$ 中的 augmented simplicial object 是函子

$$
X_\bullet:\Delta_+^{op}\to C
$$

其中 $\Delta_+$ 包含增广对象 $[-1]$。记增广目标为 $X_{-1}$。

**定义 35.6.** 增广单纯对象称为分裂（split），若存在相干的额外退化 $s_{-1}:X_n\to X_{n+1}$（$n\ge-1$）。在普通范畴中，这些退化例如满足 $d_0s_{-1}=\operatorname{id}$、$d_{i+1}s_{-1}=s_{-1}d_i$，并与原有退化相容。它们给出到增广项的收缩。

给定函子 $G:D\to C$，$D$ 中单纯对象 $Y_\bullet$ 称为 $G$-split，若 $G(Y_\bullet)$ 可扩张为 $C$ 中的 split augmented simplicial object。

**外部输入定理 35.7.** 若 $X_\bullet\to X_{-1}$ 是分裂增广单纯对象，则几何实现存在，且自然映射

$$
|X_\bullet|\to X_{-1}
$$

为等价。任意函子都保持给定的分裂数据，因此也保持这个余极限。见 [Lurie，*Higher Algebra*，Remarks 4.7.2.3–4.7.2.4](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

第二十一章的满射 $p:\{a,b,c\}\to\{0,1\}$ 有截面 $s(0)=a,\ s(1)=c$。在其 Čech 神经的一个元组前插入 $s(p(u_0))$，即令 $s_{-1}(u_0,\ldots,u_n)=(s(p(u_0)),u_0,\ldots,u_n)$。删去这一项恢复原元组，删去或重复其他项与插在最前面相容；再次插入也等于重复最前项。第 $-1$ 层的额外退化是 $s$。因此这给出分裂数据，定理 35.7 可直接用在这个神经上。

## 35.3 Barr-Beck-Lurie 单子性定理

**外部输入定理 35.8（Barr–Beck–Lurie）.** 设 $F:C\rightleftarrows D:G$ 且 $F\dashv G$。比较函子 $D\to\operatorname{Alg}_{GF}(C)$ 是等价，当且仅当下列条件同时满足。

1. 右伴随 $G$ 保守。
2. $D$ 有所有 $G$-分裂单纯对象的几何实现，而且 $G$ 保持这些几何实现。

此时称 $G$ 为单子性的（monadic）。定理只要求上面的分裂类。见 [Lurie，*Higher Algebra*，Theorem 4.7.3.5](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

**命题 35.9.** 若 $G$ monadic，则 $G$ 保守。

**证明.** 单子性把 $G$ 识别为遗忘函子 $\operatorname{Alg}_T(C)\to C$。若代数态射的底层映射是等价，沿它运输代数作用及相干数据，得到一个逆向的代数等价。因而遗忘函子反映等价。$\square$

**例子 35.10.** 环谱 $A$ 的模范畴 $\operatorname{Mod}_A$ 在 $\mathbf{Sp}$ 上 monadic：遗忘函子

$$
\operatorname{Mod}_A\to\mathbf{Sp}
$$

对应 monad $A\otimes-$。

**证明.** 自由-遗忘伴随为

$$
A\otimes-:\mathbf{Sp}\rightleftarrows\operatorname{Mod}_A:U.
$$

复合 monad 是 $A\otimes-$。模对象正是该 monad 的代数。保守性和几何实现保持性在谱模范畴中由底层谱逐点计算给出。$\square$

## 35.4 Comonadic descent

**定义 35.11.** 对伴随 $F:C\rightleftarrows D:G$，余单子为 $FG:D\to D$。若 comparison functor

$$
C\to\operatorname{Coalg}_{FG}(D)
$$

是等价，则称 $F$ comonadic。

**外部输入定理 35.12（余单子版 Barr–Beck–Lurie）.** 对 $F\dashv G$，左伴随 $F:C\to D$ 具有余单子性，当且仅当 $F$ 保守，且 $C$ 有所有 $F$-分裂余单纯对象的全化并由 $F$ 保持。这里 $F$-分裂是对偶地指应用 $F$ 后可补成有额外余退化的分裂余增广余单纯对象。

**定义 35.13.** 设反变系数系统 $\mathcal D$ 把几何对象送到 $\infty$-范畴，把几何映射送到拉回函子。对 $f:U\to X$，取[定义 21.D](21_higher_topos_theory.md)的 Čech 神经 $U_\bullet\to X$。称 $\mathcal D$ 对 $f$ 满足 Čech 下降，若典范限制函子

$$
\mathcal D(X)\longrightarrow\operatorname{Tot}\bigl(\mathcal D(U_\bullet)\bigr)
$$

是等价。右侧在 $\mathbf{Cat}_\infty$ 中取极限，所以同时记录局部对象、重叠上的相容等价及更高相干，也重建这些数据之间的映射空间。

**命题 35.14.** 写 $D^{-1}=\mathcal D(X)$、$D^n=\mathcal D(U_n)$，得到增广余单纯图形 $D^\bullet$。假设 $f^*:D^{-1}\to D^0$ 具有余单子性，并满足以下 Beck–Chevalley 条件。对每个 $\alpha:[m]\to[n]$（包括增广），记 $\alpha^+$ 为在最前面添一个顶点并把它送到添出的顶点所得的映射。第零余面 $d^0:D^j\to D^{j+1}$ 有右伴随 $r_j$，且由 $\alpha,\alpha^+$ 与 $d^0$ 所成的自然方块诱导的右伴随 mate

$$
D^\bullet(\alpha)r_m\longrightarrow r_nD^\bullet(\alpha^+)
$$

是等价。在这些条件下，典范限制给出

$$
\mathcal D(X)\simeq\operatorname{Tot}\mathcal D(U_\bullet).
$$

**证明.** 由 35.12，$f^*$ 具备保守性及所需分裂全化的存在和保持性。再由 [Lurie，*Higher Algebra*，Corollary 4.7.5.3](https://www.math.ias.edu/~lurie/papers/HA.pdf) 的对偶结论，带增广图形的 Beck–Chevalley 条件给出上述等价。在二重交上，若 $p_1,p_2:U\times_XU\to U$ 是第一、第二投影，则该条件给出 $f^*f_*\simeq p_{2,*}p_1^*$。于是余代数的结构箭头 $M\to f^*f_*M$ 伴随为重叠上的 $p_2^*M\to p_1^*M$。更高方块负责把这种关系与各层的相干性联结起来。$\square$

## 35.5 有效下降与忠实平坦下降

**外部输入定理 35.15.** 若 $f:U\to X$ 是 quasi-compact quasi-separated schemes 的 fpqc 覆盖，则 quasi-coherent complexes 满足 faithfully flat descent：

$$
\operatorname{QCoh}(X)\simeq\operatorname{Tot}\operatorname{QCoh}(U_\bullet).
$$

对 connective $E_\infty$-rings 的 faithfully flat 映射 $A\to B$，相应仿射陈述以导出张量幂 $B^{\otimes_A(n+1)}$ 形成的 Amitsur 图形表示。忠实平坦性要求 $\pi_0A\to\pi_0B$ 忠实平坦，且 $\pi_*A\otimes_{\pi_0A}\pi_0B\simeq\pi_*B$。这里用的是模范畴的平坦下降，见 [Lurie，*Spectral Schemes*，Definition 5.2、Theorem 6.1 与 Corollary 6.13](https://www.math.ias.edu/~lurie/papers/DAG-VII.pdf)。对概形，可先对 $X$ 取仿射开覆盖。在每个仿射开上，覆盖的原像拟紧，可用有限个仿射开加细，其不交并给出一个忠实平坦的仿射覆盖。再用准凝聚复形的 Zariski 粘合比较加细的各级数据。

**命题 35.16.** 若 $A\to B$ 是普通交换环的忠实平坦映射，则 $A$-模范畴等价于带 Čech 下降数据的 $B$-模范畴。

**证明.** 将 35.15 的仿射下降限制到零次。若局部项是 $B$-模 $M$，第 $n$ 层的项等价于沿任一顶点 $[0]\to[n]$ 对 $M$ 延拓标量。这样的环映射 $B\to B^{\otimes_A(n+1)}$ 是平坦的，所以各级项都集中在零次。这些项之间的映射空间离散，下降数据便是 $M$ 在 $B\otimes_AB$ 上两个拉回之间的同构，满足三重张量上的复合相容性，态射则与这些同构交换。反过来，由 35.15 恢复的 $A$-复形经忠实平坦延拓集中在零次。平坦性给出 $H^i(N\otimes_A^{\mathbf L} B)\cong H^i(N)\otimes_A B$，忠实性检测 $i\ne 0$ 时的消失，故 $N$ 也是零次的模。普通代数中的直接证明见 [Stacks Project，Tag 023N](https://stacks.math.columbia.edu/tag/023N)。$\square$

取域 $k$，令 $B=k\times k$，$k\to B$ 为对角映射。由两个正交幂等元分解，$B$-模是向量空间对 $(M_0,M_1)$，且 $B^{\otimes_k(n+1)}\cong k^{\{0,1\}^{n+1}}$。二重张量的 $(i,j)$ 分量要求一条同构 $g_{ij}:M_i\to M_j$，三重张量的 $(i,j,\ell)$ 分量要求 $g_{j\ell}g_{ij}=g_{i\ell}$。因此任意下降数据由一条同构 $g_{01}$ 决定，其余三条分别为两个恒等和 $g_{01}^{-1}$。取 $M_0$ 即可恢复全局 $k$-模。若两个下降数据间的态射分量为 $v_0,v_1$，则相容性写为 $v_1g_{01}=g'_{01}v_0$，因而 $v_1$ 也由 $v_0$ 唯一决定。

若沿第一投影 $k\times k\to k$ 延拓标量，只保留 $(M_0,M_1)$ 的第一分量。这条环映射是平坦的，因为 $k$ 是 $k\times k$ 的直和项，但延拓把 $0\to(0,k)$ 送成同构，失去保守性。这和第二十一章删掉 $c$ 一样，局部资料遗漏了一个分量。

## 35.6 单子性与下降的形式稳定性

**命题 35.17.** 伴随 $F:C\rightleftarrows D:G$ 的 comparison functor $K:D\to\operatorname{Alg}_{GF}(C)$ 满足

$$
U\circ K\simeq G,
$$

其中 $U:\operatorname{Alg}_{GF}(C)\to C$ 是遗忘函子。

**证明.** 按定义 35.4，$K(Y)$ 的底层对象就是 $GY$，其代数作用由 $G\varepsilon_Y$ 给出。因此遗忘代数结构后得到 $GY$。这对 $Y$ 自然，故 $U\circ K\simeq G$。$\square$

**命题 35.18（单子性在等价下不变）.** 设 $E:D'\simeq D$ 为 $\infty$-范畴等价。若 $G:D\to C$ monadic，则 $G\circ E:D'\to C$ monadic。

**证明.** 取 $G$ 的左伴随 $F$。则 $G\circ E$ 的左伴随为 $E^{-1}\circ F$。二者产生的 monad 都等价于 $GF$。Comparison functor

$$
D'\to\operatorname{Alg}_{GF}(C)
$$

等于 $E$ 后接 $D\simeq\operatorname{Alg}_{GF}(C)$ 的 comparison equivalence，因此是等价。故 $G\circ E$ monadic。$\square$

**命题 35.19.** 恒等覆盖的 Cech descent 是恒等命题：若 $f=\operatorname{id}_X$，则

$$
\mathcal D(X)\simeq\lim_{[n]\in\Delta}\mathcal D(X).
$$

**证明.** 恒等态射的 Čech nerve 是常值单纯对象 $X_\bullet=X$，其像为常值余单纯 $\infty$-范畴。指标范畴 $\Delta$ 有终对象 $[0]$，所以其 nerve 的群胚化可缩。按映射空间的极限泛性质，常值图形的极限等价于其常值项。$\square$

在[第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md)，切片之间的拉回是后复合的右伴随，因此那里的有效下降用单子性判别。拉回在伴随中的位置决定重建使用单子还是余单子。

## 练习

[查看本章题解](SOLUTIONS.md#第三十五章)

<div data-mb-exercise="ct-35-1">

**练习 35.1.** 定义 $\infty$-范畴中的 monad。

</div>

<div data-mb-exercise="ct-35-2">

**练习 35.2.** 说明伴随 $F\dashv G$ 如何产生 monad $GF$。

</div>

<div data-mb-exercise="ct-35-3">

**练习 35.3.** 定义 comparison functor。

</div>

<div data-mb-exercise="ct-35-4">

**练习 35.4.** 定义 split augmented simplicial object。

</div>

<div data-mb-exercise="ct-35-5">

**练习 35.5.** 证明 split augmented simplicial object 的几何实现等价于增广目标。

</div>

<div data-mb-exercise="ct-35-6">

**练习 35.6.** 陈述 Barr-Beck-Lurie 单子性定理。

</div>

<div data-mb-exercise="ct-35-7">

**练习 35.7.** 证明 monadic 遗忘函子保守。

</div>

<div data-mb-exercise="ct-35-8">

**练习 35.8.** 说明 $\operatorname{Mod}_A\to\mathbf{Sp}$ 对应 monad $A\otimes-$。

</div>

<div data-mb-exercise="ct-35-9">

**练习 35.9.** 定义 comonadic functor。

</div>

<div data-mb-exercise="ct-35-10">

**练习 35.10.** 定义 Cech nerve 和 descent data。

</div>

<div data-mb-exercise="ct-35-11">

**练习 35.11.** 在命题 35.14 的 Beck–Chevalley 条件下，说明余单子性为何给出 Čech 下降，并将 $f^*f_*$ 写成二重交上的拉回与直接像的复合。

</div>

<div data-mb-exercise="ct-35-12">

**练习 35.12.** 设 $k$ 为域，对角映射 $k\to k\times k$ 忠实平坦。写出一份模的下降数据，并说明它的对象与态射分别如何恢复。

</div>

<div data-mb-exercise="ct-35-13">

**练习 35.13.** 证明 comparison functor 与遗忘函子复合后等于右伴随。

</div>

<div data-mb-exercise="ct-35-14">

**练习 35.14.** 证明 monadicity 在源范畴等价替换下保持。

</div>

<div data-mb-exercise="ct-35-15">

**练习 35.15.** 证明恒等覆盖的 Cech descent 退化为恒等。

</div>
