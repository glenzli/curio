# 第二十二章：高阶代数、$\infty$-operad 与幺半 $\infty$-范畴

给一个结合代数的右模和左模，怎样将两边的作用识别起来？在集合中可以取平衡商，在空间中还要保留这些识别之间的同伦。两侧 bar 构造给出了可比较的答案。为了写出其各层的乘法与单位，本章先建立多元运算的语言，再说明它怎样恢复普通代数，最后进入模与 Morita 等价。先修工具见 [第八章](08_monoidal_categories.md)与[第十九章](19_cartesian_fibrations_and_straightening.md)。

## 22.1 从 operad 到 $\infty$-operad

**定义 22.1.** 普通有色 operad 记录多输入一输出运算及其复合。颜色集替代单一对象，运算形如

$$
(x_1,\dots,x_n)\to y.
$$

**定义 22.2.** $\infty$-operad 由一个 $\infty$-范畴和函子

$$
\mathcal O^\otimes\to N(\mathbf{Fin}_*)
$$

给出，要求满足定义 22.A 的提升、映射空间与纤维三项条件。

**注 22.3.** 本书采用 Lurie 的 $\infty$-operad 口径。其他模型包括 dendroidal sets、simplicial operads 和 complete Segal operads。

## 22.2 $\mathbf{Fin}_*$ 中的 active 与 inert 态射

**定义 22.4.** 记 $\langle n\rangle=\{*,1,\dots,n\}$。态射 $f:\langle m\rangle\to\langle n\rangle$ 称为 inert，若对每个 $j\in\{1,\dots,n\}$，集合 $f^{-1}(j)$ 恰有一个元素。称 $f$ 为 active，若

$$
f^{-1}(*)=\{*\}.
$$

**命题 22.5.** $\mathbf{Fin}_*$ 中任意态射可分解为一个 inert 态射后接一个 active 态射。

**证明.** 设 $f:\langle m\rangle\to\langle n\rangle$。令

$$
T=\{i\in\{1,\dots,m\}\mid f(i)\ne *\}.
$$

取带基点集合 $\langle k\rangle$，其中非基点与 $T$ 一一对应。定义

$$
\rho:\langle m\rangle\to\langle k\rangle
$$

把 $T$ 中元素按该一一对应送到非基点，把 $*$ 和 $\{1,\dots,m\}\setminus T$ 送到 $*$。于是 $\rho$ 是 inert：$\langle k\rangle$ 的每个非基点有唯一原像。再定义

$$
\alpha:\langle k\rangle\to\langle n\rangle
$$

把对应于 $i\in T$ 的非基点送到 $f(i)$，把 $*$ 送到 $*$。由于 $i\in T$ 时 $f(i)\ne *$，故 $\alpha^{-1}(*)=\{*\}$，所以 $\alpha$ 是 active。逐点检查基点与非基点可得 $f=\alpha\rho$。$\square$

**注 22.6.** 在 $\infty$-operad 中，inert 态射控制投影到各输入槽，active 态射控制真正的多输入运算。Segal 条件正是说总纤维由这些输入槽恢复。

例如，把四个输入中的第 1、3 个送到输出 1，第 4 个送到输出 2，第 2 个丢掉。inert 部分依次保留 $1,3,4$ 并将它们重编号为 $1,2,3$。active 部分再把前两个槽送到输出 1，把第三个槽送到输出 2。对输入 $(X_1,X_2,X_3,X_4)$，两个输出的活动输入分别为 $(X_1,X_3)$ 与 $(X_4)$。

## 22.3 Segal 条件与多重映射空间

对 $1\le i\le n$，定义 inert 态射

$$
\rho_i:\langle n\rangle\to\langle1\rangle
$$

为 $\rho_i(i)=1$，并把所有其他非基点和基点送到 $*$。

**定义 22.A.** 设

$$
p:\mathcal O^\otimes\to N(\mathbf{Fin}_*)
$$

是内纤维化。它给出 $\infty$-operad 的条件如下。

