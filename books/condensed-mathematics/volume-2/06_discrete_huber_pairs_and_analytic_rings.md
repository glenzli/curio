# 第六章：离散 Huber pair 与解析环

单个离散环 $A$ 不能区分哪些元素在 valuation 下应当有界，也不能记录仿射空间的
rational 子域。加入整闭子环 $A^+$ 得到 Huber pair 后，条件 $|A^+|\le1$ 选出
$\operatorname{Spa}(A,A^+)$ 的点；再指定 $|g_i|\le|f|\ne0$，便得到可由分式坐标环
描述的 rational subset。几何化的关键正是让解析模随这些局部化下降。

第一卷第十五章已给出 Huber pair 与 valuation 的入口，第三、四章则提供 analytic ring
和 localization 的正式语言。我们先陈述从 $(A,A^+)$ 构造
$(A,A^+)^\square$ 的外部输入，再逐步写出 rational localization 的坐标环
和 Čech nerve。附录 Y 从交叠上的局部化相容性和有限覆盖的联合保守性推出
范畴下降。

## 6.1 离散 Huber pair

**定义 6.1.** 离散 Huber pair 是一对

$$
(A,A^+)
$$

其中 $A$ 是带离散拓扑的交换有单位环，$A^+\subset A$ 是含单位的子环且在
$A$ 中整闭，即 $A$ 中每个在 $A^+$ 上整的元素已经属于 $A^+$。离散拓扑下，
$A$ 的每个元素都幂有界。一个离散 Huber pair 的态射是把 $A^+$ 映入
$B^+$ 的环同态 $A\to B$。

典型例子：

1. $(\mathbb Z,\mathbb Z)$。
2. 对任意离散环 $A$，取 $(A,A)$。
3. 对 $\mathbb Z$-代数 $A$，取 $(A,A_{\mathbb Z}^+)$，其中 $A_{\mathbb Z}^+$
   是 $\mathbb Z$ 在 $A$ 中像的整闭包。

## 6.2 Spa

**定义 6.2.** $\operatorname{Spa}(A,A^+)$ 是 $A$ 上满足

$$
|a|\le1,\qquad a\in A^+
$$

的乘法 valuation 等价类集合。valuation 取值于全序交换群添上一个最小元
$0$，保 $0,1$，满足乘法性和 $|a+b|\le\max(|a|,|b|)$。等价的 valuation
在 $A$ 上给出同一个大小比较关系。

rational subset 形如

$$
U\left(\frac{g_1,\ldots,g_n}{f}\right)
=
\{x\mid |f(x)|\ne0\ \text{且对每个 }1\le i\le n,\ |g_i(x)|\le |f(x)|\}.
$$

这里 $f,g_1,\ldots,g_n\in A$。当 $n=0$ 时没有分子不等式，点集由
$|f(x)|\ne0$ 给出。这些集合构成拓扑基。取 $n=0,f=1$ 得到整空间。
两个 rational subset 的交可用分母 $ff'$ 和分子
$g_if'$、$g'_jf$ 表示，因为两个分母非零时可相消。

## 6.3 解析环构造

**输入定理 6.3（Scholze）.** 离散 Huber pair $(A,A^+)$ 可函子性地给出解析环

$$
(A,A^+)^\square.
$$

对有限生成 $\mathbb Z$-代数 $A$，沿用第一卷的记号
$A^\square=(A,A)^\square$，其测度对象为
$A^\square[S]=\varprojlim_i A[S_i]$。另以
$(A,A_{\mathbb Z}^+)^\square$ 表示相对 $\mathbb Z$ 的解析结构，原讲义也
记作 $(A,\mathbb Z)_\square$。构造和两个特例见 S26 Proposition 7.8、
Remark 7.9、Theorem 8.1 与 Lecture IX 开头。

## 6.4 Rational localization

设

$$
U=U\left(\frac{g_1,\ldots,g_n}{f}\right)
\subset\operatorname{Spa}(A,A^+).
$$

