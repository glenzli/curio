# 第二十七章：dg 范畴、稳定增强与导出 Morita 理论

第二十六章用 $\mathbb Z/m$ 生成反演 $m$ 时消失的对象，并用紧对象描述商。这里以 dg 模为例，看看怎样从小范畴得到这些紧对象，以及何时只比较紧对象就足以比较整个导出模范畴。固定交换环 $k$，链复形采用上同调次数，微分升一次。可先从单对象的 dg 范畴和它的可表模入手，再看多个对象时如何用一族可表模生成。

## 27.1 链复形富化与 dg 范畴

**定义 27.1.** 设 $\operatorname{Ch}(k)$ 为 $k$-模链复形的闭对称幺半范畴，张量积为复形张量积，内 Hom 记作 $\underline{\operatorname{Hom}}_k(-,-)$。一个 small dg category $\mathcal A$ 是一个 $\operatorname{Ch}(k)$-富范畴：它由对象集 $\operatorname{Ob}\mathcal A$、Hom 复形

$$
\mathcal A(x,y)\in\operatorname{Ch}(k)
$$

和复形态射

$$
\mathcal A(y,z)\otimes\mathcal A(x,y)\to\mathcal A(x,z),\qquad k\to\mathcal A(x,x)
$$

组成，满足富范畴的结合律和单位律。

**定义 27.2.** dg 函子 $F:\mathcal A\to\mathcal B$ 是 $\operatorname{Ch}(k)$-富函子，即对象函数 $x\mapsto Fx$ 和复形态射

$$
\mathcal A(x,y)\to\mathcal B(Fx,Fy)
$$

相容于复合和单位。

**定义 27.3.** dg category $\mathcal A$ 的同伦范畴 $H^0(\mathcal A)$ 具有同一对象，并定义

$$
H^0(\mathcal A)(x,y)=H^0(\mathcal A(x,y)).
$$

复合由 Hom 复形复合诱导。

**命题 27.4.** $H^0(\mathcal A)$ 是普通范畴，且 dg 函子 $F:\mathcal A\to\mathcal B$ 诱导普通函子 $H^0(F):H^0(\mathcal A)\to H^0(\mathcal B)$。

**证明.** Hom 复形复合是链映射，故把 cycle 送到 cycle，把 boundary 送到 boundary，因此诱导同调群上的复合

$$
H^0\mathcal A(y,z)\otimes H^0\mathcal A(x,y)\to H^0\mathcal A(x,z).
$$

富结合律和单位律在链复形层面成立，取 $H^0$ 后仍成立。dg 函子给出的 Hom 复形链映射与复合、单位相容，取 $H^0$ 得到普通函子。$\square$

**定义 27.5.** dg 函子 $F:\mathcal A\to\mathcal B$ 称为 quasi-equivalence，若：

1. 对任意 $x,y\in\mathcal A$，链映射
   $$
   \mathcal A(x,y)\to\mathcal B(Fx,Fy)
   $$
   是 quasi-isomorphism；
2. $H^0(F)$ 本质满。

**命题 27.6.** 若 $F$ 是 quasi-equivalence，则 $H^0(F)$ 是范畴等价。

**证明.** 第一条件给出每个 Hom 集映射

$$
H^0\mathcal A(x,y)\to H^0\mathcal B(Fx,Fy)
$$

为同构，所以 $H^0(F)$ 完全忠实。第二条件正是本质满。完全忠实且本质满的函子是范畴等价。$\square$

**命题 27.34.** 若 dg category $\mathcal A$ 的 Hom 复形全都集中在 $0$ 次，则 $H^0(\mathcal A)$ 恢复原来的 $k$-线性范畴。

**证明.** 每个 Hom 复形的零次上同调等于它的零次项，$H^0$ 中的复合就是原来的 $k$-双线性复合。$\square$

## 27.2 dg 模与导出范畴

**定义 27.7.** $\mathcal A$ 上的右 dg 模是 dg 函子

$$
M:\mathcal A^{op}\to\operatorname{Ch}(k).
$$

所有右 dg 模组成 dg 范畴 $\operatorname{Mod}_{\mathcal A}$，其中 Hom 复形由富自然变换的 end 给出：

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(M,N)
=\int_{a\in\mathcal A}\underline{\operatorname{Hom}}_k(M(a),N(a)).
$$

**定义 27.8.** dg Yoneda 嵌入为

