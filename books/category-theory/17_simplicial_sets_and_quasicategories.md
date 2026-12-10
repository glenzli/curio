# 第十七章：单纯集与 quasi-category

给定两条可复合的边 $x\to y\to z$，把它们补成一个三角形，就能指定第三边 $x\to z$ 以及见证复合的 $2$-单纯形。本章先定义“补三角形”所需的单纯集和角，再比较两种情形。普通范畴的 nerve 给出唯一填充，quasi-category 的内角公理只要求存在填充。最后用外角考察一条边何时有逆。

## 17.1 单纯形范畴

**定义 17.1.** 单纯形范畴（simplex category）$\Delta$ 定义如下：

- 对象是有限非空全序集
  $$
  [n]=\{0<1<\cdots<n\},\qquad n\geq 0.
  $$
- 态射 $[m]\to[n]$ 是保序映射，即函数 $\alpha:\{0,\dots,m\}\to\{0,\dots,n\}$ 满足
  $$
  i\leq j\Rightarrow \alpha(i)\leq\alpha(j).
  $$
- 复合是函数复合，恒等态射是恒等函数。

**命题 17.2.** $\Delta$ 是范畴。

**证明.** 保序映射的复合仍保序，恒等函数保序。函数复合满足结合律和单位律，因此 $\Delta$ 是范畴。$\square$

**定义 17.3.** 对 $n\ge1$、$0\leq i\leq n$，第 $i$ 个共面映射（coface）

$$
\delta^i:[n-1]\to[n]
$$

是唯一的严格递增且漏掉 $i$ 的保序单射。对 $n\ge0$、$0\leq i\leq n$，第 $i$ 个共退化映射（codegeneracy）

$$
\sigma^i:[n+1]\to[n]
$$

是唯一的保序满射，使得 $i$ 有两个原像。

这些映射生成 $\Delta$ 中的所有态射，并满足单纯恒等式；完整恒等式将在附录 B 统一列出和证明。

## 17.2 单纯集

**定义 17.4.** 一个单纯集（simplicial set）是函子

$$
X:\Delta^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}.
$$

其 $n$-单纯形集合记为

$$
X_n=X([n]).
$$

若 $\alpha:[m]\to[n]$ 是 $\Delta$ 中的态射，则由反变性得到函数

$$
X(\alpha):X_n\to X_m.
$$

**定义 17.5.** 单纯集之间的态射是自然变换。所有 $\mathcal U$-小单纯集构成范畴

$$
\mathbf{sSet}_{\mathcal U}=\operatorname{Fun}(\Delta^{\operatorname{op}},\mathbf{Set}_{\mathcal U}).
$$

**定义 17.6.** 标准 $n$-单纯形 $\Delta^n$ 是可表单纯集

$$
\Delta^n=\Delta(-,[n]).
$$

也就是说，

$$
(\Delta^n)_m=\Delta([m],[n]).
$$

**命题 17.7.** 对任意单纯集 $X$，存在自然双射

$$
\mathbf{sSet}(\Delta^n,X)\cong X_n.
$$

**证明.** 这是 Yoneda 引理在 $\Delta$ 上的直接应用：$\Delta^n$ 是由对象 $[n]$ 表示的预层 $\Delta(-,[n])$，因此从 $\Delta^n$ 到 $X$ 的自然变换与 $X([n])$ 的元素自然对应。$\square$

## 17.3 面、退化与边界

**定义 17.8.** 对单纯集 $X$，由 $\delta^i:[n-1]\to[n]$ 诱导的映射

$$
d_i=X(\delta^i):X_n\to X_{n-1}
$$

称为第 $i$ 个面映射。由 $\sigma^i:[n+1]\to[n]$ 诱导的映射

$$
s_i=X(\sigma^i):X_n\to X_{n+1}
$$

称为第 $i$ 个退化映射。

**定义 17.9.** 标准 $n$-单纯形的边界 $\partial\Delta^n\subseteq\Delta^n$ 是由所有面

$$
\delta^i:\Delta^{n-1}\to\Delta^n,\qquad 0\leq i\leq n
$$

