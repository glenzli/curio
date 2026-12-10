# 第六章：Properness、解析化与 derived GAGA

序章用 Laurent 多项式计算 $\mathcal O(-3)$，第四章用全纯函数的 Laurent 级数，
两边恰好留下相同的两个系数。一般 proper 复代数概形上，GAGA 由解析化比较相干层
及其上同调。仿射直线上的整函数 $e^z$ 表明 proper 条件为何需要单列。本章再分别
说明这些比较作用于有界相干复形和 Clausen–Scholze 的伪相干复形时，各自用到什么。

## 6.1 解析化与一个最小反例

若 $X$ 是分离的有限型 $\mathbb C$-概形，其解析化 $X^{an}$ 的点为 $X(\mathbb C)$。
在仿射局部模型中，矩阵和方程都可当作全纯函数，结构层取这些方程生成的理想之商，
所以第一章双点例子中的幂零元也被保留。相干层 $\mathcal F$ 的局部表示矩阵
同样可以解析化，其余核给出 $\mathcal F^{an}$。

取

$$
X=\mathbb A^1_\mathbb C,
\qquad
X^{an}=\mathbb C.
$$

则

$$
\Gamma(X,\mathcal O_X)=\mathbb C[z],
\qquad
\Gamma(X^{an},\mathcal O_{X^{an}})=\mathcal O(\mathbb C).
$$

**命题 6.1.** 自然映射
$\mathbb C[z]\to\mathcal O(\mathbb C)$ 不是满射。

**证明.** $e^z$ 是整函数。若它是次数 $m$ 的多项式，则沿正实轴满足
$e^x=O(x^m)$；但 $e^x/x^m\to\infty$，矛盾。故 $e^z$ 不在像中。证毕。

结构层的一个自态射由 $1$ 的像唯一决定，任意全局函数都给出相应的乘法态射。
因此乘以 $e^z$ 的解析自态射没有代数原像，解析化在这个非 proper 例子中已不满。

## 6.2 深层比较输入

**外部输入定理 6.2（经典 GAGA）.** 设 $X$ 是 proper 有限型
$\mathbb C$-scheme。解析化函子给出 exact equivalence

$$
\operatorname{an}:
\operatorname{Coh}(X)
\xrightarrow{\sim}
\operatorname{Coh}(X^{an}),
$$

并且对每个 $\mathcal F\in\operatorname{Coh}(X)$、每个 $i\ge0$，自然映射

$$
H^i(X,\mathcal F)
\xrightarrow{\sim}
H^i(X^{an},\mathcal F^{an})
$$

为同构。

