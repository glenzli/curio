# 第九章：闭范畴、张量-Hom 伴随与 Day 卷积

集合中的二元函数可以转置为到函数集的映射。闭幺半范畴把这件事写成 $-\otimes X\dashv[X,-]$。本章先确定这个伴随如何给出评价，再用第十一章的 coend 把小幺半范畴的张量扩到预层。奇偶分次的算例最后还会给出一个内部 Hom，其两个分量分别放置保度数与换度数的映射。

## 9.1 闭幺半范畴

**定义 9.1.** 幺半范畴 $(\mathcal C,\otimes,\mathbb 1)$ 称为右闭（right closed），若对每个 $X\in\mathcal C$，函子

$$
-\otimes X:\mathcal C\to\mathcal C
$$

有右伴随，记作

$$
[X,-]:\mathcal C\to\mathcal C.
$$

也就是说，有自然同构

$$
\mathcal C(Y\otimes X,Z)\cong\mathcal C(Y,[X,Z]).
$$

若每个 $X\otimes-$ 有右伴随，则称为左闭。兼有两种闭结构时称为双闭。对称性自然识别两个张量函子，所以在对称幺半范畴中左右闭等价。

**例子 9.2.** $\mathbf{Set}$ 对笛卡尔积闭，内部 Hom 为函数集：

$$
[X,Z]=Z^X.
$$

伴随双射为 currying：

$$
\mathbf{Set}(Y\times X,Z)\cong\mathbf{Set}(Y,Z^X).
$$

**例子 9.3.** $\mathbf{Vect}_k$ 对张量积闭，内部 Hom 为线性映射空间 $\operatorname{Hom}_k(X,Z)$，伴随为

$$
\mathbf{Vect}_k(Y\otimes_k X,Z)\cong
\mathbf{Vect}_k(Y,\operatorname{Hom}_k(X,Z)).
$$

## 9.2 评价与伴随单位

**定义 9.4.** 闭结构的评价态射是伴随双射下 $\operatorname{id}_{[X,Z]}$ 的转置：

$$
\operatorname{ev}_{X,Z}:[X,Z]\otimes X\to Z.
$$

对任意 $f:Y\otimes X\to Z$，其 curry 化 $\bar f:Y\to[X,Z]$ 满足

$$
\operatorname{ev}_{X,Z}\circ(\bar f\otimes\operatorname{id}_X)=f
$$

成立。$\operatorname{id}_{Y\otimes X}$ 的转置 $\eta^X_Y:Y\to[X,Y\otimes X]$ 是伴随单位，$\operatorname{ev}_{X,Z}$ 是余单位。转置可写为 $\bar f=[X,f]\circ\eta^X_Y$。

内部 Hom 对 $X$ 反变、对 $Z$ 协变。给定 $u:X'\to X$、$v:Z\to Z'$，态射 $[X,Z]\to[X',Z']$ 是复合

$$
[X,Z]\otimes X'
\xrightarrow{\operatorname{id}\otimes u}
[X,Z]\otimes X
\xrightarrow{\operatorname{ev}_{X,Z}} Z
\xrightarrow{v} Z'
$$

的伴随转置。恒等与复合由转置的唯一性给出。

**命题 9.5.** 在右闭幺半范畴中，函子 $-\otimes X$ 保持所有存在的小余极限。

**证明.** $-\otimes X$ 是左伴随，应用定理 4.7。$\square$

## 9.3 笛卡尔闭范畴

**定义 9.6.** 有有限积的范畴 $\mathcal C$ 若对每个 $X$，积函子 $-\times X$ 有右伴随 $(-)^X$，则称 $\mathcal C$ 为笛卡尔闭范畴（cartesian closed category）。

**例子 9.7.** $\mathbf{Set}$ 的指数已在例子 9.2 算出。对小范畴 $\mathcal C$，预层 $X,Z$ 的指数为

$$
Z^X(U)=\operatorname{Nat}(yU\times X,Z).
$$

限制沿 $yU$ 变量预复合。由定理 5.3，任意 $P$ 是可表预层的小余极限。积 $-\times X$ 逐点计算并保持该余极限，因为每个 $-\times X(U)$ 为左伴随。于是 $\operatorname{Nat}(P,Z^X)$ 和 $\operatorname{Nat}(P\times X,Z)$ 都是各个 $\operatorname{Nat}(yU\times X,Z)$ 沿元素范畴的相容族，所得双射对 $P,Z$ 自然。

