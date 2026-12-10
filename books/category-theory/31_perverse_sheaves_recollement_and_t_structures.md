# 第三十一章：Perverse sheaves、recollement 与 t-结构

同一个局部系统在光滑复曲线上要放在次数 $-1$，在一点上则要放在次数 $0$，才能成为反常层（perverse sheaf）。反常 t-结构把这些平移写成各层上的支撑与余支撑条件。球去掉原点后，开部的常值局部系统有多种延拓，原点上的茎与余茎会决定哪一种是中间延拓。开闭分解的六操作沿用[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)的记号。

## 31.1 可构造导出范畴与层化

**定义 31.1.** 设 $X$ 为复代数簇的解析化，或有限维复解析空间，给定由光滑复子流形组成的 Whitney 层化。以下固定一份有限层化

$$
X=\bigsqcup_{\alpha\in A}S_\alpha.
$$

本章固定系数域 $\Lambda$。写 $D^b_c(X,\Lambda)$ 表示 $D^b(X,\Lambda)$ 中的可构造复形 $K$，其中每个上同调层 $H^i(K)$ 在各 $S_\alpha$ 上局部常值，且茎为有限维 $\Lambda$-向量空间。在代数情形处理一般态射时允许改取相容的代数 Whitney 加细。有限维性用于对偶与有界性的结论。若把域换为一般 Noetherian 系数环，需另行指定对偶、有限性和所用的 t-结构。

**定义 31.2.** 对 stratum 嵌入 $i_\alpha:S_\alpha\hookrightarrow X$，称

$$
i_\alpha^*K,\qquad i_\alpha^!K
$$

分别为 $K$ 沿该 stratum 的 restriction 和 corestriction。

**命题 31.3.** 对有限层化，stratum restrictions $\{i_\alpha^*\}_{\alpha\in A}$ 联合保守。

**证明.** 每个点 $x\in X$ 属于某个 $S_\alpha$，且 $(i_\alpha^*K)_x\simeq K_x$。若所有 $i_\alpha^*K$ 为零，则 $K$ 的每个上同调层在所有点的茎都为零，所以 $K\simeq0$。限制函子正合，将此论证应用到任意态射的余纤维可知它们联合反映等价。$\square$

## 31.2 标准 t-结构与 perverse t-结构

**定义 31.4.** $D^b_c(X,\Lambda)$ 的标准 t-结构由普通 sheaf cohomology 定义：

$$
D^{\le0}=\{K\mid H^i(K)=0\text{ for }i>0\},
$$

$$
D^{\ge0}=\{K\mid H^i(K)=0\text{ for }i<0\}.
$$

其 heart 是可构造 sheaves 的阿贝尔范畴。

**定义 31.5.** 在定义 31.1 的语境中，取中间反常度（middle perversity），定义

$$
{}^pD^{\le0}(X)=
\{K\in D^b_c(X)\mid H^i(i_\alpha^*K)=0\text{ for all }i>-\dim_\mathbb C S_\alpha\},
$$

$$
{}^pD^{\ge0}(X)=
\{K\in D^b_c(X)\mid H^i(i_\alpha^!K)=0\text{ for all }i<-\dim_\mathbb C S_\alpha\}.
$$

**外部输入定理 31.6.** 上述两类构成 $D^b_c(X)$ 上的 t-结构，称为 middle perverse t-structure。其 heart

$$
\operatorname{Perv}(X)={}^pD^{\le0}(X)\cap{}^pD^{\ge0}(X)
$$

