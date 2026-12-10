# 第三十三章：$D$-modules、Riemann-Hilbert 与 de Rham 函子

平凡联络和方程 $s'=s$ 在复直线上的解析解都给出秩一常值局部系统。要从可构造层恢复代数微分方程，需要控制联络在无穷远的奇点。Riemann–Hilbert 对应正是在正则 holonomic 的范围内给出恢复定理，并把模的标准 t-结构送到[第三十一章](31_perverse_sheaves_recollement_and_t_structures.md)的反常 t-结构。

## 33.1 微分算子与 $D_X$-模

**定义 33.1.** 设 $X$ 为纯维光滑复代数簇或复流形，$\mathcal O_X$ 为结构层，$\mathcal T_X$ 为切向量场层。微分算子层 $D_X$ 是由 $\mathcal O_X$ 的乘法算子与 $\mathcal T_X$ 的求导算子在 $\mathcal{E}nd_{\mathbb C}(\mathcal O_X)$ 中生成的环层。按阶数过滤，乘法算子为 $0$ 阶，向量场为 $1$ 阶。除函数乘法及向量场的 $\mathcal O_X$-线性关系外，生成元满足

$$
\xi f-f\xi=\xi(f),\qquad \xi\eta-\eta\xi=[\xi,\eta],
$$

其中 $f\in\mathcal O_X$，$\xi,\eta\in\mathcal T_X$。在解析局部坐标或代数 étale 坐标中，每个微分算子唯一地写为有限和 $\sum_\alpha a_\alpha\partial^\alpha$，上述关系给出这些写法之间的乘法。

**定义 33.2.** 左 $D_X$-module 是带左 $D_X$-作用的层。右 $D_X$-module 类似。几何上的代数 $D_X$-模要求底层 $\mathcal O_X$-模准凝聚。下文在左模的有界导出范畴中，以 $D^b_{\operatorname{hol}}(D_X)$ 和 $D^b_{\operatorname{rh}}(D_X)$ 分别表示上同调模全为 holonomic 和 regular holonomic 的全子范畴。

**命题 33.3.** 左 $D_X$-module 等价于 $\mathcal O_X$-module $M$ 连同 integrable connection

$$
\nabla:M\to\Omega_X^1\otimes_{\mathcal O_X}M
$$

这里允许任意 $\mathcal O_X$-module。若施加 $D_X$-coherence，有限生成与有限关系均相对于 $D_X$，这与要求底层 $\mathcal O_X$-module coherent 是两个条件。

**证明.** 左 $D_X$-作用限制到 $\mathcal T_X$ 给出对每个向量场 $\xi$ 的算子 $\nabla_\xi:M\to M$，满足 Leibniz 公式

$$
\nabla_\xi(fm)=\xi(f)m+f\nabla_\xi(m).
$$

这等价于 connection。$D_X$ 中向量场的 Lie bracket 关系保证曲率为零，即 connection flat。反过来，flat connection 给出 $\mathcal T_X$ 作用，与 $\mathcal O_X$ 一起按 $D_X$ 的生成关系唯一延拓为 $D_X$-作用。$\square$

## 33.2 Holonomic 与 regular holonomic

**定义 33.4.** 对 coherent $D_X$-module $M$，取 good filtration，其 associated graded 是 $\operatorname{gr}D_X\simeq\operatorname{Sym}\mathcal T_X$ 上的模。其支撑

$$
\operatorname{Char}(M)\subseteq T^*X
$$

