# 第十五章：2-范畴、双范畴与弱相干性

小范畴之间有函子，函子之间还有自然变换。自然变换既能在同一对范畴之间纵向复合，也能沿着范畴的复合方向横向复合。先用 $\mathbf{Cat}$ 计算两种复合，再看双模中同样的结构如何由张量积给出，其中不同的加括号方式由结合子比较。把横向复合拆成两次沿函子复合的运算，就能在同一个对象上比较交换律两边的分量。

## 15.1 严格 2-范畴

**定义 15.1.** 严格 2-范畴 $\mathcal K$ 由以下数据组成：

1. 对象 $A,B,C,\dots$；
2. 对任意对象 $A,B$，一个 Hom 范畴 $\mathcal K(A,B)$；
3. 对任意 $A,B,C$，复合函子
   $$
   \mathcal K(B,C)\times\mathcal K(A,B)\to\mathcal K(A,C);
   $$
4. 对任意 $A$，单位对象 $\operatorname{id}_A\in\mathcal K(A,A)$。

以复合函子计算三重复合时，两种加括号方式给出相同的函子。与单位对象 $\operatorname{id}_A$ 复合也须是相应 Hom 范畴上的恒等函子。

**例子 15.2.** $\mathbf{Cat}_{\mathcal U}$ 是严格 2-范畴。对象是 $\mathcal U$-小范畴，1-态射是函子，2-态射是自然变换。这个 2-范畴在 $\mathcal V$ 层小，本章简记为 $\mathbf{Cat}$。

**定义 15.3.** 在 2-范畴中，Hom 范畴的态射称为 2-态射。若 $f,g:A\to B$ 是 1-态射，2-态射写作

$$
\alpha:f\Rightarrow g.
$$

纵向复合是一个 Hom 范畴中的复合，横向复合是复合函子在态射上的作用。

## 15.2 横向复合与交换律

**命题 15.4.** 在严格 2-范畴中，2-态射的横向复合与纵向复合满足交换律：

$$
(\beta'\circ_v\beta)\circ_h(\alpha'\circ_v\alpha)
=
(\beta'\circ_h\alpha')\circ_v(\beta\circ_h\alpha)
$$

在源和目标匹配时成立。

**证明.** 横向复合由 Hom 范畴之间的复合函子给出。函子保持态射复合，因此先纵向后横向与先横向后纵向得到同一个态射。$\square$

在 $\mathbf{Cat}$ 中，取 $F,F':\mathcal A\to\mathcal B$、$G,G':\mathcal B\to\mathcal C$ 和自然变换 $\alpha:F\Rightarrow F'$、$\beta:G\Rightarrow G'$。横向复合在 $x\in\mathcal A$ 处的分量可沿两条路径计算：

