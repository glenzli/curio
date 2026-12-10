# 第四十八章：高阶 Morita、Trace 与 $E_n$-Koszul 对偶

第 22 章用双模证明矩阵代数 $M_n(k)$ 与 $k$ Morita 等价。本章用这个例子追踪两种构造。把双模沿圆周闭合，得到 Hochschild 同调。若代数还带增广，可以对增广模作 bar 构造，再得到另一份带余乘法的数据。两者都用相对张量积，但有不同的系数与适用条件。先修计算见 [第二十二章](22_higher_algebra_and_infinity_operads.md)与[第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)。

## 48.1 高阶 Morita 范畴

**定义 48.1.** 在给定的对称幺半 $\infty$-范畴 $C$ 中，$n$-重 Morita 范畴的对象为 $E_n$-代数，1-态射是在双模中带相容 $E_{n-1}$ 结构的对象，更高态射由迭代双模给出。记 $\operatorname{Alg}_n(C)$ 为保留到第 $n$ 层非可逆态射的 $(\infty,n)$-范畴。

**外部输入定理 48.2.** 若 $C$ 可表现，且张量在每个变量中保持小余极限，则迭代双模的相对张量积给出高阶 Morita 复合及其相干性。Haugseng 的模型是 $(\infty,n+1)$-范畴，在第 $n+1$ 层保留了双模之间的一般映射。在该层只取等价，得到本章的 $\operatorname{Alg}_n(C)$。 [Haugseng，Theorem 1.1 与 §5.3](https://msp.org/gt/2017/21-3/gt-v21-n3-p05-s.pdf)

**命题 48.3.** 当 $n=1$ 时，$\operatorname{Alg}_1(C)$ 的 1-态射是 $C$ 中的 $(A,B)$-双模，复合为相对张量积。

**证明.** $E_1$-代数即结合代数。Morita 1-态射从 $A$ 到 $B$ 是左 $A$、右 $B$ 作用相容的对象 $M$。若 $M:{}_AM_B$ 与 $N:{}_BN_C$ 可复合，则中间 $B$-作用需被平衡，复合为

$$
M\otimes_BN.
$$

若 $C$ 来自普通幺半范畴，保留任意双模同态作为 2-态射可得到普通 Morita 双范畴。本章的 $\operatorname{Alg}_1(C)$ 只在这一层保留双模同构。$\square$

**命题 48.4.** 由可逆双模定义的 Morita 等价是代数对象上的等价关系。

**证明.** 自反性由恒等 $A$-$A$ 双模 $A$ 给出。若 $M:{}_AM_B$ 有逆双模 $N:{}_BN_A$，满足

$$
M\otimes_BN\simeq A,\qquad N\otimes_AM\simeq B,
$$

则同一数据也说明 $N$ 是从 $B$ 到 $A$ 的 Morita 逆，所以对称性成立。若 $A$ 经 $M$ 与 $B$ 等价，$B$ 经 $P$ 与 $C$ 等价，则复合双模 $M\otimes_BP$ 从 $A$ 到 $C$，其逆为相应逆双模的反向复合；相对张量积的结合律给出两侧评价同构。因此传递性成立。$\square$

## 48.2 光滑性、proper 性与可对偶性

**定义 48.5.** 设 $k$ 为交换环，$C=\operatorname{Mod}_k$ 表示导出 $k$-模范畴。$E_1$-$k$-代数 $A$ 称为 proper，若其底层 $k$-模是完美的。若对角双模 $A$ 在导出包络代数 $A^e=A^{op}\otimes_k^{\mathbb L}A$ 上完美，则称 $A$ 光滑（smooth）。

**外部输入定理 48.6.** 取以小幂等完备 $k$-线性稳定 $\infty$-范畴为对象的 Morita $(\infty,2)$-范畴。从 $\mathcal A$ 到 $\mathcal B$ 的 1-态射是 $\operatorname{Ind}(\mathcal A)\to\operatorname{Ind}(\mathcal B)$ 的 $k$-线性余极限保持函子，2-态射为自然变换。其中对象完全可对偶，当且仅当它光滑且 proper。对 $\operatorname{Perf}(A)$，这正是定义 48.5 的两个完美性条件。

若只取保持紧对象的 1-态射，它们对应小范畴之间的正合 $k$-线性函子。在所得对称幺半 $(\infty,1)$-范畴中，同一光滑与 proper 条件刻画对象的可对偶性。 [Hoyois–Scherotzke–Sibilla，Proposition 4.23](https://kar.kent.ac.uk/60899/1/final-v3.pdf)

**命题 48.7.** 设 $k$ 是域且 $n\ge1$。矩阵代数 $M_n(k)$ 与 $k$ Morita 等价，因此二者有相同的 Morita 不变量。

**证明.** 例子 22.U 的行双模 $P=(k^n)^*$ 与列双模 $Q=k^n$ 给出两侧识别

$$
P\otimes_{M_n(k)}Q\simeq k,\qquad
Q\otimes_kP\simeq M_n(k).
$$

因此 $P,Q$ 在 Morita 范畴中互为逆。对 $n>1$，两代数的向量空间维数分别为 $n^2$ 与 $1$。命题 48.10 将此等价用于 Hochschild 同调。$\square$

## 48.3 Trace 与 Hochschild homology

**定义 48.8.** 在保留双模间映射的对称幺半 Morita 范畴中，$E_1$-代数 $A$ 的对偶取 $A^{op}$，评价和余评价使用两侧带乘法作用的正则双模。恒等双模的 trace 是余评价、交换对偶因子和评价的复合，取值于单位对象的自态射范畴。记作

$$
\operatorname{Tr}(\operatorname{id}_A).
$$

**外部输入定理 48.9.** 在对称幺半稳定可表现范畴中，若张量在每个变量中保持小余极限，则对每个 $E_1$-代数 $A$，有

$$
\operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A.
$$

用乘法作用的正则双模展开定义 48.8，复合正是沿包络代数的相对张量积。在 $k$-模中，它写作 $A\otimes_{A^e}^{\mathbb L}A$。圆周使用平移不变的框架，第二个等价由定理 42.12 的柱形粘合计算给出。

**命题 48.10.** Morita 等价的代数有等价的 Hochschild homology。

**证明.** 在定理 48.9 的系数范畴中，设双模 $P$ 从 $A$ 到 $B$，$Q$ 从 $B$ 到 $A$，使 $P\otimes_BQ\simeq A$、$Q\otimes_AP\simeq B$。对 $A$-$A$ 双模 $M$，记 $HH(A;M)$ 为系数为 $M$ 的 Hochschild 同调，由单纯对象 $M\otimes A^{\otimes m}$ 的几何实现给出。把 $M=P\otimes_BQ$ 用两侧 bar 展开，得到双单纯对象

$$
P\otimes B^{\otimes n}\otimes Q\otimes A^{\otimes m}.
$$

$n$ 方向的端面用 $P$ 的右 $B$ 作用与 $Q$ 的左 $B$ 作用。$m$ 方向的端面用 $Q$ 的右 $A$ 作用与 $P$ 的左 $A$ 作用。内面乘相邻因子，退化插入单位。把张量因子分成两段并循环换位，再交换两个单纯指标，得到计算 $HH(B;Q\otimes_AP)$ 的双单纯对象。换位保持上述面与退化。张量逐变量保持几何实现，所以两种迭代实现都等于对双指标取余极限。因此

$$
HH(A)\simeq HH(A;P\otimes_BQ)\simeq HH(B;Q\otimes_AP)\simeq HH(B).
$$

这个计算在圆周上只改变取作起点的接缝。$\square$

## 48.4 Higher traces 与环形因子化同调

**定义 48.11.** 取定理 48.9 的系数范畴和一个 $E_n$-代数 $A$。沿 $r$ 个圆周方向的对象定义为

$$
\int_{(S^1)^r\times\mathbb R^{n-r}}A,\qquad 0\le r\le n,
$$

其中流形取各圆周与欧氏空间的积框架。

**外部输入定理 48.12.** 对定义 48.11 的系数，圆周方向可以逐个积分。设 $N$ 为带框架的 $(n-1)$ 维流形。沿积投影 $p:S^1\times N\to N$ 的推前，在 $N$ 的每个开圆盘 $U$ 上给出 $\int_{S^1\times U}A$。圆盘并的粘合保留余下方向的圆盘代数结构，并有

$$
\int_N p_*A\simeq\int_{S^1\times N}A.
$$

对积框架下的圆周和欧氏空间重复这一比较，便可用逐个圆周的 Hochschild trace 计算 48.11。所用结果是因子化同调沿积投影的推前定理。若进一步把这种计算放进一个全延拓场论，则其中的可对偶性由所选目标决定。 [Ayala–Francis，*Factorization homology of topological manifolds*，Proposition 3.23](https://math.montana.edu/dayala/documents/FactAlpha.pdf)

**命题 48.13.** 当 $r=1,n=1$ 时，逐圆周 trace 公式恢复 $HH(A)$。

**证明.** 此时 $(S^1)^r\times\mathbb R^{n-r}=S^1$。定义 48.11 给出 $\int_{S^1}A$。由定理 48.9，

$$
\int_{S^1}A\simeq HH(A).
$$

$\square$

## 48.5 增广代数与 Koszul 对偶

**定义 48.14.** 增广 $E_n$-代数是 $E_n$-代数 $A$ 配 $E_n$-代数态射

$$
\epsilon:A\to\mathbb 1.
$$

其 bar construction 记作 $\operatorname{Bar}^n(A)$。

**定义 48.15.** 增广 $E_n$-代数的余代数型 Koszul 对偶是迭代 bar 构造 $\operatorname{Bar}^n(A)$，带有 $E_n$-余代数结构。在 $k$-模中，相应的代数型线性对偶记作

$$
A^! = \underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k).
$$

当 $n=1$，$\operatorname{Bar}(A)\simeq k\otimes_A^{\mathbb L}k$，故张量–Hom 伴随把 $A^!$ 的底层对象识别为增广左 $A$-模 $k$ 的导出自同态对象。

**外部输入定理 48.16.** 在结合情形，取域 $k$ 上的增广 dg 代数和余增广、余幂零（conilpotent）的 dg 结合余代数。链级 cobar $\Omega$ 和 bar $B$ 形成伴随 $\Omega\dashv B$，自然态射

$$
\Omega BA\longrightarrow A,\qquad D\longrightarrow B\Omega D
$$

均为准同构。对代数倒置准同构，对余代数倒置经 $\Omega$ 后成为准同构的态射，两构造由此给出互逆等价。证明后一条时，伴随三角恒等式使 $\Omega(D\to B\Omega D)$ 与余单位互逆于导出范畴。 [Loday–Vallette，*Algebraic Operads*，Corollary 2.3.2 与 §2.4.1](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-vallette.pdf)

一般的 $n$ 重 bar 与 cobar 是高阶构造，给出恢复定理时须另列系数与适用子范畴。上面的等价使用余代数上的 cobar 弱等价。若再用 $A^!$ 的代数型线性对偶恢复余代数，需要核对线性双对偶。 [Lurie，*Higher Algebra*，§5.2.3](https://www.math.ias.edu/~lurie/papers/HA.pdf)

**命题 48.17.** 在 $k$-模中，若 $A=k$ 带恒等增广，则 $A^!\simeq k$。

**证明.** 对单位代数，计算一重 bar 的单纯对象是常值于 $k$ 的图形。其几何实现为 $k$，迭代仍得到 $k$。因此 $A^!\simeq\underline{\operatorname{Hom}}_k(k,k)\simeq k$。$\square$

**例子 48.A（平方零增广理想）.** 取域 $k$ 上集中在次数 $0$ 的 $A=k[\varepsilon]/(\varepsilon^2)$，增广送 $\varepsilon$ 到 $0$。两侧 bar 中取归一化链后，只剩 $m$ 个增广理想因子的张量 $\bar A^{\otimes m}$，位于同调次数 $m$。首尾面使用增广，内部面相乘。两种操作都使归一化链上的微分为零，所以 $H_m(\operatorname{Bar}(A))\cong k$ 对每个 $m\ge0$ 成立。域上取线性对偶是正合的，故 $H_{-m}(A^!)\cong k$ 对每个 $m\ge0$ 成立。一个有限维普通代数的 bar 对偶已经可以有无限多个非零同调次数。

## 48.6 Koszul 对偶与因子化同调

**外部输入定理 48.18.** 对增广 $E_n$-代数，有从因子化同调到其 bar 余代数的因子化上同调的 Poincaré–Koszul 对偶映射。一个线性对偶版本如下。设 $M$ 为紧的带框架 $n$ 维光滑配边，边界分为 $\partial_LM\sqcup\partial_RM$。若 $A$ 是域 $k$ 上有限呈示的增广框架圆盘代数，增广理想连通，则有自然等价

$$
\left(\int_{M\setminus\partial_RM}A\right)^\vee
\simeq
\int_{M\setminus\partial_LM} A^!.
$$

这里的积分使用相应的零基点边界条件，$(-)^\vee$ 是 $k$-线性对偶。见 [Ayala–Francis，*Poincaré/Koszul duality*，Theorem 0.0.3](https://arxiv.org/abs/1409.2478)。

**命题 48.19.** 在定理 48.18 的条件下，设 $I=\int_{M\setminus\partial_RM}A$ 是完美 $k$-模。则 $J=\int_{M\setminus\partial_LM}A^!$ 也是完美 $k$-模，且其第 $i$ 个同调与 $I$ 的第 $-i$ 个同调对偶。

**证明.** 定理 48.18 给出 $J\simeq I^\vee$。域上完美复形可用有限维向量空间的有界复形表示，逐项取线性对偶仍给出这样的复形，并反转同调次数。线性对偶在域上正合，因此 $H_i(J)\cong H_{-i}(I)^\vee$。在这些有限性条件下，双对偶映射 $I\to J^\vee$ 也是等价。$\square$

## 练习

[查看本章题解](SOLUTIONS.md#第四十八章)

<div data-mb-exercise="ct-48-1">

**练习 48.1.** 定义 $n$-重 Morita $(\infty,n)$-范畴的对象和 1-态射。

</div>

<div data-mb-exercise="ct-48-2">

**练习 48.2.** 说明 $n=1$ 时双模如何复合。若底是普通幺半范畴，允许哪一类 2-态射才能恢复普通 Morita 双范畴？

</div>

<div data-mb-exercise="ct-48-3">

**练习 48.3.** 定义 proper 与 smooth $E_1$-代数。

</div>

<div data-mb-exercise="ct-48-4">

**练习 48.4.** 说明 smooth/proper 与 fully dualizable 的关系。

</div>

<div data-mb-exercise="ct-48-5">

**练习 48.5.** 对域 $k$，用矩阵单位证明普通代数 $M_n(k)$ 的 $HH_0$ 由矩阵迹识别为 $k$。若 $k$ 的特征整除 $n$，单位矩阵在这个商中的类是什么？

</div>

<div data-mb-exercise="ct-48-6">

**练习 48.6.** 定义 Morita trace。

</div>

<div data-mb-exercise="ct-48-7">

**练习 48.7.** 陈述 trace、$HH(A)$ 和 $\int_{S^1}A$ 的关系。

</div>

<div data-mb-exercise="ct-48-8">

**练习 48.8.** 证明 Morita 等价代数有等价 Hochschild homology。

</div>

<div data-mb-exercise="ct-48-9">

**练习 48.9.** 定义 higher Hochschild object 的因子化同调表达。

</div>

<div data-mb-exercise="ct-48-10">

**练习 48.10.** 说明 $r=1,n=1$ 时恢复普通 $HH(A)$。

</div>

<div data-mb-exercise="ct-48-11">

**练习 48.11.** 定义增广 $E_n$-代数。

</div>

<div data-mb-exercise="ct-48-12">

**练习 48.12.** 定义 $E_n$-Koszul dual。

</div>

<div data-mb-exercise="ct-48-13">

**练习 48.13.** 证明 $\mathbb 1^!\simeq\mathbb 1$。

</div>

<div data-mb-exercise="ct-48-14">

**练习 48.14.** 在例子 48.A 中把增广理想换成两维的平方零理想 $V$，仍集中在次数 $0$。计算 $\operatorname{Bar}(k\oplus V)$ 与 $(k\oplus V)^!$ 的各次同调维数。

</div>

<div data-mb-exercise="ct-48-15">

**练习 48.15.** 证明由可逆双模定义的 Morita 等价满足自反、对称和传递。

</div>
