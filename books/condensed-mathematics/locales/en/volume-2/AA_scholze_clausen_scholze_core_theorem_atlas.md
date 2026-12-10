# Appendix AA. A Guide to the Core Theorems of Scholze and Clausen–Scholze

## AA.0 Purpose

This appendix maps the main theorems of Scholze and Clausen–Scholze used in the book. It identifies four things.

1. The theorems at the core of condensed mathematics.
2. The parts proved in this book.
3. The external inputs.
4. Starting points for a more self-contained treatment.

Solid and analytic structures, liquid objects, and models of complex geometry are central to the use of condensed mathematics in modern geometry and analysis.

## AA.1 Criteria for a Core Theorem

A theorem is core to this book if it meets at least one of these criteria.

1. It defines or constructs a category central to later chapters.
2. It provides a tensor product, Hom, pushforward, or realization in the correct category.
3. It brings classical geometric objects into a condensed, analytic, or liquid setting.
4. It recurs in subsequent main theorems beyond a single example.

The core results identified by these criteria are as follows.

- Foundations of condensed mathematics and extremally disconnected and profinite tests.
- Solidification, solid tensor products, and profinite measure objects.
- Analytic rings, analyticization, rational localization of Huber pairs, and rational descent.
- The $p$-liquid analytic ring, the liquid criterion for classical complete spaces, and strict exactness.
- The functor $f_!$, the projection formula, and the formal properties of $f^!$.
- Clausen–Scholze's condensed and analytic models for complex geometry.
- Condensed or analytic versions of coherent finiteness, Serre duality, GAGA, and HRR/GRR.

## AA.2 Foundations of Condensed Mathematics

**Core Theorem AA.1 (Test sites and comparison of sheaves).** The compact Hausdorff site, the profinite test subsite, and extremally disconnected tests give equivalent ways to detect condensed objects. Fix a universe and take a small skeleton of test objects. Condensed sets and condensed abelian groups are governed by the sheaf condition on those tests.

**Proof in the book.** Volume I gives basic closure properties of compact Hausdorff spaces, the equalizer form of the sheaf condition, formal comparison of profinite sites, Stone duality, Gleason lifting, and detection on extremally disconnected covers.

**External inputs.** The ultrafilter principle and specified results on universes and presentability.

**Use.** Volume I, Chapters 5–8 and Appendices B, D, J, K, N, and O.

**Core Theorem AA.2 (Homological algebra of condensed abelian groups).** The category $\mathbf{CondAb}$ is a Grothendieck-type abelian category with projective generators, Ext, Tor, derived tensor products, and exactness control for sheafification.

**Proof in the book.** Volume I gives the universal property of free condensed abelian groups, projectivity for extremally disconnected test objects, basic homological algebra for Ext and Tor, and worked examples.

**External inputs.** Full presentability and general derived category tools such as K-flat and K-injective resolutions.

**Use.** Volume I, Chapters 7–11 and Appendices C, E, G, H, I, and M.

## AA.3 Solid Structure

**Core Theorem AA.3 (Nöbeling and profinite integer-valued functions).** For profinite $S$, the group of continuous integer-valued functions

$$
C(S,\mathbb Z)
$$

is free abelian.

**Proof in the book.** Volume I, Appendices F and P, prove the finite, countable, and filtered algebra parts and show how freeness enters the calculation of solid measure objects.

**External input.** The Nöbeling–Asgeirsson transfinite filtration for arbitrary profinite spaces.

**Use.** The product model for $\mathbb Z^\square[S]$ and the tensor formula for profinite measures.

**Core Theorem AA.4 (Solidification as reflective localization).** For the Dirac-to-measure cofibers

$$
K_S=\operatorname{cofib}(\mathbb Z[\underline S]\to\mathbb Z^\square[S])
$$

the $K_S$-local objects form a reflective stable subcategory of $D(\mathbf{CondAb})$, denoted by

$$
D_\square(\mathbb Z).
$$

**Proof in the book.** Volume II, Appendix V, gives the set-generated localization argument, the local-object test, the localizing property of the kernel, and the $K_S$-orthogonality criterion.

**External input.** Identification of this local category with Scholze's solid theory, including the properties used to calculate measure objects.

**Core Theorem AA.5 (The solid kernel is a tensor ideal).** The solidification kernel is stable under ordinary derived tensor products. Hence

$$
M\otimes^{L,\square}N
=
L^\square(M\otimes^LN)
$$

defines the closed symmetric monoidal structure of $D_\square(\mathbb Z)$.

**Proof in the book.** Volume II, Appendices K, L, and W, prove that the tensor-ideal property $\Rightarrow$ monoidal descent and reduce the property to generators.

**External input.** Scholze's proof of the tensor calculation for profinite measures and $\ker L^\square=\mathcal N_\square$.

