# 第八章：紧支撑推前、换基与对偶

在穿孔圆盘上，一个非零常值截面沿开嵌入可以推到原点附近。若要求按零延拓，
它在原点的茎却是零。这个算例引出 $f_*$ 和 $f_!$ 的区别。对 proper 结构映射，
两种推前相合，便可同时从全局截面与紧支撑的角度看 Serre trace。本章用伴随和
投影公式写出这项关系，再给出 Clausen–Scholze 构造所属的范畴。

## 8.1 六种运算的类型

对适当的解析或凝聚环化空间映射 $f:X\to Y$，设有稳定闭对称幺半范畴
$\mathcal D(X)$、$\mathcal D(Y)$。六种运算的类型为

$$
f^*: \mathcal D(Y)\to\mathcal D(X),
\qquad
f_*: \mathcal D(X)\to\mathcal D(Y),
$$

$$
f_!: \mathcal D(X)\to\mathcal D(Y),
\qquad
f^!: \mathcal D(Y)\to\mathcal D(X),
$$

以及每个 $\mathcal D(X)$ 内部的

$$
-\otimes_X-,
\qquad
R\mathcal Hom_X(-,-).
$$

它们满足伴随

$$
f^*\dashv f_*,
\qquad
f_!\dashv f^!,
\qquad
A\otimes_X-\dashv R\mathcal Hom_X(A,-).
$$

第一组伴随由拉回和普通推前组成，第二组由支撑推前和例外拉回组成。后面计算
内部 Hom 时还会用到另一个假设，即紧支撑推前的投影公式

$$
f_!(F\otimes_X f^*G)
\simeq
f_!F\otimes_YG.
$$

第二卷登记了特定仿射有限型范围内的 $f_!$ 输入。第五章证明接受上述伴随和投影公式
后得到的内部 Hom 等价，本章 §8.4 给出复解析情形中使用的外部定理。

## 8.2 Worked example：开嵌入处的两个推前

在经典复向量空间值的层范畴中，令

$$
j:\mathbb C^\times\hookrightarrow\mathbb C
$$

为开嵌入，$\underline{\mathbb C}_U$ 为 $U=\mathbb C^\times$ 上由局部常值函数
组成的经典层。计算原点的茎。

对 extension by zero，

$$
(j_!\underline{\mathbb C}_U)_0=0,
$$

因为零延拓要求截面在边界点的某个邻域上为零。取以原点为中心的小圆盘，
非零常值函数在其穿孔部分处处非零，所以不能代表零延拓在原点处的截面。
对普通推前，

$$
(j_*\underline{\mathbb C}_U)_0
=
\varinjlim_{0\in V}
\Gamma(V\cap\mathbb C^\times,\underline{\mathbb C}_U).
$$

取足够小的连通圆盘 $V$，穿孔圆盘 $V\setminus\{0\}$ 仍连通，故其常值 sheaf 全局
截面为 $\mathbb C$。限制映射保持常数，于是

$$
(j_*\underline{\mathbb C}_U)_0\cong\mathbb C.
$$

因此自然变换

$$
j_!\underline{\mathbb C}_U
\longrightarrow
j_*\underline{\mathbb C}_U
$$

在原点的茎上就是 $0\to\mathbb C$。在开集 $U$ 内，两种推前都保留原截面。
这里计算的是经典层的通常推前，即导出推前的零次上同调。

在经典 sheaf 六函子中，开嵌入还满足 $j^!\simeq j^*$。若
$i:\{0\}\hookrightarrow\mathbb C$，recollement 三角

$$
j_!j^*F\longrightarrow F\longrightarrow i_*i^*F\longrightarrow j_!j^*F[1]
$$

可在茎上检查。在 $U$ 内，第一箭头为恒等而第三项为零。在 $0$ 处，第一项为零，
第二箭头为恒等。若在解析模范畴中使用这样的三角，还需建立相应
开、闭拉回及推前的粘合定理。下文输入 8.3 给出该范畴的开嵌入支撑推前。

## 8.3 Proper 映射与对偶

六函子形式带有比较变换

$$
f_!\longrightarrow f_*.
$$

