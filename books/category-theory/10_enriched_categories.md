# 第十章：富范畴、加权极限与 enriched Yoneda

第九章给出了带奇偶度数的内部 Hom。若两个 Hom 对象中的元素各有一个度数，就可以要求复合的度数是两者之和。富范畴用基范畴的张量把这条规则写为复合态射。第十一章用普通 end 记录自然性的等式，本章再用内部 Hom 写出能同时检查各个度数的等化子。

这里 $\mathcal V$ 指富化的基范畴。小富范畴是对象集为 $\mathcal U$-小的富范畴。

## 10.1 富范畴

**定义 10.1.** 设 $(\mathcal V,\otimes,\mathbb 1)$ 为幺半范畴。一个 $\mathcal V$-富范畴（$\mathcal V$-enriched category）$\mathcal A$ 由以下数据组成：

1. 一个对象类 $\operatorname{Ob}(\mathcal A)$。
2. 对任意 $A,B$，一个 Hom 对象
   $$
   \mathcal A(A,B)\in\mathcal V.
   $$
3. 对任意 $A,B,C$，复合态射
   $$
   \mathcal A(B,C)\otimes\mathcal A(A,B)\to\mathcal A(A,C).
   $$
4. 对任意 $A$，单位态射
   $$
   \mathbb 1\to\mathcal A(A,A).
   $$

记复合为 $m_{A,B,C}$，单位为 $j_A$。从 $(\mathcal A(C,D)\otimes\mathcal A(B,C))\otimes\mathcal A(A,B)$ 出发，先复合前两项再复合第三项，等于先用结合约束再复合后两项，即

$$
m_{A,B,D}\circ(m_{B,C,D}\otimes\operatorname{id})
=m_{A,C,D}\circ(\operatorname{id}\otimes m_{A,B,C})\circ\alpha .
$$

把 $j_B$ 插在 $\mathcal A(A,B)$ 左边再复合，所得态射须等于左单位约束 $\lambda$。把 $j_A$ 插在右边再复合，所得态射须等于右单位约束 $\rho$。

**例子 10.2.** 当 $\mathcal V=\mathbf{Set}$ 且 $\otimes=\times$ 时，$\mathcal V$-富范畴就是普通范畴。

**例子 10.3.** 当 $\mathcal V=\mathbf{Ab}$ 且 $\otimes=\otimes_{\mathbb Z}$ 时，$\mathcal V$-富范畴是预加性范畴：Hom 是阿贝尔群，复合双线性。

**例子 10.4.** 取偏序 $([0,\infty],\geq)$ 为基范畴，以加法为张量、$0$ 为单位，且 $x+\infty=\infty$。一个 Hom 对象写作 $d(A,B)$。单位态射存在当且仅当 $d(A,A)=0$。复合态射存在当且仅当 $d(B,C)+d(A,B)\ge d(A,C)$，即三角不等式。所有平行态射相等，所以一旦这些态射存在，结合与单位相干律自动满足。这里允许不对称、无穷距离以及不同对象间的零距离。

现在以[第九章](09_closed_categories_and_day_convolution.md) 的奇偶分次集合为基范畴，张量为卷积 $\star$。构造一个只有对象 $*$ 的富范畴 $\mathcal A$，取 Hom 对象为例子 9.16 中的 $M$，其偶度只有 $e$，奇度只有 $t$。在 $M\star M$ 中令 $(m,n)$ 复合为 $mn$，其中 $e$ 为单位，$tt=e$。这个乘法保度数，因为两次奇度相加为偶度。它是二元群的乘法，故结合律成立。富单位 $I\to M$ 选出 $e$，所以富范畴的单位律也成立。

## 10.2 富函子

**定义 10.5.** $\mathcal V$-富函子 $F:\mathcal A\to\mathcal B$ 由对象函数 $A\mapsto F A$ 和 Hom 态射

$$
F_{A,B}:\mathcal A(A,B)\to\mathcal B(F A,F B)
$$

组成，并与单位和复合相容。

若 $\mathcal V$ 局部小，则每个富范畴有底层普通范畴，其 Hom 集为

