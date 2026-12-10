# 第十四章：解析环

第十二章用 Dirac 映射 $\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ 检验哪些
连续族能沿整值测度对象延拓。换成凝聚环 $A$ 后，要给出允许的测度模
$\mathcal M[S]$ 及延拓判据。本章保留两个层次：单个模的 Hom 条件，以及为和导出
运算配合所需的复形条件。

## 14.1 测度理论

设 $A$ 是凝聚环。

**定义 14.1.** $A$ 上的测度理论（theory of measures）由以下数据组成：

1. 一个函子
   $$
   \mathcal M:\mathbf{ED}\to A\text{-}\mathbf{Mod},
   \qquad S\mapsto \mathcal M[S],
   $$
   其中 $\mathbf{ED}$ 表示极不连通紧 Hausdorff 空间范畴，$A\text{-}\mathbf{Mod}$ 表示凝聚阿贝尔群中的 $A$-模范畴。
2. 对有限族 $(S_i)_i$，沿各分量的包含映射诱导同构
   $$
   \bigoplus_i\mathcal M[S_i]\xrightarrow{\sim}\mathcal M\!\left[\coprod_i S_i\right].
   $$
   有限直和也是乘积。空族条件为 $\mathcal M[\varnothing]=0$。
3. 对 $S$ 自然的 Dirac 映射
   $$
   d_S:A[\underline S]\to \mathcal M[S],
   $$
   其中 $A[\underline S]$ 是 $\underline S$ 生成的自由凝聚 $A$-模。这等价于
   给出 $\underline S$ 到 $\mathcal M[S]$ 的底层凝聚集合的自然态射。

**命题 14.1A（有限空间上的 Dirac 映射）.** 若 $d_*:A\to\mathcal M[*]$ 是
同构，则对每个有限离散空间 $S$，$d_S$ 都是同构。

**证明.** 对任意凝聚集合 $X$，单点覆盖给 $X(S)\cong\prod_{s\in S}X(*)$。
由 Yoneda，$\underline S$ 是各单点的余并，自由模 $A[\underline S]$ 是各单点
自由模 $A[\underline *]\cong A$ 的直和。由定义 14.1，$\mathcal M[S]$ 也是对应
测度模的直和。对各分支包含
映射应用 $d_S$ 的自然性，得到 $d_S$ 为各个 $d_*$ 的直和。空空间时两边均为零。证毕。

因此，在 $d_*$ 为同构的情形下，有限离散空间只能检验单点条件。不同测度理论的
延拓性质要到无限的测试空间上才有可能分辨。

## 14.2 例子

**例 14.2.** $\mathbb Z^\square$-测度由

$$
S\mapsto \mathbb Z^\square[S]
$$

给出。

**例 14.3.** 对 $p$-进整数环 $\mathbb Z_p$，可定义

$$
\mathbb Z_{p}^{\square}[S]
=
\varprojlim_i \mathbb Z_p[S_i],
\qquad S=\varprojlim_iS_i.
$$

这是 $S$ 上的 $\mathbb Z_p$-值测度，$\mathbb Z_p$ 带其 $p$-进拓扑。
逆极限在凝聚 $\underline{\mathbb Z_p}$-模中取，$\mathbb Z_p[S_i]$ 表示由
$S_i$ 的点标记的有限份 $\underline{\mathbb Z_p}$ 的直和，过渡映射沿纤维相加。

**例 14.4.** 若 $A$ 是有限生成 $\mathbb Z$-代数并带离散拓扑，可定义

$$
A^\square[S]
=
\varprojlim_i A[S_i]
$$

对极不连通 $S=\varprojlim_iS_i$，极限在凝聚 $\underline A$-模中取。
它的全局截面是由各有限离散商上相容的数据给出的 $A$-值测度。对一张有限商，
Dirac 映射把点送到其所在块的基元。各商上的这些映射相容，因而给出 $d_S$。

## 14.3 解析环定义

将第 11.1 节的内部 Hom 在第二变量上导出，记为
$R\underline{\operatorname{Hom}}_A(M,C)$。它是凝聚阿贝尔群复形，在极不连通的
测试对象 $T$ 上取值时，由普通派生 Hom
$R\operatorname{Hom}_A(M\otimes_{\underline{\mathbb Z}}\mathbb Z[\underline T],C)$ 计算。
对普通内部 Hom，命题 10.6 把 $T$-截面改写成从 $A[\underline T]$ 出发的态射。
应用第十一章的张量伴随，再用自由模公式识别
$A[\underline T]\otimes_A M\cong \mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}M$，
即得普通 Hom 的取值式。这个式子可逐次用于第二变量的 K-injective 替换，因为
在极不连通对象上取值正合。[S26 Definition 7.4 后的取值公式](https://arxiv.org/html/2605.03658v1)

**定义 14.5.** 解析环是凝聚环 $A$ 与测度理论 $\mathcal M$ 的组合，记作

$$
(A,\mathcal M),
$$

满足如下条件：对任意复形

$$
C:\cdots\to C_2\to C_1\to C_0\to 0
$$

若每个 $C_i$ 都是形如 $\mathcal M[T]$ 的对象的直和，其中 $T\in\mathbf{ED}$，则对任意 $S\in\mathbf{ED}$，自然映射

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C)
$$