称为 characteristic variety。这个闭子集独立于好滤过的选择。见 [Hotta–Takeuchi–Tanisaki，Theorem 2.2.1 与 §4.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

**外部输入定理 33.5（Bernstein inequality）.** 若 $M$ 是非零 coherent $D_X$-module，则

$$
\dim\operatorname{Char}(M)\ge\dim X.
$$

实际上，特征簇的每个不可约分量都满足这个维数下界。若等号成立，称 $M$ holonomic。零模也约定为 holonomic。见 [Hotta–Takeuchi–Tanisaki，Corollary 2.3.2 与 §4.1 的解析版本](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

**定义 33.6.** 解析的 holonomic $D_X$-模称为 regular，若它局部存在好滤过 $F$，使得当 $m$ 阶算子的主符号在 $\operatorname{Char}(M)$ 上消失时，该算子把 $F_kM$ 送入 $F_{k+m-1}M$。代数情形也检验无穷远。选光滑除子紧化 $j:X\hookrightarrow\overline X$，代数 $M$ 正则当且仅当 $(j_*M)^{an}$ 正则。对光滑曲线上的秩一联络，这等价于在各边界点用亚纯基把联络形式化为至多一阶极点。见 [Hotta–Takeuchi–Tanisaki，Definition 6.1.8、Theorem 6.1.12 与 §5.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

**命题 33.7.** 若 $X$ 是一点，则 $D_X\simeq\mathbb C$，regular holonomic $D_X$-modules 就是有限维复向量空间。

**证明.** 点空间上 $\mathcal O_X=\mathbb C$，切向量场为零，故 $D_X=\mathbb C$。Coherent、holonomic 和 regular 条件都退化为有限维 $\mathbb C$-向量空间条件。$\square$

## 33.3 de Rham 与 solution functors

**定义 33.8.** 对左 $D_X$-module $M$，其归一化的解析 de Rham complex 定义为

$$
\operatorname{DR}_X(M)=
\left[
M^{an}\to\Omega_{X^{an}}^1\otimes_{\mathcal O_{X^{an}}}M^{an}\to\cdots\to
\Omega_{X^{an}}^{\dim X}\otimes_{\mathcal O_{X^{an}}}M^{an}
\right][\dim X],
$$

微分由 connection 给出，方括号内首项位于零次。若 $X$ 是复流形，可省去解析化记号。该平移约定使 holonomic 模落入 perverse heart。[Hotta–Takeuchi–Tanisaki，Theorems 4.6.6、4.7.7](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)

**定义 33.9.** 与此归一化配套的反变解复形定义为

$$
\operatorname{Sol}_X(M)=
\mathbb R\mathcal Hom_{D_{X^{an}}}(M^{an},\mathcal O_{X^{an}})[\dim X].
$$

以 $\mathbb D^{\mathrm{sh}}$ 记层的 Verdier 对偶，以 $\mathbb D^D$ 记 holonomic 对偶。对 holonomic 复形，$\operatorname{Sol}_X\simeq\operatorname{DR}_X\circ\mathbb D_X^D\simeq\mathbb D_{X^{an}}^{\mathrm{sh}}\circ\operatorname{DR}_X$。第一变元的反变性使解函子把箭头反向。见 [Hotta–Takeuchi–Tanisaki，Proposition 4.2.1、Corollary 4.6.5 与 Proposition 4.7.9](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

**命题 33.10.** 若 $M=(\mathcal O_X,d)$ 是平凡 connection，则

$$
\operatorname{DR}_X(M)\simeq\mathbb C_X[\dim X].
$$

**证明.** 该 de Rham complex 是解析 de Rham complex

$$
\mathcal O_X\to\Omega_X^1\to\cdots\to\Omega_X^{\dim X}.
$$

Poincaré lemma 说明它解析局部 quasi-isomorphic 于常值 sheaf $\mathbb C_X$。再按定义平移 $[\dim X]$ 得结论。$\square$

**外部输入定理 33.11（Riemann–Hilbert correspondence）.** 若 $X$ 是光滑复代数簇，以下层范畴取在 $X^{an}$ 上，要求有相容的代数层化，且各上同调层的茎有限维。若 $X$ 是复流形，则用复解析可构造复形并省略解析化。De Rham 函子给出协变等价

$$
D^b_{\operatorname{rh}}(D_X)\xrightarrow{\sim}D^b_c(X^{an},\mathbb C),
$$

而 solution functor 给出相应的反等价

$$
D^b_{\operatorname{rh}}(D_X)^{op}\xrightarrow{\sim}D^b_c(X^{an},\mathbb C).
$$

在本章的 $[\dim X]$ 归一化下，$\operatorname{DR}_X$ 将模的标准 t-结构送到反常 t-结构，因此给出 regular holonomic 模与 perverse sheaves 的协变等价。$\operatorname{Sol}_X$ 在两者的 heart 之间给出反等价。见 [Hotta–Takeuchi–Tanisaki，Theorems 7.2.1–7.2.2、Corollary 7.2.4 与 Theorem 7.2.5](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

在 $X=\mathbb A^1_\mathbb C$ 上，取秩一联络 $M_\lambda=(\mathcal O_X,d-\lambda\,dx)$，其中 $\lambda\in\mathbb C$。按阶数过滤，其生成元满足 $(\partial_x+\lambda)e=0$，所以关联分次模为 $\mathbb C[x,\xi]/(\xi)$。特征簇是零截面，$M_\lambda$ 为 holonomic。解析水平截面由 $e^{\lambda x}$ 生成，故所有 $\operatorname{DR}(M_\lambda)$ 都是 $\mathbb C_{X^{an}}[1]$。

对 $M_\lambda\to M_\mu$，底层代数模态射由多项式 $a(x)$ 给出，与联络相容要求 $a'=(\mu-\lambda)a$。当 $\lambda\ne\mu$，比较次数得 $a=0$，故这些不同参数的代数模之间没有非零态射。在无穷远坐标 $t=1/x$ 中，联络形式为 $\lambda\,dt/t^2$。若换基乘以亚纯函数 $t^m u(t)$，其中 $u(0)\ne0$，只增加 $m\,dt/t+du/u$。当 $\lambda\ne0$，二阶极点无法消去，故代数模在无穷远不正则。这说明在所有代数 holonomic 模上，解析 de Rham 函子失去满性。

## 33.4 六操作与 $D$-modules

**外部输入定理 33.12.** 对复光滑代数簇之间的态射 $f:X\to Y$，在左 $D$-模的正则 holonomic 有界范畴上，记导出直接像为 $f_+$，移位后的非常逆像为 $f_D^!$（下引文献的 $f^\dagger$）。定义

$$
f_{D,!}=\mathbb D_Y^D f_+\mathbb D_X^D,\qquad
f_D^*=\mathbb D_X^D f_D^!\mathbb D_Y^D.
$$

四个函子保持正则 holonomic 有界复形。在归一化的 $\operatorname{DR}$ 下，它们分别对应以下层运算，其中 $g=f^{an}$：

| $D$-模侧 | 层侧 |
| --- | --- |
| $f_+$ | $Rg_*$ |
| $f_{D,!}$ | $Rg_!$ |
| $f_D^!$ | $g^!$ |
| $f_D^*$ | $g^{-1}$ |

这将[第二十八章](28_six_functor_formalism_base_change_and_projection_formula.md)中的两对几何伴随运输为 $f_D^*\dashv f_+$ 和 $f_{D,!}\dashv f_D^!$。见 [Hotta–Takeuchi–Tanisaki，Theorems 6.1.5、7.1.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

对复流形间的解析态射，适当性足以保证直接像仍在正则 holonomic 有界范畴内。有限性确实可能失效。例如把可数个点的不交并送到一点，源上的常值秩一模是正则 holonomic，而其直接像的向量空间是 $\prod_{n\ge0}\mathbb C$，已经不再有限维。见 [Hotta–Takeuchi–Tanisaki，Theorems 4.2.5、6.1.11](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)。

**命题 33.13.** 若 $f:X\to Y$ proper，则 Riemann-Hilbert 等价把 $D$-module 直接像与 sheaf 直接像对应。

**证明.** 令 $g=f^{an}$，则定理 33.12 给出 $\operatorname{DR}_Y(f_+M)\simeq Rg_*\operatorname{DR}_X(M)$；$g$ 适当又使 $Rg_!\simeq Rg_*$。在解析情形同样可用解析直接像的比较，且适当性保证结果仍有正则 holonomic 上同调。$\square$

## 33.5 Kashiwara 等价与闭嵌入

**外部输入定理 33.14（Kashiwara equivalence）.** 若 $i:Z\hookrightarrow X$ 是光滑复代数簇之间的闭嵌入，则 $i_+$ 给出底层准凝聚的 $D_Z$-模范畴与支撑在 $Z$ 上的底层准凝聚 $D_X$-模范畴的正合等价，并限制到相干模。对复流形之间的闭嵌入，可用相干模版本。正则 holonomic 的有界版本把 $D^b_{\operatorname{rh}}(D_Z)$ 识别为 $D^b_{\operatorname{rh}}(D_X)$ 中上同调均支撑在 $Z$ 的全子范畴。见 [Hotta–Takeuchi–Tanisaki，Theorem 1.6.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf) 及 [Schapira，*An introduction to D-modules*，Theorem 2.5.6](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/lectnotes/Dmod.pdf#page=45)。

**推论 33.15.** 在正则 holonomic 口径下，Kashiwara 等价对应层的 recollement 中的闭支撑部分。

**证明.** Sheaf 侧闭嵌入 $i$ 的 $i_*$ 把 $D(Z)$ 全忠实嵌入到支撑在 $Z$ 的对象。$D$-module 侧 Kashiwara 等价也把 $D_Z$-modules 识别为 $X$ 上支撑在 $Z$ 的 $D_X$-modules。Riemann-Hilbert 相容性把两种描述对应起来，因此它是 recollement 闭部分的代数模型。$\square$

## 33.6 等价下的结构运输

**命题 33.16（t-结构运输）.** 设 $\Phi:\mathcal C\simeq\mathcal D$ 是稳定 $\infty$-范畴等价，且 $\mathcal D$ 带 t-结构 $(\mathcal D_{\le0},\mathcal D_{\ge0})$。定义

$$
\mathcal C_{\le0}=\{X\in\mathcal C\mid \Phi X\in\mathcal D_{\le0}\},
\qquad
\mathcal C_{\ge0}=\{X\in\mathcal C\mid \Phi X\in\mathcal D_{\ge0}\}.
$$

则这给出 $\mathcal C$ 上的 t-结构，且 $\Phi$ 限制为 heart 的等价

$$
\mathcal C^\heartsuit\simeq\mathcal D^\heartsuit.
$$

**证明.** t-结构的三个公理逐项由 $\Phi$ 反映。平移闭合来自 $\Phi(X[1])\simeq(\Phi X)[1]$。正交性来自映射空间等价

$$
\operatorname{Map}_{\mathcal C}(X,Y)\simeq
\operatorname{Map}_{\mathcal D}(\Phi X,\Phi Y).
$$

对任意 $X\in\mathcal C$，取 $\Phi X$ 在 $\mathcal D$ 中的截断三角

$$
\tau_{\le0}\Phi X\to \Phi X\to \tau_{\ge1}\Phi X.
$$

用准逆 $\Psi$ 拉回得到 $\mathcal C$ 中的截断三角。故 $\mathcal C$ 上确有 t-结构。Heart 是两半的交，按定义被 $\Phi$ 送到 $\mathcal D^\heartsuit$，且准逆给出反向等价。$\square$

**命题 33.17（伴随运输）.** 设 $\Phi_X:\mathcal C_X\simeq\mathcal D_X$ 与 $\Phi_Y:\mathcal C_Y\simeq\mathcal D_Y$ 为等价。若 $F:\mathcal C_X\to\mathcal C_Y$ 有右伴随 $G$，则

$$
\widetilde F=\Phi_YF\Phi_X^{-1}:\mathcal D_X\to\mathcal D_Y
$$

有右伴随

$$
\widetilde G=\Phi_XG\Phi_Y^{-1}.
$$

**证明.** 对 $A\in\mathcal D_X$、$B\in\mathcal D_Y$，令 $A'=\Phi_X^{-1}A$，$B'=\Phi_Y^{-1}B$。映射空间有自然等价

$$
\operatorname{Map}_{\mathcal D_Y}(\widetilde F A,B)
\simeq
\operatorname{Map}_{\mathcal C_Y}(FA',B')
\simeq
\operatorname{Map}_{\mathcal C_X}(A',GB')
\simeq
\operatorname{Map}_{\mathcal D_X}(A,\widetilde G B).
$$

这正是 $\widetilde F\dashv\widetilde G$ 的定义。该命题只说明结构在等价下如何运输；$D$-module 六操作的存在性仍是定理 33.12 的外部输入。$\square$

## 33.7 微分方程与可构造层的对应

对闭嵌入，$i_+$ 在 Riemann–Hilbert 对应下就是支撑在闭补的层所用的 $i_*$。若再限制到反常 heart，第三十一章的闭支撑判别给出这一子范畴的层论描述。

## 练习

[查看本章题解](SOLUTIONS.md#第三十三章)

<div data-mb-exercise="ct-33-1">

**练习 33.1.** 定义微分算子层 $D_X$。

</div>

<div data-mb-exercise="ct-33-2">

**练习 33.2.** 说明左 $D_X$-module 与 flat connection 的关系。

</div>

<div data-mb-exercise="ct-33-3">

**练习 33.3.** 定义 characteristic variety。

</div>

<div data-mb-exercise="ct-33-4">

**练习 33.4.** 陈述 Bernstein inequality 和 holonomic 条件。

</div>

<div data-mb-exercise="ct-33-5">

**练习 33.5.** 解释一点空间上的 regular holonomic $D$-modules。

</div>

<div data-mb-exercise="ct-33-6">

**练习 33.6.** 定义 de Rham complex $\operatorname{DR}_X(M)$。

</div>

<div data-mb-exercise="ct-33-7">

**练习 33.7.** 计算平凡 connection 的 de Rham complex。

</div>

<div data-mb-exercise="ct-33-8">

**练习 33.8.** 陈述 Riemann–Hilbert 对应的两种方差。计算代数联络 $d-dx$ 的解析 de Rham 复形，并检验它在无穷远处的正则性。

</div>

<div data-mb-exercise="ct-33-9">

**练习 33.9.** 说明 regular holonomic $D$-modules 与 perverse sheaves 的 heart 层对应。

</div>

<div data-mb-exercise="ct-33-10">

**练习 33.10.** 在代数正则 holonomic 口径下，写出 $f_+$、$f_{D,!}$、$f_D^!$、$f_D^*$ 在 Riemann–Hilbert 下对应的层运算。说明 $f$ 适当时两种直接像的关系。

</div>

<div data-mb-exercise="ct-33-11">

**练习 33.11.** 陈述 Kashiwara equivalence。

</div>

<div data-mb-exercise="ct-33-12">

**练习 33.12.** 解释 Kashiwara equivalence 与 recollement 闭支撑部分的关系。

</div>

<div data-mb-exercise="ct-33-13">

**练习 33.13.** 证明稳定 $\infty$-范畴等价可以把 t-结构和 heart 从一侧运输到另一侧。

</div>

<div data-mb-exercise="ct-33-14">

**练习 33.14.** 证明等价共轭保持伴随关系，并说明它如何解释 Riemann-Hilbert 下六操作的相容性。

</div>