$$
\mathcal V(\mathbb 1,\mathcal A(A,B)).
$$

复合由 $\mathbb1\cong\mathbb1\otimes\mathbb1$、两条给定态射的张量和富复合给出，恒等态射为 $j_A$。普通结合律与单位律继承自富版本。

对刚构造的一对象富范畴，$I$ 只有一个偶度元素，因此从 $I$ 到 $M$ 的态射只有选出 $e$ 的那一条。底层普通范畴只有一个恒等态射。奇度元素 $t$ 仍会出现在富自然性的相容式中。

当 $\mathcal V$ 右闭时，它以内部 Hom 自富化。富复合 $[Y,Z]\otimes[X,Y]\to[X,Z]$ 是依次评价两次的转置，单位 $\mathbb1\to[X,X]$ 由左单位约束 $\mathbb1\otimes X\to X$ 转置得到。连续三个内部 Hom 的两种复合转置后都按同一顺序评价，故满足结合律。若 $\mathcal V$ 对称，还可取富反范畴 $\mathcal A^{\operatorname{op}}$，互换 Hom 的源靶，并在反向复合时用对称约束交换两个张量因子。

## 10.3 富自然变换与富函子范畴

**定义 10.6.** 设 $\mathcal V$ 为闭对称幺半范畴，且有以下积和等化子，例如当 $\mathcal A$ 小且 $\mathcal V$ 有小极限时。对富函子 $F,G:\mathcal A\to\mathcal B$，富自然变换对象是等化子

$$
\operatorname{Nat}_{\mathcal V}(F,G)
\longrightarrow
\prod_A\mathcal B(F A,G A)
\rightrightarrows
\prod_{A,B}[\mathcal A(A,B),\mathcal B(F A,G B)].
$$

两个箭头分别取分量 $A$ 后与 $G_{A,B}$ 后复合，及取分量 $B$ 后与 $F_{A,B}$ 前复合。确切地说，给定族 $x_A:T\to\mathcal B(F A,G A)$，它来自等化子中的态射，当且仅当对每个 $A,B$，从 $T\otimes\mathcal A(A,B)$ 出发的以下两条复合相等。

$$
\begin{aligned}
T\otimes\mathcal A(A,B)&\xrightarrow{\;\text{交换}\;}
\mathcal A(A,B)\otimes T
\xrightarrow{G_{A,B}\otimes x_A}
\mathcal B(G A,G B)\otimes\mathcal B(F A,G A)
\xrightarrow{m_{\mathcal B}}\mathcal B(F A,G B),\\
T\otimes\mathcal A(A,B)&\xrightarrow{x_B\otimes F_{A,B}}
\mathcal B(F B,G B)\otimes\mathcal B(F A,F B)
\xrightarrow{m_{\mathcal B}}\mathcal B(F A,G B).
\end{aligned}
$$

这就是富 end $\int_A\mathcal B(F A,G A)$ 的相容条件。取 $T=\mathbb1$ 得到富自然变换的分量条件。富自然变换对象之间的复合由各个 $A$ 处的富复合给出：对于 $F,G,H$，先用 $H$ 与从 $G$ 到 $H$ 的分量的相容式，再用 $G$ 与从 $F$ 到 $G$ 的分量的相容式，所得复合分量满足 $F,H$ 的相容式。富单位分量由 $\mathcal B$ 的单位给出。富复合和单位的公理经各投影后化为 $\mathcal B$ 的相应公理，因此富函子和这些 Hom 对象构成富函子范畴

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A,\mathcal B).
$$

**命题 10.7.** 当 $\mathcal V=\mathbf{Set}$ 时，定义 10.6 恢复普通自然变换集合。

**证明.** 在 $\mathbf{Set}$ 中取单点为测试对象，族 $x_A$ 就是一族态射 $FA\to GA$。对每个 $u\in\mathcal A(A,B)$，相容式为 $G(u)x_A=x_BF(u)$。这与命题 11.6 的自然变换集合是同一个等化子。$\square$

