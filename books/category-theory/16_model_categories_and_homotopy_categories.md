# 第十六章：模型范畴与同伦范畴

若决定把范畴中的一族态射当作等价，首先可以形式地为它们添加逆，得到普通局部化。若还要算出局部化之后的态射，Quillen 模型结构提供两种替换：替换源和靶，然后在替换对象之间取同伦类。下面先写出这两种替换，再用一条箭头的例子区分局部化的定义与计算手段。

## 16.1 模型范畴的定义

**定义 16.1.** 模型范畴是完备且余完备的范畴 $\mathcal M$，配有三类态射：

- 弱等价 $W$。
- 纤维化 $Fib$。
- 余纤维化 $Cof$。

三类都包含同构，并在箭头范畴中对 retract 封闭。对可复合的 $f,g$，若 $f,g,gf$ 中任意两条是弱等价，第三条也是。还要求定义 16.2 的提升公理，以及两种对箭头函子性的分解：

1. 先余纤维化，再纤维化且弱等价。
2. 先余纤维化且弱等价，再纤维化。

同时为弱等价的纤维化和余纤维化分别称为平凡纤维化、平凡余纤维化。

**定义 16.2.** 提升公理要求：若 $i$ 是余纤维化且 $p$ 是纤维化，并且二者之一是弱等价，则任意交换方块

$$
\begin{matrix}
A&\to&X\\
\downarrow i&&\downarrow p\\
B&\to&Y
\end{matrix}
$$

存在对角填充 $B\to X$。

若 $\varnothing\to X$ 是余纤维化，称 $X$ 为余纤维对象（cofibrant）。若 $Y\to *$ 是纤维化，称 $Y$ 为纤维对象（fibrant）。把 $\varnothing\to X$ 按第一种方式分解得到余纤维替换 $QX\xrightarrow{\sim}X$，把 $Y\to *$ 按第二种方式分解则得到纤维替换 $Y\xrightarrow{\sim}RY$。

两种分解和提升公理给出第五十四章的两组弱因子化系统 $(Cof,Fib\cap W)$ 与 $(Cof\cap W,Fib)$。例如，若 $u$ 对所有平凡纤维化都有左提升性质，把它分解成 $u=pi$，其中 $i$ 是余纤维化、$p$ 是平凡纤维化。对左边 $u$、右边 $p$、上边 $i$、下边恒等态射的方块作提升，便把 $u$ 写成箭头范畴中 $i$ 的 retract。因此 $u$ 也是余纤维化。其他判据用同一个 retract 论证或其对偶。

**例子 16.3.** 拓扑空间、单纯集、链复形在适当选择弱等价、纤维化、余纤维化后都有模型结构。单纯集上的 Kan-Quillen 模型结构以弱同伦等价为弱等价，以 Kan fibration 为纤维化。

## 16.2 形式取逆与同伦范畴

**定义 16.4.** 模型范畴 $\mathcal M$ 的同伦范畴 $\operatorname{Ho}(\mathcal M)$ 是把弱等价形式反演得到的局部化

$$
\mathcal M[W^{-1}].
$$

意思是给出函子 $\ell:\mathcal M\to\mathcal M[W^{-1}]$。对每个普通范畴 $\mathcal D$，沿 $\ell$ 预复合识别 $\mathcal M[W^{-1}]\to\mathcal D$ 的函子与 $\mathcal M\to\mathcal D$ 中把 $W$ 送为同构的函子，也识别二者之间的自然变换。这一定义只需指定范畴和要反演的态射，同样适用于下例中的普通范畴。

**反演一条箭头。** 取 $[1]=\{0\xrightarrow{w}1\}$，要求反演 $w$。加上逆箭头 $w^{-1}:1\to0$，再施加 $w^{-1}w=\operatorname{id}_0$、$ww^{-1}=\operatorname{id}_1$。每条态射串都可由这两个关系缩短，故所得群胚 $J$ 有两个对象，任意两个对象之间都恰有一条态射。给定 $[1]\to\mathcal D$ 使 $w$ 的像可逆，$w^{-1}$ 只能送到该像的逆，因而得到唯一延拓。对 $w$ 的自然性也蕴涵对 $w^{-1}$ 的自然性，因为可在交换等式两边分别复合逆态射。这验证了局部化的泛性质。特别地，$J$ 等价于终范畴。

