# 附录 AQ：复几何主定理包与凝聚闭包

## AQ.0 目标

第三卷已经分别处理 Dolbeault、有限性、Serre duality、GAGA 和 Riemann-Roch。本附录把它们组织成一个主定理包，说明在接受输入定理后，凝聚/analytic 语言中的结论如何同时闭合。

本附录不新增深层输入；它证明输入定理之间的形式组合。

## AQ.1 输入包

固定一个紧复流形 $X$。设 $\operatorname{Coh}(X)$ 为相干解析层范畴，$D^b_{\operatorname{coh}}(X)$ 为有界相干导出范畴。

本附录使用以下输入：

1. Dolbeault resolution、Fréchet 项的 liquid membership，以及闭值域的
   Hodge--Fredholm 输入。Fréchet 满射的参数提升见第二卷第五章。
2. Grauert 或 Hodge-Fredholm 有限性；
3. Serre duality 或 Grothendieck-Serre duality；
4. 若 $X=Y^{an}$ 来自 proper algebraic variety，则使用 GAGA；
5. 若 $X$ smooth proper algebraic 或处在 HRR 适用范围，则使用 GRR/HRR；
6. Clausen-Scholze 的 condensed/analytic complex geometry 建模。

这些输入的外部部分见总登记表 [../INPUT_THEOREM_REGISTER.md](../INPUT_THEOREM_REGISTER.md)。

## AQ.2 有限性闭包

**定理 AQ.1（相干上同调有限性闭包）。** 若接受 Grauert 有限性，对任意

$$
\mathcal F\in\operatorname{Coh}(X)
$$

有

$$
\dim_\mathbb C H^q(X,\mathcal F)<\infty
$$

对所有 $q$ 成立。因而

$$
R\Gamma(X,\mathcal F)
$$

在 $D(\mathbb C)$ 中等价于有限维向量空间的有界复形。若改用 Hodge--Fredholm
输入，则同一结论适用于有全局有限局部自由 resolution 的 $\mathcal F$。

**证明.** Grauert 路线：取 $f:X\to *$。Grauert 定理给

$$
R^qf_\ast\mathcal F
$$

为点上的相干解析层，即有限维复向量空间。这等于 $H^q(X,\mathcal F)$。

Hodge--Fredholm 路线中，附录 X 用全局有限 resolution 把向量丛的有限性传播到
$\mathcal F$。两条路线的上同调有界性分别来自输入定理 4.5 和附录 X 的有限谱序列。
再用命题 4.6 得到有限维有界模型。对有界相干复形，可沿其上同调层的有限截断三角
逐步使用同一论证。证毕。

**推论 AQ.2（analytic/liquid 紧性口径）。** 固定 $0<p\le1$。在第二卷输入
D.5-D.6 的 $p$-liquid 范畴中，有限维复向量空间 $W$ 的凝聚化
$\underline W$ 是有限自由 $\underline{\mathbb C}$-模。因此 AQ.1 的经典
$R\Gamma(X,\mathcal F)$ 在点上的 liquid 实现中对应 compact/perfect 对象。若
另有解析全局截面与此实现的比较等价，结论适用于该解析全局截面。

**证明.** 选一组有限基得 $\underline W\cong\underline{\mathbb C}^{\oplus n}$；
第二卷输入 D.5 保证单位对象是 liquid 范畴的紧投射生成元之一。有限有界复形由有限次
shift、cone 和有限直和构成，compact/perfect 性对这些操作封闭。证毕。

## AQ.3 Serre 对偶闭包

设 $n=\dim_\mathbb C X$，$\omega_X$ 为 canonical bundle；奇异情形用 dualizing complex $\omega_X^\bullet$。

**定理 AQ.3（Ext-Serre duality 形式）。** 接受 Grothendieck-Serre duality 输入后，对 $\mathcal F\in D^b_{\operatorname{coh}}(X)$ 有自然 perfect pairing

$$
H^i(X,\mathcal F)
\times
\operatorname{Ext}^{-i}_X(\mathcal F,\omega_X^\bullet)
\to
\mathbb C.
$$

在 $X$ smooth 且 $\mathcal F$ 为向量丛 $E$ 时，它化为

$$
H^i(X,E)^\vee
\cong
H^{n-i}(X,E^\vee\otimes\omega_X).
$$

**证明.** Grothendieck-Serre duality 给导出同构

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X^\bullet)).
$$

因为复向量空间的线性对偶是精确反变函子，等价在第 $-i$ 次上同调给出
$H^i(X,\mathcal F)^\vee\cong\operatorname{Ext}^{-i}_X(\mathcal F,\omega_X^\bullet)$。
AQ.1 保证有限维，因而配对完美。smooth 向量丛情形中

$$
R\mathcal Hom(E,\omega_X[n])
\simeq
E^\vee\otimes\omega_X[n],
$$

得到第二式。证毕。

**推论 AQ.4（trace/counit 解释）。** 在 $f_* \simeq f_!$ 且
$f^!\mathbb C\simeq\omega_X^\bullet$ 与 AQ.3 的 trace 比较相容的六函子模型中，
若 $f:X\to *$，则 AQ.3 的配对由

$$
f_! \dashv f^!
$$

的 counit/trace 诱导。

**证明.** 由命题 5.7，

$$
f_* R\mathcal Hom_X(\mathcal F,\omega_X^\bullet)
\simeq
R\mathcal Hom_*(f_!\mathcal F,\mathbb C).
$$

右侧由 proper 比较识别为 $R\Gamma(X,\mathcal F)^\vee$。伴随同构下的配对来自
内部 Hom 的求值，以及推前后的余单位 $f_!f^!\mathbb C\to\mathbb C$，故在所假设
的比较中得到 AQ.3 的配对。证毕。

