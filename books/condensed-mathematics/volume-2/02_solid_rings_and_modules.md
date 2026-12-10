# 第二章：solid 环与 solid 模

第一章得到的反射子范畴若不对乘法闭合，就只能分类对象，不能承载代数。普通派生张量
$M\otimes^L_{\mathbb Z}N$ 可能离开 solid 子范畴；因此候选乘积必须先在
$D(\mathbf{CondAb})$ 中张量，再施加 $L^\square$。真正非形式的步骤是证明 localization
核为张量理想，使结合律、对称性和单位能够从环境范畴下降。

我们调用第一章的 solidification，以及第一卷第九至十三章的凝聚张量、派生张量和
自由 solid 对象。Scholze 的幺半 localization 与自由对象乘法公式保留为外部输入；
接受它们后，solid 环、solid 模和相对 solid 张量的定义及类型检查都是完整的形式推论。
$p$-进整数与有限生成代数将同时说明这种反射和 ordinary completion 不是同一操作。

## 2.1 solid 张量积

设 $M,N\in D_{\square}(\mathbb Z)$。

**定义 2.1.** 派生 solid 张量积定义为

$$
M\otimes_{\mathbb Z}^{L,\square}N
=
L^\square(M\otimes_{\mathbb Z}^{L}N).
$$

这里右侧先在 $D(\mathbf{CondAb})$ 中取普通派生张量积，再做派生 solidification。

**输入定理 2.2（Scholze）.** $D_{\square}(\mathbb Z)$ 在 $\otimes_{\mathbb Z}^{L,\square}$ 下成为闭对称幺半范畴，单位对象是 $\mathbb Z^\square$。

**证明说明.** 若 $L^\square f$ 为等价，则 $K=\operatorname{cofib}(f)$ 的固化是零。
S26 Theorem 6.2 的张量理想性使 $K\otimes_{\mathbb Z}^LY$ 的固化也为零，
所以张量 $Y$ 后再做固化仍倒置 $f$。两个因子都可以这样替换，原张量的
结合与对称约束才下降。该输入也给出心脏层 solid 张量
$(M\otimes_{\mathbb Z}N)^\square$ 与其导出的比较。

## 2.2 自由 solid 对象的乘法公式

**输入定理 2.3（Scholze）.** 若 $S,T$ 是 profinite 集合，则

$$
\mathbb Z^\square[S]\otimes_{\mathbb Z}^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

特别地，若

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z},
\qquad
\mathbb Z^\square[T]\cong\prod_J\underline{\mathbb Z},
$$

则

$$
\left(\prod_I\underline{\mathbb Z}\right)
\otimes_{\mathbb Z}^{L,\square}
\left(\prod_J\underline{\mathbb Z}\right)
\simeq
\prod_{I\times J}\underline{\mathbb Z}.
$$

在有限商上，这个比较把两份测度送到外积，一对点的权重是两坐标权重的乘积。
有限商变粗时各纤维求和，与先乘后沿两个方向求和相容，因此得到自然的外积映射。
定理 2.3 识别的是该映射在 solid 张量中的结果。普通张量的坐标映射可用
练习 2.3 的单位矩阵直接检验。

## 2.3 solid 环

**定义 2.4.** 普通 solid 环是心脏 $\mathbf{Solid}$ 中的交换环对象。具体地，
它由以下数据组成：

1. solid 阿贝尔群 $R$。
2. 乘法
   $$
   R\otimes^\square R\to R.
   $$
3. 单位
   $$
   \mathbb Z^\square\to R.
   $$
4. 结合律、交换律和单位律。

## 2.4 solid 模

**定义 2.5.** 若 $R$ 是普通 solid 环，则普通 solid $R$-模是
$\mathbf{Solid}$ 中的 $R$-模对象。其范畴记为

$$
R\text{-}\mathbf{Mod}_{\square}.
$$

在稳定范畴中，给定交换代数对象 $B\in D_\square(\mathbb Z)$，记

$$
D_{\square}(B)=\operatorname{Mod}_{B}\bigl(D_\square(\mathbb Z)\bigr).
$$

**命题 2.6.** 对交换代数对象 $B\in D_\square(\mathbb Z)$，
$D_\square(B)$ 可展示、稳定，带有相对派生 solid 张量积

$$
-\otimes_B^{L,\square}-.
$$

