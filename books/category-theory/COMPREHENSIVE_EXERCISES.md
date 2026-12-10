# 综合习题

先做短计算，再检查能否写出相应的泛性质或一般论证。每题末尾链接到同号题解。

| 学到这里 | 可以检验的结果 |
|---|---|
| 第四章的伴随与余极限 | [第 2 题](#综合题-2)写出单位与余单位，算一次余等化子 |
| 第五章的密度 | [第 3 题](#综合题-3)从元素范畴恢复预层，再数它的自变换 |
| 第九章的 Day 卷积 | [第 5 题](#综合题-5)先算奇偶两度的卷积，再用两次 co-Yoneda 化简一般公式 |
| 第十七至十九章的高阶主线 | [第 7 题](#综合题-7)从 nerve 找极限锥，[第 8 题](#综合题-8)检验外角，[第 9 题](#综合题-9)分类截面 |
| 第二十章的稳定范畴 | [第 10 题](#综合题-10)求纤维、余纤维和连接态射，[第 17 题](#综合题-17)从滤过算微分 |
| 第十四、二十一和三十五章的层与下降 | [第 6 题](#综合题-6)比较集合与空间的粘合，[第 30 题](#综合题-30)恢复复向量空间的实形式 |
| 第四十九、五十二、五十六章的专题 | [第 44 题](#综合题-44)比较两种推出，[第 47 题](#综合题-47)数解析函子比较映射的纤维，[第 51 题](#综合题-51)算幂等分裂 |

## 第一组：普通范畴论核心

### 综合题 1

<div data-mb-exercise="ct-comprehensive-1">

设 $\mathcal C$ 有终对象、二元积和等化子。

1. 构造任意有限图形 $D:\mathcal J\to\mathcal C$ 的极限。
2. 证明构造对图形自然。
3. 用该构造写出 pullback 和 equalizer 的关系。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-1)

### 综合题 2

<div data-mb-exercise="ct-comprehensive-2">

设 $A=\{0,1\}$，在集合范畴上考察 $F=A\times-$ 和 $G=(-)^A$。参照[第四章的伴随定义与三角恒等式](04_adjoint_functors.md)。

1. 写出 $\mathbf{Set}(A\times X,Y)\cong\mathbf{Set}(X,Y^A)$，并检查它在 $X,Y$ 上的自然性。
2. 由恒等态射的转置写出单位和余单位的逐元素公式。任选一条三角恒等式逐元素检验。
3. 设 $f,g:\{*\}\rightrightarrows\{a,b\}$ 分别选取 $a,b$。先取余等化子再应用 $F$，以及先应用 $F$ 再取余等化子，两种计算分别得到什么？
4. 用伴随的 Hom 双射证明一般左伴随保持余等化子。再计算 $F$ 对终对象的作用，判断本题中的 $F$ 是否保终对象。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-2)

### 综合题 3

<div data-mb-exercise="ct-comprehensive-3">

取[例子 2.16](02_universal_properties_and_yoneda.md)的预层 $P$，即 $P(0)=\{a,b\}$、$P(1)=\{u,v\}$，限制把 $u,v$ 都送到 $a$。

1. 计算从 $y0$、$y1$ 到 $P$ 的全部自然变换，并描述从 $y0\to y1$ 预合成所给的函数。
2. 写出元素范畴的非恒等箭头，并由密度公式恢复 $P$ 在两点上的值和限制函数。
3. 写出一个自然自变换的两个分量所需满足的条件。计算自变换数和自同构数，并说明它们在密度图形上如何作用。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-3)

## 第二组：结构性范畴论

### 综合题 4

<div data-mb-exercise="ct-comprehensive-4">

设 $\mathcal V$ 为完备闭对称幺半范畴，$\mathcal A$ 为小 $\mathcal V$-富范畴，$\mathcal B$ 为 $\mathcal V$-富范畴。

1. 对富函子 $F,G:\mathcal A\to\mathcal B$，写出富自然变换对象的 end 公式。
2. 证明 enriched Yoneda。
3. 在 $\mathcal V=\mathbf{Ab}$ 时解释该定理如何恢复加性 Yoneda。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-4)

### 综合题 5

<div data-mb-exercise="ct-comprehensive-5">

把加法群 $\mathbb Z/2$ 看成离散幺半范畴，用 $0,1$ 记偶、奇两度。取两份分次集合 $P,Q$，满足 $|P_0|=2$、$|P_1|=1$、$|Q_0|=1$、$|Q_1|=3$。

1. 展开卷积的 coend，并计算 $(P\star Q)_0$ 和 $(P\star Q)_1$ 的元素数。
2. 解释与 $y1$ 作左卷积怎样改变分次，并用这个计算检验 $y1\star y1\cong y0$。
3. 对一般小幺半范畴，用两次 co-Yoneda 证明 $y(a)\star y(b)\cong y(a\otimes b)$，指出上面的离散算例用了哪项简化。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-5)

### 综合题 6

<div data-mb-exercise="ct-comprehensive-6">

取三点空间 $X=\{u,w,v\}$，开集为 $\varnothing,W=\{w\},U=\{u,w\},V=\{v,w\},X$。设一个集合值层在 $U,V$ 上都取 $\mathbb Z$，在 $W$ 上取 $\mathbb Z/2$，两条限制都是模 $2$。

1. 写出 $\{U,V\}$ 生成的覆盖筛。用匹配族求出层在 $X$ 上的截面及其对 $U,V$ 的限制。
2. 检查其他非空开集为何不提供独立的粘合条件，并说明空开集上的值。
3. 将局部数据换成空间值，令 $G(U)=G(V)=*$，$G(W)=BC_2$，两条限制都选基点。假定 $G$ 满足层下降。求 $G(X)$ 的同伦型，并与先逐个取 $\pi_0$ 再计算普通匹配族所得的集合比较。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-6)

## 第三组：高阶范畴论

### 综合题 7

<div data-mb-exercise="ct-comprehensive-7">

设 $\mathcal C$ 是按包含关系排序的 $\{a,b,c\}$ 的幂集范畴。令 $U=\{a,b\}$、$V=\{b,c\}$、$T=\{a,b,c\}$。用[第十七章](17_simplicial_sets_and_quasicategories.md)的 nerve 和[第十八章](18_limits_adjunctions_in_infinity_categories.md)的锥解释同一张图。

1. 将 $\varnothing\to U\to T$ 看作内角 $\Lambda^2_1\to N(\mathcal C)$。写出填充的长边，并说明普通范畴的 nerve 为何有唯一内角填充。
2. 计算 $hN(\mathcal C)$，解释这一步怎样从 $2$-单纯形恢复复合。
3. 对 $D=(U\to T\leftarrow V)$，列出普通锥范畴的对象和非恒等态射。找出 $N(\mathcal C)_{/N(D)}$ 的终对象并写出极限锥。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-7)

