# 第二十一章：高阶 topos

[第十四章](14_sites_sheaves_and_topoi.md)用等化子检验截面能否粘合。若截面取值于空间，两个限制在重叠处的相容性可以由一条路径给出；在三重重叠上，还要比较两条复合路径。Čech 神经把这些条件一起编码。先计算三点到两点的有限满射，再用一个只有一个顶点却有两条边的超覆盖，区分固定一次覆盖与逐级覆盖匹配对象。

## 21.1 spaces

**定义 21.1.** spaces 的 $\infty$-范畴记作 $\mathcal S$，可由 Kan 复形的同伦理论或 anima 模型给出。集合范畴嵌入为离散 spaces。

**注 21.2.** 对任意空间，指定两点间的相容性要指定路径。离散空间中路径若存在就唯一，对应两点严格相等。

## 21.2 $\infty$-sheaves

**定义 21.3.** 小 $\infty$-站点 $(\mathcal C,J)$ 由小 $\infty$-范畴 $\mathcal C$ 及其同伦范畴 $h\mathcal C$ 上的 Grothendieck 拓扑 $J$ 组成。一个覆盖筛在预层范畴 $\mathcal P(\mathcal C)=\operatorname{Fun}(\mathcal C^{op},\mathcal S)$ 中对应于 $R\hookrightarrow y(U)$：空间 $R(V)$ 由 $\operatorname{Map}_{\mathcal C}(V,U)$ 中其同伦类属于该筛的连通分支组成。空间值预层 $F$ 称为 $\infty$-sheaf，若对每个这样的覆盖筛，限制映射

$$
F(U)\simeq\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),F)
\longrightarrow \operatorname{Map}_{\mathcal P(\mathcal C)}(R,F)
$$

是等价，其中 $y(U)$ 是 $U$ 的可表预层。[Lurie, HTT, §6.2.2](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=597)

对普通站点，设覆盖族 $\{U_i\to U\}$ 生成覆盖筛 $R$，并且所需反复拉回存在。预层态射 $\coprod_i y(U_i)\to R$ 在每个对象处取值后都是集合的满射。由下文的有限集合计算所用的同纤维群胚论证，它的 Čech 神经逐点实现为 $R$。对这一实现取到 $F$ 的映射空间，便把覆盖筛条件改写为

$$
F(U)\longrightarrow
\lim_{[n]\in\Delta}
\prod_{i_0,\ldots,i_n}F(U_{i_0}\times_U\cdots\times_U U_{i_n})
$$

是等价。右侧的限标 $\Delta$ 包含全部面映射与退化映射。

**定义 21.4.** 记

$$
\operatorname{Sh}_\infty(\mathcal C,J)
$$

为 $\infty$-sheaf 构成的 $\infty$-范畴。

**命题 21.5.** 在覆盖族有有限交叉的普通站点上，集合值预层 $F:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$ 是 ordinary sheaf，当且仅当把 $F$ 视为离散 space 值预层后满足 Čech 形式的 $\infty$-sheaf 条件。

**证明.** 将集合看成离散 space。对覆盖族 $\{U_i\to U\}$，ordinary sheaf 条件说下列图是等化子：

$$
F(U)\longrightarrow \prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_UU_j).
$$

离散嵌入保持极限。在相应的集合值余单纯图形中，每个高阶分量都是在交叠上限制某个覆盖元的截面。两两相容使限制结果与所选覆盖元无关，退化映射也与这些限制相容。故整个极限由上面的等化子给出，两个层条件等价。$\square$

### 一个覆盖的 Čech 神经

**定义 21.D.** 设 $\mathcal X$ 有有限极限。态射 $f:U\to X$ 的 Čech 神经是增广单纯对象 $\check C(f)_\bullet\to X$，其第 $n$ 层为 $U^{\times_X(n+1)}$。面映射省略一个坐标，退化映射重复一个坐标。若其几何实现存在且增广诱导的

$$
|\check C(f)_\bullet|\longrightarrow X
$$

是等价，则称 $f$ 为有效上满（effective epimorphism）。

**命题 21.E.** 在普通 Grothendieck topos 的 nerve 中，有效上满恰是普通范畴的上满。

**证明.** 普通范畴中 Čech 神经的余极限是两条投影 $U\times_XU\rightrightarrows U$ 的余等化子。Grothendieck topos 的上满都是正则上满，即其核偶的余等化子。反过来，每个这样的余等化子都是上满。$\square$