**命题 10.8.** 若满足定义 10.6 的存在条件，则富函子 $F,G:\mathcal A^{\operatorname{op}}\to\mathcal V$ 的 Hom 对象为

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(F,G)
=
\int_{B\in\mathcal A^{\operatorname{op}}}[F(B),G(B)].
$$

**证明.** $\mathcal V$ 作为自身富范畴时，Hom 对象为内部 Hom $[X,Y]$。代入定义 10.6 即得。$\square$

## 10.4 富预层与 enriched Yoneda

**定义 10.9.** 设 $\mathcal V$ 闭对称幺半且有所有小极限，$\mathcal A$ 是小 $\mathcal V$-富范畴。$\mathcal A$ 上的富预层是富函子

$$
\mathcal A^{\operatorname{op}}\to\mathcal V.
$$

富 Yoneda 嵌入把 $A$ 送到富可表预层

$$
\mathcal A(-,A):\mathcal A^{\operatorname{op}}\to\mathcal V.
$$

富可表预层的作用由富复合 $\mathcal A(B,A)\otimes\mathcal A(C,B)\to\mathcal A(C,A)$ 转置得到。要把这些预层组成富函子，给定 $A,A'$，对每个 $B$ 将复合

$$
\mathcal A(A,A')\otimes\mathcal A(B,A)\longrightarrow\mathcal A(B,A')
$$

转置成从 $\mathcal A(A,A')$ 到 $[\mathcal A(B,A),\mathcal A(B,A')]$ 的分量。该族在定义 10.6 的两条路径上相等，因为先对 $B$ 预复合再对 $A$ 后复合，与用相反次序复合，由富结合律给出同一态射。因此它经富自然变换对象因子化，给出 Yoneda 嵌入的 Hom 态射。保持单位与复合可在每个分量的转置上检查，分别化为富单位律与富结合律。

**定理 10.10（enriched Yoneda）.** 对富预层 $F:\mathcal A^{\operatorname{op}}\to\mathcal V$，存在 $\mathcal V$ 中自然同构

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(\mathcal A(-,A),F)\cong F(A),
$$

其中左边是富函子范畴中的 Hom 对象。

**证明.** 由命题 10.8，左边是 end

$$
\int_{B\in\mathcal A^{\operatorname{op}}}[\mathcal A(B,A),F(B)].
$$

按定义 10.6，从对象 $X\in\mathcal V$ 到该富 end 的态射由一族分量给出。将分量转置，得到

$$
\widetilde\theta_B:X\otimes\mathcal A(B,A)\to F(B).
$$

写 $\rho_{C,B}:F(B)\otimes\mathcal A(C,B)\to F(C)$ 为富预层的反变作用。相容条件要求从 $(X\otimes\mathcal A(B,A))\otimes\mathcal A(C,B)$ 出发，先用 $\widetilde\theta_B$ 再用 $\rho_{C,B}$，等于先用结合约束及 $m_{C,B,A}$，再用 $\widetilde\theta_C$。

另一方面，态射 $u:X\to F(A)$ 通过富预层 $F$ 的作用给出

$$
X\otimes\mathcal A(B,A)
\xrightarrow{u\otimes\operatorname{id}}
F(A)\otimes\mathcal A(B,A)
\longrightarrow F(B),
$$

最后一箭头是 $\rho_{B,A}$。这个族满足上述相容条件，因为富函子 $F$ 保持复合。

反过来，给定相容的族 $\widetilde\theta_B$，取 $B=A$ 并与单位 $\mathbb1\to\mathcal A(A,A)$ 复合，得到

$$
X\cong X\otimes\mathbb1
\to X\otimes\mathcal A(A,A)
\xrightarrow{\widetilde\theta_A}F(A).
$$

两个构造互逆。从 $u:X\to F(A)$ 构造出的族在 $B=A$ 处与单位复合正是 $u$，由富函子单位律给出。反过来，把相容条件用于 $\mathcal A(B,A)$，并取可表预层在 $A$ 处的单位 $j_A$。在先用可表预层作用的一侧，复合 $\mathcal A(A,A)\otimes\mathcal A(B,A)\to\mathcal A(B,A)$ 与 $j_A$ 给出恒等态射，所以结果为 $\widetilde\theta_B$。另一侧先取 $\widetilde\theta_A$ 沿 $j_A$ 的限制 $u$，再用 $F$ 的反变作用。于是每个 $\widetilde\theta_B$ 都恢复。故对所有 $X$ 有自然双射