**Core Theorem AA.6 (Tensor product of profinite measure objects).** For profinite $S,T$,

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

**Proof in the book.** Volume II, Appendix W, shows how the formula implies the calculation on generators needed for the tensor-ideal property of the solid kernel.

**External input.** The formula itself is part of Scholze's solid theory.

## AA.4 Analytic Structure

**Core Theorem AA.7 (Analytic ring localization).** If $(A,\mathcal M)$ satisfies the complex-level analytic axiom of S26, Definition 7.4, the local objects defined by

$$
K_S^{\mathcal M}=\operatorname{cofib}(A[\underline S]\to\mathcal M[S])
$$

form the reflective stable subcategory

$$
D(A,\mathcal M)\subset D(A),
$$

and localization is compatible with the tensor product.

**Proof in the book.** Volume II, Appendices I and X, give the analytic cofiber test, the description of local objects, the universal property of analyticization, and the conditional proof of tensor descent.

**External input.** S26, Proposition 7.5, deduces the heart of analytic modules, their derived fully faithful embedding, localization, and the monoidal structure from the axiom. As S26, Warning 7.6, emphasizes, identifying the total left derived tensor product from the heart with the derived analytic tensor product in general needs an additional concentration condition in degree zero.

**Core Theorem AA.8 (Huber pairs and rational localization).** A discrete Huber pair $(A,A^+)$ gives an analytic ring. Rational localization is compatible with the category of analytic modules and satisfies Čech descent on a finite rational cover.

**Proof in the book.** Appendix Y rewrites the Čech totalization as the limit over finite intersections and proves descent using compatibility of the reflections on intersections and joint detection of zero objects. Chapter 6 gives coordinate rings and measure examples for discrete charts.

**External inputs.** The construction of measures for Huber pairs, and compatibility on rational intersections and joint detection of zero objects in S26, Lecture X.

**Core Theorem AA.9 (The functor $f_!$, the projection formula, and the right adjoint).** In Scholze's finite-type affine case there is a functor

$$
f_!:D(A^\square)\to D(\mathbb Z^\square)
$$

where $A^\square=(A,A)^\square$. The functor first passes along $j_!$ into $D((A,A_{\mathbb Z}^+)^\square)$. S26, Theorems 8.1–8.2, give the projection formula and the right adjoint $f^!$.

**Proof in the book.** Volume II, Chapter 7 and Appendices F and L, establish the formal adjunction and the internal Hom formula for $f^!$ from $f_!$ and the projection formula.

**External input.** The construction of $f_!$, its boundary terms, and the projection formula.

## AA.5 Liquid Structure

**Core Theorem AA.10 (The $p$-liquid analytic ring).** For $p$ in the range of Input Theorem D.5, the pair $(\mathbb R,\mathcal M_{<p})$ is an analytic ring, whose analytic modules are $p$-liquid real vector spaces.

**Proof in the book.** Volume II, Chapter 5 and Appendix S, introduce liquid objects and deduce the finite-dimensional, Fredholm, and Dolbeault consequences.

**External input.** Construction of $p$-liquid measure objects and verification of the analytic ring axiom. See S26, Theorem 7.11, SA26, Theorems 6.5–6.6 and 9.1, and CS26, Theorem 3.11.

**Core Theorem AA.11 (Classical complete spaces give liquid objects).** Fix $0<p\le1$. For a $p$-Banach or complete locally $p$-convex space $E$, the associated condensed module

$$
\mathcal L_p(E):=\underline E,
\qquad
\underline E(S)=\operatorname{Cont}(S,E),
$$

is $p$-liquid. In particular, the condensation of any real Banach or Fréchet space is $p$-liquid for every $0<p\le1$. Here $\mathcal L_p$ records the type of the condensation.

**Proof in the book.** Volume II, Chapter 5 and Appendices J, P, and Z, give condensation of topological vector spaces, the inverse-limit presentation of Fréchet spaces, and the local lifting criterion for condensed epimorphisms. The open mapping theorem and completeness give exactness of condensed Fréchet short exact sequences and cohomology comparison for Fréchet complexes with closed range.

**External inputs.** CS26, Theorem 2.14, Lemma 2.16, and the following corollary give the liquid criterion for classical complete spaces. CS26, Theorem 3.11, supplies the liquid categorical structure.

**Scope.** For a general continuous linear surjection, local lifting is tested by Proposition 5.9. The Fréchet conclusion uses a complete metric on the source and openness.

## AA.6 The Core of Clausen–Scholze Complex Geometry

**Core Theorem AA.12 (Condensed and analytic models of complex-analytic objects).** Compact complex manifolds, coherent analytic sheaves, Dolbeault complexes, and their Fréchet and liquid function spaces can be represented in condensed, analytic, and liquid terms, with comparison to classical cohomology.