读到[第十四章](14_sites_sheaves_and_topoi.md)后，同一公式也能计算层的指数。若 $X,Z$ 为层且 $S\subseteq yU$ 是覆盖筛，对层化后的映射 $aS\to a(yU)$，沿它预复合给出的 Hom 映射按伴随恰是层条件的双射。因此 $aS\to a(yU)$ 是同构。层化保积，所以 $a(S\times X)\cong a(yU\times X)$，再用层化伴随便得 $\operatorname{Nat}(yU\times X,Z)\cong\operatorname{Nat}(S\times X,Z)$。这就是上一段构造的 $Z^X$ 的层条件。层的积由预层范畴计算，故同一自然双射给出层范畴中的指数。

**命题 9.8.** 在有有限积的范畴中，若两对数据 $(E,\operatorname{ev})$、$(E',\operatorname{ev}')$ 都给出 $Z$ 对 $X$ 的指数，则有唯一同构 $i:E\to E'$ 满足 $\operatorname{ev}'\circ(i\times\operatorname{id}_X)=\operatorname{ev}$。

**证明.** $Z^X$ 表示函子

$$
Y\longmapsto\mathcal C(Y\times X,Z).
$$

两个指数各自的评价态射是该表示的反变泛元素。由命题 2.9 及其相应的结构化表述，两者之间存在唯一保持泛元素的同构。这里保持泛元素的等式就是 $\operatorname{ev}'\circ(i\times\operatorname{id}_X)=\operatorname{ev}$。$\square$

## 9.4 Day 卷积

**定义 9.9.** 设 $\mathcal C$ 为小幺半范畴，$\widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})$。预层 $P,Q$ 的 Day 卷积由公式

$$
(P\star Q)(c)=
\int^{a,b\in\mathcal C}
P(a)\times Q(b)\times\mathcal C(c,a\otimes b)
$$

定义。应用命题 11.8，元素由三元组 $(p,q,h)$ 代表，其中 $p\in P(a)$、$q\in Q(b)$、$h:c\to a\otimes b$。对 $u:a\to a'$、$v:b\to b'$ 及 $p'\in P(a')$、$q'\in Q(b')$，生成关系为

$$
(P(u)(p'),\,Q(v)(q'),\,h)\sim(p',\,q',\,(u\otimes v)\circ h).
$$

关系在 $h$ 的预复合下保持，所以沿 $c'\to c$ 的限制由预复合给出。$P,Q$ 的自然变换分别作用在 $p,q$ 上，并由自然性保持该关系。这给出双函子 $\star$。

也可把卷积读作一次点态 Kan 延拓。令 $(P\boxtimes Q)(a,b)=P(a)\times Q(b)$，沿 $\otimes^{\operatorname{op}}:(\mathcal C\times\mathcal C)^{\operatorname{op}}\to\mathcal C^{\operatorname{op}}$ 作左延拓。定理 6.5 的逗号范畴对象由 $h:c\to a\otimes b$ 标记，逗号范畴中的态射在余极限中施加的正是上面的关系，所以点态公式给出同一个预层。

**外部输入定理 9.10.** Day 卷积使 $\widehat{\mathcal C}$ 成为幺半范畴，单位为 $y(\mathbb1)$。Yoneda 嵌入

$$
y:\mathcal C\to\widehat{\mathcal C}
$$

是强幺半函子，带有结构同构

$$
y(a)\star y(b)\cong y(a\otimes b).
$$