$$
h:\mathcal A\to\operatorname{Mod}_{\mathcal A},\qquad a\mapsto h_a=\mathcal A(-,a).
$$

**命题 27.9（dg Yoneda）.** 对任意 $a\in\mathcal A$ 和右 dg 模 $M$，有自然复形同构

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,M)\cong M(a).
$$

**证明.** 对任意测试复形 $K$，从 $K$ 到左侧 end 的复形态射，对应于一族与右模作用相容的态射 $K\otimes\mathcal A(x,a)\to M(x)$。在 $x=a$ 处预合成单位 $K\cong K\otimes k\to K\otimes\mathcal A(a,a)$，得到 $K\to M(a)$。反过来，以 $K\otimes\mathcal A(x,a)\to M(a)\otimes\mathcal A(x,a)\to M(x)$ 逐对象构造相容族。两个操作由模的单位律和结合律互逆。对所有 $K$ 自然，故在 $\operatorname{Ch}(k)$ 中由 Yoneda 得到该同构。$\square$

**命题 27.32.** dg Yoneda 嵌入

$$
h:\mathcal A\to\operatorname{Mod}_{\mathcal A}
$$

在 Hom 复形上全忠实，即存在自然复形同构

$$
\mathcal A(a,b)\cong
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b).
$$

**证明.** 在命题 27.9 中取 $M=h_b$，得到

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b)
\simeq h_b(a)=\mathcal A(a,b).
$$

该同构由模作用和单位给出，对 $a,b$ 自然，并与复合相容。$\square$

**例子 27.33（单对象 dg 范畴）.** 单对象 dg category 等价于 dg algebra。唯一对象 $*$ 的 Hom 复形

$$
A=\mathcal A(*,*)
$$

带有由复合给出的乘法 $A\otimes A\to A$ 和单位 $k\to A$。反过来，任意 dg algebra $A$ 给出一个单对象 dg category。右 dg 模正是右 dg $A$-模。

**外部输入定理 27.10.** $\operatorname{Mod}_{\mathcal A}$ 的底层普通范畴上存在投射模型结构。其弱等价为逐点拟同构，纤维化为逐点逐次数满射。局部化得到稳定可表现 $\infty$-范畴

$$
D(\mathcal A).
$$

称为 $\mathcal A$ 的导出模 $\infty$-范畴。

## 27.3 完美模与紧对象

**定义 27.11.** perfect $\mathcal A$-modules 组成 $D(\mathcal A)$ 的最小稳定、幂等完备全子范畴

$$
\operatorname{Perf}(\mathcal A)\subseteq D(\mathcal A)
$$

它包含所有可表模 $h_a$。

**命题 27.12.** 每个可表模 $h_a$ 在 $D(\mathcal A)$ 中 compact。

**证明.** 取值函子 $M\mapsto M(a)$ 的左伴随把 $K\in\operatorname{Ch}(k)$ 送到 $K\otimes h_a$。投射模型结构的纤维化与弱等价逐点判别，因此取值是右 Quillen 函子，且左导出函子把 $k$ 送到 $h_a$。导出伴随给出

$$
\operatorname{Map}_{D(\mathcal A)}(h_a,M)
\simeq \operatorname{Map}_{D(k)}(k,M(a)).
$$

导出取值函子作为右伴随保持有限极限，因此正合。它也保持小余积，因为在投射模型结构中取 cofibrant replacement 后再逐点取直和，而直和保持复形的拟同构。由稳定范畴的余极限判据，它保持小余极限。又 $k$ 在 $D(k)$ 中紧（例子 26.3），故右侧保持滤过余极限，$h_a$ 紧。$\square$ [Keller, On differential graded categories, §3.2–3.4](https://arxiv.org/abs/math/0601185)

**外部输入定理 27.13.** 若 $\mathcal A$ small，则 $D(\mathcal A)$ 由可表模 $\{h_a\}_{a\in\mathcal A}$ compactly generated，并且

$$
D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A).
$$

