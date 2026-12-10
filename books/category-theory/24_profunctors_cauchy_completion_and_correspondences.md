# 第二十四章：Profunctor、Cauchy 完备化与 Correspondence

每个函子 $F:\mathcal C\to\mathcal D$ 给出集合 $\mathcal D(Fc,d)$，随 $c$ 反变、随 $d$ 协变。若只给这些双变量集合及其函子作用，何时仍能找回一个函子 $F$？本章先用 coend 复合双变量函子，再从最小的源范畴出发，证明具有右伴随的广义点恰为可表函子的收缩子。幂等分裂与 Karoubi 包络的具体构造见 [第五十六章](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)。

## 24.1 Profunctor

**定义 24.1.** 设 $\mathcal C,\mathcal D$ 为小范畴。从 $\mathcal C$ 到 $\mathcal D$ 的 profunctor 是函子

$$
P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
$$

记作

$$
P:\mathcal C\nrightarrow\mathcal D.
$$

对 $c\in\mathcal C,d\in\mathcal D$，集合 $P(c,d)$ 可理解为从 $c$ 到 $d$ 的广义态射集合。

**例子 24.2.** 任意函子 $F:\mathcal C\to\mathcal D$ 给出两个 profunctors：

$$
F_*:\mathcal C\nrightarrow\mathcal D,\qquad
F_*(c,d)=\mathcal D(Fc,d),
$$

以及

$$
F^*:\mathcal D\nrightarrow\mathcal C,\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

它们分别称为 $F$ 的 companion 和 conjoint。

**定义 24.3.** 恒等 profunctor 为 Hom 双函子

$$
\operatorname{id}_{\mathcal C}(c,c')=\mathcal C(c,c').
$$

## 24.2 Coend 复合

**定义 24.4.** 若

$$
P:\mathcal C\nrightarrow\mathcal D,\qquad
Q:\mathcal D\nrightarrow\mathcal E,
$$

则其复合 $Q\circ P:\mathcal C\nrightarrow\mathcal E$ 定义为 coend

$$
(Q\circ P)(c,e)=
\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
$$

元素可记为等价类 $[p,q]$，其中 $p\in P(c,d)$、$q\in Q(d,e)$，并按 $\mathcal D$ 中态射的作用施加平衡关系。

**命题 24.5.** 恒等 profunctor 对 coend 复合起单位作用：

$$
P\circ\operatorname{id}_{\mathcal C}\cong P,\qquad
\operatorname{id}_{\mathcal D}\circ P\cong P.
$$

**证明.** 第一式在 $(c,d)$ 处为

