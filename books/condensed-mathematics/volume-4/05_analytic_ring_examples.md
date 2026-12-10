# 第五章：从 Dirac 组合到测度

在收敛列 $S=\mathbb N\cup\{\infty\}$ 上，每个整数值连续函数最终常值，因此只需
有限次计算就能对它赋值。赋值规则本身却可以有无限多个非零坐标。这给出一个实际的
整值测度，超出有限 Dirac 组合。下面先写出余纤维判别，再算这个例子及其有理换底。

## 5.1 Dirac 余纤维与完备模

固定凝聚交换环 $A$、测试层级 $\mathbf{ED}_\kappa$，以及一套测度理论
$S\mapsto\mathcal M[S]$。对每个 $S$ 有自然的 Dirac 映射

$$
\delta_S:A[\underline S]\longrightarrow\mathcal M[S].
$$

记

$$
K_S^{\mathcal M}
:=
\operatorname{cofib}(\delta_S).
$$

**命题 5.1.1（局部对象判别）。** 对 $C\in D(A)$，以下两件事等价：

1. 对每个 $S\in\mathbf{ED}_\kappa$，自然映射
   $$
   R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
   \longrightarrow
   R\underline{\operatorname{Hom}}_A(A[\underline S],C)
   $$
   是等价；
2. 对每个 $S\in\mathbf{ED}_\kappa$，有
   $$
   R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)\simeq0.
   $$

**证明。** 对余纤维三角

$$
A[\underline S]\longrightarrow\mathcal M[S]
\longrightarrow K_S^{\mathcal M}\longrightarrow A[\underline S][1]
$$

在第一变量施加反变的 $R\underline{\operatorname{Hom}}_A(-,C)$，得到纤维列

$$
R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C).
$$

末箭头为等价恰当其纤维为零。逐个 $S$ 检查即得结论。证毕。

对解析环，第二卷的结构定理用全局导出 Hom 判定 $C$ 是否完备，并给出局部化核的
张量理想性。若 $C$ 完备，$K_S^\mathcal M$ 与任意 $D\in D(A)$ 的导出张量都在核中，
所以

$$
\operatorname{Map}_{D(A)}\bigl(D,R\underline{\operatorname{Hom}}_A(K_S^\mathcal M,C)\bigr)
\simeq \operatorname{Map}_{D(A)}(D\otimes_A^{\mathbb L}K_S^\mathcal M,C)
\simeq0 .
$$

这就推出内部 Hom 为零。反过来，对内部 Hom 取单位 $A$ 的映射谱，恢复全局正交条件。
[卷二解析环结构定理](../volume-2/03_analytic_rings_formal_conditions.md)

上述公理使用极不连通测试空间。solid 情形另由结构定理把
$\mathbb Z^\square[S]$ 和 Dirac 映射延拓到 profinite 空间，完备对象也对延拓后的
余纤维正交。下文的收敛列和 Cantor 空间使用这项延拓。

## 5.2 有限集合：cone 确实消失

取 solid 解析环

$$
(\mathbb Z,\mathbb Z^\square),
$$

其次数零的解析模正是 solid 阿贝尔群。若 $S$ 有限，则 Dirac 映射给出凝聚阿贝尔群的同构

$$
\mathbb Z[\underline S]\xrightarrow[\sim]{\delta_S}
\mathbb Z^\square[S]\cong\underline{\mathbb Z[S]}.
$$

**证明。** $S$ 是 $|S|$ 份单点的余并，自由函子把它送到 $|S|$ 份
$\underline{\mathbb Z}$ 的有限直和。测度对象也等于这个离散凝聚群，见
[§4.1](04_solid_tensor_examples.md#41-有限集合)。Dirac 映射把每个生成元
$[s]$ 送到在 $s$ 处求值的泛函 $\delta_s$。给整值测度 $\mu$ 取系数
$a_s=\mu(1_{\{s\}})$，便有

$$
\mu=\sum_{s\in S}a_s\delta_s.
$$

这个坐标公式给出离散群之间的逆，同样给出它们凝聚化之后的逆。因此
$K_S^\square\simeq0$，有限自由对象已经 solid。证毕。

## 5.3 单点紧化上的非 Dirac 测度

令

$$
S=\mathbb N\cup\{\infty\}
$$

带单点紧化拓扑。它是 profinite 空间但不是极不连通空间，因此本节使用 5.1 节说明的
solid profinite 延拓。连续映射 $f:S\to\mathbb Z$ 必须最终等于 $f(\infty)$。若
$e_n$ 是第 $n$ 点的特征函数，则每个 $f$ 唯一写成

$$
f=c\mathbf1+\sum_{n\in F}d_ne_n,
\qquad F\subset\mathbb N\text{ finite}.
$$

于是

$$
C(S,\mathbb Z)
\cong
\mathbb Z\mathbf1\oplus\bigoplus_{n\ge1}\mathbb Ze_n
$$

以及

$$
\mathbb Z^\square[S](*)
=\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z)
\cong
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