**有限集合的计算.** 令 $p:\{a,b,c\}\to\{0,1\}$ 把 $a,b$ 送到 $0$，把 $c$ 送到 $1$。第 $n$ 层由同一纤维内的 $(n+1)$ 元组组成，故可写为 $\{a,b\}^{n+1}\sqcup\{(c,\ldots,c)\}$。第 $1$ 层共有五个元素，包括四条在 $a,b$ 间的箭头和 $c$ 的恒等箭头。每个非空纤维给出一个群胚，任意给定的源和靶之间恰有一条箭头，其中任意对象都是终对象。把这些集合作为离散空间，神经的实现便有两个可缩分量，恰恢复 $\{0,1\}$。同样的收缩适用于任意非空纤维，所以任意集合满射的 Čech 神经在空间中实现为目标集合。若删去 $c$，同样的方法只实现出 $\{0\}$，增广到 $\{0,1\}$ 就不是等价。

### 逐级覆盖匹配对象

**定义 21.A.** 设 $\mathcal X$ 是有有限极限的 $\infty$-范畴。对象 $U\in\mathcal X$ 的超覆盖（hypercover）是增广单纯对象

$$
U_\bullet\to U
$$

使得 $U_0\to U$ 是有效上满（定义 21.D），并且对每个 $n\ge1$，自然映射

$$
U_n\to M_n(U_\bullet)
$$

也是有效上满，其中

$$
M_n(U_\bullet)=(\operatorname{cosk}_{n-1}U_\bullet)_n
$$

是由低于 $n$ 维的数据在切片 $\mathcal X_{/U}$ 中形成的第 $n$ 个匹配对象（matching object）。例如 $M_1=U_0\times_U U_0$，$M_2$ 记录三条边在各自端点上一致所构成的三角形边界。在站点的层 $\infty$-范畴中，覆盖族诱导从各层化可表对象的余积到目标层化可表对象的有效上满。

**定义 21.B.** 对象 $F\in\mathcal X$ 满足超下降（hyperdescent），若对每个超覆盖 $U_\bullet\to U$，自然映射

$$
\operatorname{Map}_{\mathcal X}(U,F)\longrightarrow
\lim_{[n]\in\Delta}\operatorname{Map}_{\mathcal X}(U_n,F)
$$

是等价。有效上满的 Čech 神经在切片中由 $U_0$ 的纤维幂组成，因而每个高维匹配映射都是等价。一般超覆盖可在每一维为匹配对象另选一个有效上满。

可在集合中取一个超覆盖 $V_\bullet\to *$，令 $V_0=*$，$V_1=\{e,a\}$，两条边都从唯一顶点到自身，退化边为 $e$。在其余维数取这份一维数据的余骨架 $\operatorname{cosk}_1$。第一层的匹配映射是 $\{e,a\}\to *$，从第二层起匹配映射都是同构，例如 $V_2$ 有 $2^3=8$ 个元素。$V_0\to *$ 为恒等，其 Čech 神经的每层却只有一个元素，因此 $V_\bullet$ 给出了 Čech 神经以外的超覆盖。

**外部输入定理 21.C.** 对小 $\infty$-站点 $(\mathcal C,J)$，包含 $\operatorname{Sh}_\infty(\mathcal C,J)\hookrightarrow\mathcal P(\mathcal C)$ 有左伴随。该层化函子保持有限极限，给出可达局部化。其局部对象由定义 21.3 的覆盖筛条件刻画，超下降对应其后的超完备化（外部输入定理 21.L）。[Lurie, HTT, §6.2.2 与命题 6.2.2.7](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=597)

## 21.3 $\infty$-topos

**定义 21.6.** $\infty$-topos 是与某个小 $\infty$-范畴 $\mathcal C$ 的空间值预层 $\infty$-范畴 $\mathcal P(\mathcal C)$ 的左正合可达局部化等价的 $\infty$-范畴。外部输入定理 21.C 给出由站点构成的例子。

**命题 21.7.** $\mathcal S$ 是 $\infty$-topos。

**证明.** 取终小范畴 $*$ 上的平凡拓扑。则

$$
\operatorname{Fun}(*^{\operatorname{op}},\mathcal S)\simeq\mathcal S
$$

且 sheaf 条件为空条件。$\square$

## 21.4 高阶 Giraud 定理

**外部输入定理 21.8（高阶 Giraud 定理）.** $\infty$-范畴 $\mathcal X$ 是 $\infty$-topos，当且仅当下列四个条件同时成立。[Lurie, HTT, 定理 6.1.0.6](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=544)