生成的子单纯集。零维情形约定 $\partial\Delta^0=\varnothing$。

**定义 17.10.** 对 $n\ge1$、$0\leq i\leq n$，第 $i$ 个角（horn）

$$
\Lambda_i^n\subseteq\Delta^n
$$

是由除第 $i$ 个面以外的所有面生成的子单纯集：

$$
\Lambda_i^n=\bigcup_{j\neq i}d_j\Delta^{n-1}\subseteq\Delta^n.
$$

当 $0<i<n$ 时，$\Lambda_i^n$ 称为内角（inner horn）；当 $i=0$ 或 $i=n$ 时，称为外角（outer horn）。

## 17.4 quasi-category 的定义

**定义 17.11.** 一个单纯集 $X$ 称为 quasi-category，若对所有 $n\geq 2$ 和所有 $0<i<n$，任意单纯集态射

$$
\Lambda_i^n\to X
$$

都可以扩张为态射

$$
\Delta^n\to X.
$$

等价地，投影 $X\to\Delta^0$ 对每个内角包含 $\Lambda_i^n\hookrightarrow\Delta^n$ 都有右提升性质。

**约定 17.12.** 本书默认用 quasi-category 表示 $\infty$-范畴。第二十九章再比较单纯范畴、完全 Segal 空间和相对范畴的模型。

## 17.5 普通范畴的 nerve

**定义 17.13.** 设 $\mathcal C$ 是普通范畴。其 nerve 是单纯集

$$
N(\mathcal C):\Delta^{\operatorname{op}}\to\mathbf{Set},
$$

定义为

$$
N(\mathcal C)_n=\operatorname{Fun}([n],\mathcal C),
$$

其中 $[n]$ 被视为由全序集给出的薄范畴。若 $\alpha:[m]\to[n]$ 是 $\Delta$ 中态射，则

$$
N(\mathcal C)(\alpha):N(\mathcal C)_n\to N(\mathcal C)_m
$$

由预复合给出：

$$
F:[n]\to\mathcal C
\quad\longmapsto\quad
F\circ\alpha:[m]\to\mathcal C.
$$

**例子 17.14.** 一个 $0$-单纯形是 $\mathcal C$ 的对象。一个 $1$-单纯形是 $\mathcal C$ 中的一个态射。一个 $2$-单纯形是图形

$$
X_0\xrightarrow{f}X_1\xrightarrow{g}X_2
$$

连同复合边 $g\circ f:X_0\to X_2$；在 nerve 中，这条复合边不是额外选择，而由函子 $[2]\to\mathcal C$ 的函子性决定。

**定理 17.15.** 对任意普通范畴 $\mathcal C$，$N(\mathcal C)$ 是 quasi-category。更强地，$N(\mathcal C)$ 对所有内角都有唯一填充。

**证明.** 一个 $\Delta^n\to N(\mathcal C)$ 由相邻边组成的可复合串唯一决定。给定内角后，按通常复合补齐长边。必须再核对这样得到的长边与内角中已经给出的长边一致。附录 B 的定理 B.4 分别用二维复合、三维结合律以及四维以上各三角面已经给出，证明了这一点。因此每个内角都有唯一填充。$\square$ [附录 B](B_simplex_category_and_nerve_details.md)

## 17.6 三个基本计算

**计算 17.A.** 标准 $2$-单纯形 $\Delta^2$ 的 $0$-单纯形是保序映射 $[0]\to[2]$，即三个顶点 $0,1,2$。其非退化 $1$-单纯形是三个严格递增映射 $[1]\to[2]$：

$$
0\to1,\qquad 0\to2,\qquad 1\to2.
$$

退化 $1$-单纯形来自常值映射 $[1]\to[2]$，对应三个恒等边。边界 $\partial\Delta^2$ 包含全部三个非退化边，而内角 $\Lambda_1^2$ 只包含

$$
0\to1,\qquad 1\to2
$$

和三个顶点；它缺少长边 $0\to2$。因此一个映射 $\Lambda_1^2\to X$ 正是 $X$ 中两条可复合边的数据。

**计算 17.B.** 令 $[1]$ 表示有两个对象 $0<1$ 和唯一非恒等态射 $0\to1$ 的范畴。则

