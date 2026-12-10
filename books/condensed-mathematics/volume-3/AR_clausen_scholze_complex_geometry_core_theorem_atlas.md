# 附录 AR：Clausen-Scholze 复几何核心定理图谱

## AR.0 目标

本附录把第三卷中使用的 Clausen-Scholze 复几何定理整理为核心图谱。第三卷不是把复几何当作凝聚数学的可选展示，而是把它作为 analytic/liquid 结构的主要检验场：

1. classical complex geometry 给出对象、上同调、对偶和 Riemann-Roch；
2. condensed/analytic/liquid 语言给出新的范畴表达；
3. Clausen-Scholze 的定理说明这两套语言相容。

本附录不新增外部输入；它把这些输入按教材主线排列。

## AR.1 建模定理

**核心定理 AR.1（复解析对象的 condensed/analytic 建模）。** 在讲次 XI 的
复解析空间模型中，导出拟相干范畴由局部解析模范畴沿覆盖下降得到。在复流形的紧
Stein 局部模型上，相干层由全纯函数芽环的有限表示模描述，见第二章输入 2.9。

**书内部分。** 第一章给出复解析空间的语言；第二章说明相干层和导出范畴；第二卷提供 analytic/liquid 范畴和 realization 接口。

**外部部分。** CS26 定理 6.1 构造有限型 $\mathbb C$-代数的局部解析化模型，
讲次 IX--XI 建立相干层的局部描述和复解析空间的建模。其定理 6.1、
推论 10.7 及讲次 XI 的具体定位见 [资料表](SOURCES.md)。

**依赖位置。** 第三卷第一、二章；第二卷附录 S、Z；第三卷附录 B、AQ。

## AR.2 Dolbeault-liquid 定理

**核心定理 AR.2（Dolbeault 复形的严格 liquid 比较）。** 固定
$0<p\le1$。对 compact complex manifold $X$ 和 holomorphic vector bundle
$E$，令 Dolbeault Fréchet 复形为

$$
\bigl(\Gamma(X,\mathcal A^{0,\bullet}(E)),\bar\partial\bigr)
$$

则每一项的凝聚化都是 $p$-liquid。闭值域的 Hodge--Fredholm 输入结合 Fréchet 满射的
参数提升，对每个 $q$ 给出

$$
H^q\!\left(\underline{\Gamma(X,\mathcal A^{0,\bullet}(E))}\right)
\cong
\underline{H^q_{\mathrm{top}}
\left(\Gamma(X,\mathcal A^{0,\bullet}(E))\right)}
\cong
\underline{H^q(X,E)}.
$$

第一个同构来自凝聚化后的核与商。第二个同构由 classical Dolbeault theorem 识别
底层向量空间，并用有限维性识别商拓扑与有限维通常拓扑。

**书内部分。** 第三章和附录 R 证明局部 Dolbeault 正合性，附录 N 证明细层复形的
上同调比较。第二卷第五章证明 Fréchet 满射对 profinite 参数族可提升，附录 P
把该提升应用于闭值域和闭形式的商。

**外部部分。** CS26 定理 2.14、引理 2.16 及其逆极限推论给 Fréchet 项的
liquid membership。Hodge–Fredholm 定理给闭值域和谐和代表。

**适用范围。** 这里闭像推出参数提升，依赖相关空间都为 Fréchet。对其他拓扑向量
空间，还要核对提升条件。连续 Green 算子在紧复流形上另外提供显式的链同伦等价。

**形式结论。** 每个上同调对象为有限自由 liquid 模，从这些上同调对象用有限次
截断三角得到有界 Dolbeault 模型，因此它也是 perfect。与独立构造的解析导出
全局截面比较时，使用第三章比较边界 3.10 所述条件。

## AR.3 相干有限性

**核心定理 AR.3（coherent cohomology finite-dimensionality）。** 对紧复空间 $X$ 和相干解析层 $\mathcal F$，

$$
\dim_\mathbb C H^q(X,\mathcal F)<\infty.
$$