$$
\mathcal V\left(X,\int_B[\mathcal A(B,A),F(B)]\right)
\cong
\mathcal V(X,F(A)).
$$

由 Yoneda 引理在 $\mathcal V$ 中的形式，得到所需同构。它对 $F$ 富自然，因为后复合与在单位处取值相容。对 $A$ 的反变富自然性可在富 Hom 对象 $\mathcal A(A,A')$ 上检验。在分量 $A'$ 沿相应的可表预层态射预复合，再于 $A$ 处取单位，与直接在 $A'$ 处取单位再施加 $F$ 的反变作用相同。这正是定义 10.6 的相容式。$\square$

## 10.5 加权极限

**定义 10.11.** 设 $\mathcal V$ 闭对称幺半，且以下富函子范畴的 Hom 对象存在。例如可取小富范畴 $\mathcal J$，并设 $\mathcal V$ 有小极限。对富图形 $D:\mathcal J\to\mathcal A$ 和权重（weight）$W:\mathcal J\to\mathcal V$，$D$ 的 $W$-加权极限为对象 $\{W,D\}\in\mathcal A$，对任意 $A\in\mathcal A$ 有关于 $A$ 富自然的同构

$$
\mathcal A(A,\{W,D\})
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J,\mathcal V)(W,\mathcal A(A,D-)).
$$

加权余极限使用反变权重 $W:\mathcal J^{\operatorname{op}}\to\mathcal V$，其泛性质是关于 $A$ 富自然的同构。

$$
\mathcal A(W\star D,A)
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J^{\operatorname{op}},\mathcal V)(W,\mathcal A(D-,A)).
$$

**注 10.12.** 取 $\mathcal V=\mathbf{Set}$ 时，常值单点权重给出普通锥形极限和余极限。以极限为例，从常值单点函子到 $\mathcal A(A,D-)$ 的自然变换就是从 $A$ 出发的相容投影族。

## 10.6 富满忠实、张量与边界条件

**例子 10.13（一对象富范畴）.** 一对象 $\mathcal V$-富范畴等价于 $\mathcal V$ 中的代数对象。若唯一对象为 $*$，则 Hom 对象 $M=\mathcal A(*,*)$ 带有复合

$$
M\otimes M\to M
$$

和单位 $\mathbb1\to M$，富范畴的结合律和单位律正是代数对象公理。一对象富范畴之间的富函子，其 Hom 态射必须保持这两种结构，因而对应于代数对象的态射。

**例子 10.14（度量空间的富函子）.** 对 $\mathcal V=([0,\infty],\ge,+,0)$，富函子 $F:X\to Y$ 是非扩张映射。确切地说，Hom 态射

$$
d_X(x,x')\to d_Y(Fx,Fx')
$$

在偏序 $([0,\infty],\ge)$ 中存在，当且仅当

$$
d_Y(Fx,Fx')\le d_X(x,x').
$$

因此富函子不增加距离。

**定义 10.15.** 富函子 $F:\mathcal A\to\mathcal B$ 称为富满忠实（fully faithful enriched functor），若对任意 $A,A'\in\mathcal A$，Hom 态射

$$
\mathcal A(A,A')\to\mathcal B(FA,FA')
$$

是 $\mathcal V$ 中的同构。若底层普通范畴上的函子本质满，则称 $F$ 在通常意义下本质满。

**命题 10.16（富 Yoneda 嵌入全忠实）.** 设定理 10.10 的假设成立。富 Yoneda 嵌入

$$
y:\mathcal A\to\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V),
\qquad
A\mapsto\mathcal A(-,A)
$$

是富满忠实的。

