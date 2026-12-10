# 第四卷资料源

## 核心来源

1. Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.  
   链接：<https://arxiv.org/abs/2605.03658>

2. Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840.  
   链接：<https://arxiv.org/abs/2407.12840>

3. Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252.  
   链接：<https://arxiv.org/abs/2309.07252>

4. Bhargav Bhatt and Peter Scholze, *The pro-etale topology for schemes*, arXiv:1309.1198.  
   链接：<https://arxiv.org/abs/1309.1198>

5. Clark Barwick and Peter Haine, *Pyknotic objects, I. Basic notions*.
   链接：<https://arxiv.org/abs/1904.09966>
   用途：pyknotic 对象和凝聚同伦方向的背景。

6. Sebastian Wolf, *The Pro-Étale Topos as a Category of Pyknotic Presheaves*.
   链接：<https://arxiv.org/abs/2012.10502>
   用途：coherent scheme 的 hypercomplete pro-étale $\infty$-topos 与
   $\operatorname{Gal}(X)$ 的 pyknotic 连续表示范畴之等价。

7. Jacob Lurie, *Higher Algebra*.
   链接：<https://www.math.ias.edu/~lurie/papers/HA.pdf>
   用途：稳定 $\infty$-范畴、$t$-结构、导出范畴、mapping spectra 与稳定化。

8. Jacob Lurie, *Higher Topos Theory*.
   链接：<https://www.math.ias.edu/~lurie/papers/highertopoi.pdf>
   用途：hypersheaf、hypercompletion、几何态射与高阶下降。