### 综合题 8

<div data-mb-exercise="ct-comprehensive-8">

用 $N([1])$ 和 $N(BC_2)$ 比较内角与外角。这里 $BC_2$ 表示单对象群胚，非恒等态射记为 $s$。

1. 写出 $\Lambda^2_0$ 给定的是哪两条边。在 $N([1])$ 中取顶点 $(0,1,0)$，给出这两条边，并逐条检查是否能填充。
2. 在 $N(BC_2)$ 中，取相同类型的外角，已知边取 $s$ 和恒等边。算出填充所需的第三条边。
3. 对一般 Kan 复形，从一条边出发，指定两个外角来构造它在同伦范畴中的左逆和右逆，说明二者为何相同。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-8)

### 综合题 9

<div data-mb-exercise="ct-comprehensive-9">

设 $S=[1]$，取 $F:S^{op}\to\mathbf{Cat}$，令 $F(0)=[1]$、$F(1)=*$，且限制函子把唯一对象送到 $1\in[1]$。沿用[第十九章](19_cartesian_fibrations_and_straightening.md)的 Grothendieck 构造记号。

1. 写出 $\int_S F$ 的三个对象、全部非恒等态射及其投影。找出覆盖 $0\to1$ 的两条态射。
2. 用 Cartesian 边的映射空间判别逐一检验这两条态射。若有一条不满足，给出使比较映射失败的测试对象。
3. 写出普通截面范畴的对象与非恒等态射，再求 Cartesian 截面范畴。
4. 计算 $\lim_{S^{op}}F$。说明它对应哪一种截面范畴，以及右 Kan 延拓沿 $S^{op}\to *$ 的哪一项计算给出这一结果。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-9)

### 综合题 10

<div data-mb-exercise="ct-comprehensive-10">

在采用同调指标的 $D(\mathbb Z)$ 中，将 $A=\mathbb Z/2,B=\mathbb Z/4$ 置于次数 $0$。令 $i:A\to B$ 把 $1$ 送到 $2$，$q:B\to A$ 为模 $2$ 映射。

1. 写出 $i,q$ 的映射锥，用自然的投影或包含识别其在导出范畴中的值。
2. 求两条态射的纤维，并同 heart 中的普通核与余核比较。
3. 写出由 $i$ 确定的余纤维三角，证明它的连接态射非零。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-10)