1. 对每个 inert 态射 $f:\langle m\rangle\to\langle n\rangle$ 和位于 $\langle m\rangle$ 上的对象 $X$，存在从 $X$ 出发并覆盖 $f$ 的 $p$-coCartesian 边。把这样的边称为 $\mathcal O^\otimes$ 中的 inert 边。
2. 给定任意态射 $f:\langle m\rangle\to\langle n\rangle$ 以及分别位于 $\langle m\rangle,\langle n\rangle$ 上的对象 $X,Y$，记 $\operatorname{Map}^{f}(X,Y)$ 为从 $X$ 到 $Y$ 的映射空间在 $f$ 上的纤维。选取覆盖 $\rho_i$ 的 inert 边 $Y\to Y_i$。后复合诱导的映射
   $$
   \operatorname{Map}^{f}(X,Y)\longrightarrow
   \prod_{i=1}^n\operatorname{Map}^{\rho_i f}(X,Y_i)
   $$
   是等价。
3. 对每个 $n\ge0$，inert 边诱导的函子
   $$
   \mathcal O^\otimes_{\langle n\rangle}
   \longrightarrow
   \prod_{i=1}^n\mathcal O^\otimes_{\langle1\rangle}
   $$
   是等价。第二项已给出该函子的全忠实性，因此这一项也可只要求本质满。