**证明.** 对任意 $A,B$，由定理 10.10 取 $F=\mathcal A(-,B)$，得到

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(\mathcal A(-,A),\mathcal A(-,B))
\cong
\mathcal A(A,B).
$$

这个同构的逆把 $\mathcal A(A,B)$ 送为逐对象由富复合 $\mathcal A(A,B)\otimes\mathcal A(C,A)\to\mathcal A(C,B)$ 诱导的族，正是 Yoneda 嵌入的 Hom 态射。因此该嵌入富满忠实。$\square$

**定义 10.17.** 在定义 10.11 的闭对称幺半基范畴中，给定 $V\in\mathcal V$ 及 $A\in\mathcal A$，对象 $V\odot A\in\mathcal A$ 称为 $A$ 被 $V$ 张量（tensor），若对任意 $B$ 有关于 $B$ 富自然的同构

$$
\mathcal A(V\odot A,B)\cong [V,\mathcal A(A,B)].
$$

对象 $A^V\in\mathcal A$ 称为 $A$ 被 $V$ 余张量（cotensor），若对任意 $B$ 有关于 $B$ 富自然的同构

$$
\mathcal A(B,A^V)\cong [V,\mathcal A(B,A)].
$$

**命题 10.18（一对象权重）.** 设 $\mathcal J$ 为一对象单位富范畴，权重由对象 $W\in\mathcal V$ 给出，图形 $D:\mathcal J\to\mathcal A$ 选出对象 $A\in\mathcal A$。若相应张量和余张量存在，则

$$
W\star D\cong W\odot A,\qquad
\{W,D\}\cong A^W.
$$

**证明.** 加权余极限的定义给出

$$
\mathcal A(W\star D,B)
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J^{\operatorname{op}},\mathcal V)(W,\mathcal A(A,B)).
$$

一对象富函子范畴的 Hom 对象在此处就是内部 Hom $[W,\mathcal A(A,B)]$。因此右边表示张量 $W\odot A$ 的泛性质。加权极限同理：

$$
\mathcal A(B,\{W,D\})
\cong
[W,\mathcal A(B,A)],
$$

这正是余张量 $A^W$ 的泛性质。$\square$

例如当 $\mathcal A=\mathcal V$ 取内部 Hom 富化时，命题 9.12 给出 $W\odot A\cong W\otimes A$，并在利用对称性识别 $B\otimes W$ 与 $W\otimes B$ 后给出 $A^W\cong[W,A]$。在奇偶分次的 $\mathcal V$ 中，取权重 $\Pi=y(1)$ 时，卷积 $\Pi\star A$ 和内部 Hom $[\Pi,A]$ 都交换 $A$ 的两个度数。前者按卷积逐度计算，后者按命题 9.17 逐度计算。

**例子 10.19（存在性边界）.** 令 $\mathcal V=\mathbf{FinSet}$ 取笛卡尔幺半结构，令 $\mathcal A$ 为可数无限离散范畴，视为 $\mathbf{FinSet}$-富范畴。取两个到 $\mathbf{FinSet}$ 的常值富函子，分别取单点集和二元集。每个对象处有两种自然变换分量，而且这些分量可独立选择，所以富自然变换有无穷多个。若富函子范畴的该 Hom 对象存在，从单点集映入它的态射就应当给出这些富自然变换，但任何有限集合只提供有限个这样的态射。该 Hom 对象因而不存在。

## 10.7 奇偶分次的富 Yoneda 计算

**例子 10.20.** 回到第 10.1 节的一对象富范畴 $\mathcal A$，其 Hom 对象为 $M$，乘法满足 $tt=e$。富预层 $F$ 由一个分次集合 $R=F(*)$ 和右作用 $R\star M\to R$ 给出。这个作用就是富函子作用在内部 Hom 上的转置，富函子的公理写成 $x\cdot e=x$ 及 $(x\cdot m)\cdot n=x\cdot(mn)$。可表预层 $y(*)$ 取值为 $M$，右作用是它自己的乘法。

取 $R_i=\{r_i,s_i\}$，令 $t$ 把 $r_i$ 送到 $r_{i+1}$、把 $s_i$ 送到 $s_{i+1}$，并令 $e$ 固定一切元素。这个作用保总度数，且两次作用 $t$ 得到原来的元素，故确实给出富预层。