## 第四组：外部输入边界

### 综合题 11

<div data-mb-exercise="ct-comprehensive-11">

从本书选择一个外部输入定理。用[外部输入依赖图](THEOREM_DEPENDENCIES.md)找到相应条目，再回到该定理在正文中的使用处。

1. 写出每个定理的精确用途。
2. 列出读懂陈述所需的正文小节，以及一处后文用到该定理的推导。
3. 判断若该定理不可用，正文中哪些结论需要降级。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-11)

### 综合题 12

<div data-mb-exercise="ct-comprehensive-12">

将普通集合范畴的 nerve 赋予笛卡尔对称幺半结构。考虑群 $S_3$ 的乘法。

1. 用普通代数对象的恢复说明 $S_3$ 的群乘法给出一个 $E_1$-代数。
2. 在二维圆盘内取两个大小相同的小圆盘，写出移动圆心的路径，使带标签的两个输入互换。说明这条路径在代数底层对象的映射空间中给出什么。
3. 利用目标的离散映射空间判定这份 $E_1$-结构能否延伸为 $E_2$-结构。指出把目标换成一般对称幺半 $\infty$-范畴时，这条论证还会留下什么数据。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-12)

## 第五组：新增结构与高阶综合

### 综合题 13

<div data-mb-exercise="ct-comprehensive-13">

设 $\mathcal C$ 为小范畴。

1. 证明 $\widehat{\mathcal C}$ 局部可表现。
2. 说明可表预层为何构成强生成子。
3. 若 $\mathcal E$ 局部可表现，且 $L:\widehat{\mathcal C}\to\mathcal E$ 保持所有小余极限，用局部可表现范畴伴随函子定理判断它是否有右伴随。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-13)

### 综合题 14

<div data-mb-exercise="ct-comprehensive-14">

设 $R$ 为环。

1. 证明 $R\text{-}\mathbf{Mod}$ 是 Grothendieck 范畴。
2. 对态射 $f:M\to N$ 写出 image 与 coimage，并证明二者同构。
3. 解释 Gabriel-Popescu 定理如何把一般 Grothendieck 范畴与模范畴联系起来。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-14)

### 综合题 15

<div data-mb-exercise="ct-comprehensive-15">

比较 $\infty$-伴随的三种口径。

1. 写出 mapping space 自然等价口径。
2. 写出 correspondence 左右可表示口径。
3. 写出 walking adjunction/scaled nerve 口径中的低维数据。
4. 说明普通伴随如何嵌入这三种口径。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-15)

### 综合题 16

<div data-mb-exercise="ct-comprehensive-16">

设 $p:X\to S$ 是 Cartesian fibration，对应 $F:S^{op}\to\mathcal{Cat}_\infty$。

1. 构造边 $\alpha:s\to t$ 的 restriction $\alpha^*:X_t\to X_s$。
2. 证明复合边给出 $(\beta\alpha)^*\simeq\alpha^*\beta^*$。
3. 陈述 Cartesian sections as limits。
4. 解释该定理如何组织 sheaf 或 descent data。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-16)

### 综合题 17

<div data-mb-exercise="ct-comprehensive-17">

设 $k$ 是域。链复形 $K$ 在次数 $1$ 有基向量 $a$，在次数 $0$ 有基向量 $b$，且 $d(a)=b$。取子复形滤过 $0=F_{-1}K\subset F_0K=kb\subset F_1K=K$。

1. 写出 $\operatorname{gr}_0 K$、$\operatorname{gr}_1 K$ 及同调指标 $E^1_{p,q}=H_{p+q}(\operatorname{gr}_p K)$ 下的非零项。
2. 通过子复形的长正合列计算 $d^1$，解释这条微分记录了哪项未出现在两个分次片中的信息。
3. 用有限滤过的收敛结论求 $H_*(K)$，再直接用链复形验证。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-17)

### 综合题 18

<div data-mb-exercise="ct-comprehensive-18">

连接 presentable $\infty$-categories、topos 和高阶代数。

1. 证明可表预层在 $\mathcal P(C)$ 中紧。
2. 说明 accessible localization 如何同时覆盖 sheaf 化和 Bousfield localization。
3. 用 presentable 伴随函子定理判断保持小余极限的函子是否为左伴随。
4. 解释 $\operatorname{Pr}^L$ 的张量积为什么是第二十二章高阶代数的背景。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-18)

### 综合题 19

<div data-mb-exercise="ct-comprehensive-19">

