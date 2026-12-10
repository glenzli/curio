# 第十二章：固体阿贝尔群

给每个有限离散商 $S_i$ 的点赋整系数，再要求粗化商时把同一纤维的系数相加。
即使这组相容系数在每层都有限，也可能需要无限多点来记录它。把各层自由群取逆极限，
得到测度对象 $\mathbb Z^\square[S]$。它把有限 Dirac 组合放入更大的系数对象，
固体性则用延拓到这个测度对象的泛性质定义。

本章测试对象属于 $\mathbf{ProFin}_\kappa$，测度对象的乘积分解采用基数小于
$\kappa$ 的指标集。固定层级的小极限、余极限及跨层级过渡均依附录 A 的约定。

## 12.1 从自由凝聚群到自由固体群

设 $S\in\mathbf{ProFin}_\kappa$。写作逆极限

$$
S=\varprojlim_i S_i,
$$

其中 $S_i$ 遍历 $S$ 的有限离散商，过渡映射来自有限开闭分割的细化。

第七章中，$\mathbb Z[\underline S]$ 表示由凝聚集合 $\underline S$ 生成的自由凝聚阿贝尔群。固体理论引入另一个对象：

**定义 12.1.** profinite 集合 $S=\varprojlim_i S_i$ 上的整值测度对象定义为

$$
\mathbb Z^\square[S]
=
\varprojlim_i \mathbb Z[\underline{S_i}]
$$

其中极限在 $\mathbf{CondAb}$ 中取。商映射 $S_j\to S_i$ 诱导把基元
$[s]$ 送到 $[\bar s]$ 的态射，因此在有限商上沿纤维相加。测试取值保持这个极限，
因为命题 7.3 将它表示成 Hom。输入定理 12.9 给出此对象的自由固体泛性质。

各有限商的 Dirac 映射相容，因而给出凝聚集合态射

$$
\underline S\longrightarrow U(\mathbb Z^\square[S]),
$$

其中 $U$ 是忘却函子。由自由对象的泛性质得到凝聚阿贝尔群态射

$$
\mathbb Z[\underline S]\to \mathbb Z^\square[S].
$$

**注 12.2.** 当 $S$ 是有限离散集合时，系统稳定，故

$$
\mathbb Z^\square[S]\cong \mathbb Z[\underline S].
$$

差异只在无限 profinite 集合上出现。

## 12.2 整值测度

令

$$
C(S,\mathbb Z)
$$

表示从 profinite 集合 $S$ 到离散群 $\mathbb Z$ 的连续函数构成的阿贝尔群。

**命题 12.3.** $\mathbb Z^\square[S]$ 的全局截面可理解为

$$
M(S,\mathbb Z)=\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z),
$$

即 $S$ 上的整值测度群。

**证明.** 若 $S=\varprojlim_i S_i$，则

$$
C(S,\mathbb Z)=\varinjlim_i C(S_i,\mathbb Z)
$$

因为连续映射 $S\to\mathbb Z$ 的各纤维开闭且只有有限多个。把这些纤维作为
一个有限开闭划分，便得到它所经的有限商。若两条函数在 $S$ 上的拉回相等，则它们
在共同细化后的商上已相等，因为 $S$ 到该商的映射满射。于是

$$
\varprojlim_i \mathbb Z[S_i]
\cong
\varprojlim_i \operatorname{Hom}(C(S_i,\mathbb Z),\mathbb Z)
\cong
\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z).
$$

其中有限商上的同构由
$(a_s)_s\mapsto(f\mapsto\sum_{s\in S_i}a_sf(s))$ 给出。按这个配对，
合并纤维时对系数求和正是函数拉回的对偶。证毕。

特别地，对开闭子集 $V\subset S$，测度 $\mu$ 赋值 $\mu(\mathbf 1_V)$，
其中 $\mathbf 1_V$ 是 $V$ 的指示函数。互不相交的开闭子集的指示函数相加，
所以这个赋值有限可加。反过来，把任一整数值连续函数按有限个开闭纤维写成
指示函数的线性组合，有限可加性保证细化划分时的取值不变，因而给回 $\mu$。

