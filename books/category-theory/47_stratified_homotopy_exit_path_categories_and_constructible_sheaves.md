# 第四十七章：层化同伦、Exit-path 范畴与可构造 Sheaves

穿孔圆盘上的局部系统由绕原点的 monodromy 控制。要在原点添一个茎，还须指定它怎样与穿孔圆盘上的数据相容。Exit-path $\infty$-范畴把层内同伦和从闭层到开层的方向一起编码。本章沿用[第二十一章](21_higher_topos_theory.md)的超层和[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)的开闭粘合，用圆盘算出这一分类中的粘合目标。

## 47.1 层化空间

**定义 47.1.** 一个层化空间是拓扑空间 $X$ 配连续映射

$$
\pi:X\to P
$$

到偏序集 $P$ 的 Alexandrov 拓扑。这里开集是向上封闭的子集。每个纤维 $X_p=\pi^{-1}(p)$ 称为 stratum。

**定义 47.2.** 层化空间称为锥形层化（conically stratified），若每个 $x\in X_p$ 都有层化开邻域同胚于

$$
V\times C(L),
$$

其中 $V$ 经由锥顶切片与 $X_p$ 中的开邻域等同，$L$ 由 $P_{>p}$ 层化，$C(L)=\{*\}\sqcup(L\times\mathbb R_{>0})$ 为开锥。含锥顶的开集包含某个 $\{*\}\cup(L\times(0,\epsilon))$，离开锥顶用乘积拓扑。$V\times\{*\}$ 标为 $p$，其余层标由 $L$ 决定。见 [Lurie，*Higher Algebra*，Definitions A.5.3、A.5.5](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

**例子 47.3.** $\mathbb C^d$（$d\ge1$）按原点和其开补分成两层。原点处用极坐标得到球面 $S^{2d-1}$ 的开锥，非原点处的小球完全位于开层。由此得到一个锥形层化的 Whitney 层化例子。

## 47.2 Exit paths

**定义 47.4.** 层化空间 $X\to P$ 中，宽泛意义的 exit path 是路径 $\gamma:[0,1]\to X$，其层标随时间非降，即 $t\le t'$ 蕴含 $\pi(\gamma(t))\le\pi(\gamma(t'))$。下文构造单纯集时进一步固定每个单纯形的层化。

**定义 47.5.** Exit-path 单纯集 $\operatorname{Exit}(X)$ 的顶点是 $X$ 的点。对拓扑单纯形 $|\Delta^n|$ 上的点 $(t_0,\ldots,t_n)$，其标准层标号是满足 $t_i>0$ 的最大下标 $i$。选一条非降链

$$
p_0\le p_1\le\cdots\le p_n
$$

作为 $[n]\to P$ 的层标号。一个 exit-simplex 是保持层标号的连续映射

$$
|\Delta^n|\longrightarrow X.
$$

面与退化由单调映射 $[m]\to[n]$ 对应的仿射映射诱导，它把最大非零坐标的下标送到对应下标。按这个约定，跨层的 $1$-单纯形在起点位于较低层，从任意正参数起位于较高层。若路径先在闭层停留一段正时间才退出，它仍满足 47.4 的单调性，但不满足此处的跨层 $1$-单纯形约定。

**外部输入定理 47.6.** 若 $X$ 锥形层化，则层标投影 $\operatorname{Exit}(X)\to N(P)$ 是内纤维化（inner fibration），故 $\operatorname{Exit}(X)$ 是拟范畴。其等价正是留在单个 stratum 内的路径。见 [Lurie，*Higher Algebra*，Definition A.6.2 与 Theorem A.6.4](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

**命题 47.7.** 若 $X$ 只有一个 stratum，则 $\operatorname{Exit}(X)$ 等价于 $X$ 的 fundamental $\infty$-groupoid。

**证明.** 单层情形中偏序条件自动满足，任何 singular simplex 都是 exit-simplex。因此 exit simplicial set 与 $X$ 的 singular complex 相同。Singular complex 是 Kan complex，表示 $X$ 的 fundamental $\infty$-groupoid。$\square$

## 47.3 两层空间的方向性

**命题 47.8.** 设 $X$ 有闭层 $Z$ 和开层 $U$，偏序取 $Z<U$。若 exit path 跨层，则从 $Z$ 进入 $U$。

**证明.** 由定义，exit path 的层标号非降，故一旦进入 $U$ 就只能留在 $U$。例如在 $[0,\infty)$ 取两层 $\{0\}$ 与 $(0,\infty)$，定义在 $[0,1]$ 上的路径 $t\mapsto t$ 跨越两层。对两个互不连通的单点层，则不存在跨层路径。$\square$

**命题 47.9.** 把 $\operatorname{Exit}(X)$ 限制到某个单独 stratum $X_p$ 内的 exit simplices，得到的 simplicial set 等于 $X_p$ 的 singular complex，因此表示 $\Pi_\infty(X_p)$。

**证明.** 若 simplex $\Delta^n\to X$ 的像落在 $X_p$，则层标号恒为 $p$，exit 条件自动满足。因此这些 exit simplices 正是 $X_p$ 的 ordinary singular simplices。由 singular complex 对 fundamental $\infty$-groupoid 的表示，所得对象为 $\Pi_\infty(X_p)$。$\square$

## 47.4 可构造 Sheaves

**定义 47.10.** 设 $X$ 层化。空间值层 $F$ 称为可构造（constructible），若其在每个 stratum 上的限制局部常值。若从 $C$ 值超层开始，并要求到各层的超限制局部等价于常值超层，则称为超可构造。常值超层是常值预层的超层化，超限制是先取层的逆像再超完备化。参见[第二十一章](21_higher_topos_theory.md)的超下降与超完备化。

**外部输入定理 47.11（Exit-path 分类）.** 设 $X$ 锥形层化，各 stratum 局部弱可缩。记 $\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)$ 为超可构造的 $C$ 值超层。若 $C$ 为可表现 $\infty$-范畴，且各 stratum 上的超限制在所有 $C$ 值超层上联合保守，则