$$
(\beta\circ_h\alpha)_x
=\beta_{F'x}\circ G(\alpha_x)
=G'(\alpha_x)\circ\beta_{Fx}.
$$

两条路径相等，正是 $\beta$ 对态射 $\alpha_x:Fx\to F'x$ 的自然性。纵向复合则逐对象复合分量。

## 15.3 双范畴

**定义 15.5.** 双范畴（bicategory）把严格 2-范畴中的 1-态射结合律和单位律放松为指定的可逆 2-态射。具体地，它有对象、Hom 范畴、复合函子，以及结合约束

$$
a_{h,g,f}:(h g)f\Rightarrow h(g f)
$$

以及左右单位约束 $\lambda_f:\operatorname{id}_B f\Rightarrow f$、$\rho_f:f\operatorname{id}_A\Rightarrow f$（$f:A\to B$）。这些约束是 Hom 范畴中的自然同构，并满足五边形和三角相干公理。在一对象情形，三项约束及其公理就是第八章的结合、单位与相干条件。

**例子 15.6.** 取对象为环，$R\to S$ 的 1-态射为左 $S$、右 $R$ 的双模，2-态射为双模同态。若 $M:R\to S$、$N:S\to T$，则 $N\circ M$ 对应 $(T,R)$-双模 $N\otimes_S M$，环 $R$ 的正则双模是单位。例子 15.14 计算这一复合的结合子。

## 15.4 等价与伴随等价

**定义 15.7.** 2-范畴中 1-态射 $f:A\to B$ 称为等价，若存在 $g:B\to A$ 以及可逆 2-态射

$$
g f\cong\operatorname{id}_A,\qquad
f g\cong\operatorname{id}_B.
$$

**定义 15.8.** 伴随等价是 $f:A\to B$ 与 $g:B\to A$ 连同可逆的单位 $\eta:\operatorname{id}_A\Rightarrow gf$、余单位 $\varepsilon:fg\Rightarrow\operatorname{id}_B$，满足 $(\varepsilon f)(f\eta)=\operatorname{id}_f$ 与 $(g\varepsilon)(\eta g)=\operatorname{id}_g$。在双范畴中，相应复合需插入结合子和单位子。

**外部输入定理 15.9.** 2-范畴中给定等价 $f:A\to B$ 及其拟逆 $g$，可以选取可逆的单位与余单位，使 $f\dashv g$ 成为伴随等价。

在严格 $2$-范畴中可直接构造。先取可逆的 $\eta:\operatorname{id}_A\Rightarrow gf$。对任意 $Z$，右边复合 $f$ 的函子 $\mathcal K(B,Z)\to\mathcal K(A,Z)$ 是等价，因为右边复合 $g$ 给出拟逆。因此有唯一可逆的 $\varepsilon:fg\Rightarrow\operatorname{id}_B$ 满足 $\varepsilon f=(f\eta)^{-1}$，这就是第一条三角恒等式。对 $\eta$ 与自身使用交换律，再消去可逆的 $\eta$，得到 $\eta gf=gf\eta$。于是

$$
((g\varepsilon)(\eta g))f=(g\varepsilon f)(\eta gf)
=(g\varepsilon f)(gf\eta)=\operatorname{id}_{gf}.
$$

右边复合 $f$ 的函子忠实，所以 $(g\varepsilon)(\eta g)=\operatorname{id}_g$。

## 15.5 2-函子、伪函子与基本例子

**定义 15.10.** 严格 $2$-函子 $F:\mathcal K\to\mathcal L$ 由对象函数、Hom 函子

$$
F_{A,B}:\mathcal K(A,B)\to\mathcal L(FA,FB)
$$

组成，并严格保持 $1$-态射复合、单位 $1$-态射、$2$-态射纵向复合和横向复合。

**定义 15.11.** 两个双范畴之间的伪函子（pseudofunctor）给出对象函数和各 Hom 上的函子，并带有自然可逆的复合约束和单位约束

$$
m_{g,f}:Fg\,Ff\Rightarrow F(gf),\qquad
e_A:\operatorname{id}_{FA}\Rightarrow F(\operatorname{id}_A).
$$

对三条可复合的态射，从 $(Fh\,Fg)Ff$ 到 $F(h(gf))$ 的两条路径须相同。一条依次使用 $m_{h,g}$、$m_{hg,f}$ 与 $F(a_{h,g,f})$，另一条依次使用 $a_{Fh,Fg,Ff}$、$m_{g,f}$ 与 $m_{h,gf}$，各约束在相应因子上作用。左、右单位也须相容。例如从 $\operatorname{id}_{FB}Ff$ 出发，目标范畴的单位子须等于先用 $e_B$，再用 $m_{\operatorname{id}_B,f}$，最后用 $F(\lambda_f)$ 的复合。右单位条件对称地使用 $e_A$、$m_{f,\operatorname{id}_A}$ 与 $F(\rho_f)$。

**例子 15.12（一对象情形）.** 一对象严格 $2$-范畴等价于严格幺半范畴：唯一对象 $*$ 的 Hom 范畴 $\mathcal K(*,*)$ 带有由 $1$-态射复合给出的严格幺半结构。类似地，一对象双范畴等价于一般幺半范畴，结合律和单位律由双范畴的相干同构给出。

**命题 15.13.** 在附录 A 的默认大小与选择口径下，严格
$2$-范畴 $\mathbf{Cat}$ 中的 $1$-态射
$F:\mathcal C\to\mathcal D$ 是定义 15.7 意义下的等价，当且仅当
$F$ 完全忠实且本质满，即为第一章定义的普通范畴等价。

**证明.** 若 $F$ 是 $\mathbf{Cat}$ 中的 $2$-范畴等价，则存在函子
$G:\mathcal D\to\mathcal C$ 和自然同构
$GF\cong\operatorname{id}_{\mathcal C}$、
$FG\cong\operatorname{id}_{\mathcal D}$。由定理 1.24 中不使用选择的方向，
$F$ 完全忠实且本质满。反过来，若 $F$ 完全忠实且本质满，则定理 1.24
在 $\mathcal V$-小选择公理下构造这样的 $G$ 与两个自然同构，故 $F$ 是
$\mathbf{Cat}$ 中的等价。$\square$

**例子 15.14（严格化边界）.** 在例子 15.6 中再给定 $P:T\to U$。三重张量积具有比较

$$
(P\otimes_T N)\otimes_S M\xrightarrow{\;\cong\;}
P\otimes_T(N\otimes_S M),
\qquad
(p\otimes n)\otimes m\longmapsto p\otimes(n\otimes m).
$$

两个平衡关系分别来自 $T$ 和 $S$，因此所示映射及逆向重新加括号的映射都良定义。对四个因子，五边形上两条路径在每个纯张量上给出同一结果。插入单位双模时，乘法的左右作用给出三角相干。因此这一结合子是可以逐元素核对的自然同构。幺半相干定理处理的是适当等价下的严格模型，原来的张量积模型仍用所显示的同构。[第八章](08_monoidal_categories.md)

## 练习

[查看本章题解](SOLUTIONS.md#第十五章)

<div data-mb-exercise="ct-15-1">

**练习 15.1.** 在 $\mathbf{Cat}$ 中写出自然变换的横向复合公式。

</div>

<div data-mb-exercise="ct-15-2">

**练习 15.2.** 验证 $\mathbf{Cat}$ 中交换律成立。

</div>

<div data-mb-exercise="ct-15-3">

**练习 15.3.** 说明为什么双模张量积给出双范畴而不是严格 2-范畴。

</div>

<div data-mb-exercise="ct-15-4">

**练习 15.4.** 定义 2-函子和伪函子，并比较它们。

</div>

<div data-mb-exercise="ct-15-5">

**练习 15.5.** 查阅 bicategory coherence theorem，并写出其与 Mac Lane 相干性定理的关系。

</div>

<div data-mb-exercise="ct-15-6">

**练习 15.6.** 证明一对象严格 $2$-范畴给出严格幺半范畴。

</div>

<div data-mb-exercise="ct-15-7">

**练习 15.7.** 证明命题 15.13 的反向：普通范畴等价给出 $\mathbf{Cat}$ 中的 $2$-范畴等价。

</div>

<div data-mb-exercise="ct-15-8">

**练习 15.8.** 对三个双模 $M,N,P$，写出双模张量积结合同构的源和目标。

</div>

<div data-mb-exercise="ct-15-9">

**练习 15.9.** 对三条可复合的 $1$-态射写出伪函子的复合相容条件。双范畴的五边形条件比较的是多少条态射的重新加括号？

</div>