**证明.** 由定理 1.5、2.2 与附录 V 的定理 V.9，底范畴可展示、稳定且张量逐变量保余极限。
可展示性与相对对称幺半张量随即来自一般模范畴构造。模的有限极限和有限余极限
在底范畴中计算，故模范畴稳定。相对张量逐变量保余极限，由伴随函子定理得到
闭结构。[Higher Algebra，Corollary 4.2.3.7 与 Theorem 4.5.2.1](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 2.5 例子

**例 2.7.** $\mathbb Z^\square$ 是初始 solid 环。$\mathbb Z^\square$-模就是 solid 阿贝尔群。

**例 2.8（整数的两种运算）.** 固体化固定 $\underline{\mathbb Z}$，
因为 $\mathbb Z^\square[\ast]=\underline{\mathbb Z}$ 已经 solid。
另一方面，对素数 $p$ 作 $p$-进完备化给出

$$
\underline{\mathbb Z_p}\cong
\varprojlim_{m\ge1}\underline{\mathbb Z/p^m\mathbb Z}.
$$

这里凝聚化逐测试对象保持逆极限。$\mathbf{Solid}$ 在凝聚阿贝尔群中对余核与
极限封闭，所以各 $\underline{\mathbb Z/p^m\mathbb Z}$ 和它们的逆极限都 solid。
单点上，$\underline{\mathbb Z}$ 的值可数，而 $\underline{\mathbb Z_p}$ 的值包含
由 $0,1$ 数位组成的所有 $p$-进展开，因此两者不同构。
[S26 Theorem 5.8(i)](https://arxiv.org/abs/2605.03658v1)

**例 2.9.** 若 $A$ 是有限生成 $\mathbb Z$-代数，则第一卷中的

$$
A^\square[S]=\varprojlim_iA[S_i]
$$

给出一套以 $\underline A$ 为底环的测度。第六章把相应解析环写为
$A^\square=(A,A)^\square$，再讨论同一底环搭配其他有界子环 $A^+$ 时的
测度对象。

**例 2.10（$p$ 进与 $\ell$ 进整数的张量）.** 取不同素数 $p,\ell$。例 2.8 给出两个
solid 对象 $\underline{\mathbb Z_p}$ 与 $\underline{\mathbb Z_\ell}$。在单点上，
普通派生张量的零次上同调为 $\mathbb Z_p\otimes_{\mathbb Z}\mathbb Z_\ell$。
单点的覆盖筛含恒等态射，所以张量预层的层化保持这个截面值。
纯张量 $1\otimes1$ 在进一步有理化后是两个非零向量的纯张量，因而非零。

对同一对对象，S26 Example 6.4 给出
$$
\underline{\mathbb Z_p}\otimes_{\mathbb Z}^{L,\square}\underline{\mathbb Z_\ell}
\simeq0.
$$
把 $\mathbb Z[[U]]$ 视为按系数取乘积拓扑的凝聚环。求值
$\sum_n a_n U^n\mapsto\sum_n a_n p^n$ 连续，因为模 $p^k$ 的求值只用前 $k$
个系数。$p$ 进数位给出连续的集合截面。求值为零时，令
$b_n=-\sum_{j=0}^n a_jp^j/p^{n+1}$，分子可被 $p^{n+1}$ 整除，
逐系数便得到 $\sum a_nU^n=(U-p)\sum b_n U^n$。
各 $b_n$ 只用有限个输入系数，所以这个核的识别也保持拓扑。
乘 $U-p$ 是单射，因为它把非零级数的首项系数乘以 $-p$，而连续截面保证
求值是凝聚满态射。因此余纤维是集中在零次的 $\underline{\mathbb Z_p}$。
对 $V-\ell$ 使用同一计算。

积公式给出两个幂级数环的 solid 张量 $R=\mathbb Z[[U,V]]$。
张量与余纤维相容，所以所求对象由两个两项复形
$[R\xrightarrow{U-p}R]$ 与 $[R\xrightarrow{V-\ell}R]$ 的张量计算。
在各自的两项复形上，从目标项回到源项的恒等映射给出乘法的零同伦。
因此 $U-p$ 与 $V-\ell$ 在所得张量复形上的乘法都零同伦。
由 Bézout 等式，它们有一个常数项为 $1$ 的整系数线性组合，在 $R$ 中可逆。
恒等态射也就零同伦，复形为零。
[Scholze 原讲义，Example 6.4](https://arxiv.org/abs/2605.03658v1)

前三节都依赖指定的整系数测度对象。第三章允许同时更换底环和测度，并给出
导出张量仍可下降所需的公理。

## 练习

[查看本章解答](SOLUTIONS.md#第二章)

<div data-mb-exercise="v2-2-1">

**练习 2.1.** 证明有限离散 $S,T$ 情形下，定理 2.3 退化为普通自由阿贝尔群张量公式。

</div>

<div data-mb-exercise="v2-2-2">

**练习 2.2.** 写出 ordinary solid 环定义中的结合律交换图。

</div>

<div data-mb-exercise="v2-2-3">

**练习 2.3.** 取 $I=J=\mathbb N$。证明坐标映射
$\left(\prod_I\mathbb Z\right)\otimes_{\mathbb Z}\left(\prod_J\mathbb Z\right)
\to\prod_{I\times J}\mathbb Z$ 的像不包含无限单位矩阵。

</div>

<div data-mb-exercise="v2-2-4">

**练习 2.4.** 比较 $p$-进完备化和 solidification 的泛性质。

</div>
