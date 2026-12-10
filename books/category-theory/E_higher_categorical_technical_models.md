# 附录 E：高阶范畴的技术模型

Join 把锥顶与图形编进同一个单纯集，标记则记录哪些边可用于 Cartesian 提升。本附录展开第十七至第十九章使用的这些构造，并给出建模 $(\infty,2)$-范畴时标记三角形的做法。

## E.1 join 与 slice

**定义 E.1.** 单纯集 $X,Y$ 的 join $X\star Y$ 是由如下公式定义的单纯集：

$$
(X\star Y)_n=
X_n\sqcup Y_n\sqcup
\coprod_{i+j+1=n}X_i\times Y_j,
$$

这里的分拆把 $[n]$ 分成前段和后段，分别由 $X$ 和 $Y$ 的单纯形标记。任一保序映射 $[m]\to[n]$ 把两段拉回成 $[m]$ 的前段和后段，各自按限制所得的保序映射拉回标记。若拉回的一段为空，只保留另一段的标记。两次限制与沿复合映射限制相同，故这一规则给出单纯集。

**例子 E.2.** $\Delta^m\star\Delta^n\cong\Delta^{m+n+1}$。给定 $[k]\to[m+n+1]$，按值落在 $[m]$ 或其后的区间分成前后两段，即得到一个 join 单纯形，反向由两段合并得到该保序映射。写 $K^{\triangleleft}=\Delta^0\star K$ 表示锥顶在左的入锥，写 $K^{\triangleright}=K\star\Delta^0$ 表示锥顶在右的余锥。入锥的边从锥顶指向图形，余锥的边指向锥顶。

**定义 E.3.** 设 $C$ 是 quasi-category，$p:K\to C$ 是图形。slice quasi-category $C_{/p}$ 由以下泛性质刻画：对任意单纯集 $T$，

$$
\mathbf{sSet}(T,C_{/p})
\cong
\{\,T\star K\to C\mid (T\star K)|_K=p\,\}.
$$

对偶地，$C_{p/}$ 用 $K\star T$ 定义。

**命题 E.4.** 若 $p=N(D):N(\mathcal J)\to N(\mathcal C)$ 来自普通图形 $D:\mathcal J\to\mathcal C$，则 $N(\mathcal C)_{/p}$ 自然同构于普通锥范畴 $\operatorname{Cone}(D)$ 的 nerve。

**证明.** 令 $[n]\star\mathcal J$ 是在 $\mathcal J$ 前放置 $[n]$ 的普通范畴。它保留两部分的态射，从每个 $i\in[n]$ 到每个 $j\in\mathcal J$ 增加一条态射，复合由该唯一性确定。其 nerve 中的态射串先在 $[n]$，再在 $\mathcal J$，因而 $N([n]\star\mathcal J)\cong\Delta^n\star N(\mathcal J)$。由定义 E.3 与 nerve 的全忠实性，$N(\mathcal C)_{/p}$ 的 $n$-单纯形就是限制到 $\mathcal J$ 为 $D$ 的函子 $[n]\star\mathcal J\to\mathcal C$。

这个函子给每个 $i\in[n]$ 一个到 $D$ 的锥，每条 $i\to i'$ 给一个保持锥腿的态射，从而给出函子 $[n]\to\operatorname{Cone}(D)$。反过来，从这样的函子可按锥腿指定所有从 $[n]$ 到 $\mathcal J$ 的态射的像。两个构造互逆，且与保序映射的限制相容，故得到单纯集的自然同构。$\square$

## E.2 inner anodyne 与 Joyal 等价

**定义 E.5.** inner horn inclusion 是嵌入

$$
\Lambda_i^n\hookrightarrow\Delta^n,\qquad 0<i<n.
$$

由这些嵌入经 pushout、transfinite composition 和 retract 生成的态射类称为 inner anodyne morphisms。

**定义 E.6.** 设 $C$ 为拟范畴。记 $\operatorname{Fun}(K,C)$ 为 $n$-单纯形由映射 $\Delta^n\times K\to C$ 给出的函子拟范畴，$\operatorname{Fun}(K,C)^\simeq$ 为其中只保留等价边的最大 Kan 子复形。单纯集映射 $f:X\to Y$ 称为范畴等价（categorical equivalence 或 Joyal equivalence），若对任意拟范畴 $C$，沿 $f$ 限制都诱导双射

$$
\pi_0\bigl(\operatorname{Fun}(Y,C)^\simeq\bigr)
\longrightarrow
\pi_0\bigl(\operatorname{Fun}(X,C)^\simeq\bigr).
$$

