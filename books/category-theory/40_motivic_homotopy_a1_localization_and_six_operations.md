# 第四十章：Motivic homotopy、$\mathbb A^1$-局部化与六操作

怎样从光滑概形得到一个兼有代数同伦和稳定余纤维的范畴？先让局部的概形数据满足 Nisnevich 下降，再把仿射直线投影变为等价，最后选定一个悬挂对象使之可逆。沿[第二十三章的局部化](23_presentable_infinity_categories_and_localizations.md)和[第二十章的稳定化](20_stable_infinity_categories_and_spectra.md)读，本章可用一个对象贯穿：仿射直线相对于去掉原点的开集所得的 Tate 球。

## 40.1 从光滑概形到两次局部化

**定义 40.1.** 设 $S$ 是拟紧拟分离基概形，并在本书固定的小性层级中取 $S$ 上光滑有限表现概形的范畴 $\operatorname{Sm}_S$。空间值预层范畴为

$$
\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S).
$$

**定义 40.2.** Nisnevich topology 是 $\operatorname{Sm}_S$ 上的 Grothendieck topology。由 étale 态射组成的族 $\{U_i\to X\}$ 是覆盖，当且仅当对每个 $x\in X$，某个 $U_i$ 含有位于 $x$ 上方的点 $u$，诱导的剩余域映射 $\kappa(x)\to\kappa(u)$ 为同构。Nisnevich sheaves of spaces 组成 $\infty$-topos

$$
\operatorname{Shv}_{Nis}(\operatorname{Sm}_S).
$$

**定义 40.3.** 记 $y_{\mathrm{Nis}}(X)$ 为 $X$ 所代表的预层的 Nisnevich 层化。Motivic spaces $\mathbf H(S)$ 是 $\operatorname{Shv}_{Nis}(\operatorname{Sm}_S)$ 对所有投影诱导的箭头

$$
y_{\mathrm{Nis}}(X\times_S\mathbb A^1_S)\longrightarrow y_{\mathrm{Nis}}(X)
$$

作的可达局部化。

**命题 40.4.** $\mathbf H(S)$ 是 presentable $\infty$-category。

**证明.** Nisnevich 层化是可表现预层范畴的可达局部化。定义 40.3 再反演一小族态射，因此仍得到可表现范畴。$\square$

## 40.2 仿射直线投影使哪些映射相同

**定义 40.5.** Nisnevich sheaf $F$ 称为 $\mathbb A^1$-invariant，若对所有 $X\in\operatorname{Sm}_S$，映射

$$
F(X)\to F(X\times\mathbb A^1)
$$

为等价。

**命题 40.6.** $\mathbf H(S)$ 的对象可识别为 $\mathbb A^1$-invariant Nisnevich sheaves 的反射子范畴。

**证明.** 对定义 40.3 的箭头取映入 $F$ 的映射空间。由层化伴随与 Yoneda，所得正是定义 40.5 的映射。$\square$

**例子 40.7（仿射直线的收缩）.** 设 $i_0,i_1:\mathbb A^1_S\to \mathbb A^1_S\times_S\mathbb A^1_S$ 是第二个坐标取 $0$ 与 $1$ 的截面。在 $\mathbf H(S)$ 中两个截面都是同一个投影的逆，因而同伦。与乘法 $(x,t)\mapsto tx$ 复合，得到仿射直线上的零映射和恒等映射同伦。这也显示了为什么定义 40.3 选取投影作为待反演的态射。

## 40.3 以 Tate 球为悬挂对象

**定义 40.8.** Tate 球是带基点的 motivic spaces 范畴 $\mathbf H_*(S)$ 中的余纤维

$$
T=\operatorname{cofib}\bigl((\mathbb A^1_S\setminus0)_+\longrightarrow(\mathbb A^1_S)_+\bigr).
$$

这里 $(-)_+$ 表示另加基点。由例子 40.7，$\mathbb A^1_S$ 可缩，所以上式给出 $\mathbb G_m$ 的非约化悬挂。把经单位点 $1$ 连接两个悬挂顶点的路径压成基点，得到等价的约化悬挂 $S^1\wedge(\mathbb G_m,1)$。相对于 $T$ 稳定化所得的范畴记为