连接 coend、profunctor 和 Morita 理论。

1. 写出 profunctor 的定义和 coend 复合公式。
2. 用 co-Yoneda 证明恒等 profunctor 的单位律。
3. 说明函子 $F$ 如何给出伴随 profunctors $F_*\dashv F^*$。
4. 比较 profunctor 复合与双模相对张量积。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-19)

### 综合题 20

<div data-mb-exercise="ct-comprehensive-20">

连接富 profunctor、equipment 与 base change。

1. 写出富 profunctor 和富 coend 复合公式。
2. 说明 companion/conjoint 如何把垂直函子变成水平 profunctor。
3. 在集合 slice 范畴中证明拉回方块满足 Beck-Chevalley。
4. 解释 indexed category、Cartesian fibration 和 equipment 三者的关系。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-20)

### 综合题 21

<div data-mb-exercise="ct-comprehensive-21">

连接紧生成、Brown 表示性和 Bousfield 局部化。

1. 写出 compactly generated stable presentable $\infty$-category 的定义。
2. 说明 Brown 表示性如何推出伴随存在性。
3. 对 Bousfield localization $L$ 构造 $A_X\to X\to LX$。
4. 解释 smashing localization 与普通 Bousfield localization 的差别。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-21)

### 综合题 22

<div data-mb-exercise="ct-comprehensive-22">

连接 dg 范畴、紧对象和导出 Morita 理论。

1. 从 $\operatorname{Ch}(k)$-富范畴定义 small dg category，并构造 $H^0(\mathcal A)$。
2. 证明可表 dg 模 $h_a$ 在 $D(\mathcal A)$ 中 compact。
3. 比较 quasi-equivalence 与 Morita equivalence。
4. 对普通代数 $A$ 写出 Hochschild chains 的导出 trace 公式，并说明 Morita 不变性的含义。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-22)

### 综合题 23

<div data-mb-exercise="ct-comprehensive-23">

连接六操作、Beck-Chevalley 和 Verdier 对偶。

1. 写出稳定系数系统和六操作形式主义的基本数据。
2. 对 Cartesian 方块构造普通基变换态射 $g^*f_*\to f'_*g'^*$。
3. 证明投影公式对复合态射封闭。
4. 在开闭分解的 recollement 序列下，证明 $j^*$ 与 $i^*$ 联合保守。
5. 对 dualizable $K$ 证明 $\mathbb D_X(K)\simeq K^\vee\otimes\omega_X$。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-23)

### 综合题 24

<div data-mb-exercise="ct-comprehensive-24">

连接相对范畴、模型范畴和高阶范畴模型。

1. 定义 relative category 和 $\infty$-categorical localization。
2. 证明 localization 的泛性质给出唯一性。
3. 定义 Dwyer-Kan equivalence，并证明它诱导同伦范畴等价。
4. 对模型范畴 $\mathcal M$，解释 $\mathcal M_\infty$ 的映射空间如何由 cofibrant-fibrant 对象计算。
5. 比较 quasi-category、simplicial category 和 complete Segal space 模型的角色。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-24)

### 综合题 25

<div data-mb-exercise="ct-comprehensive-25">

连接 dg quotient、localizing invariants 和 noncommutative motives。

1. 定义 small stable idempotent-complete $\infty$-categories 的 exact sequence。
2. 说明 Drinfeld quotient 如何使子 dg 范畴对象在 $H^0$ 中变为零。
3. 证明 localizing invariant 是 additive invariant。
4. 陈述 $\operatorname{Mot}_{\operatorname{loc}}$ 的普遍性质，并推出 motives 等价蕴含所有 localizing invariants 等价。
5. 对交换基环 $k$ 上的代数 $R$，用 $k$-线性 Morita 等价解释 $K(M_n(R))\simeq K(R)$ 和 $HH_k(M_n(R))\simeq HH_k(R)$。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-25)

### 综合题 26

<div data-mb-exercise="ct-comprehensive-26">

连接 perverse sheaves、recollement、Verdier 对偶和六操作。

1. 在第 31 章的有限复层化和域系数下，写出中间反常度的支撑与余支撑条件。
2. 用 recollement 证明有限层化下 stratum restrictions 联合保守。
3. 说明 t-结构如何由开闭分解粘合。
4. 定义中间延拓 $j_{!*}$，并证明 simple perverse sheaf 的中间延拓仍 simple。
5. 证明 Verdier 对偶与中间延拓相容。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-26)

### 综合题 27

<div data-mb-exercise="ct-comprehensive-27">