$$
N([1])\cong\Delta^1.
$$

事实上，

$$
N([1])_n=\operatorname{Fun}([n],[1])
$$

就是保序映射 $[n]\to[1]$ 的集合，而这正是

$$
(\Delta^1)_n=\Delta([n],[1]).
$$

对 $\Delta$ 中态射的作用在两边都是预复合，所以这些逐级等式组成单纯集同构。

**计算 17.C.** 对普通范畴 $\mathcal C$ 和态射

$$
X\xrightarrow{f}Y\xrightarrow{g}Z,
$$

由 $f,g$ 给出的内角 $\Lambda_1^2\to N(\mathcal C)$ 的唯一填充对应复合 $g\circ f$。映射 $\Lambda_1^2\to N(\mathcal C)$ 给出顶点 $X,Y,Z$ 和边 $f,g$。填充 $\Delta^2\to N(\mathcal C)$ 等价于函子 $[2]\to\mathcal C$，因此还必须给出边 $X\to Z$，并满足它等于 $g\circ f$。普通范畴中复合已唯一给定，所以填充存在且唯一。

## 17.7 为什么内角填充表达“可复合”

在普通范畴中，两个可复合态射

$$
X\xrightarrow{f}Y\xrightarrow{g}Z
$$

有唯一复合 $g\circ f$。在 quasi-category 中，内角

$$
\Lambda_1^2\to X
$$

可以理解为给出两条可复合的 $1$-单纯形。填充

$$
\Delta^2\to X
$$

给出一条候选复合边以及一个二维单纯形，表示这条边确实是 $f$ 与 $g$ 的一个复合。

若把一个填充记作 $\sigma$，就有 $d_2\sigma=f$、$d_0\sigma=g$，而 $d_1\sigma$ 是这次填充给出的复合边。甚至在三条边都固定之后，填充也可以不同。

取 $X=\operatorname{Sing}_\bullet(S^2)$，其中奇异 $n$-单纯形是连续映射 $|\Delta^n|\to S^2$，并固定一点 $b\in S^2$。给 $\Lambda^2_1$ 的两条边都赋值为 $b$ 处的常值边。一种填充 $\sigma_0$ 是整个三角形上的常值映射。另一种填充 $\sigma_1$ 先把整个边界压成一点，再经保向同胚把所得球面识别为 $S^2$，使压缩点对应 $b$。

$$
|\Delta^2|\longrightarrow |\Delta^2|/|\partial\Delta^2|
\cong S^2.
$$

这两个三角形的三条边全相同，压缩边界后得到的映射度数分别为 $0$ 与 $1$。因此它们无法在固定整个边界的条件下同伦。若只固定给定的角，设 $(t_0,t_1,t_2)$ 是三角形的重心坐标，$m=\min(t_0,t_2)$。形变

$$
(t_0,t_1,t_2)\longmapsto (t_0-sm,\ t_1+2sm,\ t_2-sm)
\qquad (0\leq s\leq1)
$$

