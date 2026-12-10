# 第三卷练习答案与教师手册补充

作者：Dr. Stochastic Parrot

## 使用说明

本文件给出卷三正文习题的答案及若干核心证明的展开。全书附录习题答案见
[总答案](../SOLUTIONS.md)。

## 正文习题

题号的第一位是章号。

### 序章

[返回本章习题](00_preface_and_goals.md#练习)

<div data-mb-solution="v3-0-1-answer" data-mb-for="v3-0-1">

- **0.1。** 当 $d=-2$，两个分量的像张成所有 $k\ge0$ 或 $k\le-2$ 的
  $z^k$。Laurent 单项式线性无关，所以 $z^{-1}$ 不在像中。其类给出
  $\operatorname{coker}\delta=H^1$ 的一组基。

</div>


<div data-mb-solution="v3-0-2-answer" data-mb-for="v3-0-2">

- **0.2。** 取第二个群的基 $[z^{-1}],[z^{-2}],\ldots,[z^{-d-1}]$。
  用 $dz$ 作典范丛标架，$\operatorname{Res}(z^az^{-b-1}\,dz)=\delta_{ab}$。

</div>


<div data-mb-solution="v3-0-3-answer" data-mb-for="v3-0-3">

- **0.3。** 取 $V=\mathbb C^{\mathbb N}$，赋予逐坐标收敛拓扑。这是由有限坐标
  最大值半范数给出的完备可度量局部凸空间。对 $V\xrightarrow{\operatorname{id}}V$，
  核与余核都为零。把同一复形的微分换成零后，两处上同调均为 $V$，所以只看各项
  的维数不能判断上同调有限性。

</div>

### 第一章

[返回本章习题](01_complex_analytic_spaces_condensed_language.md#练习)

<div data-mb-solution="v3-1-1-answer" data-mb-for="v3-1-1">

- **1.1。** 素理想包含所有幂零元，故包含 $\bar z$。模掉 $\bar z$ 得到域
  $\mathbb C$，所以 $(\bar z)$ 是唯一素理想。它的点集与约化点相同，但
  $\bar z\ne0$ 且 $\bar z^2=0$。

</div>


<div data-mb-solution="v3-1-2-answer" data-mb-for="v3-1-2">

- **1.2。** 离散空间上的每个映射都连续，所以连续映射集就是所有 $S$ 下标的
  函数族。两边的乘法都是按同一下标乘全纯函数。

</div>


<div data-mb-solution="v3-1-3-answer" data-mb-for="v3-1-3">

- **1.3。** 取 $r_m\ge r$。限制到 $\{|z|\le r\}$ 的一致范数由 $p_m$ 控制，
  故限制映射连续。与 $\Phi$ 复合后，所求集合是紧空间 $S$ 的连续像。

</div>

### 第二章

[返回本章习题](02_coherent_sheaves_and_derived_categories.md#练习)

<div data-mb-solution="v3-2-1-answer" data-mb-for="v3-2-1">

- **2.1。** 令 $\mathcal O_\Delta\xrightarrow{z-a}\mathcal O_\Delta$ 位于次数
  $-1,0$。乘法在 $a$ 外可逆，在 $a$ 处单射且余核为剩余域 $\mathbb C$。
  取内部 Hom 后得到次数 $0,1$ 的乘 $-(z-a)$，其核为零，余核为
  $\mathbb C_a$。故只有 $\mathcal Ext^1=\mathbb C_a$ 非零。

</div>


<div data-mb-solution="v3-2-2-answer" data-mb-for="v3-2-2">

- **2.2。** 自然映射把 $\lambda\otimes g$ 送到 $e\mapsto\lambda(e)g$。
  在 $E$ 的局部标架 $e_i$ 下，逆映射把一个态射 $h$ 送到
  $\sum_i e_i^\vee\otimes h(e_i)$。两式互逆，且张量和内部 Hom 在这种平凡化上
  都是有限直和函子，故都精确。于是逐项取该同构也计算两个导出函子。

</div>


<div data-mb-solution="v3-2-3-answer" data-mb-for="v3-2-3">

- **2.3。** 取茎是沿开邻域的滤过余极限，保持核和余核，且一个层在所有茎都为零
  时为零。逐茎检验正合性因此足够。若微分是零，每个茎上的核都是整个
  $\mathcal O_{\Delta,x}$，所以左端失去单射性。

</div>

### 第三章

[返回本章习题](03_dolbeault_complexes_and_liquid_modules.md#练习)

<div data-mb-solution="v3-3-1-answer" data-mb-for="v3-3-1">

- **3.1。** 展开得到
  $\sum_{j,k}\partial_{\bar z_k}\partial_{\bar z_j}f\,d\bar z_k\wedge d\bar z_j$。
  对角项的楔积为零。交换 $j,k$ 后混合偏导相同而楔积反号，故其余项成对抵消。

</div>


<div data-mb-solution="v3-3-2-answer" data-mb-for="v3-3-2">

- **3.2。** 固定 $U_i\cap U_j$，对每个 $l$ 先限制到三重交
  $U_l\cap U_i\cap U_j$。先作 $K$ 再作 $\delta$ 给
  $\sum_l\theta_l(c_{lj}-c_{li})$，先作 $\delta$ 再作 $K$ 给
  $\sum_l\theta_l(c_{ij}-c_{lj}+c_{li})$。每一项施加 $\theta_l$ 后可延拓到
  二重交，因为 $\theta_l$ 在 $U_l$ 外有局部零邻域。逐项抵消后剩下
  $\sum_l\theta_l(c_{ij})=c_{ij}$。

</div>


<div data-mb-solution="v3-3-3-answer" data-mb-for="v3-3-3">

- **3.3。** 取 $\chi$ 在 $D'$ 邻域恒为一且在 $D$ 内紧支撑。用公式对 $\chi f$ 积分，
  得到 $\partial_{\bar z}T(\chi f)=\chi f$，故在 $D'$ 上等于 $f$。
  例如单位圆盘上的 $(1-|\zeta|^2)^{-2}$ 在边界附近不可积，而固定 $z$ 时
  $|\zeta-z|<2$。所以直接代入的被积式在靠近边界的环带上也不可绝对积分。

</div>

### 第四章

[返回本章习题](04_finiteness_of_coherent_cohomology.md#练习)

<div data-mb-solution="v3-4-1-answer" data-mb-for="v3-4-1">

- **4.1。** 若 $\bar\partial_qy=0$，则
  $\langle y,\bar\partial_q^*b\rangle=\langle\bar\partial_qy,b\rangle=0$。
  闭值域使 Hodge 正交分解中的像是真实像；将分解与 $\ker\bar\partial_q$ 相交，
  余下边界和谐和分量。对光滑闭形式，$y-P_qy$ 的光滑原像可取
  $\bar\partial_{q-1}^*G_qy$。

</div>


<div data-mb-solution="v3-4-2-answer" data-mb-for="v3-4-2">

- **4.2。** $0\to E^{-1}\to E^0\to\mathcal F\to0$ 给出

  $$
  \begin{aligned}
  0&\to H^0(E^{-1})\to H^0(E^0)\to H^0(\mathcal F)\to H^1(E^{-1})\to\cdots,\\
  \cdots&\to H^q(E^{-1})\xrightarrow{u_q}H^q(E^0)\to H^q(\mathcal F)
  \to H^{q+1}(E^{-1})\xrightarrow{u_{q+1}} H^{q+1}(E^0)\to\cdots .
  \end{aligned}
  $$

  由正合性，$0\to\operatorname{coker}u_q\to H^q(\mathcal F)\to
  \ker u_{q+1}\to0$ 正合。故 $H^q(\mathcal F)$ 的维数是两个有限维空间的维数之和。

</div>


<div data-mb-solution="v3-4-3-answer" data-mb-for="v3-4-3">

- **4.3。** 类为 $[z^{-1}]+\tfrac12[z^{-2}]$。取 $f_0(z)=-e^z-1$，并令
  $f_\infty(w)=(e^w-1-w-w^2/2)/w^3$。分子的 Taylor 展开从三次项开始，
  因而在 $w=0$ 可延拓为整函数。代入
  $z^{-3}f_\infty(1/z)=e^{1/z}-1-z^{-1}-z^{-2}/2$，再减去 $f_0$，得
  $g-\delta(f_0,f_\infty)=z^{-1}+z^{-2}/2$。

</div>


<div data-mb-solution="v3-4-4-answer" data-mb-for="v3-4-4">

- **4.4。** 设新截断为 $\widetilde\rho_0$。函数差 $\widetilde\rho_0-\rho_0$ 在
  $0,\infty$ 的邻域都为零，所以
  $u=(\widetilde\rho_0-\rho_0)c_k$ 可用零延拓为全局光滑截面。
  两图上的新旧局部原像之差都是 $u$ 的限制，故
  $\widetilde\alpha_k-\alpha_k=\bar\partial u$。

</div>

### 第五章

[返回本章习题](05_serre_duality.md#练习)

<div data-mb-solution="v3-5-1-answer" data-mb-for="v3-5-1">

- **5.1。** $\alpha$ 为 $(0,i)$ 型，总次数为 $i$，
  所以 $\bar\partial(\alpha\wedge\beta)=
  \bar\partial\alpha\wedge\beta+(-1)^i\alpha\wedge\bar\partial\beta$。
  取 $\beta$ 为 $(n,n-i-1)$ 型时，$\partial(\alpha\wedge\beta)=0$，
  Stokes 定理使这两项的积分之和为零。移项给
  $\langle\bar\partial\alpha,\beta\rangle=(-1)^{i+1}\langle\alpha,\bar\partial\beta\rangle$。

</div>


<div data-mb-solution="v3-5-2-answer" data-mb-for="v3-5-2">

- **5.2。** 依次取基 $(1,z,z^2)$ 与 $([z^{-1}],[z^{-2}],[z^{-3}])$。
  $(a,b)$ 项是 $z^{a-b-1}\,dz$ 的留数，故矩阵为 $I_3$。

</div>


<div data-mb-solution="v3-5-3-answer" data-mb-for="v3-5-3">

- **5.3。** 第一步把 $f_*$ 从映射的目标移到源，换成 $f^*$。第二步把 $X$ 上的
  内部 Hom 改写为从 $f^*A\otimes F$ 出发的映射。第三步把 $f^!$ 移到源，
  换成 $f_!$。第四步用投影公式把 $f_!(f^*A\otimes F)$ 改写为
  $A\otimes f_!F$。第五步对 $Y$ 上的张量再取内部 Hom。等价关于测试对象 $A$
  自然，故 Yoneda 给出两侧内部 Hom 对象的等价。

</div>

### 第六章

[返回本章习题](06_gaga.md#练习)

<div data-mb-solution="v3-6-1-answer" data-mb-for="v3-6-1">

- **6.1。** $\sin z$ 的 Taylor 级数有无限多个非零项，故它不在
  $\mathbb C[z]\to\mathcal O(\mathbb C)$ 的像中，全局截面比较已失去满性。

</div>


<div data-mb-solution="v3-6-2-answer" data-mb-for="v3-6-2">

- **6.2。** 对次数 $0,1,2$ 的复形 $C$，令 $\sigma_{\ge1}C$ 为从第一项
  $C^1$ 开始保留的子复形。它的商复形是次数零的 $C^0$。
  同样，保留 $\sigma_{\ge1}C$ 的最后一项得到子复形 $C^2[-2]$，商为
  $C^1[-1]$。这两条短正合列给出三角
  $\sigma_{\ge1}C\to C\to C^0\to(\sigma_{\ge1}C)[1]$ 与
  $C^2[-2]\to\sigma_{\ge1}C\to C^1[-1]\to C^2[-1]$。
  由第二条三角和两端的单层比较，先得到 $\sigma_{\ge1}C$ 的比较。再代回
  第一条三角，得到 $C$ 的比较。

</div>


<div data-mb-solution="v3-6-3-answer" data-mb-for="v3-6-3">

- **6.3。** 写整函数 $f_0(z)=\sum_{k\ge0}a_kz^k$。代入后
  $f_\infty(w)=\sum_{k\ge0}a_kw^{2-k}$，在 $0$ 全纯迫使 $a_k=0$ 对所有
  $k>2$ 成立。任一次数至多为二的多项式都给出全纯 $f_\infty$。

</div>

### 第七章

[返回本章习题](07_hirzebruch_riemann_roch.md#练习)

<div data-mb-solution="v3-7-1-answer" data-mb-for="v3-7-1">

- **7.1。** 对偶线丛的 Chern 根是原根的相反数，故在分裂原理下
  $\operatorname{ch}(E^\vee)=\sum_i e^{-x_i}$。至上同调次数四的展开是
  $\operatorname{rk} E-c_1(E)+(c_1(E)^2-2c_2(E))/2$，因为二次项由
  $\sum_i x_i^2=(\sum_i x_i)^2-2\sum_{i<j}x_ix_j$ 给出。

</div>


<div data-mb-solution="v3-7-2-answer" data-mb-for="v3-7-2">

- **7.2。** 对 Euler 序列用 Whitney 公式。$\mathcal O$ 的总 Chern 类为 $1$，
  中间项的总 Chern 类为 $(1+H)^2$，故 $c_1(T_{\mathbb P^1})=2H$。
  将 $x/(1-e^{-x})$ 中的公因子 $x$ 约去，余下 $(1-x/2+\cdots)^{-1}$。
  再按 $x^2=0$ 截断得 $1+x/2$。代入 $x=c_1(T_{\mathbb P^1})$ 得 $1+H$。

</div>


<div data-mb-solution="v3-7-3-answer" data-mb-for="v3-7-3">

- **7.3。** 若 $r=\dim\operatorname{im}d$，上同调维数为 $a-r$ 与 $b-r$。
  其交错和为 $a-b$，等于恒等态射在次数零与一次上的迹之差。

</div>

### 第八章

[返回本章习题](08_six_functors_and_outlook.md#练习)

<div data-mb-solution="v3-8-1-answer" data-mb-for="v3-8-1">

- **8.1。** 在 $x\ne0$ 的邻域上 $j$ 是同构，两边茎都是 $\mathbb C$，比较是
  恒等。在 $0$ 处，零延拓的茎为零，普通推前的茎由连通穿孔小圆盘上的常值截面
  给出 $\mathbb C$，比较是唯一的映射 $0\to\mathbb C$。

</div>


<div data-mb-solution="v3-8-2-answer" data-mb-for="v3-8-2">

- **8.2。** 两次伴随依次给
  $\operatorname{Map}(g_! f_! A,B)\simeq
  \operatorname{Map}(f_!A,g^!B)\simeq\operatorname{Map}(A,f^!g^!B)$。
  把左端用给定的 $(g\circ f)_!\simeq g_! f_!$ 代换，再用 $(g\circ f)_!$ 的伴随重写，
  得 $\operatorname{Map}(A,(g\circ f)^!B)\simeq\operatorname{Map}(A,f^!g^!B)$。
  各步都与对 $A$ 的预合成及对 $B$ 的后合成相容，故由 Yoneda 得到关于 $B$
  的自然等价。

</div>


<div data-mb-solution="v3-8-3-answer" data-mb-for="v3-8-3">

- **8.3。** $f$ proper，所以 $g^*f_*\simeq g^*f_!$。紧支撑换基给
  $g^*f_!\simeq f'_!g'^*$，拉回后 $f'$ 仍 proper，再用 $f'_!\simeq f'_*$，
  就得到 $g^*f_*\simeq f'_*g'^*$。

</div>

## 1. Čech 计算 $\mathbb P^1$ 上 $\mathcal O(d)$

取覆盖 $U_0=\{X_0\ne0\}$、$U_\infty=\{X_1\ne0\}$，令 $z=X_1/X_0$。交集为 $\mathbb C^\times$。线丛 $\mathcal O(d)$ 的转移函数为 $z^d$。

Čech 复形为

$$
\mathbb C[z]\oplus z^d\mathbb C[z^{-1}]
\to
\mathbb C[z,z^{-1}].
$$

若 $d\ge0$，cokernel 为零，kernel 为次数 $\le d$ 的多项式，故

$$
h^0=d+1,\qquad h^1=0.
$$

若 $d=-1$，两者皆为零。若 $d\le-2$，kernel 为零，cokernel 由

$$
z^{-1},z^{-2},\ldots,z^{d+1}
$$

表示，维数为 $-d-1$。

## 2. 有限 resolution 传播有限性

设 $\mathcal F$ 有有限局部自由 resolution

$$
0\to E^{-m}\to\cdots\to E^0\to\mathcal F\to0.
$$

若每个 $H^q(X,E^i)$ 有限维，则 $\mathcal F$ 的上同调有限维。

**详解。** 用 hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E^p)
\Rightarrow
\mathbb H^{p+q}(X,E^\bullet).
$$

每个 $E_1^{p,q}$ 有限维，且 $p$ 有界。每一页都是有限维空间的 subquotient。收敛后得到有限过滤，其 graded pieces 有限维，因此 abutment 有限维。由于 $E^\bullet\to\mathcal F$ quasi-isomorphism，$\mathbb H^n(X,E^\bullet)\cong H^n(X,\mathcal F)$。

## 3. Serre duality 的 derived 形式

若接受

$$
R\Gamma(X,F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(F,\omega_X^\bullet)),
$$

则取 cohomology 得

$$
H^i(X,F)^\vee
\cong
H^{-i}(X,R\mathcal Hom(F,\omega_X^\bullet)).
$$

有限性保证 derived dual 的 cohomology 与 ordinary dual 相容。smooth 向量丛情形中，$\omega_X^\bullet=\omega_X[n]$，且

$$
R\mathcal Hom(E,\omega_X[n])\simeq E^\vee\otimes\omega_X[n],
$$

故得到经典公式

$$
H^i(X,E)^\vee\cong H^{n-i}(X,E^\vee\otimes\omega_X).
$$

## 4. GAGA 到导出等价

若

$$
\operatorname{Coh}(Y)\simeq\operatorname{Coh}(Y^{an})
$$

是 exact equivalence，则逐项作用在 bounded complex 上给 functor

$$
C^b(\operatorname{Coh}(Y))
\to
C^b(\operatorname{Coh}(Y^{an})).
$$

exactness 保持 acyclic complex，因此保持 quasi-isomorphism。于是下降到

$$
D^b(\operatorname{Coh}(Y))
\simeq
D^b(\operatorname{Coh}(Y^{an})).
$$

quasi-inverse 由原 abelian equivalence 的 quasi-inverse 逐项给出。对于有界相干
上同调子范畴，另用第六章推论 6.7 的 Ext 比较和有限截断论证。

## 5. HRR 的有限性前提

HRR 左侧为

$$
\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E).
$$

该表达式要求：

1. $H^i(X,E)$ 有限维；
2. 只有有限多个 $i$ 非零。

紧复流形上相干上同调有限性给第一项；cohomological dimension 有界给第二项。没有这些前提，左侧不是一个确定整数，HRR 公式无从陈述。

## 6. Clausen-Scholze 核心定理图谱

**AR.1.** AR.3 是 AR.4 和 AR.6 的共同前提。

**答案。** 线性对偶的精确性给出导出对偶的逐次上同调公式。AR.3 使配对落在有限维
向量空间上，因此对偶同构给出 AR.4 的完美配对。AR.6 中，AR.3 保证每个上同调的维数
是有限整数，再用相干上同调有界性，Euler 特征才是有限交错和。

**AR.2.** GAGA 的 properness 假设不可删。

**答案。** $\mathbb A^1_\mathbb C$ 的代数全局函数是 $\mathbb C[z]$，而解析化
$\mathbb C$ 上有整函数 $e^z$。乘以 $e^z$ 给出解析结构层的自同态，它不来自代数结构层的自同态。
这个例子同时使 $H^0$ 比较与相干层解析化的充满性失败。

**AR.3.** Dolbeault-liquid theorem 的三段式。

**答案。** 经典 Dolbeault 分解计算 $H^\bullet(X,E)$，Hodge–Fredholm 给闭值域与有限维
谐和代表。CS26 的 Fréchet 判别使各项的凝聚化是 $p$-liquid。最后，若 $Z^q,B^q$ 分别
是闭形式和边界，Fréchet 满射的参数提升适用于从复形第 $q-1$ 项到 $B^q$，也适用于
$Z^q\twoheadrightarrow H^q_{\mathrm{top}}$。这两次局部提升使凝聚复形的像与商分别等于
$\underline{B^q}$ 和 $\underline{H^q_{\mathrm{top}}}$，完成与经典上同调的比较。

**AR.4.** 六函子的范畴与保持性。

**答案。** 对 Hausdorff 复解析空间之间的映射，CS26 定理 12.15 构造
$f_!:C_X\to C_Y$，其中 $C_X,C_Y$ 是导出 liquid 拟相干层范畴。若一个对象的支集
在 $Y$ 上 proper，则它的 $f_!$ 与 $f_*$ 同构。若 $f$ 自身 proper，这给全范畴上的比较。
要限制到伪相干子范畴，还需 $f_!D_{\mathrm{pc}}(X)\subseteq D_{\mathrm{pc}}(Y)$。
无边界 proper 情形由定理 12.18 对 $f_*$ 给出这一保持性。
[CS26 定理 12.15 与 12.18](https://arxiv.org/html/2605.11731v1)