由命题 9.17，内部 Hom $[M,R]_d$ 的元素是一对像 $(f(e),f(t))$，分别落在 $R_d$ 与 $R_{d+1}$。取单点集中在度数 $d$ 的测试分次集合，定义 10.6 的富自然性就在这一度上要求

$$
f(mn)=f(m)\cdot n .
$$

令 $m=e,n=t$ 得 $f(t)=f(e)\cdot t$。反过来，任取 $x\in R_d$，令 $f(m)=x\cdot m$，右作用的结合律保证这个 $f$ 满足等式。因此两度中的允许分量分别是

$$
\begin{array}{c|c}
\text{度数}&\text{允许的 }(f(e),f(t))\\
0 & (r_0,r_1),\ (s_0,s_1)\\
1 & (r_1,r_0),\ (s_1,s_0).
\end{array}
$$

每一度的内部 Hom 原有四对候选像，富自然性选出两对。取 $f(e)$ 逐度给出 $\operatorname{Nat}_{\mathcal V}(y(*),F)\cong R$，这就是定理 10.10 的同构在这个例子中的计算。

## 练习

[查看本章题解](SOLUTIONS.md#第十章)

<div data-mb-exercise="ct-10-1">

**练习 10.1.** 证明 $\mathbf{Ab}$-富范畴的复合双线性。

</div>

<div data-mb-exercise="ct-10-2">

**练习 10.2.** 将一个预序集写成 $\mathbf{2}$-富范畴，其中 $\mathbf{2}=\{0<1\}$。

</div>

<div data-mb-exercise="ct-10-3">

**练习 10.3.** 描述 $\mathcal V=\mathbf{Cat}$ 时 $\mathcal V$-富范畴与 2-范畴的关系。

</div>

<div data-mb-exercise="ct-10-4">

**练习 10.4.** 在 $\mathcal V=\mathbf{Set}$ 时，说明常值单点权重怎样恢复通常的极限。再取指标范畴 $\mathcal J=*$、二元集权重 $W(*)=\{0,1\}$。若图形值为 $B$ 且 $B\times B$ 存在，计算 $\{W,D\}$。

</div>

<div data-mb-exercise="ct-10-5">

**练习 10.5.** 在例子 10.20 中保持各个 $R_i$ 及 $e$ 的作用，改令 $t$ 把 $r_i$ 送到 $s_{i+1}$、把 $s_i$ 送到 $r_{i+1}$。验证这仍给出富预层，再列出 $\operatorname{Nat}_{\mathcal V}(y(*),F)$ 在两个度数各自允许的像对 $(f(e),f(t))$。

</div>

<div data-mb-exercise="ct-10-6">

**练习 10.6.** 在 $\mathcal V=\mathbf{Ab}$ 的情形下，把定理 10.10 写成预加性范畴上的加性 Yoneda 引理。

</div>

<div data-mb-exercise="ct-10-7">

**练习 10.7.** 解释定理 10.10 的证明中为什么需要闭结构。

</div>

<div data-mb-exercise="ct-10-8">

**练习 10.8.** 证明一对象 $\mathcal V$-富范畴与 $\mathcal V$ 中的代数对象等价。

</div>

<div data-mb-exercise="ct-10-9">

**练习 10.9.** 用定理 10.10 证明富 Yoneda 嵌入富满忠实。

</div>

<div data-mb-exercise="ct-10-10">

**练习 10.10.** 对 $\mathcal V=([0,\infty],\ge,+,0)$，证明复合态射的存在等价于三角不等式，并验证富函子等价于非扩张映射。

</div>

<div data-mb-exercise="ct-10-11">

**练习 10.11.** 展开命题 10.18 中加权极限部分的证明。

</div>

<div data-mb-exercise="ct-10-12">

**练习 10.12.** 给出一个理由说明：若 $\mathcal V$ 缺少无限积，则小富范畴之间的富函子范畴 Hom 对象可能不存在。

</div>