$$
\int^{c'\in\mathcal C}\mathcal C(c,c')\times P(c',d).
$$

由 co-Yoneda 公式，该 coend 自然同构于 $P(c,d)$。第二式同理：

$$
\int^{d'\in\mathcal D}P(c,d')\times\mathcal D(d',d)\cong P(c,d).
$$

自然性来自 co-Yoneda 同构的自然性。$\square$

**外部输入定理 24.6.** 小范畴、profunctors 和 profunctor 之间的自然变换构成双范畴 $\mathbf{Prof}$。其水平复合由定义 24.4 的 coend 给出，结合律由 coend 的 Fubini 定理和笛卡尔积的结合性给出。

## 24.3 函子作为可表示 profunctor

**命题 24.7.** 对函子 $F:\mathcal C\to\mathcal D$，profunctor $F_*$ 与 $F^*$ 之间在 $\mathbf{Prof}$ 中形成伴随

$$
F_*\dashv F^*.
$$

**证明.** 单位是 profunctor 变换

$$
\mathcal C(c,c')\to
(F^*\circ F_*)(c,c')
=
\int^{d\in\mathcal D}\mathcal D(Fc,d)\times\mathcal D(d,Fc').
$$

由 co-Yoneda，右侧同构于 $\mathcal D(Fc,Fc')$；单位即 $F$ 在 Hom 上的映射。余单位为

$$
(F_*\circ F^*)(d,d')
=
\int^{c\in\mathcal C}\mathcal D(d,Fc)\times\mathcal D(Fc,d')
\to
\mathcal D(d,d'),
$$

把 $d\to Fc$ 与 $Fc\to d'$ 复合。三角恒等式化为普通范畴中复合和恒等态射的单位律，并由 co-Yoneda 的单位性保证。$\square$

**推论 24.8.** 若 $F$ 完全忠实，则单位 $\operatorname{id}_{\mathcal C}\to F^*F_*$ 是同构。

**证明.** 在 $(c,c')$ 处分量是

$$
\mathcal C(c,c')\to\mathcal D(Fc,Fc'),
$$

这正是 $F$ 的 Hom 映射。完全忠实意味着它是双射。$\square$

## 24.4 Cauchy 完备化与幂等分裂

**定义 24.9.** 每个幂等态射都分裂的普通范畴称为幂等完备，也称为 Cauchy 完备（Cauchy complete）。幂等分裂的数据见定义 56.2。

**定义 24.10.** 采用第五十六章的 Karoubi 包络作为 $\mathcal C$ 的 Cauchy 完备化。根据定义 56.4，其对象为 $(X,e)$，其中 $e:X\to X$ 幂等。从 $(X,e)$ 到 $(Y,f)$ 的态射是满足 $u=fu=ue$ 的 $u:X\to Y$。

**命题 24.11.** $\operatorname{Kar}(\mathcal C)$ 幂等完备。对任意幂等完备范畴 $\mathcal D$，沿全忠实嵌入 $i:X\mapsto(X,\operatorname{id}_X)$ 预复合给出以下范畴等价。

$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\xrightarrow{\ \simeq\ }
\operatorname{Fun}(\mathcal C,\mathcal D)
$$

**证明.** 幂等完备性、嵌入的全忠实性与函子范畴等价分别是第五十六章的命题 56.5、56.6 与 56.13。$\square$

**命题 24.12（有右伴随的广义点）.** 设 $\mathcal C$ 为小范畴，$\mathbf 1$ 为终范畴。把 $P:\mathcal C\to\mathbf{Set}$ 看作 profunctor $\mathbf 1\nrightarrow\mathcal C$。则 $P$ 有右伴随，当且仅当它在函子范畴中是某个协变可表函子 $\mathcal C(c,-)$ 的收缩子。

**证明.** 设 $P\dashv Q$，其中 $Q$ 对应反变函子 $\mathcal C^{\operatorname{op}}\to\mathbf{Set}$。单位选取 coend $\int^{c\in\mathcal C}P(c)\times Q(c)$ 的一个元素，取其代表 $(c,p,q)$。余单位的分量是

$$
\varepsilon_{x,y}:Q(x)\times P(y)\longrightarrow \mathcal C(x,y).
$$

于是有自然变换 $s:P\to\mathcal C(c,-)$ 与 $r:\mathcal C(c,-)\to P$，其中 $s_y(u)=\varepsilon_{c,y}(q,u)$，$r_y(f)=P(f)(p)$。$P$ 的三角恒等式把 $u$ 送到 $P(\varepsilon_{c,y}(q,u))(p)$ 后得到 $u$，故 $rs=\operatorname{id}_P$。

反过来，设 $rs=\operatorname{id}_P$。协变 Yoneda 给出 $e:c\to c$，使 $sr$ 是用 $e$ 预复合的幂等自然变换。$s$ 将 $P(y)$ 识别为固定点集合 $\{f:c\to y\mid fe=f\}$。取

$$
Q(x)=\{g:x\to c\mid eg=g\}.
$$

单位取 $(c,e,e)$ 的类，余单位取 $(g,f)\mapsto fg$。三角复合在 $P(y)$ 上把 $f$ 送到 $fe=f$，在 $Q(x)$ 上把 $g$ 送到 $eg=g$。故 $P\dashv Q$。$\square$

**推论 24.21.** $\mathcal C$ 幂等完备，当且仅当每个有右伴随的 $P:\mathbf 1\nrightarrow\mathcal C$ 都可表。对命题 24.12 中的 $e$，扩入 Karoubi 包络后有自然识别

$$
P(y)\cong\operatorname{Kar}(\mathcal C)((c,e),i(y)).
$$

**证明.** 若 $e=jp$、$pj=\operatorname{id}_d$，其中 $j:d\to c$、$p:c\to d$，则 $f\mapsto fj$ 和 $g\mapsto gp$ 给出 $P(y)\cong\mathcal C(d,y)$。反之，若 $P$ 已由 $d$ 表示，对 $r,s$ 用协变 Yoneda，得到 $j,p$ 且满足同样的分裂等式。每个 $e$ 都给出命题 24.12 中的 $P$，故可表示性判据逐个检测幂等分裂。末式来自定义 24.10，因为射到 $i(y)$ 的态射条件恰为 $fe=f$。$\square$

**例子 24.22.** 取例子 19.C 中的单对象范畴 $\mathcal C$，将对象记为 $c$，自态射幺半群为 $\{1,e\}$，其中 $e^2=e\ne1$。幂等 $e$ 无法分裂，因为两元素的乘积等于 $1$ 只可能是 $1\cdot1$。相应的 $P(c)=\{e\}$ 有右伴随，但唯一可表函子 $\mathcal C(c,-)$ 在 $c$ 上有两个元素，因此 $P$ 不可表。在 $\operatorname{Kar}(\mathcal C)$ 中，新对象 $(c,e)$ 表示了这个广义点。富范畴版本见 [Kelly–Schmitt，§6](https://tac.mta.ca/tac/volumes/14/17/14-17abs.html)。

## 24.5 Profunctor 与加权余极限

**定义 24.13.** 设 $W:\mathcal J^{op}\to\mathbf{Set}$ 为权重，$D:\mathcal J\to\mathcal C$ 为图形。若存在对象 $W\star D\in\mathcal C$，满足对任意 $X\in\mathcal C$ 有自然同构

$$
\mathcal C(W\star D,X)
\cong
\operatorname{Nat}(W,\mathcal C(D-,X)),
$$

则称 $W\star D$ 为加权余极限。

**命题 24.14.** 在 $\mathbf{Set}$ 中，加权余极限可由 coend 表示：

$$
W\star D\cong\int^{j\in\mathcal J}W(j)\times D(j).
$$

**证明.** 对任意集合 $X$，

$$
\mathbf{Set}\left(\int^{j}W(j)\times D(j),X\right)
\cong
\int_j\mathbf{Set}(W(j)\times D(j),X).
$$

由笛卡尔闭结构，

$$
\mathbf{Set}(W(j)\times D(j),X)
\cong
\mathbf{Set}(W(j),\mathbf{Set}(D(j),X)).
$$

end 的自然性条件正是从 $W$ 到 $\mathbf{Set}(D-,X)$ 的自然变换条件，所以得到

$$
\mathbf{Set}\left(\int^{j}W(j)\times D(j),X\right)
\cong
\operatorname{Nat}(W,\mathbf{Set}(D-,X)).
$$

由表示性得到结论。$\square$

## 24.6 $\infty$-correspondences

**定义 24.15.** 小 $\infty$-范畴 $C,D$ 之间的 space 值 profunctor 是函子

$$
C^{op}\times D\to\mathcal S.
$$

等价地，视为 $C\times D^{op}$ 上的空间值反变函子，按第十九章的 straightening 对应于右纤维化

$$
M\longrightarrow C\times D^{op}.
$$

右纤维化是纤维都为 $\infty$-群胚的 Cartesian fibration，此处它的 $(c,d)$ 纤维就是 $P(c,d)$。总空间和底空间之间的映射连同纤维化条件编码了两变量的作用。

**外部输入定理 24.16.** 小 $\infty$-范畴、space 值 profunctors

$$
C^{op}\times D\to\mathcal S
$$

和自然变换构成 $(\infty,2)$-范畴 $\operatorname{Corr}$。复合由同伦 coend 给出：

$$
(Q\circ P)(c,e)\simeq
\int^{d\in D}P(c,d)\times Q(d,e).
$$

这个 coend 在空间中计算。即使每项取离散空间，复合也可能有非离散的同伦型。例子 22.AB 的两端取平凡作用的单点，在单对象群胚 $BC_2$ 上计算同伦 coend，就给出该群胚的分类空间。第二十五章把这一水平复合放进同时含垂直函子的框架。[Ruit, Formal category theory in $\infty$-equipments I, §3–5](https://arxiv.org/abs/2308.03583)

## 24.7 可表示 Profunctor、关系与边界例子

**定义 24.17.** Profunctor $P:\mathcal C\nrightarrow\mathcal D$ 称为右可表示，若存在函子 $F:\mathcal C\to\mathcal D$ 和自然同构

$$
P(c,d)\cong\mathcal D(Fc,d).
$$

称为左可表示，若存在函子 $G:\mathcal D\to\mathcal C$ 和自然同构

$$
P(c,d)\cong\mathcal C(c,Gd).
$$

**命题 24.18.** 若 $P$ 同时右可表示为 $F_*$ 且左可表示为 $G^*$，则 $F\dashv G$。

**证明.** 两种可表示性给出自然同构

$$
\mathcal D(Fc,d)\cong P(c,d)\cong\mathcal C(c,Gd).
$$

该同构对 $c,d$ 自然，因此正是伴随 $F\dashv G$ 的 Hom-集刻画。$\square$

**例子 24.19（离散范畴）.** 若 $\mathcal C,\mathcal D$ 是离散范畴，则 profunctor

$$
P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}
$$

只是给每对对象 $(c,d)$ 指定一个集合 $P(c,d)$。若所有 $P(c,d)$ 至多一个元素，则它等价于从对象集 $\operatorname{Ob}\mathcal C$ 到 $\operatorname{Ob}\mathcal D$ 的二元关系。对离散中间范畴，coend 是各 $P(c,d)\times Q(d,e)$ 的不交并。取结果是否非空，得到关系复合：

$$
(Q\circ P)(c,e)\ne\varnothing
\quad\Longleftrightarrow\quad
\exists d,\ P(c,d)\ne\varnothing,\ Q(d,e)\ne\varnothing.
$$

集合值复合仍保留中间对象。例如首尾各只有一个对象，中间有两个对象，且所有指定集合均为单点，则复合值有两个元素。

**命题 24.20.** 函子 $F:\mathcal C\to\mathcal D$ 完全忠实，当且仅当由 profunctor 伴随 $F_*\dashv F^*$ 的单位

$$
\operatorname{id}_{\mathcal C}\to F^*F_*
$$

为同构。

**证明.** 推论 24.8 已计算单位的分量恰为 $F$ 的 Hom 映射。单位可逆意味着这些映射逐点为双射，因而 $F$ 完全忠实。$\square$

下一章将改变值域，把集合换成富范畴的基底，并追问复合所需的余极限和伴随数据如何随方块变化。

## 练习

[查看本章题解](SOLUTIONS.md#第二十四章)

<div data-mb-exercise="ct-24-1">

**练习 24.1.** 给定函子 $F:\mathcal C\to\mathcal D$，写出 $F_*$ 与 $F^*$ 的定义。

</div>

<div data-mb-exercise="ct-24-2">

**练习 24.2.** 对 profunctors $P,Q$，写出 $(Q\circ P)(c,e)$ 的 coend 公式。

</div>

<div data-mb-exercise="ct-24-3">

**练习 24.3.** 用 co-Yoneda 证明 $\operatorname{id}_{\mathcal D}\circ P\cong P$。

</div>

<div data-mb-exercise="ct-24-4">

**练习 24.4.** 说明命题 24.7 的余单位如何由 $\mathcal D$ 中复合给出。

</div>

<div data-mb-exercise="ct-24-5">

**练习 24.5.** 在有限集合范畴中，取 $c=\{0,1,2\}$ 及幂等映射 $e(0)=e(1)=0$、$e(2)=2$。找出表示函子 $Y\mapsto\{f:c\to Y\mid fe=f\}$ 的有限集 $d$，并写出相应的自然双射。

</div>

<div data-mb-exercise="ct-24-6">

**练习 24.6.** 验证 $\operatorname{Kar}(\mathcal C)$ 中态射条件 $u=fu=ue$ 对复合封闭。

</div>

<div data-mb-exercise="ct-24-7">

**练习 24.7.** 若 $\mathcal C$ 已幂等完备，说明 $\mathcal C\to\operatorname{Kar}(\mathcal C)$ 为什么是等价。

</div>

<div data-mb-exercise="ct-24-8">

**练习 24.8.** 在 $\mathbf{Set}$ 中，把普通余极限写成加权余极限。

</div>

<div data-mb-exercise="ct-24-9">

**练习 24.9.** 比较 profunctor $C^{op}\times D\to\mathbf{Set}$ 与 $\infty$-correspondence $C^{op}\times D\to\mathcal S$。

</div>

<div data-mb-exercise="ct-24-10">

**练习 24.10.** 解释为什么 Morita 理论中的双模复合可看作 profunctor coend 复合的高阶代数版本。

</div>

<div data-mb-exercise="ct-24-11">

**练习 24.11.** 证明命题 24.18。

</div>

<div data-mb-exercise="ct-24-12">

**练习 24.12.** 对离散范畴，验证 profunctor coend 复合退化为关系复合。

</div>

<div data-mb-exercise="ct-24-13">

**练习 24.13.** 用命题 24.20 重新证明完全忠实函子的 Hom 判别。

</div>