这里 $\pi_0$ 取函子的自然等价类。该定义见 [Kerodon，定义 4.5.4.1](https://kerodon.net/tag/01E8)。

**外部输入定理 E.7（Joyal 模型结构）.** $\mathbf{sSet}$ 上存在模型结构，其 cofibration 为单射，fibrant objects 为 quasi-categories，weak equivalences 为 categorical equivalences。该模型结构称为 Joyal 模型结构。

参见 [Lurie，HTT 定理 2.2.5.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf)。

## E.3 marked simplicial sets

**定义 E.8.** marked simplicial set 是二元组 $(X,E)$，其中 $X$ 是单纯集，$E$ 是 $X_1$ 的子集，包含所有退化边。$E$ 中的边称为 marked edges。

**例子 E.9.** 若 $C$ 是 quasi-category，可令 $C^\natural$ 为把所有等价边标记的 marked simplicial set。也可令 $C^\sharp$ 标记所有边，$C^\flat$ 只标记退化边。

**定义 E.10.** 标记单纯集的态射要求保持已标记的边。标记无害态射（marked anodyne morphisms）由下列态射经推出、超限复合与收缩生成。

1. 内角包含 $(\Lambda_i^n)^\flat\hookrightarrow(\Delta^n)^\flat$，其中 $0<i<n$。
2. 末角包含 $(\Lambda_n^n,E\cap(\Lambda_n^n)_1)\hookrightarrow(\Delta^n,E)$，其中 $n>0$，$E$ 标记全部退化边与末边 $\{n-1,n\}$。
3. 由给 $2$-单纯形的两条短边加标记而得到的映射
   $$
   (\Lambda_1^2)^\sharp\sqcup_{(\Lambda_1^2)^\flat}(\Delta^2)^\flat
   \longrightarrow(\Delta^2)^\sharp.
   $$
4. 对每个 Kan 复形 $K$，加上全部边标记的映射 $K^\flat\to K^\sharp$。

参见 [Lurie，HTT 定义 3.1.1.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf)。

第二类生成元从 $n=1$ 起。此时源只指定目标顶点，由提升补出的边须标记。对 $n\ge2$，末边已在源中；一旦它被标记，提升就要求补齐以它为末边的角。前一种情形在指定底边上产生提升，后一种检验被指定的提升有定义 E.12 的分解性质。可以把[第十九章](19_cartesian_fibrations_and_straightening.md)例子 19.C 的两条跨层边代进这后一种方块。

**外部输入定理 E.11.** 对固定拟范畴 $S$，标记单纯集的切片范畴 $(\mathbf{sSet}^+)_{/S^\sharp}$ 有 Cartesian 模型结构。其中的纤维对象恰为 $(X,E)\to S^\sharp$，使得底层映射 $p:X\to S$ 是 Cartesian 纤维化，且 $E$ 恰由全部 $p$-Cartesian 边组成。记此对象为 $X^\natural_p\to S^\sharp$。

参见 [Lurie，HTT 命题 3.1.3.7 与 3.1.4.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf)。

## E.4 Cartesian fibration 的 horn 口径

**定义 E.12.** 设 $p:X\to S$ 是内纤维化。一条边 $e:x\to y$ 称为 $p$-Cartesian，若对每个 $n\ge 2$，以及每对相容映射 $h:\Lambda_n^n\to X$、$b:\Delta^n\to S$，只要 $h$ 在末边 $\{n-1,n\}$ 上等于 $e$，就存在填充 $\tilde h:\Delta^n\to X$，使得 $\tilde h|_{\Lambda_n^n}=h$ 且 $p\tilde h=b$。这里相容性是 $ph=b|_{\Lambda_n^n}$。

若对每条边 $\alpha:s\to t$ 及每个 $y\in X_t$，都存在覆盖 $\alpha$ 且取 $y$ 为靶的 $p$-Cartesian 边，则 $p$ 是 Cartesian 纤维化。对于拟范畴之间的内纤维化，Cartesian 边也由第十九章定义 19.1 的映射空间同伦拉回条件刻画。参见 [Lurie，HTT 注 2.4.1.4 与定义 2.4.2.1](https://www.math.ias.edu/~lurie/papers/HTT.pdf)及 [Kerodon，§5.1](https://kerodon.net/tag/01T1)。

**外部输入定理 E.13.** 若 $p:E\to B$ 是普通 Grothendieck 纤维化，则 $N(p)$ 是 Cartesian 纤维化，其 Cartesian 边正是 $E$ 中普通 Cartesian 态射的 nerve。给这些边加标记后，

$$
N(E)^\natural_{N(p)}\to N(B)^\sharp
$$

是定理 E.11 所述模型结构的纤维对象。

普通与高阶 Cartesian 态射的比较见 [Kerodon，推论 5.1.2.2](https://kerodon.net/tag/01TN)和 [§5.1](https://kerodon.net/tag/01T1)。

## E.5 Joyal 模型与 Kan-Quillen 模型的关系

**命题 E.14.** Kan complex 是 quasi-category；在 Kan complex 中每条边都是等价边。

**证明.** Kan 条件包含内角填充条件。给定边 $f:x\to y$，取 $\Lambda_0^2$ 上的边 $0\to1$ 为 $f$、$0\to2$ 为 $\operatorname{id}_x$。填充给出边 $g:y\to x$，并在同伦范畴中给出 $[g][f]=[\operatorname{id}_x]$。取 $\Lambda_2^2$ 上的边 $1\to 2$ 为 $f$、$0\to2$ 为 $\operatorname{id}_y$，填充得到右逆。故 $[f]$ 为同构，$f$ 是等价边。$\square$

**注 E.15.** Kan–Quillen 模型结构的纤维对象是 Kan 复形，弱等价由几何实现的弱同伦等价检测。Joyal 模型结构的纤维对象是拟范畴，弱等价为定义 E.6 的范畴等价。例如 $\Delta^1\to\Delta^0$ 在几何实现后是同伦等价。取 $C=\Delta^1$，若 $\operatorname{id}_{\Delta^1}$ 与某个常值函子自然等价，评价于两个顶点会迫使它们都与同一个顶点同构。因此恒等函子的等价类不在定义 E.6 的限制映射之像中。

## E.6 scaled simplicial sets

**定义 E.16.** scaled simplicial set 是二元组 $(X,T)$，其中 $X$ 是单纯集，$T\subseteq X_2$ 是一族 $2$-单纯形，包含所有退化 $2$-单纯形。$T$ 中的 $2$-单纯形称为 thin $2$-simplices。

**例子 E.17.** 设 $\mathcal B$ 是严格 $2$-范畴。其 scaled nerve $N^{sc}(\mathcal B)$ 的 $0$-单纯形是对象，$1$-单纯形是 $1$-态射。一个 $2$-单纯形给出三个对象、边 $f_{01},f_{12},f_{02}$ 和一个比较 $2$-态射

$$
f_{02}\Longrightarrow f_{12}f_{01}.
$$

该三角形为 thin 当且仅当比较 $2$-态射可逆。这个方向来自 $2$-oriental 中由 $\{0,2\}\subset\{0,1,2\}$ 诱导的 $2$-态射。完整构造见 [Gagna–Harpaz–Lanari，定义 8.1](https://arxiv.org/abs/1911.01905)。

**外部输入定理 E.18.** Scaled simplicial sets 上存在建模 $(\infty,2)$-范畴的双范畴模型结构。严格 $2$-范畴的 scaled nerve 将其送入该模型，其同伦 $2$-范畴与原来的严格 $2$-范畴双等价。参见 [Gagna–Harpaz–Lanari，定理 1.29 与命题 8.2–8.3](https://arxiv.org/abs/1911.01905)。

第十九章用边的标记记录可用于传输的 Cartesian 提升。研究第十八章的伴随数据时，scaled nerve 的三角形标记提高一个维度，用来记录哪些比较 $2$-态射可逆。

## 练习

[查看本章题解](SOLUTIONS.md#附录-e)

<div data-mb-exercise="ct-e-1">

**练习 E.1.** 验证 $\Delta^0\star\Delta^0\cong\Delta^1$。

</div>

<div data-mb-exercise="ct-e-2">

**练习 E.2.** 用定义 E.3 描述 $C_{/x}$ 的对象，其中 $x:\Delta^0\to C$ 是一个对象。

</div>

<div data-mb-exercise="ct-e-3">

**练习 E.3.** 说明为什么 Kan complex 自动是 quasi-category。

</div>

<div data-mb-exercise="ct-e-4">

**练习 E.4.** 对 quasi-category $C$，比较 $C^\natural$、$C^\sharp$ 和 $C^\flat$ 的标记边。

</div>

<div data-mb-exercise="ct-e-5">

**练习 E.5.** 将定义 E.12 中 $n=2$ 的末角提升条件写成态射的因子分解问题，并用普通范畴的 nerve 说明填充由哪个泛性质给出。

</div>

<div data-mb-exercise="ct-e-6">

**练习 E.6.** 比较 marked simplicial set 与 scaled simplicial set 分别标记什么维度的单纯形。

</div>

<div data-mb-exercise="ct-e-7">

**练习 E.7.** 在严格 $2$-范畴的 scaled nerve 中，$2$-单纯形应记录哪些低维数据？

</div>

<div data-mb-exercise="ct-e-8">

**练习 E.8.** 说明为什么 walking adjunction 比普通有向图多需要 $2$-态射数据。

</div>
