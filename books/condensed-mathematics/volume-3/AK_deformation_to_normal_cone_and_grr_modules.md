# 附录 AK：Deformation to the normal cone 与 GRR 证明模块

## AK.0 目标

附录 AE 把 GRR 作为输入。本附录拆解一种经典证明路线：

1. GRR 对 projective bundle。
2. GRR 对 regular closed immersion。
3. 对正则嵌入，法锥变形把计算归约到法丛零截面。
4. 光滑代数簇之间的射影态射用相对射影嵌入分解。

完整证明仍依赖 Chow/cohomology、Chern class、excess intersection 和 specialization。

## AK.1 Projective bundle 情形

**输入定理 AK.1（projective bundle formula）.** 设 $p:\mathbb P(E)\to X$，$\xi=c_1(\mathcal O_{\mathbb P(E)}(1))$。则

$$
H^\ast(\mathbb P(E),\mathbb Q)
\cong
\bigoplus_{i=0}^{r-1}H^{\ast-2i}(X,\mathbb Q)\xi^i.
$$

**输入定理 AK.2（relative Euler sequence）.** 有 exact sequence

$$
0\to\mathcal O\to p^\ast E\otimes\mathcal O(1)\to T_{\mathbb P(E)/X}\to0.
$$

**命题 AK.3.** GRR 对 projective bundle projection $p$ 可化为 fiber 上 $\mathbb P^{r-1}$ 的积分恒等式。

**证明.** 由 AK.1，任意 cohomology class 可唯一写成 $\sum a_i\xi^i$。pushforward $p_\ast$ 由 fiber integration 决定，满足 $p_\ast(\xi^{r-1})=1$ 和 Segre class 公式。Todd class 由 AK.2 计算。代入 GRR 后化为关于 $\xi$ 的通用多项式恒等式，可在 universal splitting 情形检查。证毕。

## AK.2 Regular immersion 情形

设 $i:Z\hookrightarrow X$ 是 regular immersion，法丛为 $N$。

**输入定理 AK.4（self-intersection formula）.** 对 $\alpha\in H^\ast(Z)$，有

$$
i^\ast i_\ast\alpha=c_c(N)\alpha
$$

其中 $c=\operatorname{rank}N$。

**输入定理 AK.5（Koszul GRR for zero section）.** 对向量丛 $N\to Z$ 的零截面
$s:Z\to N$，用 Koszul 复形和 Thom 类得到带支集的 GRR 公式。忘却支集后，得到
零截面的通常 GRR。

## AK.3 Deformation to the normal cone

**输入定理 AK.6（deformation to the normal cone）.** 对闭嵌入 $i:Z\hookrightarrow X$，
从 $X\times\mathbb A^1$ 沿 $Z\times\{0\}$ 吹起，并删掉 $X\times\{0\}$ 的严格变换，得到

$$
\mathcal D=\operatorname{Bl}_{Z\times\{0\}}(X\times\mathbb A^1)
\setminus\widetilde{X\times\{0\}}.
$$

非零纤维是 $X$，零纤维是法锥 $C_{Z/X}$。族中的 $Z\times\mathbb A^1$ 在非零纤维上
给出 $i$，在零纤维上给出法锥的零截面。若 $i$ 是正则嵌入，则

$$
C_{Z/X}\simeq N_{Z/X}.
$$

**命题 AK.7.** 若 GRR 的带支集构造满足法锥变形比较，则对正则嵌入 $i:Z\to X$ 的
GRR 归结为法丛零截面的 GRR。

**证明.** 比较输入在 $Z\times\mathbb A^1$ 上给出带支集的差类。沿参数 $1$ 与 $0$ 的
精细限制，分别得到原嵌入与零截面的带支集 GRR 差类。由 Chow 群的同伦不变性，这两条
限制都是沿 $Z\times\mathbb A^1\to Z$ 平坦拉回的逆，因而相等。由 AK.5，参数 $0$
的带支集差为零，故参数 $1$ 的差也为零。再忘却支集，得到 $i$ 的 GRR。这里使用的是
带支集差类的比较。见 [Fulton，§15.2](https://doi.org/10.1007/978-1-4612-1700-8)。证毕。

## AK.4 一般 proper morphism

本节和附录 AP 的射影态射采用有整体嵌入 $X\hookrightarrow\mathbb P^N_Y$
的约定。[Stacks Project 的 $H$-projective 定义](https://stacks.math.columbia.edu/tag/01W7)

**命题 AK.8（相对射影嵌入）.** 光滑复代数簇之间的射影态射 $f:X\to Y$ 可写成

$$
X\xrightarrow{i}\mathbb P^N_Y\xrightarrow{p}Y,
$$

其中 $i$ 是正则闭嵌入，$p$ 是射影空间丛投影。

**证明.** 选取定义中的相对射影嵌入 $i$，复合投影即为 $f$。由于
$\mathbb P^N_Y\to Y$ 和 $Y\to\operatorname{Spec}\mathbb C$ 都光滑，
$\mathbb P^N_Y$ 光滑。$X$ 和 $\mathbb P^N_Y$ 都是正则概形，故其间的闭嵌入
$i$ 为正则嵌入。[Stacks Project，Lemma 31.22.12](https://stacks.math.columbia.edu/tag/0E9J) 证毕。

**定理 AK.9（GRR 证明模块）.** 若 GRR 对射影丛投影和正则嵌入成立，且对复合相容，
则 GRR 对光滑复代数簇之间的射影态射成立。

**证明.** 取 AK.8 的分解。对每个因子应用 GRR，再用附录 AE 的复合相容命题拼接，得到 $f$ 的 GRR。证毕。

## AK.5 边界

完整 GRR 证明还需要：

1. K-theory/G-theory 的精确定义；
2. Chern character 与 localized Chern character；
3. deformation specialization 的 functoriality；
4. singular 情形的 perfect complex 或 $G_0$ 版本；
5. excess intersection formula。

本附录只记录光滑/projective 情形的证明骨架。

## 练习

1. 对 $p:\mathbb P^1_X\to X$，写出 projective bundle formula。
2. 用 Koszul complex 计算 zero section 的 $K$-theory pushforward。
3. 说明法锥变形的非零纤维和零纤维，以及何时可用法丛零截面计算。
4. 说明 AK.9 为什么需要 GRR 对复合相容。