是阿贝尔范畴。见 [BBD，*Faisceaux pervers*，§§1.4、2.1](https://publications.ias.edu/deligne/paper/396) 及 [Maxim–Schürmann，*Constructible sheaf complexes in complex geometry and applications*，Theorem 2.18](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。

**例子 31.7.** 在以单个 stratum 看待的纯 $d$ 维复流形 $X$ 上，有限秩局部系统 $L$ 给出 perverse sheaf $L[d]$。此时 $i^*=i^!=\operatorname{id}$，两条消失条件合起来要求上同调集中于次数 $-d$。

**命题 31.8.** 若 $X$ 为一点，则 $\operatorname{Perv}(X)$ 等于有限维 $\Lambda$-模范畴。

**证明.** 唯一 stratum 的维数为 $0$，且 $i^*=i^!=\operatorname{id}$。Perverse 条件变为 $H^i(K)=0$ 对 $i>0$ 和 $i<0$，即 $K$ 只在 $0$ 次有 cohomology。因此 heart 是普通有限维 $\Lambda$-模。$\square$

## 31.3 Recollement 与 t-结构粘合

本章在可构造有界范畴中使用开闭分解时，$Z$ 是相容层化中的闭层并，$U$ 取诱导层化。对解析开嵌入的一般输入 $K$，要先确认 $j_!K$ 相对于 $X$ 的某个相容 Whitney 层化可构造，随后 $Rj_*K\simeq Rj_*j^*j_!K$ 也可构造。更一般地，复代数态射的 $Rf_*,Rf_!$ 保持代数可构造有界复形。对解析态射，$f$ 在复形的支撑上适当是一个充分条件。见 [Maxim–Schürmann，Theorems 2.5–2.6](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。

**定义 31.9.** 设 $j:U\hookrightarrow X$ 为开嵌入，$i:Z\hookrightarrow X$ 为闭补，并在相关有界可构造范畴上有第 28 章所述的 recollement。一个 t-结构在该 recollement 下由 $U$ 与 $Z$ 上 t-结构粘合，若

$$
K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z),
$$

$$
K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z).
$$

**外部输入定理 31.10（BBD gluing）.** 在 recollement

$$
D(Z)\rightleftarrows D(X)\rightleftarrows D(U)
$$