## AQ.4 GAGA 闭包

设 $Y$ 是 proper $\mathbb C$-scheme，$X=Y^{an}$。

**定理 AQ.5（GAGA theorem package）。** 接受 Serre GAGA 或形式 GAGA 输入后，解析化函子给等价

$$
\operatorname{Coh}(Y)
\simeq
\operatorname{Coh}(X),
$$

并对 $\mathcal F\in\operatorname{Coh}(Y)$ 给上同调比较

$$
H^q(Y,\mathcal F)
\cong
H^q(X,\mathcal F^{an}).
$$

逐项解析化给出 $D^b(\operatorname{Coh}(Y))\simeq D^b(\operatorname{Coh}(X))$。
若使用 $D^b_{\operatorname{coh}}$ 记号表示有界相干上同调子范畴，则有

$$
D^b_{\operatorname{coh}}(Y)
\simeq
D^b_{\operatorname{coh}}(X).
$$

**证明.** 相干层范畴等价及上同调比较是经典 GAGA 输入。命题 6.3 将 exact
等价延伸到相干层范畴的有界导出范畴，命题 6.4 用有限过滤把自然比较扩张到这些复形
的 $R\Gamma$。最后一式是推论 6.7，所用的是 Ext 层的比较、上同调比较和有限截断。
证毕。

**推论 AQ.6（代数-解析有限性与对偶相容）。** 在 AQ.5 的比较中，经典
Euler characteristic 两侧相同。若典范对象及 trace 在比较中对应，则 Serre
配对也对应。若 Chern character、Todd 类及到点推前在选定的上同调比较中对应，
则对应对象的 HRR 等式可在两侧互推。

**证明.** 由自然的 $R\Gamma$ 比较，Euler characteristic 逐次相等。有界导出
等价识别相干对象间的 Ext，和已假设的典范对象、trace 比较一起识别对偶配对。
HRR 右侧在指定的特征类及推前比较下相等，代入已比较的左侧即得。证毕。

## AQ.5 HRR/GRR 闭包

设 $X$ 为 smooth proper complex variety 或紧复流形。

**定理 AQ.7（HRR theorem package）。** 对 $E\in K^0(X)$，接受 HRR 输入后有

$$
\chi(X,E)=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

若 $f:X\to Y$ 处在输入定理 7.5 的任一范围，令 $a=[E]$ 表示相应 perfect
复形的类。则

$$
\operatorname{ch}([Rf_*]a)\operatorname{td}(T_Y)
=
f_\ast(\operatorname{ch}(a)\operatorname{td}(T_X)).
$$

**证明.** 第一式是第二式在 $Y=*$ 时的特例。书内已证明：

1. Euler characteristic 对 distinguished triangle 可加；
2. Chern character 对 $K^0$ 加法和乘法相容；
3. Todd class 对 exact sequence 乘法相容；
4. proper pushforward 复合相容；
5. projective space line bundle 情形可直接计算。

一般式的深层部分是 GRR 输入；接受后，以上形式性质保证公式可在 $K$-群上稳定传播。证毕。

**推论 AQ.8（与有限性和 GAGA 的相容）。** 在 AQ.5 的光滑 proper 情形中，HRR
的左侧可用解析上同调计算。在兼容 cycle class、Chern 类及取度数的比较下，右侧可用
代数特征类或解析化后的拓扑特征类计算。

**证明.** 左侧

$$
\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E)
$$

由 AQ.1 有限。GAGA 给代数与解析 cohomology 比较。特征类比较是 GAGA/Betti-de Rham 比较输入；接受后右侧一致。证毕。

## AQ.6 凝聚/analytic 总闭包

**定理 AQ.9（凝聚复几何主闭包）。** 接受 AQ.1-AQ.8 的输入定理和 Clausen-Scholze 建模后，紧复几何中的以下对象可在 condensed/analytic 语言中同时表达，并保持经典结论：

1. $R\Gamma(X,\mathcal F)$ 的有限性；
2. Serre/Grothendieck duality 的 trace pairing；
3. GAGA 的范畴等价与上同调比较；
4. HRR/GRR 的 Euler characteristic 与 characteristic class 公式；
5. liquid Dolbeault 模型与经典 Dolbeault cohomology 的比较。

**证明.** Clausen-Scholze 建模把复解析对象、相干层和相关函数空间送入
condensed/analytic 框架。第二卷附录 P 分开检查 Fréchet 项的 liquid membership 与
quotient 的凝聚严格性，第三卷附录 N、R 给 Dolbeault resolution 的 sheaf cohomology
计算形式层。AQ.1--AQ.8 分别建立有限性、对偶、GAGA 和 RR 的形式后果，并列明把
经典 $R\Gamma$、trace 和特征类与解析对应物识别时所用的额外比较。证毕。

## AQ.7 基本完本意义

本附录说明：第三卷在“输入定理型严格教材”标准下可以闭合为一个 theorem package。它没有重证外部深定理，但已经证明外部输入一旦接受，主结论之间的逻辑关系不再缺环。

## 练习

1. 用 AQ.1 证明 $R\Gamma(X,\mathcal F)$ 是 $D(\mathbb C)$ 中 perfect object。
2. 从 AQ.3 推出紧 Riemann 曲面上线丛的 Serre 对偶公式。
3. 证明 exact equivalence of abelian categories 诱导 bounded derived categories 的等价。
4. 说明 HRR 为什么需要有限性才能把左侧解释为 Euler characteristic。
