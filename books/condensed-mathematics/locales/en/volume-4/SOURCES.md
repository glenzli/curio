# Volume IV Sources

## Main references

1. Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.\
   <https://arxiv.org/abs/2605.03658>

2. Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840.\
   <https://arxiv.org/abs/2407.12840>

3. Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252.\
   <https://arxiv.org/abs/2309.07252>

4. Bhargav Bhatt and Peter Scholze, *The pro-etale topology for schemes*, arXiv:1309.1198.\
   <https://arxiv.org/abs/1309.1198>

5. Clark Barwick and Peter Haine, *Pyknotic objects, I. Basic notions*.
   <https://arxiv.org/abs/1904.09966>. Background on pyknotic objects and condensed homotopy.

6. Sebastian Wolf, *The Pro-Étale Topos as a Category of Pyknotic Presheaves*.
   <https://arxiv.org/abs/2012.10502>. Equivalence between the hypercomplete pro-étale $\infty$-topos of a coherent scheme and the category of pyknotic continuous representations of $\operatorname{Gal}(X)$.

7. Jacob Lurie, *Higher Algebra*.
   <https://www.math.ias.edu/~lurie/papers/HA.pdf>. Stable $\infty$-categories, $t$-structures, derived categories, mapping spectra, and stabilization.

8. Jacob Lurie, *Higher Topos Theory*.
   <https://www.math.ias.edu/~lurie/papers/highertopoi.pdf>. Hypersheaves, hypercompletion, geometric morphisms, and higher descent.