更一般地，若 $T$ 是 profinite 测试对象，则

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z)).
$$

对有限离散 $S_i$，Yoneda 与命题 3.2A 说明 $\underline{S_i}$ 是
$|S_i|$ 个可表单点的余并。自由群函子保持余并，且
$\mathbb Z[\underline *]\cong\underline{\mathbb Z}$（命题 8.6 的零次情形）。
因此有限直和给出

$$
\mathbb Z[\underline{S_i}](T)
\cong
C(T,\mathbb Z[S_i])
\cong
\operatorname{Hom}(C(S_i,\mathbb Z),C(T,\mathbb Z)),
$$

再对 $i$ 取逆极限。这些同构对测试对象 $T$ 的拉回自然。

## 12.3 固体阿贝尔群的定义

**定义 12.4.** 凝聚阿贝尔群 $A$ 称为固体阿贝尔群，如果对任意
$S\in\mathbf{ProFin}_\kappa$，自然映射

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z^\square[S],A)
\longrightarrow
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong A(S)
$$

是双射。

等价地，任意凝聚集合态射

$$
f:\underline S\to U(A)
$$

都唯一延拓为

$$
\tilde f:\mathbb Z^\square[S]\to A.
$$

**直观说明.** 若 $\mu\in\mathbb Z^\square[S](*)$ 是整值测度，则延拓给出
$\tilde f(*)(\mu)\in A(*)$。取 $\mu=\delta_s$，所得就是 $f$ 在点 $s$ 的值。

## 12.4 复形的固体性

**定义 12.5.** 设 $C\in D(\mathbf{CondAb})$。若对任意 profinite 集合 $S$，自然映射

$$
R\operatorname{Hom}(\mathbb Z^\square[S],C)
\longrightarrow
R\operatorname{Hom}(\mathbb Z[\underline S],C)
$$

是同构，则称 $C$ 为固体复形。

右侧是取值函子 $A\mapsto A(S)$ 的右导出，可写作

$$
R\Gamma(S,C).
$$

**注 12.6.** 这里 $R\operatorname{Hom}(-,C)$ 取值于普通阿贝尔群的派生范畴，
可取[附录 H 的 K-injective 替换](H_exact_sheafification_and_derived_tools.md#h4-sheaf-模与投射平坦分解)
$C\to I^\bullet$，再逐次取 Hom。对 $A[0]$，比较映射的零次同调就是定义 12.4
的映射。因此 $A[0]$ 固体推出 $A$ 固体。反向需要 S26 Theorem 5.8(ii)。

## 12.5 Nöbeling 定理

固体理论依赖一个重要代数事实。

**外部输入定理 12.7（Nöbeling）.** 对任意
$S\in\mathbf{ProFin}_\kappa$，阿贝尔群

$$
C(S,\mathbb Z)
$$

是自由阿贝尔群。

**来源与外部边界.** S26 Theorem 5.4 给出 Bergman 版本证明；A23 Theorem
`Nobeling` 给出可形式化版本。第一卷附录 F、P 证明有限、可数和过滤代数模块，但不承担
任意 profinite 情形的完整超限构造，因此本章按输入定理使用。

**推论 12.8.** 对任意 $S\in\mathbf{ProFin}_\kappa$，存在满足
$|I|<\kappa$ 的集合 $I$，使得

$$
\mathbb Z^\square[S]\cong \prod_I \underline{\mathbb Z}
$$

作为凝聚阿贝尔群成立。

**证明.** 由 Nöbeling 定理，

$$
C(S,\mathbb Z)\cong \bigoplus_I \mathbb Z.
$$

还需检查基的大小没有越过截断。若 $S$ 无限，则

$$
|C(S,\mathbb Z)|
\le |\mathbb Z|^{|S|}
\le 2^{|S|}<\kappa,
$$

最后一步使用 $\kappa$ 为不可数强极限。若 $S$ 有限，则
$|C(S,\mathbb Z)|\le\aleph_0<\kappa$，其中 $S=\varnothing$ 时
$C(S,\mathbb Z)=0$。因此任一基 $I$ 的基数也小于 $\kappa$。

于是对任意 profinite 测试对象 $T$，

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))
\cong
\operatorname{Hom}\left(\bigoplus_I\mathbb Z,C(T,\mathbb Z)\right)
\cong
\prod_I C(T,\mathbb Z)
\cong
\left(\prod_I\underline{\mathbb Z}\right)(T).
$$