对 proper $f$，Clausen--Scholze 的复解析范畴中的比较是同构，见下文输入定理 8.3。
把这个同构代入第五章命题 5.7 的伴随与投影公式计算，便得到对偶的内部 Hom 形式。

**命题 8.1.** 假设 $f$ proper、$f_!\simeq f_*$，并且 projection formula 成立。则

$$
f_*R\mathcal Hom_X(F,f^!G)
\simeq
R\mathcal Hom_Y(f_*F,G).
$$

**证明.** 第五章命题 5.7 已从两组伴随和 projection formula 证明

$$
f_*R\mathcal Hom_X(F,f^!G)
\simeq
R\mathcal Hom_Y(f_!F,G).
$$

用 proper 比较同构 $f_!F\simeq f_*F$ 代入即得。证毕。

当 $Y=*$、$X$ 为紧 $n$ 维复流形，光滑对偶输入把 $f^!\mathbf 1$ 识别为
$\omega_X[n]$，代入命题得到解析范畴中的 Serre 公式。转到第五章的经典公式时，
再使用相干实现与对偶对象的比较。
[第五章的相干对偶接口](05_serre_duality.md#54-trace-是伴随的-counit)

## 8.4 复合、base change 与 mates

若 $X\xrightarrow{f}Y\xrightarrow{g}Z$，支撑推前应有 coherent composition

$$
(g\circ f)_!\simeq g_!f_!.
$$

**命题 8.2.** 若上式成立，且三组右伴随存在，则

$$
(g\circ f)^!\simeq f^!g^!.
$$

**证明.** 对 $A\in\mathcal D(X)$、$B\in\mathcal D(Z)$，

$$
\begin{aligned}
\operatorname{Map}(g_!f_!A,B)
&\simeq\operatorname{Map}(f_!A,g^!B)\\
&\simeq\operatorname{Map}(A,f^!g^!B).
\end{aligned}
$$

所以 $f^!g^!$ 是 $g_!f_!\simeq(g\circ f)_!$ 的右伴随。右伴随在自然同构意义下
唯一，得到结论。证毕。

对 Cartesian 方块

$$
\begin{matrix}
X'&\xrightarrow{g'}&X\\
\downarrow f'&&\downarrow f\\
Y'&\xrightarrow{g}&Y
\end{matrix}
$$

base-change 变换的紧支撑形式为

$$
g^*f_!\longrightarrow f'_!g'^*.
$$

