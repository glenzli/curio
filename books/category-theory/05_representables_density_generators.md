# 第五章：可表函子、密度与生成元

在[第二章的单箭头算例](02_universal_properties_and_yoneda.md)中，两条 $y1\to P$ 在沿 $y0\to y1$ 限制后重合。把两份 $y1$ 沿这份 $y0$ 取推出，再添上来自 $b$ 的另一份 $y0$，就能得到原来的 $P$。一般的预层怎样决定要取哪些可表预层，以及在余极限中要施加哪些相容关系？元素范畴记录这些数据，密度定理再用它们写出余极限。

元素范畴与密度定理中的 $\mathcal C$ 为 $\mathcal U$-小范畴，预层取值于 $\mathbf{Set}_{\mathcal U}$。生成元与投射对象的一般定义也适用于较大的范畴，例如 $\mathbf{Set}_{\mathcal U}$ 和 $\mathbf{Grp}$。

## 5.1 元素范畴

**定义 5.1.** 设
$P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$ 为预层。元素范畴（category of elements）$\int_{\mathcal C}P$ 定义如下：

- 对象是二元组 $(C,x)$，其中 $C\in\mathcal C$ 且 $x\in P(C)$。
- 从 $(C,x)$ 到 $(D,y)$ 的态射是态射 $f:C\to D$，满足
  $$
  P(f)(y)=x.
  $$

复合由 $\mathcal C$ 中复合给出。

其对象集是 $\mathcal U$-小余并
$\coprod_{C\in\operatorname{Ob}(\mathcal C)}P(C)$，态射集是
$\operatorname{Mor}(\mathcal C)$ 与两端元素数据的一个子集；故
$\int_{\mathcal C}P$ 为 $\mathcal U$-小范畴。

**命题 5.2.** $\int_{\mathcal C}P$ 是范畴。

**证明.** 若 $f:(C,x)\to(D,y)$ 与 $g:(D,y)\to(E,z)$，则 $P(f)(y)=x$ 且 $P(g)(z)=y$。由反变函子性，

$$
P(g\circ f)(z)=P(f)(P(g)(z))=P(f)(y)=x.
$$

故 $g\circ f$ 是 $(C,x)\to(E,z)$ 的态射。恒等态射条件由 $P(\operatorname{id}_C)=\operatorname{id}_{P(C)}$ 得到。$\square$

对例子 2.16 的 $P$，元素范畴有四个对象 $(0,a),(0,b),(1,u),(1,v)$。只有两条非恒等态射，从 $(0,a)$ 分别到 $(1,u)$ 和 $(1,v)$，因为 $P(s)(u)=P(s)(v)=a$。$(0,b)$ 是孤立对象。第二章看到的两个相同限制现在是共用源 $(0,a)$ 的两条箭头。

## 5.2 预层是可表预层的余极限

**定理 5.3（预层密度定理）.** 对任意预层
$P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$，存在预层范畴中的自然同构

$$
P\cong\operatorname{colim}_{(C,x)\in\int_{\mathcal C}P} yC
$$

其中 $yC=\mathcal C(-,C)$。

**证明.** 元素 $x\in P(C)$ 由 Yoneda 引理对应自然变换

$$
yC\to P.
$$

这些自然变换组成从图形 $(C,x)\mapsto yC$ 到 $P$ 的余锥。确实，元素范畴中 $f:(C,x)\to(D,y)$ 满足 $P(f)(y)=x$，Yoneda 对应下正是沿 $y(f)$ 预复合后的相容条件。该余锥诱导态射

$$
\operatorname{colim}_{(C,x)}yC\to P.
$$

逐对象在 $A\in\mathcal C$ 处计算。由于预层范畴的余极限逐点计算，左边在 $A$ 处是集合

$$
\operatorname{colim}_{(C,x)}\mathcal C(A,C).
$$

记这个映射为 $\Theta_A$。

先证满射。给定 $a\in P(A)$，三元组 $(A,a,\operatorname{id}_A)$ 给出左边元素，且

$$
\Theta_A(A,a,\operatorname{id}_A)=P(\operatorname{id}_A)(a)=a.
$$

再证单射。设

$$
\Theta_A(C,x,f)=\Theta_A(D,y,g),
$$

即

$$
P(f)(x)=P(g)(y)=a\in P(A).
$$

在元素范畴中，$(A,a)$ 是对象，且 $f:A\to C$ 给出态射

$$
(A,a)\to(C,x)
$$

因为 $P(f)(x)=a$；同理 $g:A\to D$ 给出态射 $(A,a)\to(D,y)$。在余极限集合

$$
\operatorname{colim}_{(E,z)}\mathcal C(A,E)
$$