$$
\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S)).
$$

**外部输入定理 40.9.** $\mathbf{SH}(S)$ 是稳定可表现的对称幺半 $\infty$-范畴，满足使 $T$ 可逆的对称幺半泛性质。取同伦范畴得到经典的稳定 motivic 同伦范畴。见 [Hoyois，*The six operations in equivariant motivic homotopy theory*，§6.1、Proposition 6.4(1) 与 Remark 6.21 的平凡群情形](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf)。

**外部输入定理 40.10（Betti 实现）.** 若 $S=\operatorname{Spec}\mathbb C$，取带解析拓扑的复点并取同伦型。该构造的余极限延拓尊重 Nisnevich 下降和 $\mathbb A^1$-局部化，与 $T$-稳定化相容，给出对称幺半函子

$$
\mathbf{SH}(\mathbb C)\longrightarrow\mathbf{Sp}.
$$

复点保持有限积，因而从预层余极限延拓所得的函子与带基点的 smash product 相容。下降用复点把 Nisnevich 覆盖送到有局部截面的族，局部截面使其 Čech 实现恢复原空间。$\mathbb A^1$ 投影被送到可缩因子的投影。见 [Dugger–Isaksen，*Topological hypercovers and $\mathbb A^1$-realizations*，§5.1、Theorem 5.2](https://people.math.rochester.edu/faculty/doug/otherpapers/dugger-hypercover.pdf)。

在未稳定的 Betti 实现下，可以直接计算 $T$。$\mathbb C$ 可缩，带基点的同伦余纤维等价于 $\mathbb C^\times$ 的非约化悬挂。由 $\mathbb C^\times$ 形变收缩到 $S^1$，得到

$$
\operatorname{cofib}\bigl((\mathbb C^\times)_+\to\mathbb C_+\bigr)\simeq S^2.
$$

于是稳定的 Betti 实现把 $T$ 悬挂变成二重悬挂，把 $(\mathbb G_m,1)$ 悬挂变成一重悬挂。

## 40.4 开闭分解在稳定范畴中怎样读

**外部输入定理 40.11.** 在 Noetherian、有限 Krull 维基概形组成的范畴上，$\mathbf{SH}(-)$ 形成六操作形式主义。任意态射 $f:X\to Y$ 有 $f^*\dashv f_*$；若 $f$ separated 且 finite type，则另有 $f_!\dashv f^!$。连同

$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes-,\quad \underline{\operatorname{Hom}}
$$

这些操作满足[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)的基变换、投影公式与开闭局部化。具体地，在笛卡尔方块中，若 $f':X\times_Y Y'\to Y'$ 是 $f:X\to Y$ 沿 $g:Y'\to Y$ 的拉回，且 $g':X\times_YY'\to X$，则 $g^*f_!\simeq f'_!(g')^*$，并有 $f_!(E\otimes f^*F)\simeq f_!E\otimes F$。若 $f$ proper，用 $f_!\simeq f_*$ 可得相应的普通直像基变换。若 $f$ 光滑且属于上述例外操作的适用范围，则 $f^!\simeq\Sigma^{T_f}f^*$，其中 $\Sigma^{T_f}$ 表示相对切丛的 Thom 扭曲。对正则闭嵌入应用绝对纯性时，需要相应系数理论的绝对纯性定理及其几何前提。见 [Hoyois，Theorem 6.18 与 Remark 6.21 的平凡群情形](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf)。

**命题 40.12.** 若 $j:U\hookrightarrow X$ 为开嵌入，$i:Z\hookrightarrow X$ 为闭补，则对 $E\in\mathbf{SH}(X)$ 有余纤维序列

$$
j_!j^*E\to E\to i_*i^*E.
$$

**证明.** 第一箭头是 $j_!\dashv j^*$ 的余单位，第二箭头是 $i^*\dashv i_*$ 的单位。定理 40.11 的局部化公理将后者识别为前者的余纤维。$\square$

## 40.5 闭补的余纤维与法丛

**外部输入定理 40.13（Homotopy purity）.** 设 $S$ 为有限 Krull 维的 Noetherian 概形，$i:Z\hookrightarrow X$ 是光滑 $S$-概形之间的闭嵌入，法丛为 $N_{Z/X}$。向法丛的形变在 $\mathbf H_*(S)$ 中给出等价