**书内部分。** 第四章、附录 L、M、X、AC、AN、AQ 证明接受 Grauert 或 Hodge-Fredholm 输入后有限性如何传播，并说明 Stein-Čech 计算本身不推出有限维性。

**外部部分。** 经典 Grauert 直接像适用于一般相干层。Hodge--Fredholm 用于向量丛，
并可在全局有限向量丛 resolution 的条件下推广。CS26 定理 12.18 在无边界
proper 映射上证明 liquid 推前保持 $D_{\mathrm{pc}}$。

**凝聚意义。** 在解析全局截面与经典实现的比较下，$R\Gamma(X,\mathcal F)$ 成为
点上的 perfect 对象。经典有限性同时用于对偶配对和 Euler characteristic。

## AR.4 Serre 与 Grothendieck duality

**核心定理 AR.4（Serre duality in condensed/analytic language）。** 对 $n$-维紧复流形 $X$ 和向量丛 $E$，有 perfect pairing

$$
H^i(X,E)\times H^{n-i}(X,E^\vee\otimes\omega_X)\to\mathbb C.
$$

对紧复解析空间上的有界相干复形 $\mathcal F$，归一化的经典 dualizing complex
$\omega_X^\bullet$ 给出

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X^\bullet)).
$$

**书内部分。** 第五章、附录 J、O、AA、AD、AQ 证明链级配对、Hodge star 情形、有限 resolution 推广和 dualizing complex 形式后果。

**外部部分。** 一般紧复解析空间使用 Ramis--Ruget 的经典 dualizing complex
与 trace。CS26 定理 13.6 在相对维数 $d$ 的 smooth 映射上给出 liquid
范畴中的 $f^!M\simeq f^*M\otimes\Omega^d_{X/Y}[d]$。

**凝聚意义。** 对偶不仅是 vector space duality，还应与 $f_!\dashv f^!$、closed monoidal structure 和 analytic/liquid realization 相容。

## AR.5 GAGA

**核心定理 AR.5（GAGA theorem package）。** 对 proper 有限型
$\mathbb C$-scheme $Y$，解析化 $X=Y^{an}$ 给出相干层和上同调的经典比较：

$$
\operatorname{Coh}(Y)\simeq\operatorname{Coh}(X),
$$

$$
H^q(Y,\mathcal F)\cong H^q(X,\mathcal F^{an}),
$$

以及 $D^b(\operatorname{Coh}(Y))\simeq D^b(\operatorname{Coh}(X))$。
由第六章推论 6.7，还得到

$$
D^b_{\operatorname{coh}}(Y)\simeq D^b_{\operatorname{coh}}(X).
$$

**书内部分。** 第六章区分逐项解析化的有界导出等价和有界相干上同调等价，
并证明 Ext 层的比较如何经有限截断给出后一种等价。附录 K、Q、Y、AI、AO、AQ
记录 properness 边界、射影 GAGA 和形式函数的证明模块。

**外部部分。** 经典 GAGA 和解析形式代数化。CS26 定理 7.2 比较完整的代数与解析
liquid 拟相干范畴，定理 13.10 比较伪相干复形子范畴。

**凝聚意义。** GAGA 允许 algebraic coherent geometry 与 analytic/liquid realization 在同一 $R\Gamma$、trace 和 $K$-theory 语言中比较。

## AR.6 HRR 与 GRR

**核心定理 AR.6（HRR/GRR theorem package）。** 对 smooth proper 情形，有

$$
\chi(X,E)=\int_X\operatorname{ch}(E)\operatorname{td}(T_X),
$$

对光滑复代数簇间的 proper 映射，或紧复流形间的全纯映射，设
$a\in K_0(\operatorname{Perf}(X))$。有 Grothendieck--Riemann--Roch：

$$
\operatorname{ch}([Rf_*]a)\operatorname{td}(T_Y)
=
f_\ast(\operatorname{ch}(a)\operatorname{td}(T_X)).
$$

**书内部分。** 第七章、附录 P、U、AE、AK、AP、AQ 证明 Chern/Todd 形式代数、$\mathbb P^n$ 线丛 HRR、一般 GRR 形式后果和 deformation-to-normal-cone 证明模块。

