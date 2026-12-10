# 第一卷练习答案

作者：Dr. Stochastic Parrot

## 使用说明

按原章题号查找解答。文末另有几段完整推导，适合在作答后核对。
[正文习题](#正文习题) · [本卷附录习题](#附录习题) · [全书练习答案](../SOLUTIONS.md)

## 正文习题

### 序章

[返回本章习题](00_preface_and_plan.md#练习)

<div data-mb-solution="v1-0-1-answer" data-mb-for="v1-0-1">

**0.1.** 连续映射 $h:S\to D$ 对应于最终恒定的序列 $(h(n))$，且
$h(\infty)$ 必是该序列的最终常值。[详解](#紧参数与局部提升)

</div>

<div data-mb-solution="v1-0-2-answer" data-mb-for="v1-0-2">

**0.2.** 对 $g:S'\to S$，限制映射把 $a$ 送到 $a\circ g$。恒等态射
使 $a$ 不变，而先沿 $g$ 后沿 $h:S''\to S'$ 限制，所得是
$(a\circ g)\circ h=a\circ(g\circ h)$。

</div>

<div data-mb-solution="v1-0-3-answer" data-mb-for="v1-0-3">

**0.3.** 有限覆盖的提升只有有限个像值。反向经有限离散的子空间 $b(K)$
得到全局提升。[详解](#紧参数与局部提升)

</div>

### 第一章

[返回本章习题](01_sites_and_sheaves.md#练习)

<div data-mb-solution="v1-1-1-answer" data-mb-for="v1-1-1">

**1.1.** 两个限制相同的全局截面都是同一匹配族的粘合，由唯一性知两者相等。
[详解](#1-sheaf-条件与-separated-性)

</div>

<div data-mb-solution="v1-1-2-answer" data-mb-for="v1-1-2">

**1.2.** 写 $p_1:U_i\times_U U_j\to U_i$ 及 $p_2:U_i\times_U U_j\to U_j$。
等化子图为

$$
F(U)\longrightarrow\prod_{i=1}^3F(U_i)
\overset{\displaystyle r_1}{\underset{\displaystyle r_2}{\rightrightarrows}}
\prod_{1\le i,j\le 3}F(U_i\times_UU_j),\qquad
r_1((s_i))_{ij}=p_1^*s_i,\quad r_2((s_i))_{ij}=p_2^*s_j .
$$

两个投影在同一覆盖项的自身纤维积上也要比较。

</div>

<div data-mb-solution="v1-1-3-answer" data-mb-for="v1-1-3">

**1.3.** 在 $U$ 的开子集偏序中，一个开集同时映入 $U_i$ 与 $U_j$，
恰好等价于它包含于 $U_i\cap U_j$，这就是纤维积的泛性质。

</div>

<div data-mb-solution="v1-1-4-answer" data-mb-for="v1-1-4">

**1.4.** 在两点离散空间上，令 $F(W)$ 为 $W$ 到 $\{0,1\}$ 的常值函数。
$F(\varnothing)$ 是单点。两个常值函数若在覆盖上相同，就逐点相同。
在两个单点上各取不同值，它们在空交上相容，但整空间上没有这样的常值函数。

</div>

<div data-mb-solution="v1-1-5-answer" data-mb-for="v1-1-5">

**1.5.** 空族的两个乘积都是单点，平行箭头同为恒等，等化子是单点，所以
$F(\varnothing)\cong *$。单项覆盖 $\{\operatorname{id}_{\varnothing}\}$
的图则是 $F(\varnothing)\xrightarrow{\operatorname{id}}F(\varnothing)
\rightrightarrows F(\varnothing)$，三条箭头均为恒等，因此任意取值都满足它。
边界 1.6A 的常值两点预层也确实满足该单项覆盖的等化子。

</div>

### 第二章

[返回本章习题](02_compact_hausdorff_and_profinite.md#练习)

<div data-mb-solution="v1-2-1-answer" data-mb-for="v1-2-1">

**2.1.** 对开覆盖逐个分量取有限子覆盖，再把有限个子覆盖合在一起。
同一分量内用 Hausdorff 性分离点，不同分量本身就是互不相交的开邻域。

</div>

<div data-mb-solution="v1-2-2-answer" data-mb-for="v1-2-2">

**2.2.** 对 $f:X\to Z$ 与 $g:Y\to Z$，纤维积是 $(f,g):X\times Y\to Z\times Z$
对闭对角线 $\Delta_Z$ 的原像。子空间拓扑使其满足拓扑空间中纤维积的泛性质。

</div>

<div data-mb-solution="v1-2-3-answer" data-mb-for="v1-2-3">

**2.3.** 若 $x\in S_i$ 与 $y\in S_j$ 在 $q$ 下有同一个像，则
$(x,y)\in S_i\times_S S_j$。相容性在这个点给出 $f_i(x)=f_j(y)$，
即 $\tilde f(x)=\tilde f(y)$。同一覆盖项的两个原像也由 $i=j$ 的条件处理。

</div>

<div data-mb-solution="v1-2-4-answer" data-mb-for="v1-2-4">

**2.4.** 由全部单点组成的开覆盖没有有限子覆盖，所以无限离散空间不紧，
也就不是 profinite 空间。

</div>

<div data-mb-solution="v1-2-5-answer" data-mb-for="v1-2-5">

**2.5.** 令 $Q$ 为所有含 $x$ 的开闭集的交。先直接验证它连通。若 $Q$ 由两个
非空闭部分组成，紧 Hausdorff 正规性给出两个不交开邻域 $V,W$，不妨设
$x\in V$。$Q$ 外的紧集 $X\setminus(V\cup W)$ 可由含 $x$ 的开闭集的补
覆盖。取有限子覆盖再取补，得含 $Q$ 的开闭集 $D\subset V\cup W$。
$D\cap V$ 在 $X$ 中也是开闭集，含 $x$ 却未包含 $Q$，矛盾。
由全不连通性，连通集 $Q$ 只能是 $\{x\}$。再对任一开邻域 $U\ni x$，
在紧集 $X\setminus U$ 上作同样的有限子覆盖，便得到 $U$ 内的一块开闭邻域。
[连通分支判别](https://stacks.math.columbia.edu/tag/08ZN)

</div>

<div data-mb-solution="v1-2-6-answer" data-mb-for="v1-2-6">

**2.6.** 空族只覆盖 $\varnothing$，而 $T\to\varnothing$ 强制 $T=\varnothing$，
故拉回仍是空覆盖。若外层覆盖为空，复合族为空。若某一内层覆盖为空，其目标
$S_i$ 必为空，此分支可以从复合族中略去，因为它不覆盖任何点。定理 2.8 在
空覆盖中只需检验 $h_K(\varnothing)=\operatorname{Hom}(\varnothing,K)$，
空函数恰有一个。

</div>

### 第三章

[返回本章习题](03_condensed_sets.md#练习)

<div data-mb-solution="v1-3-1-answer" data-mb-for="v1-3-1">

**3.1.** 对 $s\in S$，取 $p\in q^{-1}(s)$ 并令 $\varphi(s)=g(p)$。
由于同一纤维中两点组成 $P\times_S P$ 的元素，投影上的相容性保证取值与 $p$
的选择无关。对开集 $V\subseteq T$，有
$q^{-1}(\varphi^{-1}(V))=g^{-1}(V)$，右侧开。引理 2.6 说明 $q$ 是商映射，
所以 $\varphi^{-1}(V)$ 开。由于 $q$ 满射，满足 $g=\varphi\circ q$ 的 $\varphi$ 唯一。

</div>

<div data-mb-solution="v1-3-2-answer" data-mb-for="v1-3-2">

**3.2.** 限制给出两个分支上的连续函数。反向把两条函数合起来，任一开集的原像
是两个分支上开集的并，在 $S$ 中开。两构造显式互逆。

</div>

<div data-mb-solution="v1-3-3-answer" data-mb-for="v1-3-3">

**3.3.** Yoneda 把自然变换 $\underline K\to\underline L$ 送到
$\operatorname{id}_K$ 的像，即连续映射 $g:K\to L$。反向用后合成 $g$
构造变换。

</div>

<div data-mb-solution="v1-3-4-answer" data-mb-for="v1-3-4">

**3.4.** 给同一实数集赋通常拓扑和离散拓扑。序章的 $S$ 上通常拓扑允许
$a(n)=1/n$、$a(\infty)=0$，离散拓扑要求序列最终恒等于 $a(\infty)$。
若两凝聚集合有同构，其单点值为双射 $u:\mathbb R\to\mathbb R$。自然性
会把 $a$ 送到点态复合 $u\circ a$，它仍有无限像，不能连续映入离散实数。

</div>

<div data-mb-solution="v1-3-5-answer" data-mb-for="v1-3-5">

**3.5.** $\lambda$ 是极限序数，故其每个基本邻域 $(\beta,\lambda]$ 还含有更小的
序数。另一方面，$\operatorname{cf}(\lambda)>\kappa$ 使每个测试映射
$f:S\to[0,\lambda]$ 的 $f(S)\setminus\{\lambda\}$ 有共同的上界 $\beta<\lambda$。
于是 $f^{-1}(\{\lambda\})=f^{-1}((\beta,\lambda])$ 开。

</div>

### 第四章

[返回本章习题](04_condensed_abelian_groups.md#练习)

<div data-mb-solution="v1-4-1-answer" data-mb-for="v1-4-1">

**4.1.** 把阿贝尔群对象的乘法、单位、逆逐个在 $S$ 上取值，得群
$A(S)$。这些是凝聚集合态射，故沿 $g:S'\to S$ 的限制保持三种运算。
恒等和复合由底层预层继承，底层层条件仍成立。

</div>

<div data-mb-solution="v1-4-2-answer" data-mb-for="v1-4-2">

**4.2.** $f+g$ 是 $(f,g):S\to G\times G$ 与连续加法的复合，
逆元运算也由连续映射诱导。逐点群公理来自 $G$，预合成保持逐点运算。

</div>

<div data-mb-solution="v1-4-3-answer" data-mb-for="v1-4-3">

**4.3.** 一族匹配的核截面可在 $A$ 中唯一粘合为 $a$。
$f(a)$ 在每个覆盖项上为零，由 $B$ 的分离性知 $f(a)=0$，所以该粘合在核中。

</div>

<div data-mb-solution="v1-4-4-answer" data-mb-for="v1-4-4">

**4.4.** 在两条闭弧上分别取商映射的连续截面。全局提升的整数差函数
会在连通区间上恒定，但两端点相差 $1$。[详解](#紧参数与局部提升)

</div>

### 第五章

[返回本章习题](05_comparison_of_test_sites.md#练习)

<div data-mb-solution="v1-5-1-answer" data-mb-for="v1-5-1">

**5.1.** 写 $P\to K\leftarrow Q$ 的两边为 $p,q$。
$P\times_KQ$ 是 $(p,q)$ 对 Hausdorff 对角线 $\Delta_K$ 的原像。

</div>

<div data-mb-solution="v1-5-2-answer" data-mb-for="v1-5-2">

**5.2.** 对任意紧 Hausdorff 测试对象 $S$，定理 5.4 给出满射 $P\to S$，
其中 $P$ 是 profinite。引理 5.5 保证 $P\times_S P$ 也在 profinite 站点中。
将定理 5.2 用在这一项覆盖，得到

$$
\underline K(S)\cong
\operatorname{Eq}\bigl(F(P)\rightrightarrows F(P\times_S P)\bigr),
\qquad F=\underline K|_{\mathbf{ProFin}_\kappa}.
$$

右侧仅使用该限制及沿投影的限制映射。给定 $S'\to S$，选一个满射
$Q\to P\times_S S'$，使 $Q$ 是 profinite。原来 $F(P)$ 中的匹配截面沿 $Q\to P$
拉回。把 $Q\times_{S'}Q$ 的两个投影各与 $Q\to P$ 复合，得到一条到 $P\times_SP$
的映射。沿它拉回原匹配等式，就验证了新截面的相容性。用 $Q\to S'$ 的等化子读出
这个截面，就得到所求限制。

</div>

<div data-mb-solution="v1-5-3-answer" data-mb-for="v1-5-3">

**5.3.** 两投影下的限制相等恰好表示沿 $q$ 的纤维常值，商拓扑给出
连续下降。[详解](#测试站点上的匹配)

</div>

<div data-mb-solution="v1-5-4-answer" data-mb-for="v1-5-4">

**5.4.** 给定覆盖 $\{U_i\to U\}$ 和 $T\to U$，先拉回成
$T\times_UU_i\to T$，再给每个拉回对象取 $\mathcal D$-覆盖。复合是
$T$ 的覆盖。若要比较交叠 $U_i\times_UU_j$ 上的两个限制，在交叠上取
$\mathcal D$-覆盖即可用分离性判定相等。这个论证允许交叠本身不属于 $\mathcal D$。

</div>

### 第六章

[返回本章习题](06_extremally_disconnected_spaces.md#练习)

<div data-mb-solution="v1-6-1-answer" data-mb-for="v1-6-1">

**6.1.** 离散空间的开集也是闭集，所以闭包仍是原开集。

</div>

<div data-mb-solution="v1-6-2-answer" data-mb-for="v1-6-2">

**6.2.** 每个 $S_i$ 在有限不交并中开闭。由连续性，各
$E_i=\sigma^{-1}(S_i)$ 开闭且两两不交，合起来覆盖 $E$。
第 $i$ 支上，$\sigma|_{E_i}$ 给出落在 $S_i$ 的提升。

</div>

<div data-mb-solution="v1-6-3-answer" data-mb-for="v1-6-3">

**6.3.** 用定理 6.11 的记号。$f(\tilde a)=q^*b$ 由每个 $S_i$ 上
$f(a_i)=b|_{S_i}$ 和乘积取值给出，随后
$f_E(a)=f_E(\sigma^*\tilde a)=\sigma^*(f(\tilde a))=(q\sigma)^*b=b$。

</div>

<div data-mb-solution="v1-6-4-answer" data-mb-for="v1-6-4">

**6.4.** 自身交叠由恒等投影自动满足。混合交叠为单点 $\{\infty\}$，
要求两条截面在此相等。[详解](#测试站点上的匹配)

</div>

### 第七章

[返回本章习题](07_free_objects_and_projectives.md#练习)

<div data-mb-solution="v1-7-1-answer" data-mb-for="v1-7-1">

**7.1.** 从 $\mathbb Z[X]\to A$ 沿生成元映射 $X\to U\mathbb Z[X]$
限制，得到 $X\to U(A)$。反向把 $x\in X(S)$ 的像线性延拓到
$\mathbb Z[X(S)]$，自然性给出预层态射，再沿层化伴随延拓。
两个复合都由生成元上的原值唯一决定。

</div>

<div data-mb-solution="v1-7-2-answer" data-mb-for="v1-7-2">

**7.2.** 表示公式把 Hom 取值化为 $\operatorname{ev}_E$，后者保持满射。
[详解](#3-ed-自由对象投射)

</div>

<div data-mb-solution="v1-7-3-answer" data-mb-for="v1-7-3">

**7.3.** 设 $q:E\to S$ 是极不连通覆盖，$b\in A(S)$。设
$a=q^*b$，取直和中标记为 $(E,a)$ 的一项。
$\mathbb Z[\underline E](E)$ 中由 $\operatorname{id}_E$ 给出的生成元经该项
嵌入直和后，被 $\Phi_E$ 送到 $a$。若 $E$ 尚非所选骨架的代表，先沿同构转移
$q$ 与 $a$。所以每个 $b$ 都满足第四章的局部提升判据。

</div>

<div data-mb-solution="v1-7-4-answer" data-mb-for="v1-7-4">

**7.4.** 对满射 $A\to B$，从投射直和到 $B$ 的态射等价于从各项到 $B$
的一族态射。逐项选取提升，再用直和的泛性质组成到 $A$ 的提升。

</div>

<div data-mb-solution="v1-7-5-answer" data-mb-for="v1-7-5">

**7.5.** 给定 $A\in\mathbf{CondAb}$，由可表自由对象的泛性质，$\phi:F(P)\to A$
等价于一对截面 $(b_{\rm e},b_{\rm o})\in A(S_{\rm e})\times A(S_{\rm o})$。
复合 $\phi i$ 在单点生成元上的值是 $b_{\rm e}(\infty)-b_{\rm o}(\infty)$。因此 $\phi i=0$
当且仅当两截面在交叠上相等，由层条件等价于唯一地从 $A(S)$ 拉回。
把这个 $A(S)$ 截面再用命题 7.3 写成 $F(S)\to A$，就得到任一满足 $\phi i=0$ 的
$\phi$ 经 $F(q)$ 的唯一分解。这是余核的泛性质。

取 $F(P)\to F(*)$ 对应的截面在偶支为单点生成元的常值，在奇支为零。
它把 $\delta_{\rm e}-\delta_{\rm o}$ 送到单点生成元，故为 $i$ 的左逆。
于是 $i$ 单射，$\ker F(q)\cong F(*)$，例 7.3A 的 $s$ 给出分解
$F(P)\cong F(*)\oplus F(S)$。

</div>

### 第八章

[返回本章习题](08_exactness_and_first_ext.md#练习)

<div data-mb-solution="v1-8-1-answer" data-mb-for="v1-8-1">

**8.1.** 零截面和给定截面限制后给出同一个匹配族，故由层的唯一粘合性相等。

</div>

<div data-mb-solution="v1-8-2-answer" data-mb-for="v1-8-2">

**8.2.** $E$ 极不连通时，该自由对象已投射，可以用只有零次项的投射分解。
取 Hom 后正次上同调全为零。

</div>

<div data-mb-solution="v1-8-3-answer" data-mb-for="v1-8-3">

**8.3.** 先用直和的泛性质给
$\operatorname{Hom}(P,B)\cong\prod_\alpha
\operatorname{Hom}(\mathbb Z[\underline{E_\alpha}],B)$，
再用第七章的表示公式把每个因子识别为 $B(E_\alpha)$。这一点对 $E_\alpha$
不要求极不连通。

</div>

<div data-mb-solution="v1-8-4-answer" data-mb-for="v1-8-4">

**8.4.** 命题 8.6 取 $B=\underline N$，得到普通 $\operatorname{Ext}^n(M,N)$，
因为 $\underline N(*)=N$。例 8.7 的 $\underline j(*)$ 已经是同构，
故 $Q(*)=0$，普通 Ext 群在次数 $1$ 为零。凝聚短正合列却没有分裂，
$\operatorname{id}_Q$ 经连接同态产生非零类。

</div>

### 第九章

[返回本章习题](09_tensor_products_and_condensed_rings.md#练习)

<div data-mb-solution="v1-9-1-answer" data-mb-for="v1-9-1">

**9.1.** 设 $u:A\otimes B\to C$，则其对应的双加性态射把
$(a,b)$ 送到 $u(a\otimes b)$。后合成 $C\to D$ 等于在这条公式之后再应用该态射。
若在输入处用 $A'\to A$ 与 $B'\to B$，诱导张量态射把 $a'\otimes b'$
送到两个像的纯张量，得到相同的预合成公式。泛性质保证这些态射由公式唯一确定。

</div>

<div data-mb-solution="v1-9-2-answer" data-mb-for="v1-9-2">

**9.2.** $S$ 离散，任意函数 $S\to R$ 都连续，且加法、乘法和单位逐坐标定义。

</div>

<div data-mb-solution="v1-9-3-answer" data-mb-for="v1-9-3">

**9.3.** 令 $\mu:R\otimes R\to R$ 为乘法，$\eta:\underline{\mathbb Z}\to R$
为单位。令 $\alpha:(R\otimes R)\otimes R\to R\otimes(R\otimes R)$
为结合约束，$\lambda_R,\rho_R$ 为左右单位约束。交换图对应

$$
\mu\circ(\mu\otimes 1_R)=\mu\circ(1_R\otimes\mu)\circ\alpha,\qquad
\mu\circ(\eta\otimes 1_R)=\lambda_R,\qquad
\mu\circ(1_R\otimes\eta)=\rho_R .
$$

</div>

<div data-mb-solution="v1-9-4-answer" data-mb-for="v1-9-4">

**9.4.** 在两份 $\mathbb Z^m$ 中均取单点示性函数为基。域的基元为
$e_i\otimes e_j$，在第 $k$ 个单点上的限制为 $\delta_{ik}\delta_{jk}$。
因此映射从 $m\times m$ 整数矩阵取出对角元，核由所有非对角元生成，
是秩为 $m(m-1)$ 的自由群。任意 $m\ge2$ 都给出分离性失败。

</div>

### 第十章

[返回本章习题](10_condensed_modules.md#练习)

<div data-mb-solution="v1-10-1-answer" data-mb-for="v1-10-1">

**10.1.** 令 $m:R\otimes M\to M$ 为作用，$\mu,\eta$ 为乘法与单位。
在 $(R\otimes R)\otimes M$ 和 $\underline{\mathbb Z}\otimes M$ 上分别要求

$$
m\circ(\mu\otimes 1_M)=m\circ(1_R\otimes m)\circ\alpha,\qquad
m\circ(\eta\otimes 1_M)=\lambda_M.
$$

</div>

<div data-mb-solution="v1-10-2-answer" data-mb-for="v1-10-2">

**10.2.** 对离散 $S$，所有函数 $S\to M$ 都连续。
$R^S$ 的作用是 $(r_s)_s\cdot(m_s)_s=(r_s m_s)_s$。

</div>

<div data-mb-solution="v1-10-3-answer" data-mb-for="v1-10-3">

**10.3.** Hom 双射把 $u:R[\underline S]\to M$ 送到其在
$\operatorname{id}_S$ 所对应的生成元上的值。对 $M\to N$，
先后合成再取这个值，等于先取 $M(S)$ 中的值再应用 $M(S)\to N(S)$。

</div>

<div data-mb-solution="v1-10-4-answer" data-mb-for="v1-10-4">

**10.4.** 对 $b\in M(S)$ 选极不连通覆盖 $q:E\to S$，取直和中标记
$(E,q^*b)$ 的自由模。它在 $E$ 上的生成元经 $\Phi$ 映到 $q^*b$。
按底层层的局部提升判据，$\Phi$ 是满射。

</div>

<div data-mb-solution="v1-10-5-answer" data-mb-for="v1-10-5">

**10.5.** 从 $M\otimes_RN$ 到凝聚 $R$-模 $P$ 的 $R$-线性态射，
等价于到 $P$ 的 $R$-双线性态射 $M\times N\to P$。在余等化子表示中，
先把 $M\otimes N\to P$ 看作双加性态射，再以
$b(rm,n)=b(m,rn)$ 检查它下降，并要求 $b(rm,n)=r b(m,n)$ 以保证 $R$-线性。

</div>

### 第十一章

[返回本章习题](11_derived_tensor_and_tor.md#练习)

<div data-mb-solution="v1-11-1-answer" data-mb-for="v1-11-1">

**11.1.** $H_0(P_\bullet\otimes_R N)$ 是
$P_1\otimes_RN\to P_0\otimes_RN$ 的余核。因右正合性，它等于
$\operatorname{coker}(P_1\to P_0)\otimes_RN=M\otimes_RN$。

</div>

<div data-mb-solution="v1-11-2-answer" data-mb-for="v1-11-2">

**11.2.** 第十章的表示公式给 $\operatorname{Hom}_R(R[\underline E],-)
\cong(-)(E)$，它正合，所以 $R[\underline E]$ 投射。取长度为零的
投射分解，张量复形在正同调次数的项均为零，所以相应的 Tor 对象为零。

</div>

<div data-mb-solution="v1-11-3-answer" data-mb-for="v1-11-3">

**11.3.** 六项依次为

$$
\begin{aligned}
\operatorname{Tor}^R_1(M',N)&\to\operatorname{Tor}^R_1(M,N)
\to\operatorname{Tor}^R_1(M'',N)\\
&\xrightarrow{\partial}M'\otimes_RN\to M\otimes_RN\to M''\otimes_RN.
\end{aligned}
$$

$\partial$ 来自张量后仍逐次分裂的复形列。在极不连通 $E$ 上，可取右复形中
一个次数 $1$ 循环的提升，对它取微分并在左复形中读出其零次同调类。
次序正是 $\operatorname{Tor}_1^R(M'',N)\to M'\otimes_RN$，末项之后接 $0$。
[长正合列详解](#5-tor-长正合列)

</div>

<div data-mb-solution="v1-11-4-answer" data-mb-for="v1-11-4">

**11.4.** 取两端的投射增广 $\varepsilon':P'_0\to M'$、
$\varepsilon'':P''_0\to M''$，用投射性把 $\varepsilon''$ 沿 $M\to M''$
提升为 $s:P''_0\to M$。中间增广为 $(u\varepsilon',s)$，其中 $u:M'\to M$。
对上下两个短正合行运用蛇引理，两端增广的余核均为零，故中间增广满射，
同时三个核构成短正合列。对各次核反复做这一步，得到每一度的投射直和及链映射。
[构造细节](I_horseshoe_and_derived_functor_formalism.md#i2-horseshoe-引理)

</div>

### 第十二章

[返回本章习题](12_solid_abelian_groups.md#练习)

<div data-mb-solution="v1-12-1-answer" data-mb-for="v1-12-1">

**12.1.** 在有限离散 $S$ 的有限商系中可直接用 $S$ 自身，故
$\mathbb Z^\square[S]\cong\mathbb Z[\underline S]$，Dirac 映射对应恒等。

</div>

<div data-mb-solution="v1-12-2-answer" data-mb-for="v1-12-2">

**12.2.** $S\to\mathbb Z$ 的像有限，非空纤维给出有限开闭划分。
第 12.1 节的系统包含由此划分定义的有限商。把每块送到其对应的整数，便给出所求因子化。

</div>

<div data-mb-solution="v1-12-3-answer" data-mb-for="v1-12-3">

**12.3.** 选择 $C(S,\mathbb Z)\cong\bigoplus_I\mathbb Z$ 的基。
函数集合的基数至多 $2^{\max(\aleph_0,|S|)}<\kappa$，故 $|I|<\kappa$。
对任意 profinite 参数 $T$，第 12.2 节的表达式给
$\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))
\cong\prod_I C(T,\mathbb Z)$。该同构对 $T$ 自然，经站点比较得到凝聚对象的同构。

</div>

<div data-mb-solution="v1-12-4-answer" data-mb-for="v1-12-4">

**12.4.** 由固体性，凝聚态射 $f:\underline S\to U(A)$ 唯一延拓为
$\tilde f:\mathbb Z^\square[S]\to A$。测度 $\mu$ 是源在单点上的截面，
令 $\int_S f\,d\mu=\tilde f_*(\mu)\in A(*)$。Dirac 测度 $\delta_s$
给回 $f_*(s)$，因为延拓与 Dirac 映射的复合就是 $f$。对 $\mu$ 的加法性来自
$\tilde f_*$ 是群同态。

</div>

### 第十三章

[返回本章习题](13_solid_tensor_products.md#练习)

<div data-mb-solution="v1-13-1-answer" data-mb-for="v1-13-1">

**13.1.** 例 13.4A 中 $P=\prod_{n\ge1}\underline{\mathbb Z}$ 是固体的。
$P\otimes P$ 在单点上的固化单位只给出有限个秩一矩阵之和，
而固化后还含有无限单位矩阵。若 $P\otimes P$ 已固体，反射的单位原应是同构，
故 $P\otimes P$ 并非固体。

</div>

<div data-mb-solution="v1-13-2-answer" data-mb-for="v1-13-2">

**13.2.** 有限离散 $S,T$ 的自由固体对象分别为 $|S|,|T|$ 份单位对象的直和。
张量分配后得到由 $(s,t)\in S\times T$ 标记的单位直和，
公式在单点上把 $[s]\otimes[t]$ 送到 $[(s,t)]$。

</div>

<div data-mb-solution="v1-13-3-answer" data-mb-for="v1-13-3">

**13.3.** 用固体张量、单位和对应约束代入第九章习题 9.3 的三个等式，
再加 $\mu\circ\tau=\mu$，其中 $\tau:R\otimes^\square R\to R\otimes^\square R$
交换两因子。[结合律与单位律](#第九章)

</div>

### 第十四章

[返回本章习题](14_analytic_rings.md#练习)

<div data-mb-solution="v1-14-1-answer" data-mb-for="v1-14-1">

**14.1.** $C(\coprod_i S_i,\mathbb Z)$ 通过沿各分量限制识别为各函数群的有限直和。
对任意 profinite $T$ 向 $C(T,\mathbb Z)$ 取 Hom，把这一直和变成乘积。由命题 12.3
之后的取值公式，沿各分量把测度延拓到整个不交并再相加，正是这个同构的逆向公式。
有限乘积同时是直和，空族给零函数群和零测度对象。

</div>

<div data-mb-solution="v1-14-2-answer" data-mb-for="v1-14-2">

**14.2.** 两个判据都沿 Dirac 映射预合成。固体条件用
$\mathbb Z[\underline S]\to\mathbb Z^\square[S]$，解析模条件在凝聚 $A$-模
范畴内用 $A[\underline S]\to\mathcal M[S]$。在
$(\underline{\mathbb Z},\mathbb Z^\square[-])$ 上两个条件一致，
profinite 与极不连通两种检验范围的比较用第 14.5 节所引结构定理。

</div>

<div data-mb-solution="v1-14-3-answer" data-mb-for="v1-14-3">

**14.3.** 元素由每个有限商 $S_i$ 上一列权重 $(a_s)_{s\in S_i}$ 组成。
给定开闭集 $V\subseteq S$，取把 $V$ 写成若干块之并的有限商 $S_i$，把这些块的
$a_s$ 相加得到 $\mu(V)$。沿商映射推前按纤维相加，故到共同细化后得到同一个值。
对两个不交开闭集取共同细化，就有 $\mu(V\sqcup W)=\mu(V)+\mu(W)$。反过来，对每个
$S_i$ 的各块取其测度值，便恢复全部权重，而有限可加性给出各层间的相容性。

</div>

<div data-mb-solution="v1-14-4-answer" data-mb-for="v1-14-4">

**14.4.** 解析环公理还要求规定测度模的直和复形满足内部派生 Hom 比较。
经典有界 Radon 测度确实给出测度理论，但固定的 $\mathcal M_1$ 因 Ribe 扩张
而不满足这条公理。对 $0<p\le1$，定理 7.11 使用 $\mathcal M_{<p}$ 得到解析环。
[Scholze 的例 7.10 与定理 7.11](https://arxiv.org/html/2605.03658v1)

</div>

### 第十五章

[返回本章习题](15_globalization_and_duality.md#练习)

<div data-mb-solution="v1-15-1-answer" data-mb-for="v1-15-1">

**15.1.** $\lvert0\rvert=0$ 与 $\lvert1\rvert=1$ 归一化，
$\lvert ab\rvert=\lvert a\rvert\lvert b\rvert$，且
$\lvert a+b\rvert\le\max(\lvert a\rvert,\lvert b\rvert)$。
$|A^+|\le1$ 要求有界子环中的每个元素取值至多 $1$。

</div>

<div data-mb-solution="v1-15-2-answer" data-mb-for="v1-15-2">

**15.2.** $U(p/1)$ 是整空间，对应 Huber 对仍为 $(\mathbb Q,\mathbb Z)$。
$U(1/p)$ 只取 $|p|=1$ 的点。[详解](#解析局部化和仿射推前)

</div>

<div data-mb-solution="v1-15-3-answer" data-mb-for="v1-15-3">

**15.3.** $j_!A\to A\to A_\infty\to j_!A[1]$。单射 $A\hookrightarrow A_\infty$
的余纤维集中在上同调次数 $0$，所以 $j_!A\simeq(A_\infty/A)[-1]$，唯一可能非零的
上同调在次数 $1$。[详解](#解析局部化和仿射推前)

</div>

<div data-mb-solution="v1-15-4-answer" data-mb-for="v1-15-4">

**15.4.** 用 $f_!\simeq f_*$ 代入
$\operatorname{Hom}(f_!N,M)\cong\operatorname{Hom}(N,f^!M)$ 的左侧，
得 $\operatorname{Hom}(f_*N,M)\cong\operatorname{Hom}(N,f^!M)$。

</div>

## 附录习题

### 附录 B

[返回附录 B](B_site_comparison_theorem.md#练习)

**B.1.** 设 $a:D\to U$，两组所选的拉回细化为 $\{V_i\to D\}$、
$\{W_j\to D\}$。对每个 $V_i\times_DW_j$ 取 $\mathcal D$-覆盖。
在任一所得测试对象 $T$ 上，两条到 $D$ 再到 $U$ 的复合相同。
两条到原覆盖块的映射因而满足 B.2 的匹配条件，给出相同的限制。
两组数据的粘合在该共同细化上相等，分离性给出它们在 $D$ 上相等。

**B.2.** 取 $\mathcal C=\operatorname{Open}(X)$，令 $\mathcal D$ 由开集基
中的开集组成，每个开集都由基元素覆盖。因此附录 B 适用。
重建 $F(U)$ 时，在每个 $B\subset U$ 的基元素上给一个截面，并要求这些截面
沿基元素的包含关系相容。即使两个基元素的交本身不在基中，也可在交上的每个
基元素上比较，所得到的相容族恰好给出 $F(U)$。

**B.3.** 给定 $P\to K\leftarrow Q$，其中 $P,Q$ profinite，$K$ 紧 Hausdorff。
$P\times_KQ$ 是 $P\times Q$ 中对角线的闭原像，因此本身就是 profinite，
恒等箭头已给一个 profinite 覆盖。若只知道一边的源是 profinite，纤维积仍紧
Hausdorff，可再用定理 5.4 取 profinite 覆盖。

### 附录 C

[返回附录 C](C_sheaves_of_abelian_groups.md#练习)

**C.1.** 给定小图 $F_i$，定义 $F(U)=\varprojlim_i F_i(U)$。
固定覆盖的匹配族由乘积和等化子构成，二者都是极限，因此与这个极限交换。
逐个用 $F_i$ 的层条件可知 $F$ 也满足层条件。

**C.2.** 用 $\underline{\pi}:\underline{\mathbb R}\to\underline{\mathbb R/\mathbb Z}$。
沿两条闭弧的包含可取连续截面，任一测试映射的拉回闭弧覆盖给出局部提升。
目标圆周上的恒等参数没有全局提升，因为其在区间 $[0,1]$ 上的提升
与 $t$ 相差一个恒定整数，而参数端点对应圆周上同一点。[闭弧计算](#紧参数与局部提升)

**C.3.** 对 $b\in B(E)$ 用命题 C.3 取覆盖上的提升 $a_i\in A(E_i)$。
不交并的乘积条件将其组成 $\tilde a\in A(\coprod_i E_i)$。若
$q:\coprod_i E_i\to E$ 是合并后的满射，命题 6.7 给截面 $\sigma$，
而 $f(\tilde a)=q^*b$ 由各分量上的相等推出。于是
$f(\sigma^*\tilde a)=\sigma^*q^*b=b$。

### 附录 E

[返回附录 E](E_sheaf_modules_and_internal_hom.md#练习)

**E.1.** 在每个 $U$ 上，双线性映射
$M(U)\times N(U)\to P(U)$ 唯一因子化经过 $M(U)\otimes_{R(U)}N(U)$。
若最初的双线性映射与限制相容，则沿 $V\to U$ 两种复合在每个纯张量上相等，
因此在线性延拓后相等。反过来，把预层态射沿纯张量映射限制即可。

**E.2.** 对任意层模 $P$，从预层张量到 $P$ 的态射沿层化单位唯一延拓，
这是附录 H 中层化伴随的模版本。结合 E.1，态射的集合就是自然双线性映射族，
故层化仍表示所要求的泛性质。

**E.3.** 乘法作用给出 $R\otimes_R M\to M$，把 $r\otimes m$ 送到 $rm$。
反向映射为 $m\mapsto1\otimes m$。一个复合由单位律为恒等，另一个由平衡关系
$1\otimes rm=r\otimes m$ 在纯张量上为恒等，因此在层化后亦为恒等。

**E.4.** 平坦性保证 $F\otimes_R-$ 保持左端的单射。命题 E.6 给出右正合性，
$F\otimes_R M''$ 是前一箭头的余核。两点合在一起给出张量后的短正合列。

### 附录 F

[返回附录 F](F_nobeling_and_solid_calculations.md#练习)

**F.1.** 对每个 $s\in S$，从纤维中选一个 $t_s$。取补群
$Q=\{g\in C(T,\mathbb Z):g(t_s)=0\text{ 对所有 }s\}$。任意 $g$ 唯一写成
$q^*f+(g-q^*f)$，其中 $f(s)=g(t_s)$。第二项属于 $Q$，
它的基由所有未被选为 $t_s$ 的点的示性函数组成。

**F.2.** 用 $\mathbb Z_p\cong\varprojlim_n\mathbb Z/p^n$。有限商塔按模 $p^n$
逐层拉回。连续整值函数在每点附近的某个模 $p^n$ 同余类上常值，由紧性可取
有限多个这样的同余类覆盖，再选其中最大的 $n$，使函数经过第 $n$ 层。
因此 $C(\mathbb Z_p,\mathbb Z)$ 是这些拉回的滤过并。F.1 给每一步的自由补，
其秩为 $p^{n+1}-p^n$。从 $n=0$ 的常数群起逐步取直和，所得各层分解相容，
取并即得自由群。

**F.3.** 对 $x\in S_n$，在两个延伸 $x0,x1$ 中选 $x0$。F.1 的补由
$x1$ 的示性函数 $e_{x1}$ 生成。把所有函数拉回 $S_3$ 后得到

$$
C(S_3,\mathbb Z)\cong
C(S_1,\mathbb Z)\oplus
\bigoplus_{x\in S_1}\mathbb Z e_{x1}\oplus
\bigoplus_{y\in S_2}\mathbb Z e_{y1}.
$$

三个自由群的秩依次为 $2,2,4$。分解可逐步由在 $y0$ 和 $x0$ 处取值写出。

**F.4.** 取 $S=*$，以 $\{1\}$ 或 $\{-1\}$ 作为 $C(*,\mathbb Z)$ 的自由基。
同一 Dirac 测度对应泛函 $f\mapsto f(*)$，在这两个基上的坐标分别为
$1$ 和 $-1$。测度泛函本身是同一个对象。

### 附录 G

[返回附录 G](G_basic_ext_and_tor_calculations.md#练习)

**G.1.** 零次上同调是
$\ker(\operatorname{Hom}(P_0,A)\to\operatorname{Hom}(P_1,A))$。
因 $M$ 是 $P_1\to P_0$ 的余核，核中的映射恰好唯一经 $M$ 因子化，
所以等于 $\operatorname{Hom}(M,A)$。

**G.2.** 将目标态射经命题 7.3 识别为 $B(E)$ 的截面。在层满射 $A\to B$
下沿覆盖取局部提升，先在覆盖源的余并上组成一项，再沿 Gleason 截面拉回。
返回自由对象的表示式即可得到所求线性提升。[投射提升详解](#3-ed-自由对象投射)

**G.3.** 对 $d:P_1\to P_0$ 预合成，得到

$$
\operatorname{Ext}^1(M,A)=
\operatorname{coker}\!\left(
\operatorname{Hom}(P_0,A)\xrightarrow{d^*}\operatorname{Hom}(P_1,A)
\right).
$$

该分解在次数 $2$ 的项为零，所以所有次数 $1$ 的上链都是循环。

**G.4.** 长度为 $n$ 的投射分解只在次数 $0,\ldots,n$ 有项。
施用 $\operatorname{Hom}(-,A)$ 后，同样只有这些次数，故在 $i>n$ 时上同调为零。

### 附录 H

[返回附录 H](H_exact_sheafification_and_derived_tools.md#练习)

**H.1.** 每个覆盖的匹配族唯一粘合成 $F(U)$ 的元素。粘合与覆盖细化相容，
因为细化上的限制由同一全局截面给出。这给出 $F^+(U)\to F(U)$，与用恒等
覆盖表示全局截面的映射互逆。

**H.2.** 在第二次 plus 中，$s$ 和 $0$ 经某个覆盖 $\{U_i\to U\}$ 的限制相等。
这意味着两者在每个 $F^+(U_i)$ 中相等。展开第一次 plus，对每个 $i$ 再取覆盖
$\{V_{ij}\to U_i\}_j$，使 $s$ 的各次限制与原预层的零截面相同。
复合覆盖 $\{V_{ij}\to U\}_{i,j}$ 即为所求。

**H.3.** 层化伴随与预层 Yoneda 公式给出
$\operatorname{Hom}(\mathbb Z[h_V],A)\cong A(V)$。
对一个非零的层态射 $f:A\to B$，取 $U$ 及 $a\in A(U)$
使 $f_U(a)\ne0$。若骨架代表为 $V$，用同构 $V\to U$ 把 $a$ 拉回到 $V$。
所得截面仍被送到非零截面，因为沿同构取值可逆。因此骨架中那一份自由层已能
检测 $f$。用对应的 $\mathbb Z[h_V]\to A$ 作直和的 $V$ 分量，其余分量取零，
便得到一个 $G\to A$，与 $f$ 复合非零。

**H.4.** 对无同调复形 $A^\bullet$，总张量满足
$\operatorname{Tot}(P^\bullet[n]\otimes_R A^\bullet)
\cong\operatorname{Tot}(P^\bullet\otimes_R A^\bullet)[n]$。
右侧因 K-flat 性且移位保持无同调性而无同调，故 $P^\bullet[n]$ K-flat。

### 附录 I

[返回附录 I](I_horseshoe_and_derived_functor_formalism.md#练习)

**I.1.** 设 $u=g-g'$ 是两个提升链映射之差。次数 $0$ 的 $u_0$ 在
$Q_0\to B$ 下为零。由 $P_0$ 投射沿 $Q_1\twoheadrightarrow\ker(Q_0\to B)$
提升为 $h_0$，使 $d_{Q,1}h_0=u_0$。在次数 $1$，

$$
d_{Q,1}(u_1-h_0d_{P,1})
=u_0d_{P,1}-d_{Q,1}h_0d_{P,1}=0 .
$$

再沿 $Q_2\twoheadrightarrow\ker d_{Q,1}$ 提升为 $h_1$，
得到 $u_1=d_{Q,2}h_1+h_0d_{P,1}$。

**I.2.** 对定理 I.4 的两个短正合行和三条竖直增广使用蛇引理。得到
$0\to K'\to K\to K''\to\operatorname{coker}\varepsilon'_0
\to\operatorname{coker}\varepsilon_0\to\operatorname{coker}\varepsilon''_0\to0$。
两端增广 $\varepsilon'_0$、$\varepsilon''_0$ 都是满射，因而两端余核为零。
从左半列得到核的短正合列，从右半列得到中间增广的余核也为零。

**I.3.** 因 $P_0,P_1$ 投射，两次长正合列给出

$$
\operatorname{Ext}^2(A,B)\cong
\operatorname{Ext}^1(K_1,B)\cong
\operatorname{coker}\bigl(\operatorname{Hom}(P_1,B)\to
\operatorname{Hom}(K_2,B)\bigr).
$$

最后一条箭头沿 $K_2\hookrightarrow P_1$ 预合成。
若 $P_1\to P_0$ 单射，则 $K_2=0$，该余核为零。

**I.4.** 次数 $n$ 的短正合列为 $P'_n$ 入第一分量及向 $P''_n$ 的投影。
第二分量的包含是投影的截面。张量保持这组恒等式，所以该次数仍是分裂短正合列。
任意短正合列则可能失败，例如把
$0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$
与 $\mathbb Z/2$ 张量，数字 $2$ 的映射变为零。将该列视为零次复形即可。

## 紧参数与局部提升

**0.1.** 在整数点连续是自动的。到离散集合 $D$ 的映射 $h:S\to D$ 在
$\infty$ 连续，当且仅当 $h^{-1}(\{h(\infty)\})$ 包含 $\infty$ 的某个邻域。
这等价于序列 $(h(n))_{n\ge1}$ 最终恒等于 $h(\infty)$。

**0.3.** 若有有限覆盖 $K_i\to K$ 上的提升，则每个 $K_i$ 的像在离散实数中紧，
因此有限。联合满射性使 $b(K)$ 成为这些有限像的并，仍有限。反过来，有限
子集 $b(K)\subset\mathbb R$ 带子空间拓扑就是离散空间，连续的
$K\to b(K)$ 复合 $b(K)\hookrightarrow\mathbb R_{\rm disc}$ 给出全局提升。

**4.4.** 取区间 $[0,2/3]$ 和 $[1/3,1]$ 在 $\mathbb R/\mathbb Z$ 中的像。
两条闭弧覆盖整圈，且每个区间在其像上给出连续反函数。任意截面
$b:K\to\mathbb R/\mathbb Z$ 的这些闭弧原像
是有限联合满射覆盖上的紧 Hausdorff 对象，逐个复合闭弧的截面便得到局部提升。
若恒等截面有全局提升 $h:\mathbb R/\mathbb Z\to\mathbb R$，则
$h([t])-t$ 是 $[0,1]$ 上连续的整数值函数，因而为常数。但 $[0]=[1]$，
使这个函数的两个端点值相差 $1$，矛盾。

## 测试站点上的匹配

**5.3.** 条件等价于 $h\circ\operatorname{pr}_1=h\circ\operatorname{pr}_2$
在 $P\times_{[0,1]}P$ 上成立。满足此条件时，纤维上的共同取值给出唯一的
集合映射 $\bar h:[0,1]\to T$。二进满射 $q$ 从紧空间到 Hausdorff 空间，
故为商映射。由 $\bar h\circ q=h$ 连续推出 $\bar h$ 连续。反向由复合直接验证。

**6.4.** 每支与自身的纤维积是它自己，混合纤维积是 $\{\infty\}$。
所以 $F(S)\cong F(S_{\rm e})\times_{F(\{\infty\})}F(S_{\rm o})$，所需相容条件
是两支截面在 $\{\infty\}$ 上的限制相等。

## 解析局部化和仿射推前

**15.2.** $p\in\mathbb Z$ 保证 $|p|\le1$，故 $U(p/1)$ 是整空间。
分母为 $1$，坐标环仍为 $\mathbb Q$，有界环为 $\mathbb Z[p]=\mathbb Z$。
而 $U(1/p)$ 要求 $|p|=1$，把有界环扩大到 $\mathbb Z[1/p]$。

**15.3.** 纤维三角是 $j_!A\to A\to A_\infty\to j_!A[1]$。
$A\to A_\infty$ 是单射，余纤维是集中在次数零的 $A_\infty/A$，
故 $j_!A\simeq (A_\infty/A)[-1]$。

**15.4.** 给定比较同构后，伴随成为
$\operatorname{Hom}(f_*N,M)\cong\operatorname{Hom}(N,f^!M)$。

## 1. Sheaf 条件与 separated 性

**命题。** 若预层 $F$ 满足 sheaf 条件，则 $F$ separated。

**详解。** 设 $\{U_i\to U\}$ 为覆盖，且 $s,t\in F(U)$ 满足

$$
s|_{U_i}=t|_{U_i}
$$

对所有 $i$ 成立。则 $(s|_{U_i})_i$ 与 $(t|_{U_i})_i$ 是同一个匹配族。sheaf 条件给该匹配族的粘合唯一。由于 $s$ 与 $t$ 都是它的粘合，故 $s=t$。

## 2. 可表预层是 sheaf

**命题。** 在 compact Hausdorff 站点上，可表预层

$$
h_T(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,T)
$$

是 sheaf。

**详解。** 对有限联合满射覆盖 $\{S_i\to S\}$，令

$$
q:\coprod_iS_i\to S.
$$

因 $\coprod_iS_i$ 紧且 $S$ Hausdorff，$q$ 是闭满射，故为 quotient map。给定相容族 $f_i:S_i\to T$，它们给出连续映射

$$
f':\coprod_iS_i\to T.
$$

相容性等价于 $f'$ 在 $q$ 的纤维上常值。于是存在唯一集合映射 $f:S\to T$ 使 $fq=f'$。由 quotient 性，$f$ 连续。唯一性由 $q$ 满射得出。

## 3. ED 自由对象投射

**命题。** 若 $E$ 极不连通，则 $\mathbb Z[\underline E]$ 在 $\mathbf{CondAb}$ 中投射。

**详解。** 对 sheaf 满射 $A\to B$，需证明

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)
\to
\operatorname{Hom}(\mathbb Z[\underline E],B)
$$

满射。由自由对象泛性质，这等价于

$$
A(E)\to B(E)
$$

满射。取 $b\in B(E)$。sheaf 满射定义给覆盖 $p:E'\to E$，使 $b|_{E'}$ 可提升到 $A(E')$。Gleason lifting 给截面 $s:E\to E'$。沿 $s$ 拉回该提升，即得 $A(E)$ 中提升。

## 4. Ext 定义独立性

**命题。** Ext 群不依赖投射分解选择。

**详解。** 设 $P_\bullet\to M$ 与 $Q_\bullet\to M$ 为两个投射分解。比较定理给链映射

$$
P_\bullet\to Q_\bullet,\qquad Q_\bullet\to P_\bullet
$$

提升 $\operatorname{id}_M$。复合链映射与恒等链映射链同伦。对目标 $A$ 取 Hom 复形，链同伦等价诱导 cohomology 同构。因此

$$
H^n\operatorname{Hom}(P_\bullet,A)
\cong
H^n\operatorname{Hom}(Q_\bullet,A).
$$

## 5. Tor 长正合列

**命题。** 短正合列

$$
0\to N'\to N\to N''\to0
$$

诱导 Tor 长正合列。

**详解。** 取 $M$ 的 K-flat 或投射分解 $P_\bullet\to M$。逐项张量给短正合列

$$
0\to P_\bullet\otimes N'
\to P_\bullet\otimes N
\to P_\bullet\otimes N''
\to0,
$$

因为 $P_i$ 平坦。短正合复形给同调长正合列，定义同调为 Tor 即得结论。