几何上，$U$ 对应于把 $f$ 变为可逆并要求 $g_i/f$ 有界。相应的离散 Huber pair
$(B,B^+)$ 取 $B=A[1/f]$，而 $B^+$ 是 $A^+[g_1/f,\ldots,g_n/f]$
在 $B$ 中的整闭包。这里 $A^+$ 取它在 $B$ 中的像。
一个处于 $U$ 的 valuation 唯一延拓到 $A[1/f]$，并在该子环上有界。
若 $b$ 在该子环上整但 $|b|>1$，其首一方程左端的最高次幂将严格超过所有其他项，
与 valuation 不等式矛盾。因此 valuation 在 $B^+$ 上亦有界。相反，$B^+$ 上
有界的 valuation 限制到 $A$ 后属于 $U$。所得
$\operatorname{Spa}(B,B^+)\simeq U$ 是同胚，见 S26 Proposition 9.3。
令 $D(U)=D((B,B^+)^\square)$。该 Huber pair 的态射诱导解析环映射

$$
(A,A^+)^\square\to(B,B^+)^\square.
$$

**输入定理 6.4（Scholze）.** 忘却函子 $D(U)\to D((A,A^+)^\square)$
全忠实。其左伴随是沿上述解析环映射的解析张量换底，记为限制 $M\mapsto M|_U$。
该局部化与离散 Huber pair 的换底相容。见 S26 Propositions 10.1–10.2。

设 $L_B$ 表示目标解析环 $(B,B^+)^\square$ 的解析化。沿第三章 §3.5 的伴随，
先把全局解析模 $M$ 视为凝聚 $A$-模，再计算

$$
M|_U\simeq L_B(B\otimes_A^L M).
$$

底环沿 $A\to A[1/f]$ 扩张，目标测度由局部有界子环 $B^+$ 确定。
例如在 §6.6 的 $U(T/1)$ 上，普通扩张是恒等，目标解析化改变的是测度。

## 6.5 Čech 下降

**输入定理 6.5（Scholze）.** 若 $\{U_i\}$ 是 $\operatorname{Spa}(A,A^+)$ 的
有限 rational 覆盖，则限制给出等价

$$
D((A,A^+)^\square)
\xrightarrow{\ \sim\ }
\operatorname{Tot}\left(
\prod_iD(U_i)\rightrightarrows
\prod_{i,j}D(U_i\cap U_j)
\rightrightarrows\cdots
\right)
$$

见 S26 Theorem 9.8 与 Lecture X。RC26 Theorem 5.6.8 给出 light 口径下
的相应结果。此处在稳定 $\infty$-范畴中取 totalization，包含对象、态射和
高阶相容数据。附录
[G](G_cech_descent_and_totalization.md) 展开这些数据，附录
[Y](Y_rational_descent_proof_modules.md) 给出从相容局部化到有限交叠粘合的证明。

**例 6.6（在整数底上的两开覆盖）.** 在 $\operatorname{Spa}(\mathbb Z,\mathbb Z)$
中取 $U_2=U(1/2)$ 和 $U_3=U(1/3)$，即分别要求 $|2|=1$ 和 $|3|=1$。
对任一赋值，$1=|3-2|\le\max(|2|,|3|)\le1$，所以它至少属于一块。
交集是 $U(1/6)$。由 §6.4，这三块上底层环和有界子环分别同为
$\mathbb Z[1/2]$、$\mathbb Z[1/3]$、$\mathbb Z[1/6]$。

写 $D_2,D_3,D_6$ 表示这三块的解析模导出范畴。定理 6.5 及二开覆盖的
有限交叠计算给出 $D(\mathbb Z^\square)\simeq D_2\times_{D_6}D_3$。
例如单位对应两个局部单位及其在 $D_6$ 中的标准识别。这里的拉回在
$\infty$-范畴的范畴中计算，包含对象和映射空间。
[附录 Y 的有限交叠计算](Y_rational_descent_proof_modules.md)

再取全局单位上的乘二映射，令 $C$ 是它的余纤维。限制保单位和余纤维，
所以在 $U_2$ 上得到 $\underline{\mathbb Z[1/2]}$ 上乘 $2$ 的余纤维。
由于 $2$ 可逆，余纤维为零。在 $U_3$ 上乘 $2$ 是单射，其余纤维是零次的
$\underline{\mathbb Z/2}$。在交上两者都限制为零。这组局部对象加上交上的
等价，便重新确定 $C$。

