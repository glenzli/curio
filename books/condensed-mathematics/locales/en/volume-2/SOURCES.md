# Sources for Volume II

Volume II continues to use the sources of Volume I and focuses on solid and analytic structures, liquid objects, and applications to geometry.

## Main Sources

1. Peter Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.
   Covers solid abelian groups, the solid tensor product, analytic rings, condensed and solid vector spaces, and the approach to coherent duality. <https://arxiv.org/abs/2605.03658>

2. Dustin Clausen and Peter Scholze, *Condensed Mathematics and Complex Geometry*, arXiv:2605.11731.
   Applications to complex and analytic geometry. <https://arxiv.org/abs/2605.11731>

3. Dagur Asgeirsson, *Towards solid abelian groups: A formal proof of Nöbeling's theorem*, arXiv:2309.07252.
   Nöbeling's theorem, the background to calculations with solid objects, and the formal proof. <https://arxiv.org/abs/2309.07252>

4. Dagur Asgeirsson, Riccardo Brasca, Nikolas Kuhn, Filippo Alberto Edoardo Nuccio Mortarino Majno di Capriglio, Adam Topaz, *Categorical Foundations of Formalized Condensed Mathematics*, arXiv:2407.12840.
   Foundational results on sites and formalization, used in this volume when reviewing the foundations. <https://arxiv.org/abs/2407.12840>

