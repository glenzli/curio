# 第四章：凝聚阿贝尔群

[序章](00_preface_and_plan.md)的映射 $j:\mathbb R_{\rm disc}\to\mathbb R$
在拓扑阿贝尔群范畴中是满态。它诱导的凝聚态射是否仍然是满态？为回答这个问题，
先把逐点群结构放进凝聚站点，然后从层化后的余核读出满射的判据。

## 4.1 定义

**定义 4.1.** 凝聚阿贝尔群是站点

$$
(\mathbf{CHaus},J_{\operatorname{surj}})
$$

上的阿贝尔群值 sheaf。也就是说，它是反变函子

$$
A:\mathbf{CHaus}^{\operatorname{op}}\to \mathbf{Ab}
$$

满足：忘记阿贝尔群结构后，复合函子

$$
\mathbf{CHaus}^{\operatorname{op}}
\xrightarrow{A}
\mathbf{Ab}
\to
\mathbf{Set}
$$

是凝聚集合。

凝聚阿贝尔群范畴记为

$$
\mathbf{CondAb}.
$$

换句话说，对每个有限联合满射覆盖 $\{S_i\to S\}_{i=1}^n$，序列

$$
A(S)\longrightarrow \prod_i A(S_i)
\rightrightarrows
\prod_{i,j}A(S_i\times_S S_j)
$$

是 $\mathbf{Ab}$ 中的等化子。

**注 4.2.** 忘却函子 $\mathbf{Ab}\to\mathbf{Set}$ 在底层集合上计算等化子。
两条限制映射都是群同态，因此匹配族构成乘积群的子群，粘合映射也是群同态。

## 4.2 凝聚集合中的群对象

**命题 4.3.** 凝聚阿贝尔群等价于凝聚集合范畴 $\mathbf{CondSet}$ 中的阿贝尔群对象。

**证明.** 两个凝聚集合的逐对象乘积仍满足层条件，因为两坐标上的匹配族可以分别
粘合。终对象是取常值单点集的层。若 $A$ 是阿贝尔群值 sheaf，则每个 $S$ 上有
阿贝尔群 $A(S)$。加法、零元和取负给出自然变换

$$
A\times A\to A,\qquad \underline *\to A,\qquad A\to A,
$$

满足阿贝尔群公理。由于这些公理是交换图，它们在每个 $S$ 上成立，因而在 $\mathbf{CondSet}$ 中成立。

反过来，若 $X$ 是 $\mathbf{CondSet}$ 中的阿贝尔群对象，则对每个 $S$，集合 $X(S)$ 由结构映射获得阿贝尔群结构；对每个态射 $S'\to S$，限制映射与群运算相容，故得到函子 $\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}$。sheaf 条件由 $X$ 作为凝聚集合已满足。两种构造互逆。证毕。

## 4.3 拓扑阿贝尔群给出的例子

**定义 4.4.** 设 $G$ 是 $\mathcal U$-小拓扑阿贝尔群。定义

$$
\underline G(S)=\operatorname{Cont}(S,G),
\qquad S\in\mathbf{CHaus}.
$$

由于 $G$ 的加法和取负连续，$\operatorname{Cont}(S,G)$ 自然成为阿贝尔群，逐点加法为

$$
(\varphi+\psi)(s)=\varphi(s)+\psi(s).
$$

**命题 4.5.** 对任意拓扑阿贝尔群 $G$，$\underline G$ 是凝聚阿贝尔群。

**证明.** 第三章命题 3.7 已证明底层集合值预层是 sheaf。逐点加法、零元、取负与限制映射相容，因此这是阿贝尔群值 sheaf。证毕。

**例 4.6.** 若 $M$ 是普通阿贝尔群，并赋予离散拓扑，则 $\underline M$ 是凝聚阿贝尔群。对连通非空紧 Hausdorff 空间 $S$，有

$$
\underline M(S)\cong M.
$$

对有限离散空间 $S=\{1,\dots,n\}$，有

$$
\underline M(S)\cong M^n.
$$

## 4.4 核与余核

