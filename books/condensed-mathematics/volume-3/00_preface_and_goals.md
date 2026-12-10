# 序章：从函数空间到复几何定理

射影直线上的线丛 $\mathcal O(-3)$ 在两张标准坐标图上都平凡。全局截面是零，
而交集上的截面还留下两个无法由两图之差消去的类。以下直接算出这两个类，后面用
同一对代表计算解析上同调、留数配对与 Euler 特征数。
两张图之间的转移式会决定哪些 Laurent 项能被消去，配对时也沿用这组坐标。

## 0.1 一条可计算的线索

取标准覆盖 $U_0=\{X_0\ne0\}$、$U_\infty=\{X_1\ne0\}$，并令
$z=X_1/X_0$、$w=z^{-1}$。在代数坐标图上，$\mathcal O(d)$ 的截面分别写为
$f_0(z)e_0$ 和 $f_\infty(w)e_\infty$，其中 $f_0,f_\infty$ 为多项式。在交集上，
用转移式 $e_\infty=z^de_0$ 把第二条截面换到 $e_0$ 标架，再减去第一条。由此得到
Čech 微分

$$
\delta:\mathbb C[z]\oplus\mathbb C[w]\longrightarrow
\mathbb C[z,z^{-1}],
\qquad
\delta(f_0,f_\infty)=z^df_\infty(z^{-1})-f_0.
$$

当 $d=-3$，两个分量的像分别张成非负幂与不大于 $-3$ 的幂，因而核为零、余核由
$[z^{-2}]$ 和 $[z^{-1}]$ 张成。本卷按这一顺序使用两条基向量。两张图及其交集均
仿射，拟相干层在其上高阶上同调消失。因此 $\ker\delta=H^0$、
$\operatorname{coker}\delta=H^1$。任意 $d$ 的代数计算见
[附录 H](H_p1_line_bundle_cech_calculation.md)。

例如在 $d=-3$ 时，取交集上的截面系数
$g=z^3+z^{-2}+2z^{-1}+3z^{-4}$。由于
$\delta(-z^3,3w)=z^3+3z^{-4}$，其余核类是 $[z^{-2}]+2[z^{-1}]$。
第四章会对全纯 Laurent 级数做同样的消元，并说明所取原像为何仍是整函数。

## 0.2 从这个例子进入一般情形

在解析坐标图上，交集的截面由全纯函数给出，展开后可以有无穷多个正幂和负幂。处理
这些函数的收敛、处理导出函子的正合性，是本卷要衔接的两件事。对带拓扑的截面空间
$V$，凝聚化用

$$
S\longmapsto\operatorname{Cont}(S,V)
$$

记录紧参数空间上的连续族。第一章算出全纯函数的连续族，第二章用一个点层说明
相干性的局部有限表示。第三章用 Dolbeault 复形计算经典上同调，再以闭值域和
Fréchet 满射的参数提升比较逐项凝聚化后的上同调。
[Fréchet 满射的参数提升](../volume-2/05_liquid_vector_spaces.md)

有了计算复形，第四章才引入 Hodge–Fredholm 有限性，得到可以取有限维对偶和交错维数
的上同调。第五章构造配对，第六章另问解析化能否保留这些上同调，第七章计算它们的
交错维数。第八章沿一般映射重新考察推前、支撑和对偶。

## 0.3 外部定理与书内计算

各章在用到 Oka 相干性、Dolbeault 局部引理、Hodge–Fredholm、Grauert、Serre 对偶、
GAGA 或 Riemann–Roch 时写出所需版本。逐项凝聚化得到的 Dolbeault 模型与
Clausen–Scholze 的解析导出截面的比较另有条件，可随正文查阅。
[经典输入](F_classical_complex_geometry_prerequisites.md) ·
[凝聚建模定理图谱](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 练习

[查看本章解答](SOLUTIONS.md#序章)

<div data-mb-exercise="v3-0-1">

**练习 0.1.** 由上面的 Čech 微分证明
$H^1(\mathbb P^1,\mathcal O(-2))$ 由 $z^{-1}$ 的类生成。

</div>

<div data-mb-exercise="v3-0-2">

**练习 0.2.** 设 $d\ge0$。说明留数配对为何把
$H^0(\mathbb P^1,\mathcal O(d))$ 的基 $1,z,\ldots,z^d$
与 $H^1(\mathbb P^1,\mathcal O(-d-2))$ 的某组基逐项配对。用 $dz$ 作典范丛在
$z$ 图上的标架，留数取乘积中 $z^{-1}dz$ 的系数。

</div>

<div data-mb-exercise="v3-0-3">

**练习 0.3.** 给出一个无限维 Fréchet 空间复形，其上同调有限维；指出仅看复形各项
维数为何不能推出或否定有限性。

</div>