连接 Bousfield localization、compact generation 和 chromatic homotopy。

1. 定义 Bousfield class 和其偏序。
2. 证明楔和给出 Bousfield classes 的 join。
3. 陈述 Morava $K(n)$ 的系数环和有限谱 chromatic type。
4. 陈述厚子范畴定理及历史上的 telescope conjecture，并说明该比较在各高度的状态。
5. 用 chromatic fracture square 证明 $L_nX$ 的零对象检测。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-27)

### 综合题 28

<div data-mb-exercise="ct-comprehensive-28">

连接 $D$-modules、perverse sheaves 和六操作。

1. 解释左 $D_X$-module 与 flat connection 的关系。
2. 定义 characteristic variety 与 holonomic 条件。
3. 计算平凡 connection 的 de Rham complex。
4. 写明 Riemann–Hilbert 对应的两个函子在 heart 上的方差。令 $g=f^{an}$，说明在代数正则 holonomic 口径下，$f_+$ 与 $f_D^!$ 分别对应 $g$ 的哪个层运算。
5. 解释 Kashiwara equivalence 如何表达 recollement 的闭支撑部分。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-28)

### 综合题 29

<div data-mb-exercise="ct-comprehensive-29">

连接 derived stacks、QCoh、cotangent complex 和 formal moduli。

1. 定义 derived affine scheme 和 derived stack。
2. 证明 derived affine 的映射空间公式。
3. 定义 $\operatorname{QCoh}(X)$，并证明 $X=\operatorname{Spec}A$ 时恢复 $\operatorname{Mod}_A$。
4. 用导子的表示性证明余切复形的传递三角，再对 $k\to k[x]\to k$（$x\mapsto0$）计算 $L_{k/k[x]}$。
5. 陈述 Lurie-Pridham formal moduli theorem，并解释切复形与 cotangent complex 的关系。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-29)

### 综合题 30

<div data-mb-exercise="ct-comprehensive-30">

对 $\mathbb R\to\mathbb C$ 作模下降。设 $M$ 为复向量空间。

1. 验证 $z\otimes w\mapsto(zw,z\overline w)$ 给出 $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\times\mathbb C$。利用两个分量写出 Čech 下降数据，并把三重张量上的 cocycle 条件识别为一个共轭半线性对合 $\sigma$。
2. 设 $M^\sigma$ 为不动的实子空间。给出任意 $m\in M$ 的唯一分解 $m=x+iy$，其中 $x,y\in M^\sigma$。检查这个构造也恢复态射。
3. 在扩张标量与限制标量的伴随中，指出哪个函子需要满足保守性，哪个方向的 Barr–Beck 应用给出下降。对平坦映射 $\mathbb Z\to\mathbb Q$ 举出保守性失败的具体态射。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-30)

### 综合题 31

<div data-mb-exercise="ct-comprehensive-31">

连接 Tannaka duality、QCoh 和 derived stacks。

1. 定义 neutral Tannakian category 和 fiber functor。
2. 写出 matrix coefficient coalgebra 的 coend 公式，并解释其意义。
3. 对连通谱交换环 $R,A$，证明仿射情形的高阶 Tannaka 公式
   $$
   \operatorname{Map}_{\operatorname{CAlg}}(R,A)\simeq
   \operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq .
   $$
4. 说明 Tannaka 重构与 QCoh descent 的相容性。
5. 解释经典情形如何从带基点纤维函子的 $\operatorname{QCoh}(BG)$ 恢复 $G$。用 $k=\mathbb F_2$、$G=C_2$ 说明这里选择表示时用了什么有限性。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-31)

### 综合题 32

<div data-mb-exercise="ct-comprehensive-32">

连接 tensor triangular geometry、perfect complexes 和 chromatic homotopy。

1. 定义 tt-category、thick tensor ideal 和 prime tensor ideal。
2. 定义 Balmer spectrum 和对象支撑，并证明张量支撑公式。
3. 陈述 Balmer 分类定理。
4. 说明 $\operatorname{Spc}(\operatorname{Perf}(R))$ 与 $\operatorname{Spec}R$ 的关系。
5. 解释有限谱的 chromatic type 如何给出 tt-geometry 的例子。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-32)

### 综合题 33

<div data-mb-exercise="ct-comprehensive-33">

连接 $K$-theory、$THH$、$TC$ 和 cyclotomic trace。