后两项给出 Segal 条件。位于 $\langle n\rangle$ 上的对象由 $n$ 个颜色的列表 $(X_1,\dots,X_n)$ 给出，$n=0$ 时为空列表，相应纤维等价于终 $\infty$-范畴。[Lurie, HA, 定义 2.1.1.10](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**定义 22.B.** 设 $X_1,\dots,X_n,Y\in\mathcal O^\otimes_{\langle1\rangle}$。取一个位于 $\langle n\rangle$ 上并投影到 $X_1,\dots,X_n$ 的对象 $X$。令

$$
\mu:\langle n\rangle\to\langle1\rangle
$$

为把所有非基点送到 $1$ 的 active 态射。从 $(X_1,\dots,X_n)$ 到 $Y$ 的多重映射空间由覆盖 $\mu$ 的态射组成，即

$$
\operatorname{Mul}_{\mathcal O}(X_1,\dots,X_n;Y)
=\operatorname{fib}_{\mu}\Bigl(
\operatorname{Map}_{\mathcal O^\otimes}(X,Y)
\to
\operatorname{Map}_{N(\mathbf{Fin}_*)}(\langle n\rangle,\langle1\rangle)
\Bigr).
$$

由 Segal 条件，$X$ 连同它的各项与 $X_1,\dots,X_n$ 的识别有可缩的选择空间，所以该定义只依赖所给颜色。

**例子 22.C.** 当 $n=1$ 时，$\operatorname{Mul}_{\mathcal O}(X;Y)$ 是一元运算的空间。当 $n=0$ 时，$\operatorname{Mul}_{\mathcal O}(;Y)$ 是常元运算的空间。若 $\mathcal O^\otimes=C^\otimes$ 来自对称幺半 $\infty$-范畴，取覆盖 $\mu$ 的 coCartesian 边，其终点是张量积。从 $X$ 到 $Y$ 的每个覆盖 $\mu$ 的运算经这条边分解，分解后的边在 $\langle1\rangle$ 的纤维 $C$ 内。由定义 19.1 的对偶泛性质，

$$
\operatorname{Mul}_{C}(X_1,\dots,X_n;Y)
\simeq \operatorname{Map}_{C}(X_1\otimes\cdots\otimes X_n,Y).
$$

空张量取幺半单位。

## 22.4 幺半与对称幺半 $\infty$-范畴

**定义 22.7.** 对称幺半 $\infty$-范畴是一个 $\infty$-operad

$$
C^\otimes\to N(\mathbf{Fin}_*)
$$

且这个函子是 coCartesian fibration，即从每个源对象出发，覆盖任意底边的 coCartesian 提升都存在。底层 $\infty$-范畴为 $C=C^\otimes_{\langle1\rangle}$。由定义 22.A，纤维 $C^\otimes_{\langle n\rangle}\simeq C^n$。沿合并态射 $\langle n\rangle\to\langle1\rangle$ 的 coCartesian 传输给出 $n$ 元张量积，其中 $n=0$ 给出张量单位。

无需对称性的幺半 $\infty$-范畴可用 coCartesian fibration $C^\otimes\to N(\Delta^{op})$ 表示。相继顶点对的包含 $[1]\to[n]$ 在取反后给出 $n$ 个投影，要求诱导等价 $C^\otimes_{[n]}\simeq (C^\otimes_{[1]})^n$。这里连续区间的顺序保留了输入的次序。[Lurie, HA, 定义 2.0.0.7 与 §4.1.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**例子 22.8.** spaces、谱、链复形的导出 $\infty$-范畴、以及 presentable $\infty$-categories 在适当张量积下都有幺半 $\infty$-范畴结构。

## 22.5 代数对象与普通情形

**定义 22.9.** 设 $\mathcal O^\otimes$ 为 $\infty$-operad，$C^\otimes$ 为对称幺半 $\infty$-范畴。$C$ 中的 $\mathcal O$-代数是位于 $N(\mathbf{Fin}_*)$ 上且保持 inert 边的函子

$$
\mathcal O^\otimes\to C^\otimes.
$$

所有这样的函子在底上函子 $\infty$-范畴中张成全子范畴

$$
\operatorname{Alg}_{\mathcal O}(C).
$$

**例子 22.10.** 当 $\mathcal O=E_1$ 时，$\operatorname{Alg}_{E_1}(C)$ 是结合代数对象的 $\infty$-范畴。在非对称的幺半情形，也可用 $C^\otimes\to N(\Delta^{op})$ 上保持 inert 边的截面定义结合代数。取 $\mathcal O=E_\infty$ 并使用对称幺半结构，得到交换代数对象的 $\infty$-范畴。

**命题 22.Y.** 设 $\mathcal C$ 是普通幺半范畴，并把它视为带离散映射空间的幺半 $\infty$-范畴 $N(\mathcal C)^\otimes$。则 $N(\mathcal C)^\otimes$ 中的 $E_1$-代数对象正是 $\mathcal C$ 中的普通代数对象。

**证明.** $E_1$-代数给出对象 $A$、乘法

$$
\mu:A\otimes A\to A
$$

和单位

$$
\eta:\mathbb 1\to A,
$$

并由 $E_1$-operad 的相干单纯形给出结合与单位的同伦。$N(\mathcal C)^\otimes$ 的映射空间离散，故这些同伦给出普通的结合律和单位律。反过来，对一个有序的输入块，取迭代乘法，空块取单位；有几个输出就依次对各输入块作这一构造。将输入分块后先在块内相乘再相乘，其结果由结合律与直接迭代相同，单位律处理空块。这样得到一个与复合和 inert 投影相容的结合代数结构。$\square$

**命题 22.Z.** 在定义 22.9 的对称幺半语境中，强对称幺半 $\infty$-函子把 $\mathcal O$-代数送到 $\mathcal O$-代数。

**证明.** 设 $F:C^\otimes\to D^\otimes$ 是 $N(\mathbf{Fin}_*)$ 上保持 coCartesian 边的函子。若

$$
A:\mathcal O^\otimes\to C^\otimes
$$

是 $\mathcal O$-代数，则复合

$$
\mathcal O^\otimes\xrightarrow{A}C^\otimes\xrightarrow{F}D^\otimes
$$

仍保持 inert 边，因而定义 $D$ 中的 $\mathcal O$-代数。这一步只用到保持 inert 边，所以同样适用于 lax 对称幺半函子。$\square$

**例子 22.AA.** 对强对称幺半函子 $\Sigma^\infty_+:\mathcal S\to\mathbf{Sp}$，$E_\infty$-space 被送到 $E_\infty$-ring spectrum。这是“代数结构可沿幺半函子传递”的高阶版本；具体构造依赖该函子的对称幺半性。

## 22.6 $E_n$-代数

**定义 22.11.** $E_n$-operad 由 $\mathbb R^n$ 中小圆盘配置的同伦类型给出。$E_1$ 控制结合代数，$E_\infty$ 控制同伦交换代数，有限 $n$ 控制介于二者之间的高阶交换性。

**外部输入定理 22.12（Dunn additivity）.** 对 $m,n\ge0$，小圆盘 operad 的 Boardman--Vogt 张量满足

$$
E_m\otimes E_n\simeq E_{m+n}.
$$

若 $C$ 是 presentable 对称幺半 $\infty$-范畴且张量积分别保持小余极限，则进一步有自然等价

$$
\operatorname{Alg}_{E_m}\bigl(\operatorname{Alg}_{E_n}(C)\bigr)
\simeq
\operatorname{Alg}_{E_{m+n}}(C).
$$

这里外层的代数结构使用 $\operatorname{Alg}_{E_n}(C)$ 的诱导对称幺半结构。 [Lurie, HA, Theorem 5.1.2.2](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 22.7 自由代数、模与相对张量积

**外部输入定理 22.13.** 设 $\mathcal O^\otimes$ 为小 $\infty$-operad，$C$ 为可表现的对称幺半 $\infty$-范畴，且张量积在每个变量中保持小余极限。则 $\operatorname{Alg}_{\mathcal O}(C)$ 可表现。选取颜色的等价类代表组成的集合 $S$，在这些颜色处取值的遗忘函子 $\operatorname{Alg}_{\mathcal O}(C)\to\prod_{s\in S} C$ 保持小极限和小筛状（sifted）余极限，因而可达，并由伴随函子定理有自由代数左伴随。单色情形的目标为 $C$。[Lurie, HA, §3.1.3 与 §3.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**定义 22.14.** 对 $E_1$-代数 $A$，$\operatorname{LMod}_A(C)$ 是从左模 operad 的代数限制到代数颜色的函子在 $A$ 处的纤维。这个双颜色 operad 记录有序的操作。代数乘法的输入全为代数颜色，左模作用的输入是在一串代数颜色之后接一个模颜色。空代数串给出代数单位；只含模颜色的串给出模恒等操作。定义 22.D 解开这一数据。[Lurie, HA, §4.2.1](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**定义 22.D.** 设 $C^\otimes$ 为幺半 $\infty$-范畴，$A\in\operatorname{Alg}_{E_1}(C)$。左 $A$-模是对象 $M\in C$ 连同作用

$$
A\otimes M\to M
$$

以及由 $E_1$-代数结构要求的全部同伦相干结合律和单位律。所有左模组成 $\infty$-范畴

$$
\operatorname{LMod}_A(C).
$$

右模 $\operatorname{RMod}_A(C)$ 对偶定义。若 $A,B$ 是 $E_1$-代数，则 $(A,B)$-双模是同时带左 $A$-作用和右 $B$-作用且二者相干交换的对象，记为

$$
{}_{A}\operatorname{BMod}_{B}(C).
$$

**定义 22.E.** 若 $M\in\operatorname{RMod}_A(C)$ 且 $N\in\operatorname{LMod}_A(C)$，其 bar 构造是单纯对象

$$
\operatorname{Bar}_\bullet(M,A,N)
$$

其中

$$
\operatorname{Bar}_n(M,A,N)=M\otimes A^{\otimes n}\otimes N.
$$

面映射由 $M$ 的右作用、$N$ 的左作用和 $A$ 的乘法给出；退化映射由 $A$ 的单位给出。若几何实现存在，定义相对张量积

$$
M\otimes_A N=\left|\operatorname{Bar}_\bullet(M,A,N)\right|.
$$

**外部输入定理 22.F.** 若 $C$ 是 presentable 幺半 $\infty$-范畴且张量积分别保持小余极限，则上述 bar 构造的几何实现存在，并给出相对张量积 $M\otimes_A N$。对每个测试对象 $P\in C$，把从 $M\otimes_A N$ 到 $P$ 的映射写成

$$
\operatorname{Map}_C(M\otimes_A N,P)
\simeq
\lim_{[n]\in\Delta}\operatorname{Map}_C(M\otimes A^{\otimes n}\otimes N,P).
$$

这里右侧的点是同伦相干的 $A$-平衡映射。第 $0$ 层给出 $M\otimes N\to P$，第 $1$ 层比较经两侧作用得到的复合，更高层记录与乘法、单位相容的同伦。[Lurie, HA, §4.4.2](https://www.math.ias.edu/~lurie/papers/HA.pdf)

**例子 22.G.** 若 $C=\mathbf{Sp}$ 且 $A=R$ 为环谱，则 $\operatorname{LMod}_R(\mathbf{Sp})$ 是左 $R$-模谱的稳定 $\infty$-范畴。若 $M$ 为右 $R$-模谱、$N$ 为左 $R$-模谱，则

$$
M\otimes_RN
$$

由双边 bar 构造给出，是导出张量积的谱级提升。

**例子 22.AB（同一个 bar 在集合和空间中）.** 取 $A=C_2=\{1,s\}$，两端都取带平凡作用的单点。$n$ 层是 $C_2^n$，首尾面删去对应端点，中间面将相邻元素相乘，退化插入 $1$。这恰是只有一个对象、自同构群为 $C_2$ 的群胚的 nerve。

在 $N(\mathbf{Set})$ 中取余极限，每个 $n$ 层元素都与其顶点的像等同，所得集合为单点。在空间 $\mathcal S$ 中，将同一组 $C_2^n$ 视为离散空间，再取几何实现，所得是分类空间 $BC_2$。它也只有一个连通分支，但基点的环路空间是离散的两点，对应 $1,s$。这正是前面同伦拉回算例中的两条相容路径。 [第十八章](18_limits_adjunctions_in_infinity_categories.md)

## 22.8 Morita 等价与中心

**定义 22.H.** 设 $C$ 为可表现幺半 $\infty$-范畴，张量在各变量中保持小余极限。Morita $(\infty,2)$-范畴 $\operatorname{Mor}_1(C)$ 的对象是 $E_1$-代数；从 $A$ 到 $B$ 的 $1$-态射是 $(A,B)$-双模，$2$-态射是双模态射，往上的数据取自双模 $\infty$-范畴。$1$-态射由相对张量积复合：

$$
{}_{B}N_{C}\circ {}_{A}M_{B}
=
{}_{A}(M\otimes_BN)_{C}.
$$

高阶结合律由 bar 构造和相对张量积的泛性质提供。关于完整构造及更高层的 Morita 范畴，见[第四十八章](48_higher_morita_traces_and_en_koszul_duality.md)。

**定义 22.N.** 在 Morita $\infty$-范畴中，$E_1$-代数 $A$ 与 $B$ 称为 Morita 等价，若存在双模

$$
{}_{A}M_{B},\qquad {}_{B}N_{A}
$$

以及等价

$$
M\otimes_BN\simeq A,\qquad
N\otimes_AM\simeq B
$$

分别作为 $(A,A)$-双模和 $(B,B)$-双模成立。等价地，$M$ 在 Morita $\infty$-范畴中是可逆 1-态射。

**定义 22.R.** 对 $E_1$-代数 $A$，其单位双模是 $A$ 本身，左、右 $A$-作用均由乘法

$$
A\otimes A\to A
$$

给出。它记为 ${}_AA_A$，是 Morita $\infty$-范畴中对象 $A$ 的恒等 1-态射。

**命题 22.S（单位律）.** 在外部输入定理 22.F 的幺半范畴中，若 ${}_AM_B$ 是 $(A,B)$-双模，则存在自然等价

$$
A\otimes_A M\simeq M,\qquad M\otimes_BB\simeq M
$$

作为 $(A,B)$-双模成立。

**证明.** 第一式由 bar 构造

$$
\operatorname{Bar}_n(A,A,M)=A\otimes A^{\otimes n}\otimes M
$$

的几何实现给出。增广先把 $n+1$ 个 $A$ 因子相乘，再作用到 $M$ 上。忘掉左模作用后，在最左端插入 $A$ 的单位得到额外的退化映射。乘法的单位律给出 $d_0s_{-1}=\operatorname{id}$，自然性与结合律给出其余退化关系，所以几何实现的增广为等价。张量积在各变量保持几何实现，故双模的几何实现由底对象计算，忘却函子也反映等价。第二式同理，改在最右端插入 $B$ 的单位。$\square$

**命题 22.T.** 若 ${}_AM_B$ 与 ${}_BN_A$ 给出 Morita 等价，即

$$
M\otimes_BN\simeq A,\qquad N\otimes_AM\simeq B,
$$

则张量函子

$$
-\otimes_AM:\operatorname{RMod}_A(C)\to\operatorname{RMod}_B(C)
$$

和

$$
-\otimes_BN:\operatorname{RMod}_B(C)\to\operatorname{RMod}_A(C)
$$

互为等价。

**证明.** 对右 $A$-模 $P$，相对张量积的结合等价给出

$$
(P\otimes_AM)\otimes_BN
\simeq
P\otimes_A(M\otimes_BN)
\simeq
P\otimes_AA
\simeq
P,
$$

最后一步是命题 22.S。对右 $B$-模 $Q$ 同理：

$$
(Q\otimes_BN)\otimes_AM
\simeq
Q\otimes_B(N\otimes_AM)
\simeq
Q\otimes_BB
\simeq
Q.
$$

这些等价在模态射中自然，故两个函子互为逆等价。$\square$

**例子 22.U（矩阵代数的 Morita 等价）.** 设 $k$ 为域，$V$ 为非零有限维 $k$-向量空间，$A=\operatorname{End}_k(V)$。取

$$
M={}_AV_k,\qquad N={}_kV^*_A.
$$

则 $A$ 与 $k$ Morita 等价。

**证明.** 第一个复合为

$$
M\otimes_kN=V\otimes_kV^*\to\operatorname{End}_k(V)=A,
$$

其中 $v\otimes\varphi$ 送到秩一算子 $w\mapsto v\varphi(w)$。有限维线性代数说明该映射是向量空间同构，且左右 $A$-作用正是算子的左右复合，因此它是 $(A,A)$-双模同构。

第二个复合为

$$
N\otimes_AM=V^*\otimes_{\operatorname{End}_k(V)}V\to k,\qquad
\varphi\otimes v\mapsto\varphi(v).
$$

该映射与 $A$-平衡关系相容。取基 $e_1,\dots,e_n$ 与对偶基 $e^1,\dots,e^n$。矩阵单位 $E_{1i}$ 满足 $e^i=e^1E_{1i}$ 及 $E_{1i}e_j=\delta_{ij}e_1$，故在平衡张量积中 $e^i\otimes e_j=\delta_{ij}(e^1\otimes e_1)$。评价把后一个生成元送到 $1$，因而是同构。这验证了定义 22.N 的两个互逆条件。$\square$

**定义 22.I.** 在现在讨论的可表现对称幺半环境中，$E_1$-代数 $A$ 的中心是其正则双模的内部自同态对象

$$
Z(A)=\operatorname{End}_{{}_{A}\operatorname{BMod}_{A}(C)}(A).
$$

其表示性要求从 $T\in C$ 到 $Z(A)$ 的映射空间等价于从 $T\otimes A$ 到 $A$ 的双模映射空间，且对 $T$ 自然。双模作用通过 $A$ 因子给出。下面的定理说明它具有何种乘法结构。

**外部输入定理 22.J（高阶 Deligne 型定理）.** 设 $C$ 是 presentable 对称幺半稳定 $\infty$-范畴，且张量积分别保持小余极限。对 $C$ 中的 $E_n$-代数 $A$，其 $E_n$-中心（高阶 Hochschild 上链）自然带有 $E_{n+1}$-代数结构。$n=1$ 时，中心是定义 22.I 的正则双模自同态，得到普通 Hochschild 上链的 $E_2$-结构。[Lurie, HA, §5.3.1](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 22.9 二维拓扑场论（选读）

### 圆周、裤形曲面与 Frobenius 代数

**定义 22.W.** 域 $k$ 上的交换 Frobenius 代数是有限维交换 $k$-代数 $A$，连同线性泛函

$$
\varepsilon:A\to k
$$

使配对

$$
\langle a,b\rangle=\varepsilon(ab)
$$

非退化。

**命题 22.X.** 交换 Frobenius 代数给出普通二维 oriented TFT 的代数数据：圆周取值为 $A$，pair-of-pants 曲面给出乘法 $\mu:A\otimes A\to A$ 和其伴随余乘法 $\Delta:A\to A\otimes A$，圆盘给出单位 $\eta:k\to A$ 与余单位 $\varepsilon:A\to k$。

**证明.** 非退化配对给出同构 $A\cong A^*$。令 $\Delta$ 为乘法 $\mu$ 关于该配对的伴随，即

$$
\langle \mu(a,b),c\rangle
=
\langle a\otimes b,\Delta(c)\rangle
$$

对所有 $a,b,c\in A$ 成立。余结合律是结合律的伴随，余单位律是单位律的伴随，其中 $\varepsilon(a)=\langle 1,a\rangle$。为核对乘法与余乘法的 Frobenius 恒等式

$$
(\mu\otimes1)(1\otimes\Delta)=\Delta\mu=(1\otimes\mu)(\Delta\otimes1).
$$

将左侧在 $a\otimes b$ 上的值与 $x\otimes y$ 配对。由 $\langle ax,u\rangle=\langle x,au\rangle$，所得等于 $\langle ax\otimes y,\Delta(b)\rangle=\varepsilon(axyb)$。中间项给出 $\langle xy,ab\rangle$，右侧给出 $\langle x\otimes by,\Delta(a)\rangle$，两者都等于同一标量。张量配对非退化，故三个态射相等。这些等式验证了圆周、裤形曲面与圆盘的代数相容性。将任意曲面分解成生成曲面并验证关系完备，使用二维 bordism 范畴的拓扑呈示。$\square$

### 点值与完全可对偶性

**定义 22.O.** 对称幺半 $(\infty,n)$-范畴中的对象称为 fully dualizable，若它有对偶，且其评价/余评价 1-态射、以及继续出现的高阶 adjoints 一直到 $n$ 层都存在。这个条件是高维拓扑场论中“可赋给一点的对象”的有限性条件。

**外部输入定理 22.P（配边假设）.** 取值于对称幺半 $(\infty,n)$-范畴 $\mathcal C$ 的配标架全延展 $n$ 维拓扑场论，由 $\mathcal C$ 的完全可对偶对象分类。取带标准标架的点上的值，给出 $\infty$-群胚等价

$$
\bigl(\operatorname{Fun}^{\otimes}(\operatorname{Bord}^{fr}_n,\mathcal C)\bigr)^{\simeq}
\simeq
(\mathcal C^{fd})^{\simeq}.
$$

右端是完全可对偶对象与其等价组成的最大子群胚。[Lurie, On the Classification of Topological Field Theories, 定理 2.4.6](https://arxiv.org/abs/0905.0465)

**例子 22.Q.** 在二维的 $k$-线性 Morita 语境中，单位 $k$ 及其 Morita 等价对象 $M_r(k)$（$r\ge1$）给出等价的点值。矩阵代数与 $k$ 的等价由例子 22.U 中的双模实现。

**外部输入定理 22.V（smooth/proper 判别）.** 在小的幂等完备稳定 $k$-线性 $\infty$-范畴组成的 Morita $(\infty,2)$-范畴中，完全可对偶对象是光滑且 proper 的对象。对 dg 范畴模型 $\mathcal A$，proper 要求各 Hom 复形在 $k$ 上完美，光滑要求对角双模在 $\mathcal A^{op}\otimes_k^{\mathbb L}\mathcal A$ 上完美。

## 22.10 流形上的因子化同调（选读）

**定义 22.K.** 设 $A$ 是 $E_n$-代数，系数满足定理 22.F 的对称幺半版本，$M$ 是带标架的 $n$ 维流形。因子化同调沿嵌入 $M$ 的有限圆盘并取余极限。

$$
\int_M A\simeq \operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_n/M} A(U),
$$

定义 42.5 将此公式写成点态左 Kan 延拓，并明确圆盘嵌入在图形中的作用。

**例子 22.L.** 在定理 42.12 的稳定系数条件下，对 $E_1$-代数 $A$，圆周上的因子化同调恢复 Hochschild 同调。

$$
\int_{S^1}A\simeq HH(A).
$$

定理 42.12 用两段开弧相交的两个区间算出这一公式。

**外部输入定理 22.M.** 在定义 22.K 的系数条件下，若流形 $M$ 具有定义 42.9 的柱形粘合，则 $\int_M A$ 由两块的因子化同调沿公共柱形的代数值作相对张量积得到。公式与条件见 [第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)的定理 42.10。

## 练习

[查看本章题解](SOLUTIONS.md#第二十二章)

<div data-mb-exercise="ct-22-1">

**练习 22.1.** 比较普通幺半范畴中的代数对象与定义 22.9。

</div>

<div data-mb-exercise="ct-22-2">

**练习 22.2.** 对称幺半 $\infty$-范畴中，$E_\infty$-结构怎样比较二元乘法与交换输入后的乘法？若目标来自普通对称幺半范畴的 nerve，这项相容性给出什么等式？

</div>

<div data-mb-exercise="ct-22-3">

**练习 22.3.** 查阅 $\mathbf{Fin}_*$ 的对象和 inert morphism 定义。

</div>

<div data-mb-exercise="ct-22-4">

**练习 22.4.** 给出环谱可以视为 $E_1$-代数的直观解释。

</div>

<div data-mb-exercise="ct-22-5">

**练习 22.5.** 阅读 Higher Algebra 中关于 presentable monoidal $\infty$-categories 的假设，列出张量积保持余极限的用途。

</div>

<div data-mb-exercise="ct-22-6">

**练习 22.6.** 对映射 $f:\langle3\rangle\to\langle2\rangle$，其中 $f(1)=1,f(2)=*,f(3)=1$，写出命题 22.5 的 inert-active 分解。

</div>

<div data-mb-exercise="ct-22-7">

**练习 22.7.** 说明 inert 态射为什么对应“选取输入槽”，而 active 态射对应“真正的运算”。

</div>

<div data-mb-exercise="ct-22-8">

**练习 22.8.** 写出 $\rho_2:\langle3\rangle\to\langle1\rangle$，并验证它是 inert。

</div>

<div data-mb-exercise="ct-22-9">

**练习 22.9.** 解释为什么 Segal 条件允许把 $\mathcal O^\otimes_{\langle n\rangle}$ 的对象看成 $n$ 个颜色的列表。

</div>

<div data-mb-exercise="ct-22-10">

**练习 22.10.** 在普通环和模的情形下，把定义 22.D 的左模作用退化为通常的映射 $A\times M\to M$。

</div>

<div data-mb-exercise="ct-22-11">

**练习 22.11.** 写出 $\operatorname{Bar}_0(M,A,N)$、$\operatorname{Bar}_1(M,A,N)$ 和 $\operatorname{Bar}_2(M,A,N)$。

</div>

<div data-mb-exercise="ct-22-12">

**练习 22.12.** 取例子 22.AB 中的 $A=C_2$。将两端改为右正则 $A$-集合 $M=A$ 与带平凡作用的单点 $N=*$. 写出 bar 构造在 $1$ 层的两个面映射，用它们算出在集合中的相对张量积。

</div>

<div data-mb-exercise="ct-22-13">

**练习 22.13.** 在 Morita $\infty$-范畴中，说明两个双模的复合为什么应由相对张量积给出。

</div>

<div data-mb-exercise="ct-22-14">

**练习 22.14.** 普通代数中 $Z(A)$ 是哪些元素组成的集合？比较定义 22.I。

</div>

<div data-mb-exercise="ct-22-15">

**练习 22.15.** 说明 $\int_{S^1}A\simeq HH(A)$ 与 cyclic bar construction 的关系。

</div>

<div data-mb-exercise="ct-22-16">

**练习 22.16.** 展开 Morita 等价定义，说明为什么 $M\otimes_BN\simeq A$ 和 $N\otimes_AM\simeq B$ 是“互逆”的条件。

</div>

<div data-mb-exercise="ct-22-17">

**练习 22.17.** 说明 fully dualizable 比 dualizable 强在哪里。

</div>

<div data-mb-exercise="ct-22-18">

**练习 22.18.** 用 cobordism hypothesis 解释为什么 fully extended TFT 由点的取值决定。

</div>

<div data-mb-exercise="ct-22-19">

**练习 22.19.** 写出单位双模 ${}_AA_A$ 的左右作用，并说明它为什么是 $(A,A)$-双模。

</div>

<div data-mb-exercise="ct-22-20">

**练习 22.20.** 在普通环情形中，证明 $A\otimes_AM\cong M$。

</div>

<div data-mb-exercise="ct-22-21">

**练习 22.21.** 设 $M,N$ 给出 Morita 等价。验证命题 22.T 中两个张量函子的复合在对象上同构于恒等。

</div>

<div data-mb-exercise="ct-22-22">

**练习 22.22.** 对 $A=M_n(k)$，把 $k^n\otimes_k(k^n)^*$ 到 $A$ 的同构写成矩阵单位。

</div>

<div data-mb-exercise="ct-22-23">

**练习 22.23.** 解释 proper 条件为什么可理解为 Hom 对象的有限性条件。

</div>

<div data-mb-exercise="ct-22-24">

**练习 22.24.** 给出交换 Frobenius 代数中 $\Delta$ 由 $\mu$ 和配对唯一决定的理由。

</div>

<div data-mb-exercise="ct-22-25">

**练习 22.25.** 在二维 TFT 的 Frobenius 代数数据中，说明圆柱对应恒等算子。

</div>

<div data-mb-exercise="ct-22-26">

**练习 22.26.** 比较普通二维 TFT 中“圆周取值”与 fully extended TFT 中“点取值”的差异。

</div>

<div data-mb-exercise="ct-22-27">

**练习 22.27.** 在普通幺半范畴中写出代数对象的结合律和单位律图。

</div>

<div data-mb-exercise="ct-22-28">

**练习 22.28.** 解释为什么映射空间离散时，“同伦相干结合律”退化为普通结合律。

</div>

<div data-mb-exercise="ct-22-29">

**练习 22.29.** 设 $F:C^\otimes\to D^\otimes$ 为强幺半函子，说明它如何把普通代数对象 $A$ 的乘法送到 $FA$ 的乘法。

</div>
