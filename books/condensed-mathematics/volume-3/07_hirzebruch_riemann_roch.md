# 第七章：Euler characteristic、特征类与 Riemann--Roch

前面已经从两组 Laurent 系数得到
$\chi(\mathbb P^1,\mathcal O(-3))=-2$。能否只用线丛与切丛的数据得到这个整数？
在 $R\Gamma(X,E)$ 是 perfect 复形时，Euler 特征数可定义为

$$
\chi(X,E)=\sum_i(-1)^i\dim_\mathbb C H^i(X,E).
$$

Hirzebruch–Riemann–Roch 用 $\operatorname{ch}(E)\operatorname{td}(T_X)$ 的顶次
积分计算它。Grothendieck 形式将这个过程推广到满足条件的 proper 推前。此时要
指定 $K$-理论和上同调理论，才能写出两侧的推前。

## 7.1 $K^0$ 与 Euler characteristic

设 $X$ 是紧复流形。向量丛 Grothendieck 群 $K^0(X)$ 由全纯向量丛的同构类生成，并对
每个短正合列

$$
0\to E'\to E\to E''\to0
$$

施加关系 $[E]=[E']+[E'']$。

在 $K_0(\operatorname{Perf}(X))$ 中，关系由正合三角给出。将向量丛放在次数零得到
从 $K^0(X)$ 到该群的映射。§7.3 的导出推前使用后者，其中推前完美复形的项可以
分布在多个次数。

**命题 7.1.** 在上同调各次有限维且只在有限多个次数非零的条件下，

$$
\chi_X:K^0(X)\longrightarrow\mathbb Z,
\qquad
[E]\longmapsto\sum_i(-1)^i\dim H^i(X,E)
$$

是群同态。

**证明.** 短正合列给出有限维上同调长正合列。把长正合列截成有限个短正合列，或对其
kernel 与 image 逐项使用维数可加性，所有中间维数在交错和中两两相消，得到

$$
\chi(X,E)=\chi(X,E')+\chi(X,E'').
$$

所以 $\chi_X$ 尊重 $K^0$ 的定义关系。证毕。

## 7.2 Chern character 的形式代数

**外部输入定理 7.2（Chern 类与 splitting principle）.** 每个复向量丛 $E$ 有自然
Chern 类 $c_i(E)$，满足 Whitney 乘法公式。并存在
$\pi:Y\to X$，使 $\pi^*:H^*(X,\mathbb Q)\to H^*(Y,\mathbb Q)$ 单射，且
$\pi^*E$ 有线丛分级商。若这些线丛的一阶 Chern 类为
$x_1,\ldots,x_r$，可形式地称它们为 $E$ 的 Chern roots。

**定义 7.3.** 置

$$
\operatorname{ch}(E)=\sum_{j=1}^r e^{x_j},
\qquad
\operatorname{td}(E)
=
\prod_{j=1}^r\frac{x_j}{1-e^{-x_j}}.
$$

这些对称幂级数可按 $X$ 的维数截断，并用初等对称多项式表示各齐次部分。
把初等对称多项式替换为 $c_i(E)$ 便在 $X$ 上得到所定义的类。拉回到 $Y$ 恢复上述
公式，$\pi^*$ 的单射性保证所得类的唯一性。

**命题 7.4.** 对向量丛 $E,F$，

$$
\operatorname{ch}(E\oplus F)
=
\operatorname{ch}(E)+\operatorname{ch}(F),
$$

$$
\operatorname{ch}(E\otimes F)
=
\operatorname{ch}(E)\operatorname{ch}(F),
$$

且

$$
\operatorname{td}(E\oplus F)
=
\operatorname{td}(E)\operatorname{td}(F).
$$

**证明.** 拉回到共同的 splitting space。若 $E,F$ 的 roots 分别为 $x_i,y_j$，
直和的 roots 是二者并集，所以 Chern character 的和式相加，Todd 因子的乘积相乘。
张量积的 roots 为 $x_i+y_j$，故

$$
\operatorname{ch}(E\otimes F)
=
\sum_{i,j}e^{x_i+y_j}
=
\left(\sum_i e^{x_i}\right)
\left(\sum_j e^{y_j}\right).
$$

$\pi^*$ 单射，三式下降到 $X$。证毕。

对短正合列 $0\to E'\to E\to E''\to0$，Whitney 公式给出与 $E'\oplus E''$
相同的 Chern 类，因而 $\operatorname{ch}(E)=\operatorname{ch}(E')+\operatorname{ch}(E'')$。
所以 $\operatorname{ch}$ 定义环同态

$$
\operatorname{ch}:K^0(X)\to H^{\mathrm{even}}(X,\mathbb Q).
$$

对复曲线，高于二次的 cohomology 消失，因而

$$
\operatorname{td}(T_X)=1+\frac12c_1(T_X).
$$

## 7.3 GRR 输入与到点映射

导出推前先要落在公式所用的 $K$-群里。附录 AC 将 Grauert 的相干性和有界性
传到光滑目标上的 perfect 性，并给出推前到奇异目标时的闭点反例。
[附录 AC，推论 AC.4 与例 AC.4.1](AC_grauert_direct_image_and_finiteness.md)

**外部输入定理 7.5（Grothendieck--Riemann--Roch，光滑绝对形式）.** 对下述两种
情形，设 $a\in K_0(\operatorname{Perf}(X))$，用 $[Rf_*]$ 表示 perfect 复形的导出
推前所诱导的 $K$-群同态。则

$$
\operatorname{ch}([Rf_*]a)\operatorname{td}(T_Y)
=
f_*\bigl(
\operatorname{ch}(a)\operatorname{td}(T_X)
\bigr)
$$

成立，其中等式右侧的 $f_*$ 为相应上同调理论的推前。

- $X,Y$ 为光滑复代数簇且 $f$ proper。取代数 GRR 的 cycle class，可在
  $H^{\mathrm{even}}(Y,\mathbb Q)$ 中得到等式。上同调推前由复取向下的
  Borel--Moore 同调推前给出。proper 推前保持有界相干上同调，光滑目标的正则性
  使所得复形完美。在两端，按上同调层取交错和把完美复形的 $K_0$ 识别为相干
  层的 $G_0$，于是 $[Rf_*]$ 对应相干 $G$-理论的 proper 推前。
  [Fulton–Gillet，Riemann–Roch Theorem 与推论 1，第 288–289 页](https://www.numdam.org/article/BSMF_1983__111__287_0.pdf#page=3)
  · [有界相干推前](https://stacks.math.columbia.edu/tag/08E2)
  · [正则概形上的完美性](https://stacks.math.columbia.edu/tag/0FDC)
- $X,Y$ 为紧复流形，$f$ 为全纯映射。Clausen--Scholze 用
  $\bigoplus_i H^i(Y,\Omega_Y^i)$ 中的 Hodge 类陈述等式。其引理 14.8
  保证推前保持 perfect 复形，定理 14.9 构造从该 $K$-群到 Hodge 上同调的
  Chern character，Hodge 推前由 Serre 对偶定义。
  [CS26 定理 14.9、注 14.10](https://arxiv.org/pdf/2605.11731v1#page=131)

奇异代数簇可使用从相干 $G$-理论到 Chow 同调的 Todd 类变换。对不紧复流形之间的
proper 全纯映射，第二项的原始证明需要进一步推广。

法锥形变、Chern character 的构造和推前相容的证明步骤可从附录 AE、AK、AP 查找。

**定理 7.6（HRR）.** 若 $X$ 是光滑 proper 复代数簇或紧复流形，$E$ 为向量丛，则

$$
\chi(X,E)
=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

积分取对应的顶次类。在紧复流形上使用 Hodge 类时，积分由 Serre trace 给出。

**证明.** 对结构映射 $f:X\to *$ 应用输入定理 7.5。点的 tangent bundle 为零，
$\operatorname{td}(T_*)=1$。在
$K^0(*)\cong\mathbb Z$ 中，

$$
[Rf_*E]
=
\sum_i(-1)^i[H^i(X,E)]
=
\chi(X,E),
$$

而点上的 Chern character 把有限维向量空间送到其维数。因此 GRR 左侧为
$\chi(X,E)$，右侧的 $f_*$ 正是取顶次积分，得到公式。证毕。

对紧复流形，用拓扑 Chern 类在奇异上同调中写出的 HRR 也成立，可由 Dolbeault
复形的指标公式取得。
[Atiyah--Singer，定理 3](https://doi.org/10.1090/S0002-9904-1963-10957-X)

**命题 7.7.** HRR 两侧都是 $K^0(X)$ 上的群同态。用奇异上同调时取值于
$\mathbb Q$，用 Hodge 上同调时取值于 $\mathbb C$。

**证明.** 左侧由命题 7.1，取值可经维数的整数嵌入相应系数域。右侧中
$\operatorname{ch}$ 可加，乘以固定类 $\operatorname{td}(T_X)$ 和积分都是线性映射。
因此它也尊重 $K^0$ 关系。证毕。

所以若 $K^0(X)$ 有一组已知生成元，只需在生成元上核验 HRR；这是一条接受特征类输入
后的完整形式化约。

## 7.4 Euler characteristic 是导出迹

设 $C\in D^b(\mathbb C)$ 有有限维 cohomology。第四章命题 4.6 给出

$$
C\simeq\bigoplus_iH^i(C)[-i].
$$

**命题 7.8.** categorical trace 满足

$$
\operatorname{Tr}(\operatorname{id}_C)
=
\sum_i(-1)^i\dim H^i(C).
$$

**证明.** 用上式的有限维零微分模型计算。迹的复合先取余求值，再交换两因子，
最后求值。对次数 $i$ 的基向量 $v$，其对偶 $v^\vee$ 位于次数 $-i$。交换
$v\otimes v^\vee$ 时产生 Koszul 符号 $(-1)^{i(-i)}=(-1)^i$，求值给出 $1$。
按所有同调基向量相加就是所述交错和。证毕。

若有从 $D(\mathbb C)$ 的 perfect 子范畴出发的 $\mathbb C$-线性强对称幺半实现，
并且相应比较把 $R\Gamma(X,E)$ 送到 $R\Gamma_{\mathrm{an}}(X,E)$，那么实现保持
求值、余求值和迹。解析对象的恒等态射之迹于是仍是 $\chi(X,E)$。输入定理 7.5 再
把这个数与特征类积分比较。

## 7.5 Worked example：$\mathbb P^1$ 上的两种 $d+1$

以下用奇异上同调和复取向下的顶次积分。令

$$
H=c_1(\mathcal O(1))\in H^2(\mathbb P^1,\mathbb Q),
\qquad
H^2=0,
\qquad
\int_{\mathbb P^1}H=1.
$$

这里 $H^2$ 属于实次数四，因射影直线实维数为二而为零。最后的归一化也可用超平面
截面看出：$X_1$ 是 $\mathcal O(1)$ 的一个截面，在 $U_0$ 的标架中是函数 $z$，
只有一个单零点，故第一 Chern 数为 $1$。

对任意整数 $d$，

$$
\operatorname{ch}(\mathcal O(d))
=e^{dH}=1+dH.
$$

由第五章的转移函数计算，$\omega_{\mathbb P^1}\simeq\mathcal O(-2)$。切丛在
复维一就是典范丛的对偶，故 $T_{\mathbb P^1}\simeq\mathcal O(2)$，从而
$c_1(T_{\mathbb P^1})=2H$。这一步也可用 Euler 序列求得，见练习 7.2。因此

$$
\operatorname{td}(T_{\mathbb P^1})
=
1+\frac12c_1(T_{\mathbb P^1})
=
1+H.
$$

相乘并取顶次项：

$$
\int_{\mathbb P^1}
(1+dH)(1+H)
=
\int_{\mathbb P^1}
\bigl(1+(d+1)H\bigr)
=
d+1.
$$

对 $d=-3$，顶次项的系数是 $-3+1=-2$，与第四章的
$h^0-h^1=0-2$ 一致。切丛的 Todd 类贡献了 $+1$，而线丛的 Chern 特征单独给出
$-3$。一般 $d$ 的同调计算也给出 $d+1$。更高维的系数提取见
[附录 U](U_hrr_for_projective_space_line_bundles.md)。

## 7.6 从数值公式回到函子关系

到点的特征数计算使用 proper 推前。下一章转到开嵌入
$\mathbb C^\times\hookrightarrow\mathbb C$，直接在边界点比较普通推前与紧支撑推前。

## 练习

[查看本章解答](SOLUTIONS.md#第七章)

<div data-mb-exercise="v3-7-1">

**练习 7.1.** 用 Chern roots 证明
$\operatorname{ch}(E^\vee)=\sum_ie^{-x_i}$，并写出到 cohomological degree $4$ 的展开。

</div>

<div data-mb-exercise="v3-7-2">

**练习 7.2.** 用 Euler 序列
$0\to\mathcal O\to\mathcal O(1)^{\oplus2}\to T_{\mathbb P^1}\to0$
推出 $c_1(T_{\mathbb P^1})=2H$，补全例 7.5 中 Todd 类的计算。

</div>

<div data-mb-exercise="v3-7-3">

**练习 7.3.** 对二项复形
$0\to\mathbb C^a\xrightarrow{d}\mathbb C^b\to0$，将 $\mathbb C^a$ 放在次数零，
直接比较恒等态射的 supertrace 与
cohomology 的交错维数。

</div>
