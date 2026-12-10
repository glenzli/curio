# 第五十五章：Sketches、Doctrines 与范畴化理论

群的乘法对所有元素对都有定义，范畴的复合只对靶与源相等的态射对有定义。Sketch 可以指定一个积来容纳前者的输入，或指定一个拉回来容纳后者的输入。本章用这些泛性质描述模型，并计算一个同时指定极限与余极限的 sketch，说明指定图形的种类怎样改变模型范畴。

## 55.1 Sketch

**定义 55.1.** 本章的 sketch 由 $\mathcal U$-小范畴 $\mathcal S$、$\mathcal U$-小族指定锥和 $\mathcal U$-小族指定余锥组成，各锥与余锥的指标范畴也是 $\mathcal U$-小的。纯极限 sketch 只指定锥。有限极限 sketch 进一步要求每个指定锥的指标范畴只有有限条态射，指定锥的总数可以无限。

**定义 55.2.** Sketch $\mathcal S$ 在 $\mathcal C$ 中的模型是函子

$$
M:\mathcal S\to\mathcal C
$$

把指定锥送为极限锥，并把指定余锥送为余极限余锥。模型间的态射为自然变换。模型条件只要求这些指定图形的像有相应的泛性质。

例如令 $\mathcal S$ 包含 $A,B,D$ 和两条态射 $D\to A,D\to B$，指定这个锥为二元积锥。在 $\mathbf{Set}$ 中，模型应使 $M(D)\to M(A)\times M(B)$ 成为双射。给两个模型之间的自然变换时，$D$ 处的分量由 $A,B$ 处的分量和这两个双射唯一决定。

**命题 55.3.** 若 sketch 没有指定锥或余锥，则其 $\mathcal C$-模型范畴就是函子范畴 $\operatorname{Fun}(\mathcal S,\mathcal C)$。

**证明.** 没有指定结构时，模型条件为空条件。满足空条件的函子正是所有函子 $\mathcal S\to\mathcal C$，模型间态射为自然变换，故模型范畴为 $\operatorname{Fun}(\mathcal S,\mathcal C)$。$\square$

## 55.2 有限积理论

**定义 55.4.** 单 sort 的 Lawvere theory 是带有限积的小范畴 $\mathbb T$，并指定对象 $t$，使每个对象都同构于某个有限幂 $t^n$。其在有有限积范畴 $\mathcal C$ 中的模型是保持有限积的函子

$$
\mathbb T\to\mathcal C.
$$

多 sorts 版本指定一族生成对象。若只说“任意带有限积的小范畴”，所得概念比通常的 Lawvere theory 更宽。

**命题 55.5.** 群对象可由有限积理论描述。

**证明.** 群理论有一个 sort $G$，运算 $m:G\times G\to G$、单位 $e:1\to G$、逆 $i:G\to G$，并有结合、单位、逆公理。这些公理都是有限积图上的交换等式。把这些生成对象和态射组织为有限积理论 $\mathbb T_{\mathrm{Grp}}$，保持有限积的函子 $\mathbb T_{\mathrm{Grp}}\to\mathcal C$ 正是 $\mathcal C$ 中满足群公理的群对象。$\square$

## 55.3 Doctrine

**定义 55.6.** 本章把 doctrine 作为统一术语使用：它指定一类结构、相应理论对象及保持该结构的函子，例如：

- finite product doctrine；
- finite limit doctrine；
- regular doctrine；
- coherent doctrine；
- geometric doctrine。

**定义 55.7.** $\mathsf D$-理论是带 $\mathsf D$-结构的小范畴；$\mathsf D$-模型是保持 $\mathsf D$-结构的函子。

**命题 55.8.** 设同一对范畴 $\mathbb T,\mathcal C$ 都配有相容的 $\mathsf D'$ 与 $\mathsf D$ 结构，且任意保 $\mathsf D'$ 结构的函子都保其下的 $\mathsf D$ 结构。则忘掉较强保持条件给出模型范畴的全包含。

**证明.** 假设给出对象集合的包含