生成性可直接用导出取值检验。若对所有 $a$ 及所有整数 $n$，从 $\Sigma^n h_a$ 到 $M$ 的态射群都为零，则命题 27.12 的映射空间公式给出 $H^{-n}(M(a))=0$，故 $M$ 逐点无环，从而为零。紧对象等于这些生成元的有限稳定闭包再取 retract，见命题 27.27。[Keller, On differential graded categories, §3.4](https://arxiv.org/abs/math/0601185)

**例子 27.18.** 普通 $k$-代数 $R$ 视为单对象 dg 范畴时，$D(R)$ 是通常的右 $R$-模导出 $\infty$-范畴。当 $R$ 是交换环时，$\operatorname{Perf}(R)$ 由可用有限生成投射模的有界复形表示的对象组成。第二十章的 $\mathbb Z/m$ 有一个长度为 $1$ 的有限自由分解，因此是完美对象。[Stacks Project，完美复形](https://stacks.math.columbia.edu/tag/0656)

有限生成模也可能没有任何有限投射分解。令 $k$ 为域，取 $R=k[\epsilon]/(\epsilon^2)$，把循环模 $k=R/(\epsilon)$ 放在度数 $0$。乘以 $\epsilon$ 的核和像都是理想 $(\epsilon)$，所以有自由分解

$$
\cdots\xrightarrow{\epsilon}R\xrightarrow{\epsilon}R
\xrightarrow{\epsilon}R\longrightarrow k\longrightarrow0.
$$

施以 $\operatorname{Hom}_R(-,k)$ 后，各项都是 $k$，微分全为零，于是 $\operatorname{Ext}_R^n(k,k)\cong k$ 对每个 $n\ge0$ 成立。若 $k$ 来自有限生成投射模的有界复形，则用它计算 $\operatorname{RHom}_R(k,k)$ 也得到一个有界复形，和上式矛盾。因此这个由一个元素生成的模在 $D(R)$ 中既不完美，也不紧。

## 27.4 Pretriangulated dg 范畴与稳定增强

**定义 27.14.** dg category $\mathcal A$ 称为 pretriangulated，若在 $D(\mathcal A)$ 中，可表模的本质像包含零对象，并对悬挂、逆悬挂和余纤维封闭。等价地，$H^0(\mathcal A)$ 经 Yoneda 成为 $hD(\mathcal A)$ 的全三角子范畴。再要求可表模的本质像对 retract 封闭，才得到 $\operatorname{Perf}(\mathcal A)$。

**外部输入定理 27.15.** 若 $\mathcal A$ pretriangulated，则 dg nerve $N_{\operatorname{dg}}(\mathcal A)$ 是稳定 $\infty$-范畴，且

$$
hN_{\operatorname{dg}}(\mathcal A)\simeq H^0(\mathcal A)
$$

作为三角范畴。若可表模的本质像还对 retract 封闭，则该稳定 $\infty$-范畴幂等完备。这里用 dg Yoneda 将 $N_{\operatorname{dg}}(\mathcal A)$ 识别为 $D(\mathcal A)$ 中由可表模组成的全子范畴，稳定性由定义 27.14 给出。[Lurie, HA, 注 1.3.1.11 与命题 1.3.1.17](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=83)

**定义 27.16.** 设 $T$ 为三角范畴。一个 dg enhancement 是 pretriangulated dg category $\mathcal A$ 连同三角等价

$$
H^0(\mathcal A)\simeq T.
$$

设 $C$ 为稳定 $\infty$-范畴。一个 dg enhancement 是 dg category $\mathcal A$ 连同稳定 $\infty$-范畴等价

$$
N_{\operatorname{dg}}(\mathcal A)\simeq C.
$$

**命题 27.17.** pretriangulated dg 范畴的增强指定链级复合和它在 dg nerve 中诱导的高阶相干。其三角范畴已经可以读取 Hom 复形的各次上同调群。

**证明.** Yoneda 将 $\mathcal A(x,y)$ 识别为两个可表模间的导出 Hom 复形。由定义 27.14，模 $h_y[n]$ 有可表代表，故

$$
H^n\mathcal A(x,y)\cong H^0(\mathcal A)(x,\Sigma^n y).
$$

取 $H^0$ 后，复合由复形中闭的零次态射的同调类给出。dg nerve 则使用 Hom 复形的元素及其微分和复合来描述高阶单形。因而后者还给出了这些态射群背后的高阶复合数据。$\square$ [Lurie, HA, 构造 1.3.1.6 与注 1.3.1.11](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=81)

## 27.5 紧生成稳定范畴的代数模型

**定义 27.25.** 稳定 presentable $\infty$-范畴 $C$ 称为 $k$-linear，若它是 $D(k)$-模对象，且其张量作用

$$
D(k)\otimes C\to C
$$

分别保持小余极限。

**外部输入定理 27.26.** 若 $\mathcal A$ 是小 $k$-线性 dg 范畴，则 $D(\mathcal A)$ 是紧生成的 $k$-线性稳定 presentable $\infty$-范畴，其紧对象为 $\operatorname{Perf}(\mathcal A)$。反过来，若紧生成的 $k$-线性稳定 presentable $\infty$-范畴 $C$ 的紧对象子范畴 $C^\omega$ 具有一个 $k$-线性 dg enhancement $\mathcal A$，则

$$
C\simeq D(\mathcal A).
$$

反向结论中的增强须与 $C^\omega$ 上的 $\operatorname{Perf}(k)$ 作用相容。这个作用来自 $D(k)$ 的作用，因为完美 $k$-模由单位 $k$ 经有限稳定运算和 retract 生成，作用在紧对象上仍给出紧对象。增强给出 $\operatorname{Perf}(\mathcal A)\simeq C^\omega$，取 Ind 完备化即得所述等价。

**命题 27.27.** 若 $C$ 是紧生成的稳定可表现 $\infty$-范畴，则 $C^\omega$ 是本质小的稳定幂等完备子范畴，且 $C\simeq\operatorname{Ind}(C^\omega)$。任何一族紧生成元在 $C$ 内的最小厚子范畴等于 $C^\omega$。

**证明.** 取一小族紧生成元，记其生成的厚子范畴为 $A$。有限运算和 retract 给出本质小的子范畴，且保持紧性，故 $A\subseteq C^\omega$。包含函子延拓为保持小余极限的正合函子

$$
\operatorname{Ind}(A)\longrightarrow C.
$$

两边从 $\operatorname*{colim}_i A_i$ 到 $\operatorname*{colim}_j B_j$ 的映射空间都由 $\lim_i\operatorname*{colim}_j\operatorname{Map}(A_i,B_j)$ 计算，其中 $A_i,B_j\in A$，两个余极限都滤过。这用到了每个 $A_i$ 的紧性，给出全忠实性。该函子的本质像对余极限封闭，含所选生成元，故等于 $C$。任取 $C$ 中的紧对象 $X$，把它写成 $A$ 中对象的滤过余极限，$\operatorname{id}_X$ 经其中某一项分解，故 $X$ 是该项的 retract，属于 $A$。$\square$ [Lurie, HA, 命题 1.1.3.6 及 §1.4.4](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**注 27.28.** 例如定理 26.20 先计算 $D(\mathbb Z[1/m])$ 的紧对象。它们就是 $\operatorname{Perf}(\mathbb Z[1/m])$，取 Ind 完备化便恢复整个导出范畴。若一个正合函子在紧对象上给出等价，且它保持小余极限，则命题 27.27 将该等价延拓到相应的紧生成范畴。

## 27.6 Morita 等价

**定义 27.19.** dg 函子 $F:\mathcal A\to\mathcal B$ 诱导限制函子

$$
F^*:D(\mathcal B)\to D(\mathcal A).
$$

若 $F^*$ 是稳定 $\infty$-范畴等价，则称 $F$ 为 Morita equivalence。

也可检验左伴随 $F_!$ 在完美模上是否诱导等价。延伸标量把 $h_a$ 送到 $h_{Fa}$，由正合性和对 retract 的相容性把完美模送到完美模。于是命题 27.27 将完美模上的等价延拓到整个导出模范畴。

**命题 27.20.** Quasi-equivalence 是 Morita equivalence。

**证明.** 限制 $F^*$ 有左伴随 $F_!$，即导出的延伸标量。通过命题 27.12 的映射空间公式，$F_!h_a\simeq h_{Fa}$。因 $F$ 在 Hom 复形上给出拟同构，单位 $h_a\to F^*h_{Fa}$ 逐点是拟同构。$F_!$ 与 $F^*$ 都是正合的，且都保持小余积，后者因为限制逐点计算。因此单位为等价的对象组成包含全部 $h_a$ 的局部化子范畴，由外部输入定理 27.13 它就是 $D(\mathcal A)$。

另一方面，$H^0(F)$ 本质满。若 $F^*M\simeq0$，则 $M(Fa)\simeq0$ 对每个 $a$ 成立，也就对 $\mathcal B$ 中所有对象成立，因为模函子把 $H^0(\mathcal B)$ 中的同构送到 $D(k)$ 的等价。于是 $F^*$ 反映零对象，并由命题 26.4 保守。三角恒等式说明余单位经 $F^*$ 后是等价，所以余单位本身是等价。故 $F^*$ 为所需等价。$\square$

**例子 27.21.** 设 $k$ 为域。令 $\mathcal B$ 是向量空间范畴中由 $k,k^2$ 张成的全子范畴，视为 Hom 复形集中在零次的 dg 范畴。令 $\mathcal A\subset\mathcal B$ 只含对象 $k$。延伸及限制标量的单位在 $h_k$ 上为等价，因为包含在 Hom 上全忠实，故按命题 27.20 的单位论证在整个 $D(\mathcal A)$ 上为等价。又 $h_{k^2}\cong h_k\oplus h_k$，所以限制仍反映零对象，并因正合而保守。相同的余单位论证给出 Morita 等价。$k^2$ 在 $H^0(\mathcal B)$ 中与 $k$ 不同构，故该包含并非拟等价。

## 27.7 双模与导出 Morita 理论

**定义 27.22.** 一个 $\mathcal A$-$\mathcal B$ dg bimodule 是 dg 函子

$$
M:\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k).
$$

若 $N$ 是 $\mathcal B$-$\mathcal C$ dg bimodule，则其导出复合为

$$
M\otimes^{\mathbb L}_{\mathcal B}N.
$$

可用 cofibrant replacement 或由适当替换计算的双边 bar 构造：

$$
\operatorname{Bar}_\bullet(M,\mathcal B,N).
$$

这里定义双模时写的是模型中的普通富张量。若要按拟同构类计算，在一般交换基环 $k$ 上，须为基环上的张量选取同伦平坦模型；例如先用态射复形在 $k$ 上同伦平坦的替换。这是在定理 27.24 和第三十章中写导出包络范畴 $\mathcal B^{op}\otimes_k^{\mathbb L}\mathcal A$ 的原因。

**命题 27.23.** 恒等 $\mathcal A$-$\mathcal A$ bimodule 是 Hom bimodule

$$
\mathcal A(-,-):\mathcal A^{op}\otimes\mathcal A\to\operatorname{Ch}(k).
$$

它对导出张量复合满足单位律。

**证明.** 固定 $a$ 后，恒等双模在该变量上的取值是左模 $\mathcal A(a,-)$。和右模 $M$ 取平衡张量积的富 co-Yoneda 同构为

$$
M\otimes_{\mathcal A}\mathcal A(a,-)
\cong \int^{x\in\mathcal A}M(x)\otimes\mathcal A(a,x)
\cong M(a).
$$

取值保持逐点拟同构，因此用投射替换计算导出张量积仍得到 $M(a)$。固定另一个变量并对左模应用对偶的 co-Yoneda，同样给出另一个单位律。$\square$

**外部输入定理 27.24（导出 Morita 定理）.** 设 $\mathcal A,\mathcal B$ 是小 dg 范畴。一个核

$$
P:\mathcal B^{op}\otimes_k^{\mathbb L}\mathcal A\longrightarrow\operatorname{Ch}(k)
$$

给出函子 $F_P:D(\mathcal A)\to D(\mathcal B)$，其在 $b\in\mathcal B$ 处的值为 $(F_P M)(b)=M\otimes_{\mathcal A}^{\mathbb L}P(b,-)$。由富 co-Yoneda，$F_P(h_a)\simeq P(-,a)$。这条公式让两种局部化的映射描述可以直接用生成元来读。

关于 Morita 等价局部化后，从 $\mathcal A$ 到 $\mathcal B$ 的映射空间由每个 $P(-,a)$ 都完美的核及其等价给出。关于拟等价局部化后，则要求每个 $P(-,a)$ 拟同构于一个可表模。两种条件在目标已经替换为其完美模的 dg 范畴时相合。复合由导出相对张量积实现。[Toën, The homotopy theory of dg-categories and derived Morita theory, 定理 4.2 与 §7](https://arxiv.org/abs/math/0408337) [Cisinski–Tabuada, Symmetric monoidal structure on non-commutative motives, §2](https://arxiv.org/abs/1001.0228)

## 27.8 Hochschild 型不变量与 Morita 不变性

**定义 27.29.** dg category $\mathcal A$ 的 Hochschild chains 可写为恒等 bimodule 的 trace：

$$
HH(\mathcal A)=\mathcal A\otimes^{\mathbb L}_{\mathcal A^{op}\otimes^{\mathbb L}_k\mathcal A}\mathcal A.
$$

两份 $\mathcal A$ 分别取对角双模及交换变量后得到的反向双模。若模型的 Hom 复形在 $k$ 上均为 $K$-平坦，可用循环 bar 构造计算：

$$
\bigoplus_{a_0,\dots,a_n}
\mathcal A(a_n,a_0)\otimes\mathcal A(a_{n-1},a_n)\otimes\cdots\otimes\mathcal A(a_0,a_1)
$$

组成的单纯链复形给出。

**外部输入定理 27.30.** Hochschild homology、cyclic homology、topological Hochschild homology 的适当 dg 或谱版本是 Morita invariant：若 $\mathcal A\to\mathcal B$ 是 Morita equivalence，则相应不变量等价。

**命题 27.31.** 对在 $k$ 上平坦的普通 $k$-代数 $A$，视为单对象 dg 范畴，定义 27.29 恢复通常的 Hochschild 链复形

$$
HH(A)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes A}A.
$$

**证明.** 平坦性使导出包络代数由 $A^{op}\otimes_k A$ 表示。其对角模就是带有左右乘法的 $A$。循环 bar 的 $n$ 层为 $A^{\otimes_k(n+1)}$，面映射由乘法（包括首尾的循环乘法）给出，故其实现是通常的 Hochschild 链复形。非平坦代数使用定义 27.29 中的导出包络代数。$\square$

## 练习

[查看本章题解](SOLUTIONS.md#第二十七章)

<div data-mb-exercise="ct-27-1">

**练习 27.1.** 写出 small dg category 的定义。

</div>

<div data-mb-exercise="ct-27-2">

**练习 27.2.** 证明 $H^0(\mathcal A)$ 的复合良定义。

</div>

<div data-mb-exercise="ct-27-3">

**练习 27.3.** 定义 dg 函子和 quasi-equivalence。

</div>

<div data-mb-exercise="ct-27-4">

**练习 27.4.** 证明 quasi-equivalence 诱导同伦范畴等价。

</div>

<div data-mb-exercise="ct-27-5">

**练习 27.5.** 定义右 dg 模和可表模 $h_a$。

</div>

<div data-mb-exercise="ct-27-6">

**练习 27.6.** 用富 Yoneda 证明 $\underline{\operatorname{Hom}}(h_a,M)\simeq M(a)$。

</div>

<div data-mb-exercise="ct-27-7">

**练习 27.7.** 说明为什么可表模在 $D(\mathcal A)$ 中 compact。

</div>

<div data-mb-exercise="ct-27-8">

**练习 27.8.** 定义 perfect module。

</div>

<div data-mb-exercise="ct-27-9">

**练习 27.9.** 定义 pretriangulated dg category。

</div>

<div data-mb-exercise="ct-27-10">

**练习 27.10.** 比较三角范畴的 dg enhancement 与稳定 $\infty$-范畴的 dg enhancement。

</div>

<div data-mb-exercise="ct-27-11">

**练习 27.11.** 定义 Morita equivalence。

</div>

<div data-mb-exercise="ct-27-12">

**练习 27.12.** 证明 quasi-equivalence 是 Morita equivalence。

</div>

<div data-mb-exercise="ct-27-13">

**练习 27.13.** 写出 $\mathcal A$-$\mathcal B$ dg bimodule 的定义。

</div>

<div data-mb-exercise="ct-27-14">

**练习 27.14.** 用富 co-Yoneda 解释恒等 bimodule 的单位律。

</div>

<div data-mb-exercise="ct-27-15">

**练习 27.15.** 说明 $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$ 的意义。

</div>

<div data-mb-exercise="ct-27-16">

**练习 27.16.** 对普通代数 $A$，写出 Hochschild chains 的导出张量公式。

</div>

<div data-mb-exercise="ct-27-17">

**练习 27.17.** 用 dg Yoneda 证明 $h:\mathcal A\to\operatorname{Mod}_{\mathcal A}$ 在 Hom 复形上全忠实。

</div>

<div data-mb-exercise="ct-27-18">

**练习 27.18.** 证明单对象 dg category 与 dg algebra 等价。

</div>

<div data-mb-exercise="ct-27-19">

**练习 27.19.** 若 Hom 复形集中在 $0$ 次，说明 dg 函子就是普通 $k$-线性函子。

</div>
