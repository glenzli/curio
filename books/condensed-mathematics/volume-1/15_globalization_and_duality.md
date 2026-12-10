# 第十五章：全局化与相干对偶纲要

在离散域 $\mathbb Q$ 中，每个素数 $p$ 已经可逆。若还要求 $1/p$ 有界，几何上
是否划出了更小的区域？离散 Huber 对把普通坐标环和有界子环同时记录下来。
本章先计算这个局部化，再用仿射的 $f_!$ 说明这两个环怎样进入推前。
例如 $p$-进赋值满足 $|p|_p<1$，所以要求 $|1/p|\le1$ 会排除这个赋值。

## 15.1 离散 Huber pair

**定义 15.1.** 离散 Huber pair 是一对

$$
(A,A^+)
$$

其中 $A$ 是离散交换环，$A^+\subseteq A$ 是同一单位元下的整闭子环，即 $A$ 中
整于 $A^+$ 的元素全部属于 $A^+$。离散拓扑下，幂有界性对 $A$ 的每个元素都成立。

Scholze 讲义把离散 Huber pair 送到解析环：

$$
(A,A^+)\mapsto (A,A^+)^\square.
$$

对有限生成 $\mathbb Z$-代数 $A$，记 $A_{\mathbb Z}^+$ 为 $\mathbb Z$ 在 $A$ 中像的
整闭包。按 S26 Remark 7.9，$A^\square=(A,A)^\square$ 是例 14.4 的解析环。
相对 $\mathbb Z$ 的解析环另记为 $(A,A_{\mathbb Z}^+)^\square$，S26 在这个情形
使用记号 $(A,\mathbb Z)_\square$。在相对结构中，测度模先取整值测度再扩标量，
即 $\mathbb Z^\square[S]\otimes_{\underline{\mathbb Z}}\underline A$。
在绝对结构中，按例 14.4 直接取有限商上的 $A$ 值权重的逆极限。
两者分别对应 $\operatorname{Spec}A$ 的绝对
和相对 adification。分离有限型情形，绝对 adification 映入相对 adification 为开嵌入，
见 S26 Proposition 9.6；相对空间由此容纳非 proper 边界。
一般离散 Huber pair 的构造见 S26 Definition 9.1 后的有限生成对余极限公式。

## 15.2 Spa 与 rational subsets

**定义 15.2.** 对离散 Huber pair $(A,A^+)$，定义

$$
\operatorname{Spa}(A,A^+)
$$

为 $A$ 上满足 $|a|\le1$（对所有 $a\in A^+$）的 valuation 等价类集合。
这里 valuation 是映射 $|\cdot|:A\to\Gamma\cup\{0\}$，其中 $\Gamma$ 是乘法记号
的全序阿贝尔群，且 $|0|=0$、$|1|=1$、$|ab|=|a||b|$ 和
$|a+b|\le\max(|a|,|b|)$。等价性由在 $A$ 上诱导相同的大小比较关系定义。

在 S26 的离散口径下，对 $f,g_1,\ldots,g_n\in A$，有理子集（rational subset）为

$$
U\left(\frac{g_1,\dots,g_n}{f}\right)
=
\{x\mid |f(x)|\ne0\ \text{且对所有 }i,\ |g_i(x)|\le |f(x)|\}.
$$

这些集合形成拓扑基。允许 $n=0$，此时条件只剩 $|f(x)|\ne0$。
若 $f$ 幂零，则每个赋值都使 $f$ 取值为零，故相应有理开集为空。
谱空间的性质见 S26 Lecture IX。

## 15.3 解析环的局部化

在 $U=U\bigl(\frac{g_1,\ldots,g_n}{f}\bigr)$ 上，$f$ 的值非零且每个 $g_i/f$ 的值
有界。按 S26 Proposition 9.3，对应 Huber 对为 $(B,B^+)$，其中 $B=A[1/f]$，
$B^+$ 是 $A^+[g_1/f,\ldots,g_n/f]$ 在 $B$ 中的整闭包。这里 $A^+$ 取它在 $B$
中的像。解析环之间的映射、模的限制及有理覆盖下降见
[第二卷第六章](../volume-2/06_discrete_huber_pairs_and_analytic_rings.md)。