**Proof in the book.** Volume III, Chapters 1–3 and Appendices B, N, and R, give the translation between settings, the formal Dolbeault resolution, and its local analytic structure.

**External inputs.** The modeling theorem of Clausen–Scholze and the classical Dolbeault–Fredholm and Hodge input. The liquid type of a Fréchet complex uses AA.11. For cohomology comparison under a closed-range hypothesis, see Appendix P.9.

**Core Theorem AA.13 (Coherent finiteness and compactness).** In the compact complex or proper setting, coherent cohomology is finite-dimensional and gives perfect or compact objects of the analytic or liquid derived category.

**Proof in the book.** Volume III, Chapter 4 and Appendices L, M, X, AC, and AQ, propagate the finiteness conclusions from Grauert or Hodge–Fredholm inputs.

**External inputs.** Grauert's direct image theorem, the Fredholm–Hodge theorem, and the compactness assertion of Clausen–Scholze.

**Core Theorem AA.14 (Serre and Grothendieck duality).** There is a perfect pairing between coherent sheaf cohomology and Ext into the dualizing complex. The smooth vector-bundle case gives classical Serre duality.

**Proof in the book.** Volume III, Chapter 5 and Appendices J, O, AA, AD, and AQ, give the chain-level pairing, the Hodge vector-bundle case, and formal consequences of the dualizing complex.

**External inputs.** General perfectness, existence of the dualizing complex, and the trace theorem.

**Core Theorem AA.15 (GAGA and HRR/GRR).** The coherent sheaves, cohomology, derived categories, and Riemann–Roch formulas on the proper or projective algebraic side agree with the corresponding analytic formulations.

**Proof in the book.** Volume III, Chapters 6–7 and Appendices K, Q, Y, AI, AO, AE, AK, AP, and AQ, give derived consequences of exact equivalences, the structure of projective GAGA, the formal functions argument, the formal algebra of characteristic classes, and the organization of the GRR proof.

**External inputs.** Serre's analytic finite generation, Grothendieck existence, the localized Chern character, specialization by deformation, and the GRR factorization theorem.

## AA.7 Dependency Table

| Core result | Location | Proofs in the book | External inputs |
| --- | --- | --- | --- |
| Condensed sheaves | Volume I, Chapters 1–11 and Appendices B, C, H, K, N | Sheaves, detection by extremally disconnected tests, formal Ext and Tor | Gleason theory and details of presentability |
| Nöbeling theorem | Volume I, Appendices F, P | Finite, countable, and filtered algebra | Transfinite filtration for arbitrary profinite sets |
| Solidification | Volume II, Appendices M, Q, V | Local objects, reflective localization, kernel properties | Scholze's identification of solidification |
| Solid tensor products | Volume II, Appendices K, L, Q, W | Monoidal descent and reduction to generators | Tensor formula for profinite measures |
| Analytic rings | Volume II, Appendices I, N, R, X, Y | Cofiber test, universal property of analyticization, gluing on finite intersections | Analytic ring localization, compatibility of rational localizations, joint zero detection |
| Liquid | Volume II, Chapter 5 and Appendices J, P, S, Z | Condensation, lifting for Fréchet spaces, cohomology comparison | $p$-liquid measures and the criterion for classical spaces |
| $f_!$ and duality | Volume II, Appendices F, L, and Volume III, Appendices J, AD, AJ | Adjunction and consequences of the projection formula | Construction of $f_!$ and trace |
| Complex geometry | Volume III, Appendices F–AQ | Formal consequences, models for computation, proof modules | Clausen–Scholze models and classical theorems |

## AA.8 The Core Theorems in the Four Volumes

**Theorem AA.16 (Scope of the external inputs).** Under the external inputs in AA.1–AA.15, the solid, analytic, liquid, and complex-geometric applications of the four volumes are traceable to the core results above. Their consequences in category theory, homological algebra, tensor products, descent, duality, and cohomological finiteness are proved in the book or developed in the corresponding appendices.

**Proof.** Volume I establishes condensed foundations, proves Gleason lifting, and records a source for the general Nöbeling theorem. Volume II, Appendices Q–Z, and Volume III, Appendices F–AQ, record the inputs and derive the successive conclusions. The theorem index and dependency diagram record uses across volumes. ∎

## Exercises

1. Explain why the solid kernel must be a tensor ideal to define the solid tensor product.
2. Distinguish ordinary sheaf descent from category-valued descent in the rational descent of AA.8.
3. Explain why liquidity of $\underline E$ does not make $\underline E\to\underline F$ an epimorphism for every continuous surjection $E\to F$.
4. Choose a complex-geometric theorem from AA.12–AA.15 and list the classical inputs, condensed or analytic inputs, and formal consequences obtained in the book.