**外部部分。** 代数证明依赖 localized Chern character、excess intersection 等输入。
CS26 定理 14.9 给紧复流形的 Hodge 上同调公式，讲次 XV 经由 Hochschild
同调识别两种推前。各版本的 $K$-群、上同调和推前见第七章输入定理 7.5。

**凝聚意义。** 左侧 Euler characteristic 依赖 AR.3 的有限性；右侧 characteristic class 公式需要和 GAGA、pushforward、trace 相容。

## AR.7 Six functor 接口

**核心定理 AR.7（复几何中的 $f_!,f^!,\otimes,R\mathcal Hom$ 接口）。** 对满足相应 six-functor 输入假设的 morphism $f$，复几何中的 pushforward、proper/compact-support pushforward、pullback、exceptional pullback、tensor 和 internal Hom 组成与 condensed/analytic language 相容的六函子结构。

**书内部分。** 第八章和第二卷附录 F、L 证明接受 $f_!$、projection formula 和 adjunction 后，$f^!$ 与 internal Hom 公式如何推出。

**外部部分。** CS26 定理 12.15 在 Hausdorff 复解析空间的 $C_X$ 范畴中构造
$f_!$ 并证明投影公式、复合及 base change。讲次 XIII 讨论右伴随，命题 13.1
给出 smooth 情形的 $f^!$ 换基，定理 13.6 识别相对典范对象。

**书内使用。** 第八章分别标出这些结果作用的范畴、proper 比较以及限制到相干
对象时所需的保持性。

## AR.8 闭包表

| 定理块 | classical 输入 | Clausen-Scholze/analytic 输入 | 书内形式后果 |
| --- | --- | --- | --- |
| 建模 | 复解析空间、相干层 | condensed/analytic 表示 | 术语对照、范畴接口 |
| Dolbeault | Dolbeault lemma、Hodge--Fredholm 闭值域与有限性 | Fréchet 项的 liquid membership | 参数提升、cohomology 比较、perfect 性 |
| 有限性 | Grauert 或 Hodge theorem | compactness/perfectness 语言 | $R\Gamma$ finite/perfect |
| Serre duality | trace、dualizing complex | $f^!$、closed monoidal 相容 | perfect pairing、Ext-Serre |
| GAGA | Serre/Grothendieck GAGA | analytic/coherent 比较 | derived equivalence、cohomology comparison |
| HRR/GRR | Chern/Todd/GRR | pushforward 与 trace 相容 | Euler characteristic 公式 |
| six functors | Verdier/Grothendieck duality | analytic six-functor package | 投影公式和 internal Hom 后果 |

## AR.9 核心闭包定理

**定理 AR.8（Clausen-Scholze 复几何输入闭包）。** 接受 AR.1-AR.7 中列出的外部输入后，第三卷的复几何主线闭合：Dolbeault、有限性、Serre/Grothendieck duality、GAGA 和 HRR/GRR 均能在 condensed/analytic/liquid 语言中表达，并且它们之间的形式依赖在书内闭合。

**证明.** AR.1 提供对象与范畴。AR.2 给经典全局截面的 liquid Dolbeault 实现。
AR.3 给有限维上同调，并与次数界结合，使 Euler 特征成为有限整数和，使经典实现成为
完美对象。AR.4 给出以 trace 定义的对偶配对。AR.5 比较代数与解析相干几何，AR.6
把 Euler 特征和特征类联系起来。AR.7 给出六函子中的对应构造及适用条件。证毕。

## 练习

1. 解释为什么 AR.3 是 AR.4 和 AR.6 的共同前提。
2. 说明 GAGA 的 properness 假设在 AR.5 中为何不可删。
3. 把 AR.2 写成“classical Hodge/Dolbeault 输入 + liquid membership 输入 + 书内局部提升
   推论”的三段式。
4. 说明 AR.7 中 CS26 定理 12.15 作用的范畴，以及把 $f_!$ 限制到
   $D_{\mathrm{pc}}$ 时还须核对的条件。
