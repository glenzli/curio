# 外部输入定理登记表

作者：Glen Li 和 GPT 6.2 Sol

## 目标

本表列出四卷的外部输入，也保留 Gleason 定理等已有书内证明的经典来源与依赖。
每条记录按下列内容查阅。

1. 精确用途；
2. 本书已经证明的部分；
3. 尚未书内证明的部分；
4. 依赖该输入的章节。

这份登记表用于防止两种错误：把深定理伪装成已证结论，或在后文无标记地使用外部输入。

## A. 拓扑与 Stone-Gleason 输入

### A.1 Boolean prime ideal theorem

**用途。** 构造 Boolean algebra 的 Stone 空间点，即 ultrafilter。

**书内部分。** 附录 N 证明 Stone 空间的拓扑、开闭基、紧 Hausdorff 性和 Boolean algebra 恢复。

**外部部分。** 每个 proper Boolean ideal 包含于 prime ideal。

**来源定位。** Givant–Halmos, *Introduction to Boolean Algebras* (2009), [Ch. 20, Theorem 12](https://link.springer.com/chapter/10.1007/978-0-387-68436-9_20)。同章 Lemma 1 的补元判据把极大理想识别为素理想。

**依赖位置。** 第一卷附录 N；第一卷附录 D、J、O 间接依赖。

### A.2 Sikorski extension theorem

**用途。** 完备 Boolean algebra 对 Boolean algebra 嵌入具有延拓性质。

**书内部分。** 第一卷附录 O 证明该定理推出 Stone 空间范畴中的投射性。

**外部部分。** Sikorski extension theorem 本身。

**来源定位。** Sikorski, *A theorem on extension of homomorphisms*, Ann. Soc. Pol. Math. 21 (1948), pp. 332–335。定理陈述与其证明的两步见 [Luxemburg, Fund. Math. 55 (1964), p. 239](https://bibliotekanauki.pl/articles/1382038.pdf#page=1)。

**依赖位置。** 第一卷附录 O。

### A.3 Gleason 投射性与投射覆盖

**用途。** 极不连通紧 Hausdorff 空间对任意 compact Hausdorff 满射具有提升。

**书内证明。** 附录 O 由紧性和最小闭满射构造提升，并用闭包的开闭逆像证明反向。
附录 J 从正则开集的 Stone 空间构造不可约投射覆盖，并证明其唯一性。

**所用选择原理。** 附录 O 用 Zorn 引理取得极小闭满射。附录 J 的 Stone 构造沿用 A.1
中的超滤子原理。

**来源定位。** [Gleason, *Projective topological spaces*, Theorem 2.5](https://doi.org/10.1215/ijm/1255454110) · [Stacks Project，命题 5.26.6](https://stacks.math.columbia.edu/tag/08YN) · [投射覆盖](https://stacks.math.columbia.edu/tag/090D)

**依赖位置。** 第一卷第六至八章、附录 K、附录 O；第二卷和第三卷通过投射生成元间接依赖。

## B. Nöbeling 与 solid 输入

### B.1 Nöbeling theorem

**用途。** 证明 $C(S,\mathbb Z)$ 对 profinite $S$ 自由，从而控制 $\mathbb Z^\square[S]$ 的乘积型模型。

**书内部分。** 第一卷附录 F 和 P 证明有限、可数情形，并给出超限过滤到自由性的代数引理。

**外部部分。** 任意 profinite $S$ 的 Nöbeling-Asgeirsson 超限过滤构造。

**来源定位。** A23 Section `sec:theorem`，Theorem label `Nobeling`；预备结果在 `sec:preliminaries`，形式化说明在 `sec:formalisation`。S26 Lecture V theorem `thm:specker` 也使用该结构结果。

**依赖位置。** 第一卷第十二章、附录 F、附录 P；第二卷 solid localization；第四卷 solid 计算例子。

### B.2 Solidification existence

**用途。** 构造 $D_\square(\mathbb Z)$ 作为 $D(\mathbf{CondAb})$ 的反射局部子范畴。

**书内部分。** 第二卷附录 C、E、K、O、V 证明反射局部化、局部等价、kernel、幺半下降、集合生成局部化和 $K_S$-正交判别的形式部分。

**外部部分。** Scholze 的 solid kernel 生成、solid 反射存在性和张量理想性。

**来源定位。** S26 [Theorem 5.8(i)–(ii)](https://arxiv.org/html/2605.03658v1)，分别给阿贝尔反射与导出反射。定义见 Definition 5.1，证明跨 Lectures V–VI。

**依赖位置。** 第一卷第十二至十三章；第二卷第一、二章和附录 M、Q、V；第四卷 solid 例子。

### B.3 Solid tensor product

**用途。** 定义

$$
M\otimes_{\mathbb Z}^{L,\square}N
$$

并证明其对称幺半性质。

**书内部分。** 第二卷附录 K、L、O、W 证明张量理想 kernel 推出幺半下降、闭结构比较、张量理想生成元判别和归约到 profinite 测度张量计算。

**外部部分。** solid kernel 对张量封闭；solid tensor 与测度对象相容。

**来源定位。** S26 [Theorem 6.2(ii)](https://arxiv.org/html/2605.03658v1) 给导出固化的对称幺半性。Corollary 6.1(iv) 给出构造中使用的内部 Hom 比较。

**依赖位置。** 第一卷第十三章；第二卷第二章、附录 Q、W；第四卷第四章。

### B.4 Profinite measure tensor formula

**用途。** 计算 profinite 测度对象的 solid 张量积：

$$
\mathbb Z^\square[S]\otimes_{\mathbb Z}^{L,\square}\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

**书内部分。** 第二卷附录 Q、W 证明该公式一旦作为输入，就推出 solid 生成元计算、solid kernel 张量理想性归约、solid 环/模的类型检查和第四卷 solid tensor 例子的使用边界。

**外部部分。** Scholze solid theory 中 profinite 测度对象与 solid tensor 的相容性。

**来源定位。** S26 [Theorem 6.2(ii) 的证明与 Proposition 6.3](https://arxiv.org/html/2605.03658v1) 分别给乘积空间上的自由 solid 测度公式及整数乘积的张量公式。自由基输入见 A23 的 Nöbeling 定理。

**依赖位置。** 第二卷第二章、附录 Q、附录 T、附录 W；第四卷第四章。

## C. Analytic 与 liquid 输入

### C.1 Analytic ring localization

**用途。** 对 analytic ring $(A,\mathcal M)$，构造 $D(A,\mathcal M)$ 和 analyticization。

**书内部分。** 第二卷第三、四章和附录 I、N、X 给出 cone 判别、失败模式、rational descent 证明义务、analyticization 泛性质和 analytic tensor 的形式下降。

**外部部分。** S26 Definition 7.4 的复形级 analytic 公理推出解析模心脏、导出
全嵌入、反射局部化和张量结构。Rational descent 是 C.4 的独立几何输入，不是任意
analytic ring 的形式后果。

**来源定位。** S26 Definition 7.1（theory of measures）、Definition 7.4
（analytic ring）、Proposition 7.5（结构定理）与 Warning 7.6
（underived/derived tensor 边界）。

**依赖位置。** 第一卷第十四章；第二卷第三至六章、附录 R、X；第三卷 analytic/liquid 复几何接口。

### C.2 经典完备空间的 liquid membership

**用途。** 把 Banach、Fréchet 及 Dolbeault 复形各项通过
$\underline E(S)=\operatorname{Cont}(S,E)$ 放入 analytic/liquid 范畴。

**书内部分。** 第二卷第五章及附录 J、P、Z 证明凝聚化、Fréchet 逆极限、
凝聚 epimorphism 的局部提升判据，以及满足该判据时的 cohomology 比较。

**外部部分。** 每个 $p$-Banach 空间及 complete locally $p$-convex 空间的
关联凝聚模是 $p$-liquid；liquid 对象对逆极限封闭。该输入只判断对象 membership，
不声称任意连续满射在凝聚化后仍为 epimorphism。

**来源定位。** CS26 Definition 2.13、Theorem 2.14、Lemma 2.16 及其后的 inverse-limit
推论；完整 liquid 范畴结构见 Theorem 3.11。

**依赖位置。** 第二卷第五章、附录 S、Z；第三卷第三、四、五章；第四卷第六章。

### C.3 $p$-liquid analytic ring

**用途。** 构造 $p$-liquid 实向量空间所在的 analytic 模范畴。

**书内部分。** 第二卷第五章给出定义入口；附录 S、Z 证明接受该输入后，finite-dimensional cohomology、Fredholm 复形和 Dolbeault 类型检查在 liquid 范畴中闭合。

**外部部分。** $(\mathbb R,\mathcal M_{<p})$ 满足 analytic ring 条件，以及 $p$-liquid 测度理论的构造。

**来源定位。** S26 Theorem 7.11，CS26 Definition 2.13 与 Theorem 3.11。
早期判别式和证明见 SA26 Theorems 6.5、9.1。

**依赖位置。** 第二卷第五章、附录 S、附录 T；第三卷 Dolbeault/liquid 接口。

### C.4 Rational Čech descent

**用途。** Huber pair rational localization 的对象和态射 gluing。

**书内部分。** 第二卷附录 G、N、Y 说明 Čech totalization 和映射空间下降，并从
相容的有限反射局部化、联合零检测证明对象粘合。

**外部部分。** Scholze rational localization 满足 analytic descent。

**来源定位。** S26 Proposition 9.3、Theorem 9.8、Propositions 10.1–10.2、
Lemma 10.3、Proposition 10.5。light 口径另见 RC26 Theorem 5.6.8。

**依赖位置。** 第二卷第六章、附录 N、附录 R、附录 T、附录 Y；第三卷复几何 analytic localization 接口。

### C.5 Fréchet 复形的凝聚严格性与 cohomology 比较

**用途。** 将 Fréchet 复形的拓扑 cohomology 与逐项凝聚化所得 liquid 复形的
cohomology 比较。

**书内部分。** 第二卷命题 5.9 通过局部提升判定凝聚正合性。命题 5.10 用开映射定理
和完备性证明 Fréchet 满射可全局提升任意 profinite 参数族，推论 5.11 给出凝聚
短正合性。闭值域使边界与拓扑上同调商都是 Fréchet 空间，附录 P、S、Z 据此比较
凝聚上同调，并用 Fredholm 有限性推得 perfect liquid cohomology。

**外部部分。** 椭圆 Fréchet 复形的 Hodge/Fredholm 定理，包括连续 Green operator、
Hodge projection 和 exact/coexact/harmonic splitting，用于给出调和代表和处理具体
几何复形的闭值域与有限维性。

**来源定位。** Liquid membership 见 C.2，Hodge/Fredholm 见 D.4。严格性和闭像比较
见[第二卷第五章](volume-2/05_liquid_vector_spaces.md)命题 5.9–5.10 与推论 5.11。

**依赖位置。** 第二卷附录 P、S、T、Z；第三卷 Dolbeault、有限性和 Serre duality 章节。

## D. 经典复几何输入

### D.1 Dolbeault lemma

**用途。** Dolbeault complex 解析相干层的 sheaf cohomology。

**书内部分。** 第三卷[附录 R](volume-3/R_dolbeault_local_poincare_details.md)先证明
带紧支撑的 Cauchy–Green 求解公式，再逐变量证明光滑 $\bar\partial$ 复形的局部
正合性。第三章和附录 N 使用单位分解的 Čech 收缩与仿紧 Hausdorff 空间上的
Čech–层上同调比较，得到 Dolbeault 计算。

**进一步比较。** 逐项凝聚化后的上同调比较另用闭值域和参数提升。与独立解析环
模型比较时，还要构造到该模型的自然态射。

**来源定位。** 经典局部引理可参见 Demailly, *Complex Analytic and Differential
Geometry*, [Ch. I §3.E, Lemma (3.29), p. 28](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=28)。

**依赖位置。** 第三卷第三章、附录 N、R。

### D.2 Cartan A/B

**用途。** Stein 空间相干层全局生成和高阶上同调消没。

**书内部分。** 第三卷附录 V、AB、AG、AH 给出 Cartan A/B 的形式后果、Runge-Cousin 路线和 Hörmander 路线模块。

**外部部分。** Oka coherence、Runge approximation、Cousin theorem 或 Hörmander estimate 的完整证明。

**来源定位。** [Cartan, Séminaire 1951–1952, exposé 18, §4](https://www.numdam.org/item/SHC_1951-1952__4__A18_0.pdf#page=8) 陈述 Stein 流形的 A/B。[Freitag, *Complex Spaces, Grauert’s Finiteness Theorem*, Ch. II, Theorems 2.1–2.2, p. 30](https://www.mathi.uni-heidelberg.de/~freitag/skripten/grauert-endlich.pdf#page=33) 陈述 Stein 复空间版本。

**依赖位置。** 第三卷第四章、附录 C、V、AB、AG、AH。

### D.3 Grauert direct image theorem

**用途。** proper holomorphic map 下相干直接像相干；推出紧复空间相干上同调有限维。

**书内部分。** 第三卷附录 AC、AN 证明从 Grauert 到有限性、Banach 复形、半连续性和 base change 的形式模块。

**外部部分。** privileged covering 的存在和 finite generation step。

**来源定位。** [Grauert, Publ. Math. IHÉS 5 (1960), §6, Hauptsatz I, p. 59](https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf#page=58)。以源上的相干层为输入的精确写法见 [Douady, p. 50](https://www.numdam.org/article/AST_1974__16__49_0.pdf#page=3) 或 [Demailly, Ch. IX, Theorem (5.1), p. 429](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=429)。导出有界性还可用 Demailly Ch. IX, Corollary (4.15)(a)。凝聚版本见 [CS26 Theorem 12.18](https://arxiv.org/pdf/2605.11731v1#page=119)。

**依赖位置。** 第三卷第四章、附录 AC、AN。

### D.4 Hodge-Fredholm theorem

**用途。** 椭圆复形的 harmonic representatives、闭值域和有限维 cohomology。

**书内部分。** 第三卷附录 Z、AA 和第二卷附录 P 证明 Hilbert/Fréchet 复形到有限性和 Serre 配对的形式部分。

**外部部分。** parametrix、椭圆估计、Hodge decomposition。

**来源定位。** Demailly [Ch. VI, Theorem (7.1), p. 309](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=309) 给紧 Hermitian 复流形上带系数丛的 Dolbeault–Hodge 分解，[Ch. VI, (2.7)–(2.8), p. 290](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=290) 给椭圆正则性、闭值域及有限维核。

**依赖位置。** 第三卷第四、五章；附录 Z、AA。

### D.5 Serre duality

**用途。** 相干层上同调与 Ext 的完美配对。

**书内部分。** 第三卷附录 J、O、AA、AD 给出链级配对、有限 resolution 推广、Hodge 向量丛情形和 dualizing complex 形式。

**外部部分。** 一般相干层完美性、dualizing complex 存在性和 trace theorem。

**来源定位。** Serre, *Un theoreme de dualite*, Comment. Math. Helv. 29 (1955), 9-26；Hartshorne, *Algebraic Geometry*, Theorem III.7.6；Huybrechts, *Complex Geometry*, Theorem 3.12。CS26 Lecture XIII proposition `prop:serreduality0` and theorem “Serre Duality”；S26 Lecture XI theorem `thm:openduality` for solid coherent duality analogue.

**依赖位置。** 第三卷第五章、附录 J、O、AA、AD。

### D.6 GAGA

**用途。** proper/projective 代数几何与解析几何相干层、上同调和导出范畴比较。

**书内部分。** 第三卷附录 Q、Y、AI、AO 给出 properness 反例、graded module 路线、形式函数路线和 derived comparison 形式层。

**外部部分。** Serre analytic finite generation、Grothendieck existence 和解析形式代数化。

**来源定位。** Serre, *Geometrie algebrique et geometrie analytique*, Ann. Inst. Fourier 6 (1956), 1-42；Hartshorne, Appendix B, Theorems 3.1-3.2。CS26 Lectures VI-VII theorem `thm:GAGAabstract` and Lecture XIII theorem “GAGA” give the condensed/analytic route.

**依赖位置。** 第三卷第六章、附录 Q、Y、AI、AO。

### D.7 Grothendieck-Riemann-Roch

**用途。** Chern character、Todd class 和 proper pushforward 的相容公式。

**书内部分。** 第三卷附录 P、U、AE、AK、AP 证明特征类形式代数、射影空间线丛 HRR、一般 GRR 后果、deformation-to-normal-cone 模块和局部化推前相容。

**外部部分。** localized Chern character、deformation specialization、excess intersection 和 GRR 基本因子定理。

**来源定位。** [Borel–Serre, §7, p. 113](https://www.numdam.org/article/BSMF_1958__86__97_0.pdf#page=18) 为光滑射影版本。[Fulton–Gillet, pp. 288–290](https://www.numdam.org/article/BSMF_1983__111__287_0.pdf#page=3) 给 $G_0$ 到 Chow 群的自然变换，Corollary 2 给光滑概形之间 proper 态射的 GRR。[CS26 Theorem 14.9](https://arxiv.org/pdf/2605.11731v1#page=131) 是紧复流形与 perfect 复形的 Hodge 上同调版本。

**依赖位置。** 第三卷第七章、附录 P、U、AE、AK、AP。

## E. 同伦与谱值输入

### E.1 Pyknotic objects

**用途。** 与 condensed objects 比较，进入凝聚同伦类型和谱值 sheaf。

**书内部分。** 第四卷附录 E、G 给出 sheaf/hypersheaf 口径、谱值 sheaf 稳定性和 heart 层比较。

**外部部分。** Barwick-Haine 的 pyknotic $\infty$-topos 理论。

**依赖位置。** 第四卷附录 E、G。

### E.2 凝聚系数模的解析局部化

**用途。** 在稳定凝聚系数模范畴 $D(A)$ 中使用完备化与解析张量。

**书内部分。** 第二卷附录 O 与第四卷第八章给出稳定局部化、正交判别和生成核的
形式部分。

**外部部分。** 指定解析环的完备模比较和对称幺半左伴随。见 S26 Proposition 7.5，
以及 solid、$p$-liquid 的 Corollary 6.1、Theorem 7.11。

**依赖位置。** 第二卷第 3–4 章，第四卷第八章和附录 G。

### E.3 极不连通基的超完备比较

**用途。** 在固定 universe 内通过极不连通对象重建超完备凝聚 anima。

**书内部分。** 第四卷推论 8.1.4 通过稳定化得到谱值比较。

**外部部分。** 超完备层的基子站点比较见 Aoki Corollary A.7。Haine 等人 §2.1
将其用于紧 Hausdorff、profinite 与极不连通测试站点。

**依赖位置。** 第四卷第八章与附录 G。

### E.4 pro-étale、pyknotic 表示与凝聚同伦类型

**用途。** 追踪 Galois category 如何进入超完备 pro-étale ∞-topos 和凝聚基本群。

**书内部分。** 第四卷第七章证明域上的 profinite 参数如何给出站点对象和覆盖，
第八章施加稳定化。

**外部部分。** Wolf Theorem 3.11 给出连续 pyknotic 表示比较。Haine 等人的
Proposition 3.38、Corollary 7.8、Theorem 8.17 给出凝聚同伦类型、复仿射直线的
非平凡凝聚基本群和 Noohi 完备化比较。

**依赖位置。** 第四卷第七、八章及附录 E、G。
