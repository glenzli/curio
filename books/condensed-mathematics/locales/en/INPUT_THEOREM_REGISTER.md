# Register of External Input Theorems

By Glen Li and GPT 6.2 Sol

## Purpose

This register lists the external inputs to all four volumes. It also records the classical sources and dependencies of results proved in the book, such as Gleason's theorem. Each entry identifies the following items.

1. Its precise use.
2. The part proved in the book.
3. The part whose proof is external.
4. The chapters that depend on it.

The entries make clear which conclusions the book establishes and where later arguments rely on external theorems.

## A. Topological and Stone–Gleason Inputs

### A.1 Boolean Prime Ideal Theorem

**Use.** Construct the points of the Stone space of a Boolean algebra, namely its ultrafilters.

**Proof in the book.** Appendix N gives the Stone space topology and clopen basis, proves compactness and Hausdorffness, and recovers the Boolean algebra.

**External input.** Every proper Boolean ideal is contained in a prime ideal.

**Source.** Givant–Halmos, *Introduction to Boolean Algebras* (2009), [Chapter 20, Theorem 12](https://link.springer.com/chapter/10.1007/978-0-387-68436-9_20). Lemma 1 in the same chapter characterizes maximal ideals as prime by the criterion using complements.

**Dependencies.** Volume I, Appendix N, and indirectly Appendices D, J, and O.

### A.2 Sikorski Extension Theorem

**Use.** A complete Boolean algebra has the extension property with respect to Boolean algebra embeddings.

**Proof in the book.** Volume I, Appendix O, deduces projectivity in the category of Stone spaces.

**External input.** The Sikorski extension theorem.

**Source.** Sikorski, *A theorem on extension of homomorphisms*, Ann. Soc. Pol. Math. 21 (1948), pp. 332–335. For the statement and the two steps of its proof, see [Luxemburg, Fund. Math. 55 (1964), p. 239](https://bibliotekanauki.pl/articles/1382038.pdf#page=1).

**Dependencies.** Volume I, Appendix O.

### A.3 Gleason Projectivity and Projective Covers

**Use.** An extremally disconnected compact Hausdorff space lifts along arbitrary surjections of compact Hausdorff spaces.

**Proof in the book.** Appendix O constructs the lift by compactness and a minimal closed surjection. It proves the converse by taking the clopen inverse image of a closure. Appendix J constructs the irreducible projective cover from the Stone space of regular open sets and proves uniqueness.

**Choice principles.** Appendix O uses Zorn's lemma to obtain a minimal closed surjection. The Stone construction in Appendix J uses the ultrafilter principle from A.1.

**Source.** [Gleason, *Projective topological spaces*, Theorem 2.5](https://doi.org/10.1215/ijm/1255454110) · [Stacks Project, Proposition 5.26.6](https://stacks.math.columbia.edu/tag/08YN) · [Projective covers](https://stacks.math.columbia.edu/tag/090D)

**Dependencies.** Volume I, Chapters 6–8 and Appendices K and O. Volumes II and III depend indirectly through projective generators.

## B. Nöbeling and Solid Inputs

### B.1 Nöbeling's Theorem

**Use.** The group $C(S,\mathbb Z)$ is free for profinite $S$, which controls the product model for $\mathbb Z^\square[S]$.

**Proof in the book.** Volume I, Appendices F and P, prove the finite and countable cases and give the algebraic lemma that deduces freeness from a transfinite filtration.

**External input.** The Nöbeling–Asgeirsson transfinite filtration for arbitrary profinite $S$.

**Source.** A23, Section `sec:theorem`, theorem `Nobeling`. The preliminaries are in `sec:preliminaries` and the formalization discussion is in `sec:formalisation`. S26, Lecture V, theorem `thm:specker`, also uses the structure result.

**Dependencies.** Volume I, Chapter 12 and Appendices F and P. Volume II, solid localization. Volume IV, solid calculations.

### B.2 Existence of Solidification

**Use.** Construct $D_\square(\mathbb Z)$ as a reflective local subcategory of $D(\mathbf{CondAb})$.

**Proof in the book.** Volume II, Appendices C, E, K, O, and V, establish the formal results on reflective localization, local equivalences, the kernel, monoidal descent, set-generated localization, and the $K_S$-orthogonality criterion.

**External input.** Scholze's description of the generating kernel, the existence of the solid reflection, and the tensor-ideal property.

**Source.** S26, [Theorem 5.8(i)–(ii)](https://arxiv.org/html/2605.03658v1), gives the reflections on the heart and in the derived category, respectively. See Definition 5.1. The proof spans Lectures V–VI.

**Dependencies.** Volume I, Chapters 12–13. Volume II, Chapters 1–2 and Appendices M, Q, and V. Volume IV, solid examples.

### B.3 Solid Tensor Product

**Use.** Define

$$
M\otimes_{\mathbb Z}^{L,\square}N
$$

and show that it gives a symmetric monoidal structure.

**Proof in the book.** Volume II, Appendices K, L, O, and W, prove monoidal descent from the tensor-ideal property, the comparison of closed structures, the generator test for tensor ideals, and the reduction to the tensor calculation for profinite measures.

**External input.** The solid kernel is a tensor ideal, and the solid tensor product is compatible with the measure objects.

**Source.** S26, [Theorem 6.2(ii)](https://arxiv.org/html/2605.03658v1), gives symmetric monoidality of derived solidification. Corollary 6.1(iv) gives the internal Hom comparison used in the construction.

**Dependencies.** Volume I, Chapter 13. Volume II, Chapter 2 and Appendices Q and W. Volume IV, Chapter 4.

### B.4 Profinite Measure Tensor Formula

**Use.** Compute the solid tensor product of profinite measure objects.

$$
\mathbb Z^\square[S]\otimes_{\mathbb Z}^{L,\square}\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

**Proof in the book.** Volume II, Appendices Q and W, use the formula to compute on solid generators, reduce the tensor-ideal property of the solid kernel, check the types of solid rings and modules, and establish the scope of the solid tensor examples in Volume IV.

**External input.** The compatibility of profinite measure objects with solid tensor products in Scholze's solid theory.

**Source.** S26, [proof of Theorem 6.2(ii) and Proposition 6.3](https://arxiv.org/html/2605.03658v1), gives the free solid measure formula on product spaces and the tensor formula for products of integer units, respectively. The free-basis input is Nöbeling's theorem in A23.

**Dependencies.** Volume II, Chapter 2 and Appendices Q, T, and W. Volume IV, Chapter 4.

## C. Analytic and Liquid Inputs

### C.1 Analytic Ring Localization

**Use.** For an analytic ring $(A,\mathcal M)$, construct $D(A,\mathcal M)$ and analyticization.

**Proof in the book.** Volume II, Chapters 3–4 and Appendices I, N, and X, give the cofiber criterion, examples showing where the hypotheses matter, the proof obligations for rational descent, the universal property of analyticization, and formal descent of analytic tensor products.

**External input.** The complex-level analytic axiom in S26, Definition 7.4, implies the structure of the heart of analytic modules, its derived fully faithful embedding, reflective localization, and tensor structure. Rational descent uses the independent geometric input C.4.

**Source.** S26, Definition 7.1 for the theory of measures, Definition 7.4 for analytic rings, Proposition 7.5 for the structure theorem, and Warning 7.6 for the comparison with the derived tensor product of the heart.

**Dependencies.** Volume I, Chapter 14. Volume II, Chapters 3–6 and Appendices R and X. Volume III, the analytic and liquid formulations of complex geometry.

### C.2 Classical Complete Spaces as Liquid Objects

**Use.** Put Banach and Fréchet spaces and the individual terms of a Dolbeault complex in the analytic or liquid category via $\underline E(S)=\operatorname{Cont}(S,E)$.

**Proof in the book.** Volume II, Chapter 5 and Appendices J, P, and Z, give condensation, the Fréchet inverse-limit presentation, the local lifting criterion for condensed epimorphisms, and cohomology comparison under that criterion.

**External input.** The condensed module associated to each $p$-Banach space and each complete locally $p$-convex space is $p$-liquid. Inverse limits of liquid objects are liquid. Whether a continuous surjection condenses to an epimorphism requires a separate argument.

**Source.** CS26, Definition 2.13, Theorem 2.14, Lemma 2.16, and the ensuing corollary on inverse limits. Theorem 3.11 gives the full structure of the liquid category.

**Dependencies.** Volume II, Chapter 5 and Appendices S and Z. Volume III, Chapters 3–5. Volume IV, Chapter 6.

### C.3 The $p$-Liquid Analytic Ring

**Use.** Construct the analytic module category containing the $p$-liquid real vector spaces.

**Proof in the book.** Volume II, Chapter 5, introduces the definitions. Appendices S and Z deduce the statements about finite-dimensional cohomology, Fredholm complexes, and Dolbeault objects in the liquid category from the input.

**External input.** Construction of the $p$-liquid theory of measures and the analytic ring axiom for $(\mathbb R,\mathcal M_{<p})$.

**Source.** S26, Theorem 7.11, and CS26, Definition 2.13 and Theorem 3.11. For earlier criteria and proofs, see SA26, Theorems 6.5 and 9.1.

**Dependencies.** Volume II, Chapter 5 and Appendices S and T. Volume III, the Dolbeault comparison with liquid objects.

### C.4 Rational Čech Descent

**Use.** Glue objects and morphisms for rational localizations of Huber pairs.

**Proof in the book.** Volume II, Appendices G, N, and Y, explain Čech totalization and descent of mapping spaces. They prove object gluing from compatible finite reflective localizations and joint detection of zero objects.

**External input.** Analytic descent for Scholze's rational localizations.

**Source.** S26, Proposition 9.3, Theorem 9.8, Propositions 10.1–10.2, Lemma 10.3, and Proposition 10.5. For the light setting, see RC26, Theorem 5.6.8.

**Dependencies.** Volume II, Chapter 6 and Appendices N, R, T, and Y. Volume III, analytic localization in complex geometry.

### C.5 Condensed Strictness and Cohomology Comparison for Fréchet Complexes

**Use.** Compare the topological cohomology of a Fréchet complex with the cohomology of its termwise condensation in the liquid category.

**Proof in the book.** Volume II, Proposition 5.9, tests condensed exactness by local lifting. Proposition 5.10 uses openness and completeness to lift any profinite parameter family globally along a Fréchet surjection. Corollary 5.11 gives condensed short exactness. Closed range makes both the boundaries and the topological cohomology quotient Fréchet. Appendices P, S, and Z then compare condensed cohomology and use Fredholm finiteness to obtain perfect liquid cohomology.

**External input.** The Hodge–Fredholm theorem for elliptic Fréchet complexes, with continuous Green operator, Hodge projection, and continuous splitting into exact, coexact, and harmonic terms. These give harmonic representatives, closed range, and finite-dimensionality in the specific geometric complexes.

**Source.** See C.2 for the liquid property and D.4 for Hodge–Fredholm. For strictness and the closed-image comparison see [Volume II, Chapter 5](volume-2/05_liquid_vector_spaces.md), Propositions 5.9–5.10 and Corollary 5.11.

**Dependencies.** Volume II, Appendices P, S, T, and Z. Volume III, the chapters on Dolbeault cohomology, finiteness, and Serre duality.

## D. Classical Inputs in Complex Geometry

### D.1 Dolbeault Lemma

**Use.** Compute sheaf cohomology of coherent analytic sheaves using the Dolbeault complex.

**Proof in the book.** Volume III, [Appendix R](volume-3/R_dolbeault_local_poincare_details.md), proves the compactly supported Cauchy–Green solution formula and then obtains local exactness of the smooth $\bar\partial$ complex one variable at a time. Chapter 3 and Appendix N use the Čech contraction from partitions of unity and the comparison of Čech and sheaf cohomology on paracompact Hausdorff spaces to give the Dolbeault computation.

**Further comparison.** Comparing cohomology after termwise condensation also uses closed range and parameter lifting. Comparison with an independently constructed analytic ring model requires a natural map to that model.

**Source.** For the classical local lemma, see Demailly, *Complex Analytic and Differential Geometry*, [Chapter I, §3.E, Lemma (3.29), p. 28](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=28).

**Dependencies.** Volume III, Chapter 3 and Appendices N and R.

### D.2 Cartan's Theorems A and B

**Use.** Global generation and vanishing of higher cohomology for coherent sheaves on Stein spaces.

**Proof in the book.** Volume III, Appendices V, AB, AG, and AH, give the formal consequences of Theorems A and B, the Runge–Cousin approach, and the steps of the Hörmander approach.

**External input.** Complete proofs of Oka coherence, Runge approximation, the Cousin theorem, or Hörmander's estimates.

**Source.** [Cartan, Séminaire 1951–1952, exposé 18, §4](https://www.numdam.org/item/SHC_1951-1952__4__A18_0.pdf#page=8) states A and B for Stein manifolds. [Freitag, *Complex Spaces, Grauert’s Finiteness Theorem*, Chapter II, Theorems 2.1–2.2, p. 30](https://www.mathi.uni-heidelberg.de/~freitag/skripten/grauert-endlich.pdf#page=33) gives the version for Stein complex spaces.

**Dependencies.** Volume III, Chapter 4 and Appendices C, V, AB, AG, and AH.

### D.3 Grauert's Direct Image Theorem

**Use.** Coherent direct images along a proper holomorphic map are coherent. This gives finite-dimensional coherent cohomology for compact complex spaces.

**Proof in the book.** Volume III, Appendices AC and AN, develop the consequences for finiteness, Banach complexes, semicontinuity, and base change.

**External input.** Existence of privileged coverings and the finite-generation step.

**Source.** [Grauert, Publ. Math. IHÉS 5 (1960), §6, Hauptsatz I, p. 59](https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf#page=58). For a precise statement taking a coherent sheaf on the source as input, see [Douady, p. 50](https://www.numdam.org/article/AST_1974__16__49_0.pdf#page=3) or [Demailly, Chapter IX, Theorem (5.1), p. 429](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=429). For boundedness of the derived direct image one may also use Demailly, Chapter IX, Corollary (4.15)(a). For the condensed version, see [CS26, Theorem 12.18](https://arxiv.org/pdf/2605.11731v1#page=119).

**Dependencies.** Volume III, Chapter 4 and Appendices AC and AN.

### D.4 Hodge–Fredholm Theorem

**Use.** Harmonic representatives, closed range, and finite-dimensional cohomology for elliptic complexes.

**Proof in the book.** Volume III, Appendices Z and AA, and Volume II, Appendix P, give the formal passage from Hilbert and Fréchet complexes to finiteness and the Serre pairing.

**External input.** Parametrices, elliptic estimates, and Hodge decomposition.

**Source.** Demailly, [Chapter VI, Theorem (7.1), p. 309](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=309), gives Dolbeault–Hodge decomposition with bundle coefficients on a compact Hermitian complex manifold. [Chapter VI, (2.7)–(2.8), p. 290](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=290) gives elliptic regularity, closed range, and finite-dimensional kernels.

**Dependencies.** Volume III, Chapters 4–5 and Appendices Z and AA.

### D.5 Serre Duality

**Use.** The perfect pairing between coherent sheaf cohomology and Ext.

**Proof in the book.** Volume III, Appendices J, O, AA, and AD, give chain-level pairings, extension by finite resolutions, the Hodge vector-bundle case, and the formulation with a dualizing complex.

**External input.** Perfectness for general coherent sheaves, existence of a dualizing complex, and the trace theorem.

**Source.** Serre, *Un théorème de dualité*, Comment. Math. Helv. 29 (1955), 9–26. Hartshorne, *Algebraic Geometry*, Theorem III.7.6. Huybrechts, *Complex Geometry*, Theorem 3.12. CS26, Lecture XIII, proposition `prop:serreduality0` and theorem “Serre Duality.” S26, Lecture XI, theorem `thm:openduality`, gives the solid coherent duality analogue.

**Dependencies.** Volume III, Chapter 5 and Appendices J, O, AA, and AD.

### D.6 GAGA

**Use.** Compare coherent sheaves, cohomology, and derived categories in proper or projective algebraic and analytic geometry.

**Proof in the book.** Volume III, Appendices Q, Y, AI, and AO, give counterexamples showing the role of properness, the graded-module approach, the formal-functions approach, and the formal derived comparison.

**External input.** Serre's analytic finite generation, Grothendieck existence, and algebraization of analytic formal data.

**Source.** Serre, *Géométrie algébrique et géométrie analytique*, Ann. Inst. Fourier 6 (1956), 1–42. Hartshorne, Appendix B, Theorems 3.1–3.2. CS26, Lectures VI–VII, theorem `thm:GAGAabstract`, and Lecture XIII, theorem “GAGA,” give the condensed and analytic approach.

**Dependencies.** Volume III, Chapter 6 and Appendices Q, Y, AI, and AO.

### D.7 Grothendieck–Riemann–Roch

**Use.** The compatibility formula for the Chern character, the Todd class, and proper pushforward.

**Proof in the book.** Volume III, Appendices P, U, AE, AK, and AP, develop the formal algebra of characteristic classes, Hirzebruch–Riemann–Roch for line bundles on projective space, consequences of GRR, the deformation-to-the-normal-cone argument, and compatibility of localization with pushforward.

**External input.** The localized Chern character, specialization by deformation, excess intersection, and the GRR factorization theorem.

**Source.** [Borel–Serre, §7, p. 113](https://www.numdam.org/article/BSMF_1958__86__97_0.pdf#page=18) gives the smooth projective version. [Fulton–Gillet, pp. 288–290](https://www.numdam.org/article/BSMF_1983__111__287_0.pdf#page=3) gives the natural transformation from $G_0$ to Chow groups. Corollary 2 gives GRR for proper maps of smooth schemes. [CS26, Theorem 14.9](https://arxiv.org/pdf/2605.11731v1#page=131) gives the Hodge-cohomological version for compact complex manifolds and perfect complexes.

**Dependencies.** Volume III, Chapter 7 and Appendices P, U, AE, AK, and AP.

## E. Homotopical and Spectrum-Valued Inputs

### E.1 Pyknotic Objects

**Use.** Compare with condensed objects and pass to condensed homotopy types and spectrum-valued sheaves.

**Proof in the book.** Volume IV, Appendices E and G, distinguish sheaves and hypersheaves, give stability for spectrum-valued sheaves, and compare the hearts.

**External input.** Barwick–Haine's theory of pyknotic $\infty$-topoi.

**Dependencies.** Volume IV, Appendices E and G.

### E.2 Analytic Localization of Condensed Coefficient Modules

**Use.** Apply completion and analytic tensor products in the stable condensed coefficient category $D(A)$.

**Proof in the book.** Volume II, Appendix O, and Volume IV, Chapter 8, give the formal results on stable localization, orthogonality, and the generators of the kernel.

**External input.** The comparison with complete modules and the symmetric monoidal left adjoint for the specified analytic ring. See S26, Proposition 7.5, and Corollary 6.1 and Theorem 7.11 for the solid and $p$-liquid cases.

**Dependencies.** Volume II, Chapters 3–4. Volume IV, Chapter 8 and Appendix G.

### E.3 Hypercomplete Comparison on the Extremally Disconnected Basis

**Use.** Reconstruct hypercomplete condensed anima from extremally disconnected objects within a fixed universe.

**Proof in the book.** Volume IV, Corollary 8.1.4, obtains the spectrum-valued comparison by stabilization.

**External input.** Aoki, Corollary A.7, gives comparison of hypercomplete sheaves on a basis subsite. Haine and coauthors, §2.1, apply it to the compact Hausdorff, profinite, and extremally disconnected test sites.

**Dependencies.** Volume IV, Chapter 8 and Appendix G.

### E.4 Pro-étale Sites, Pyknotic Representations, and Condensed Homotopy Types

**Use.** Relate Galois categories to the hypercomplete pro-étale ∞-topos and the condensed fundamental group.

**Proof in the book.** Volume IV, Chapter 7, shows how profinite parameters over a field give objects and covers on the site. Chapter 8 stabilizes the comparison.

**External input.** Wolf, Theorem 3.11, gives the comparison for continuous pyknotic representations. Haine and coauthors, Proposition 3.38, Corollary 7.8, and Theorem 8.17, give the condensed homotopy type, the nontrivial condensed fundamental group of the complex affine line, and the comparison with Noohi completion.

**Dependencies.** Volume IV, Chapters 7–8 and Appendices E and G.