**例 15.2A.** 取 $(A,A^+)=(\mathbb Q,\mathbb Z)$ 和任一素数 $p$，令 $U=U(1/p)$
表示分子为 $1$、分母为 $p$ 的有理开集。因为 $p\in A^+$，有 $|p|\le1$；
$U$ 再要求 $1\le |p|$，所以恰好选出 $|p|=1$ 的点。平凡赋值属于 $U$，
而 $p$-进赋值满足 $|p|_p=p^{-1}<1$，故 $U$ 是真开子集。
局部化后 $B=\mathbb Q$，$B^+=\mathbb Z[1/p]$，因为后者作为 $\mathbb Z$ 的
局部化在 $\mathbb Q$ 中整闭。这个开集的计算只改变了有界子环。

## 15.4 仿射有限型情形的 $f_!$

设 $A$ 是有限生成 $\mathbb Z$-代数，令

$$
f:\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z.
$$

**输入定理 15.3（Scholze）.** S26 Theorem 8.1 中的限制函子
$j_*:D(A^\square)\hookrightarrow D((A,A_{\mathbb Z}^+)^\square)$
与解析换底 $j^*$ 及边界延拓 $j_!$ 组成伴随链 $j_!\dashv j^*\dashv j_*$。
其中 $j^*=-\otimes^L_{(A,A_{\mathbb Z}^+)^\square}A^\square$ 从相对范畴到
绝对范畴，$j_!$ 与 $j_*$ 沿反方向。这里以及下式带解析环下标的张量均使用第 14.4 节
的解析派生张量。
令

$$
f_!:D(A^\square)\xrightarrow{j_!}
D((A,A_{\mathbb Z}^+)^\square)\longrightarrow D(\mathbb Z^\square),
$$

最后一箭头沿底环映射限制标量。S26 Theorem 8.2 给出下列性质。

1. 与直接和相容。
2. 保持紧对象。
3. 满足投影公式：
   $$
   f_!((M\otimes_{\mathbb Z^\square}^L A^\square)\otimes_{A^\square}^L N)
   \simeq
   M\otimes_{\mathbb Z^\square}^L f_!N.
   $$
   其中 $M\in D(\mathbb Z^\square)$，$N\in D(A^\square)$。
4. 有右伴随 $f^!:D(\mathbb Z^\square)\to D(A^\square)$。

例如 $A=\mathbb Z[T]$ 时，令 $u=T^{-1}$。S26 Observation 8.11 用带 $u$-进拓扑的
Laurent 级数环 $A_\infty=\mathbb Z((u))=\mathbb Z[[u]][1/u]$ 描述无穷远边界。
映射 $A\to A_\infty$ 把多项式的 $T$ 送到 $u^{-1}$，是单射。
$j_!A$ 是此映射在相对解析模派生范畴中的纤维，再沿底环限制标量得到 $f_!A$。
计算参见[第二卷第七章](../volume-2/07_coherent_duality_and_f_shriek.md)。

## 15.5 相干对偶

给定 $f_!\dashv f^!$，便可把底范畴单位模的像 $f^!\mathbb Z^\square$
作为相对对偶对象研究。第二卷第七章从仿射情形及其伴随展开，
[第三卷第五章](../volume-3/05_serre_duality.md)讨论复几何中的相干对偶。

## 15.6 边界项进入推前

上例的边界纤维位于相对解析模范畴，其构造依赖绝对与相对解析结构之间的伴随。
要从仿射例子继续做全局运算，还要处理有理覆盖上的下降。第二卷从这些解析局部化
问题出发。

## 练习

[查看本章解答](SOLUTIONS.md#第十五章)

<div data-mb-exercise="v1-15-1">

**练习 15.1.** 写出 valuation 的三条基本性质，并解释 $\operatorname{Spa}(A,A^+)$ 中条件 $|A^+|\le1$ 的意义。

</div>

<div data-mb-exercise="v1-15-2">

**练习 15.2.** 在例 15.2A 的同一个 Huber 对上改取 $U(p/1)$。计算开集本身和
对应的有界子环，并与 $U(1/p)$ 的结果比较。

</div>

<div data-mb-exercise="v1-15-3">

**练习 15.3.** 写出定义 $j_!A$ 的纤维三角。对
$A=\mathbb Z[T]$，用 $A\to A_\infty$ 的单射性把 $j_!A$ 写成一个余核的移位。

</div>

<div data-mb-exercise="v1-15-4">

**练习 15.4.** 在已有比较同构 $f_!\simeq f_*$ 的 proper 情形中，把
$f_!\dashv f^!$ 的伴随公式改写成普通推前的公式。

</div>
