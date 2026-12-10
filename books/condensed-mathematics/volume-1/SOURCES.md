# 资料源与引用规则

本书不是泛泛综述。每个核心定义、定理和证明路线都应能追溯到正式数学资料。

## 核心来源

1.  Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658v1, 2026。正文简称 S26。
    这是 2019 年 Bonn 课程的修订版，内容为与 Dustin Clausen 的合作工作。主题包括凝聚集合、凝聚阿贝尔群、紧生成性、$\operatorname{Ext}$、solid 与解析环。[arXiv](https://arxiv.org/abs/2605.03658v1)

2.  Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840v2, 2024。
    第 6 节讨论覆盖稠密函子与站点比较，第 7 节将其用于紧 Hausdorff、profinite 和极不连通站点。论文结果已在 Lean 中形式化。[arXiv](https://arxiv.org/abs/2407.12840v2) · [期刊 DOI](https://doi.org/10.1017/jsl.2024.69)

3.  Dustin Clausen and Peter Scholze, *Condensed Mathematics and Complex Geometry*, arXiv:2605.11731, 2026.  
    链接：<https://arxiv.org/abs/2605.11731>  
    用途：后续解析与复几何应用背景；第一卷只用作方向标，不提前引入全部理论。

4.  Bhargav Bhatt and Peter Scholze, *The pro-étale topology for schemes*, arXiv:1309.1198.  
    链接：<https://arxiv.org/abs/1309.1198>  
    用途：pro-étale 思想背景、极不连通对象和后续几何动机；不是第一卷的主要定义来源。

5.  The Stacks Project, chapters on sites and sheaves.  
    链接：<https://stacks.math.columbia.edu/>  
    用途：站点、Grothendieck 拓扑、sheaf 条件的一般参考。正文若使用其具体命题，应补充章节或 tag。

6.  Andrew M. Gleason, *Projective topological spaces*, Illinois Journal of Mathematics, 1958.  
    链接：<https://doi.org/10.1215/ijm/1255454110>  
    用途：极不连通紧 Hausdorff 空间与 compact Hausdorff 范畴中投射对象的关系；Gleason cover 的经典来源。

7.  Peter T. Johnstone, *Stone Spaces*, Cambridge Studies in Advanced Mathematics.  
    链接：<https://doi.org/10.1017/CBO9780511629576>  
    用途：Stone 对偶、profinite/Stone 空间、极不连通空间背景。

8.  Franziska Böhnlein, Benjamin Bruske, Sven-Ake Wegner, *Condensed mathematics through compactological spaces*, arXiv:2512.14612v2。2025 年首发，2026 年 9 月 9 日修订。
    第 2 节 Example 2.6 和 Remark 2.10 讨论同一度量拓扑上的不同 compactology。第 3 节给出与拟分离凝聚集合的等价，第 4 节讨论 ex/reg 完备化。例 3.18 展开了这个例子的凝聚形式。[arXiv](https://arxiv.org/abs/2512.14612v2)

9.  Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252, 2023/2024.  
    链接：<https://arxiv.org/abs/2309.07252>  
    用途：solid abelian groups 背景、Nöbeling 定理和形式化证明；用于后续 solid 章节。

## 章节依赖映射

- 第 1-5 章依赖 S26 Remarks 1.4-1.5、Proposition 1.7、Definition 2.1、
  Proposition 2.9 与 Definition 2.11 的 universe、拓扑空间凝聚化、截断与大凝聚范畴
  口径，以及 ABKMT24 的 coherent topology、regular/extensive topology 和
  ProFin/CHaus/Stonean 比较；出版 locator 见总台账 1.1。第三章命题 3.2A
  给出显式层条件的直接证明：S26 Definition 1.2 写出 profinite 形式，
  ABKMT24 Theorem 7.4(a) 同时涵盖紧 Hausdorff 形式。第二章使用紧 Hausdorff
  空间的连通分支刻画与 profinite 判据。
  [S26 第一讲](https://arxiv.org/html/2605.03658v1) ·
  [ABKMT24 第七节](https://arxiv.org/html/2407.12840v2#S7) ·
  [Stacks 5.12.11](https://stacks.math.columbia.edu/tag/08ZN) ·
  [Stacks 5.22.2](https://stacks.math.columbia.edu/tag/08ZY)
- 第 6–8 章使用命题 A.3 的 Stone–Čech 覆盖构造与附录 O 的 Gleason 提升证明。
  提升用于将覆盖分裂，紧投射生成元在推论 7.9 中由极不连通站点的 sheaf 条件推出。
  S26 Lecture I 开头的问题 (i) 与 Lecture II 分别引出两种实数拓扑及凝聚自由投射对象。
  第八章用单点取值伴随及附录 I 的 Ext 长正合列证明离散源公式，并继续计算非分裂的实数扩张。
- 第 9–11 章从层化张量证明结合律、单位律和模论的两种描述。附录 E 用切片上的
  模态射构造内部 Hom，并用张量与层化的比较证明自由层模平坦。
  [Stacks Lemma 18.26.1](https://stacks.math.columbia.edu/tag/0GMW)
- 附录 G 在极不连通测试值上构造增广 Čech 链收缩，并用第一象限双复形给出
  Ext 的计算条件。[Stacks §12.25](https://stacks.math.columbia.edu/tag/012X)
- 附录 H 证明 plus 层化与正合性。无界替换分别使用 Stacks Theorem 19.12.6
  与有环站点上的 Lemma 21.17.11。派生张量的三角结构可随 Definition 21.17.13 核对。
  [K-injective](https://stacks.math.columbia.edu/tag/079P) ·
  [K-flat](https://stacks.math.columbia.edu/tag/06YS) · [派生张量](https://stacks.math.columbia.edu/tag/06YU)
- 附录 I 使用阿贝尔范畴中的标准同调代数：投射分解比较定理、horseshoe lemma、短正合复形的长正合列和维数平移；这些证明在书内给出。
- 附录 J 用正则开集代数、Stone 空间和紧 Hausdorff 空间的正规性构造不可约投射覆盖。
  覆盖唯一性使用附录 O 的提升定理。[Stacks Project，Lemma 5.26.9](https://stacks.math.columbia.edu/tag/090D)
- 附录 K 使用 Gleason cover 存在性、ED 投射性和 sheaf separated/local lifting 条件，证明 ED 测试对象检测单射、满射、同构和正合性；不新增外部来源。
- 附录 L 使用基础 sheaf 理论、拓扑空间上的连续函数 sheaf、普通张量积和拓扑阿贝尔群的标准边界例子；不新增 condensed 数学输入。
- 附录 M 使用第一卷附录 G-I 的同调代数规则，给出有限离散对象、两项投射分解、$\mathbb Z/n$ 型对象和 Tor 的工作例题；不新增外部来源。
- 附录 N 使用 Boolean 代数、超滤子、Stone 对偶和 profinite 逆极限表示；Boolean prime ideal theorem 作为集合论输入，Stone 空间背景参考 Johnstone。
- 附录 O 用选择引理和紧纤维的有限交性质证明一般紧 Hausdorff 空间的 Gleason 提升。
  Stone 空间上的另一条证明使用 Sikorski 延拓定理。[Stacks Project，Proposition 5.26.6](https://stacks.math.columbia.edu/tag/08YN)
- 附录 P 使用 Asgeirsson 的 Nöbeling 定理形式化证明、有限商连续函数和超限过滤代数引理，补 Nöbeling 定理的证明模块。
- 第 12–13 章使用 S26 Theorem 5.4、Theorem 5.8、Corollary 6.1(iii)、
  Theorem 6.2 和 Proposition 6.3，分别定位 Nöbeling 定理、派生固化、
  实数的固化、固体张量的幺半性与乘积公式。[Scholze 讲义](https://arxiv.org/html/2605.03658v1)
- 第 14-15 章依赖输入 C.1 和 C.4，以及第二卷 D.4、D.7 的 analytic localization 和 rational descent。
  $A^\square=(A,A)^\square$ 与相对解析环的分别见 S26 Remark 7.9、Theorems 8.1–8.2 和
  Proposition 9.6。定理 15.3 采用 Theorem 8.2 的有限型 $\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z$ 版本，
  仿射直线的边界项见 Observation 8.11。

## 引用纪律

- 正文不大量转述来源原文；只重写数学内容。
- 若某个定理来自来源但本书暂不证明，必须标注“来源”和“后续依赖程度”。
- 四卷所用外部定理的精确陈述和文献出处见[外部定理与出处](../INPUT_THEOREM_REGISTER.md)。
- 若本书给出自己的证明，需要检查证明是否只使用本书已建立的引理。
- 若不同来源采用不同站点口径，例如 compact Hausdorff、profinite、extremally disconnected 或 $\kappa$-small 版本，必须在正文说明口径差异。