这些同构与 $T$ 的拉回相容，因此给出凝聚阿贝尔群同构。
证毕。

## 12.6 固体范畴的结构定理

**外部输入定理 12.9（Scholze）.** 记 $\mathbf{Solid}$ 为固体阿贝尔群构成的全子范畴。则：

1. $\mathbf{Solid}$ 是 $\mathbf{CondAb}$ 的阿贝尔全子范畴。
2. $\mathbf{Solid}$ 在固定 universe 允许的所有极限、余极限和扩张下稳定。
3. 对所有满足 $|I|<\kappa$ 的集合 $I$，对象
   $\prod_I\underline{\mathbb Z}$ 构成一族紧投射生成元。
4. 包含函子
   $$
   \mathbf{Solid}\hookrightarrow \mathbf{CondAb}
   $$
   有左伴随
   $$
   M\mapsto M^\square.
   $$
5. 该左伴随是保持余极限的函子，并满足
   $$
   \mathbb Z[\underline S]^\square\simeq \mathbb Z^\square[S].
   $$

**来源与外部边界.** 这是 S26 Theorem 5.8(i) 的固定 $\kappa$-层级版本；紧投射
对象的精确描述还见 Corollary 6.1(i)。证明使用 Nöbeling 定理、固体复形判别以及对
$\mathbb Z^\square[S]$ 的派生 Hom 分析。第一卷把该定理作为 solid 理论的外部输入；
第二卷只证明接受输入后的局部化形式后果，不重做 S26 Lecture VI 的核心计算。

## 12.7 固化函子

**定义 12.10.** 左伴随

$$
(-)^\square:\mathbf{CondAb}\to\mathbf{Solid}
$$

称为固化（solidification）函子。

对凝聚阿贝尔群 $M$，自然映射

$$
M\to M^\square
$$

是反射伴随的单位。沿它预合成，对任意固体阿贝尔群 $A$ 都给出双射

$$
\operatorname{Hom}_{\mathbf{Solid}}(M^\square,A)
\cong
\operatorname{Hom}_{\mathbf{CondAb}}(M,A).
$$

## 12.8 从 Dirac 组合到整值测度

$\mathbb Z^\square[S]$ 把有限商上的自由群组成相容逆极限；solid 条件则要求从点的
Dirac 组合出发的映射唯一延拓到这些整值测度。Nöbeling 定理把
$C(S,\mathbb Z)$ 识别为自由阿贝尔群，因而给出
$\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$ 的非典范乘积模型。
反射函子与派生局部化仍是第二卷所登记的外部结构输入。下一章只接受这项输入，并考察
普通张量后再次固化如何在 solid 对象之间产生闭合的乘法。

## 练习

[查看本章解答](SOLUTIONS.md#第十二章)

<div data-mb-exercise="v1-12-1">

**练习 12.1.** 证明当 $S$ 为有限离散集合时，$\mathbb Z^\square[S]\cong\mathbb Z[\underline S]$。

</div>

<div data-mb-exercise="v1-12-2">

**练习 12.2.** 设 $S=\varprojlim_iS_i$。说明为什么连续映射 $S\to\mathbb Z$ 必在某个有限商 $S_i$ 上因子化。

</div>

<div data-mb-exercise="v1-12-3">

**练习 12.3.** 假设 Nöbeling 定理，证明推论 12.8。

</div>

<div data-mb-exercise="v1-12-4">

**练习 12.4.** 设 $A$ 固体，$f:\underline S\to U(A)$ 是凝聚集合态射。
对 $\mu\in M(S,\mathbb Z)$ 定义 $\int_S f\,d\mu\in A(*)$，核对它对测度可加，
并算出对 Dirac 测度的取值。

</div>
