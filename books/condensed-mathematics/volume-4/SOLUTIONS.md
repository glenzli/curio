# 第四卷习题解答

作者：Dr. Stochastic Parrot

本卷正文习题按题号排列。需要补查原定义或算例时，各节链接到对应章节。
[全书题解入口与附录答案](../SOLUTIONS.md#卷四)

## 正文习题

### 序章

[返回本章习题](00_preface_and_scope.md#练习)

<div data-mb-solution="v4-0-1-answer" data-mb-for="v4-0-1">

**0.1.** 令 $g=\gcd(m,n)$。写成 $m=gm'$、$n=gn'$ 后，$m\mid nx$
等价于 $m'\mid x$。故 $A(*)[n]$ 由 $m'$ 的类生成，阶为 $g$。
乘 $n$ 的像由 $g$ 的类生成，取商得到 $A(*)/nA(*)\cong\mathbb Z/g$。

</div>

<div data-mb-solution="v4-0-2-answer" data-mb-for="v4-0-2">

**0.2.** $\underline{\mathbb Z}$ 投射，所以对两项分解取
$\operatorname{Hom}(-,A)$ 可算 Ext。它又是张量单位，所以平坦，与 $N$ 张量后的复形
可算 Tor。张量的右正合性将零次同调识别为 $\underline{\mathbb Z/n}\otimes N$。

</div>

<div data-mb-solution="v4-0-3-answer" data-mb-for="v4-0-3">

**0.3.** 令 $c_0$ 为趋于零的实数列组成的空间，赋予范数
$\|x\|_\infty=\sup_n|x_n|$。令 $c_{00}$ 为只有有限个非零项的数列组成的子空间，
带同一个范数。两项复形取连续包含 $c_{00}\hookrightarrow c_0$。
截掉 $x\in c_0$ 的第 $N$ 项之后的尾部，所得截断 $x^{(N)}$ 满足
$\|x-x^{(N)}\|_\infty=\sup_{n>N}|x_n|\to0$，故 $\overline{c_{00}}=c_0$。
代数余核 $c_0/c_{00}$ 中，$(1/n)_{n\ge1}$ 的类非零，因为它有无限多个非零项。
取 Hausdorff 拓扑余核时要除去像的闭包，因而 $c_0/\overline{c_{00}}=0$。

</div>

### 第一章

[返回本章习题](01_formalized_condensed_mathematics.md#练习)

<div data-mb-solution="v4-1-1-answer" data-mb-for="v4-1-1">

**1.1.** 对相容的 $(f_0,f_1)$，把粘合所得 $f$ 限制到 $U_0,U_1$，分别恢复
$(f_0(0),f_0(1))$ 和 $(f_1(1),f_1(2))$。从 $f$ 出发先限制再粘合，在 $0,1,2$
各点所得值仍都是原来的值。因此两个复合分别为恒等。

</div>

<div data-mb-solution="v4-1-2-answer" data-mb-for="v4-1-2">

**1.2.** 只有一个以空集为指标的局部截面族，也没有任何交上的相容式。
因此 $\operatorname{Match}_F(\varnothing)\cong *$，层条件使 $F(0)\to *$ 为双射。

</div>

<div data-mb-solution="v4-1-3-answer" data-mb-for="v4-1-3">

**1.3.** 第一步，从有限族紧 Hausdorff 空间得到紧 Hausdorff 余并
$V=\coprod_iS_i$，紧性用到分支数有限。第二步，覆盖给出连续满射 $q:V\to S$。
$V$ 的闭集紧，其像在 Hausdorff 空间 $S$ 中闭，所以 $q$ 为商映射。第三步，
把匹配族组装成连续函数 $u:V\to T$；自身和混合交叠保证它在每条纤维上常值，故
定义出唯一的集合映射 $f:S\to T$。最后对开集 $O\subseteq T$，由
$q^{-1}(f^{-1}(O))=u^{-1}(O)$ 开以及商拓扑的定义，得 $f^{-1}(O)$ 开。

</div>

### 第二章

[返回本章习题](02_site_and_sheaf_computations.md#练习)

<div data-mb-solution="v4-2-1-answer" data-mb-for="v4-2-1">

**2.1.** 指标 $i,j,k$ 取 $0,1,2$，允许重复。
$C^0=\prod_i F(U_i)$、$C^1=\prod_{i,j}F(U_{ij})$、$C^2=\prod_{i,j,k}F(U_{ijk})$。
在对应交对象上取限制后，$(d^0s)_{ij}=s_j-s_i$，
$(d^1t)_{ijk}=t_{jk}-t_{ik}+t_{ij}$。

</div>

<div data-mb-solution="v4-2-2-answer" data-mb-for="v4-2-2">

**2.2.** 紧性给出有限余并的紧性，每个闭集的像于是紧。目标 Hausdorff 使这些紧像闭，
因此联合满射是闭满射。最后在商拓扑中检验因子连续，只需复合连续。

</div>

<div data-mb-solution="v4-2-3-answer" data-mb-for="v4-2-3">

**2.3.** 设两个匹配族在 $\widetilde H(U)$ 中的粘合分别为 $s,t$。
对共同细化中的每个 $P_\lambda\to U$，选它到原来两个覆盖成员的分解。
$s|_{P_\lambda}$ 与 $t|_{P_\lambda}$ 分别是原匹配族沿这两个分解拉回的截面，
都属于 $\widetilde H(P_\lambda)=H(P_\lambda)$。题设给出这两个限制相等。
因为 $\{P_\lambda\to U\}$ 仍覆盖 $U$，同一匹配族在层 $\widetilde H$ 中只有一个
粘合，所以 $s=t$。

</div>

<div data-mb-solution="v4-2-4-answer" data-mb-for="v4-2-4">

**2.4.** $V\times_U V$ 的元素为 $(a,a),(a,b),(b,a),(b,b),(c,c)$。
改值后二投影上的值都为零，$V\times_UW$ 的唯一坐标也相等。$W\to U$ 是单态射，
故它的自身交叠条件自动成立。全局函数在 $0,1,2$ 都为零。

</div>

### 第三章

[返回本章习题](03_ext_tor_computation_templates.md#练习)

<div data-mb-solution="v4-3-1-answer" data-mb-for="v4-3-1">

**3.1.** 有限 $S$ 的自由对象是 $|S|$ 份 $\mathbb Z[\underline *]$ 的直和。
点极不连通，故每一份投射，有限直和也投射。可用集中在零次的分解计算，所有正次
Ext 都为零。

</div>

<div data-mb-solution="v4-3-2-answer" data-mb-for="v4-3-2">

**3.2.** 设 $d:P_1\hookrightarrow P_0$，以 $\phi:P_1\to A$ 代表
$\operatorname{Ext}^1(M,A)$ 的一个类。取
$E=\operatorname{coker}\big(P_1\xrightarrow{(\phi,-d)}A\oplus P_0\big)$。
由于 $d$ 单射，$A\to E$ 单射，而进一步模掉 $A$ 后得到 $P_0/d(P_1)=M$。
若把 $\phi$ 改为 $\phi+u d$，由 $(a,p)\mapsto(a-u(p),p)$ 诱导等价的扩张。
在所得扩张中，$P_0\to E$ 可取 $p\mapsto[(0,p)]$。其沿 $d$ 的复合为
$x\mapsto[(\phi(x),0)]$，所以恢复了余核中的代表 $\phi$。反过来，对任意扩张
$0\to A\to E'\to M\to0$，投射性允许把 $P_0\to M$ 提升到 $E'$。这条提升在
$P_1$ 上的限制落入 $A$，因而给出一个 $\phi$。由 $A\oplus P_0\to E'$ 导出的
$E\to E'$ 在两端是恒等，故为等价的扩张。

</div>

<div data-mb-solution="v4-3-3-answer" data-mb-for="v4-3-3">

**3.3.** 若分解最后一项是 $P_n$，Hom 复形在次数 $i>n$ 为零，
故在这些次数的上同调为零。

</div>

### 第四章

[返回本章习题](04_solid_tensor_examples.md#练习)

<div data-mb-solution="v4-4-1-answer" data-mb-for="v4-4-1">

**4.1.** 两个有限集合给有限自由对象，张量把 $[s]\otimes[t]$ 送到 $[(s,t)]$。
这是基的双射。有限自由对象为张量平坦，因而没有高次导出项。

</div>

<div data-mb-solution="v4-4-2-answer" data-mb-for="v4-4-2">

**4.2.** 在有限商 $S_i,T_j$ 上，测度权 $a_s,b_t$ 的外积权是 $a_sb_t$。
沿一对商映射推前，把每个纤维上的权相加。积纤维上的和等于两个纤维和的乘积，
所以所有外积权相容。solid 张量公式把这个有限层运算识别为相应测度对象上的态射。

</div>

<div data-mb-solution="v4-4-3-answer" data-mb-for="v4-4-3">

**4.3.** 两份测度的第一层权重分别为 $(2,-1)$ 与 $(0,1)$。外积矩阵按先 $0$
后 $1$ 的顺序为

$$
\begin{pmatrix}0&2\\0&-1\end{pmatrix}.
$$

遗忘第一个坐标时按列求和，得到 $(0,1)$，正是根柱的质量 $1$ 乘第二份测度的第一层。
第一份测度在第 $m$ 层的每个右子柱上都取 $-1$，所以至少有 $2^{m-1}$ 个非零柱集。
有限个 Dirac 测度的线性组合在任一层的非零柱集数至多为所用点数，故无法产生这份测度。

</div>

<div data-mb-solution="v4-4-4-answer" data-mb-for="v4-4-4">

**4.4.** 左侧每个元素是有限和 $\sum_j a_j\otimes q_j$，故其所有坐标都被某个正整数
$D$ 乘成整数。序列 $(1/n)_{n\ge1}$ 若有这个性质，就要求每个 $n$ 整除 $D$。

</div>

### 第五章

[返回本章习题](05_analytic_ring_examples.md#练习)

<div data-mb-solution="v4-5-1-answer" data-mb-for="v4-5-1">

**5.1.** 对 Dirac 余纤维三角取 $R\underline{\operatorname{Hom}}_A(-,C)$。
第一变量反变，所以得到纤维列
$R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)\to
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)\to
R\underline{\operatorname{Hom}}_A(A[\underline S],C)$。
末箭头等价当且仅当第一项为零。

</div>

<div data-mb-solution="v4-5-2-answer" data-mb-for="v4-5-2">

**5.2.** $\delta_\infty(\mathbf1)=\delta_n(\mathbf1)=1$。
$\delta_\infty(e_k)=0$，而 $\delta_n(e_k)=1$ 当 $k=n$、其余为 $0$。
所以有限 Dirac 和的第二分量有限支撑。反过来，给定这样的 $(b_n)$，
$a\delta_\infty+\sum_n b_n(\delta_n-\delta_\infty)$ 在 $\mathbf1$ 上取值 $a$，
在各 $e_k$ 上取值 $b_k$。按 §5.3，自由凝聚群在单点正是这些有限和的群，
故 Dirac 映射在单点的像是 $\mathbb Z\times\bigoplus_n\mathbb Z$。

</div>

<div data-mb-solution="v4-5-3-answer" data-mb-for="v4-5-3">

**5.3.** 对父柱 $x$ 的系数 $a_x$，给两个子柱系数 $a_x-b_x,b_x$，
其中 $b_x\in\mathbb Z_p$ 可任取。转移映射把两个系数相加，恰为 $a_x$。
因此取不同的 $b_x$ 得到不同的提升。

</div>

<div data-mb-solution="v4-5-4-answer" data-mb-for="v4-5-4">

**5.4.** 5.5 节的普通张量只产生第二坐标有统一分母的序列。
第一坐标 $0$ 对这项限制没有影响，故与 4.4 同样取 $n>D$ 就得到矛盾。

</div>

<div data-mb-solution="v4-5-5-answer" data-mb-for="v4-5-5">

**5.5.** 一方面，定义 $\operatorname{Spa}(A,A^+)$ 的点时，需要指定在哪些元素上
赋值不超过 $1$。另一方面，有理局部化的有界子环是
$A^+[f_1/g,\ldots,f_r/g]$ 在 $A[1/g]$ 中的整闭包。
这两项都需要给定 $A^+$。

</div>

### 第六章

[返回本章习题](06_liquid_functional_analysis_examples.md#练习)

<div data-mb-solution="v4-6-1-answer" data-mb-for="v4-6-1">

**6.1.** Banach 完备化在给定范数下补入 Cauchy 列的极限。Liquidification 则是
到满足 Dirac 延拓性质的凝聚模范畴的反射左伴随，所用结构是指定的测度对象。

</div>

<div data-mb-solution="v4-6-2-answer" data-mb-for="v4-6-2">

**6.2.** 对每个 profinite $S$，沿 Dirac 映射限制得到
$\operatorname{Hom}_{\underline{\mathbb R}}(\mathcal M_{<p}[S],V)\to V(S)$。
这个映射为同构就是相应实模的判别式。源端使用的是整个测度对象，目标端是
$S$ 参数的截面。

</div>

<div data-mb-solution="v4-6-3-answer" data-mb-for="v4-6-3">

**6.3.** 在全纯坐标中，$\bar\partial$ 是对系数取一阶偏导再与 $d\bar z_j$ 楔积。
对一个坐标紧集，输出的 $m$ 阶导数由输入至多 $m+1$ 阶导数控制。
因此与连续参数族复合仍连续，给凝聚态射。要比较第 $q$ 次上同调，还须验证
$\operatorname{im}\bar\partial^{q-1}$ 在第 $q$ 项闭。

</div>

<div data-mb-solution="v4-6-4-answer" data-mb-for="v4-6-4">

**6.4.** 逆极限是相容元组组成的子空间，带从乘积继承的拓扑。
给定逐坐标连续的相容族，逐点对应唯一相容元组，并由各投影连续推出它组成连续映射。
反方向对 $S\to V$ 逐个复合投影。

</div>

<div data-mb-solution="v4-6-5-answer" data-mb-for="v4-6-5">

**6.5.** 若 $s$ 是连续截面，每个参数族 $f:S\to W$ 的提升是 $s\circ f$，
且 $qsf=f$。这里仅用了复合连续和截面恒等式。凝聚化的 $q$ 自身仍为群态射。

</div>

<div data-mb-solution="v4-6-6-answer" data-mb-for="v4-6-6">

**6.6.** 取 $\|g\|_m=\max_{0\le j\le m}\sup_{x\in[0,1]}|g^{(j)}(x)|$。
由区间长度为 $1$ 得 $\|Ig\|_0\le\|g\|_0$。当 $j\ge1$，
$(Ig)^{(j)}=g^{(j-1)}$，故 $\|Ig\|_m\le\|g\|_{m-1}$ 对 $m\ge1$ 成立。

</div>

<div data-mb-solution="v4-6-7-answer" data-mb-for="v4-6-7">

**6.7.** 常值 $y=(1/n)_{n\ge1}$ 在任何非空测试对象上都无法提升到 $\ell^1$，
所以凝聚态射不是满射。凝聚余核在单点上的值等于代数余核 $c_0/\ell^1$，
因为在单点取值正合。一般测试对象上它是逐对象余核的层化。Hausdorff 拓扑余核
则用 $\ell^1$ 的闭包，因有限支撑序列在 $c_0$ 中稠密而为零。

</div>

### 第七章

[返回本章习题](07_pro_etale_and_condensed.md#练习)

<div data-mb-solution="v4-7-1-answer" data-mb-for="v4-7-1">

**7.1.** 非空交只有 $X_i\times_{U_I}X_i\cong X$，其中 $i=0,1,2$。
两投影都为恒等，其余交取值为单点，故任意三元组都匹配。
逆映射把三元组送到按三分支唯一粘合的截面。

</div>

<div data-mb-solution="v4-7-2-answer" data-mb-for="v4-7-2">

**7.2.** 设 $\alpha:F\to G$，且 $\alpha(x)=\alpha(y)$ 在 $G(U)$ 中成立。
取基对象覆盖 $P_i\to U$。在每个 $P_i$ 上，单射性给出 $x|_{P_i}=y|_{P_i}$，
源层的分离性给出 $x=y$。

</div>

<div data-mb-solution="v4-7-3-answer" data-mb-for="v4-7-3">

**7.3.** 设覆盖 $p:V\to P$ 的截面为 $s$，前四项为
$F(P)\to F(V)\to F(V\times_P V)\to F(V\times_P V\times_P V)$。
在纤维积的坐标写法中令 $z=s(p(v))$，同一元组的各坐标有相同底点。
对 $f\in F(V)$，$h^1d^0f$ 在坐标 $v$ 处是 $f(v)-f(z)$，而
$d^{-1}h^0f$ 是 $f(z)$。对 $t\in F(V\times_PV)$，在坐标 $(v,w)$ 处有

$$
(h^2d^1t)(v,w)=t(v,w)-t(z,w)+t(z,v),
\qquad
(d^0h^1t)(v,w)=t(z,w)-t(z,v).
$$

相加得到 $t(v,w)$。这些坐标式表示沿相应纤维积态射拉回截面。

</div>

<div data-mb-solution="v4-7-4-answer" data-mb-for="v4-7-4">

**7.4.** 给 $k$ 离散拓扑。$f:S\to k$ 连续当且仅当在 $\infty$ 的某个邻域取值
恒为 $f(\infty)$，即 $f(n)$ 最终常值。令 $S_N$ 将 $n>N$ 与 $\infty$ 合成一个点，
任何这样的 $f$ 都来自某个 $k^{S_N}$。进入 $k^{S_{N+1}}$ 时把尾值复制到新分出的
点和新尾点，故余极限正是所求函数环。

</div>

<div data-mb-solution="v4-7-5-answer" data-mb-for="v4-7-5">

**7.5.** 等化子由
$G(U_S)\to\prod_{i=0}^1 G(U_{P_i})\rightrightarrows
\prod_{i,j=0}^1 G(U_{P_i\times_SP_j})$ 给出。对交的比较识别最后一项中的对象为
$U_{P_i}\times_{U_S}U_{P_j}$，此时两条箭头正是几何覆盖的两投影所诱导的限制。

</div>

<div data-mb-solution="v4-7-6-answer" data-mb-for="v4-7-6">

**7.6.** Wolf 对 coherent 概形 $X$ 的超完备 pro-étale $\infty$-topos 给出与
$\operatorname{Gal}(X)$ 的连续 pyknotic 表示之间的等价。右侧要随 $X$ 指定
Galois 范畴及连续性数据，左侧要使用空间值超完备层。两项正是题中等式所缺的结构。

</div>

### 第八章

[返回本章习题](08_catalogue_and_open_problems.md#练习)

<div data-mb-solution="v4-8-1-answer" data-mb-for="v4-8-1">

**8.1.** 非空目标的满射各重纤维积都非空，故 Čech 图是以 $K$ 为值的常值图。
指标范畴 $\Delta$ 有终对象 $[0]$，其 nerve 可缩，所以 totalization 等于 $K$，
比较映射是常值锥给出的等价。单满射 $\varnothing\to\varnothing$ 和空覆盖都逐层
取零，比较映射也是等价。对两个单点覆盖两点空间，
每一层仅两个全对角纤维积非空，面映射与退化映射在这两个坐标上都是恒等。
所以 totalization 是 $K\times K$，而比较态射是对角 $K\to K\times K$。
它在 $\pi_0$ 上是 $\mathbb Z\to\mathbb Z^2$ 的对角映射，因而不是等价。

</div>

<div data-mb-solution="v4-8-2-answer" data-mb-for="v4-8-2">

**8.2.** $6x\equiv0\pmod{15}$ 当且仅当 $5\mid x$，故核为 $\{0,5,10\}$。
把 $x=0,1,2,3,4$ 代入得 $0,6,12,3,9$，其余值以 $5$ 为周期重复。
所以像是模 $15$ 的所有 $3$ 的倍数，按模 $3$ 取余给出余核 $\mathbb Z/3$。
核和余核分别落在全局映射谱的 $0,-1$ 次，以及相对张量谱的 $1,0$ 次。
全局映射谱的这两个同伦群都是 $\mathbb Z/3$。相对张量谱的这两个同伦层都是
$\underline{\mathbb Z/3}$，各自在单点的值为 $\mathbb Z/3$。

</div>

<div data-mb-solution="v4-8-3-answer" data-mb-for="v4-8-3">

**8.3.** 对 $HB\xrightarrow{n}HB\to C$ 取同伦层。$HB$ 只有零次同伦层 $B$，
故长正合列只剩 $0\to\pi_1C\to B\xrightarrow{n}B\to\pi_0C\to0$。
这给出两个可能非零的次数和各自的核或余核。

</div>

<div data-mb-solution="v4-8-4-answer" data-mb-for="v4-8-4">

**8.4.** $\overline T(L_1E)\simeq L_2TE$。由命题 8.5.1，$L_2T$ 把源局部等价
送到等价，尤其是局部化单位 $E\to L_1E$。给定 $L_1E\simeq L_1E'$，
对这个等价及两个单位应用 $L_2T$，就得到
$L_2TE\simeq L_2T(L_1E)\simeq L_2T(L_1E')\simeq L_2TE'$。

</div>

<div data-mb-solution="v4-8-5-answer" data-mb-for="v4-8-5">

**8.5.** 前三层分别对单下标、二元组和三元组取乘积。含不同下标的交为空且
$E(\varnothing)=0$，所有全对角交均为 $X$，限制为恒等。删除零因子后整个图为
$\prod_{i\in I}E(X)$ 的常值图，故其 totalization 就是这个乘积。

</div>

<div data-mb-solution="v4-8-6-answer" data-mb-for="v4-8-6">

**8.6.** 因为 $K$ 只在同伦次数零非平凡，纤维长正合列给出

$$
\pi_{-1}\operatorname{fib}(K^2\to K^4)
\cong\mathbb Z^4/\{(0,x,-x,0):x\in\mathbb Z\}
\xrightarrow{\sim}\mathbb Z^3.
$$

最后的同构送 $(u_{00},u_{01},u_{10},u_{11})$ 到
$(u_{00},u_{11},u_{01}+u_{10})$。下一条微分为
$(d^1u)_{ijk}=u_{jk}-u_{ik}+u_{ij}$，在 $000$、$111$、$010$ 上分别取值
$u_{00}$、$u_{11}$、$u_{10}-u_{00}+u_{01}$。故余循环必须形如
$(0,x,-x,0)$。这样的向量是 $d^0(0,x)$，也由 $d^1d^0=0$ 确知它满足所有三元组的
条件。于是 $\ker d^1=\operatorname{im}d^0$，次数 $1$ 的 Čech 上同调为零。

</div>

## 凝聚谱的零对象检测

由[第八章推论 8.1.4](08_catalogue_and_open_problems.md)，限制到极不连通测试对象可
恢复超完备凝聚谱。该模型中 $(\pi_n E)(P)=\pi_n(E(P))$。若所有同伦层都为零，
每个 $E(P)$ 都为零，由比较等价得到 $E\simeq0$。

## 附录 E

[返回附录 E 习题](E_current_directions_pyknotic_and_homotopy.md#练习)

**E.1.** 固定同一紧 Hausdorff 测试站点。取值为 0-截断空间的预层等价于集合值
预层。若它满足超下降，取普通覆盖的 Čech nerve，离散空间的同伦极限由集合极限
计算，因此得到集合值层。反过来，取一个集合值层及一个 hypercover。
零层给出覆盖，第一层覆盖其二重交。由层的分离性，在第一层上相同的两支限制
在整个二重交上已经相同，故零层数据可唯一粘合。

这里第 $0$、$1$ 层的匹配数据确实给出整个余单纯集合的极限元素。
相容的零层数据沿任一顶点 $[0]\to[n]$ 给出第 $n$ 层的元素。
两个顶点可以通过同一条边 $[1]\to[n]$ 比较，而匹配条件正说两个端点拉回相等。
因此第 $n$ 层的元素与所选顶点无关，也沿所有余单纯箭头相容。
这就证明了超下降。离散化与取底层集合逐对象互逆，在态射上也互逆。

**E.2.** 写 $U_{i_0\ldots i_q}=U_{i_0}\times_U\cdots\times_U U_{i_q}$。
以可表预层记各项，增广目标为 $h_U$，第 $q$ 层为
$\coprod_{i_0,\ldots,i_q}h_{U_{i_0\ldots i_q}}$，其中 $q=0,1,2,3$。
对应的限制图由 $F(U)$ 出发，四层依次为

$$
\prod_i F(U_i),\qquad
\prod_{i,j}F(U_{ij}),\qquad
\prod_{i,j,k}F(U_{ijk}),\qquad
\prod_{i,j,k,\ell}F(U_{ijk\ell}).
$$

余面来自纤维积中删去一个坐标的投影，余退化来自重复一个坐标的对角映射。
两种映射都沿相应的站点箭头反向取限制。

**E.3.** 谱值预层逐对象构造零对象与纤维。对任一覆盖，Čech 极限与纤维交换，
所以两个层之间态射的纤维仍为层。同样，逐对象悬挂与环路是互逆的保极限等价，
因此都保持层条件。有限积可由零映射 $X\to\Sigma Y$ 的纤维得到
$X\times Y$，余纤维可由纤维悬挂得到。于是这些有限极限和有限余极限都由
稳定的预层范畴继承，拉回方块与推出方块等价。

**E.4.** 阿贝尔群值层忘却到集合仍是层，因为阿贝尔群的极限由集合极限配上逐点
群运算构成。反过来，离散空间值层上的交换群结构恰给逐对象的普通阿贝尔群运算，
各限制保持这些运算。用 E.1 的离散化比较即得到等价。

## 附录 F

[返回附录 F 习题](F_formal_proof_obligations_for_condensed_basics.md#练习)

**F.1.** “分离”说的是 $F(U)\to\prod_i F(U_i)$ 为单射。“粘合”说的是每个
在交叠上相容的局部族都在它的像中。预层的函子性保证全局截面的限制相容，故两条
合起来就是 $F(U)$ 到匹配族集合的双射。

**F.2.** 对连续满射 $q:K\to H$，若 $K$ 紧且 $H$ Hausdorff，则任一闭集
$C\subseteq K$ 的像紧且闭。若 $q^{-1}(W)$ 开，则 $H\setminus W$ 是闭集
$K\setminus q^{-1}(W)$ 的像，因而 $W$ 开。这正是商拓扑的判据。

**F.3.** 设 $F$ 是阿贝尔群值预层，$x\in F(U)$。$x$ 在 $aF(U)$ 中为零，
当且仅当有覆盖 $\{U_i\to U\}$ 使 $x|_{U_i}=0$ 在 $F(U_i)$ 中成立。正向先用
$aF=(F^+)^+$ 的等价关系，在覆盖上把 $x$ 的像与 $F^+$ 中的零比较，再在每个覆盖项
上按同一规则细化，直到两限制在 $F$ 中相等。复合两层覆盖即可。反向由 $aF$ 的
分离性直接推出。

**F.4.** 对两个投射分解，比较定理给提升恒等的链映射。两个提升的复合与恒等链同伦，
因为复合与恒等提升的是同一个增广对象上的态射。施加 $\operatorname{Hom}(-,A)$
后，两个比较映射反向，链同伦仍给出上链同伦，所以诱导互逆的上同调映射。
换用另一组比较映射时，每一条仍与原来的比较映射链同伦，因此上同调同构与选择无关。
[第三章的比较证明](03_ext_tor_computation_templates.md#31-ext-的定义和合法性)

## 附录 G

[返回附录 G 习题](G_condensed_spectra_and_pyknotic_interfaces.md#练习)

**G.1.** 对覆盖 $\{U_i\to U\}$，阿贝尔群值层把 $A(U)$ 识别为
$\prod_i A(U_i)\rightrightarrows \prod_{i,j}A(U_i\times_U U_j)$ 的等化子。
谱值层要取包括全部余面和余退化在内的 Čech 图的极限。在第八章的两点覆盖中，
单独一对余面箭头的同伦等化子有 $\pi_{-1}\cong\mathbb Z^3$。覆盖的截面
收缩了整个增广 Čech 图，整条图的极限因此为 $H\mathbb Z$。
[两点覆盖计算](08_catalogue_and_open_problems.md#81-从等化子到-hyperdescent)

**G.2.** 设 $E\to E'$ 是谱值层的态射，令 $F(U)=\operatorname{fib}(E(U)\to E'(U))$。
在任一 Čech 图上，因为纤维和 totalization 都是极限，$F$ 的 totalization 等于
两个原 totalization 之间的纤维，正是 $F(U)$。

**G.3.** 在固定测试层级的超完备情形，先限制到极不连通对象 $P$。这是等价的
函子模型，且 $\pi_n(E(P))=(\pi_nE)(P)$。各次数为零时，谱 $E(P)$ 为零，故
整个受限函子为零，由比较等价得到 $E\simeq0$。

**G.4.** 先固定可展示、稳定的对称幺半模范畴，要求张量在每个变量保持余极限。
写明谱值系数环 $R$、一个小测试族，以及各 Dirac 映射
$R[\underline S]\to\mathcal M[S]$ 所在的模范畴。

然后记各余纤维为 $K_S$。以 $\operatorname{Map}(K_S,X)\simeq0$ 对每个 $S$
成立为局部对象的判据。可展示稳定局部化给出反射 $L$，其核是由 $K_S$ 生成的
局部化子范畴 $\mathcal K$。

最后核对 $D\otimes K_S\in\mathcal K$ 对每个 $D$ 和 $S$ 成立。张量保持余极限和
余纤维，所以这一检查推广到 $\mathcal K$ 的全部对象。局部等价的余纤维在
$\mathcal K$ 中，因而张量保持局部等价，局部范畴中的张量可定义为 $L(X\otimes Y)$。
[卷二附录 C 的幺半下降](../volume-2/C_bousfield_localization_formalism.md#c3-幺半结构的下降)