1. 解释 $THH$ 作为谱值 trace 的定义。
2. 说明 $THH$ 的圆作用和 cyclotomic structure。
3. 写出 $TC$ 的整系数纤维公式，并在底层谱下有界时写出 $p$-完成后的比较。
4. 陈述 cyclotomic trace 和 Dundas-Goodwillie-McCarthy 定理。
5. 说明 trace methods 为什么是 noncommutative motives 语境中的自然变换理论。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-33)

### 综合题 34

<div data-mb-exercise="ct-comprehensive-34">

连接 Goodwillie calculus、稳定化和 operad。

1. 定义 $n$-excisive functor 和 Goodwillie approximation $P_nF$。
2. 定义 $D_nF$ 和 $n$-homogeneous functor。
3. 用 $1$-excisive reduced 条件证明 $\operatorname{cr}_2F=0$。
4. 对从带基点空间出发的约化 finitary 函子，分别在目标为谱和带基点空间时写出齐次层公式。
5. 陈述 chain rule，并解释它为什么产生 operad 结构。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-34)

### 综合题 35

<div data-mb-exercise="ct-comprehensive-35">

连接 motivic homotopy、$\mathbb A^1$-局部化和六操作。底概形 $S$ 取有限维 Noetherian 概形。

1. 从 $\operatorname{Sm}_S$ 定义 motivic spaces $\mathbf H(S)$。
2. 证明 $\mathbf H(S)$ presentable，并刻画局部对象。
3. 定义 Tate sphere 和 $\mathbf{SH}(S)$。
4. 写出 motivic localization triangle 和 homotopy purity。
5. 说明 compact generation 如何用紧生成子检测对象与态射，并指出 realization functor 保守性为何是额外假设。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-35)

### 综合题 36

<div data-mb-exercise="ct-comprehensive-36">

连接范畴逻辑、依赖类型和 univalence。

1. 定义子对象纤维化，并解释谓词替换。
2. 在 regular category 中构造 $\exists_f\dashv f^*$。
3. 证明 $\Sigma_f\dashv f^*$，并解释 $\Pi_f$ 的类型论含义。
4. 用 comprehension category 解释上下文、类型和项。
5. 写出 univalence 要求为等价的规范映射，并说明类型等价如何给出 universe 中的恒等类型的项。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-36)

### 综合题 37

<div data-mb-exercise="ct-comprehensive-37">

连接 $E_n$-代数、因子化同调和 Hochschild homology。

1. 定义 $\operatorname{Disk}_n$ 和 $E_n$-代数。
2. 写出因子化同调的左 Kan 延拓公式。
3. 证明 $\int_{\mathbb R^n}A\simeq A$ 与不交并公式。
4. 陈述因子化同调 excision，并说明其计算意义。
5. 用循环 bar 对象分别计算离散群 $C_3$ 的集合值、空间值圆周同调。再用非阿贝尔 Poincaré 对偶说明这里为何会出现 $\operatorname{Map}(S^1,BC_3)$。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-37)

### 综合题 38

<div data-mb-exercise="ct-comprehensive-38">

连接 condensed sets、solid modules 和 derived categories。

1. 定义 $\operatorname{ProFin}$ 站点和 condensed set。
2. 证明离散集合全忠实嵌入 condensed sets。
3. 说明 condensed abelian groups 是 Grothendieck abelian category 的后果。
4. 定义 solidification、solid tensor product 和 solid module。
5. 陈述第 43.16 条的稳定局部化，说明怎样从同调检测其本质像。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-38)

### 综合题 39

<div data-mb-exercise="ct-comprehensive-39">

连接语法范畴、分类 topos 和 tripos。

1. 定义有限极限理论的语法范畴，并陈述其泛性质。
2. 定义几何理论的分类 topos。
3. 证明分类 topos 在等价意义下唯一。
4. 定义泛模型，并说明任意模型如何由它拉回。
5. 定义 tripos 和 generic predicate，并解释 tripos-to-topos 的意义。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-39)

### 综合题 40

<div data-mb-exercise="ct-comprehensive-40">

连接关系演算、regular 逻辑和正合完成。

1. 在 regular category 中定义关系及其复合。
2. 证明集合中该复合恢复通常关系复合。
3. 证明态射图像关系满足 $\Gamma_g\circ\Gamma_f=\Gamma_{gf}$。
4. 比较 $\mathrm{ex/reg}$ 与 $\mathrm{ex/lex}$ 的输入和泛性质。证明已 Barr 正合范畴的 $\mathrm{ex/reg}$ 完成等价于自身。
5. 解释 allegory 如何抽象 regular 逻辑的关系演算。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-40)

### 综合题 41

<div data-mb-exercise="ct-comprehensive-41">

连接 cohesive topos、模态和 cohomology。

