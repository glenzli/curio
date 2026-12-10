# 第二卷练习答案与教师手册补充

作者：Glen Li 和 GPT 6.2 Sol

## 使用说明

正文习题按章和原题号排列。后文继续讨论关键推导，并给出主定理包和证明模块的答案。
[全书题解索引](../SOLUTIONS.md)

## 正文习题

### 序章

[返回本章习题](00_preface_and_scope.md#练习)

<div data-mb-solution="v2-0-1-answer" data-mb-for="v2-0-1">

**0.1.** 对每个 profinite 测试空间 $S$，沿 Dirac 映射预合成所得的箭头

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z^\square[S],M)
\longrightarrow
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],M)
\cong M(S)
$$

必须是同构。这一心脏层判别要求每个 $S$ 上的截面唯一延拓到整值测度对象。
[第一卷第十二章](../volume-1/12_solid_abelian_groups.md)

</div>

<div data-mb-solution="v2-0-2-answer" data-mb-for="v2-0-2">

**0.2.** $\mathbb Z^\square[S]$ 是自由阿贝尔群 $C(S,\mathbb Z)$ 的凝聚对偶。
选定 $C(S,\mathbb Z)$ 的基 $(b_i)_{i\in I}$ 后，对偶元素才写成各坐标
$(\varphi(b_i))_{i\in I}$。例如把基向量 $b_1$ 换成 $-b_1$，第一坐标便反号。

</div>

<div data-mb-solution="v2-0-3-answer" data-mb-for="v2-0-3">

**0.3.** 普通张量 $M\otimes N$ 代表 $\mathbf{CondAb}$ 中的双线性映射。
心脏层 solid 张量是 $(M\otimes N)^\square$。派生 solid 张量在环境导出范畴先取
$M\otimes_{\mathbb Z}^{L}N$，再施加 $L^\square$。S26 Theorem 6.2 给出这个
派生张量与心脏层张量的总左导出之间的比较。

</div>

### 第一章

