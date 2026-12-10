# 第二卷资料源

第二卷继续使用第一卷资料，并把重点放在 solid、analytic、liquid 和几何应用上。

## 核心来源

1. Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.  
   链接：<https://arxiv.org/abs/2605.03658>  
   用途：solid abelian groups、solid tensor product、analytic rings、condensed/solid 向量空间和相干对偶入口。

2. Dustin Clausen and Peter Scholze, *Condensed Mathematics and Complex Geometry*, arXiv:2605.11731.  
   链接：<https://arxiv.org/abs/2605.11731>  
   用途：复几何和解析几何方向。

3. Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252.  
   链接：<https://arxiv.org/abs/2309.07252>  
   用途：Nöbeling 定理、solid 计算背景和形式化证明线索。

4. Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840.  
   链接：<https://arxiv.org/abs/2407.12840>  
   用途：站点基础和形式化背景；第二卷只在回溯基础时使用。

5. Peter Scholze, *Lectures on Analytic Geometry*（SA26）。2019–20 年波恩课程，
   2026 年可引用版本，内容出自与 Dustin Clausen 的合作。Theorem 6.5（第 35 页）
   给出 $p$-liquid 范畴结构，Theorem 6.6（第 35–36 页）给出导出 Hom 比较，
   Theorem 9.1（第 56 页）是归约后的导出 Hom 拟同构。序言说明 Lecture XIII 的
   analytic spaces 定义是通往后来 analytic stacks 的历史阶段。
   [arXiv:2605.03655v1](https://arxiv.org/abs/2605.03655v1)

6. Juan Esteban Rodríguez Camargo, *Notes on Solid Geometry*（RC26）。
   从 light condensed mathematics 出发组织 solid 解析环和 analytic stacks。
   §5.5–5.6 讨论离散 Huber pair，Theorem 5.6.8 给出该框架下的 rational
   范畴下降。书内固定 $\kappa$ 层级的 Huber pair 输入仍引用 S26。
   [arXiv:2603.03012v1](https://arxiv.org/abs/2603.03012v1)

7. Walter Rudin, *Functional Analysis*, 第 2 版，1991。Theorem 1.41 用于
   Fréchet 空间的闭子空间商，Theorem 2.11 和 Corollary 2.12(a) 用于 Fréchet
   开映射定理。命题 5.10 的 profinite 提升在书内证明。
   [Chapter 2, Completeness](https://cs.mcgill.ca/~akroit/math/analysis/Rudin%20Functional%20Analysis.pdf#page=33)

8. Jacob Lurie, *Higher Algebra*。Corollary 4.2.3.7 与 Theorem 4.5.2.1
   用于派生 solid 模的可展示性和相对张量。Proposition 1.4.4.11 用于全移位
   局部化的生成核证明。Example 2.2.1.7 与 Proposition 2.2.1.9 用于对称幺半下降。
   [Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)

9. Andreas Kriegl and Peter W. Michor, *The Convenient Setting of Global Analysis*, 1997。
   Theorem 53.22 给出 Bartle–Graves 连续截面，用于练习 Z.2。
   [作者公开版](https://www.mat.univie.ac.at/~michor/apbookh-ams.pdf#page=601)

10. Luc Nguyen, *B4.2 Functional Analysis II*, 2018。Example 3.1.5 给出
    $\ell^1$ 的 Schur 性质，用于练习 Z.2。
    [牛津大学课程讲义](https://www.maths.ox.ac.uk/system/files/attachments/B4.2LectureNotes.pdf#page=31)

## 引用纪律

- 对第一卷已有结论，引用第一卷章节。
- Scholze 与 Clausen–Scholze 讲义中所用定理的编号和适用条件见[附录 D](D_precise_input_theorem_register.md)及[四卷外部定理索引](../INPUT_THEOREM_REGISTER.md)。
- 对第二卷自行证明的命题，必须写出所用第一卷定理。
- 任何涉及 liquid 或复几何的陈述，若只是路线图，必须明确写为路线图。

## 章节依赖映射

- 第 1-2 章依赖输入 B.2-B.4：solidification、solid tensor product 和 profinite measure tensor formula；locator 见总台账第 2 节。
- 第 3-4 章依赖输入 C.1：S26 Definition 7.1、Definition 7.4、Proposition 7.5
  与 Warning 7.6；Bousfield localization 的形式部分在本卷附录 C、E、K、O、V 中
  书内证明，rational descent 不归入一般 analytic ring 公理。
- 第 5 章依赖输入 C.2–C.3：S26 Theorem 7.11，SA26 Theorems 6.5–6.6、
  9.1，以及 CS26 Definition 2.13、Theorems 2.14、3.11 和 Lemma 2.16。
  例 5.1 按 CS26 Lecture II 的有限商质量公式计算 Cantor 概率测度。
  Fréchet 正合性由命题 5.10、推论 5.11 证明。命题 5.12 使用 S26
  Corollary 6.1(iii) 和 Proposition 7.7 前的解析环态射定义。
- 第 6 章依赖输入 C.4 与本卷 D.7，对应 S26 Proposition 9.3、Theorem 9.8、
  Propositions 10.1–10.2、Lemma 10.3 和 Proposition 10.5。在 light 口径下可对读
  RC26 Theorem 5.6.8。
- 第 7 章依赖本卷 D.9，对应 S26 Theorems 8.1–8.2、8.13、Observation 8.12
  与 Proposition 9.6。相干对偶的几何识别见 S26 Lecture XI。
- 第 8 章使用 CS26 Theorems 12.15、12.18、13.6、13.10、14.9。紧复流形到点的
  对偶公式用附录 F 的伴随与投影公式，经典相干复形的识别见第三卷相应章节。
- 附录 A-B 主要用于把输入定理的证明路线和公式类型检查显式化，不引入新的外部来源。
- 附录 C 使用 presentable stable category 与 Bousfield localization 的标准形式定理；作为范畴论输入使用。
- 附录 D 不引入新定理，只把第二卷已经使用的输入定理拆成更精确的引用颗粒。
- 附录 E 不引入新的 condensed 数学输入；它证明局部化、张量理想、幺半下降和相对张量积的范畴论引理。所需外部前提仍是附录 C-D 中标出的 presentable localization 与 Scholze 核心输入。
- 附录 F 使用 presentable adjoint functor theorem、Brown representability、闭对称幺半范畴和投影公式的标准形式理论；它不构造 Scholze 的 $f_!$，只证明接受 $f_!$ 后的形式推论。
- 附录 G 使用 Čech nerve、totalization 和范畴值下降的形式理论。
  附录 Y 从 D.7 推出 rational 下降。
- 附录 H 使用紧生成三角范畴、localizing subcategory、紧对象和生成元检验的标准形式理论；具体 solid/analytic 生成元来自 Scholze 输入定理，不在本附录构造。
- 附录 I 使用 analytic ring 的 cone 判别、Bousfield localization、张量理想和 rational descent 的形式边界；它是检查表和失败模式，不证明具体 Scholze analytic ring。
- 附录 J 使用拓扑向量空间凝聚化、Banach 空间非闭像、Fréchet 空间和 Fredholm
  条件。Banach/Fréchet 的 liquid membership 引用 C.2，Fréchet 满射的正合性引用
  推论 5.11。
- 附录 K 使用全移位的 Bousfield 局部化及其生成核，进而处理张量理想和
  bar construction。具体 solid 或解析环的张量相容性来自 Scholze 输入。
- 附录 L 使用闭对称幺半范畴、内部 Hom、dualizable 对象和伴随函子的标准形式理论；几何中的 $f^!$ 比较仍需 properness/perfectness 等输入。
- 附录 M 使用 solid Dirac-to-measure cone、Bousfield localization 和张量理想输入，补 solidification 的生成核和完备化口径。
- 附录 N 使用 analytic ring cone、rational localization、Čech nerve 和 totalization，补 analytic descent 与 rational cover gluing 的证明义务。
- 附录 O 使用可展示稳定范畴、反射局部化、正合局部化、kernel 和 local objects 的一般理论，补 Bousfield localization 的书内形式推论。
- 附录 P 使用 Fréchet 闭子空间商定理和推论 5.11，从闭值域推出液态上同调比较。
  Hodge/Green 算子给出 Dolbeault 情形的显式截面。
- 附录 Q 使用第二卷附录 C、K、M 的 Bousfield localization、张量理想和 solidification 语言，把 solid theory 收束为主定理包；solid 反射存在性、张量理想性和 profinite 测度张量公式仍是 Scholze 输入。
- 附录 R 使用第二卷附录 I、N 的 analytic cone、analyticization、Huber pair 和 rational descent 语言，把 analytic theory 收束为主定理包；analytic ring localization 与 rational Čech descent 仍是 Scholze 输入。
- 附录 S 使用第二卷附录 J、P 的经典空间 liquid membership、局部提升和 Fredholm
  复形语言。$\mathcal M_{<p}$ 及 membership 为 Scholze 与 Clausen–Scholze
  输入，闭值域 Fréchet 复形的上同调比较由命题 P.9 证明。
- 附录 T 不引入新输入；它把附录 Q、R、S 合成为 solid/analytic/liquid 主线闭包定理，并规定第三卷应用这些结构时的类型检查规则。
- 附录 U 不引入新输入；它按出版级标准审查第二卷主线的定义、输入、证明、边界、接口和练习答案状态。
- 附录 V 使用 presentable localization theorem 和 $D(\mathbf{CondAb})$ 的可展示稳定性，把 solidification 反射存在性拆成集合生成局部化、Dirac-to-measure cone 正交和 Scholze 识别定理三部分；前两类形式后果书内证明，识别定理仍为 Scholze 输入。
- 附录 W 使用 localizing subcategory 与张量理想的生成元判别，把 solid kernel 张量理想性归约为 profinite 测度张量计算；生成元判别书内证明，profinite 测度张量公式仍为 Scholze 输入。
- 附录 X 使用附录 V、K 的局部化和幺半下降形式，把 analytic localization 分解为 analytic cone、反射局部化、analyticization 泛性质和 analytic tensor；analytic ring 公理推出张量相容仍为 Scholze 输入。
- 附录 Y 从 S26 Propositions 10.1–10.2 与 Lemma 10.3 取 rational 反射局部化、
  交叠相容性和联合零检测，在书内证明有限交叠粘合与 Čech 索引比较。
- 附录 Z 用第五章的提升命题和 Fréchet 闭子空间商定理比较闭值域复形的上同调，
  再用于 Dolbeault–Hodge 情形。
- 附录 AA 使用本卷和第三卷的输入登记表、主定理包和证明模块，把 Scholze 与 Clausen-Scholze 核心定理整理成主线图谱；它不新增输入，只规定这些定理在本书中的核心地位和依赖边界。