卷积相干性是外部输入。以 $\mathcal C^{\operatorname{op}}$ 为 Day 构造的源，卷积公式中的核是 $\mathcal C(c,a\otimes b)$。其式 (3.1) 与定理 3.3 给出这里使用的张量、单位与相干性。[Day，《On Closed Categories of Functors》，§3](https://people.math.rochester.edu/faculty/doug/otherpapers/DayReport.pdf#page=19)。

对可表预层，设 $p:a'\to a$、$q:b'\to b$、$h:c\to a'\otimes b'$。把三元组送到 $(p\otimes q)\circ h$，得到自然映射到 $\mathcal C(c,a\otimes b)$。关系保证良定义，且每个三元组都等价于 $(\operatorname{id}_a,\operatorname{id}_b,(p\otimes q)\circ h)$。这直接给出定理中的可表预层计算。

结合相容性也可在代表元上检查。把两层 coend 的结构态射复合，可用 $p:a'\to a$、$q:b'\to b$、$r:d'\to d$ 与 $h:c\to(a'\otimes b')\otimes d'$ 表示三重卷积中的元素。结合约束重加 $h$ 的括号，于是 Yoneda 结构同构的两种复合分别给出

$$
\alpha_{a,b,d}\bigl((p\otimes q)\otimes r\bigr)h,\qquad
\bigl(p\otimes(q\otimes r)\bigr)\alpha_{a',b',d'}h.
$$

这两个箭头由 $\alpha$ 的自然性相等。单位条件在 $f:b'\to\mathbb1$ 与 $p:a'\to a$ 的代表上也可用 coend 关系先将 $f$ 合入结构态射，再比较 $\lambda_a(\operatorname{id}_{\mathbb1}\otimes p)$ 与 $p\lambda_{a'}$。它们由左单位约束的自然性相等，右单位条件使用右单位约束。
## 9.5 闭结构的基本计算

**命题 9.11（单位的内部 Hom）.** 在右闭幺半范畴中，对任意对象 $Z$ 有自然同构

$$
[\mathbb1,Z]\cong Z.
$$

**证明.** 对任意 $Y$，由闭结构和右单位约束有自然双射

$$
\mathcal C(Y,[\mathbb1,Z])
\cong
\mathcal C(Y\otimes\mathbb1,Z)
\cong
\mathcal C(Y,Z).
$$

因此 $[\mathbb1,Z]$ 与 $Z$ 表示同一 Hom 函子，由表示对象唯一性得到自然同构。$\square$

**命题 9.12（指数律）.** 在右闭幺半范畴中存在自然同构

$$
[X\otimes Y,Z]\cong [X,[Y,Z]].
$$

**证明.** 对任意 $T$，连续使用闭结构与结合约束得到

$$
\begin{aligned}
\mathcal C(T,[X\otimes Y,Z])
&\cong \mathcal C(T\otimes(X\otimes Y),Z)\\
&\cong \mathcal C((T\otimes X)\otimes Y,Z)\\
&\cong \mathcal C(T\otimes X,[Y,Z])\\
&\cong \mathcal C(T,[X,[Y,Z]]).
\end{aligned}
$$

这些双射由结合约束和张量–Hom 伴随给出，对 $T,X,Y,Z$ 自然，$X,Y$ 取反变方向。由 Yoneda 引理得到所需自然同构。$\square$

**例子 9.13（偏序中的闭结构）.** 把有有限交的偏序集 $P$ 视为范畴，空交为最大元。笛卡尔闭结构要求对每个 $x,z\in P$，存在元素 $z^x$，使得对所有 $y\in P$ 有

$$
y\wedge x\le z
\quad\Longleftrightarrow\quad
y\le z^x.
$$

这里 $z^x$ 是满足 $y\wedge x\le z$ 的最大元素，称为 Heyting 蕴含。

**例子 9.14（非闭的幺半结构）.** $(\mathbf{Set},\sqcup,\varnothing)$ 是对称幺半范畴，但不是闭幺半范畴。若对某个非空集合 $X$，函子 $-\sqcup X$ 有右伴随，则它作为左伴随必须保持初对象。然而

$$
\varnothing\sqcup X\cong X\ne\varnothing,
$$

矛盾。因此幺半结构本身不保证闭结构存在。

**命题 9.15（Day 卷积的单位计算）.** 设 $\mathcal C$ 为小幺半范畴。在 Day 卷积下，预层 $y(\mathbb1)=\mathcal C(-,\mathbb1)$ 是单位对象；即对任意预层 $P$ 有自然同构

$$
y(\mathbb1)\star P\cong P,\qquad
P\star y(\mathbb1)\cong P.
$$

**证明.** 在左单位算式中，用定理 11.13 把双重 coend 分为两层，先对 $a$ 求值。固定 $b$ 时，由集合的积函子保持余极限，可把 $P(b)$ 提到内层 coend 外。由协变 co-Yoneda，内层变为 $\mathcal C(c,\mathbb1\otimes b)$，再由左单位约束得到

$$
(y(\mathbb1)\star P)(c)
\cong
\int^b P(b)\times\mathcal C(c,\mathbb1\otimes b)
\cong
\int^b P(b)\times\mathcal C(c,b)
\cong P(c).
$$

最后一步是反变 co-Yoneda。所有同构对 $c,P$ 自然。右单位先对 $b$ 求值，再由右单位约束作同一计算。$\square$

## 9.6 奇偶分次集合的卷积与内部 Hom

**例子 9.16.** 对第八章的离散奇偶度数范畴 $\mathcal G$，预层就是一对集合 $P=(P_0,P_1)$，态射就是一对保度数的函数。由例子 11.14，

$$
(P\star Q)_d=\coprod_{i+j=d}P_i\times Q_j.
$$

例如取 $P_0=\{a,b\}$、$P_1=\{c\}$，以及 $M_0=\{e\}$、$M_1=\{t\}$。略去可由元素名字恢复的余并标签，两个分量为

$$
(P\star M)_0\cong\{(a,e),(b,e),(c,t)\},\qquad
(P\star M)_1\cong\{(a,t),(b,t),(c,e)\}.
$$

卷积的单位 $I=y(0)$ 在偶度上为单点集，在奇度上为空集。交换一个元素对的两个分量给出对称性，因为 $i+j=j+i$。结合约束重加三元组的括号。对固定的各个度数，五边形、三角形与六边形的两条路径给出同样次序的元素和同样的余并标签，故这是对称幺半结构。

**命题 9.17.** 这个奇偶分次的幺半范畴是闭的，内部 Hom 由下式给出。

$$
[Q,R]_d=\prod_{j\in G}\mathbf{Set}(Q_j,R_{d+j}).
$$

**证明.** 态射 $P\star Q\to R$ 逐项等价于一族函数 $P_i\times Q_j\to R_{i+j}$。对每个 $i,j$ 使用例子 9.2 的集合转置，再按 $i$ 归并各个 $j$，就得到一族函数 $P_i\to\prod_j\mathbf{Set}(Q_j,R_{i+j})$，即 $P\to[Q,R]$。这两个构造互逆且对 $P,Q,R$ 自然。评价把 $\bigl((f_j)_j,q\bigr)$ 送到 $f_j(q)$，其中 $q\in Q_j$。$\square$

分次集合之间的普通态射对应 $[Q,R]_0$，而 $[Q,R]_1$ 记录把两种度数互换的函数族。第十章会在这个内部 Hom 中施加与复合相容的等式，直接得到一个富自然变换对象。

## 练习

[查看本章题解](SOLUTIONS.md#第九章)

<div data-mb-exercise="ct-9-1">

**练习 9.1.** 写出 $\mathbf{Set}$ 中评价映射 $Z^X\times X\to Z$，并验证 curry 化公式。

</div>

<div data-mb-exercise="ct-9-2">

**练习 9.2.** 证明若 $\mathcal C$ 是闭幺半范畴，则 $-\otimes X$ 保持初对象。

</div>

<div data-mb-exercise="ct-9-3">

**练习 9.3.** 对有限维向量空间，比较内部 Hom 与对偶张量 $X^*\otimes Z$。

</div>

<div data-mb-exercise="ct-9-4">

**练习 9.4.** 使用 Yoneda 引理验证 $y(a)\star y(b)$ 的值应同构于 $\mathcal C(-,a\otimes b)$。

</div>

<div data-mb-exercise="ct-9-5">

**练习 9.5.** 在例子 9.16 的范畴中取 $\Pi=y(1)$。用 coend 的逐度公式计算 $\Pi\star P$ 的两个分量及 $\Pi\star\Pi$，并判断 $\Pi$ 是否为卷积的单位。

</div>

<div data-mb-exercise="ct-9-6">

**练习 9.6.** 证明命题 9.11 中的同构对 $Z$ 自然。

</div>

<div data-mb-exercise="ct-9-7">

**练习 9.7.** 在笛卡尔闭范畴中，把命题 9.12 写成通常的指数律 $(Z^Y)^X\cong Z^{X\times Y}$。

</div>

<div data-mb-exercise="ct-9-8">

**练习 9.8.** 证明若 $X\ne\varnothing$，则 $-\sqcup X:\mathbf{Set}\to\mathbf{Set}$ 不可能有右伴随。

</div>

<div data-mb-exercise="ct-9-9">

**练习 9.9.** 用 co-Yoneda 逐步计算 $P\star y(\mathbb1)$。

</div>

<div data-mb-exercise="ct-9-10">

**练习 9.10.** 设 $P$ 为有有限交的偏序集。证明 $P$ 作为范畴是笛卡尔闭范畴，当且仅当对每个 $x$，映射 $(-)\wedge x$ 在偏序意义下有右伴随。

</div>