1. $\mathcal X$ 可表现。
2. 小余极限是普遍的。对每条 $Y\to X$，拉回函子 $\mathcal X_{/X}\to\mathcal X_{/Y}$ 保持小余极限。
3. 余积不交。由初对象作推出形成的二元余积方块都是拉回方块。结合第 2 条，每个余积包含是单态射，任意两个不同分量的交都是初对象。
4. 每个内部群胚对象都是有效的，见定义 21.F 与外部输入定理 21.G。

**定义 21.F.** 有有限极限的 $\infty$-范畴 $\mathcal X$ 中的内部群胚对象（groupoid object）是函子

$$
G_\bullet:\Delta^{op}\to\mathcal X
$$

使得对每个由两个子序集 $A,B\subseteq[n]$ 覆盖且交于单点 $\{i\}$ 的分解 $[n]=A\cup B$，限制映射 $G_n\to G(A)\times_{G(\{i\})}G(B)$ 为等价。这里 $G(A)$ 表示在有序集 $A$ 上取值。把两段沿端点相接给出 Segal 复合条件，允许沿别的顶点相接则要求箭头可逆。[Lurie, HTT, 命题 6.1.2.6 与定义 6.1.2.7](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=559)

**外部输入定理 21.G.** 在 $\infty$-topos 中，内部群胚对象 $G_\bullet$ 都有效，即比较 $G_\bullet\to\check C(G_0\to |G_\bullet|)$ 是等价。这里 $\check C$ 表示几何实现增广的 Čech nerve。该结论是高阶 Giraud 定理的第四条公理。

## 21.5 截断、Postnikov 塔与普通 topos

**定义 21.9.** 在 $\infty$-topos $\mathcal X$ 中，对象 $A$ 称为 $0$-截断，若对每个 $T\in\mathcal X$，$\operatorname{Map}_{\mathcal X}(T,A)$ 都等价于离散空间。$0$-截断对象组成的全子 $\infty$-范畴等价于普通范畴的 nerve，相应普通范畴记作 $\mathcal X_{\le0}$。

**外部输入定理 21.10.** 若 $X$ 是 $\infty$-topos，则 $X_{\le0}$ 是 Grothendieck topos。对 $X=\operatorname{Sh}_\infty(\mathcal C,J)$，$0$-截断部分恢复集合值 sheaf topos。

**定义 21.H.** 对整数 $n\ge -2$，对象 $A\in\mathcal X$ 称为 $n$-截断，若对任意 $T\in\mathcal X$，映射空间

$$
\operatorname{Map}_{\mathcal X}(T,A)
$$

是 $n$-截断空间。$(-2)$-截断空间可缩，$(-1)$-截断空间为空或可缩。在 $\mathcal X$ 中，$(-2)$-截断对象就是终对象，$(-1)$-截断对象也称为次终对象（subterminal）。对 $n\ge0$，$n$-截断空间在每个基点处的 $i>n$ 次同伦群皆为零。

**外部输入定理 21.I.** 在 $\infty$-topos $\mathcal X$ 中，包含

$$
\mathcal X_{\le n}\hookrightarrow\mathcal X
$$

有左伴随

$$
\tau_{\le n}:\mathcal X\to\mathcal X_{\le n},
$$

称为 $n$-截断函子。这些截断的自然过渡映射组成 Postnikov 塔

$$
\cdots\to\tau_{\le n}X\to\tau_{\le n-1}X\to\cdots\to\tau_{\le0}X.
$$

截断函子作为反射存在，由可表现性给出。[Lurie, HTT, 命题 5.5.6.18](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=515)

截断一般会改变拉回。在 $\mathcal S$ 中，取圆周的两个同基点映射 $*\to S^1\leftarrow *$。其拉回为 $\Omega S^1$，$0$-截断为离散空间 $\mathbb Z$。逐项先做 $0$-截断得到 $*\to *\leftarrow *$，其拉回为 $*$。

**例子 21.J.** 在 $\mathcal S$ 中，$0$-截断对象是集合，$1$-截断对象是群胚的同伦类型，$n$-截断对象是高于 $n$ 的同伦群消失的 homotopy types。截断函子 $\tau_{\le n}$ 是通常 Postnikov 截断。

**定义 21.K.** 在 $\infty$-topos $\mathcal X$ 中，态射 $U\to V$ 称为 $\infty$-连通，若它作为切片 $\mathcal X_{/V}$ 的对象，在每个有限截断阶数下都截断为终对象 $\operatorname{id}_V$。对象 $F$ 称为超完备（hypercomplete），若每条这样的态射都诱导等价

$$
\operatorname{Map}_{\mathcal X}(V,F)\longrightarrow
\operatorname{Map}_{\mathcal X}(U,F).
$$

所有超完备对象组成全子 $\infty$-范畴 $\widehat{\mathcal X}$。若 $\mathcal X$ 中每个对象都超完备，就称 $\mathcal X$ 超完备。