$$
X/(X\setminus Z)\simeq \operatorname{Th}(N_{Z/X}).
$$

见 [Morel–Voevodsky，*$\mathbb A^1$-homotopy theory of schemes*，§3、Theorem 2.23](https://numdam.org/item/PMIHES_1999__90__45_0/) 与 [Hoyois，Theorem 3.23 的平凡群情形](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf)。

**定义 40.14.** 向量丛 $V\to X$ 的 Thom space 定义为

$$
\operatorname{Th}(V)=V/(V\setminus X)
$$

其中 $X$ 通过零截面嵌入 $V$，商表示加基点后的同伦余纤维。取 $V=\mathbb A^1_S$、$X=S$ 时，右端便是定义 40.8 的 $T$。

**命题 40.15.** 对零向量丛 $0_X$，$\operatorname{Th}(0_X)\simeq X_+$。

**证明.** 零向量丛的总空间是 $X$，零截面的补为空。故其 Thom 空间为 $\operatorname{cofib}(*\to X_+)\simeq X_+$。$\square$

对原点截面 $S\hookrightarrow\mathbb A^2_S$，法丛是平凡秩二丛。令 $U=\mathbb A^1_S\setminus0$。原点的补由 $U\times_S\mathbb A^1_S$ 与 $\mathbb A^1_S\times_S U$ 覆盖，交集为 $U\times_SU$。在 Nisnevich 层中，两个开集沿交集的推出正是这个补。加基点后，$(X\times_S Y)_+$ 等价于 $X_+\wedge Y_+$。由于 smash product 分别保持余极限，先压去第一个坐标的 $U$，再压去第二个坐标的 $U$，便得到

$$
\mathbb A^2_S/(\mathbb A^2_S\setminus0)\simeq T\wedge T.
$$

当 $S=\operatorname{Spec}\mathbb C$ 时，Betti 实现把它送到 $S^2\wedge S^2\simeq S^4$。

## 40.6 取模得到 motives

**外部输入定理 40.16.** 设 $k$ 为 perfect field，$e$ 为其 characteristic exponent。存在 motivic Eilenberg--Mac Lane spectrum $H\mathbb Z$，并有对称幺半等价

$$
\operatorname{Mod}_{H\mathbb Z[1/e]}(\mathbf{SH}(k))
\simeq
\mathbf{DM}(k,\mathbb Z[1/e]).
$$

右端取 Voevodsky 有有限对应的 motives 的稳定 $\infty$-范畴，特征 $0$ 时 $e=1$。比较来自对称幺半 Quillen 等价，其正特征版本要求反演特征。一般基概形上的比较需给出相应的 transfers、系数与基底假设。见 [Röndigs–Østvær，*Modules over motivic cohomology*，§1 的主定理](https://www.sciencedirect.com/science/article/pii/S0001870808001655)、[Hoyois–Kelly–Østvær，*The motivic Steenrod algebra in positive characteristic*，§5.2、Theorem 5.8](https://ems.press/content/serial-article-files/32263?nt=1) 与 [Elmanto–Kolderup，*On modules over motivic ring spectra*，Corollary 5.3](https://arxiv.org/abs/1708.05651)。

**注 40.17.** 在定理 40.16 的基域与系数条件下，从 $\mathbf{SH}(k)$ 到 motives 的线性化由自由 $H\mathbb Z[1/e]$-模函子 $X\mapsto H\mathbb Z[1/e]\otimes X$ 实现。

## 40.7 在生成元上检测等价

**外部输入定理 40.18.** 若 $S$ Noetherian 且有限 Krull 维，则 $\mathbf{SH}(S)$ compactly generated；一组紧生成子可取

$$
\Sigma^{p,q}\Sigma^\infty_T X_+,
$$

其中 $X\in\operatorname{Sm}_S$、$p,q\in\mathbb Z$，并约定 $\Sigma^{p,q}$ 为 $p-q$ 次普通悬挂和 $q$ 次 $(\mathbb G_m,1)$ 悬挂的复合。两种悬挂在 $\mathbf{SH}(S)$ 中都可逆。紧性和生成性见 [Hoyois，Proposition 6.4(2)–(3) 与 Remark 6.21 的平凡群情形](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf)。

**命题 40.19（紧生成子检测）.** 设 $C$ 是 compactly generated stable $\infty$-category，$\mathcal G\subseteq C^\omega$ 是一组紧生成子。则对象 $X\in C$ 为零当且仅当

$$
\operatorname{Map}_C(\Sigma^mG,X)\simeq *
$$

对所有 $G\in\mathcal G$ 与 $m\in\mathbb Z$ 成立。因此态射 $u:X\to Y$ 是等价，当且仅当

$$
\operatorname{Map}_C(\Sigma^mG,u)
$$

对所有 $G,m$ 为等价。

**证明.** 所列映射空间可缩，特别给出[定义 26.2](26_compact_generation_brown_representability_and_bousfield_localization.md)所需的 $\pi_0$ 消失，因此 $X\simeq0$。反向来自零对象的泛性质。对态射应用同一判据，因为向 $\operatorname{fib}(u)$ 映射得到 $\operatorname{Map}_C(\Sigma^mG,u)$ 的零点纤维。$\square$

**注 40.20.** 对 $\mathbf{SH}(S)$ 使用这个判据时，测试对象是定理 40.18 列出的几何生成元。若进一步要判定一个正合实现函子是否保守，还需验证它反映零对象，见命题 26.4。

同一个 Tate 球由开补的余纤维定义，经 Betti 实现成为 $S^2$，也作为平凡线丛的 Thom 空间进入纯性公式。更一般的基变换、绝对纯性与 Thom 扭曲在本仓《Motivic Homotopy and Six Functors》中展开。[第五章六操作与局部化](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/motivic-homotopy-six-functors/05_motivic_six_operations_proper_and_localization.md) · [第六章 Thom 空间与纯性](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/motivic-homotopy-six-functors/06_homotopy_purity_thom_spaces_and_purity_transformations.md)

## 练习

[查看本章题解](SOLUTIONS.md#第四十章)

<div data-mb-exercise="ct-40-1">

**练习 40.1.** 定义 $\operatorname{Sm}_S$ 和 $\mathcal P(\operatorname{Sm}_S)$。

</div>

<div data-mb-exercise="ct-40-2">

**练习 40.2.** 定义 Nisnevich sheaves of spaces。

</div>

<div data-mb-exercise="ct-40-3">

**练习 40.3.** 定义 motivic spaces $\mathbf H(S)$。

</div>

<div data-mb-exercise="ct-40-4">

**练习 40.4.** 证明 $\mathbf H(S)$ presentable。

</div>

<div data-mb-exercise="ct-40-5">

**练习 40.5.** 定义 $\mathbb A^1$-invariant sheaf。

</div>

<div data-mb-exercise="ct-40-6">

**练习 40.6.** 证明 motivic spaces 可识别为 $\mathbb A^1$-invariant Nisnevich sheaves。

</div>

<div data-mb-exercise="ct-40-7">

**练习 40.7.** 定义 Tate sphere $T$。

</div>

<div data-mb-exercise="ct-40-8">

**练习 40.8.** 定义 $\mathbf{SH}(S)$。

</div>

<div data-mb-exercise="ct-40-9">

**练习 40.9.** 说明复 realization 如何由泛性质诱导。

</div>

<div data-mb-exercise="ct-40-10">

**练习 40.10.** 陈述 motivic 六操作。

</div>

<div data-mb-exercise="ct-40-11">

**练习 40.11.** 写出 motivic localization triangle。

</div>

<div data-mb-exercise="ct-40-12">

**练习 40.12.** 陈述 homotopy purity。用两个坐标开集覆盖计算 $\mathbb A^2_S/(\mathbb A^2_S\setminus0)$，并求其复 Betti 实现。

</div>

<div data-mb-exercise="ct-40-13">

**练习 40.13.** 证明 $\operatorname{Th}(0_X)\simeq X_+$。

</div>

<div data-mb-exercise="ct-40-14">

**练习 40.14.** 说明 $\mathbf{SH}(S)$ 的 compact generation 如何用于检测等价。

</div>