5. Peter Scholze, *Lectures on Analytic Geometry* (SA26). Citable 2026 version of the 2019–20 Bonn course, based on joint work with Dustin Clausen. Theorem 6.5 (p. 35) gives the structure of the $p$-liquid category. Theorem 6.6 (pp. 35–36) gives the derived Hom comparison, and Theorem 9.1 (p. 56) is the derived Hom quasi-isomorphism to which it reduces. The preface describes the analytic spaces of Lecture XIII as a stage in the development toward analytic stacks.
   [arXiv:2605.03655v1](https://arxiv.org/abs/2605.03655v1)

6. Juan Esteban Rodríguez Camargo, *Notes on Solid Geometry* (RC26).
   Develops solid analytic rings and analytic stacks from light condensed mathematics. Sections 5.5–5.6 discuss discrete Huber pairs, and Theorem 5.6.8 gives rational categorical descent in that setting. The Huber pair inputs at a fixed $\kappa$-level in this book still use S26.
   [arXiv:2603.03012v1](https://arxiv.org/abs/2603.03012v1)

7. Walter Rudin, *Functional Analysis*, second edition, 1991. Theorem 1.41 gives the quotient of a Fréchet space by a closed subspace. Theorem 2.11 and Corollary 2.12(a) give the Fréchet open mapping theorem. Proposition 5.10 proves the profinite lifting statement in this book.
   [Chapter 2, Completeness](https://cs.mcgill.ca/~akroit/math/analysis/Rudin%20Functional%20Analysis.pdf#page=33)

8. Jacob Lurie, *Higher Algebra*. Corollary 4.2.3.7 and Theorem 4.5.2.1 concern presentability of derived solid module categories and relative tensor products. Proposition 1.4.4.11 gives the generating kernel for localization at all shifts. Example 2.2.1.7 and Proposition 2.2.1.9 give symmetric monoidal descent.
   [Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)

9. Andreas Kriegl and Peter W. Michor, *The Convenient Setting of Global Analysis*, 1997.
   Theorem 53.22 gives the Bartle–Graves continuous section used in Exercise Z.2. [Authors' public version](https://www.mat.univie.ac.at/~michor/apbookh-ams.pdf#page=601)

10. Luc Nguyen, *B4.2 Functional Analysis II*, 2018. Example 3.1.5 gives the Schur property of $\ell^1$, used in Exercise Z.2. [Oxford course notes](https://www.maths.ox.ac.uk/system/files/attachments/B4.2LectureNotes.pdf#page=31)

## Citation Conventions

- Cite the corresponding chapter of Volume I for results established there.
- For the theorem numbers and hypotheses of results from the Scholze and Clausen–Scholze lectures, see [Appendix D](D_precise_input_theorem_register.md) and the [register of external theorems for all four volumes](../INPUT_THEOREM_REGISTER.md).
- For a proposition proved in Volume II, identify the results from Volume I that it uses.
- Mark an outline as such when it is the only argument given for a statement about liquid objects or complex geometry.

## Dependencies by Chapter

- Chapters 1–2 use Inputs B.2–B.4 on solidification, the solid tensor product, and the tensor formula for profinite measures. See §2 of the general register for precise locations.
- Chapters 3–4 use Input C.1, namely S26, Definitions 7.1 and 7.4, Proposition 7.5, and Warning 7.6. Appendices C, E, K, O, and V prove the formal parts of Bousfield localization. Rational descent is a separate input from the analytic ring axiom.
- Chapter 5 uses Inputs C.2–C.3, namely S26, Theorem 7.11, SA26, Theorems 6.5–6.6 and 9.1, and CS26, Definition 2.13, Theorems 2.14 and 3.11, and Lemma 2.16. Example 5.1 computes the Cantor probability measure using the finite-quotient mass formula of CS26, Lecture II. Proposition 5.10 and Corollary 5.11 prove Fréchet exactness. Proposition 5.12 uses S26, Corollary 6.1(iii), and the definition of an analytic ring morphism preceding Proposition 7.7.
- Chapter 6 uses Input C.4 and this volume's D.7, corresponding to S26, Proposition 9.3, Theorem 9.8, Propositions 10.1–10.2, Lemma 10.3, and Proposition 10.5. For the light setting, compare
  RC26 Theorem 5.6.8.
- Chapter 7 uses D.9, corresponding to S26, Theorems 8.1–8.2 and 8.13, Observation 8.12, and Proposition 9.6. See S26, Lecture XI, for the geometric identification in coherent duality.
- Chapter 8 uses CS26, Theorems 12.15, 12.18, 13.6, 13.10, and 14.9. The duality formula from a compact complex manifold to the point uses the adjunctions and projection formula of Appendix F. Volume III gives the identification with classical coherent complexes.
- Appendices A and B set out the proof roadmaps of inputs and check the types of formulas.
- Appendix C uses standard results on presentable stable categories and Bousfield localization as categorical inputs.
- Appendix D specifies the existing inputs more precisely.
- Appendix E proves categorical lemmas on localization, tensor ideals, monoidal descent, and relative tensors, using the presentable-localization and Scholze inputs of C and D.
- Appendix F applies the adjoint functor theorem for presentable categories, Brown representability, closed symmetric monoidal categories, and the projection formula. The construction of Scholze's $f_!$ is external, and the appendix proves consequences of $f_!$.
- Appendix G uses the formal theory of Čech nerves, totalization, and category-valued descent. Appendix Y derives rational descent from D.7.
- Appendix H uses the formal theory of compactly generated triangulated categories, localizing subcategories, compact objects, and generator tests. The specific generators for solid and analytic categories are Scholze's inputs.
- Appendix I gives the analytic cofiber test, Bousfield localization, the tensor-ideal hypothesis, and the limits of rational descent in the form of checks and failure modes. The analytic rings of Scholze are external constructions.
- Appendix J uses condensation of topological vector spaces, nonclosed images in Banach spaces, Fréchet spaces, and Fredholm conditions. Input C.2 gives the liquid criterion for Banach and Fréchet spaces. Corollary 5.11 gives exactness for Fréchet surjections.
- Appendix K uses all-shifts Bousfield localization and its generating kernel to treat tensor ideals and the bar construction. Tensor compatibility for specific solid and analytic rings uses Scholze's inputs.
- Appendix L uses the formal theory of closed symmetric monoidal categories, internal Hom, dualizable objects, and adjunctions. Geometric comparisons for $f^!$ require inputs such as properness and perfectness.
- Appendix M describes the generating kernel and completion interpretation of solidification using the solid Dirac-to-measure cofibers, Bousfield localization, and the tensor-ideal input.
- Appendix N gives the proof obligations for analytic descent and gluing over rational covers using analytic cofibers, rational localization, Čech nerves, and totalization.
- Appendix O gives formal consequences of Bousfield localization using presentable stable categories, reflective and exact localization, kernels, and local objects.
- Appendix P derives liquid cohomology comparison from closed range using quotients of Fréchet spaces by closed subspaces and Corollary 5.11. The Hodge and Green operators give explicit sections in the Dolbeault case.
- Appendix Q collects the solid structure results using Bousfield localization, tensor ideals, and solidification from Appendices C, K, and M. Existence of the solid reflection, the tensor-ideal property, and the profinite measure tensor formula are Scholze's inputs.
- Appendix R collects the analytic structure results using analytic cofibers, analyticization, Huber pairs, and rational descent from Appendices I and N. Analytic ring localization and rational Čech descent are Scholze's inputs.
- Appendix S uses results from Appendices J and P on the liquid criterion for classical spaces, local lifting, and Fredholm complexes. The analytic ring $\mathcal M_{<p}$ and the liquid criterion come from Scholze and Clausen–Scholze. Proposition P.9 proves the comparison for Fréchet complexes with closed range.
- Appendix T combines Q, R, and S and gives the type checks for their use in Volume III.
- Appendix V uses the presentable localization theorem and presentable stability of $D(\mathbf{CondAb})$ to separate the solidification reflection into set-generated localization, Dirac-to-measure orthogonality, and Scholze's identification. The first two formal steps are established here. The identification remains an external input.
- Appendix W uses localizing subcategories and the generator test for tensor ideals to reduce the solid kernel property to the calculation of tensor products of profinite measures. The generator test is proved here. The measure tensor formula is Scholze's input.
- Appendix X uses localization and monoidal descent from Appendices V and K to separate analytic localization into the cofiber criterion, reflective localization, the universal property of analyticization, and analytic tensor products. The implication from the analytic ring axiom to tensor compatibility is Scholze's input.
- Appendix Y takes the rational reflections, compatibility over intersections, and joint zero detection from S26, Propositions 10.1–10.2 and Lemma 10.3, and proves gluing over finite intersections and comparison of Čech indexing.
- Appendix Z uses the lifting theorem of Chapter 5 and the Fréchet quotient theorem to compare cohomology for complexes with closed range, then applies this to Dolbeault–Hodge complexes.
- Appendix AA maps the core theorems of Scholze and Clausen–Scholze using the input registers, structure theorems, and proof modules of this volume and Volume III. It identifies their roles in the development and the scope of their dependencies.