中，任给 $D(Z)$ 和 $D(U)$ 上的 t-结构，公式 31.9 定义 $D(X)$ 上唯一的粘合 t-结构。Perverse t-结构按照闭层与其开补的分解，由 strata 上按复维数平移的标准 t-结构逐层粘合得到。见 [BBD，*Faisceaux pervers*，Théorème 1.4.10](https://publications.ias.edu/sites/default/files/Faisceaux%20pervers.pdf#page=49)。

**命题 31.11.** 若 $X=U\sqcup Z$ 的 perverse t-结构由 $U,Z$ 粘合，则 $K\in\operatorname{Perv}(X)$ 当且仅当

$$
j^*K\in\operatorname{Perv}(U),\qquad i^*K\in{}^pD^{\le0}(Z),\qquad i^!K\in{}^pD^{\ge0}(Z).
$$

**证明.** $K$ perverse 等价于 $K\in{}^pD^{\le0}(X)$ 且 $K\in{}^pD^{\ge0}(X)$。由粘合定义，第一条件等价于

$$
j^*K\in{}^pD^{\le0}(U),\quad i^*K\in{}^pD^{\le0}(Z),
$$

第二条件等价于

$$
j^*K\in{}^pD^{\ge0}(U),\quad i^!K\in{}^pD^{\ge0}(Z).
$$

合并 $j^*$ 的两个条件得到 $j^*K\in\operatorname{Perv}(U)$。$\square$

## 31.4 中间延拓

**定义 31.12.** 在由 $U$ 与闭补粘合的 perverse t-结构下，定义 heart 上的中间延拓

$$
j_{!*}P=\operatorname{im}\bigl({}^pj_!P\to{}^pj_*P\bigr),
$$

其中 ${}^pj_!P={}^{p}H^0(j_!P)$，${}^pj_*P={}^{p}H^0(Rj_*P)$。态射由 $j_!P\to Rj_*P$ 诱导，像取在反常 heart 中。$j^*$ 在 heart 上正合，这两个函子分别是它的左伴随与右伴随，分别右正合与左正合。

**外部输入定理 31.13.** 若 $P\in\operatorname{Perv}(U)$，则中间延拓 $j_{!*}P$ 连同其开部限制的识别，由下列条件刻画，且在保持该识别的唯一同构意义下唯一：

1. 给定 $j^*j_{!*}P\simeq P$。
2. 没有非零 subobject 或 quotient object 支撑在 $Z=X\setminus U$ 上。

这里的支撑条件等价于施加 $j^*$ 后为零。见 [BBD，*Faisceaux pervers*，§1.4](https://publications.ias.edu/deligne/paper/396) 及 [Maxim–Schürmann，Proposition 2.44](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。

**证明.** 记 $L={}^pj_!P$、$R={}^pj_*P$。对闭支撑对象 $Q$，由伴随知 $\operatorname{Hom}(L,Q)=0=\operatorname{Hom}(Q,R)$。因此 $L\to\operatorname{im}(L\to R)$ 排除了非零闭支撑商，而 $\operatorname{im}(L\to R)\hookrightarrow R$ 排除了非零闭支撑子对象。限制到开部，$L\to R$ 成为恒等，故其像的开部为 $P$。反过来，若 $K$ 满足两条条件，则伴随给出 $L\to K\to R$，限制后都为恒等。由于 $j^*$ 正合，第一箭头的余核与第二箭头的核都支撑在闭补上，从而都为零。这就把 $K$ 识别为像。两个相容的识别之差在开部为零，其像是闭支撑子对象，故识别唯一。$\square$

**命题 31.14.** 若 $P$ 是 simple perverse sheaf，则 $j_{!*}P$ 也是 simple。

**证明.** 设 $0\ne Q\subseteq j_{!*}P$ 是 perverse subobject。限制到 $U$ 得 $j^*Q\subseteq P$。因 $P$ simple，$j^*Q$ 为 $0$ 或 $P$。若 $j^*Q=0$，则 $Q$ 支撑在 $Z$ 上，与中间延拓无非零闭支撑 subobject 矛盾。故 $j^*Q=P$。此时 quotient $j_{!*}P/Q$ 限制到 $U$ 为零，故支撑在 $Z$ 上；中间延拓无非零闭支撑 quotient，因此 quotient 为零，$Q=j_{!*}P$。$\square$

**穿孔球的计算.** 令 $X$ 为 $\mathbb C^d$ 中以 $0$ 为心的开球，$d\ge 1$，$U=X\setminus\{0\}$，$i:\{0\}\hookrightarrow X$。取 $P=\Lambda_U[d]$。因为小穿孔球形变收缩到 $S^{2d-1}$，$i^*Rj_*P$ 的非零上同调次数为 $-d$ 与 $d-1$，各为 $\Lambda$。当 $d\ge 2$，次数 $d-1$ 违反闭层上的支撑条件，故普通导出直接像已经越过反常 heart 的边界。

常值复形 $\Lambda_X[d]$ 的茎是 $\Lambda[d]$，余茎由小球与穿孔小球的相对上同调计算，是 $\Lambda[-d]$。它在开部是 $P$，在原点同时满足 31.5 的两条不等式。对任意有限维 $\Lambda$-向量空间 $V$，$\operatorname{Hom}(V,i^!\Lambda_X[d])$ 和 $\operatorname{Hom}(i^*\Lambda_X[d],V)$ 都为零。由伴随和命题 31.17，这排除了非零闭支撑子对象和商对象。于是定理 31.13 给出 $j_{!*}P\simeq\Lambda_X[d]$。

## 31.5 Verdier 对偶与 perverse heart

**外部输入定理 31.15.** 在定义 31.1 的域系数、有限维可构造情形下，Verdier 对偶 $\mathbb D_X$ 是反等价，并交换 perverse t-结构的两半：

$$
\mathbb D_X({}^pD^{\le0})={}^pD^{\ge0},\qquad
\mathbb D_X({}^pD^{\ge0})={}^pD^{\le0}.
$$

因此 $\mathbb D_X$ 限制为反等价

$$
\operatorname{Perv}(X)^{op}\simeq\operatorname{Perv}(X).
$$

**次数怎样交换.** Verdier 对偶是反等价且满足 $i_\alpha^!\mathbb D_X K\simeq\mathbb D_{S_\alpha}(i_\alpha^*K)$、$i_\alpha^*\mathbb D_X K\simeq\mathbb D_{S_\alpha}(i_\alpha^!K)$。见 [Maxim–Schürmann，Corollary 2.11](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。在复维数为 $d$ 的层上，对偶化复形为 $\Lambda[2d]$，茎的有限维对偶把次数 $r$ 变成 $-r-2d$。于是 $r\le-d$ 恰好对应 $-r-2d\ge-d$，反向同理。这给出两半的交换。

**命题 31.16.** 若 $P\in\operatorname{Perv}(U)$，则

$$
\mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_U P).
$$

**证明.** Verdier 对偶交换 $j_!$ 与 $j_*$，并保持 perverse heart 到其反范畴。于是它把态射 ${}^pj_!P\to{}^pj_*P$ 对偶为

$$
{}^pj_!(\mathbb D_U P)\to{}^pj_*(\mathbb D_U P)
$$

的对应态射。反等价把 image 送为 image，因为在阿贝尔范畴中反等价交换 kernel 与 cokernel 并保持 image/coimage 同构。故得到所需等价。$\square$

**命题 31.17（闭支撑 heart）.** 在由 recollement 粘合的 t-结构下，$i_*:\operatorname{Perv}(Z)\to\operatorname{Perv}(X)$ 全忠实，且其本质像正是满足 $j^*K\simeq0$ 的 perverse sheaves。

**证明.** Recollement 给出 $j^*i_*\simeq0$，$i^*i_*\simeq\operatorname{id}$ 和 $i^!i_*\simeq\operatorname{id}$。若 $H\in\operatorname{Perv}(Z)$，则由粘合判别，

$$
j^*i_*H\simeq0,\qquad i^*i_*H\simeq H\in{}^pD^{\le0}(Z),\qquad i^!i_*H\simeq H\in{}^pD^{\ge0}(Z),
$$

故 $i_*H\in\operatorname{Perv}(X)$。全忠实性是 recollement 公理的一部分。

反过来，若 $K\in\operatorname{Perv}(X)$ 且 $j^*K\simeq0$，则 recollement 三角

$$
j_!j^*K\to K\to i_*i^*K
$$

给出 $K\simeq i_*i^*K$。应用 $i^!$ 得 $i^!K\simeq i^*K$。由 $K$ perverse 和粘合条件，$i^*K\in{}^pD^{\le0}(Z)$ 且 $i^!K\in{}^pD^{\ge0}(Z)$，于是 $i^*K\in\operatorname{Perv}(Z)$。故 $K$ 位于 $i_*$ 的本质像中。$\square$

## 31.6 Nearby cycles 与 vanishing cycles 入口

**定义 31.18.** 设 $f:X\to\mathbb C$ 为复代数或复解析映射，$i:X_0=f^{-1}(0)\hookrightarrow X$，$j:X_\eta=X\setminus X_0\hookrightarrow X$。沿 $f|_{X_\eta}$ 拉回 $\mathbb C^\times$ 的普遍覆盖，记所得覆盖为 $p:\widetilde X_\eta\to X_\eta$。邻近循环（nearby cycles）取 $R\psi_f(K)=i^*R(j\circ p)_*p^*K$。消失循环（vanishing cycles）取专化映射 $i^*K\to R\psi_f(j^*K)$ 的余纤维。两者的方差如下。

$$
R\psi_f:D^b_c(X_\eta,\Lambda)\to D^b_c(X_0,\Lambda),
\qquad
R\phi_f:D^b_c(X,\Lambda)\to D^b_c(X_0,\Lambda).
$$

这里代数情形使用代数可构造复形。在解析情形，式中 $D^b_c(X_\eta,\Lambda)$ 限于能延拓成 $X$ 上有界可构造复形的输入。

**外部输入定理 31.19.** 在上述复代数或复解析可构造语境中，存在标准 distinguished triangle

$$
i^*K\longrightarrow R\psi_f(j^*K)\longrightarrow R\phi_f(K)\longrightarrow i^*K[1].
$$

这些函子产生有界可构造复形，目标层化可按 $f$ 加细。中间反常度下，$R\psi_f[-1]$ 与 $R\phi_f[-1]$ 对相应的 perverse t-结构 t-exact。普遍覆盖的甲板变换给出 monodromy。见 [Maxim–Schürmann，§4.1 与 Theorem 4.22](https://people.math.wisc.edu/~lmaxim/handbook.pdf)。

**注 31.20.** 当 $f$ 是复圆盘的坐标且 $K=\Lambda_X[1]$ 时，小穿孔圆盘在指数普遍覆盖下的原像是一个左半平面。它可缩，故 $R\psi_f(j^*K)\simeq\Lambda[1]$，专化映射由常值截面的限制给出，是等价。此时 $R\phi_f(K)\simeq0$，而 $R\psi_f(j^*K)[-1]\simeq\Lambda$，正好落在一点上的反常 heart。

## 31.7 分层几何中的 heart

穿孔球的计算把两种问题分开了。层化和有限性保证导出延拓仍然可构造，原点上的次数决定它是否在反常 heart 中。中间延拓由后一个条件及闭补上没有子商来判别。

## 练习

[查看本章题解](SOLUTIONS.md#第三十一章)

<div data-mb-exercise="ct-31-1">

**练习 31.1.** 定义可构造导出范畴 $D^b_c(X,\Lambda)$。

</div>

<div data-mb-exercise="ct-31-2">

**练习 31.2.** 证明有限层化下 stratum restrictions 联合保守。

</div>

<div data-mb-exercise="ct-31-3">

**练习 31.3.** 写出标准 t-结构。

</div>

<div data-mb-exercise="ct-31-4">

**练习 31.4.** 写出 middle perverse t-structure 的支撑和余支撑条件。

</div>

<div data-mb-exercise="ct-31-5">

**练习 31.5.** 证明一点空间上的 perverse sheaves 是有限维模。

</div>

<div data-mb-exercise="ct-31-6">

**练习 31.6.** 定义 recollement 下 t-结构的粘合。

</div>

<div data-mb-exercise="ct-31-7">

**练习 31.7.** 用粘合条件刻画 $K\in\operatorname{Perv}(X)$。

</div>

<div data-mb-exercise="ct-31-8">

**练习 31.8.** 定义中间延拓 $j_{!*}$。在本章的穿孔球中，取 $d\ge 2$，计算 $i^*Rj_*\Lambda_U[d]$ 的上同调，并判断 $Rj_*\Lambda_U[d]$ 是否在反常 heart 中。

</div>

<div data-mb-exercise="ct-31-9">

**练习 31.9.** 证明中间延拓无非零闭支撑 subobject 或 quotient 的唯一性推出 simple 对象保持 simple。

</div>

<div data-mb-exercise="ct-31-10">

**练习 31.10.** 陈述 Verdier 对偶对 perverse t-结构的作用。

</div>

<div data-mb-exercise="ct-31-11">

**练习 31.11.** 证明 $\mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_UP)$。

</div>

<div data-mb-exercise="ct-31-12">

**练习 31.12.** 说明 nearby cycles 与 vanishing cycles 在 perverse sheaf 理论中的作用。

</div>

<div data-mb-exercise="ct-31-13">

**练习 31.13.** 在 recollement 粘合的 t-结构下，证明支撑在闭补 $Z$ 上的 perverse sheaves 等价于 $\operatorname{Perv}(Z)$。

</div>
