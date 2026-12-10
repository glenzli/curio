# 附录 AC：Grauert 直接像定理与有限性

## AC.0 目标

一族紧复空间的相干上同调在底空间上形成高阶直接像。本附录先用 Grauert 定理
得到这些直接像的相干性，再看什么条件能使导出推前成为 perfect 复形。

## AC.1 Grauert direct image theorem

**输入定理 AC.1（Grauert direct image theorem）.** 设

$$
f:X\to Y
$$

是 proper holomorphic map，$\mathcal F$ 是 $X$ 上相干解析层。则对每个 $q\ge0$，

$$
R^qf_\ast\mathcal F
$$

是 $Y$ 上相干解析层。
[Grauert，§6 Hauptsatz I，第 59 页](https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf#page=58) ·
[Demailly，第 IX 章定理 (5.1)，第 429 页](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=429)

若纤维复维数统一不超过 $d$，还可给出一个上同调次数界。对任一点 $y$ 以
拓扑 proper 换基计算 $(R^qf_*\mathcal F)_y$，得到
$H^q(f^{-1}(y),\mathcal F|_{f^{-1}(y)})$。这里用的是底层拓扑空间上的逆像层。
纤维的覆盖维数不超过 $2d$，可在局部解析图中用半解析集三角剖分得到。纤维紧且
可度量，故每个开覆盖可细化为重数至多 $2d+1$ 的覆盖。由 Čech 与层上同调比较，
$q>2d$ 时上述各茎为零，从而 $R^qf_*\mathcal F=0$。
[拓扑 proper 换基](https://stacks.math.columbia.edu/tag/09V4) ·
[Łojasiewicz 的局部三角剖分](https://numdam.org/item/ASNSP_1964_3_18_4_449_0/)

**输入定理 AC.2（Grauert 半连续与换基）.** 在 AC.1 的假设下，另设 $\mathcal F$
在 $Y$ 上平坦。函数

$$
y\mapsto \dim_{\mathbb C}H^q(X_y,\mathcal F|_{X_y})
$$

上半连续。若 $Y$ 约化且该函数在一个开邻域上恒定，则 $R^qf_*\mathcal F$ 在该
邻域局部自由，且对邻域中的每个 $y$，换基映射

$$
(R^qf_\ast\mathcal F)_y\otimes_{\mathcal O_{Y,y}}\mathbb C(y)
\to
H^q(X_y,\mathcal F|_{X_y})
$$

为同构。看计算纤维上同调的局部有限自由复形。两个相邻微分的秩都是下半连续的，
而 $h^q$ 恒定使两者的和恒定，故两者各自局部恒定。若一个微分的秩为 $r$，可在
邻域中反演某个非零的 $r$ 阶子式。约化性使逐点为零的 $r+1$ 阶子式作为函数也为零，
故消元后只剩秩 $r$ 的同构块。在次数 $q$ 中先取后一个微分的核，再商掉前一个微分
的像，得到局部自由层，且这两步与取纤维相容。附录 AN 给出换基失败的代数例子。
[Douady，§8 定理 3，第 62 页](https://www.numdam.org/article/AST_1974__16__49_0.pdf#page=15) ·
[Siu，定理 G–R，第 203 页](https://people.math.harvard.edu/~siu/siu_reprints/siu_deformation_dimension_cohomology_math_ann1971.pdf#page=2) ·
[附录 AN，§AN.3](AN_grauert_banach_complex_and_direct_images.md)

## AC.2 紧空间有限性

**定理 AC.3（coherent cohomology finite-dimensionality）.** 若 $X$ 是紧复空间，$\mathcal F$ 是相干解析层，则

$$
\dim_{\mathbb C}H^q(X,\mathcal F)<\infty
$$

对所有 $q$ 成立。

**证明.** 令

$$
f:X\to *
$$

为到一点的 proper holomorphic map。由 Grauert direct image theorem，

$$
R^qf_\ast\mathcal F
$$

是点上的相干解析层。点上的相干解析层等价于有限维复向量空间。又

$$
R^qf_\ast\mathcal F
=
H^q(X,\mathcal F).
$$

故 $H^q(X,\mathcal F)$ 有限维。证毕。

## AC.3 与向量丛 Hodge 方法的关系

附录 Z-AA 证明了向量丛情形的 Hodge/Fredholm 路线。附录 X 证明若 $\mathcal F$ 有全局有限局部自由 resolution，则向量丛有限性传播到 $\mathcal F$。

Grauert 定理更强，因为它不要求 $\mathcal F$ 有全局有限局部自由 resolution，也允许奇异紧复空间。

## AC.4 Derived direct image 形式

把 AC.1 的相干性与上述次数界结合。

**推论 AC.4.** 若 $f:X\to Y$ proper、纤维维数一致有界，且
$\mathcal F\in D^b_{\operatorname{coh}}(X)$，则

$$
Rf_\ast\mathcal F\in D^b_{\operatorname{coh}}(Y).
$$

**证明.** 对有界复形取 hypercohomology spectral sequence

$$
E_2^{p,q}=R^pf_\ast H^q(\mathcal F)
\Rightarrow
H^{p+q}(Rf_\ast\mathcal F).
$$

每个 $H^q(\mathcal F)$ 相干，AC.1 给 $R^pf_\ast H^q(\mathcal F)$ 相干。
$q$ 仅取有限多个值，且对这些层由 AC.1 可在统一的充分大 $p$ 截断。相干层对
核、余核和扩张封闭，故谱序列给出有界的相干上同调。证毕。

若 $Y$ 光滑，第二章中有界相干复形的局部有限自由分解表明 $Rf_*\mathcal F$ 是
perfect。结构映射 $X\to *$ 尤其满足这个条件。

**例 AC.4.1（推到奇异点）。** 取射影平面中的两条相交直线
$Y=\{UV=0\}\subset\mathbb P^2_{[U:V:W]}$，令 $i:\{p\}\hookrightarrow Y$
为交点 $p=[0:0:1]$ 的闭嵌入。在一点上，$\mathcal O_{\{p\}}$ 是自由秩一模。
由于 $i_*$ 的截面在含 $p$ 的开集上取原模，在其余开集上取零，$i_*$ 是精确函子。
所以 $Ri_*\mathcal O_{\{p\}}$ 是次数零的相干点层。

在 $p$ 处，其茎为 $k=A/(u,v)$，其中 $A=\mathbb C\{u,v\}/(uv)$。它有自由分解

$$
\cdots\longrightarrow A^2
\xrightarrow{\operatorname{diag}(u,v)} A^2
\xrightarrow{\operatorname{diag}(v,u)} A^2
\xrightarrow{(u\;\;v)} A\longrightarrow k\longrightarrow0 .
$$

前两种对角微分交替出现。因为 $(u)\cap(v)=0$、$\operatorname{Ann}(u)=(v)$
且 $\operatorname{Ann}(v)=(u)$，每步的核等于像。与 $k$ 张量后，所有微分都为零，
所以 $\operatorname{Tor}^A_j(k,k)\cong k^2$ 对每个 $j\ge1$ 成立。
因此该直接像的茎没有有限自由分解，直接像复形也就不是 perfect。相对 Riemann–Roch
中写 $K_0(\operatorname{Perf})$ 的推前，需要独立检查完美性。

## AC.5 condensed/analytic 接口

Clausen-Scholze 语境中，Grauert finite-dimensionality 需要被增强为 analytic/liquid 范畴中的 finiteness statement：

1. $R\Gamma(X,\mathcal F)$ 的底层 cohomology 有限维；
2. 该对象在 analytic/liquid 派生范畴中是 perfect 或 compact；
3. proper pushforward 与 classical $Rf_\ast$ 比较；
4. trace 和 duality 与该比较相容。

AC.3 只处理第一项。

## 练习

1. 证明点上的相干解析层等价于有限维复向量空间。
2. 用 AC.1 推出 compact Riemann surface 上相干层上同调有限维。
3. 说明在纤维维数有统一上界时，输入复形的有界性怎样给出输出的上下次数界。
4. 说明 Grauert finiteness 比附录 X 的有限性传播强在哪里。