9. Ko Aoki, *Tensor triangular geometry of filtered objects and sheaves*, *Math. Z.* 303 (2023), 62。
   Corollary A.7 是第八章超完备站点比较的输入。
   [论文](https://arxiv.org/abs/2001.00319)

10. Peter J. Haine、Tim Holzschuh、Marcin Lara、Catrin Mair、Louis Martini 与 Sebastian Wolf，
    *The condensed homotopy type of a scheme*，附录作者 Bogdan Zavyalov。
    §2.1 给出极不连通基的超完备表示，Proposition 3.38、Corollary 7.8 与 Theorem 8.17
    用于附录 E 的凝聚同伦类型与基本群比较。
    [预印本](https://arxiv.org/abs/2510.07443)

11. Dustin Clausen 与 Peter Scholze，*Condensed Mathematics and Complex Geometry*，2026。
    液态空间用 Theorem 2.14、Lemma 2.16 与 Theorem 3.11，复解析六函子用 Theorem 12.15。
    编号据 v1 PDF。
    [讲义](https://arxiv.org/abs/2605.11731v1)

12. Peter Scholze，*Six-Functor Formalisms*，2025 年 10 月更新。
    Lecture IX 讨论 solid 模的六函子结构。
    [讲义](https://arxiv.org/abs/2510.26269)

13. Juan Esteban Rodríguez Camargo，*Notes on Solid Geometry*，2026 年 3 月。
    §2 给出 light 测试站点，Theorem 5.6.8 是离散 Huber pair 的有理覆盖下降，
    §6.3 给出 affinoid analytic stacks 上的构造和延拓范围。
    [讲义](https://arxiv.org/abs/2603.03012v1)

14. Yuan Gao，*Solid categorical completion and Serre duality*，2026 年 11 月。
    Theorems 1.1–1.3 分别用于定位形式邻域的 perfect 复形、solid puncture 的 Serre 对偶与
    过 $\mathbb F_p$ 的部分几何 puncture 比较。
    [预印本](https://arxiv.org/abs/2611.39426v1)

15. Hans-Joachim Baues 与 Martin Frankland，*The DG-category of secondary cohomology
    operations*，§1。引言将稳定模 $2$ 上同调运算表示为 Eilenberg–Mac Lane 谱的映射。
    [论文](https://arxiv.org/abs/1811.08077v3)

16. The Stacks Project，Lemma 61.7.6。滤过余极限表示的 ind-étale 环映射是 weakly étale，
    用于命题 7.5.1。
    [Tag 097N](https://stacks.math.columbia.edu/tag/097N)

17. Yutaro Mikami，*Fppf-descent for condensed animated rings*，*Nagoya Math. J.*
    261 (2026), e52。Theorems 1.5–1.6 给出两类 solid 模的忠实平坦下降。
    [期刊版](https://doi.org/10.1017/nmj.2026.10124)

18. Yutaro Mikami，*Finiteness and duality of cohomology of $(\varphi,\Gamma)$-modules
    and the 6-functor formalism of locally analytic representations*，2026 年 12 月
    4 日接收稿。§2.2、§3.3 把局部解析表示中的六函子用于 $(\varphi,\Gamma)$-模族。
    [接收稿](https://arxiv.org/abs/2504.01780v3)

## 形式化资料

- 第 1 章引用 Mathlib 的公开 API 文档。站点比较和等化子表述可查
  [Condensed.Equivalence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Equivalence.html)
  和 [Condensed.Explicit](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Explicit.html)。
- 站点、universe 与 solid 谓词的当前用法见
  [Condensed.Basic](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Basic.html)、
  [Condensed.Light.Basic](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Light/Basic.html)
  和 [Condensed.Solid](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Solid.html)。
- Nöbeling 定理的 Lean 4 声明可查
  [LocallyConstant.freeOfProfinite](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Category/Profinite/Nobeling/Induction.html#LocallyConstant.freeOfProfinite)，
  论文见 [ITP 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2024.6)。

## 章节依赖映射

- 第 1 章依赖 ABKMT24 的 coherent topology 与 condensed set equivalence locator，并引用第一卷固定 universe 下的站点比较口径。
- 第 2-4 章依赖第一、二卷中的站点、同调和输入 B.1-B.4 的 solid 结构；solid 计算只在 Scholze/A23 输入允许范围内使用。
- 第 5–6 章使用第二卷 C.1–C.5 的 analytic/liquid 内容。Banach/Fréchet 的 liquid
  归属用 CS26 Theorem 2.14、Lemma 2.16 与 Theorem 3.11。凝聚严格性使用第二卷
  第五章的局部提升判据和 Fréchet 满射的参数提升证明。
- 第 7 章使用 Bhatt–Scholze Definition 4.1.1、Theorem 2.3.4、Lemma 4.1.7、
  Example 4.1.10 与 Lemma 4.2.7。例 7.5.2 使用可表层的 fpqc 下降，
  见 [Stacks Lemma 35.13.7](https://stacks.math.columbia.edu/tag/023Q)。
  Wolf Theorem 3.11 给出超完备 pro-étale 与 pyknotic 连续表示的比较。
- 第 8 章使用 Aoki Corollary A.7 的超完备比较与 *Higher Algebra* 的稳定范畴、
  模谱和 $t$-结构。正合幺半解析局部化见 S26 Proposition 7.5。例 8.3.1 使用稳定
  Steenrod 运算；复解析与 light solid 六函子分别定位到 CS26 和 Rodríguez Camargo。
- 附录 A 依赖形式化基础论文、第一卷站点比较和一般同调代数。
- 附录 B 依赖第二、三章的证明与第四至七章的例子。
- 附录 C 依赖第二卷 solid/analytic/liquid 资料。
- 附录 D 依赖 Bhatt-Scholze pro-etale 论文和第一卷站点语言。
- 附录 E 依赖 pyknotic objects 的基本定义、第一卷 sheaf 理论和第四卷形式化语言。
- 附录 F 依赖第一卷站点、sheafification、ED 投射和 Ext/Tor 证明链，以及形式化基础论文中的 coherent topology 口径。
- 附录 G 依赖谱值 sheaf、pyknotic objects、第一卷 sheaf 理论和第二卷 Bousfield localization 语言。