9. Ko Aoki, *Tensor triangular geometry of filtered objects and sheaves*, *Math. Z.* 303 (2023), 62。
   Corollary A.7 supplies the hypercomplete comparison in Chapter 8. [Paper](https://arxiv.org/abs/2001.00319)

10. Peter J. Haine, Tim Holzschuh, Marcin Lara, Catrin Mair, Louis Martini, and Sebastian Wolf,
    *The condensed homotopy type of a scheme*, with an appendix by Bogdan Zavyalov. Section 2.1 gives the hypercomplete description on the extremally disconnected basis. Proposition 3.38, Corollary 7.8, and Theorem 8.17 provide the condensed homotopy type and fundamental group comparisons used in Appendix E. [Preprint](https://arxiv.org/abs/2510.07443)

11. Dustin Clausen and Peter Scholze, *Condensed Mathematics and Complex Geometry*, 2026.
    For liquid spaces, see Theorem 2.14, Lemma 2.16, and Theorem 3.11. For the complex analytic six operations, see Theorem 12.15. Numbering is from the v1 PDF. [Lecture notes](https://arxiv.org/abs/2605.11731v1)

12. Peter Scholze, *Six-Functor Formalisms*, updated October 2025.
    Lecture IX discusses the six operations for solid modules. [Lecture notes](https://arxiv.org/abs/2510.26269)

13. Juan Esteban Rodríguez Camargo, *Notes on Solid Geometry*, March 2026.
    Section 2 describes the light test site. Theorem 5.6.8 gives rational cover descent for discrete Huber pairs. Section 6.3 constructs the operations on affinoid analytic stacks and specifies how far they extend. [Lecture notes](https://arxiv.org/abs/2603.03012v1)

14. Yuan Gao, *Solid categorical completion and Serre duality*, November 2026.
    Theorems 1.1–1.3 describe perfect complexes on formal neighborhoods, Serre duality on the solid puncture, and a partial comparison with the geometric puncture over $\mathbb F_p$, respectively. [Preprint](https://arxiv.org/abs/2611.39426v1)

15. Hans-Joachim Baues and Martin Frankland, *The DG-category of secondary cohomology
    operations*, Section 1. The introduction represents stable mod-$2$ cohomology operations as maps of Eilenberg–Mac Lane spectra. [Paper](https://arxiv.org/abs/1811.08077v3)

16. The Stacks Project, Lemma 61.7.6. Ind-étale ring maps given by filtered colimits are weakly étale.
    Used in Proposition 7.5.1. [Tag 097N](https://stacks.math.columbia.edu/tag/097N)

17. Yutaro Mikami，*Fppf-descent for condensed animated rings*，*Nagoya Math. J.*
    261 (2026), e52. Theorems 1.5–1.6 give faithfully flat descent for two classes of solid modules. [Journal article](https://doi.org/10.1017/nmj.2026.10124)

18. Yutaro Mikami，*Finiteness and duality of cohomology of $(\varphi,\Gamma)$-modules
    and the 6-functor formalism of locally analytic representations*, manuscript accepted December 4, 2026. Sections 2.2 and 3.3 apply the six operations for locally analytic representations to families of $(\varphi,\Gamma)$-modules. [Accepted manuscript](https://arxiv.org/abs/2504.01780v3)

## Formalization references

- Chapter 1 refers to Mathlib's public API documentation. The comparison of sites and the equalizer formulation appear in
  [Condensed.Equivalence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Equivalence.html) and [Condensed.Explicit](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Explicit.html).
- For the usage of sites, universes, and the solid predicate, see
  [Condensed.Basic](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Basic.html),
  [Condensed.Light.Basic](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Light/Basic.html), and [Condensed.Solid](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Condensed/Solid.html).
- The Lean 4 statement of Nöbeling's theorem is
  [LocallyConstant.freeOfProfinite](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Category/Profinite/Nobeling/Induction.html#LocallyConstant.freeOfProfinite). See [ITP 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2024.6) for the paper.

## Sources by chapter and appendix

- Chapter 1 uses the coherent topology and condensed set equivalence in ABKMT24 and the fixed-universe comparison of sites of Volume I.
- Chapters 2–4 use the sites and homological algebra of Volumes I and II and the solid structures of Inputs B.1–B.4. The solid calculations use the hypotheses of the Scholze and A23 inputs.
- Chapters 5–6 use the analytic and liquid material of Volume II, C.1–C.5. For liquid membership of Banach and Fréchet spaces,
  see CS26, Theorem 2.14, Lemma 2.16, and Theorem 3.11. Condensed strictness uses the local lifting criterion and the parameter-lifting proof for Fréchet surjections in Chapter 5 of Volume II.
- Chapter 7 uses Bhatt–Scholze, Definition 4.1.1, Theorem 2.3.4, Lemma 4.1.7,
  Example 4.1.10, and Lemma 4.2.7. Example 7.5.2 uses fpqc descent of representable sheaves, [Stacks Project, Lemma 35.13.7](https://stacks.math.columbia.edu/tag/023Q). Wolf's Theorem 3.11 compares hypercomplete pro-étale objects with pyknotic continuous representations.
- Chapter 8 uses Aoki, Corollary A.7, for hypercomplete comparison, and *Higher Algebra* for stable categories,
  module spectra, and $t$-structures. Exact monoidal analytic localization is S26, Proposition 7.5. Example 8.3.1 uses a stable Steenrod operation. The complex analytic and light solid six operations come from CS26 and Rodríguez Camargo, respectively.
- Appendix A uses the foundational formalization papers, the site comparison of Volume I, and general homological algebra.
- Appendix B uses the proofs in Chapters 2 and 3 and the examples in Chapters 4–7.
- Appendix C uses the solid, analytic, and liquid references of Volume II.
- Appendix D uses the Bhatt–Scholze pro-étale paper and the site conventions of Volume I.
- Appendix E uses the definition of pyknotic objects, sheaf theory from Volume I, and the formalization language of Volume IV.
- Appendix F uses the sites, sheafification, projectivity of extremally disconnected spaces, and Ext and Tor arguments of Volume I, as well as the coherent topology convention in the foundational formalization papers.
- Appendix G uses spectrum-valued sheaves, pyknotic objects, sheaf theory from Volume I, and Bousfield localization from Volume II.
