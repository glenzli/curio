# 第八章：复几何应用的范畴语言

取紧的 $n$ 维复流形 $X$，记 $f:X\to *$。Serre 对偶先要求取全局截面再取对偶，
而一个对偶公式会先在 $X$ 上取局部 Hom，再取全局截面。第七章的伴随与投影公式
解释这两个顺序为何相容。计算时须指定所用的系数范畴，以及 $f^!$ 对单位对象的值。

## 8.1 复形进入 liquid 范畴

取全纯向量丛 $E$。把光滑的 $E$ 值 $(0,q)$-形式记为 $\mathcal A^{0,q}(E)$。
全局截面及 $\bar\partial$ 组成 Fréchet 复形。局部 Dolbeault 引理和光滑形式层
的无高阶上同调使这个复形计算经典的 $R\Gamma(X,\mathcal O(E))$。
逐项凝聚化后，第五章给出 $p$-liquid 结构，复线性的微分保留逐项乘 $i$ 的复结构。
要比较第 $q$ 次上同调，先验证 $B^q=\operatorname{im}\bar\partial^{q-1}$ 闭，
再对到 $B^q$ 和 $Z^q/B^q$ 的两张满射使用参数提升，其中
$Z^q=\ker\bar\partial^q$。第三卷在 $\mathbb P^1$ 的 $\mathcal O(-3)$ 上把
两个 Čech 类写成光滑代表，并用积分验证闭性。
[Dolbeault 模型](../volume-3/03_dolbeault_complexes_and_liquid_modules.md#36-dolbeault-复形凝聚化后的上同调) ·
[射影直线的计算](../volume-3/04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调)

经典 $R\Gamma(X,\mathcal F)$ 的逐次有限性来自 Grauert 的直接像定理。再有上同调
有界性时，选取各次代表可得一个有限维有界复形到它的拟同构。与解析范畴中
$f_*\mathcal F$ 的识别须使用对应的比较定理。
[有限性与有界性](../volume-3/04_finiteness_of_coherent_cohomology.md) ·
[解析比较的范围](../volume-3/AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 8.2 从紧支撑推前到 Serre 对偶

**外部输入 8.1（紧复流形到点）.** 记 $\mathcal C_X$ 为 CS26 的 liquid
拟相干复形范畴，$\mathcal C_*$ 为点上的复系数范畴，$\mathbf 1_*$ 为其单位。
在上述 $f$ 上，proper 比较给出 $f_!\simeq f_*$，相对对偶公式给出
$f^!\mathbf1_*\simeq\omega_X[n]$。投影公式也在这些范畴中成立。
[CS26 Theorems 12.15、13.6](https://arxiv.org/abs/2605.11731v1)

取 $F\in\mathcal C_X$，用任意 $P\in\mathcal C_*$ 检验 $f_*F$ 的内部对偶。
写 $\operatorname{Map}_*$ 和 $\operatorname{Map}_X$ 分别表示两处的映射空间。
由外部输入 8.1，

$$
\begin{aligned}
\operatorname{Map}_*(P\otimes f_*F,\mathbf1_*)
&\simeq\operatorname{Map}_*(f_!(f^*P\otimes F),\mathbf1_*)\\
&\simeq\operatorname{Map}_X(f^*P\otimes F,\omega_X[n])\\
&\simeq\operatorname{Map}_*(P,f_*R\underline{\operatorname{Hom}}_{\mathcal C_X}(F,\omega_X[n])).
\end{aligned}
$$

第一步用 proper 比较和投影公式，后两步用两组伴随与内部 Hom 的定义。
由 Yoneda 引理得到 $\mathcal C_*$ 中的等价

$$
R\underline{\operatorname{Hom}}_{\mathcal C_*}(f_*F,\mathbf1_*)
\simeq
f_*R\underline{\operatorname{Hom}}_{\mathcal C_X}(F,\omega_X[n]).
$$

对经典相干层 $\mathcal F$，令 $F$ 为它在 $\mathcal C_X$ 中的实现。
相干实现与经典导出运算的比较把 $f_*F$ 识别为经典导出截面的实现，并把
右侧的内部 Hom 比较为经典的导出层 Hom。由此在 $D(\mathbb C)$ 中得到

$$
R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,\mathcal F),\mathbb C)
\simeq R\Gamma\bigl(X,R\mathcal Hom_X(\mathcal F,\omega_X)[n]\bigr).
$$

取 $-i$ 次上同调，得到

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X).
$$