1. 写出 cohesive $\infty$-topos 的伴随串。
2. 定义 $\int,\flat,\sharp$ 三个模态。
3. 证明 $\flat$ 在 $\operatorname{Disc}$ 全忠实时幂等。
4. 对上下文 $\Gamma$ 上同一类型的两个截面，用相对对角线写出恒等类型，说明左正合模态为何保持这个拉回。
5. 用 $\Pi\dashv\operatorname{Disc}$ 推出形状上的上同调公式。在单纯空间模型中，令 $X$ 是 $BC_2$ 的 nerve 按层离散化所得的单纯空间，计算取常值分类对象 $\operatorname{Disc}K(\mathbb Z,1)$ 时的一次上同调集合。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-41)

### 综合题 42

<div data-mb-exercise="ct-comprehensive-42">

连接 exit-path 范畴、可构造 sheaves 和层化因子化同调。

1. 定义 conically stratified space 和 exit path。
2. 定义 $\operatorname{Exit}(X)$，并证明单层情形恢复 fundamental $\infty$-groupoid。
3. 陈述 exit-path 对超可构造超层的分类，说明何时可以直接使用通常的可构造层。
4. 写出开闭粘合数据。设穿孔圆盘上的局部系统由复形 $M$ 及 monodromy $T$ 给出，求闭点的粘合目标和余茎。
5. 说明层化因子化同调如何推广普通因子化同调。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-42)

### 综合题 43

<div data-mb-exercise="ct-comprehensive-43">

连接高阶 Morita、trace 和 $E_n$-Koszul duality。涉及 $k$-线性计算时，取 $k$ 为域。

1. 定义 $\operatorname{Alg}_n(C)$ 的对象和 1-态射。
2. 说明 $n=1$ 时双模如何复合，以及恢复普通 Morita 双范畴时要保留哪些双模映射。
3. 用例子 22.U 的 Morita 等价求 $HH_0(M_n(k))$，再用矩阵迹和交换子的商直接核验。若 $k$ 的特征整除 $n$，指出单位矩阵在这个商中的像。
4. 陈述 Morita trace、$HH(A)$ 和 $\int_{S^1}A$ 的关系。
5. 定义 $E_n$-Koszul dual，并计算 $\mathbb 1^!$。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-43)

### 综合题 44

<div data-mb-exercise="ct-comprehensive-44">

在采用同调指标的导出 $\infty$-范畴 $D(\mathbb Z)$ 中，令 $A$ 为集中在次数 $0$ 的 $\mathbb Z$，取图形 $0\leftarrow A\to0$。参照[第四十九章](49_derivators_homotopy_kan_extensions_and_stable_derivators.md)区分相干图形与底层图形。

1. 定义预 derivator 和 derivator。
2. 解释限制函子 $u^*$ 与同伦 Kan 延拓 $u_!,u_*$。
3. 沿图形的指标范畴 $I\to *$ 求同伦左 Kan 延拓，计算同伦推出。在 $hD(\mathbb Z)$ 中改取底层图形的普通推出，结果如何？
4. 用稳定性判断同伦推出方块是否也是同伦拉回。计算两份 $0$ 到同伦推出的同伦拉回，检验答案。
5. 从 $\infty$-category $C$ 构造 $\mathbb D_C$，并证明 $\mathbb D_C(*)\simeq hC$。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-44)

### 综合题 45

<div data-mb-exercise="ct-comprehensive-45">

连接 stacks、torsors、gerbes 和非阿贝尔上同调。

1. 定义 groupoid-valued prestack 和 stack。
2. 写出 descent datum，并说明 stack 条件的有效粘合含义。
3. 定义 $G$-torsor 与 classifying stack $BG$。
4. 说明 $H^1(U,G)$ 与 torsors、$H^2(U,A)$ 与带标志 gerbes 的关系。对后一类说明何时上同调类为零。
5. 解释 1-stacks 如何嵌入 higher stacks。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-45)

### 综合题 46

<div data-mb-exercise="ct-comprehensive-46">

连接有效下降、Barr-Beck 和范畴 Galois 理论。

1. 定义 $p:E\to B$ 的 descent category。
2. 定义 effective descent morphism。
3. 写出判别有效下降所用的单子，说明其代数如何给出下降数据。在 Barr 正合范畴中，有效下降态射恰是哪类态射？
4. 定义 covering、trivial covering 和 normal extension。
5. 解释有限 Galois 扩张中 descent datum 与 Galois 群作用的关系。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-46)

### 综合题 47

<div data-mb-exercise="ct-comprehensive-47">