中，态射 $(A,a)\to(C,x)$ 把 $\operatorname{id}_A\in\mathcal C(A,A)$ 与 $f\in\mathcal C(A,C)$ 识别；态射 $(A,a)\to(D,y)$ 把 $\operatorname{id}_A$ 与 $g$ 识别。因此 $(C,x,f)$ 与 $(D,y,g)$ 代表同一等价类。故 $\Theta_A$ 为单射。

对态射 $u:A'\to A$，左边的限制把 $(C,x,f)$ 送到 $(C,x,f u)$；右边限制为 $P(u)$。于是

$$
P(u)\Theta_A(C,x,f)=P(u)P(f)(x)=P(fu)(x)=\Theta_{A'}(C,x,fu),
$$

所以 $\Theta$ 自然。若 $\sigma:P\Rightarrow Q$，它诱导元素范畴之间的函子 $(C,x)\mapsto(C,\sigma_C(x))$，并在态射上保持底层箭头。由 $\sigma_A P(f)=Q(f)\sigma_C$，$\Theta$ 与这个函子诱导的余极限态射交换。因此所得预层同构对 $P$ 自然。$\square$

**注 5.4.** 该定理说明 Yoneda 嵌入 $y:\mathcal C\to\widehat{\mathcal C}$ 是稠密的，即预层范畴中的每个对象都是可表预层的典范余极限。

现在把例子 2.16 的元素范畴代入定理 5.3。两条非恒等态射在余极限图形中都是 $y(s):y0\to y1$，分别指向由 $u,v$ 标记的两份 $y1$。图形还含由 $b$ 标记的孤立项 $y0$。给出这个图形上的余锥，相当于给出一个推出图形上的余锥及从孤立项出发的一条态射，所以

$$
P\cong (y1\sqcup_{y0}y1)\sqcup y0.
$$

由命题 3.12，右边的余极限逐点计算。在 $0$ 处，两份 $y1(0)$ 的单点通过 $y0(0)$ 识别为 $a$，孤立项的单点为 $b$。在 $1$ 处，$y0(1)=\varnothing$，两份 $y1(1)$ 各留下一个点 $u,v$。它们限制后都落到刚才识别出的 $a$。这同时恢复了 $P$ 的两个取值和限制函数。

## 5.3 生成元与检测态射

**定义 5.5.** 设 $\mathcal C$ 局部小。对象族 $\mathcal G\subseteq\operatorname{Ob}(\mathcal C)$ 称为生成族（generating family），若对任意不同态射 $f,g:X\rightrightarrows Y$，存在 $G\in\mathcal G$ 和态射 $u:G\to X$，使得

$$
f u\neq g u.
$$

单个对象 $G$ 若组成生成族，则称为生成元（generator）。

**命题 5.6.** 在预层范畴 $\widehat{\mathcal C}$ 中，可表预层族 $\{yC\}_{C\in\mathcal C}$ 是生成族。

**证明.** 设 $\alpha,\beta:P\rightrightarrows Q$ 是不同自然变换。则存在 $C\in\mathcal C$ 和 $x\in P(C)$ 使得

$$
\alpha_C(x)\neq\beta_C(x).
$$

由 Yoneda 引理，$x$ 对应自然变换 $\bar x:yC\to P$。于是

$$
(\alpha\bar x)_C(\operatorname{id}_C)=\alpha_C(x)\neq\beta_C(x)=(\beta\bar x)_C(\operatorname{id}_C),
$$

所以 $\alpha\bar x\neq\beta\bar x$。$\square$

## 5.4 投射对象

**定义 5.7.** 若对象 $P$ 满足对任意满态射 $e:X\to Y$ 和任意态射 $f:P\to Y$，存在提升 $\tilde f:P\to X$ 使 $e\tilde f=f$，则称 $P$ 为投射对象（projective object）。

若事先选定一类态射 $\mathcal E$，且只对 $e\in\mathcal E$ 要求此性质，则称 $P$ 相对于 $\mathcal E$ 投射。

**命题 5.8.** 在预层范畴 $\widehat{\mathcal C}$ 中，满态射恰为逐点满射，每个可表预层 $yC$ 都是投射对象。

**证明.** 逐点满射可以在每个对象处右消去，所以是满态射。反过来，设 $\alpha:P\to Q$ 是满态射。在推出 $Q\sqcup_PQ$ 中，两条从 $Q$ 出发的结构映射沿 $\alpha$ 预复合后相等，因此它们相等。推出在预层范畴逐点计算。若某个 $q\in Q(C)$ 不在 $\alpha_C$ 的像中，$q$ 在集合推出的两个 $Q(C)$ 副本中的像不同，因为推出的商关系只识别 $\alpha_C$ 的像中的对应元素，矛盾。因此 $\alpha$ 逐点满。

现在给定态射 $f:yC\to Q$，其 Yoneda 对应元素为 $q\in Q(C)$。由于 $\alpha_C$ 满，取 $p\in P(C)$ 使 $\alpha_C(p)=q$。$p$ 对应的态射 $\tilde f:yC\to P$ 满足 $\alpha\tilde f=f$，因为二者在 Yoneda 对应下都给出 $q$。$\square$

## 5.5 生成与稠密的边界条件

**命题 5.9.** 小对象族 $\mathcal G$ 是 $\mathcal C$ 的生成族，当且仅当函子

$$
(\mathcal C(G,-))_{G\in\mathcal G}:\mathcal C\to\prod_{G\in\mathcal G}\mathbf{Set}
$$

忠实。

**证明.** 目标为集合范畴的积，其中的态射是一族函数。上述函子把态射 $f:X\to Y$ 送到族

$$
(fu:G\to Y)_{G\in\mathcal G,\ u:G\to X}.
$$

它忠实当且仅当任意平行态射 $f,g:X\rightrightarrows Y$ 若对所有 $G$ 和所有 $u:G\to X$ 都有 $fu=gu$，则 $f=g$。这正是生成族定义的否定形式。$\square$

**例子 5.10.** 在 $\mathbf{Set}$ 中，单点集 $1$ 是生成元，因为函数 $f,g:X\rightrightarrows Y$ 若不同，则存在 $x\in X$ 使 $f(x)\ne g(x)$；该元素等价于态射 $1\to X$。在 $\mathbf{Grp}$ 中，整数群 $\mathbb Z$ 是生成元，因为群同态 $\mathbb Z\to G$ 等价于选择 $G$ 的一个元素。

**例子 5.11（非生成元）.** $\mathbf{Grp}$ 中平凡群 $1$ 不是生成元。对任意群 $G$，从 $1$ 到 $G$ 只有一个群同态。因此若 $f,g:G\rightrightarrows H$ 是不同群同态，预复合所有 $1\to G$ 的态射仍无法区分它们。

**例子 5.12（稠密嵌入的本质像）.** 在 $\mathcal C=[1]$ 中，两个可表预层在 $0$ 上都恰有一个元素。例子 2.16 的 $P(0)$ 有两个元素，故 $P$ 与任何可表预层都不同构。上面的推出计算仍给出了 $P$ 的稠密分解，由此得到一个未覆盖全部同构类的稠密嵌入。

定理 5.3 的指标可以直接从预层范畴读取。它的对象是指向 $P$ 的可表预层，其态射来自可表对象之间与指向 $P$ 的箭头相容的态射。第六章会把这种三角形写成逗号范畴，并用同一个余极限计算沿 Yoneda 嵌入的延拓。

## 练习

[查看本章题解](SOLUTIONS.md#第五章)

<div data-mb-exercise="ct-5-1">

**练习 5.1.** 对给定预层 $P$，写出 $\int_{\mathcal C}P\to\mathcal C$ 的投影函子。

</div>

<div data-mb-exercise="ct-5-2">

**练习 5.2.** 计算可表预层 $yA$ 的元素范畴，并说明它与 slice 范畴 $\mathcal C/A$ 的关系。

</div>

<div data-mb-exercise="ct-5-3">

**练习 5.3.** 把例子 2.16 的限制改为 $u\mapsto a,\ v\mapsto b$，记所得预层为 $Q$。写出 $\int_{[1]}Q$ 的所有非恒等态射，并用定理 5.3 计算 $Q$ 的可表预层分解及其限制函数。

</div>

<div data-mb-exercise="ct-5-4">

**练习 5.4.** 证明 $\mathbf{Set}$ 中单点集合是生成元。

</div>

<div data-mb-exercise="ct-5-5">

**练习 5.5.** 说明为什么 $\mathbf{Grp}$ 中整数群 $\mathbb Z$ 是生成元。

</div>

<div data-mb-exercise="ct-5-6">

**练习 5.6.** 证明命题 5.9 在单个生成元 $G$ 的情形下等价于 $\mathcal C(G,-)$ 忠实。

</div>

<div data-mb-exercise="ct-5-7">

**练习 5.7.** 证明 $\mathbf{Ab}$ 中 $\mathbb Z$ 是投射生成元。

</div>

<div data-mb-exercise="ct-5-8">

**练习 5.8.** 对 $\mathcal C=*$，把预层密度定理具体写成“每个集合是单点集的余积”。

</div>
