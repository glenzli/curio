# 第十三章：固体张量积

将两个可数整数乘积作普通张量，一个截面只能给出有限个秩一矩阵的和。
固化后的张量还含有无限单位矩阵。第 13.3 节用这一算例说明为何定义固体张量时要
先在凝聚范畴作张量，再作固化。
判断这个例子时可以逐列看。一个有限张量和的所有列落在有限维有理子空间内，
而单位矩阵的列向量线性无关。

## 13.1 完备张量积

设 $M,N\in\mathbf{Solid}$。

**定义 13.1.** $M$ 与 $N$ 的固体张量积定义为

$$
M\otimes^\square N
=
(M\otimes N)^\square.
$$

其中右侧先在 $\mathbf{CondAb}$ 中取张量积，再固化。

若考虑派生范畴，则定义派生固体张量积为

$$
M\otimes_{\mathbb Z}^{L,\square}N
=
(M\otimes_{\mathbb Z}^{L}N)^{L\square},
$$

其中 $(-)^{L\square}$ 是派生固化函子，即
$D(\mathbf{Solid})\hookrightarrow D(\mathbf{CondAb})$ 的左伴随。
该反射的存在及其与普通固化的比较使用 S26 Theorem 5.8(ii)。

**注 13.2.** 这个定义表达了“先张量，再完备化”的思想。普通张量积可能离开固体范畴，因此需要再固化。

## 13.2 对称幺半结构

**输入定理 13.3（Scholze）.** $\mathbf{Solid}$ 上的 $\otimes^\square$ 使其成为对称幺半范畴。派生范畴 $D(\mathbf{Solid})$ 上有相应的派生对称幺半结构。

S26 Theorem 6.2 的结论是普通固化与派生固化分别为对称幺半函子。因此自然映射

$$
(M\otimes N)^\square
\to
(M^\square\otimes N^\square)^\square
$$

为同构。[Scholze，Lecture VI](https://arxiv.org/html/2605.03658v1)

## 13.3 自由固体对象上的计算

若 $S,T$ 是 profinite 集合，则有自然同构

$$
\mathbb Z^\square[S]\otimes^{L,\square}\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

由命题 9.4 和自由对象的泛性质，
$\mathbb Z[\underline S]\otimes\mathbb Z[\underline T]\cong\mathbb Z[\underline{S\times T}]$，
其中生成元对 $(s,t)$ 来自两支生成元的张量。附录 E 的命题 E.10 给出自由凝聚群
平坦性，所以这条普通张量公式也计算派生张量。输入定理 12.9 给出
$\mathbb Z^\square[S]$ 的固体性，S26 Theorem 5.8(ii) 保证其零次复形是固体复形。
对任意固体复形 $C$，定义 12.5 给出
从 $\mathbb Z^\square[S]$ 与从 $\mathbb Z[\underline S]$ 到 $C$ 的派生 Hom
等价。由派生反射的泛性质，$\mathbb Z[\underline S]^{L\square}$ 正是放在
零次的 $\mathbb Z^\square[S]$。因此应用定理 13.3 的派生幺半性即可得到所示同构。

**输入定理 13.4（Scholze）.** 在本卷固定的 $\kappa$ 层级中，对基数均小于
$\kappa$ 的集合 $I,J$，有

$$
\left(\prod_I\underline{\mathbb Z}\right)
\otimes^{L,\square}
\left(\prod_J\underline{\mathbb Z}\right)
\simeq
\prod_{I\times J}\underline{\mathbb Z}.
$$

**来源.** S26 Proposition 6.3。该公式应用于 solid 派生张量，且说明左侧的高阶同调消失。
它对照了由有限商测度自然诱导的外积映射；本书所用的大小和函子性条件见
[第二卷的输入定理 D.3](../volume-2/D_precise_input_theorem_register.md)。

**例 13.4A（普通张量可能离开固体范畴）.** 令
$P=\prod_{n\ge1}\underline{\mathbb Z}$。输入定理 12.9 给出 $P$ 的固体性。
第九章的张量积先逐对象取张量再层化。任一单点的有限联合满射覆盖有一个非空覆盖源，
从它选一点，就得到恒等覆盖的细化。由第四章的局部表示和局部零判据，层化前后的
单点截面相同，故 $(P\otimes P)(*)=\mathbb Z^{\mathbb N}\otimes_{\mathbb Z}\mathbb Z^{\mathbb N}$。
由 S26 Theorem 6.2 的派生相容性，$(P\otimes P)^\square$ 是
$P\otimes^{L,\square}P$ 的零次上同调，所以输入定理 13.4 给出
$(P\otimes P)^\square(*)\cong\mathbb Z^{\mathbb N\times\mathbb N}$。沿固化单位，
纯张量 $a\otimes b$ 的第 $(i,j)$ 项为 $a_i b_j$，由两个坐标投影诱导。
所以任一像元素都是有限个这种矩阵的和，它的各列在 $\mathbb Q^{\mathbb N}$ 中张成
有限维子空间。无限单位矩阵的列是线性无关的，因而不在像中。固化单位在单点上的
截面映射未满，故 $P\otimes P$ 不是固体对象。

## 13.4 固体环与固体模

**定义 13.5.** 固体环是 $\mathbf{Solid}$ 中的交换环对象，即固体阿贝尔群 $R$，配备乘法和单位

$$
R\otimes^\square R\to R,
\qquad
\mathbb Z^\square\to R.
$$

这里 $\mathbb Z^\square$ 表示 $\underline{\mathbb Z}$ 的固化，是固体张量结构的单位。
由 $\underline{\mathbb Z}\cong\mathbb Z[\underline *]$ 和输入定理 12.9，这个固化是
$\mathbb Z^\square[*]\cong\underline{\mathbb Z}$。符号 $\mathbb Z^\square$ 强调此处的张量结构。

**定义 13.6.** 若 $R$ 是固体环，固体 $R$-模是 $\mathbf{Solid}$ 中的 $R$-模对象。

这给出范畴

$$
\mathbf{SolidMod}_R.
$$

当 $R=\underline{\mathbb Z}^\square$ 时，$\mathbf{SolidMod}_R$ 就是 $\mathbf{Solid}$。

## 13.5 固体化与完成

通常拓扑的实数群是完备的拓扑群，且 $\underline{\mathbb R}(*)=\mathbb R$。
S26 Corollary 6.1(iii) 却给出 $(\underline{\mathbb R})^{L\square}\simeq0$。
因此指定的测度会改变参与张量的对象。要给实分析建立保留实数的完备性条件，
下一章改用解析环指定测度。[Scholze，Lecture VI](https://arxiv.org/html/2605.03658v1)

## 13.6 张量后再固化

固化后的张量使测度对象在取外积时仍留在固体范畴中。后续将保留这种张量与反射
的相容性，并把作为输入的整值测度替换为依赖系数环的测度。

## 练习

[查看本章解答](SOLUTIONS.md#第十三章)

<div data-mb-exercise="v1-13-1">

**练习 13.1.** 说明为什么 $M\otimes N$ 对固体 $M,N$ 不必先验固体，因此定义中需要固化。

</div>

<div data-mb-exercise="v1-13-2">

**练习 13.2.** 假设 $\mathbb Z^\square[S]\otimes^{L,\square}\mathbb Z^\square[T]\simeq\mathbb Z^\square[S\times T]$，证明有限离散 $S,T$ 情形与普通自由阿贝尔群张量积一致。

</div>

<div data-mb-exercise="v1-13-3">

**练习 13.3.** 写出固体环定义中的结合律、交换律和单位律。

</div>