对阿贝尔群值预层 $F$，其层化（sheafification）记为 $aF$。它有自然映射
$F\to aF$，每条从 $F$ 到层 $A$ 的预层态射都经此映射唯一延拓为层态射
$aF\to A$。由[附录 H](H_exact_sheafification_and_derived_tools.md#h1-匹配族与-plus-构造)，
$aF$ 的截面在覆盖上由 $F$ 的截面表示，而 $F(S)$ 中的元素在 $aF(S)$ 为零，
当且仅当它在某覆盖上限制为零（引理 H.5）。后续构造将分别用到延拓与局部判别。

**定理 4.7.** $\mathbf{CondAb}$ 是阿贝尔范畴。

**证明.** 这是[附录 H](H_exact_sheafification_and_derived_tools.md)推论 H.7 的
特例。具体地，设 $f:A\to B$ 为层态射。核逐点计算

$$
(\ker f)(S)=\ker(A(S)\to B(S)).
$$

余核则是下列预层的层化

$$
S\longmapsto \operatorname{coker}(A(S)\to B(S)),
$$

其泛性质来自层化与包含函子的伴随。推论 H.7 由层化的正合性验证了阿贝尔范畴
公理。证毕。

**警告 4.8.** 设 $b\in B(S)$。在余核预层中，$b$ 的类沿 $S_i\to S$ 限制后
为零，恰好意味着 $b|_{S_i}$ 来自 $A(S_i)$。因此 $b$ 在余核层中为零，等价于
存在这样的提升覆盖。

## 4.5 满射的局部性质

**定义 4.9.** 态射 $f:A\to B$ 在 $\mathbf{CondAb}$ 中是满射，如果它是阿贝尔范畴意义下的 epimorphism，等价于其余核为零。

由[附录 C](C_sheaves_of_abelian_groups.md)命题 C.3，$f$ 为满射当且仅当对每个
测试空间 $S$ 与每个 $b\in B(S)$，都存在覆盖 $\{S_i\to S\}$，使每个
$b|_{S_i}$ 来自某个 $a_i\in A(S_i)$。

**例 4.9A.** $\underline j:\underline{\mathbb R_{\rm disc}}\to\underline{\mathbb R}$
为单射。事实上，对每个测试空间取值都得到单射，故逐点核为零。取序章中的收敛列
空间 $S$ 及 $a(n)=1/n$、$a(\infty)=0$。该族在任何有限联合满射覆盖上都不能
沿 $j$ 提升。由上述判据，$\underline j$ 不是满射。按附录 H 的引理 H.5，
$a$ 在其余核层中代表非零截面。

## 4.6 自由凝聚阿贝尔群

存在忘却函子

$$
U:\mathbf{CondAb}\to \mathbf{CondSet}.
$$

它把凝聚阿贝尔群忘记为底层凝聚集合。

**定义 4.10.** 若存在凝聚阿贝尔群 $\mathbb Z[X]$ 与态射

$$
X\to U(\mathbb Z[X])
$$

满足对任意 $A\in\mathbf{CondAb}$ 有自然双射

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)),
$$

则称 $\mathbb Z[X]$ 为由凝聚集合 $X$ 生成的自由凝聚阿贝尔群。

**注 4.11.** 一般 sheaf 范畴中，自由阿贝尔群对象可由“逐点自由阿贝尔群再 sheafification”构造。后续会特别研究 $X=\underline S$ 时的对象 $\mathbb Z[\underline S]$，它们是凝聚阿贝尔群的重要生成对象。

## 4.7 逐点核与局部余核

核按对象计算。要判断一个截面是否在余核中为零，需要检查它能否在覆盖上提升。
第五章先把站点缩到 profinite 空间，第六章再找出所有覆盖都可分裂的测试对象。

## 练习

[查看本章解答](SOLUTIONS.md#第四章)

<div data-mb-exercise="v1-4-1">

**练习 4.1.** 证明命题 4.3 中从群对象到阿贝尔群值 sheaf 的构造确实给出反变函子到 $\mathbf{Ab}$。

</div>

<div data-mb-exercise="v1-4-2">

**练习 4.2.** 设 $G$ 是拓扑阿贝尔群。证明 $\operatorname{Cont}(S,G)$ 的逐点加法使 $\underline G(S)$ 成为阿贝尔群，且限制映射是群同态。

</div>

<div data-mb-exercise="v1-4-3">

**练习 4.3.** 设 $f:A\to B$ 是凝聚阿贝尔群态射。证明逐点定义的 $\ker f$ 满足 sheaf 条件。

</div>

<div data-mb-exercise="v1-4-4">

**练习 4.4.** 令 $\pi:\mathbb R\to\mathbb R/\mathbb Z$ 为商映射。用若干存在连续
截面的闭弧覆盖 $\mathbb R/\mathbb Z$，证明 $\underline\pi$ 在
$\mathbf{CondAb}$ 中是满射。说明为什么 $\mathbb R/\mathbb Z$ 上的恒等截面
没有全局提升。

</div>
