# Sources and Citation Conventions

Each central definition, theorem, and proof approach in this volume is traceable to a mathematical source.

## Core sources

1.  Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658v1, 2026. Abbreviated S26.
    This is a revision of the 2019 Bonn course, presenting joint work with Dustin Clausen. Topics include condensed sets, condensed abelian groups, compact generation, $\operatorname{Ext}$, solidity, and analytic rings. [arXiv](https://arxiv.org/abs/2605.03658v1)

2.  Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840v2, 2024.
    Section 6 discusses cover-dense functors and site comparison. Section 7 applies them to the compact Hausdorff, profinite, and extremally disconnected sites. The results are formalized in Lean. [arXiv](https://arxiv.org/abs/2407.12840v2) · [Journal DOI](https://doi.org/10.1017/jsl.2024.69)

3.  Dustin Clausen and Peter Scholze, *Condensed Mathematics and Complex Geometry*, arXiv:2605.11731, 2026.\
    This is background for the applications to analysis and complex geometry in the later volumes. Volume I cites it for direction and introduces the theory when it is needed. <https://arxiv.org/abs/2605.11731>

4.  Bhargav Bhatt and Peter Scholze, *The pro-étale topology for schemes*, arXiv:1309.1198.\
    This provides background on the pro-étale idea and extremally disconnected objects and motivates the later geometry. The main definitions of Volume I use the sources specified in the chapter references. <https://arxiv.org/abs/1309.1198>

5.  The Stacks Project, chapters on sites and sheaves.\
    This is a general reference for sites, Grothendieck topologies, and sheaf conditions. When a specific result is used, cite the section or tag. <https://stacks.math.columbia.edu/>

6.  Andrew M. Gleason, *Projective topological spaces*, Illinois Journal of Mathematics, 1958.\
    The classical reference for extremally disconnected compact Hausdorff spaces, projective objects in the compact Hausdorff category, and Gleason covers. <https://doi.org/10.1215/ijm/1255454110>

7.  Peter T. Johnstone, *Stone Spaces*, Cambridge Studies in Advanced Mathematics.\
    Background on Stone duality, profinite and Stone spaces, and extremally disconnected spaces. <https://doi.org/10.1017/CBO9780511629576>

8.  Franziska Böhnlein, Benjamin Bruske, Sven-Ake Wegner, *Condensed mathematics through compactological spaces*, arXiv:2512.14612v2. First posted in 2025 and revised on September 9, 2026.
    Example 2.6 and Remark 2.10 discuss distinct compactologies on the same metrizable topology. Section 3 establishes the equivalence with quasi-separated condensed sets, and Section 4 treats the ex/reg completion. Example 3.18 spells out the condensed form of their example. [arXiv](https://arxiv.org/abs/2512.14612v2)

9.  Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252, 2023/2024.\
    Background on solid abelian groups and Nöbeling's theorem, including a formalization of the proof. Used in the later chapters on solidity. <https://arxiv.org/abs/2309.07252>

## Sources by chapter

- Chapters 1–5 use S26 Remarks 1.4–1.5, Proposition 1.7, Definition 2.1,
  Proposition 2.9, and Definition 2.11 for universes, condensation of topological spaces, cardinal bounds, and the large condensed categories. They also use coherent and regular/extensive topologies and the ProFin/CHaus/Stonean comparison of ABKMT24. See Section 1.1 of the external theorem register for source locators. Proposition 3.2A of Chapter 3 proves the explicit sheaf condition directly. S26 Definition 1.2 writes the profinite form, and ABKMT24 Theorem 7.4(a) also covers the compact Hausdorff version. Chapter 2 uses the characterization of connected components in compact Hausdorff spaces and the profinite test. [S26 Lecture I](https://arxiv.org/html/2605.03658v1) · [ABKMT24 Section 7](https://arxiv.org/html/2407.12840v2#S7) · [Stacks 5.12.11](https://stacks.math.columbia.edu/tag/08ZN) · [Stacks 5.22.2](https://stacks.math.columbia.edu/tag/08ZY)
- Chapters 6–8 use the construction of Stone–Čech covers in Proposition A.3 and the proof of Gleason lifting in Appendix O.
  Lifting splits the covers. Corollary 7.9 deduces compact projective generation from the sheaf condition on extremally disconnected objects. Problem (i) at the start of S26 Lecture I and the material of Lecture II motivate the two topologies on the real numbers and the free condensed projectives, respectively. Chapter 8 applies the evaluation adjunction and the long exact Ext sequence of Appendix I to discrete sources, then computes the nonsplit real extension.
- Chapters 9–11 use the sheafified tensor to prove associativity, the unit law, and the two descriptions of modules. Appendix E uses
  module morphisms on slices to construct internal Hom, and compares tensoring and sheafification to prove flatness for free sheaves of modules. [Stacks Lemma 18.26.1](https://stacks.math.columbia.edu/tag/0GMW)
- Appendix G constructs a contraction of the augmented Čech chain complex on extremally disconnected test objects and uses a first-quadrant double complex to give
  a criterion for calculating Ext. [Stacks §12.25](https://stacks.math.columbia.edu/tag/012X)
- Appendix H proves plus sheafification and its exactness. For unbounded replacements, it uses Stacks Theorem 19.12.6
  and Lemma 21.17.11 for a ringed site. Definition 21.17.13 records the triangulated structure for derived tensor. [K-injective](https://stacks.math.columbia.edu/tag/079P) · [K-flat](https://stacks.math.columbia.edu/tag/06YS) · [Derived tensor](https://stacks.math.columbia.edu/tag/06YU)
- Appendix I proves the standard abelian-category homological algebra used here: comparison of projective resolutions, the horseshoe lemma, the long exact sequence of a short exact sequence of complexes, and dimension shifting.
- Appendix J constructs the irreducible projective cover from the regular open algebra, its Stone space, and normality of compact Hausdorff spaces.
  Uniqueness of the cover uses the lifting theorem in Appendix O. [Stacks Project, Lemma 5.26.9](https://stacks.math.columbia.edu/tag/090D)
- Appendix K uses existence of Gleason covers, projectivity of extremally disconnected spaces, and separatedness and local lifting of sheaves to detect monomorphisms, epimorphisms, isomorphisms, and exactness on extremally disconnected test objects. All these inputs already occur in the main chapters and the preceding appendices.
- Appendix L gives standard boundary examples from basic sheaf theory, sheaves of continuous functions, ordinary tensor products, and topological abelian groups. It uses the condensed facts already established in the volume.
- Appendix M applies the homological tools of Appendices G–I to finite discrete objects, two-term projective resolutions, objects of the form $\mathbb Z/n$, and worked Tor examples. Its inputs come from those appendices.
- Appendix N uses Boolean algebras, ultrafilters, Stone duality, and inverse limit representations of profinite spaces. The Boolean prime ideal theorem is a set-theoretic input. Johnstone is a reference for the Stone-space background.
- Appendix O uses a selection lemma and the finite intersection property in compact fibers to prove Gleason lifting for general compact Hausdorff spaces.
  The alternative Stone-space proof uses the Sikorski extension theorem. [Stacks Project, Proposition 5.26.6](https://stacks.math.columbia.edu/tag/08YN)
- Appendix P uses Asgeirsson's formalization of Nöbeling's theorem, continuous functions on finite quotients, and lemmas on transfinite filtrations to give components of the proof.
- Chapters 12–13 use S26 Theorem 5.4, Theorem 5.8, Corollary 6.1(iii),
  Theorem 6.2, and Proposition 6.3 for Nöbeling's theorem, derived solidification, solidification of the reals, monoidality of the solid tensor, and its product formula, respectively. [Scholze's lectures](https://arxiv.org/html/2605.03658v1)
- Chapters 14–15 use Inputs C.1 and C.4 and Volume II D.4 and D.7 for analytic localization and rational descent.
  For the distinction between $A^\square=(A,A)^\square$ and the relative analytic ring, see S26 Remark 7.9, Theorems 8.1–8.2, and Proposition 9.6. Theorem 15.3 uses the finite-type $\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z$ case of Theorem 8.2. Observation 8.11 gives the boundary term for the affine line.

## Citation conventions

- State the mathematics in the book's own words and quote source wording sparingly.
- For a theorem used from a source whose proof is deferred, identify the source and what the later argument uses from it.
- Find precise statements and literature references for external inputs used across the four volumes in [External Theorems and References](../INPUT_THEOREM_REGISTER.md).
- For each proof supplied in the book, check that it uses only lemmas already established here.
- When sources use different sites, such as the compact Hausdorff, profinite, extremally disconnected, or $\kappa$-small sites, state the convention and the difference at the point of use.