是 $D(\mathbf{CondAb})$ 中的同构。这个箭头沿 $d_S$ 预合成。
取值公式中令 $T=*$ 就得到普通派生 Hom。解析环公理成立时，输入定理 14.8
另给出用普通派生 Hom 对全部极不连通 $S$ 检验解析模复形的判据。

**注 14.6.** 这里取底环为普通凝聚环，测试空间取固定的 $\kappa$ 层级。

## 14.4 解析模

**定义 14.7.** 设 $(A,\mathcal M)$ 是解析环。一个 $A$-模 $N$ 称为
$(A,\mathcal M)$-模，如果对所有极不连通 $S$，由预合成 $d_S$ 得到的映射

$$
\operatorname{Hom}_A(\mathcal M[S],N)
\longrightarrow
\operatorname{Hom}_A(A[\underline S],N)
\cong
N(S)
$$

是同构。其中最后一个同构来自自由模的泛性质与 Yoneda 引理。

这些对象构成 $A$-模范畴的全子范畴，记为

$$
(A,\mathcal M)\text{-}\mathbf{Mod}.
$$

**输入定理 14.8（Scholze）.** 若 $(A,\mathcal M)$ 是解析环，则以下结论成立。

1. analytic 派生范畴 $D(A,\mathcal M)\subset D(A)$ 是满足如下条件的全子范畴。
   对每个极不连通 $S$，沿 $d_S$ 预合成给出
   $R\operatorname{Hom}_A(\mathcal M[S],C)\simeq
   R\operatorname{Hom}_A(A[\underline S],C)$。
   也可对同一族 $S$ 使用内部派生 Hom 的等价来判定。
2. 包含函子有左伴随 $L_{(A,\mathcal M)}:D(A)\to D(A,\mathcal M)$，后文称为解析化。
3. 若 $A$ 交换，则 $D(A,\mathcal M)$ 有对称幺半张量积，记作
   $\otimes^L_{(A,\mathcal M)}$。在 $D(A)$ 中先作派生张量，再应用 $L_{(A,\mathcal M)}$
   就得到这个张量。这使用解析化的核对与任一复形作派生张量封闭。

**来源.** S26 Proposition 7.5 给出完备模及其派生范畴，交换环的张量结构
使用同一定理的张量相容性。局部化表述见
[第二卷输入定理 D.4](../volume-2/D_precise_input_theorem_register.md)。
关于此张量结构何时可由普通完备模张量的左导出计算，见 S26 Warning 7.6。
例 14.2 的解析性来自 S26 Corollary 6.1(iv) 与 Definition 7.4，例 14.3 来自
Proposition 7.8(i)，例 14.4 来自 Theorem 8.1。

## 14.5 与 solid 的关系

在凝聚整数环上取 $\mathcal M[S]=\mathbb Z^\square[S]$，定义 14.7 恢复固体阿贝尔群。
定义 14.7 只用极不连通测试空间，与第十二章用所有 profinite 空间的判别相容，
见 S26 Proposition 5.6、Theorem 5.8(i) 和 Proposition 7.5。

## 14.6 实数方向的警告

经典有界实值 Radon 测度给出的 $(\underline{\mathbb R},\mathcal M_1)$ 未满足解析环
公理（S26 Example 7.10）。S26 Theorem 7.11 改用有限商上带 $\ell^q$ 界的测度，再在
$0<q<p\le1$ 取滤过余极限。该构造及其解析环判别在
[第二卷第五章](../volume-2/05_liquid_vector_spaces.md)展开。

## 14.7 允许的测度决定解析模

同一个离散环可以有不同的解析结构。下一章让有界元素的选择参与解析结构，再计算一个
有理开集上的局部坐标。

## 练习

[查看本章解答](SOLUTIONS.md#第十四章)

<div data-mb-exercise="v1-14-1">

**练习 14.1.** 检查 $\mathbb Z^\square$-测度理论把有限不交并变为乘积。

</div>

<div data-mb-exercise="v1-14-2">

**练习 14.2.** 比较固体阿贝尔群定义与解析模定义中的 Hom 判别。

</div>

<div data-mb-exercise="v1-14-3">

**练习 14.3.** 设 $A$ 为有限生成 $\mathbb Z$-代数。解释 $A^\square[S]=\varprojlim_iA[S_i]$ 为什么可视为 $A$-值测度。

</div>

<div data-mb-exercise="v1-14-4">

**练习 14.4.** 说明为什么实数上的 Radon 测度理论不应被未经证明地当作 analytic ring。

</div>