**外部输入定理 8.3（Clausen--Scholze 的紧支撑推前）。** 在 Clausen--Scholze 的
Hausdorff 复解析空间范畴中，每个映射 $f:X\to Y$ 都有保余极限的
$f_!:C_X\to C_Y$，其中 $C_X$ 是导出 liquid 拟相干层范畴。$f_!$ 由其在紧支撑对象
上与 $f_*$ 一致的性质刻画。它满足投影公式、复合和上述 Cartesian 方块的 base change。
若 $\operatorname{Supp}(F)\to Y$ proper，则比较 $f_!F\to f_*F$ 是等价。开嵌入
的 $f_!$ 也是 $f^*$ 的左伴随。在固定适当基数上界的可展示范畴中，由伴随函子定理
取得 $f^!$。上述方块在来源的复解析范畴中取拉回。
[CS26 定理 12.15、讲次 XIII](https://arxiv.org/pdf/2605.11731v1#page=116)

若 $f$ proper，拉回 $f'$ 也 proper，将两边的紧支撑推前换成普通推前便得到 proper
base change。在经典相干子范畴中使用该等价，还须核对函子是否保持选定的子范畴，
以及来源方块是否实现所需的导出拉回。

取逆向等价 $b:f'_!g'^*\xrightarrow{\sim}g^*f_!$ 后，对两组竖直伴随取
伴随变换（mate），得到

$$
g'^*f^!
\longrightarrow f'^!f'_!g'^*f^!
\xrightarrow{\,f'^!b f^!\,} f'^!g^*f_!f^!
\longrightarrow f'^!g^*.
$$

两端分别由单位与余单位给出。

**例 8.4（base-change mate 的可逆性）。** 令 $\mathcal A=D(\mathbb C)$、
$\mathcal B=\mathcal A\times\mathcal A$。对角函子 $L:\mathcal A\to\mathcal B$
的右伴随 $R:\mathcal B\to\mathcal A$ 取有限直和。取
$f_!=g'^*=L$、$f'_!=g^*=\operatorname{id}_{\mathcal B}$，则 $b$ 可取
$L$ 的恒等变换，上一式却是余单位 $LR\to\operatorname{id}_{\mathcal B}$。
在 $(V,0)$ 上它是 $(V,V)\to(V,0)$，当 $V\ne0$ 时第二分量 $V\to0$
不可逆。因此 $f^!$ 的 base-change mate 可逆需要独立的条件。在 smooth 情形，
Clausen--Scholze 另行证明了这种换基的相容性。见
[CS26 命题 13.1](https://arxiv.org/pdf/2605.11731v1#page=121)。

## 8.5 三个前章定理在六函子中的位置

相干有限性与有界性一起，使到点推前有 perfect 模型。Serre 对偶把

$$
R\mathcal Hom_Y(f_!F,G)
$$

由命题 8.1 识别为 $X$ 上的 dualizing Hom 再推前到 $Y$ 的结果。GAGA 通过
相干解析化识别两侧的 $R\Gamma$。若要比较相对 trace，须核对推前和右伴随的单位、
余单位。GRR 则比较 $f_*$ 在 $K$-理论与 cohomology 中的两个实现。

## 8.6 推前保持性与奇异对偶

输入定理 8.3 的 $f_!$ 定义在整个 $C_X$ 上。若希望在伪相干子范畴
$D_{\mathrm{pc}}(X)$ 中使用它，可以先检查支撑 $Z$ 是否 proper 地映到 $Y$，
再检查该推前是否保持伪相干性。无边界 proper 映射上，这两步分别由 CS26 定理
12.15 和 12.18 提供。对非 proper 映射，研究目标可以具体化为寻找满足保持性的
系数子范畴，并核验其换基条件。

对 smooth 映射，$f^!\mathbf1$ 由相对典范丛的移位给出。奇异情形可以从附录 AD 的
经典解析 dualizing complex 出发，分别问 $f^!\mathbf1$ 是否属于相干实现的像，
以及比较是否保持 trace。第七章的 Hodge 上同调 GRR 已比较紧复流形上经 Todd 类
修正的 Chern character 和推前。把这个比较推广到更宽的相对范围时，需要指定所用
的上同调理论和推前，并逐项核验同样的交换式。谱值的系数问题见
[第四卷第八章](../volume-4/08_catalogue_and_open_problems.md)。

## 8.7 由边界 stalk 到整体形式

回到紧射影直线，取 $f:\mathbb P^1\to *$。proper 比较给出 $f_!\simeq f_*$，
光滑对偶公式给出 $f^!\mathbf 1\simeq\omega_{\mathbb P^1}[1]$。在相干比较下，
$f_!\mathcal O_{\mathbb P^1}\simeq\mathbf1$，因为结构层只剩常值截面贡献。
由伴随，余单位对应 $f^!\mathbf1$ 的恒等态射，因而在
$H^1(\omega_{\mathbb P^1})$ 上非零。按第五章用 $[z^{-1}dz]$ 取值 $1$ 来归一化
对偶对象的识别，就得到读取该系数的 trace。
[第五章的留数归一化](05_serre_duality.md#积分与留数的归一化)

## 练习

[查看本章解答](SOLUTIONS.md#第八章)

<div data-mb-exercise="v3-8-1">

**练习 8.1.** 对 $j:\mathbb C^\times\hookrightarrow\mathbb C$，计算
$(j_!\underline{\mathbb C})_x$ 与 $(j_*\underline{\mathbb C})_x$ 在 $x\ne0$ 时的
stalk，并写出自然变换在所有 stalk 上的形状。

</div>

<div data-mb-exercise="v3-8-2">

**练习 8.2.** 只用伴随同构证明命题 8.2，并检查所得同构关于 $A,B$ 自然。

</div>

<div data-mb-exercise="v3-8-3">

**练习 8.3.** 在 Cartesian 方块中假设 $f$ proper。把
$g^*f_!\simeq f'_!g'^*$ 逐步改写为普通 proper base change 公式，并指出使用
$f_!\simeq f_*$ 的两个位置。

</div>
