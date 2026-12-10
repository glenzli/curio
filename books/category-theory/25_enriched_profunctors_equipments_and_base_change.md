# 第二十五章：富 Profunctor、Equipment 与 Beck-Chevalley 条件

当 Hom 本身取值于闭幺半范畴 $\mathcal V$ 时，profunctor 的值也应在 $\mathcal V$ 中，复合则由富 coend 给出。Equipment 把垂直的富函子、水平的富 profunctor 和它们之间的二重胞腔放进同一双范畴，使 companion、conjoint 与 mate correspondence 可以统一表达。Beck--Chevalley 条件由此不再是孤立的基变换公式，而是某个 mate 可逆的结构陈述。

本章沿用富范畴、coend、双范畴、Cartesian fibration 与 presentable $\infty$-category。我们会先在普通富 setting 中建立复合，再解释 indexed categories 和高阶 correspondence 的类比；所有 base-change 可逆性都附带 exact square 或伴随存在等假设。

## 25.1 富 profunctor

**定义 25.1.** 设 $\mathcal V$ 为余完备闭对称幺半范畴，且张量积分别保持余极限。若 $\mathcal A,\mathcal B$ 是小 $\mathcal V$-富范畴，则从 $\mathcal A$ 到 $\mathcal B$ 的 $\mathcal V$-profunctor 是 $\mathcal V$-富函子

$$
M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
$$

记作

$$
M:\mathcal A\nrightarrow\mathcal B.
$$

**例子 25.2.** 当 $\mathcal V=\mathbf{Set}$ 时，定义 25.1 恢复普通 profunctor。当 $\mathcal V=\mathbf{Ab}$ 时，得到加性 profunctor。谱值版本用谱的模型作富化底，或在高阶富范畴中以谱 $\infty$-范畴作底。

**定义 25.3.** 富恒等 profunctor 为 Hom 对象

$$
\operatorname{id}_{\mathcal A}(a,a')=\mathcal A(a,a').
$$

## 25.2 富 coend 复合

**定义 25.4.** 若

$$
M:\mathcal A\nrightarrow\mathcal B,\qquad
N:\mathcal B\nrightarrow\mathcal C,
$$

则复合 $N\circ M:\mathcal A\nrightarrow\mathcal C$ 定义为富 coend

$$
(N\circ M)(a,c)=
\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
$$

**外部输入定理 25.5.** 在上述假设下，小 $\mathcal V$-富范畴、$\mathcal V$-profunctors 与富自然变换构成双范畴 $\mathbf{Prof}_{\mathcal V}$。单位律由富 co-Yoneda 给出，结合律由富 coend 的 Fubini 定理给出。

**命题 25.6.** 富恒等 profunctor 对定义 25.4 的复合起单位作用。

**证明.** 左单位在 $(a,b)$ 处为