逐点固定角的两条边，并在 $s=1$ 时把整个三角形压到角上。把 $\sigma_1$ 与这段形变复合，就得到到 $\sigma_0$ 的相对角同伦，其中第三边可随 $s$ 变化。例子 18.18 将固定三条边所见的差别读成映射空间中的一条闭路。[Lurie, Kerodon, 命题 1.2.5.8](https://kerodon.net/tag/002K)

## 17.8 Kan 复形与 Joyal 模型结构

**定义 17.16.** 单纯集 $X$ 称为 Kan 复形（Kan complex），若对所有 $n\geq 1$ 和所有 $0\leq i\leq n$，任意 horn

$$
\Lambda_i^n\to X
$$

都可扩张为

$$
\Delta^n\to X.
$$

**命题 17.17.** 每个 Kan 复形都是 quasi-category。

**证明.** quasi-category 只要求对 $0<i<n$ 的内 horn 有填充。Kan 复形要求对所有 horn 有填充，特别包含所有内 horn。$\square$

**命题 17.18.** 若 $X$ 是 Kan 复形，则 $hX$ 中每个态射都是同构。

**证明.** 设 $f:x\to y$ 是一条边。对顶点为 $x,y,x$ 的 $\Lambda_0^2$ 指定边 $f,\operatorname{id}_x$，填充得到 $g:y\to x$，使 $[g][f]=[\operatorname{id}_x]$。对顶点为 $y,x,y$ 的 $\Lambda_2^2$ 指定边 $\operatorname{id}_y,f$，填充得到 $h:y\to x$，使 $[f][h]=[\operatorname{id}_y]$。这里的复合按照定理 18.2 的内角规则在同伦范畴中计算。左右逆满足 $[g]=[g][f][h]=[h]$，故 $[f]$ 可逆。$\square$

**外部输入定理 17.19（Joyal 模型结构）.** $\mathbf{sSet}$ 上存在模型结构，其余纤维化为单射，纤维对象为 quasi-categories，弱等价为范畴等价。何为范畴等价可用附录 E.6 的测试说明。附录 E.15 还用 $\Delta^1\to\Delta^0$ 区别它与 Kan–Quillen 弱等价。[Lurie, HTT, 定理 2.2.5.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**注 17.20.** Kan–Quillen 模型结构把 Kan 复形作为纤维对象，用来建模空间或 $\infty$-群胚。Joyal 模型结构的纤维对象是 quasi-categories。其中一个 quasi-category 为 Kan 复形，当且仅当每条边都是第十八章意义下的等价边；充分性由可逆边的外角提升定理给出。[Lurie, Kerodon, 命题 4.4.2.1](https://kerodon.net/tag/019C)

## 17.9 Nerve 的全忠实与边界例子

**命题 17.21.** Nerve 函子

$$
N:\mathbf{Cat}\to\mathbf{sSet}
$$

是全忠实的。

**证明.** 给定单纯集映射 $\Phi:N(\mathcal C)\to N(\mathcal D)$。在 $0$-单纯形上，$\Phi$ 给出对象函数；在 $1$-单纯形上，给出态射函数。由于 $\Phi$ 与面映射相容，态射的源和目标被保持。由于 $\Phi$ 与 $2$-单纯形相容，对任意可复合态射 $X\xrightarrow fY\xrightarrow gZ$，$N(\mathcal C)$ 中对应的 $2$-单纯形被送到 $N(\mathcal D)$ 中的 $2$-单纯形，因此长边满足

$$
\Phi(gf)=\Phi(g)\Phi(f).
$$

退化 $1$-单纯形给出恒等态射，因此 $\Phi$ 保持恒等态射。于是 $\Phi$ 唯一来自函子 $\mathcal C\to\mathcal D$。反过来，任意函子逐维预复合给出 nerve 映射。两构造互逆，故全忠实。$\square$

**命题 17.22.** 对普通范畴 $\mathcal C$，$N(\mathcal C)$ 是 Kan 复形，当且仅当 $\mathcal C$ 是群胚。

**证明.** 若 $N(\mathcal C)$ 是 Kan 复形，取任意态射 $f:x\to y$。外角

$$
\Lambda_0^2\to N(\mathcal C)
$$

可指定边 $x\xrightarrow f y$ 与退化边 $x\xrightarrow{\operatorname{id}_x}x$；填充给出一条边 $g:y\to x$，并使 $g f=\operatorname{id}_x$。另一个外角 $\Lambda_2^2$ 的填充给出一条边 $h:y\to x$，并使 $f h=\operatorname{id}_y$。于是

$$
g=g\operatorname{id}_y=g(fh)=(gf)h=\operatorname{id}_x h=h,
$$

故 $g$ 同时是 $f$ 的左右逆。每个态射可逆，$\mathcal C$ 是群胚。

反过来，设 $\mathcal C$ 是群胚。一维角用恒等边填充，二维外角的缺边由复合与求逆给出，所有内角由定理 17.15 填充。三维外角已确定所有边，只缺一个三角关系。记 $f_{ij}$ 为从第 $i$ 个顶点到第 $j$ 个顶点的边。缺面为 $123$ 时，已知关系给出 $f_{13}f_{01}=f_{23}f_{12}f_{01}$，消去 $f_{01}$ 得所需关系。缺面为 $012$ 时，已知关系给出 $f_{23}f_{02}=f_{23}f_{12}f_{01}$，消去 $f_{23}$ 即可。四维以上每个三角面已在角中，因此所有边和复合关系共同给出函子 $[n]\to\mathcal C$。这覆盖全部角。$\square$

**例子 17.23.** $\Delta^1\cong N([1])$ 是 quasi-category，但不是 Kan 复形。因为 $[1]$ 中唯一非恒等态射 $0\to1$ 不可逆，命题 17.22 排除了 Kan 性。这个例子是“范畴”不同于“空间”的最小单纯集模型。

## 17.10 内角填充怎样编码复合

从普通范畴的 nerve 到一般 quasi-category，新的问题是如何保留不同填充之间的资料。下一章依次构造同伦范畴和映射空间，再用群胚的 nerve 计算一个普通拉回与同伦拉回不同的例子。[第十八章](18_limits_adjunctions_in_infinity_categories.md)

## 练习

[查看本章题解](SOLUTIONS.md#第十七章)

<div data-mb-exercise="ct-17-1">

**练习 17.1.** 写出 $\Delta([1],[2])$ 的全部元素，并说明它们对应 $\Delta^2$ 的哪些 $1$-单纯形。

</div>

<div data-mb-exercise="ct-17-2">

**练习 17.2.** 验证 $\delta^i:[n-1]\to[n]$ 和 $\sigma^i:[n+1]\to[n]$ 是保序映射。

</div>

<div data-mb-exercise="ct-17-3">

**练习 17.3.** 使用 Yoneda 引理证明命题 17.7，并明确指出自然性变量。

</div>

<div data-mb-exercise="ct-17-4">

**练习 17.4.** 描述 $\Lambda_1^2$ 的 $0$-单纯形和非退化 $1$-单纯形。解释为什么它对应两条可复合边。

</div>

<div data-mb-exercise="ct-17-5">

**练习 17.5.** 对普通范畴 $\mathcal C$，写出 $N(\mathcal C)_3$ 的数据，并说明其中哪些边由相邻三条边的复合决定。

</div>

<div data-mb-exercise="ct-17-6">

**练习 17.6.** 说明为什么 quasi-category 定义只要求内角填充，而 Kan 复形要求所有角填充。此题只要求查阅定义并比较，不要求证明模型范畴结论。

</div>

<div data-mb-exercise="ct-17-7">

**练习 17.7.** 证明若普通范畴 $\mathcal C$ 中存在非可逆态射，则 $N(\mathcal C)$ 不是 Kan 复形。

</div>

<div data-mb-exercise="ct-17-8">

**练习 17.8.** 比较 Kan-Quillen 模型结构和 Joyal 模型结构的 fibrant objects。

</div>

<div data-mb-exercise="ct-17-9">

**练习 17.9.** 解释为什么命题 17.18 支持“Kan 复形是 $\infty$-群胚”的说法。

</div>

<div data-mb-exercise="ct-17-10">

**练习 17.10.** 证明 $N([n])\cong\Delta^n$。

</div>

<div data-mb-exercise="ct-17-11">

**练习 17.11.** 对普通范畴 $\mathcal C$，证明由三条可复合边 $X_0\to X_1\to X_2\to X_3$ 给出的 $\Lambda_2^3\to N(\mathcal C)$ 有唯一填充，并写出缺失面。

</div>

<div data-mb-exercise="ct-17-12">

**练习 17.12.** 证明 nerve 映射 $N(\mathcal C)\to N(\mathcal D)$ 由其在 $0$-和 $1$-单纯形上的作用唯一决定。

</div>

<div data-mb-exercise="ct-17-13">

**练习 17.13.** 证明若 $\mathcal C$ 是群胚，则 $N(\mathcal C)$ 满足外角填充。

</div>

<div data-mb-exercise="ct-17-14">

**练习 17.14.** 用命题 17.22 说明 $\Delta^0$ 是 Kan 复形，而 $\Delta^1$ 不是 Kan 复形。

</div>