比较 $P(X)=1\sqcup X^2$ 和 $Q(X)=1\sqcup(X^2/\Sigma_2)$。取 $U=\{0,1\}$、$V=\{a,b,c\}$，令两者以唯一映射指向单点 $1$。参照[第五十二章](52_polynomial_functors_species_analytic_functors_and_w_types.md)的形状和标号。

1. 从 $I\leftarrow E\to B\to J$ 回顾多项式函子。取 $I=J=1$，给出 $P$ 的形状及各形状的输入位置。
2. 写出 $P(U\times V)\to P(U)\times_{P(1)}P(V)$ 的坐标公式，并计算两个集合的元素数。
3. 给出解析函子为 $Q$ 的 species，说明二元形状的对称群如何作用在标号上。
4. 计算 $Q(U\times V)\to Q(U)\times_{Q(1)}Q(V)$ 的源与目标的大小，并找出有两个原像的目标点。
5. 证明自然数对象是函子 $X\mapsto1+X$ 的 W-type。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-47)

### 综合题 48

<div data-mb-exercise="ct-comprehensive-48">

连接 $\infty$-cosmos、homotopy 2-category 和模型无关高阶范畴论。

1. 定义 $\infty$-cosmos。
2. 定义 homotopy 2-category $\mathcal K_2$。
3. 定义 $\infty$-cosmos 中的 equivalence、isofibration 和 adjunction。
4. 证明左伴随保持表示性 colimit。
5. 说明 $\infty$-cosmos 为什么支持模型无关的高阶范畴论。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-48)

### 综合题 49

<div data-mb-exercise="ct-comprehensive-49">

连接正交性、因子化系统和局部对象。

1. 定义 $f\perp g$ 以及 ${}^\perp\mathcal S,\mathcal S^\perp$。
2. 定义正交因子化系统，并证明分解唯一到唯一同构。
3. 证明 $\mathbf{Set}$ 中 surjection-injection 构成正交因子化系统。
4. 用正交性刻画 $\mathcal S$-局部对象。
5. 定义弱因子化系统，并说明它与正交因子化系统的关系。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-49)

### 综合题 50

<div data-mb-exercise="ct-comprehensive-50">

连接 sketches、doctrines 和代数理论。

1. 定义 sketch 及其模型。
2. 说明空 sketch 的模型范畴。
3. 定义有限积理论，并解释群对象的有限积理论。
4. 定义 doctrine，并说明 doctrine 强弱与模型条件的关系。
5. 说明小范畴为何可由有限极限 sketch 表示，并用可表现性定理判断小范畴的模型范畴是否局部有限可表现。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-50)

### 综合题 51

<div data-mb-exercise="ct-comprehensive-51">

令 $X=\{0,1\}$。取 $\mathbf{Set}$ 中只含对象 $X$ 的全子范畴 $\mathcal C$，设 $e:X\to X$ 是常值 $0$ 的函数。参照[第五十六章](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)计算 $\operatorname{Kar}(\mathcal C)$。

1. 列出 $\mathcal C$ 的全部幂等，判断 $e$ 在 $\mathcal C$ 中能否分裂，再给出它在 $\mathbf{Set}$ 中的分裂。
2. 证明这类分裂的分裂对象在与分裂数据相容的意义下唯一到唯一同构。
3. 将 $\operatorname{Kar}(\mathcal C)$ 中每个对象 $(X,d)$ 送到像集 $\operatorname{im}(d)$。证明态射限制到像集给出全忠实函子，并写出对象的同构类。
4. 证明 $\operatorname{Kar}(\mathcal C)$ 幂等完备。
5. 判断 $\operatorname{id}_X,e$ 在 $\mathcal C$ 中有无余等化子。在 $\operatorname{Kar}(\mathcal C)$ 中写出分裂余等化子的全部数据，并解释绝对性。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-51)

### 综合题 52

<div data-mb-exercise="ct-comprehensive-52">

连接共尾性、反射子范畴、Kan 延拓和单子伴随。

1. 定义共尾函子，并证明有左伴随的函子共尾。
2. 用共尾性说明点态左 Kan 延拓可以缩小逗号范畴。
3. 定义反射子范畴，并证明其余极限可由环境余极限再反射得到。
4. 从单子构造 Kleisli 伴随，并说明它恢复原单子。
5. 从单子构造 Eilenberg-Moore 自由-遗忘伴随，并证明 Kleisli 范畴全忠实嵌入 Eilenberg-Moore 范畴。

</div>

[查看题解](COMPREHENSIVE_SOLUTIONS.md#综合题-52)