$$
\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq
\operatorname{Fun}(\operatorname{Exit}(X),C).
$$

对紧生成的 $C$，例如 $\mathcal S$，上述保守性成立。若 $X$ 和各 stratum 上的相应层范畴都已超完备，可直接把左侧写成通常的可构造层范畴。等价在点处取茎，层的传输按 $\operatorname{Exit}(X)$ 协变。见 [Porta–Teyssier，*Topological exodromy with coefficients*，Theorem 5.4.1、Remark 5.4.2 与 Corollary 6.2.5](https://arxiv.org/abs/2211.05004)。

**命题 47.12.** 单层情形中，该定理给出局部常值超层与基本 $\infty$-群胚表示的等价。

**证明.** 在定理 47.11 的单层情形，$\operatorname{Exit}(X)\simeq\Pi_\infty(X)$，超可构造条件即超局部常值。因而

$$
\operatorname{Loc}^{\mathrm{hyp}}(X;\mathcal S)\simeq\operatorname{Fun}(\Pi_\infty(X),\mathcal S),
$$

在 47.11 的超完备条件下，也可将左侧理解为通常的局部常值层。$\square$

## 47.5 Recollement 与 Exit 分类

**命题 47.13.** 在定理 47.11 的口径下，若 $j:U\hookrightarrow X$ 与 $i:Z\hookrightarrow X$ 分别由层指标中的开集和闭补给出，则全局超可构造层由 $F_U$、$F_Z$ 及一条 $F_Z\to i^*j_*F_U$ 的态射分类。这里的逆像按超限制理解。

**证明.** 这里用超层口径下的开闭 recollement，[Porta–Teyssier，Corollary 6.7.2](https://arxiv.org/abs/2211.05004)。全局对象可由拉回恢复：

$$
j_*F_U\times_{i_*i^*j_*F_U}i_*F_Z.
$$

限制到 $U$ 得 $F_U$，限制到 $Z$ 得 $F_Z$。对全局对象取两侧限制及其单位诱导的粘合态射，再作这一拉回，由两侧限制联合保守恢复原对象。这些构造在态射上也自然，给出与粘合数据范畴的等价。$\square$

**穿孔圆盘的计算.** 取 $C=\mathcal D(\Lambda)$、$Z=\{0\}$，开层上的局部系统由复形 $M$ 与 monodromy $T:M\simeq M$ 给出。$i^*j_*F_U$ 由原点的小穿孔圆盘上的导出截面取茎。缩小半径的限制给出等价，因为同心穿孔圆盘的包含是同伦等价，所以任选一个小穿孔圆盘就能算此茎。这个计算是 [Porta–Teyssier，Lemma 6.7.3](https://arxiv.org/abs/2211.05004) 的圆锥例子。

圆周由一个顶点与一条边组成。把沿边传输得到的截面与原截面以指定的同伦识别，给出 $\operatorname{id}_M$ 与 $T$ 的同伦等化子，即 $\operatorname{fib}(T-\operatorname{id}_M)$。因此闭层对象 $N$ 要给出一条 $N\to\operatorname{fib}(T-\operatorname{id}_M)$ 的粘合态射。若 $T=\operatorname{id}_M$，该目标为 $M\oplus M[-1]$。取 $M=\Lambda[1]$，相应上同调在 $-1$ 与 $0$ 次各有一份 $\Lambda$，恢复了第三十一章 $d=1$ 时的两个茎次数。

## 47.6 Perverse Sheaves 的范畴论影子

**定义 47.14.** 在第三十一章的复代数或复解析层化和域系数口径中，反常层是反常 t-结构 heart 中的有界有限维可构造复形。所用反常度由复维数固定，见[定义 31.5](31_perverse_sheaves_recollement_and_t_structures.md)。

**命题 47.15.** 设两层满足 47.11 与 47.14 的假设。在稳定系数下，粘合态射 $F_Z\to i^*j_*F_U$ 的纤维是闭层余限制 $i^!F$。因此对这样的两层空间，支撑和余支撑条件分别检验闭层对象和该纤维的次数。

**证明.** 在稳定范畴中，[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)的开闭局部化三角给出 $i_*i^!F\to F\to j_*j^*F$。应用 $i^*$，利用 $i^*i_*\simeq\operatorname{id}$，得到纤维序列 $i^!F\to F_Z\to i^*j_*F_U$。故两条条件分别作用于 $F_Z$ 和此纤维，开部另须满足自身的反常条件。穿孔圆盘中，闭层维数为 $0$，故要求 $N$ 无正次上同调，而 $\operatorname{fib}(N\to\operatorname{fib}(T-\operatorname{id}_M))$ 无负次上同调。$\square$

## 47.7 层化因子化同调

**外部输入定理 47.16.** 取锥形光滑层化空间的一类基本模型 $\mathcal B$，以及张量积逐变量保持小余极限的可表现对称幺半目标范畴。像[第四十二章](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)那样，把 $\operatorname{Disk}(\mathcal B)$-代数沿基本模型的有限不交并到 $\mathcal B$-流形的包含作左 Kan 延拓。所得层化因子化同调满足沿层化领圈的张量切除。基本模型和其嵌入都采用相同的切向结构。见 [Ayala–Francis–Tanaka，*Factorization homology of stratified spaces*，Definition 2.14 与 Theorem 2.43](https://arxiv.org/abs/1409.0848)。

**命题 47.17.** 若只取光滑 $n$ 维的基本模型，并采用第四十二章的 framing，层化因子化同调恢复普通因子化同调。

**证明.** 单层情形中允许的局部模型只有普通 $\mathbb R^n$，层化 $\operatorname{Disk}$-范畴退化为 $\operatorname{Disk}_n$，层化 open embeddings 退化为普通 open embeddings。于是左 Kan 延拓定义与第四十二章的定义相同。$\square$

## 47.8 由 exit paths 分类可构造层

穿孔圆盘上，有向传输把闭层的茎送到开层 monodromy 的同伦不动点。反常度再约束这个茎和传输纤维的次数，因而同一份粘合数据既能用于分类，也能用于检验余支撑。

## 练习

[查看本章题解](SOLUTIONS.md#第四十七章)

<div data-mb-exercise="ct-47-1">

**练习 47.1.** 定义层化空间。

</div>

<div data-mb-exercise="ct-47-2">

**练习 47.2.** 定义 conically stratified space。

</div>

<div data-mb-exercise="ct-47-3">

**练习 47.3.** 定义 exit path。

</div>

<div data-mb-exercise="ct-47-4">

**练习 47.4.** 定义 $\operatorname{Exit}(X)$。

</div>

<div data-mb-exercise="ct-47-5">

**练习 47.5.** 证明单层情形中 $\operatorname{Exit}(X)$ 是 fundamental $\infty$-groupoid。

</div>

<div data-mb-exercise="ct-47-6">

**练习 47.6.** 说明两层空间中 exit path 的方向限制。

</div>

<div data-mb-exercise="ct-47-7">

**练习 47.7.** 定义 constructible sheaf。

</div>

<div data-mb-exercise="ct-47-8">

**练习 47.8.** 陈述 exit-path 分类定理。

</div>

<div data-mb-exercise="ct-47-9">

**练习 47.9.** 说明单层情形如何恢复局部常值 sheaf 的分类。

</div>

<div data-mb-exercise="ct-47-10">

**练习 47.10.** 写出开闭分解中的粘合数据。对穿孔圆盘上的局部系统 $(M,T)$，计算闭点处的粘合目标和闭点余茎。

</div>

<div data-mb-exercise="ct-47-11">

**练习 47.11.** 说明 perverse sheaf 与 constructible sheaf 的关系。

</div>

<div data-mb-exercise="ct-47-12">

**练习 47.12.** 在命题 47.15 的两层情形下，说明如何从闭层粘合态射检验支撑与余支撑条件。

</div>

<div data-mb-exercise="ct-47-13">

**练习 47.13.** 陈述层化因子化同调。

</div>

<div data-mb-exercise="ct-47-14">

**练习 47.14.** 证明单层情形恢复普通因子化同调。

</div>

<div data-mb-exercise="ct-47-15">

**练习 47.15.** 证明单个 stratum 上的 exit simplices 正是该 stratum 的 singular simplices。

</div>