**外部输入定理 16.5.** 设 $\mathcal M$ 是模型范畴。若 $QA$ 是 $A$ 的余纤维替换，$RB$ 是 $B$ 的纤维替换，则

$$
\operatorname{Ho}(\mathcal M)(A,B)\cong[QA,RB],
$$

其中右侧为态射按模型范畴中的同伦关系取商。具体地，把折叠映射 $QA\amalg QA\to QA$ 分解为余纤维化 $QA\amalg QA\to\operatorname{Cyl}(QA)$ 后接平凡纤维化。若两条态射 $QA\to RB$ 可经 $\operatorname{Cyl}(QA)\to RB$ 限制得到，就称它们左同伦。对余纤维源和纤维靶，左同伦和对偶定义的右同伦一致，并给出上述商。在单纯模型范畴中，该集合为 $\pi_0\operatorname{Map}_{\mathcal M}(QA,RB)$，见第二十九章。

## 16.3 Quillen 伴随

**定义 16.6.** 两个模型范畴之间的伴随

$$
F:\mathcal M\rightleftarrows\mathcal N:G
$$

称为 Quillen 伴随，若 $F$ 保持余纤维化和平凡余纤维化；等价地，$G$ 保持纤维化和平凡纤维化。

**命题 16.13.** Quillen 伴随的左伴随保持 cofibrant 对象，右伴随保持 fibrant 对象。

**证明.** 设 $F:\mathcal M\rightleftarrows\mathcal N:G$ 为 Quillen 伴随。若 $X$ cofibrant，则初对象到 $X$ 的态射 $\varnothing\to X$ 是余纤维化。左伴随保持初对象，并保持余纤维化，因此

$$
\varnothing\cong F\varnothing\to FX
$$

是余纤维化，故 $FX$ cofibrant。右伴随保持终对象和纤维化，对偶得到它保持 fibrant 对象。$\square$

**定义 16.7.** 若 Quillen 伴随的导出伴随（外部输入定理 16.8）是普通范畴的伴随等价，则称原伴随为 Quillen 等价。

**外部输入定理 16.8.** Quillen 伴随诱导总左导出函子和总右导出函子

$$
\mathbb L F:\operatorname{Ho}(\mathcal M)\rightleftarrows
\operatorname{Ho}(\mathcal N):\mathbb R G.
$$

构造上，左导出函子由先取 cofibrant replacement 再施加 $F$ 给出；右导出函子由先取 fibrant replacement 再施加 $G$ 给出。完整证明依赖模型范畴 replacement、Ken Brown 引理和同伦范畴局部化的泛性质，来源见 Quillen、Hovey 和 Hirschhorn。

