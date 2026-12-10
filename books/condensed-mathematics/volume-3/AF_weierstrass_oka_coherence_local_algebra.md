# 附录 AF：Weierstrass 与 Oka coherence 的局部代数

## AF.0 目标

附录 AB 把 Oka coherence 作为输入。本附录把其局部代数证明拆得更细：Weierstrass division 如何控制关系，为什么 $\mathcal O$ 的有限生成关系 sheaf 仍有限生成。

本附录以 Weierstrass preparation 与带余除法为输入，证明收敛幂级数环的 Noether 性。
结构层的相干性还需要 AB.2 的 Oka 定理。

## AF.1 Distinguished power series

设

$$
R_{n-1}=\mathbb C\{z_1,\ldots,z_{n-1}\}.
$$

**定义 AF.1.** 元素

$$
f\in R_{n-1}\{z_n\}
$$

称为关于 $z_n$ 的 distinguished polynomial，若

$$
f=z_n^d+a_{d-1}z_n^{d-1}+\cdots+a_0,
$$

且每个 $a_i\in R_{n-1}$ 在原点消失。

**输入定理 AF.2（Weierstrass division）.** 若 $f$ 是 distinguished polynomial，则对每个

$$
g\in\mathbb C\{z_1,\ldots,z_n\}
$$

存在唯一

$$
q\in\mathbb C\{z_1,\ldots,z_n\},\qquad
r\in R_{n-1}[z_n],\quad \deg_{z_n}r<d,
$$

使

$$
g=qf+r.
$$

## AF.2 有限模的关系控制

**命题 AF.3.** 设 $R=\mathbb C\{z_1,\ldots,z_n\}$，$f\in R$ 是 distinguished polynomial。则 $R/(f)$ 作为 $R_{n-1}$-模由

$$
1,z_n,\ldots,z_n^{d-1}
$$

生成。

**证明.** 对 $g\in R$ 用 AF.2 写 $g=qf+r$，其中 $\deg_{z_n}r<d$。在 $R/(f)$ 中，$g$ 的类等于 $r$ 的类，而 $r$ 是 $1,\ldots,z_n^{d-1}$ 的 $R_{n-1}$-线性组合。证毕。

**命题 AF.4.** 若 $R_{n-1}$ coherent，则 $R/(f)$ 作为 $R$-模 coherent。

**证明.** 由余数唯一性，$R/(f)$ 在 $R_{n-1}$ 上以 $1,z_n,\ldots,z_n^{d-1}$ 为基。
对任意 $R$-线性映射 $R^m\to R/(f)$，先模去 $(f)$，得到两个有限自由
$R_{n-1}$-模之间的映射。由 $R_{n-1}$ coherent，约化后映射的核有限生成。
选取这些生成元在 $R^m$ 中的提升，再加上 $f e_1,\ldots,f e_m$，便生成原映射的核。证毕。

## AF.3 Oka coherence 归纳骨架

**输入定理 AF.5（Noether normalization for convergent power series，局部形式）.** 对 $R=\mathbb C\{z_1,\ldots,z_n\}$ 中非零理想 $I$，经过线性坐标变化后，可取 $f\in I$ 为关于 $z_n$ 的 distinguished polynomial。

对非零真理想取非零 $g\in I$。沿 $g$ 的最低非零齐次项不消失的方向取新 $z_n$ 轴，
则 $g$ 限制到该轴后有有限消失阶。Weierstrass preparation 将 $g$ 写成单位乘以
distinguished polynomial，故后者也在 $I$ 中。单位理想可直接由 $1$ 生成。

**定理 AF.6（收敛幂级数环的 Noether 性）.** 对每个 $n\ge0$，
$R_n=\mathbb C\{z_1,\ldots,z_n\}$ 是 Noetherian 环，因而是相干环。

**证明.** 从 $R_0=\mathbb C$ 归纳。给定 $R_n$ 的非零真理想 $I$，用 AF.5 取
$f\in I$，使 $R_n/(f)$ 在 $R_{n-1}$ 上有限自由。归纳假设给 $I/(f)$ 在
$R_{n-1}$ 上有限生成，因为它是有限自由模的子模。选其生成元的提升
$g_1,\ldots,g_m\in I$。任一 $g\in I$ 模 $(f)$ 是这些提升的 $R_{n-1}$-线性组合，
故 $I=(f,g_1,\ldots,g_m)$。坐标变化为环同构，因而有限生成性也适用于原理想。证毕。

**边界 AF.7.** 上述归纳使用收敛的商与余数。形式除法只需系数递推，而收敛幂级数
的除法还须控制收敛半径，见附录 AL。层的相干性要求关系能在同一邻域上有限生成。

## AF.4 Sheaf coherence

**输入定理 AF.8（Oka 层相干性）.** 复流形 $X$ 上 $\mathcal O_X$ 是相干环层，
沿用 AB.2。AF.6 保证每个茎内的理想有限生成。Oka 定理还控制局部关系层，给出
能在同一开邻域生成关系层的一组截面。

## 练习

1. 对 $f=z_n^d$ 写出 AF.2 的商和余数。
2. 证明 AF.3。
3. 解释 AF.6 中为什么需要坐标变化。
4. 指出 AF.7 中收敛性问题与形式幂级数情形的区别。