[返回本章习题](01_solid_derived_categories.md#练习)

<div data-mb-solution="v2-1-1-answer" data-mb-for="v2-1-1">

**1.1.** 对 $\mathbb Z[\underline S]\to\mathbb Z^\square[S]\to K_S$
应用第一变量反变的 $R\operatorname{Hom}(-,C)$。定义 1.1 中限制箭头的纤维
是 $R\operatorname{Hom}(K_S,C)$，故限制箭头为等价恰当纤维为零。

</div>

<div data-mb-solution="v2-1-2-answer" data-mb-for="v2-1-2">

**1.2.** 有限离散 $S$ 的每点对应一个开闭单点。整值测度由这些单点的权重决定，
Dirac 测度依次给出标准基，所以
$\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ 是同构，$K_S\simeq0$。
空集时两端均为零。

</div>

<div data-mb-solution="v2-1-3-answer" data-mb-for="v2-1-3">

**1.3.** 对每个 $S$，
$R\operatorname{Hom}(K_S,C[n])\simeq R\operatorname{Hom}(K_S,C)[n]$。
若 $C$ solid，右侧为零，命题 1.4 即给出 $C[n]$ solid。

</div>

<div data-mb-solution="v2-1-4-answer" data-mb-for="v2-1-4">

**1.4.** 把 $M$ 视为次数零的复形。对每个 solid 复形 $C$，沿单位
$M[0]\to L^\square(M[0])$ 预合成，得到
$\operatorname{Map}(L^\square(M[0]),C)\simeq\operatorname{Map}(M[0],C)$。
因此每个 $M[0]\to C$ 都经单位分解，分解的空间可缩。若在心脏中做这项构造，
相应的单位是 $M\to M^\square$，对每个 solid 阿贝尔群 $N$ 得到
$\operatorname{Hom}(M^\square,N)\cong\operatorname{Hom}(M,N)$。

</div>

### 第二章

[返回本章习题](02_solid_rings_and_modules.md#练习)

<div data-mb-solution="v2-2-1-answer" data-mb-for="v2-2-1">

**2.1.** 由 1.2，两个有限测试空间上的测度对象分别是以 $S,T$ 为基的有限自由
凝聚群。它们是张量单位 $\underline{\mathbb Z}$ 的有限直和，
所以它们的普通派生张量是按 $S\times T$ 指标取的单位直和，集中在次数零。
这个有限直和本身 solid，固化单位是等价。乘法公式在标准基上的值为
$[s]\otimes[t]\mapsto[(s,t)]$。

</div>

<div data-mb-solution="v2-2-2-answer" data-mb-for="v2-2-2">

**2.2.** 令 $\mu:R\otimes^\square R\to R$ 为乘法，$\alpha$ 为
$(R\otimes^\square R)\otimes^\square R\to R\otimes^\square(R\otimes^\square R)$
的结合约束。结合律图要求从前一对象到 $R$ 的两个复合相同。

$$
\mu\circ(\mu\otimes^\square\operatorname{id})
=\mu\circ(\operatorname{id}\otimes^\square\mu)\circ\alpha .
$$

</div>

<div data-mb-solution="v2-2-3-answer" data-mb-for="v2-2-3">

**2.3.** 取 $I=J=\mathbb N$。坐标映射把有限张量和 $\sum_{k=1}^r a_k\otimes b_k$
送到矩阵 $\sum_{k=1}^r((a_k)_i(b_k)_j)_{i,j}$。它的所有列在
$\mathbb Q^{\mathbb N}$ 中都落在由 $a_1,\ldots,a_r$ 张成的子空间。
无限单位矩阵的列线性无关，故它不在像中。该计算也检验普通凝聚张量到 solid
张量的单位。[第一卷例 13.4A](../volume-1/13_solid_tensor_products.md)

</div>

<div data-mb-solution="v2-2-4-answer" data-mb-for="v2-2-4">

**2.4.** 给 $\mathbb Z$ 赋 $p$ 进拓扑。到完备 Hausdorff $p$ 进拓扑环的连续环
同态将 $p$ 进 Cauchy 列送到 Cauchy 列。同一 $\mathbb Z_p$ 元素的两组近似
之差趋于零，因此取像的极限给出唯一连续延拓。solidification 使用另一个泛性质：
每个到 solid 凝聚阿贝尔群的态射都沿单位 $M\to M^\square$ 唯一分解。
例 2.8 中 $M=\underline{\mathbb Z}$ 已经 solid，而 $p$ 进完备化给出
$\underline{\mathbb Z_p}$。

</div>

### 第三章

[返回本章习题](03_analytic_rings_formal_conditions.md#练习)

<div data-mb-solution="v2-3-1-answer" data-mb-for="v2-3-1">

**3.1.** 空族的乘积是 $A$-模范畴的终对象，即零模。把定义 3.1 中的有限不交并
条件用在空族，得到 $\mathcal M[\varnothing]\cong0$。

</div>

<div data-mb-solution="v2-3-2-answer" data-mb-for="v2-3-2">

**3.2.** 对 $A[\underline S]\to\mathcal M[S]\to K_S^{\mathcal M}$ 应用
$R\underline{\operatorname{Hom}}_A(-,C)$。在凝聚阿贝尔群导出范畴中，
$R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)$ 是限制箭头的纤维。
稳定性给出纤维为零与限制箭头为等价的等价性。这里的 Hom 是内部导出 Hom。

</div>

<div data-mb-solution="v2-3-3-answer" data-mb-for="v2-3-3">

**3.3.** 单个 $\mathcal M[T][0]$ 只是定义 3.3 的一种输入。完整检验还包括任意
集合指标的直和和带相容微分的非负同调复形。两个导出 Hom 在第二变量正合，
所以有限直和与有限余纤维可以逐步处理。无限直和和无界复形还需要说明比较映射
如何与相应的极限或余极限交换。单项检验本身未给出这种交换性。

</div>

<div data-mb-solution="v2-3-4-answer" data-mb-for="v2-3-4">

**3.4.** S26 Theorem 5.8(i) 说明 solid 对象在凝聚阿贝尔群中对直和、核和余核
封闭，并识别 $\mathbb Z[\underline S]$ 的固化为 $\mathbb Z^\square[S]$。
因此定义 3.3 的待测复形各项 solid，上同调也 solid。Theorem 5.8(ii)
识别这样的复形为 $D(\mathbf{Solid})$ 的对象，同讲义 Corollary 6.1(iv)
进一步给出公理所要求的内部导出 Hom 等价。
[Scholze 原讲义](https://arxiv.org/abs/2605.03658v1)

</div>

<div data-mb-solution="v2-3-5-answer" data-mb-for="v2-3-5">

**3.5.** $\mathcal M[S]$ 与 $\mathcal M[T]$ 是心脏中的投射生成元。
如果用心脏张量作总左导出，它们自身已是零次的投射分解，计算结果集中在次数零。
而稳定张量在这对对象上的值由 §4.4 给出，为
$L_{(A,\mathcal M)}A[\underline{S\times T}]$。比较这两种计算时，需检验这个
解析化的高阶同调确实消失，这就是警告 3.6 的条件。

</div>

### 第四章

[返回本章习题](04_analyticization_and_bousfield_localization.md#练习)

<div data-mb-solution="v2-4-1-answer" data-mb-for="v2-4-1">

**4.1.** 令 $Q=\operatorname{cofib}(C\to LC)$。对局部对象 $N$，泛性质
4.4 把 $R\operatorname{Hom}_A(LC,N)\to R\operatorname{Hom}_A(C,N)$
识别为等价。取其纤维，即得 $R\operatorname{Hom}_A(Q,N)\simeq0$。

</div>

<div data-mb-solution="v2-4-2-answer" data-mb-for="v2-4-2">

**4.2.** 对 $(A,\mathcal M)=(\underline{\mathbb Z},\mathbb Z^\square)$，
$K_S^{\mathcal M}$ 就是第一章的
$\operatorname{cofib}(\mathbb Z[\underline S]\to\mathbb Z^\square[S])$。
有限离散 $S$ 时它为零。

</div>

<div data-mb-solution="v2-4-3-answer" data-mb-for="v2-4-3">

**4.3.** 普通派生张量可能离开局部子范畴。取例 2.10 的不同素数 $p,\ell$，
普通张量的 $H^0$ 在单点上含非零纯张量 $1\otimes1$，其 solidification 为零。
若这个普通派生张量已局部，则反射在它上面应为等价，与单点计算矛盾。对一般
局部等价 $a:X\to X'$，令 $K=\operatorname{cofib}(a)$，则
$\operatorname{cofib}(a\otimes_A^L Y)\simeq K\otimes_A^L Y$。
张量理想性保证后一个余纤维经解析化为零。两个变量都可以这样换代表，
因此公式 4.7 给出相容的张量。[张量理想的详解](#2-张量理想与幺半下降)

</div>

<div data-mb-solution="v2-4-4-answer" data-mb-for="v2-4-4">

**4.4.** 两者都以左伴随给出反射。稳定情形可以用一个映射谱或用所有整数移位
的映射空间来检验局部性。心脏层的反射从普通 Hom 出发，只给出次数零对象上的
泛性质。在解析环情形，定理 3.5(4) 识别稳定反射为心脏反射的总左导出。
将 $M$ 放在次数零，可以由 $H^0(LM[0])$ 找回心脏反射。这个计算只确定零次上同调。

</div>

### 第五章

[返回本章习题](05_liquid_vector_spaces.md#练习)

<div data-mb-solution="v2-5-1-answer" data-mb-for="v2-5-1">

**5.1.** 有限 $S$ 自身可作一个有限商。球为
$\{(a_s)_{s\in S}\mid\sum_{s\in S}|a_s|^q\le C\}$。
若 $s\in S$，$\delta_s$ 的 $q$-质量为 $1$，故属于 $C=1$ 的球。

</div>

<div data-mb-solution="v2-5-2-answer" data-mb-for="v2-5-2">

**5.2.** 先用自由伴随把 $V(S)$ 写成
$\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],V)$，
再沿 Dirac 映射预合成，就得到定义 5.2 的延拓判别。若 $V$ 已带凝聚实模
结构，在凝聚实模中沿 $\underline{\mathbb R}[\underline S]\to\mathcal M_{<p}[S]$
预合成，目标同样识别为 $V(S)$。这两处的 Hom 分别在凝聚阿贝尔群与凝聚实模
中计算，定义 5.2 还让 $S$ 遍历全部 profinite 空间。两种判别的等价用定理 5.3(2)。

</div>

<div data-mb-solution="v2-5-3-answer" data-mb-for="v2-5-3">

**5.3.** 设 $s$ 是 $q$ 的连续截面。对连续参数映射 $u:S\to E''$，
$s\circ u$ 已在整个 $S$ 上给出提升，所以可用恒等覆盖。这里允许截面非线性。

</div>

<div data-mb-solution="v2-5-4-answer" data-mb-for="v2-5-4">

**5.4.** 令 $Z^q=\ker d^q$、$B^q=\operatorname{im}d^{q-1}$。
闭值域使 $B^q$ 为 Fréchet 闭子空间，也使商 $Z^q/B^q$ 是 Fréchet 空间。
Fréchet 开映射定理分别应用于
$E^{q-1}\twoheadrightarrow B^q$ 和 $Z^q\twoheadrightarrow Z^q/B^q$。
命题 5.10 为两张开满射给出 profinite 参数提升。第一张满射的凝聚化后接
$\underline{B^q}\hookrightarrow\underline{Z^q}$，给出凝聚像
$\operatorname{im}\underline{d^{q-1}}=\underline{B^q}$。第二张满射的凝聚化
以 $\underline{B^q}$ 为核，故余核为 $\underline{Z^q/B^q}$。

</div>

<div data-mb-solution="v2-5-5-answer" data-mb-for="v2-5-5">

**5.5.** 单点上的目标测度模是 $\underline{\mathbb R}$。S26 Corollary 6.1(iii)
给出 $L^\square(\underline{\mathbb R})\simeq0$，而
$\underline{\mathbb R}\ne0$。它作为凝聚整数模不满足源的解析模条件，所以
底环包含映射不满足解析环态射的判别。

</div>

<div data-mb-solution="v2-5-6-answer" data-mb-for="v2-5-6">

**5.6.** 一个权为 $m$ 的父柱在细分后贡献
$(\theta m)^q+((1-\theta)m)^q=m^q(\theta^q+(1-\theta)^q)$。
初始质量为 $1$，所以第 $n$ 层的 $q$-质量是
$(\theta^q+(1-\theta)^q)^n$。若 $0<\theta<1$，则 $0<q<1$ 给出
$\theta^q>\theta$ 和 $(1-\theta)^q>1-\theta$，因此整层的 $q$-质量逐层按
一个大于 $1$ 的因子增长。$\theta=0$ 或 $1$ 时，各层 $q$-质量恒为 $1$。

</div>

### 第六章

[返回本章习题](06_discrete_huber_pairs_and_analytic_rings.md#练习)

<div data-mb-solution="v2-6-1-answer" data-mb-for="v2-6-1">

**6.1.** 在取值有序群附加零元的记号下，
$|ab|=|a||b|$ 且 $|a+b|\le\max(|a|,|b|)$。还需 $|0|=0$ 与 $|1|=1$。

</div>

<div data-mb-solution="v2-6-2-answer" data-mb-for="v2-6-2">

**6.2.** $|f(x)|\ne0$ 使其在赋值群中可逆。对 $a/f^k$ 的延拓值只能取
$|a(x)|\,|f(x)|^{-k}$，而分式的相等关系和乘法性保证这个值良定。
取 $a=g$、$k=1$ 就得到 $|g(x)|\le|f(x)|$ 恰等价于 $|g(x)/f(x)|\le1$。
后一个式子表达了将 $g/f$ 放入局部有界子环的条件。

</div>

<div data-mb-solution="v2-6-3-answer" data-mb-for="v2-6-3">

**6.3.** 平凡赋值在每个非零整数上取 $1$。归一化 $p$ 进赋值满足
$|p|_p=p^{-1}$，而支撑在 $(p)$ 的赋值经由 $\mathbb Z\to\mathbb F_p$
取值，故 $|p|=0$。三者在整数上都取不超过 $1$ 的值。
通常的 Archimedean 绝对值满足 $|2|=2$，既违反整数有界性也违反
$|1+1|\le\max(|1|,|1|)$。

</div>

<div data-mb-solution="v2-6-4-answer" data-mb-for="v2-6-4">

**6.4.** 两个局部单位在交集上都限制为单位。选交上的恒等识别，
由定理 6.5 的范畴值下降和附录 Y 的二开覆盖计算，粘合所得对象是全局单位。

加法群序列中，两个箭头可取 $n\mapsto(n,n)$ 和 $(x,y)\mapsto y-x$。
若 $x=y$，这个公共有理数的既约分母只能同时为 $2$ 的幂和 $3$ 的幂，
所以它是整数。若要求把 $n/(2^a3^b)$ 写成限制之差，选整数 $u,v$ 使
$u2^a+v3^b=1$，则

$$
\frac{n}{2^a3^b}=\frac{nu}{3^b}-\left(-\frac{nv}{2^a}\right).
$$

这给出满射性。范畴值下降还要恢复对象之间的映射空间。

</div>

### 第七章

[返回本章习题](07_coherent_duality_and_f_shriek.md#练习)

<div data-mb-solution="v2-7-1-answer" data-mb-for="v2-7-1">

**7.1.** 在第七章的几何设定下，proper 时 S26 Proposition 9.6 使比较开嵌入
$j$ 成为同构。$j_!$ 于是是恒等，$f_!$ 退化为推前 $f_*$。
对仿射直线，拟相干层的普通仿射推前集中在次数零，得到 $\mathbb Z[T]$。
例 7.3 的紧支撑推前由次数 $0,1$ 的两项复形
$\mathbb Z[T]\to\mathbb Z((T^{-1}))$ 计算。该映射是单射，所以只有次数 $1$
的上同调非零，等于它的凝聚余核。[S26 Proposition 9.6](https://arxiv.org/html/2605.03658v1)

</div>

<div data-mb-solution="v2-7-2-answer" data-mb-for="v2-7-2">

**7.2.** $M$ 是基底 $\mathbb Z^\square$ 上的模。沿
$\mathbb Z^\square\to A^\square$ 取解析环派生换底，所得 $f^*M$ 是
$A^\square$-模，可以与 $N$ 作 $\otimes_{A^\square}^L$。再施加 $f_!$ 后
两侧都落在 $D(\mathbb Z^\square)$。

</div>

<div data-mb-solution="v2-7-3-answer" data-mb-for="v2-7-3">

**7.3.** $T$ 在相对解析图表中可以满足 $|T|>1$。例如令
$T\mapsto\ell^{-1}\in\mathbb Q_\ell$，所得点在有理开集 $|T|\le1$ 的外部。
例 7.3 用变量 $T^{-1}$ 表示无穷远。单点取值正合，因而可在普通阿贝尔群中
计算该商的单点截面。每个 Laurent 级数只有有限多个非负 $T$ 幂，减去这些
多项式项后，余类由
$T^{-1}\mathbb Z[[T^{-1}]]$ 中的唯一元素表示。

</div>

<div data-mb-solution="v2-7-4-answer" data-mb-for="v2-7-4">

**7.4.** 取素数 $p$。在次数 $-1,0$ 放置
$[\underline{\mathbb Z}\xrightarrow{p}\underline{\mathbb Z}]$，
这是 $\underline{\mathbb Z/p}$ 的 solid 投射分解。与 $\underline{\mathbb Z/p}$
作 solid 张量后，乘 $p$ 的微分成为零。因此次数 $-1$、$0$ 的上同调各为
$\underline{\mathbb Z/p}$。只取心脏张量只保留后者，漏掉了第一个 Tor 项。

</div>

### 第八章

[返回本章习题](08_complex_geometry_language.md#练习)

<div data-mb-solution="v2-8-1-answer" data-mb-for="v2-8-1">

**8.1.** 复向量空间的线性对偶正合，因此左侧 $H^{-i}$ 为
$H^i(X,\mathcal F)^\vee$。移位满足 $H^{-i}(C[n])=H^{n-i}(C)$，
而 $R\Gamma(X,R\mathcal Hom_X(\mathcal F,\omega_X))$ 计算全局导出 Hom。
因此右侧取 $-i$ 次上同调给出全局
$\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X)$。

</div>

<div data-mb-solution="v2-8-2-answer" data-mb-for="v2-8-2">

**8.2.** 取每个非负上同调次数各有一份 $\mathbb C$、微分为零的复形。
各次上同调有限维，但在任意大的次数都有非零上同调。域上的 perfect 复形可用
有界的有限维向量空间复形表示，所以这个对象不 perfect。

</div>

<div data-mb-solution="v2-8-3-answer" data-mb-for="v2-8-3">

**8.3.** 在以 $z$ 为中心坐标的曲线邻域内，点支撑层的自由分解为
$0\to\mathcal O_X\xrightarrow{z}\mathcal O_X\to\mathbb C_x\to0$。
对前两项取 $\mathcal Hom_X(-,\omega_X)$，方向反转，得到次数 $0,1$ 的复形
$\omega_X\xrightarrow{z}\omega_X$。在点 $x$ 的局部环中，$z$ 是非零因子且
$\omega_X$ 秩一自由，所以乘 $z$ 为单射，余核 $\omega_X/z\omega_X$ 在该点一维。
在邻域内其余点 $z$ 可逆，余核为零，因此只留下次数 $1$ 的点支撑上同调层。

</div>

<div data-mb-solution="v2-8-4-answer" data-mb-for="v2-8-4">

**8.4.** CS26 GAGA 从 proper 有限型 $\mathbb C$-概形及其解析化出发，
比较两侧的伪相干复形范畴。Hodge 版本 Riemann–Roch 从紧复流形之间的
全纯映射与源上的 perfect 复形出发。前一构造的输入包括解析化。
[CS26 原讲义](https://arxiv.org/abs/2605.11731v1)

</div>

## 基础附录习题

### 附录 B

**B.1.** 两侧的标准基通过 $[s]\otimes[t]\mapsto[(s,t)]$ 一一对应。
若某个集合为空，两个自由群张量及右侧都为零。

**B.2.** 对 $I=J=\mathbb N$，考虑坐标映射
$(\prod_I\mathbb Z)\otimes(\prod_J\mathbb Z)\to\prod_{I\times J}\mathbb Z$。
一个元素写成有限个纯张量的和，因此输出矩阵的各列都落在
$\mathbb Q^{\mathbb N}$ 的同一个有限维子空间。无限单位矩阵的列线性无关，
所以它不在像中。[正文 2.3](#第二章)

**B.3.** 令 $L:D(A)\to D(A,\mathcal M)$ 为解析化。对交换的 $A$，先把
$C,D\in D(A,\mathcal M)$ 忘却到 $D(A)$，在那里取 $C\otimes_A^LD$，
再由 $L$ 送回解析范畴。对 $M\in D(A)$，$LM$ 在解析范畴，单位
$M\to LM$ 则在 $D(A)$ 书写。

**B.4.** 若 $M\in D(\mathbb Z^\square)$、$N\in D(A^\square)$，
则 $f^*M\otimes_{A^\square}^LN$ 在 $D(A^\square)$，由 $f_!$ 送回
$D(\mathbb Z^\square)$。投影公式右边的两个张量因子本来就都在后一个范畴。

### 附录 E

**E.1.** 若箭头 $f$ 是箭头 $g$ 的 retract，则对局部对象 $Z$，自然性使
$\operatorname{Map}(f,Z)$ 成为 $\operatorname{Map}(g,Z)$ 的 retract。
若后者为等价，其逆与 retract 的包含及投影复合给出前者的逆。

**E.2.** 在稳定范畴中，$\operatorname{cofib}(X\to Y)$ 是
$Y\sqcup_X 0$。左伴随 $L$ 保持零对象及该推出，故
$L\operatorname{cofib}(X\to Y)\simeq\operatorname{cofib}(LX\to LY)$。

**E.3.** 把 solid 环 $A$ 及其模 $M,N$ 沿包含函子视为环境范畴中的代数与模。
$L^\square$ 是保小余极限的对称幺半函子，命题 E.9 将环境范畴中的双边 bar 图
送到 $L^\square A$ 上的双边 bar 图，再取几何实现即得

$$
L^\square(M\otimes_A^L N)
\simeq L^\square M\otimes^{L,\square}_{L^\square A} L^\square N.
$$

反射的余单位给出 $L^\square A\simeq A$、$L^\square M\simeq M$ 与
$L^\square N\simeq N$，这些等价保留代数和模结构。代回即得所求公式。

**E.4.** 用 $D(k)$ 中的复形组成 $\mathbb Z/2$-分次对象，张量的分次相加。
取只保留偶次分量的反射 $L(M_0,M_1)=(M_0,0)$。若 $N=(0,k)$，则
$LN=0$，而 $N\otimes N=(k,0)$ 在反射后仍非零。因此核对张量不封闭。

### 附录 F

**F.1.** 伴随自然等价
$\operatorname{Map}_{\mathcal C}(f_!X,Y)\simeq\operatorname{Map}_{\mathcal D}(X,f^!Y)$
把 $\operatorname{id}_{f_!X}$ 送到单位 $X\to f^!f_!X$。取 $X=f^!Y$，
$\operatorname{id}_{f^!Y}$ 的原像为余单位 $f_!f^!Y\to Y$。

**F.2.** 固定生成元 $N$，使投影公式等价的 $M$ 组成全子范畴。两个函子保小余极限，
所以等价在逐项取余极限后仍成立。正合性保证两方向的移位都在其中。
由 F.7 的生成假设，这个全子范畴包含整个 $\mathcal C$。固定所得任意 $M$，
在第二变量作同一论证。

**F.3.** F.9 证明中的五次转换依次使用 $f_!\dashv f^!$、$\mathcal C$ 中的
张量与内部 Hom 伴随、投影公式、$f_!\dashv f^!$、$\mathcal D$ 中的张量与
内部 Hom 伴随。投影公式那一步用的是
$M\otimes f_!N\simeq f_!(f^*M\otimes N)$。

**F.4.** 在 proper 比较给出 $f_!=Rf_*$ 的范围内，把 F.9 中的 $f^!$ 视为
$Rf_*$ 的右伴随。于是公式为
$f^!R\mathcal Hom_Y(M,Y')\simeq R\mathcal Hom_X(Lf^*M,f^!Y')$，
其中 $M,Y'$ 是目标空间 $Y$ 上的对象。

### 附录 G

**G.1.** 零次是 $U_1\sqcup U_2$。由有限余积在拉回下保持，一次是四项
$U_i\times_XU_j$ 的余积，其中 $(i,j)=(1,1),(1,2),(2,1),(2,2)$。
若 $U_i\to X$ 是开嵌入，自交项就是 $U_i$。对于一般箭头，保留全部四项。
有限余积与拉回相容的假设确实用在这里。例如在阿贝尔群中取 $X=0$、
$U_1=U_2=\mathbb Z$，先余积再取一次纤维积得到秩 $4$，四个两两纤维积
的余积却有秩 $8$。

**G.2.** 在每个多重纤维积上任选一个投影来限制已匹配的零次截面。
两种投影都通过相应的二重交，故二重交上的等式保证限制值一致。
限制的函子性给出所有面与退化相容。

**G.3.** 在稳定范畴中 $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$。
若余纤维为零，则对任意对象取映射谱所得的纤维也为零，所以 $f$ 诱导映射谱等价。
由 Yoneda，$f$ 是等价。

**G.4.** $\operatorname{Map}(T,-)$ 可直接作用于 totalization，因为它保极限。
把 $F(U_X^n)$ 放在第一变量时，结构箭头反向，来自各次投影的是
$\operatorname{Map}(F(U_X^n),T)\to\operatorname{Map}(F(X),T)$ 的余锥，
不能用 G.7 的极限论证得到等价。附录 F.9 对内部 Hom 公式的两边
应用 $\operatorname{Map}_{\mathcal D}(N,-)$。中间从 $M\otimes f_!N$ 换到
$f_!(f^*M\otimes N)$，这一步使用投影公式，随后应用伴随得到对偶方向的公式。[附录 F 题解](#附录-f)

### 附录 H

**H.1.** 从有限直和取映射空间等于有限乘积。若每个 $K_i$ 紧，则
$\operatorname{Map}(K_i,-)$ 保滤过余极限。空间的有限乘积与滤过余极限交换，
所以 $\bigoplus_{i=1}^m K_i$ 也紧。

**H.2.** 若 $X\to Y\to Z$ 是余纤维列且 $X,Y\in\mathcal L$，正合性把
$\eta$ 送成两个余纤维列间的交换图。第三条竖箭头等于前两条竖箭头在余纤维
上诱导的映射，故为等价，$Z\in\mathcal L$。

**H.3.** 投影比较的两个函子为
$(M,N)\mapsto f_!(f^*M\otimes N)$ 和 $(M,N)\mapsto M\otimes f_!N$，
它们逐变量正合并保持小余极限。若两组生成元都紧，直接应用 H.8：
先固定第二组中的生成元 $N$，按 H.7 推广到所有 $M$，再固定任意 $M$
按 H.7 推广到所有 $N$。若只有 F.7 的稳定余极限生成假设，两个步骤各自直接用
H.7 的闭包论证，仍能从生成族推广到所有对象。[附录 F 题解](#附录-f)

**H.4.** 设 $k$ 是域，$A=k[\varepsilon]/(\varepsilon^2)$。正合且保持小余极限的
换底函子 $D(k)\to D(A)$，$V\mapsto A\otimes_k^L V$，把 $k$ 送到目标的紧生成元 $A$。
但是 $H^q(A\otimes_k^L V)=A\otimes_k H^q(V)$ 总是自由 $A$-模。
$k=A/(\varepsilon)$ 集中在次数零时，其非零上同调被 $\varepsilon$ 杀掉，故不可能落在本质像。
这也显示本质像未必对目标中的余纤维封闭：本质像内的对象 $A$ 上，
乘 $\varepsilon$ 的余纤维在次数 $-1,0$ 的上同调都同构于 $k$。

### 附录 I

**I.1.** 对 $S=\{a,b\}$，有限不交并同构给
$\mathcal M[S]\cong\mathcal M[*]\oplus\mathcal M[*]$。
由自然性，两个 Dirac 态射分别是单点的 Dirac 态射再接第一个、第二个直和包含。

**I.2.** 取 $A=\underline{\mathbb Z}$，置
$\mathcal M[S]=(\underline{\mathbb Z/p})[\underline S]$，Dirac 线性延拓为模 $p$
化简。I.5 所用的一般集合生成局部化仍提供反射。可是在单点，
$\mathcal M[*]=\underline{\mathbb Z/p}$，乘 $p$ 的两项分解给
$\operatorname{Ext}^1(\mathcal M[*],\mathcal M[*])\cong\mathbb Z/p$，
而 $\operatorname{Ext}^1(A,\mathcal M[*])=0$。
因此 $\mathcal M[*]$ 连局部性都未通过。I.6 在 I.3 的解析公理成立时才识别投射生成元。

**I.3.** 一般测试对象 $T$ 上的派生截面满足

$$
R\Gamma(T,R\underline{\operatorname{Hom}}_A(M,C))
\simeq
R\operatorname{Hom}_A(\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}^L M,C).
$$

这是自由凝聚群代表取截面，再应用内部 Hom 的闭张量伴随。
将 $M$ 分别取作 $\mathcal M[S]$ 与 $A[\underline S]$，I.11 的箭头在 $T$ 上就是

$$
R\operatorname{Hom}_A(\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}^L\mathcal M[S],C)
\longrightarrow R\Gamma(S\times T,C).
$$

这张箭头由 Dirac 态射张量 $\mathbb Z[\underline T]$ 后在导出 Hom 的第一变量中诱导。
右端用到自由凝聚模的平坦性和
$\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}} A[\underline S]\cong
A[\underline{S\times T}]$。在极不连通的 $T$ 上，$R\Gamma(T,-)$ 可直接逐项取值。
只取 $T=*$ 得到全局派生 Hom，而全部极不连通测试对象足以检测内部等价。
[卷一附录 E，命题 E.10](../volume-1/E_sheaf_modules_and_internal_hom.md)

**I.4.** Definition 7.4 对应 I.3，Proposition 7.5 对应 I.6，Warning 7.6
对应 I.7。有理覆盖下降属于 I.8，完整的几何引用见输入 D.7。

### 附录 J

**J.1.** 有限覆盖的余并到被覆盖空间的连续满射是紧到 Hausdorff 的闭映射。
局部函数在两重纤维积上相容，因此它们给出一个集合函数。与商映射复合得到
连续函数，由商拓扑的定义，粘合函数连续。

**J.2.** 令 $T_N$ 在前 $N$ 个坐标上等于 $T$，在其余坐标上为零。
则 $T_N$ 有限秩，且 $\|T-T_N\|=1/(N+1)$，上界由逐坐标估计得到，取
第 $N+1$ 个标准向量达到。有限秩算子的算子范数极限是紧算子。

**J.3.** 附录 J 的对角算子像是 $\ell^2$ 的真稠密子空间。把该代数子空间
延拓为 Hamel 基的一部分，令基向量正交取有限支撑向量上的欧氏范数，则同一
子空间有闭补空间。这个范数不要求完备，同一个代数包含已经可以分别是闭或非闭。

**J.4.** 给 $\Gamma(X,\mathcal A^{0,q}(E))$ 指定光滑 Fréchet 拓扑，忘却为
实 Fréchet 空间后用 5.6 得到 $p$-liquid 对象。连续复线性的 $\bar\partial$
经凝聚化给出 liquid 态射，并与由乘 $i$ 给出的复结构相容。
涉及复系数时，张量和内部 Hom 需在所选复系数范畴中计算。

**J.5.** 固定 $0<p\le1$。逐项是 Fréchet 空间就能由推论 5.6 得到 $p$-liquid
对象，微分连续线性使这些对象组成复形。要在次数 $q$ 比较上同调，再检验
$B^q=\operatorname{im}d^{q-1}$ 在 $Z^q=\ker d^q$ 中闭。
这样 $B^q$ 和 $Z^q/B^q$ 都是 Fréchet 空间，推论 5.11 可分别用于
$E^{q-1}\twoheadrightarrow B^q$ 和 $Z^q\twoheadrightarrow Z^q/B^q$，
识别凝聚像与凝聚余核。[正文 5.4](#第五章)

### 附录 K

**K.1.** 若 $X$ 局部，对任意局部等价 $a:U\to V$，张量理想性使 $a\otimes Y$
仍为局部等价。因此
$\operatorname{Map}(V\otimes Y,X)\to\operatorname{Map}(U\otimes Y,X)$
是等价。用闭伴随改写两端，就得到 $\mathcal Hom(Y,X)$ 的局部性。

**K.2.** 复形 $M$ 在有理化核中，等价于所有 $H^i(M)$ 为挠群。
因为有理化是平坦换底，
$(M\otimes_{\mathbb Z}^L N)_\mathbb Q\simeq
M_\mathbb Q\otimes_\mathbb Q^L N_\mathbb Q$。
若 $M_\mathbb Q=0$，右侧为零。这个等价也给出了 K.10 的单位底环特例。

**K.3.** 用 E.4 的 $\mathbb Z/2$-分次反射。$0\to N$ 是局部等价，
但 $0\to N\otimes N$ 经反射仍为 $0\to(k,0)$。所以普通张量的结果经过
$L$ 以后仍依赖所选代表。[附录 E 题解](#附录-e)

**K.4.** 对有限 profinite $S$，$K_S=0$，所以 K.11 在这些 $S$ 上只检验
$0\otimes^L X=0$。这些余纤维生成的局部化子范畴为零。
但对 $S_0=\mathbb N\cup\{\infty\}$，第一章例 1.11 的无限支撑测度在
$K_{S_0}$ 中给出非零类。故有限测试没有覆盖全部生成余纤维，
无法用 W.1 的生成元判别推出 K.11。[正文 1.7](#第一章)

### 附录 L

**L.1.** 对每个 $s:A\to B$，用全部 $s[n]$ 检验 $Z$，等价于
从 $K_s=\operatorname{cofib}(s)$ 到 $Z$ 的映射谱为零。由于
$\operatorname{map}(-,Z)$ 将小余极限变成极限、余纤维列变成纤维列，
消失性扩展到 $K_s$ 生成的整个核。每个局部等价的余纤维都在核中，
对其映射谱取纤维即可得到 O.10 中的局部性判别。
取 $Z=\mathcal Hom(X,Y)$ 时，闭伴随把每项检验化为对 $s[n]\otimes X$
使用 $\operatorname{Map}(-,Y)$。张量理想性使 $s[n]\otimes X$ 仍为局部等价，
因而 $Y$ 局部就保证检验成立。

**L.2.** adjunction 给
$R\operatorname{Hom}_\mathbb Q(M_\mathbb Q,N_\mathbb Q)
\simeq R\operatorname{Hom}_\mathbb Z(M,N_\mathbb Q)$，
后者以第二变量的作用带 $\mathbb Q$-结构。若 $M$ perfect，可用
$M^\vee\otimes_{\mathbb Z}^L-$ 计算它，故进一步等于
$R\operatorname{Hom}_\mathbb Z(M,N)\otimes_{\mathbb Z}^L\mathbb Q$。

**L.3.** 在 $D(\mathbb Z)$ 取 $M=\bigoplus_{n\ge1}\mathbb Z$。
对从 $N_j=\mathbb Z$ 组成的直和取 Hom，比较映射在零次为
$\bigoplus_j\prod_n\mathbb Z\to\prod_n\bigoplus_j\mathbb Z$。
右侧逐行取第 $n$ 个标准向量，不能写成左侧仅占有限列的元素。
故内部 Hom 不保此直和，而可对偶对象的内部 Hom 会由张量计算并保持小余极限。

**L.4.** 用局部有限秩向量丛的有界复形计算 perfect 复形，逐项对偶并反向移位
给出它的对偶。评价和余评价在局部是有限自由复形的标准映射，满足两条三角恒等式。
这些映射由内部 Hom 组成，可沿局部同构粘合。

### 附录 M

**M.1.** 对余纤维列 $C_1\to C_2\to C_3$，施加
$R\operatorname{Hom}(K_S,-)$ 得到导出 Hom 的余纤维列。
若前两项为零，第三项也为零。对每个 $S$ 使用同一论证。

**M.2.** 由映射空间的泛性质，
$\operatorname{Map}(\operatorname{colim}_i N_i,C)
\simeq\lim_i\operatorname{Map}(N_i,C)$。
同时对所有移位使用该等价，得到映射谱的等价，也得到本附录的
$R\operatorname{Hom}$ 公式。

**M.3.** 核的张量理想性要求每个零化复形与任意复形的派生张量仍被零化。
普通张量的右正合性只控制心脏层的余核，无法判断这些派生对象的局部化。
所需生成元计算见附录 W。

**M.4.** 有限离散空间的测度由有限个单点的权重唯一确定。
Dirac 对象已给出同一组标准基，所以其余纤维为零。[正文 1.2](#第一章)

### 附录 N

**N.1.** 两种括号下的局部张量分别为
$L(L(X\otimes Y)\otimes Z)$ 与 $L(X\otimes L(Y\otimes Z))$。
张量理想性使内层的局部化单位在外层 $L$ 后成为等价。
于是把原范畴的结合约束经 $L$ 传入即可，五边形也随原约束下降。

**N.2.** 给 $M_1,M_2$ 和交上的等价 $\varphi:M_1|_{U_{12}}\simeq
M_2|_{U_{12}}$。对于这两个开嵌入，命题 Y.1a 将完整 Čech 极限改写为
$D(U_1)\times_{D(U_{12})}D(U_2)$。这个拉回在 $\infty$-范畴的范畴中取。

**N.3.** 对一般 Čech 图，次序一给等价，次序二记录复合与所选等价之间的同伦，
随后还要核对这些同伦彼此相容。第一卷的集合值等化子只需验证相等，谱值或范畴值
截断到前两层一般会遗漏信息。[卷四的低阶截断反例](../volume-4/08_catalogue_and_open_problems.md)

**N.4.** 普通层下降固定一个层，用覆盖上的相容截面恢复该层在开集上的值。
解析模范畴的下降用有理开集上的范畴和交叠上的限制函子恢复全局范畴，
因此要恢复对象及其映射空间。这里构造限制函子及其复合相容性要用有理换底。
限制函子保解析张量，则另由解析换底的对称幺半性得到。[附录 Y，定理 Y.6](Y_rational_descent_proof_modules.md)

### 附录 O

**O.1.** 记 $\eta_X:X\to iLX$、$\epsilon_Y:LiY\to Y$ 为单位和余单位。
因为 $i$ 全忠实，$\epsilon_Y$ 是等价。两条三角恒等式
$\epsilon_{LX}\circ L\eta_X\simeq\operatorname{id}_{LX}$ 与
$i\epsilon_Y\circ\eta_{iY}\simeq\operatorname{id}_{iY}$
说明 $L\eta_X$ 和 $\eta_{iY}$ 分别是相应余单位的逆。

**O.2.** 对余纤维列逐项施加 $L$ 仍得余纤维列。若其中任意两项为零，第三项也
为零，所以三个原对象中任意两个属于 $\ker L$ 都推出第三个属于核。

**O.3.** 若 $f:X\to X'$ 对任意局部 $Z$ 诱导映射空间等价，则由伴随，
$Lf$ 在局部范畴中满足 $\operatorname{Map}(LX',Z)\simeq\operatorname{Map}(LX,Z)$，
且等价对所有 $Z$ 自然。余 Yoneda 判别给 $Lf$ 为等价。

**O.4.** 若 $N\in\ker L$ 但 $L(N\otimes X)\ne0$，则 $0\to N$ 的局部等价在
张量 $X$ 后失败。取 E.4 的奇分次对象即可实现这一情形。
[附录 E 题解](#附录-e)

### 附录 P

**P.1.** 取 $E$ 上的完备平移不变度量 $d$，闭子空间记作 $F$。
商度量定义为 $\bar d([x],[y])=\inf_{z\in F}d(x-y-z,0)$。闭性使它分离点，
开球正是原开球的商像，故给出商拓扑。给定商中的 Cauchy 列，先取相邻距离小于
$2^{-j}$ 的子列，再逐次改选代表，使相邻代表在 $d$ 下的距离也小于 $2^{-j}$。
代表列在 $E$ 中收敛，商中的子列及原 Cauchy 列遂收敛到其像。
由于该拓扑仍局部凸，商是 Fréchet 空间。

**P.2.** 若 $u\in\ker d^q$，按 P.5 写
$u=d^{q-1}a+h+(d^q)^*b$。将 $d^qu=0$ 与 $b$ 配对，得到
$\|(d^q)^*b\|^2=0$。所以在核内的分解只余边界和调和部分。连续投影到调和
部分以边界为核，故边界闭，商通过该投影同胚到有限维的 $\mathcal H^q$。

**P.3.** 例 5.13 的对角算子像含所有有限支撑向量，却不含 $(1/n)_{n\ge1}$。
因此商的零点非闭，商拓扑不 Hausdorff。凝聚余核在单点上仍能看见该序列的非零类。

**P.4.** 取紧 Riemann 曲面 $X$ 和全纯向量丛 $E$，记
$V^q=\Gamma(X,\mathcal A_X^{0,q}(E))$、$d^q=\bar\partial_q$。
按 §P.4 逐项检查。

1. $V^0,V^1$ 取光滑 Fréchet 拓扑，其余次数置零。
2. $d^q$ 是连续复线性映射。第五章推论 5.6 给出逐项的 liquid 对象，
   乘 $i$ 与 $d^q$ 交换。
3. 取 $X$ 和 $E$ 的 Hermitian 度量。椭圆 Hodge 定理 P.5 给出闭像、
   有限维 $\mathcal H^q$、连续 Green 算子 $G_q$ 及调和投影 $\pi_q$。
4. 对 $b\in B^q$，有 $\pi_qb=0$ 和 $\Delta_qG_qb=b$。
   将 $\Delta_q$ 展成 $d^{q-1}(d^{q-1})^*+(d^q)^*d^q$，
   两项落在 P.5 分解的不同直和项。因为 $b\in B^q$，
   第一项等于 $b$，所以 $(d^{q-1})^*G_q|_{B^q}$ 是第一张满射的连续截面。
   P.6 识别 $Z^q/B^q$ 与 $\mathcal H^q$，取调和代表给第二张满射的连续截面。
5. 由 P.9，上同调是 $\underline{\mathcal H^q}$。这是有限维实 liquid 对象，
   故由 P.10 是 perfect，并保留乘 $i$ 的复结构。

## 1. 局部对象判别

**命题。** 对反射局部化 $L:\mathcal C\to\mathcal C_{\mathrm{loc}}$，态射 $f:X\to Y$ 为局部等价，当且仅当 $Lf$ 为等价。

**详解。** 若 $Lf$ 为等价，则对任意 local 对象 $Z$，由伴随有

$$
\operatorname{Map}(Y,Z)\simeq\operatorname{Map}(LY,Z)
$$

和

$$
\operatorname{Map}(X,Z)\simeq\operatorname{Map}(LX,Z).
$$

于是 $f$ 对所有 local 对象诱导映射空间等价。反向，取 $Z=LX,LY$，由 Yoneda 判别，$Lf$ 在 local 子范畴中为等价。

## 2. 张量理想与幺半下降

**命题。** 若 $\ker L$ 是张量理想，则局部范畴继承张量积

$$
X\otimes_LY=L(X\otimes Y).
$$

**详解。** 需证明该定义与代表元无关。若 $X\to X'$ 是局部等价，则 cofiber $N\in\ker L$。张量 $Y$ 后 cofiber 为 $N\otimes Y$，由张量理想性仍在 $\ker L$。故

$$
X\otimes Y\to X'\otimes Y
$$

仍为局部等价。对第二变量同理。结合律和交换律由原范畴中的约束经 $L$ 得到。

## 3. Solid 与普通张量积的边界

**问题。** 为什么 solid tensor product 不能由普通张量积逐点计算？

**答案。** 普通张量积不保持无限乘积。例如

$$
(\prod_{n\ge1}\mathbb Z)\otimes\mathbb Q
\to
\prod_{n\ge1}\mathbb Q
$$

不是满射；序列 $(1,1/2,1/3,\ldots)$ 不来自左侧，因为左侧元素有统一分母。solid 对象正是为了控制 profinite 测度对象和无限乘积行为而引入。

## 4. Analytic ring cone 判别

**命题。** $C$ 是 $(A,\mathcal M)$-analytic 对象，当且仅当对所有测试对象 $S$，

$$
R\operatorname{Hom}_A(K_S^\mathcal M,C)\simeq0.
$$

**详解。** $K_S^\mathcal M$ 是 Dirac map

$$
A[\underline S]\to\mathcal M[S]
$$

的 cone。局部对象定义为对所有被杀掉的 cone 正交。正交性用 derived Hom 表达，即上式。

## 5. Liquid 与 Fréchet 闭值域

**命题。** 若 Fréchet 复形在次数 $q$ 有闭像，则其拓扑 cohomology 是 Hausdorff Fréchet 空间。

**详解。** $\ker d^q$ 是 Fréchet 空间 $E^q$ 的闭子空间。若 $\operatorname{im}d^{q-1}$ 在 $\ker d^q$ 中闭，则商

$$
\ker d^q/\operatorname{im}d^{q-1}
$$

是闭子空间商，故 Hausdorff 且完备。若像不闭，商拓扑非 Hausdorff，不能作为 Fredholm/Hodge 理论中的 cohomology 空间。

## 6. Solid 主定理包练习

**Q.1.** Q.3 中的对象类对小余极限封闭。

**答案。** 固定 solid 对象 $M$。若 $N_\alpha$ 都满足 $R\operatorname{Hom}(N_\alpha,M)\simeq0$，则

$$
R\operatorname{Hom}(\operatorname*{colim}_\alpha N_\alpha,M)
\simeq
\operatorname*{lim}_\alpha R\operatorname{Hom}(N_\alpha,M)
\simeq0.
$$

所以该类对小余极限封闭。

**Q.2.** 记 $L=L^\square$，略去局部对象的包含函子。对局部 $X,Y,Z$，
将单位 $X\otimes Y\to L(X\otimes Y)$ 与 $Z$ 张量后局部化，
得到 $L((X\otimes Y)\otimes Z)\to L(L(X\otimes Y)\otimes Z)$。
这箭头由 Q.9 是等价。右括号同理，所以结合约束是下列复合

$$
L(L(X\otimes Y)\otimes Z)
\xleftarrow{\ \sim\ }L((X\otimes Y)\otimes Z)
\xrightarrow{\ L(\alpha)\ }L(X\otimes(Y\otimes Z))
\xrightarrow{\ \sim\ }L(X\otimes L(Y\otimes Z)).
$$

其中 $\alpha$ 为环境范畴的结合约束，复合时取左箭头的逆。
单位的自然性把两条五边形路径都识别为环境范畴中相应路径经 $L$ 得到的映射。

**Q.3.** Q.9 的 cofiber 计算。

**答案。** 若 $f:M\to M'$ 是局部等价，则 $C=\operatorname{cofib}(f)\in\mathcal N_\square$。张量 $N$ 后得到 cofiber sequence

$$
M\otimes N\to M'\otimes N\to C\otimes N.
$$

由张量理想性 $C\otimes N\in\mathcal N_\square$，局部化后为零，所以第一箭头局部化后为等价。

**Q.4.** 有限离散 $S,T$ 上，测度对象是次数零的有限自由凝聚阿贝尔群。
将普通张量的基元素 $[s]\otimes[t]$ 映到 $[(s,t)]$，得到有限自由凝聚群。
该群已 solid，固化单位是等价，故比较式 Q.6 恢复这个基双射。

## 7. Analytic 主定理包练习

**R.1.** 固定 $S$ 并令 $F_S=R\operatorname{Hom}_A(K_S^{\mathcal M},-)$。
这是第二变量上保小极限的正合函子，所以在移位、纤维列和余纤维列中，
从相应的零对象仍得到零对象。若一族对象都被 $F_S$ 送到零，其小极限也被
送到零。若 $C$ 是 $C'$ 的 retract，则 $F_S(C)$ 是 $F_S(C')$ 的 retract，
因而 $F_S(C')\simeq0$ 蕴含 $F_S(C)\simeq0$。对每个 $S$ 应用即得 R.3。

**R.2.** 写 $L=L_{(A,\mathcal M)}$、$i$ 为包含。单位 $A\to iLA$ 与
$X\to iLX$ 都是局部等价。R.5 的张量理想性使两张单位的相对张量在施加 $L$
后成为等价。因此左单位约束是复合

$$
LA\otimes_A^{L,\mathcal M}LX
=
L(iLA\otimes_A^LiLX)
\xleftarrow{\ \sim\ }
L(A\otimes_A^L X)
\xrightarrow{\ \sim\ }
LX.
$$

取左箭头的逆，最后一箭头是原先左单位约束经 $L$ 得到的映射。
右单位同理由 $X\otimes_A^LA\simeq X$ 得到。

**R.3.** 二开 rational cover $X=U\cup V$ 的 descent datum 是对象 $M_U,M_V$，交叠 $U\cap V$ 上的等价

$$
M_U|_{U\cap V}\simeq M_V|_{U\cap V},
$$

已构成沿有限交叠索引的粘合数据。完整 Čech nerve 的极限与该索引的极限
等价，见命题 Y.1a。

**R.4.** 设 $P$ 是覆盖指标的非空子集组成的有限偏序，记 $M_I=M|_{U_I}$。
用 Y.1a 对 Čech 极限换索引。局部限制作为左伴随保持滤过余极限，
每个 $M_I$ 紧，且 $P$ 的 nerve 只有有限个非退化单形。于是对滤过图 $(N_j)$，

$$
\begin{aligned}
\operatorname{Map}(M,\operatorname*{colim}_j N_j)
&\simeq \lim_{I\in P}\operatorname{Map}(M_I,\operatorname*{colim}_j N_j|_{U_I})\\
&\simeq \lim_{I\in P}\operatorname*{colim}_j\operatorname{Map}(M_I,N_j|_{U_I})\\
&\simeq \operatorname*{colim}_j\lim_{I\in P}\operatorname{Map}(M_I,N_j|_{U_I})\\
&\simeq \operatorname*{colim}_j\operatorname{Map}(M,N_j).
\end{aligned}
$$

倒数第二步使用空间中的滤过余极限与有限极限交换。

## 8. Liquid 主定理包练习

**S.1.** 取 $V\cong\mathbb R^n$ 的线性同胚。凝聚化保持有限乘积，
所以 $\underline V\cong\underline{\mathbb R}^{\oplus n}$。
定理 5.3 第 4 项在单点给出紧投射对象
$P=\mathcal M_{<p}[*]\cong\underline{\mathbb R}$。
投射性给出 $H^qR\operatorname{Hom}(P,C)\cong\operatorname{Hom}(P,H^q(C))$。
由 5.3 同一项，$\operatorname{Hom}(P,-)$ 与滤过余极限交换，
而滤过余极限在这个阿贝尔范畴中正合。因此 $P$ 在导出范畴中也紧。
$P$ 是 liquid 张量的单位，有限直和的对偶由各项对偶的直和给出，
且有限直和的单位本身就是 perfect。

**S.2.** 命题 P.9 所用的拓扑短正合列是

$$
0\to\operatorname{im}d^{q-1}\to\ker d^q\to H^q_{\mathrm{top}}(E^\bullet)\to0.
$$

对 $E^{q-1}\twoheadrightarrow\operatorname{im}d^{q-1}$ 与
$\ker d^q\twoheadrightarrow H^q_{\mathrm{top}}(E^\bullet)$，闭值域保证
目标都是 Fréchet 空间。推论 5.11 给相应凝聚满态射，分别识别凝聚像与余核，
从而得到上同调比较。

**S.3.** 例 J.4 的 $T:\ell^2\to\ell^2$ 有非闭像。取两项复形，后一项的拓扑
上同调是非 Hausdorff 的商，故 S.8 的闭值域条件失败。

**S.4.** 若两个相关满射各有连续截面，则每个参数族分别与对应截面复合，
即可在原 profinite 测试对象上提升。

## 9. 统一闭包练习

**T.1.** T.3 的第 4 项依赖 R.9：analytic 张量定义为 ordinary tensor 后 analyticization，因此 analyticization 与张量相容来自 analytic kernel 的张量理想性。

**T.2.** 闭值域使边界子空间和拓扑上同调都是 Fréchet 空间。于是两张满射均由
开映射定理及命题 5.10 给出 profinite 提升，分别识别凝聚化后的像和余核。

**T.3.** 取第三卷定义 3.9 的公式

$$
R\Gamma_{\mathrm{Dol},p}(X,E)=
\underline{\Gamma(X,\mathcal A_X^{0,\bullet}(E))}.
$$

对紧复流形 $X$ 和全纯向量丛 $E$，T.3 第 6 项给逐项凝聚化的环境
$D(\mathbf{Liquid}_p)$ 及由乘 $i$ 得到的复结构。
用 Hodge–Fredholm 输入检验闭像后，第 7 项把左侧上同调识别为经典拓扑
上同调的凝聚化。第 8 项在调和代表有限维时给出各次上同调的 perfect 性。
[第三卷第三章，定义 3.9](../volume-3/03_dolbeault_complexes_and_liquid_modules.md)

**T.4.** 后续定义和证明已经调用这三套结构。例如第三卷定义 3.9
用 liquid 实现定义全局 Dolbeault 模型，再用两张 Fréchet 满射比较上同调。
第四卷第四章的测度张量在 solid 派生范畴中计算，第五章的带分母测度需要区分
普通换底与解析换底。这些定义和运算以 T.3 的对象、张量和正合性为前置。
[第三卷第三章](../volume-3/03_dolbeault_complexes_and_liquid_modules.md) ·
[第四卷第四章](../volume-4/04_solid_tensor_examples.md) ·
[第四卷第五章](../volume-4/05_analytic_ring_examples.md)

## 10. Solidification 反射存在性练习

**V.1.** 局部对象对 retract 封闭。

**答案。** 若 $X$ 是 $Y$ 的 retract，存在 $i:X\to Y$ 和 $r:Y\to X$，且 $r i=\operatorname{id}_X$。对任意 $K_f$，

$$
R\operatorname{Hom}(K_f,X)
$$

是 $R\operatorname{Hom}(K_f,Y)$ 的 retract。若后者为零，则其 retract 也为零，因此 $X$ 局部。

**V.2.** 在稳定范畴中，$f$ 被局部化为等价当且仅当 $\operatorname{cofib}(f)$ 被局部化为零。

**答案。** 对 cofiber sequence

$$
X\to Y\to \operatorname{cofib}(f)
$$

应用 exact functor $L$。在稳定范畴中，$Lf$ 为等价当且仅当其 cofiber 为零，而该 cofiber 正是 $L(\operatorname{cofib}(f))$。

**V.3.** 必须固定 profinite 空间小骨架的原因。

**答案。** 输入定理 K.2 要求待倒置的态射构成集合。固定测试宇宙并取小骨架，
即可得到一组 Dirac 到测度模的态射。取全部整数移位仍为一组态射。

**V.4.** V.9 不足以推出 solid tensor product。

**答案。** V.9 只给出反射局部化和 exact 左伴随。要把

$$
L^\square(M\otimes^LN)
$$

做成局部范畴上的张量积，还需要 kernel 对张量封闭。否则替换 $M$ 为局部等价对象时，张量 $N$ 后可能不再是局部等价。

## 11. Solid 核张量理想性练习

**W.1.** $\mathcal A_X$ 对 cofiber 封闭。

**答案。** 若 $M'\to M\to M''$ 是 cofiber sequence，且 $M'\otimes X$ 与 $M\otimes X$ 在 $\mathcal N$ 中，则

$$
M'\otimes X\to M\otimes X\to M''\otimes X
$$

仍是 cofiber sequence。因为 $\mathcal N$ 是 localizing subcategory，对 cofiber 封闭，故 $M''\otimes X\in\mathcal N$。

**W.2.** 设 $A$ 是凝聚阿贝尔群。给一张内部双线性映射
$\mathbb Z[\underline S]\times\mathbb Z[\underline T]\to A$，沿两边的自由生成元
限制，得到凝聚集合态射 $\underline S\times\underline T\to A$。
反向先逐个测试对象双线性延拓到自由阿贝尔预层，再用层化泛性质得到
原凝聚群之间的双线性映射。这两步互逆。由于
$\underline S\times\underline T=\underline{S\times T}$，同一个函子
由 $\mathbb Z[\underline{S\times T}]$ 表示，故给出所求张量同构。

**W.3.** Nöbeling 自由基把 $\mathbb Z^\square[S]$ 写成整数单位的乘积。
即使第二因子像 W.4 一样自由，普通张量也不能直接移入无限乘积。
例如在普通阿贝尔群中，令 $B=\bigoplus_{n\ge1}\mathbb Z e_n$，则

$$
(\prod_{i\ge1}\mathbb Z)\otimes B
\cong\bigoplus_{n\ge1}\prod_{i\ge1}\mathbb Z
\longrightarrow
\prod_{i\ge1} B
$$

的像要求所有行合起来只用到有限多个 $e_n$。第 $i$ 行为 $e_i$ 的元素
就在右侧且不在像中。这个障碍出现在试图逐坐标计算
$\mathbb Z^\square[S]\otimes^L\mathbb Z[\underline T]$ 的步骤。
W.4 需要在 $L^\square$ 后证明兼容 Dirac 态射的测度比较。

**W.4.** W.3 给出生成族 $\mathbb Z[\underline T]$，W.4 给出测度比较，
附录 V 的 V.6 与 V.11 给出 $\ker L^\square=\mathcal N_\square$。
具体地，局部化 $K_S\otimes^L\mathbb Z[\underline T]$ 的定义余纤维列。
自由对象张量的乘积公式识别第一项，W.4 识别第二项。
由 W.4 的 Dirac 相容性，局部化后前两项之间的箭头是
$\mathbb Z^\square[S\times T]$ 的恒等，故余纤维为零。
W.2 在第二变量扩到全部 $X$，W.1 再在第一变量扩到全部 $N\in\mathcal N_\square$。
这正是 Q.5。[附录 V](V_solidification_reflection_proof.md)

## 12. Analytic localization 练习

**X.1.** 证明 X.2。

**答案。** 对 cofiber sequence

$$
A[\underline S]\to\mathcal M[S]\to K_S^{\mathcal M}
$$

取全局派生 Hom $R\operatorname{Hom}_A(-,C)$，得到
$D(\mathbf{Ab})$ 中的 fiber sequence。映射

$$
R\operatorname{Hom}_A(\mathcal M[S],C)
\to R\operatorname{Hom}_A(A[\underline S],C)
$$

是等价，当且仅当其 fiber
$R\operatorname{Hom}_A(K_S^{\mathcal M},C)$ 为零。检验该等价可用两端
映射空间的全部整数移位，这正是定义 V.1 对 $\Sigma_{\mathcal M}$ 的要求。

**X.2.** analytic 张量代表元无关。

**答案。** 若 $M\to M'$ 是 analytic 局部等价，其 cofiber $N$ 属于 kernel。若 kernel 是张量理想，则 $N\otimes_A^LX$ 仍在 kernel 中，所以

$$
M\otimes_A^LX\to M'\otimes_A^LX
$$

局部化后为等价。第二变量同理。

**X.3.** 取凝聚环 $A=\underline{\mathbb Z}$，并令
$\mathcal M[S]=\mathbb Z^\square[S]$。每个测试对象 $S$ 的
$A[\underline S]\to\mathcal M[S]$ 都是固化的 Dirac 态射，于是

$$
K_S^{\mathcal M}
=\operatorname{cofib}(\mathbb Z[\underline S]\xrightarrow{\delta_S}\mathbb Z^\square[S])
=K_S.
$$

**X.4.** pre-analytic datum 给出 Dirac 态射及由它们定义的反射局部范畴。
要讨论有理下降，还需先给出有理开集、各开集的解析环和限制函子。
随后要验证交叠对应交换的两次局部化，并且整组限制联合检测零对象，
才能用 Y.4 的有限极限粘合。前一组数据本身没有提供这些结构和验证。
[几何输入 Y.5](Y_rational_descent_proof_modules.md)

## 13. Rational descent 练习

**Y.1.** 二开覆盖的 descent datum。

**答案。** 对 $X=U\cup V$，一个 datum 包含 $M_U\in D(U)$、$M_V\in D(V)$，以及交叠上的等价

$$
\varphi:M_U|_{U\cap V}\simeq M_V|_{U\cap V}.
$$

由命题 Y.1a，这等价于完整 Čech 下降数据。

**Y.2.** 对任意 $\infty$-范畴 $\mathcal C$，
$\operatorname{Map}_{\mathcal C}(M,N)$ 是箭头范畴取最大子群胚后，
源和目标映射在 $(M,N)$ 处的纤维。箭头范畴
$\operatorname{Fun}(\Delta^1,-)$ 和取最大子群胚都保持极限，
而取纤维也是极限。因此

$$
\operatorname{Map}_{\operatorname{Tot}\mathcal C^\bullet}(M,N)
\simeq
\operatorname{Tot}\operatorname{Map}_{\mathcal C^\bullet}(M^\bullet,N^\bullet).
$$

Y.2 的假设恰好说对全局对象的每一对，限制诱导该映射空间的等价，
所以限制函子全忠实。

**Y.3.** 用全忠实忘却把给定的 $M_U,M_V,M_{U\cap V}$ 放进 $D(X)$。
交叠等价把 $L_{U\cap V}M_U,L_{U\cap V}M_V$ 都识别为 $M_{U\cap V}$，
于是局部化单位给出两条到 $M_{U\cap V}$ 的箭头。取全局拉回
$P=M_U\times_{M_{U\cap V}}M_V$。

$L_U$ 正合，故保这个拉回。它固定 $M_U$ 和 $M_{U\cap V}$，
并将 $M_V\to M_{U\cap V}$ 送成等价，所以 $L_UP\simeq M_U$。
同理 $L_VP\simeq M_V$，在交叠上恢复给定等价。
若从全局 $M$ 的限制族构造 $P$，比较箭头 $M\to P$ 在施加 $L_U,L_V$ 后
都是等价。因此其余纤维的两次局部化都为零。联合检测只在这一步将余纤维
判为零，遂有 $M\simeq P$。

**Y.4.** 普通集合值层下降恢复固定层的截面，兼容条件是两种交叠限制相等。
有理覆盖上的解析模范畴下降把 $D(X)$ 恢复为交叠图的极限。
对象是带相容等价的局部对象族，映射空间由这些对象之间的局部映射空间取极限。
这里使用交叠局部化相容和联合零检测。限制函子保解析张量是 Y.6 的另一结论，
由解析换底的对称幺半性给出。

## 14. Liquid realization 练习

**Z.1.** 第一卷第五章的比较允许在 $\mathbf{ProFin}_\kappa$ 上检验凝聚层的
满态射。在这个站点上，松弛到覆盖后的可提升性是层满态射的刻画。将源与目标截面
写成连续参数族，条件恰为 Z.5。对阿贝尔群层，凝聚余核为零也由同一个局部提升
判别给出。

**Z.2.** 取实 $\ell^2$ 的单位球面上一列稠密点 $(u_n)_{n\ge1}$。定义
$Q:\ell^1\to\ell^2$ 为 $Q(a)=\sum_n a_nu_n$，其算子范数至多为 $1$。
给非零剩余量 $r$，选与 $r/\|r\|$ 距离小于 $1/2$ 的 $u_n$，从 $r$ 中减去
$\|r\|u_n$。每步都使剩余量范数减半；把选中同一指标的系数相加，所有系数的
绝对值和至多为原向量范数的两倍。这给出 $\ell^1$ 原像，故 $Q$ 满。
Bartle–Graves 定理给 $Q$ 一个连续截面。若另有连续线性截面 $s$，$\ell^2$
的标准向量 $e_n$ 弱收敛到零，故 $s(e_n)$ 也弱收敛到零。由 $\ell^1$ 的
Schur 性质，$s(e_n)$ 在范数下趋于零，与 $Q(s(e_n))=e_n$ 矛盾。
现有连续截面已能与每个 $S\to\ell^2$ 的参数族复合，所以推论 Z.7 的第一项适用。
[Bartle–Graves 定理的详细证明](https://www.mat.univie.ac.at/~michor/apbookh-ams.pdf#page=601) ·
[Schur 性质，Example 3.1.5](https://www.maths.ox.ac.uk/system/files/attachments/B4.2LectureNotes.pdf#page=31)

**Z.3.** 第一张满射 $E^{q-1}\twoheadrightarrow B^q$ 保证凝聚后的像正好等于
$\underline{B^q}$。第二张满射 $Z^q\twoheadrightarrow H^q_{\mathrm{top}}$ 的
凝聚化以 $\underline{B^q}$ 为核并且满，因而其目标就是上同调中所求的余核。
凝聚化保持 $Z^q=\ker d^q$ 所需的核。[正文 5.4](#第五章)

**Z.4.** 第一张满射的连续右逆是
$(d^{q-1})^*G_q|_{B^q}:B^q\to E^{q-1}$。
Hodge 分解给 $d^{q-1}(d^{q-1})^*G_qb=b$，计算见 P.4。
第二张满射的连续右逆把 $[z]\in H^q_{\mathrm{top}}$ 送到其调和代表
$\pi_q z\in Z^q$。它良定义，因为 $\pi_q$ 在 $B^q$ 上为零，
且 $z-\pi_qz$ 是边界。将任意连续参数族与相应右逆复合，
便在原 profinite 测试对象上得到两次提升。[附录 P 题解](#附录-p)

## 15. Scholze 与 Clausen-Scholze 核心定理图谱练习

**AA.1.** 为什么 solid kernel 张量理想性是 solid tensor product 的必要条件？

**答案。** solid tensor 定义为

$$
M\otimes^{L,\square}N=L^\square(M\otimes^LN).
$$

对任意 $K\in\ker L^\square$，$0\to K$ 是局部等价。
如果公式只依赖两个输入的固化像，把 $0$ 换成 $K$ 后必须仍有
$L^\square(K\otimes^LN)\simeq L^\square(0\otimes^LN)=0$。
因此每个核对象和任意 $N$ 的张量都在核中，正是张量理想条件。

**AA.2.** 普通层下降从局部截面及其在重叠处的等式恢复一个层的全局截面。
AA.8 的范畴值下降从各有理开集及其交叠上的解析模范畴和限制函子恢复
整个 $D(A,\mathcal M)$，既粘合对象，也计算映射空间。
有限开交叠图可以通过 Y.1a 代替完整的 Čech 图。
若还要让张量与限制相容，须使用解析换底的对称幺半性。
[附录 Y](Y_rational_descent_proof_modules.md)

**AA.3.** 为什么“$\underline E$ 是 liquid”不能推出每个连续满射
$E\to F$ 凝聚化后都是 epimorphism？

**答案。** 凝聚化只给 sheaf

$$
S\mapsto\operatorname{Cont}(S,E),
$$

它记录连续族。取 $E$ 为赋范数拓扑的实 $\ell^2$，$F$ 为同一个空间赋弱拓扑，
令 $q:E\to F$ 是恒等的连续线性双射。$E$ 是 Banach 空间，其凝聚化 $p$-liquid。
在序列测试空间 $S=\mathbb N\cup\{\infty\}$ 上取 $u(n)=e_n$、$u(\infty)=0$。
标准向量弱趋于零，所以 $u:S\to F$ 连续。

若在有限联合满射覆盖后存在提升，因为 $q$ 单射，所有提升在交叠上必相同。
它们便粘合成 $S\to E$ 的连续提升。但唯一可能的提升仍是该标准向量序列，
它在范数拓扑中不收敛到零。由局部提升判别，$\underline q$ 不是满态射。
Fréchet 满射的充分条件见推论 5.11。

**AA.4.** 取 AA.14 的光滑情形。设 $X$ 是紧的 $n$ 维复流形，
$f:X\to *$，$E$ 是全纯向量丛，记 $F$ 为它的 liquid 实现。

1. 经典输入是 Dolbeault 定理及 Hodge–Fredholm 定理。它们用有界的
   光滑形式复形计算 $H^i(X,E)$，给出闭像和有限维调和代表。
2. 凝聚解析输入是相干实现与经典导出运算的比较，以及外部输入 8.1。
   后者给出 $f_!\simeq f_*$、投影公式与
   $f^!\mathbf1_*\simeq\omega_X[n]$。
3. 书内推导从 $f_!\dashv f^!$ 的余单位得到迹。
   对任意点上的对象 $P$，把 $P\otimes f_*F$ 用投影公式移进 $f_!$，
   再分别应用 $f_!\dashv f^!$、闭张量伴随和 $f^*\dashv f_*$。
   由 Yoneda 得到 $f_*F$ 的内部对偶为
   $f_*R\underline{\operatorname{Hom}}(F,\omega_X[n])$。
   通过相干比较回到经典 $D(\mathbb C)$，并取 $-i$ 次上同调，得到
   $H^i(X,E)^\vee\cong H^{n-i}(X,E^\vee\otimes\omega_X)$。
   此等价由评价与迹诱导，有限维性给出完美配对。

[本卷第八章](08_complex_geometry_language.md) ·
[第三卷第五章](../volume-3/05_serre_duality.md)