**外部输入定理 21.L.** 包含 $\widehat{\mathcal X}\hookrightarrow\mathcal X$ 有左伴随，称为超完备化（hypercompletion）。它是左正合可达局部化，倒置所有 $\infty$-连通态射。其局部对象正是满足定义 21.B 的对象。在站点的层 $\infty$-范畴中，这些层称为超层（hypersheaves）。[Lurie, HTT, §6.5.2 与推论 6.5.3.13](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=698)

每个有限截断对象是超完备的。对 $n$-截断的 $F$，切片中的投影 $V\times F\to V$ 也是 $n$-截断的，故从 $U\to V$ 到该投影的映射空间可先对 $U\to V$ 作截断来计算。这正给出定义 21.K 的等价。超完备对象对极限封闭，因为两个映射空间函子都保持目标变量中的极限。因此若 $X\to\lim_{n\ge0}\tau_{\le n}X$ 是等价，则 $X$ 超完备。超完备性本身不足以保证这个比较是等价，即使在超完备的 $\infty$-topos 中也可能有不收敛的 Postnikov 塔。[Mondal–Reinecke, On Postnikov completeness for replete topoi, 例 3.17](https://arxiv.org/abs/2210.14146)

## 21.6 几何态射与点

**定义 21.M.** $\infty$-topoi 之间的几何态射

$$
f:\mathcal X\to\mathcal Y
$$

由伴随

$$
f^*:\mathcal Y\rightleftarrows\mathcal X:f_*
$$

给出，其中 $f^*$ 是左伴随并保持有限极限。$\mathcal Y$ 的一个点是以 $\mathcal S$ 为源的几何态射

$$
\mathcal S\to\mathcal Y,
$$

其逆像函子从 $\mathcal Y$ 到 $\mathcal S$。

**例子 21.N.** 若 $X$ 是拓扑空间，则 space 值 sheaf 构成 $\infty$-topos

$$
\operatorname{Sh}_\infty(X).
$$

点 $x\in X$ 给出几何态射

$$
\mathcal S\to\operatorname{Sh}_\infty(X),
$$

其 inverse image 为取 stalk：

$$
F\mapsto F_x.
$$

stalk 保持有限极限，因为它由邻域系统上的滤过余极限计算，而 spaces 中滤过余极限与有限极限在此标准情形下相容。

**外部输入定理 21.O.** 连续映射 $f:X\to Y$ 诱导几何态射

$$
\operatorname{Sh}_\infty(X)\to\operatorname{Sh}_\infty(Y),
$$

其 inverse image 是 sheafified pullback，direct image 是沿开集反像限制后的截面函子。这是 ordinary sheaf 几何态射的 space 值版本。

## 21.7 Sheaf 范畴中的极限与截断边界

**命题 21.P.** 若 $F_\alpha$ 是 $\operatorname{Sh}_\infty(\mathcal C,J)$ 中的小图形，则其极限由预层范畴中的逐点极限计算。

**证明.** 设

$$
G(U)=\lim_\alpha F_\alpha(U).
$$

对覆盖筛 $R\hookrightarrow y(U)$，由映射空间函子保持目标变量中的极限，

$$
\begin{aligned}
\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),G)
&\simeq \lim_\alpha\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),F_\alpha)\\
&\simeq \lim_\alpha\operatorname{Map}_{\mathcal P(\mathcal C)}(R,F_\alpha)\\
&\simeq \operatorname{Map}_{\mathcal P(\mathcal C)}(R,G).
\end{aligned}
$$

中间的等价来自各 $F_\alpha$ 的层条件。在 Čech 公式中，同一步骤把图形的限标与 Čech 限标的两个极限交换。因此 $G$ 是层。由于包含

$$
\operatorname{Sh}_\infty(\mathcal C,J)\hookrightarrow\operatorname{Fun}(\mathcal C^{op},\mathcal S)
$$

全忠实，预层极限满足 sheaf 范畴中的同一泛性质。$\square$

**推论 21.Q.** $\operatorname{Sh}_\infty(\mathcal C,J)$ 的终对象和有限积逐点计算。

**证明.** 终对象和有限积都是极限，故由命题 21.P 得到。$\square$

**命题 21.R.** 设底站点为普通站点。若 $F$ 是 $\infty$-sheaf 且每个 $F(U)$ 都是 $0$-截断空间，则 $F$ 可视为集合值层。