$$
\operatorname{Mod}_{\mathsf D'}(\mathbb T,\mathcal C)\subseteq
\operatorname{Mod}_{\mathsf D}(\mathbb T,\mathcal C)
$$

而任意两个保结构函子之间的态射在两边都是自然变换，所以包含为全子范畴。$\square$

## 55.4 Essentially algebraic theories

**定义 55.9.** Essentially algebraic theory 允许部分运算，但其定义域由有限极限条件给出。等价地，它可由有限极限 sketch 表示。

**例子 55.10.** 小范畴构成 essentially algebraic structure：对象集、态射集、源靶、恒等和复合，其中复合只定义在 pullback

$$
\operatorname{Mor}\times_{\operatorname{Ob}}\operatorname{Mor}
$$

上。

**命题 55.11.** 小范畴的定义可由有限极限 sketch 表示。

**证明.** 取两个 sort $O,M$，态射 $s,t:M\to O$ 与 $e:O\to M$。指定由一个箭头的靶 $t$ 与下一个箭头的源 $s$ 形成的拉回，得到可复合二元组，再指定可复合三元组的有限极限锥。复合算子 $c$ 从二元组对象到 $M$。

要求 $se=te=\operatorname{id}_O$，$c(f,g)$ 的源为 $s(f)$，靶为 $t(g)$。在 $M$ 上加入 $c(e(s(f)),f)=f=c(f,e(t(f)))$ 的单位方程，在三元组对象上加入 $c(c(f,g),h)=c(f,c(g,h))$ 的结合方程。图中把这些方程写为两条复合态射相等。指定拉回在 $\mathbf{Set}$ 中恰好提供可复合二元组与三元组，因此一个模型给出一个小范畴，反之由小范畴读取这些数据得到一个模型。自然变换在 $O,M$ 上的分量恰好给出保持所列数据的函子。$\square$

## 55.5 可表现性

**外部输入定理 55.12.** 设 $\kappa$ 是 $\mathcal U$-小的无限正则基数，$\mathcal S$ 是定义 55.1 的纯极限 sketch，且每个指定锥的指标范畴的态射数严格小于 $\kappa$。若 $\mathcal C$ 局部 $\kappa$-可表现，则 $\operatorname{Mod}_{\mathcal C}(\mathcal S)$ 也局部 $\kappa$-可表现，其包含到函子范畴的函子保持 $\kappa$-滤过余极限。特别地，小有限极限 sketch 的 $\mathbf{Set}_{\mathcal U}$-模型范畴局部有限可表现。

这个推论来自小正交类定理。设 $B$ 遍历 $\mathcal C$ 的一小族 $\kappa$-可表现强生成元。对 $A\in\mathcal S$，令 $L_A^B$ 在 $X$ 处取按 $\mathcal S(A,X)$ 索引的 $B$ 的余积。其泛性质给出自然双射

$$
\operatorname{Nat}(L_A^B,M)\cong\mathcal C(B,M(A)).
$$

对指定锥 $A\to D(j)$，函子 $M$ 保持该锥，当且仅当对每个 $B$，沿下面的箭头预复合诱导 Hom 双射。

$$
\operatorname{colim}_{j\in\mathcal J^{\operatorname{op}}}L_{D(j)}^B
\longrightarrow L_A^B.
$$

这个双射比较 $\mathcal C(B,M(A))$ 与 $\lim_j\mathcal C(B,M(D(j)))$，故强生成族可检测 $M(A)\to\lim_j M(D(j))$ 是否为同构。每个 $L_A^B$ 的 $\kappa$-可表现性由 Hom 双射及余极限逐点计算得出，左端的 $\kappa$-可表现性来自集合中 $\kappa$-滤过余极限与 $\kappa$-小极限交换。所以这些箭头的两端都 $\kappa$-可表现，且它们组成小集合。函子范畴局部 $\kappa$-可表现，应用 $\kappa$-正交类定理即得结论。这些 Hom 双射也在逐点计算的 $\kappa$-滤过余极限下保持，故全包含保持该类余极限。[Adámek–Rosický，《Locally Presentable and Accessible Categories》，定理 1.39 的正交类方向、推论 1.40、1.54](https://www.cambridge.org/core/books/abs/locally-presentable-and-accessible-categories/locally-presentable-categories/7C005833BDB95AA2D19654FE35806077)。

**命题 55.13.** 按定义 55.2 取模型间态射时，模型范畴是函子范畴的全子范畴。

**证明.** 模型是满足额外条件的函子 $\mathcal S\to\mathcal C$，态射是自然变换。任意两个模型之间的态射没有额外结构，因为指定锥的保持是对象条件。因此模型范畴嵌入 $\operatorname{Fun}(\mathcal S,\mathcal C)$ 为 full subcategory。$\square$

**命题 55.14.** 若 $F:\mathcal C\to\mathcal D$ 保持 sketch $\mathcal S$ 所指定的极限与余极限类型，则后合成给出模型范畴上的函子

$$
F_*:\operatorname{Mod}_{\mathcal C}(\mathcal S)\to\operatorname{Mod}_{\mathcal D}(\mathcal S).
$$

**证明.** 设 $M:\mathcal S\to\mathcal C$ 是模型。对任一指定锥，$M$ 将其送为 $\mathcal C$ 中的极限锥；因 $F$ 保持这种极限，$FM$ 将其送为 $\mathcal D$ 中的极限锥。指定余锥同理。自然变换经 $F$ 后仍为自然变换，因此后合成确实给出模型范畴之间的函子。$\square$

## 55.6 混合 sketch 的边界

**例子 55.15.** 取由对象 $0,1,X$、两个平行态射 $p,q:1\rightrightarrows X$ 与 $0\to1$ 生成的有限范畴，要求 $p,q$ 预复合 $0\to1$ 后相等。用空图的锥和余锥要求 $1$ 的像为终对象、$0$ 的像为始对象，再指定 $0$ 到两个 $1$ 的相同腿为 $p$ 与 $q$ 的拉回锥。在 $\mathbf{Set}$ 中，一个模型便是带两个按顺序指定的不同点 $a,b$ 的集合。因为 $p,q$ 各从单点集取值，拉回为空恰好要求 $a\ne b$。模型态射是分别保持 $a,b$ 的函数。

令源模型为 $\{a,b,c\}$，目标模型为 $\{a,b\}$，取两条平行模型态射，均固定 $a,b$，分别把 $c$ 送到 $a$ 与 $b$。任何余等化它们的函数都必须把 $a,b$ 送到同一个点。目标若是另一个模型，其指定点必须不同，所以这对平行态射没有余等化子。这个有限混合 sketch 在集合中的模型范畴因而缺少小余极限，超出了定理 55.12 的纯极限假设。

## 练习

[查看本章题解](SOLUTIONS.md#第五十五章)

<div data-mb-exercise="ct-55-1">

**练习 55.1.** 定义 sketch。

</div>

<div data-mb-exercise="ct-55-2">

**练习 55.2.** 定义 sketch 在 $\mathcal C$ 中的模型。

</div>

<div data-mb-exercise="ct-55-3">

**练习 55.3.** 证明空 sketch 的模型范畴是函子范畴。

</div>

<div data-mb-exercise="ct-55-4">

**练习 55.4.** 定义有限积理论。

</div>

<div data-mb-exercise="ct-55-5">

**练习 55.5.** 说明群对象如何由有限积理论描述。

</div>

<div data-mb-exercise="ct-55-6">

**练习 55.6.** 定义 doctrine。

</div>

<div data-mb-exercise="ct-55-7">

**练习 55.7.** 证明 doctrine 越强，模型条件越强。

</div>

<div data-mb-exercise="ct-55-8">

**练习 55.8.** 定义 essentially algebraic theory。

</div>

<div data-mb-exercise="ct-55-9">

**练习 55.9.** 说明小范畴为何是 essentially algebraic structure。

</div>

<div data-mb-exercise="ct-55-10">

**练习 55.10.** 证明小范畴可由有限极限 sketch 表示。

</div>

<div data-mb-exercise="ct-55-11">

**练习 55.11.** 陈述 sketch 模型范畴的可表现性定理。

</div>

<div data-mb-exercise="ct-55-12">

**练习 55.12.** 证明模型范畴是函子范畴的 full subcategory。

</div>

<div data-mb-exercise="ct-55-13">

**练习 55.13.** 证明保持指定极限与余极限的目标函子把 sketch 模型送到 sketch 模型。

</div>