## 6.6 例子：$\mathbb Z[T]$ 的两个离散 Huber pair

令 $A=\mathbb Z[T]$。这里必须区分

$$
(A,A)
\qquad\text{与}\qquad
(A,\mathbb Z).
$$

$(A,A)$ 要求 $|T|\le1$，给出仿射概形的离散 adic 图表。
$(A,\mathbb Z)$ 只要求整数有界，允许 $|T|>1$ 的赋值。
对一般有限型 $\mathbb Z$-代数，第二个正子环是 $\mathbb Z$ 在 $A$ 中像的
整闭包 $A_{\mathbb Z}^+$。本例中它就是 $\mathbb Z$，因为正次数多项式代入
一个首一整系数方程后，首项次数严格高于其余各项。

例如，固定素数 $\ell$，将 $T$ 送到 $\ell^{-1}\in\mathbb Q_\ell$，
再取 $\ell$-进 valuation，可得相对解析图表中的一个点。它满足
$|\mathbb Z|_\ell\le1$，而 $|T|_\ell=\ell$。
因此 $\operatorname{Spa}(A,A)$ 是相对图表中的真 rational 开子集 $U(T/1)$。

测度对象也能检测两种结构的差别。取 $S=\mathbb N\cup\{\infty\}$ 为离散
$\mathbb N$ 的一点紧化。整值连续函数由在 $\infty$ 的取值及各点有限支撑
的偏差决定，故 $C(S,\mathbb Z)\cong\mathbb Z\oplus\bigoplus_{\mathbb N}\mathbb Z$。
由 S26 Proposition 7.8 的测度公式和 Lecture VIII 中对两种结构的计算，在
单点上，测度比较映射在这组基下是

$$
\left(\prod_{n\ge0}\mathbb Z\right)\otimes_{\mathbb Z}\mathbb Z[T]
\longrightarrow \prod_{n\ge0}\mathbb Z[T].
$$

左侧每个元素只涉及有限多个幂次 $T^k$，故像中的多项式序列具有统一次数上界。
右侧的 $(T^n)_{n\ge0}$ 没有这种上界，故比较映射不满。第七章通过沿开嵌入
的 $j_!$ 构造紧支撑推前。

## 6.7 Rational 图册上的解析模

第四章在一个给定的解析环上，从凝聚模选出满足测度延拓判别的解析模。
第六章先有这样的全局范畴，再对每个有理开集改变坐标和测度，得到不同的限制函子。
要把这些函子用于下降，还需要交叠上的限制相容，并用整组覆盖检测全局零对象。
附录 Y 用这两项输入重建全局范畴。
第七章将对 $\mathbb Z[T]$ 的有界图表计算沿开嵌入的紧支撑推前。

## 练习

[查看本章解答](SOLUTIONS.md#第六章)

<div data-mb-exercise="v2-6-1">

**练习 6.1.** 写出 valuation 的乘法性和三角不等式。

</div>

<div data-mb-exercise="v2-6-2">

**练习 6.2.** 对 $U(g/f)$，解释条件 $|g(x)|\le|f(x)|\ne0$ 的含义。

</div>

<div data-mb-exercise="v2-6-3">

**练习 6.3.** 对 $(\mathbb Z,\mathbb Z)$，比较平凡 valuation、$p$-进型 valuation 与
支撑在 $(p)$ 的 valuation，并说明通常的 Archimedean 绝对值为什么不满足
$|\mathbb Z|\le1$，因而不定义该 Spa 的点。

</div>

<div data-mb-exercise="v2-6-4">

**练习 6.4.** 在例 6.6 中把两块上的单位粘合。证明加法群的序列
$0\to\mathbb Z\to\mathbb Z[1/2]\oplus\mathbb Z[1/3]\to\mathbb Z[1/6]\to0$
正合，最后一个非零箭头取两次限制之差。指出解析模的粘合使用哪个范畴论结论。

</div>