**证明.** 逐点取 $\pi_0$ 得集合值预层 $F_0$，并且 $F$ 是 $F_0$ 的离散空间值版本。离散嵌入 $\mathbf{Set}\hookrightarrow\mathcal S$ 是全忠实右伴随，逐点诱导的嵌入也是全忠实。覆盖筛 $R$ 和 $y(U)$ 都是集合值预层，因此定义 21.3 中的限制等价恰好给出集合值预层之间的限制双射 $F_0(U)\to\operatorname{Nat}(R,F_0)$。这是普通层的覆盖筛条件。$\square$

到这里，下降重建的是截面空间。[第三十五章](35_barr_beck_lurie_monadicity_and_descent.md)把同一个 Čech 限标用于范畴值的系数系统。在[第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md)，重建的截面已经是带同构的群胚，因而可以看到一次粘合如何保留全局对象的自同构。

## 练习

[查看本章题解](SOLUTIONS.md#第二十一章)

<div data-mb-exercise="ct-21-1">

**练习 21.1.** 解释集合值 sheaf 条件与 space 值 sheaf 条件的差别。

</div>

<div data-mb-exercise="ct-21-2">

**练习 21.2.** 对平凡站点 $*$，计算 $\operatorname{Sh}_\infty(*,\mathrm{triv})$。

</div>

<div data-mb-exercise="ct-21-3">

**练习 21.3.** 对将 $a,b$ 送到 $0$、$c$ 送到 $1$ 的映射 $p:\{a,b,c\}\to\{0,1\}$，写出 Čech 神经前三层各有多少元素。若删去 $c$，神经实现恢复哪个子集？

</div>

<div data-mb-exercise="ct-21-4">

**练习 21.4.** 查阅 left exact localization 的定义，并说明为什么 sheaf 化应保持有限极限。

</div>

<div data-mb-exercise="ct-21-5">

**练习 21.5.** 比较普通 Giraud 定理和高阶 Giraud 定理的公理类型。

</div>

<div data-mb-exercise="ct-21-6">

**练习 21.6.** 证明离散 space 值 $\infty$-sheaf 的 $0$-截断部分满足 ordinary sheaf 条件。

</div>

<div data-mb-exercise="ct-21-7">

**练习 21.7.** 说明 $\mathcal S$ 中的 $0$-截断对象为什么等价于集合。

</div>

<div data-mb-exercise="ct-21-8">

**练习 21.8.** 说明 Čech nerve 为什么是超覆盖的一个特例。

</div>

<div data-mb-exercise="ct-21-9">

**练习 21.9.** 比较 Čech descent 与 hyperdescent：后者多检查了什么数据？

</div>

<div data-mb-exercise="ct-21-10">

**练习 21.10.** 写出有效上满 $f:U\to X$ 的 Čech nerve，并说明何处用到有效上满才得到对目标 $X$ 的恢复。

</div>

<div data-mb-exercise="ct-21-11">

**练习 21.11.** 在集合范畴中，说明 effective epimorphism 与满射的关系。

</div>

<div data-mb-exercise="ct-21-12">

**练习 21.12.** 解释 groupoid object 为什么是“内部同伦等价关系”。

</div>

<div data-mb-exercise="ct-21-13">

**练习 21.13.** 在 $\mathcal S$ 中给出 $0$-截断和 $1$-截断对象的例子。

</div>

<div data-mb-exercise="ct-21-14">

**练习 21.14.** 说明 Postnikov tower 在 $\infty$-topos 中的作用。

</div>

<div data-mb-exercise="ct-21-15">

**练习 21.15.** 比较 hyperdescent 与 hypercompletion 的关系。

</div>

<div data-mb-exercise="ct-21-16">

**练习 21.16.** 写出 $\infty$-topoi 几何态射中 $f^*$ 与 $f_*$ 的伴随方向。

</div>

<div data-mb-exercise="ct-21-17">

**练习 21.17.** 对拓扑空间的点 $x\in X$，解释 stalk 为什么可看作几何态射的 inverse image。

</div>

<div data-mb-exercise="ct-21-18">

**练习 21.18.** 比较 ordinary topos 的几何态射和 $\infty$-topos 的几何态射：有限极限保持条件是否相同？

</div>

<div data-mb-exercise="ct-21-19">

**练习 21.19.** 证明 $\infty$-sheaf 的任意两个对象的积逐点计算。

</div>

<div data-mb-exercise="ct-21-20">

**练习 21.20.** 解释命题 21.P 中为什么需要极限的 Fubini 交换律。

</div>

<div data-mb-exercise="ct-21-21">

**练习 21.21.** 在所需有限交叉存在的普通站点上，若 $F$ 是逐点离散的 $\infty$-sheaf，写出对应集合值层的等化子图。

</div>