实际检验 Quillen 等价时，可取任意余纤维对象 $A\in\mathcal M$ 与任意纤维对象 $B\in\mathcal N$。条件是每条 $FA\to B$ 为弱等价当且仅当它的伴随态射 $A\to GB$ 为弱等价。若已知导出伴随是等价，这由模型范畴中弱等价恰为在同伦范畴中变成同构的态射推出。反过来，对 $FA$ 的纤维替换施用这个条件，得到导出单位为同构。对 $GB$ 的余纤维替换施用条件，得到导出余单位为同构。[Hovey, *Model Categories*, §1.2–1.3](https://www.ams.org/books/surv/063/)

## 16.4 从模型范畴到 $\infty$-范畴

**定义 16.10.** 相对范畴（relative category）是范畴 $\mathcal C$ 连同一个含所有对象和恒等态射的子范畴 $W\subseteq\mathcal C$。$W$ 中态射称为弱等价。模型范畴给出相对范畴 $(\mathcal M,W)$，但相对范畴本身不包含纤维化、余纤维化和分解资料。

**外部输入定理 16.9.** 相对范畴 $(\mathcal M,W)$ 的单纯局部化（例如 hammock 模型）经适当纤维替换后可取同伦相干 nerve，得到反演 $W$ 的 $\infty$-范畴。若 $F\dashv G$ 是模型范畴间的 Quillen 伴随，则余纤维对象上的 $F$ 和纤维对象上的 $G$ 诱导局部化之间的高阶导出伴随。对它取同伦范畴便得到定理 16.8 的普通导出伴随。第二十九章写出局部化泛性质，并在推论 29.13 使用这条比较。[Hinich, Dwyer–Kan localization revisited, §1](https://arxiv.org/abs/1311.4128) [Mazel-Gee, Quillen adjunctions induce adjunctions of quasicategories, 定理 2.1](https://arxiv.org/abs/1501.03146)

## 16.5 离散模型结构与同伦范畴的边界

**命题 16.11（离散模型结构）.** 若 $\mathcal C$ 完备且余完备，则存在一个模型结构，其弱等价为同构，纤维化和余纤维化为所有态射。

**证明.** 同构对复合、逆和 retract 封闭，因此满足 2-out-of-3 和 retract 闭性。提升公理中，若 $i$ 或 $p$ 是平凡的，则它是同构；含一个同构边的交换方块可用该同构构造唯一对角填充。分解为“平凡余纤维化后接纤维化”时可取

$$
X\xrightarrow{\operatorname{id}_X}X\xrightarrow{f}Y
$$

分解为“余纤维化后接平凡纤维化”时可取

$$
X\xrightarrow{f}Y\xrightarrow{\operatorname{id}_Y}Y.
$$

其中恒等态射是同构，所有态射都是纤维化和余纤维化。故 Quillen 公理成立。$\square$

**例子 16.12.** 在命题 16.11 的模型结构中，所有对象既 cofibrant 又 fibrant，同伦范畴就是 $\mathcal C$ 本身。这个例子说明模型范畴公理允许“没有额外同伦识别”的退化情形。

**例子 16.14（同伦范畴的边界）.** 在单纯集的空间模型中，从点到 $S^2$ 的导出映射空间是 $S^2$ 的同伦型，从点到点的映射空间可缩。二者的连通分支集都是单点，因而在同伦范畴中给出相同的 Hom 集类型。映射空间的二阶同伦群区分了它们。第十八章给出同伦范畴等价而高阶范畴不等价的例子。

同伦范畴的 Hom 集只需算出态射的同伦类。要把同伦及它们之间的关系也放进范畴，先要有记录这些资料的对象。第十七章用单纯集完成这一步，第二十九章再回到反演弱等价的泛性质。[第十七章](17_simplicial_sets_and_quasicategories.md) [第二十九章](29_relative_categories_simplicial_localization_and_model_comparisons.md)

## 练习

[查看本章题解](SOLUTIONS.md#第十六章)

<div data-mb-exercise="ct-16-1">

**练习 16.1.** 写出 2-out-of-3 公理。

</div>

<div data-mb-exercise="ct-16-2">

**练习 16.2.** 定义平凡纤维化和平凡余纤维化。

</div>

<div data-mb-exercise="ct-16-3">

**练习 16.3.** 在链复形范畴中，说明 quasi-isomorphism 为什么是弱等价候选。

</div>

<div data-mb-exercise="ct-16-4">

**练习 16.4.** 解释同伦范畴为什么可能丢失高阶同伦信息。

</div>

<div data-mb-exercise="ct-16-5">

**练习 16.5.** 查阅 Kan fibration 的 horn lifting 定义，并与第十七章 quasi-category 的 inner horn 条件比较。

</div>

<div data-mb-exercise="ct-16-6">

**练习 16.6.** 证明相对范畴的弱等价若取全部同构，则局部化等价于原范畴。

</div>

<div data-mb-exercise="ct-16-7">

**练习 16.7.** 在离散模型结构中验证提升公理。

</div>

<div data-mb-exercise="ct-16-8">

**练习 16.8.** 证明 Quillen 伴随的左伴随保持 cofibrant 对象。

</div>

<div data-mb-exercise="ct-16-9">

**练习 16.9.** 说明相对范畴数据为什么不足以定义 cofibrant replacement。

</div>

<div data-mb-exercise="ct-16-10">

**练习 16.10.** 解释为什么同伦范畴等价弱于 Quillen 等价。

</div>