Serre 原文处理射影情形。proper 版本在 SGA 1, Exposé XII, §4 给出，其中推论 3
是到点的上同调比较，定理 4 给出相干层范畴的等价。射影证明使用扭转、上同调
比较及有限表示。
[Serre 原文](https://www.numdam.org/item/AIF_1956__6__1_0/) ·
[SGA 1, Exposé XII, §4](https://grothendiecksga.com/read/sga1/en/XII-4.html) ·
[附录 Y](Y_projective_gaga_proof_architecture.md)

## 6.3 Exact 等价提升到有界导出等价

**命题 6.3.** 若 $F:\mathcal A\to\mathcal B$ 是阿贝尔范畴间的 exact equivalence，
则逐项作用诱导三角等价

$$
D^b(\mathcal A)\xrightarrow{\sim}D^b(\mathcal B).
$$

**证明.** $F$ 逐项作用于有界复形并与微分相容。exactness 给

$$
H^q(F(C^\bullet))\cong F(H^q(C^\bullet)),
$$

所以 $C^\bullet$ acyclic 当且仅当 $F(C^\bullet)$ acyclic，且 $F$ 保持并反映
quasi-isomorphism。因此它下降到把 quasi-isomorphism 局部化所得的导出范畴。取
$F$ 的 exact quasi-inverse $G$；逐项作用的 $G$ 同样下降，原来的自然同构
$GF\cong\operatorname{id}$、$FG\cong\operatorname{id}$ 在导出范畴中仍成立。证毕。

对输入定理 6.2 应用命题 6.3，得到

$$
D^b(\operatorname{Coh}(X))
\simeq
D^b(\operatorname{Coh}(X^{an})).
$$

这里对相干层范畴内的有界复形取导出范畴。定义 2.3 的
$D^b_{\operatorname{coh}}$ 则在全部 $\mathcal O$-模的导出范畴内要求上同调层相干且
有界。这两个构造之间有自然函子，命题 6.3 只讨论第一个构造。对第二个构造的 GAGA
比较，见 §6.7。

## 6.4 从逐层上同调到 $R\Gamma$ 比较

**命题 6.4.** 输入定理 6.2 的上同调同构等价于对每个 coherent sheaf 的
quasi-isomorphism

$$
R\Gamma(X,\mathcal F)
\xrightarrow{\sim}
R\Gamma(X^{an},\mathcal F^{an}).
$$

并且比较自然扩张到 $E\in D^b_{\operatorname{coh}}(X)$。若 $E$ 由相干层的有界复形
给出，解析化可逐项计算。

**证明.** 设 $\alpha:X^{an}\to X$ 为解析化的环化空间映射。用导出伴随的单位
$E\to R\alpha_*L\alpha^*E$ 并取 $R\Gamma(X,-)$，得到自然的比较态射。解析化的
平坦性使 $L\alpha^*$ 在相干复形上由逐项解析化计算。对置于次数零的 $\mathcal F$，
比较态射在第 $i$ 个 cohomology 上正是输入
定理 6.2 的映射；复形态射是 quasi-isomorphism 当且仅当所有 cohomology 映射为同构，
故第一句成立。

两个导出全局截面都是 $E$ 的精确函子。对 $E$ 的标准截断三角逐次使用二推三，即把
比较从上同调层及其移位延伸到 $E$。若 $E$ 已由有界相干层复形给出，也可以按项
截断，直接用复形的各项归纳。证毕。

**推论 6.5.** 对 $E\in D^b_{\operatorname{coh}}(X)$，

$$
\chi(X,E)=\chi(X^{an},E^{an}).
$$

**证明.** proper coherent finiteness 保证两个交错和有限。命题 6.4 给出同构的导出
全局截面复形，所以各 cohomology 维数逐项相等。证毕。

## 6.5 $\mathbb P^1$ 上的 Čech 解析化比较

固定 $\mathcal O(d)$ 的两图标架。代数与解析的 Čech 复形分别由仿射无环性与
Cartan B 计算上同调。解析化把代数 Čech 复形中的多项式、Laurent 多项式
直接视为同一坐标函数，因此和两边的微分
$\delta(f_0,f_\infty)=z^df_\infty(z^{-1})-f_0(z)$ 交换。

例如序章的 $g=z^3+z^{-2}+2z^{-1}+3z^{-4}$，其代数原像
$(-z^3,3w)$ 也可作为解析的零次上链。两边都从 $g$ 扣除
$\delta(-z^3,3w)$，留下 $z^{-2}+2z^{-1}$。下面只需验证解析复形中多出来的
全纯函数是否改变了同调的基。

沿解析微分取核，等式 $f_0(z)=z^df_\infty(z^{-1})$ 只允许 $0\le k\le d$ 的
$z^k$ 项。这些项已经是多项式。沿微分取余核，
[第四章](04_finiteness_of_coherent_cohomology.md)说明两种 Laurent 展开都只留下
$d<k<0$ 的项。因此比较在 $H^0$ 和 $H^1$ 上都按同一组单项式给出同构。
特别地，当 $d=-3$ 时，$[z^{-2}]$、$[z^{-1}]$ 分别映到解析侧的同一类。
乘子 $1,z$ 也由同一坐标函数给出，乘积的 $z^{-1}dz$ 系数逐项相同。
因此两侧的配对在第五章所用的留数归一化下是同一个矩阵。
[第五章的留数归一化](05_serre_duality.md#积分与留数的归一化)

## 6.6 共同 analytic 目标中的形式后果

**外部输入定理 6.6（Clausen--Scholze 的解析化比较）.** 对 proper 有限型
$\mathbb C$-scheme $X$，解析化给出两个相容的等价：

1. 代数与解析的导出 liquid 拟相干范畴 $C^{\mathrm{alg}}(X)$ 与
   $C^{\mathrm{an}}(X)$ 自然等价，并保持闭对称幺半结构和
   $D(\mathrm{Liq}_p(\mathbb C))$-线性结构。
   [CS26 定理 7.2](https://arxiv.org/pdf/2605.11731v1#page=73)
2. 解析化把代数伪相干复形范畴 $D_{\mathrm{pc}}(X)$ 等价到解析侧的
   $D_{\mathrm{pc}}(X^{an})$。
   [CS26 定理 13.10](https://arxiv.org/pdf/2605.11731v1#page=125)

第一项的线性幺半等价把单位对象和来自基点的标量作用一起识别。用单位与全局截面
的伴随，即可在两侧识别相应的导出全局截面。相干复形的经典比较仍可直接使用命题
6.4，Euler characteristic 的相容性由推论 6.5 给出。相对对偶和 trace 还涉及
推前及右伴随的比较，其使用条件见第五章和第八章。

伪相干条件允许局部有限自由分解向低上同调次数无限延伸。第二章的解析双点上，
点层就有这种分解。若只关心有界相干上同调，可以直接按下一节的经典 Ext 比较处理。

## 6.7 有界相干上同调的比较

**推论 6.7.** 输入定理 6.2 的经典相干比较及解析化的平坦性给出

$$
L\alpha^*:D^b_{\operatorname{coh}}(X)
\xrightarrow{\sim}D^b_{\operatorname{coh}}(X^{an}).
$$

解析化的平坦性见 [SGA 1, Exposé XII, §1，定理 1](https://grothendiecksga.com/read/sga1/en/XII-1.html)。

**证明.** 先设 $\mathcal F,\mathcal G$ 是相干层。局部在仿射 Noetherian 概形上，
$\mathcal F$ 有逐次有限秩的自由 resolution，因为每次取有限自由满射后余下的核仍
有限生成。解析化平坦，故逐项拉回后仍为 $\mathcal F^{an}$ 的 resolution。
有限自由项的 sheaf Hom
与拉回相容。再由平坦性，得到各次相干 Ext 层的比较

$$
\bigl(\mathcal Ext^q_X(\mathcal F,\mathcal G)\bigr)^{an}
\;\simeq\;
\mathcal Ext^q_{X^{an}}(\mathcal F^{an},\mathcal G^{an}).
$$

对 $R\Gamma R\mathcal Hom$ 取局部到整体的 Ext 谱序列。两侧的第 $2$ 页为各
Ext 层的上同调，由输入定理 6.2 逐项同构。谱序列位于第一象限，每个总次数的
过滤有限，故得到所有整体 Ext 群的比较同构。负次数的 Ext 在两侧均为零。

任意有界相干复形可由其各上同调层的移位，经有限次截断三角构造。把全忠实性分别
沿两个变量的长正合 Hom 序列延伸，得到 $L\alpha^*$ 在整个
$D^b_{\operatorname{coh}}$ 上全忠实。其本质像包含所有解析相干层，并由全忠实和精确性
对移位与 cone 封闭。解析侧的有限截断三角于是给出本质满。证毕。

## 6.8 比较之后只剩一个整数吗

对 proper $X$ 上的相干层，GAGA 识别两侧有限维的上同调。对于 $\mathcal O(-3)$，
两边得到同一个数 $0-2=-2$。第七章将直接从 $\mathcal O(-3)$ 和切丛的特征类
求出这个数。

## 练习

[查看本章解答](SOLUTIONS.md#第六章)

<div data-mb-exercise="v3-6-1">

**练习 6.1.** 用整函数 $\sin z$ 代替 $e^z$，给出命题 6.1 的另一反例，并说明为何
“非多项式”已经足够。

</div>

<div data-mb-exercise="v3-6-2">

**练习 6.2.** 对三项相干层复形写出按项截断三角，并用它演示命题 6.4 的
有限 cone 归纳。

</div>

<div data-mb-exercise="v3-6-3">

**练习 6.3.** 对 $d=2$ 在例 6.5 中从 $f_\infty(w)=w^2f_0(1/w)$ 的全纯性逐项推出
$f_0=a_0+a_1z+a_2z^2$。

</div>