为计算 $\delta_S$ 在单点的像，先看自由凝聚群在单点的取值。将预层
$T\mapsto\mathbb Z[\operatorname{Cont}(T,S)]$ 层化就得到
$\mathbb Z[\underline S]$。单点的任一覆盖含一个非空成员，从它选一点便得到该覆盖映射的
截面，于是覆盖生成的筛含有 $\operatorname{id}_*$。单点的所有覆盖筛都是极大筛，
两次 plus 构造都不改变它的取值，所以 $\mathbb Z[\underline S](*)=\mathbb Z[S]$。
这说明在单点考察 Dirac 映射时，源里的元素确实只有有限和。
[卷一附录 H §H.1](../volume-1/H_exact_sheafification_and_derived_tools.md#h1-匹配族与-plus-构造)

在测度的坐标中，$\delta_\infty$ 在 $\mathbf1$ 上取值 $1$、在各 $e_k$ 上均取 $0$。
$\delta_n$ 在 $\mathbf1$ 上也取 $1$，在 $e_k$ 上取 Kronecker 符号 $\delta_{kn}$。
所以 $\delta_n-\delta_\infty$ 只改变第 $n$ 个 $e_k$ 坐标，有限 Dirac 组合的像恰为

$$
\mathbb Z\times\bigoplus_{n\ge1}\mathbb Z
\subsetneq
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

严格性可由元素

$$
\mu=(0,1,1,1,\ldots)
$$

看出：它给连续函数 $c\mathbf1+\sum d_ne_n$ 赋值 $\sum d_n$，该和总是有限的，故
$\mu$ 是合法整值测度。它有无限多个非零坐标，因而不在 $\delta_S(*)$ 的像中。
同构在每个测试对象上都给出双射，所以 $\delta_S$ 不可能是同构，余纤维
$K_S^\square$ 非零。

给定到 solid 阿贝尔群 $C$ 的映射 $\mathbb Z[\underline S]\to C$，由 §5.1 的
正交条件，取全局映射谱的 $\pi_0$ 即得它沿 Dirac 映射唯一延拓到测度对象。
在有限集合上余纤维已经为零，因而有限测试无法检测这个延拓要求。

## 5.4 $p$-进 Cantor 系统

令 $S=\{0,1\}^{\mathbb N}$，并以 $S_m=\{0,1\}^m$ 为有限商。先计算取值于
$\mathbb Z_p$ 的有限可加开闭集测度。连续整值函数都经过某个有限商，故
$C(S,\mathbb Z)=\varinjlim_m C(S_m,\mathbb Z)$。对该余极限取
$\operatorname{Hom}_{\mathbb Z}(-,\mathbb Z_p)$，得到

$$
\operatorname{Hom}_{\mathbb Z}\bigl(C(S,\mathbb Z),\mathbb Z_p\bigr)
\cong
\varprojlim_m\mathbb Z_p[S_m],
$$

转移映射沿 $S_{m+1}\to S_m$ 推前。把第 $m$ 层写成

$$
\mu_m=\sum_{x\in S_m}a_x^{(m)}[x],
\qquad a_x^{(m)}\in\mathbb Z_p,
$$

则相容性恰为

$$
a_x^{(m)}
=a_{(x,0)}^{(m+1)}+a_{(x,1)}^{(m+1)}.
$$

每个开闭子集都是某个有限层的柱集之并。把相关系数相加就给出其质量，相容式保证结果
与选取的层级无关。反过来，每个有限可加开闭集测度都在各层给出这样的系数。这里算出
的是测度的全局系数群。若还要比较解析环换底后的模对象，要给出所用解析结构与换底
定理。换用实 liquid 测度对象时，还须逐层检查绝对值的幂次和。
[卷二第五章](../volume-2/05_liquid_vector_spaces.md)

## 5.5 普通换底漏掉无统一分母的测度

仍取 5.3 节的 $S$。若把整值测度朴素地张量到 $\mathbb Q$，会得到自然映射

$$
(\mathbb Z\times\prod_n\mathbb Z)\otimes_{\mathbb Z}\mathbb Q
\longrightarrow
\mathbb Q\times\prod_n\mathbb Q.
$$

左侧每个元素可表示为 $(a,(b_n))/m$，所有坐标共用一个非零整数分母 $m$；右侧元素

$$
\left(0,1,\frac12,\frac13,\ldots\right)
$$

没有统一分母，因而不在像中。输出不是预期的逐坐标有理测度对象。

该计算在普通阿贝尔群中。要得到右边的逐坐标有理测度，需要指定目标解析结构，
再使用相应的解析换底定理。

## 5.6 有理开集可以只改变有界子环

离散 Huber pair $(A,A^+)$ 给出解析环 $(A,A^+)^\square$。给定满足 rational-domain
假设的 $g,f_1,\ldots,f_r\in A$，相应区域写成

$$
U=\bigl\{x\in\operatorname{Spa}(A,A^+):
|g(x)|\ne0,\ |f_i(x)|\le |g(x)|\ \text{对所有 }i\bigr\},
$$

其坐标记作

$$
A\left\langle\frac{f_1,\ldots,f_r}{g}\right\rangle.
$$

离散情形的坐标为 $B=A[1/g]$，$B^+$ 是
$A^+[f_1/g,\ldots,f_r/g]$ 在 $B$ 中的整闭包。坐标与解析模有理下降的定理见
[卷二第六章](../volume-2/06_discrete_huber_pairs_and_analytic_rings.md)。

**例 5.6.1。** 取 $(A,A^+)=(\mathbb Z[T],\mathbb Z)$。若 $b\in\mathbb Z[T]$ 有正次数，
则任何以整系数写出的首一方程，其首项 $b^n$ 的次数严格高于其余项。因此
$\mathbb Z$ 在 $A$ 中整闭。取分母 $g=1$、分子 $f_1=T$，有理开集
$U=\{x:|T(x)|\le1\}$ 的坐标为

$$
B=\mathbb Z[T],\qquad B^+=\mathbb Z[T].
$$

这个开集是严格的。在非零多项式上定义 $|f|=2^{\deg f}$，并令 $|0|=0$。
乘积次数相加，和的次数不超过两项次数的最大值，因此这是一个乘法赋值。
底环离散，所以赋值连续。非零整数的值为 $1$，所以它是
$\operatorname{Spa}(A,A^+)$ 上的点。这个点满足 $|T|=2$，因而在 $U$ 的外面。
该有理局部化保持了底层环，增加了要求有界的元素。

## 练习

[查看本章解答](SOLUTIONS.md#第五章)

<div data-mb-exercise="v4-5-1">

**练习 5.1.** 从余纤维三角重新证明命题 5.1.1，并写清映射方向为何反转。

</div>

<div data-mb-exercise="v4-5-2">

**练习 5.2.** 对 $S=\mathbb N\cup\{\infty\}$，逐个计算 $\delta_\infty$ 与
$\delta_n$ 在基 $\mathbf1,e_1,e_2,\ldots$ 上的值。用它们写出任意有限支撑的
坐标 $(a,(b_k)_{k\ge1})$，从而确定 Dirac 映射在单点的像。

</div>

<div data-mb-exercise="v4-5-3">

**练习 5.3.** 在 $S_m=\{0,1\}^m$ 上任选一组 $p$-进系数，构造一层相容提升；说明
提升为何通常不唯一。

</div>

<div data-mb-exercise="v4-5-4">

**练习 5.4.** 证明
$(0,1,1/2,1/3,\ldots)$ 不在 5.5 节换底映射的像中。

</div>

<div data-mb-exercise="v4-5-5">

**练习 5.5.** 列出构造 Huber rational localization 时若只给 $A$ 而不给 $A^+$ 所
缺失的两类信息。

</div>