当 $\mathcal F$ 局部自由时，这条公式中的导出层 Hom 由
$\mathcal F^\vee\otimes\omega_X$ 计算。
[第三卷 Serre 对偶](../volume-3/05_serre_duality.md)

**例 8.2（曲线上的点支撑层）.** 取紧复曲线 $X$ 与一点 $x\in X$，
令 $\mathbb C_x$ 是点支撑相干层。第三卷第 2.3 节的局部分解表明，
$R\mathcal Hom_X(\mathbb C_x,\omega_X)$ 只有次数 $1$ 的同调，该同调是支撑在
$x$ 的一维层。点支撑层的所有限制映射都满，故取导出全局截面后，
$\operatorname{Ext}_X^1(\mathbb C_x,\omega_X)$ 为一维，与
$H^0(X,\mathbb C_x)^\vee$ 相合。普通对偶层
$\mathcal Hom_X(\mathbb C_x,\mathcal O_X)$ 为零。
[第三卷第 2.3 节](../volume-3/02_coherent_sheaves_and_derived_categories.md)

## 8.3 GAGA 与 Riemann–Roch 的对象

GAGA 的输入是 proper 有限型 $\mathbb C$-概形 $X_{\mathrm{alg}}$ 及其解析化
$X_{\mathrm{alg}}^{\mathrm{an}}$。CS26 Theorem 13.10 比较两侧的伪相干复形范畴
$D_{\mathrm{pc}}$。这里的全忠实性已经比较上同调，因为
$H^i(X_{\mathrm{alg}},\mathcal F)$ 可写成从结构层到 $\mathcal F[i]$ 的
导出态射群，解析化把这两个对象分别送到 $\mathcal O_{X^{\mathrm{an}}}$ 和
$\mathcal F^{\mathrm{an}}[i]$。经典的有界相干上同调比较另见
[第三卷 GAGA](../volume-3/06_gaga.md)。

CS26 Theorem 14.9 从紧复流形间的态射与 perfect 复形出发，在 Hodge 上同调中比较
推前与乘 Todd 类后的 Chern 特征。取目标为单点得到 Hirzebruch–Riemann–Roch。
这条主线直接使用复流形上的几何对象。[第三卷 Riemann–Roch](../volume-3/07_hirzebruch_riemann_roch.md)

## 练习

[查看本章解答](SOLUTIONS.md#第八章)

<div data-mb-exercise="v2-8-1">

**练习 8.1.** 在第 8.2 节的公式里取 $-i$ 次上同调，核对右边为何是
$\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X)$。

</div>

<div data-mb-exercise="v2-8-2">

**练习 8.2.** 举一个 $D(\mathbb C)$ 中各次上同调有限维、但上同调无界的对象，
并说明它为何不是 perfect。

</div>

<div data-mb-exercise="v2-8-3">

**练习 8.3.** 在曲线的局部坐标 $z$ 下，用第三卷第 2.3 节的两项分解计算
$R\mathcal Hom_X(\mathbb C_x,\omega_X)$ 的次数 $0$ 和 $1$ 同调，验证例 8.2。

</div>

<div data-mb-exercise="v2-8-4">

**练习 8.4.** 分别列出 CS26 GAGA 和 Hodge 上同调版本 Riemann–Roch 的来源对象，
指出哪一条需要从代数概形先作解析化。

</div>