$$
\int^{a'\in\mathcal A}\mathcal A(a,a')\otimes M(a',b).
$$

由富 co-Yoneda，该对象自然同构于 $M(a,b)$。右单位同理：

$$
\int^{b'\in\mathcal B}M(a,b')\otimes\mathcal B(b',b)\cong M(a,b).
$$

这些同构与富自然变换相容，因此给出单位律。$\square$

## 25.3 Equipment、companion 与 conjoint

**定义 25.7.** Equipment 是一个双重范畴，其中有垂直态射、水平态射和四边形的胞腔。水平复合可以由相干同构给出结合律与单位律，所以水平态射和垂直边为恒等的胞腔形成双范畴。Equipment 还要求每个垂直态射 $f:A\to B$ 有 companion $f_*:A\nrightarrow B$ 及 conjoint $f^*:B\nrightarrow A$，带有满足单位关系的配对胞腔。它们在水平双范畴中给出伴随 $f_*\dashv f^*$。[Shulman, Framed bicategories and monoidal fibrations, §4 与附录 A](https://arxiv.org/abs/0706.1286)

在 $\mathbf{Prof}$ 的 equipment 中，普通函子 $F:\mathcal C\to\mathcal D$ 的 companion 和 conjoint 正是第二十四章的

$$
F_*(c,d)=\mathcal D(Fc,d),\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

**命题 25.8.** 在 $\mathbf{Prof}_{\mathcal V}$ 中，富函子 $F:\mathcal A\to\mathcal B$ 有 companion 和 conjoint：

$$
F_*(a,b)=\mathcal B(Fa,b),\qquad
F^*(b,a)=\mathcal B(b,Fa).
$$

**证明.** 与命题 24.7 相同。单位由富函子在 Hom 对象上的结构态射

$$
\mathcal A(a,a')\to\mathcal B(Fa,Fa')
$$

给出。余单位由 $\mathcal B$ 的富复合

$$
\mathcal B(b,Fa)\otimes\mathcal B(Fa,b')\to\mathcal B(b,b')
$$

经 coend 的泛性质诱导。三角恒等式化为富范畴的单位律和结合律。$\square$

## 25.4 二重胞腔与 square

**定义 25.9.** 在 equipment 中，一个二重胞腔形如

$$
\begin{matrix}
A&\xRightarrow{M}&B\\
f\downarrow&&\downarrow g\\
A'&\xRightarrow{N}&B'
\end{matrix}
$$

按本书约定，它可表示为 $M\to g^*Nf_*$，或经 $g_*\dashv g^*$ 表示为 $g_*M\to Nf_*$。

在 $\mathbf{Prof}$ 中，这样的二重胞腔就是自然变换

$$
M(a,b)\to N(fa,gb).
$$

**例子 25.10.** 若有普通自然方块

$$
\begin{matrix}
\mathcal A&\xrightarrow{F}&\mathcal B\\
u\downarrow&&\downarrow v\\
\mathcal A'&\xrightarrow{G}&\mathcal B',
\end{matrix}
$$

以及自然变换 $\alpha:Gu\Rightarrow vF$，则 $\alpha$ 诱导 profunctor 二重胞腔

$$
F_*\to v^*G_*u_*.
$$

它在对象上由态射

$$
\mathcal B(Fa,b)\to\mathcal B'(Gu(a),v(b))
$$

给出，具体为 $\varphi\mapsto v(\varphi)\circ\alpha_a$。

## 25.5 Exact squares 与 Beck-Chevalley 条件

**定义 25.11.** Beck–Chevalley 条件总是对指定的 mate 而言。本章在 $\mathbf{Prof}$ 中称例子 25.10 的自然方块为 exact，若其双侧 mate

$$
F_*u^*\longrightarrow v^*G_*
$$

是同构。具体地，从胞腔 $F_*\to v^*G_*u_*$ 出发，在右边接 $u^*$，再用余单位 $u_*u^*\to\operatorname{id}_{\mathcal A'}$。分量由代表元上的映射

$$
[r:a'\to ua,\ s:Fa\to b]
\longmapsto v(s)\circ\alpha_a\circ G(r)
$$

给出，类型是 $\mathcal B'(Ga',vb)$ 中的态射。自然性使这个公式尊重 coend 的平衡关系。

**例子 25.12.** 设有拉回方块

$$
\begin{matrix}
X'&\xrightarrow{g'}&X\\
f'\downarrow&&\downarrow f\\
Y'&\xrightarrow{g}&Y.
\end{matrix}
$$

若各拉回函子有右伴随 $f^*\dashv f_*$、$f'^*\dashv f'_*$，则拉回复合的自然同构诱导右推前比较

$$
g^*f_*\to f'_*g'^*.
$$

当该比较为同构时，称右推前基变换对该方块成立。若还有左伴随 $f_!\dashv f^*$、$f'_!\dashv f'^*$，则同一拉回复合的比较也给出 $f'_!g'^*\to g^*f_!$。下面的集合例子使用这个左推前版本。

**命题 25.13.** 对例子 25.12 的集合拉回方块，记 $\Sigma_f\dashv f^*$ 和 $\Sigma_{f'}\dashv f'^*$ 为切片范畴中的依赖和伴随。左基变换的典范比较 $\Sigma_{f'}g'^*\to g^*\Sigma_f$ 是自然同构。

**证明.** 在 $p:E\to X$ 上，$\Sigma_f$ 把结构映射换成 $fp:E\to Y$。将 $X'$ 写成 $Y'\times_YX$，比较的源和靶分别是 $Y'$ 上的集合 $X'\times_X E$ 与 $Y'\times_Y E$。比较由 $\Sigma_f\dashv f^*$ 的单位和 $\Sigma_{f'}\dashv f'^*$ 的余单位给出。前者送 $e$ 到 $(p(e),e)$，用 $g'^* f^*\cong f'^*g^*$ 改写中间项，再由余单位去掉 $X'$ 坐标。所得映射为

$$
((y',x),e)\longmapsto(y',e).
$$

拉回条件给出 $x=p(e)$，故逆映射为 $(y',e)\mapsto((y',p(e)),e)$。两式与 $Y'$ 上的结构映射和 $E$ 的态射相容。$\square$

## 25.6 Indexed categories 与 Cartesian fibration

**定义 25.14.** Indexed category 是伪函子

$$
\mathcal F:B^{op}\to\mathbf{Cat}.
$$

它把 $b\in B$ 送到纤维范畴 $\mathcal F(b)$，把箭头 $\alpha:b\to c$ 送到重索引函子

$$
\alpha^*:\mathcal F(c)\to\mathcal F(b).
$$

**命题 25.15.** 普通 Grothendieck fibration $p:E\to B$ 与 indexed category $B^{op}\to\mathbf{Cat}$ 等价到伪自然等价。

**证明.** 从 indexed category 出发，沿用第十九章的普通 Grothendieck 构造。复合时，在 $\alpha^*\beta^*z$ 与 $(\beta\alpha)^*z$ 之间插入伪函子的复合约束，单位也用相应的单位约束。伪函子的相干保证结合律和单位律，标准提升由纤维中的恒等态射给出。

反向，给定 $p:E\to B$，为 $\alpha:b\to c$ 和 $y\in E_c$ 选取 Cartesian 提升 $\alpha^*y\to y$。对 $E_c$ 中的态射，沿目标对象的提升唯一分解得到其拉回，分解唯一性给出函子性。把已选的 $(\beta\alpha)^*$ 提升同先后两条提升比较，得到伪函子的复合同构。三重复合的两个比较都与同一 Cartesian 提升相容，故由唯一分解而相等。对单位的验证相同。重建的总范畴中的跨纤维态射，与 $E$ 中的态射以“纤维内因子后接已选提升”互相对应。变更提升时得到自然同构，因此所得 indexed category 在伪自然等价意义下确定。$\square$

**注 25.16.** 第十九章的 Cartesian fibration 与 straightening 是命题 25.15 的 $\infty$-范畴版本。Equipment 语言进一步允许在每个纤维之间使用 profunctors 作为水平态射，而不只使用函子。

## 25.7 高阶 equipment 与 Morita

**外部输入定理 25.17.** 小 $\infty$-范畴、函子及空间值 profunctors 组织成 $\infty$-equipment。函子作垂直态射，空间值 profunctors 作水平态射。按前一章的方差约定，使用水平取反的版本。可对应地在 $\infty$-cosmos 中以具有群胚纤维的模块构造 virtual equipment。[Ruit, Formal category theory in $\infty$-equipments I, §3–5](https://arxiv.org/abs/2308.03583) [Riehl–Verity, Kan extensions and the calculus of modules for $\infty$-categories](https://arxiv.org/abs/1507.01460)

这些模型使从复合比较取 mate 的操作可在高阶范畴中进行。Morita 双模的计算同样使用相对张量积作为水平复合，见第二十二章。

## 25.8 Mate 对应与低维 exact square

**定义 25.18.** 设 $L:\mathcal C\rightleftarrows\mathcal D:R$ 与 $L':\mathcal C'\rightleftarrows\mathcal D':R'$ 为两个伴随，另有 $A:\mathcal C'\to\mathcal C$、$B:\mathcal D'\to\mathcal D$。给定自然变换

$$
\alpha:L A\to B L',
$$

其右 mate 是由单位 $\eta$ 和余单位 $\varepsilon'$ 复合得到的自然变换

$$
AR'\xrightarrow{\eta AR'} RLAR'
\xrightarrow{R\alpha R'} RBL'R'
\xrightarrow{RB\varepsilon'} RB.
$$

反向对 $\beta:AR'\to RB$ 作复合 $LA\to LAR'L'\to LRBL'\to BL'$，首步用 $\eta'$，末步用 $\varepsilon$。两种构造由三角恒等式互逆。

**命题 25.19.** 在 $\mathbf{Prof}$ 中，若自然方块严格交换

$$
\begin{matrix}
\mathcal A&\xrightarrow{F}&\mathcal B\\
u\downarrow&&\downarrow v\\
\mathcal A'&\xrightarrow{G}&\mathcal B',
\end{matrix}
$$

即 $vF=Gu$，则由 companion/conjoint 得到的典范二重胞腔

$$
F_*\to v^*G_*u_*
$$

在每个 $(a,b)$ 处经 co-Yoneda 识别为函子 $v$ 在 $\mathcal B(Fa,b)$ 上的 Hom 映射。因而在 $v$ 完全忠实时该胞腔为同构。

**证明.** 在 $(a,b)$ 处，左侧为 $\mathcal B(Fa,b)$。右侧经 co-Yoneda 化简为

$$
\mathcal B'(Gu(a),v(b)).
$$

严格等式 $vF=Gu$ 给出函数

$$
\mathcal B(Fa,b)\to\mathcal B'(vF(a),v(b))=\mathcal B'(Gu(a),v(b)).
$$

这正是由 $v$ 作用于态射得到的二重胞腔。若方块给定自然同构 $Gu\cong vF$，则此 Hom 映射再与该同构给出的预复合双射相接。可逆性仍取决于相应的 Hom 映射。$\square$

例如取 $\mathcal B=[1]$，其余三个范畴为终范畴，$F$ 选取顶点 $1$。方块严格交换，在 $b=0$ 处上述胞腔是 $\varnothing\to\{*\}$。反过来，即使这一胞腔是同构，双侧 mate 仍可能失去可逆性。取 $\mathcal A=\mathcal B=\mathcal B'=\mathbf1$，$\mathcal A'$ 为两个对象 $a_0,a_1$ 的离散范畴，令 $u$ 选中 $a_0$。此时 $v$ 是恒等，命题 25.19 的胞腔是同构。在 $(a_1,*)$ 处，双侧 mate 的源按公式含有空集 $\mathcal A'(a_1,a_0)$ 作为因子，故为空，靶则为单点。

**例子 25.20.** 固定同一套重索引函子与伴随，始终取例子 25.12 中同一侧的比较。恒等方块的 mate 是恒等，因为单位和余单位的复合为三角恒等式。对水平或垂直粘合的两个方块，把外矩形的比较按定义展开，复合伴随的单位与余单位分别展开为各自的单位与余单位。相邻的单位与余单位按自然性和三角恒等式化简，得到两个小方块的 mates 经相应函子复合后再相接。故两个小方块的比较若可逆，外矩形的比较也可逆。

## 25.9 从重索引到右推前

[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)用 $f^*\dashv f_*$ 的余单位和 $f'^*\dashv f'_*$ 的单位写出右推前比较，再用映射空间检验它。与本章的双侧 mate 一样，先指定要转置的两条边，再判断所得比较是否可逆。

## 练习

[查看本章题解](SOLUTIONS.md#第二十五章)

<div data-mb-exercise="ct-25-1">

**练习 25.1.** 写出 $\mathcal V$-profunctor 的定义。

</div>

<div data-mb-exercise="ct-25-2">

**练习 25.2.** 在 $\mathcal V=\mathbf{Ab}$ 时解释 $\mathcal V$-profunctor 的含义。

</div>

<div data-mb-exercise="ct-25-3">

**练习 25.3.** 写出富 profunctor 的复合 coend 公式。

</div>

<div data-mb-exercise="ct-25-4">

**练习 25.4.** 用富 co-Yoneda 证明恒等富 profunctor 的右单位律。

</div>

<div data-mb-exercise="ct-25-5">

**练习 25.5.** 定义 companion 与 conjoint。

</div>

<div data-mb-exercise="ct-25-6">

**练习 25.6.** 对富函子 $F$ 写出 $F_*$ 与 $F^*$。

</div>

<div data-mb-exercise="ct-25-7">

**练习 25.7.** 在 $\mathbf{Prof}$ 中说明二重胞腔为何是自然变换。

</div>

<div data-mb-exercise="ct-25-8">

**练习 25.8.** 解释 Beck-Chevalley 条件的直观含义。

</div>

<div data-mb-exercise="ct-25-9">

**练习 25.9.** 在集合拉回方块中验证命题 25.13 的同构。

</div>

<div data-mb-exercise="ct-25-10">

**练习 25.10.** 从 indexed category 构造普通 Grothendieck fibration 的对象和态射。

</div>

<div data-mb-exercise="ct-25-11">

**练习 25.11.** 从普通 Grothendieck fibration 构造重索引函子 $\alpha^*$。

</div>

<div data-mb-exercise="ct-25-12">

**练习 25.12.** 比较 indexed category 与 Cartesian fibration。

</div>

<div data-mb-exercise="ct-25-13">

**练习 25.13.** 说明 equipment 比 ordinary bicategory 多记录了什么。

</div>

<div data-mb-exercise="ct-25-14">

**练习 25.14.** 解释 Morita 理论为什么自然需要 equipment 或 $(\infty,2)$-equipment 语言。

</div>

<div data-mb-exercise="ct-25-15">

**练习 25.15.** 写出一个左 mate 到右 mate 的单位-余单位复合公式。

</div>

<div data-mb-exercise="ct-25-16">

**练习 25.16.** 在命题 25.19 的方块中计算二重胞腔与定义 25.11 的双侧 mate。用两点离散范畴的例子说明两者的可逆性可以不同。

</div>

<div data-mb-exercise="ct-25-17">

**练习 25.17.** 说明 exact squares 为什么应当对粘合封闭。

</div>
