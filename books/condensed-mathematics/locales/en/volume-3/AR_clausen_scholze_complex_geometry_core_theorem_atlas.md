# Appendix AR: An Atlas of the Clausen–Scholze Theorems in Complex Geometry

## AR.0 Aim

This appendix organizes the Clausen–Scholze theorems in complex geometry used in Volume III. Complex geometry serves as a principal test of analytic and liquid structures.

1. Classical complex geometry supplies the objects, cohomology, duality, and Riemann–Roch.
2. Condensed, analytic, and liquid language gives categorical formulations.
3. The Clausen–Scholze theorems compare the two descriptions.

The arrangement follows the main route through the volume and uses its existing external inputs.

## AR.1 The Analytic Model

**Core theorem AR.1 (condensed or analytic models of complex analytic objects).** In the model of complex analytic spaces of Lecture XI, the category of derived quasi-coherent objects is obtained by descent from local analytic module categories. On compact Stein local models in a complex manifold, finitely presented modules over the ring of holomorphic function germs describe coherent sheaves. See Input 2.9 in Chapter 2.

**In these lectures.** Chapter 1 introduces complex analytic spaces, Chapter 2 introduces coherent sheaves and derived categories, and Volume II develops the analytic and liquid categories and realization.

**External input.** CS26 Theorem 6.1 constructs a local analytification model for finite-type $\mathbb C$-algebras. Lectures IX–XI give the local description of coherent sheaves and the model of complex analytic spaces. For the precise locations of Theorem 6.1, Corollary 10.7, and Lecture XI, see [Sources](SOURCES.md).

**Dependencies.** Volume III, Chapters 1–2 and Appendices B and AQ, and Volume II, Appendices S and Z.

## AR.2 The Liquid Dolbeault Theorem

**Core theorem AR.2 (strict liquid comparison for the Dolbeault complex).** Fix $0<p\le1$. For a compact complex manifold $X$ and a holomorphic vector bundle $E$, let the Fréchet Dolbeault complex be

$$
\bigl(\Gamma(X,\mathcal A^{0,\bullet}(E)),\bar\partial\bigr)
$$

Termwise condensation gives $p$-liquid objects. The closed-range consequence of the Hodge–Fredholm theorem, together with parameter lifting along Fréchet surjections, gives for each $q$,

$$
H^q\!\left(\underline{\Gamma(X,\mathcal A^{0,\bullet}(E))}\right)
\cong
\underline{H^q_{\mathrm{top}}
\left(\Gamma(X,\mathcal A^{0,\bullet}(E))\right)}
\cong
\underline{H^q(X,E)}.
$$

The first isomorphism comes from the kernels and quotients after condensation. The second uses the classical Dolbeault theorem to identify the vector spaces, then finite dimensionality to identify the quotient topology with the usual finite-dimensional topology.

**In these lectures.** Chapter 3 and Appendix R prove local Dolbeault exactness. Appendix N proves the cohomology comparison for complexes of fine sheaves. Volume II, Chapter 5 proves lifting of profinite parameter families along Fréchet surjections, and its Appendix P applies lifting to closed ranges and the quotient of closed forms.

**External input.** CS26 Theorem 2.14, Lemma 2.16, and the corollary on inverse limits provide the liquid structure for Fréchet terms. The Hodge–Fredholm theorem supplies closed ranges and harmonic representatives.

**Scope.** The use of closed range to obtain parameter lifting depends on the spaces being Fréchet. Other topological vector spaces require a separate lifting check. On compact complex manifolds the continuous Green operator also supplies an explicit chain homotopy equivalence.

**Formal consequence.** Each cohomology object is a finite free liquid module. Finitely many truncation triangles build the bounded Dolbeault model from these cohomology objects, so it too is perfect. Comparison with independently constructed derived analytic global sections uses the conditions in Comparison 3.10.

## AR.3 Finiteness of Coherent Cohomology

**Core theorem AR.3 (finite-dimensional coherent cohomology).** For a compact complex space $X$ and coherent analytic sheaf $\mathcal F$,

$$
\dim_\mathbb C H^q(X,\mathcal F)<\infty.
$$

**In these lectures.** Chapter 4 and Appendices L, M, X, AC, AN, and AQ show how finiteness propagates after Grauert or Hodge–Fredholm finiteness is accepted and why the Stein Čech calculation alone cannot imply finite dimensionality.

**External input.** Classical Grauert direct image applies to general coherent sheaves. Hodge–Fredholm applies to vector bundles and extends in the presence of a global finite vector bundle resolution. CS26 Theorem 12.18 proves that liquid pushforward along proper maps without boundary preserves $D_{\mathrm{pc}}$.

**Condensed formulation.** With comparison between analytic global sections and the classical realization, $R\Gamma(X,\mathcal F)$ gives a perfect object over the point. Classical finiteness also enters duality pairings and Euler characteristics.

## AR.4 Serre and Grothendieck Duality

**Core theorem AR.4 (Serre duality in condensed or analytic language).** For a compact complex manifold $X$ of dimension $n$ and a vector bundle $E$, there is a perfect pairing

$$
H^i(X,E)\times H^{n-i}(X,E^\vee\otimes\omega_X)\to\mathbb C.
$$

For a bounded coherent complex $\mathcal F$ on a compact complex analytic space, the normalized classical dualizing complex $\omega_X^\bullet$ gives

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X^\bullet)).
$$

**In these lectures.** Chapter 5 and Appendices J, O, AA, AD, and AQ establish the chain-level pairing, the Hodge star proof for vector bundles, extension along finite resolutions, and formal consequences of the dualizing complex.

**External input.** For general compact complex analytic spaces use the classical dualizing complex and trace of Ramis–Ruget. CS26 Theorem 13.6 gives $f^!M\simeq f^*M\otimes\Omega^d_{X/Y}[d]$ in the liquid category for smooth maps of relative dimension $d$.

**Condensed formulation.** Vector space duality must be compatible with $f_!\dashv f^!$, the closed monoidal structure, and analytic or liquid realization.

## AR.5 GAGA

**Core theorem AR.5 (GAGA comparisons).** For a proper finite-type $\mathbb C$-scheme $Y$, analytification $X=Y^{an}$ gives the classical comparisons of coherent sheaves and cohomology,

$$
\operatorname{Coh}(Y)\simeq\operatorname{Coh}(X),
$$

$$
H^q(Y,\mathcal F)\cong H^q(X,\mathcal F^{an}),
$$

as well as $D^b(\operatorname{Coh}(Y))\simeq D^b(\operatorname{Coh}(X))$. Corollary 6.7 further gives

$$
D^b_{\operatorname{coh}}(Y)\simeq D^b_{\operatorname{coh}}(X).
$$

**In these lectures.** Chapter 6 distinguishes the bounded derived equivalence by termwise analytification from the equivalence for bounded coherent cohomology. It proves the latter by combining comparison of Ext sheaves with finite truncations. Appendices K, Q, Y, AI, AO, and AQ give the role of properness, ingredients of projective GAGA, and formal functions.

**External input.** Classical GAGA and analytic formal algebraization. CS26 Theorem 7.2 compares the full algebraic and analytic categories of liquid quasi-coherent objects, and Theorem 13.10 compares the pseudo-coherent subcategories.

**Condensed formulation.** GAGA makes it possible to compare algebraic coherent geometry and analytic or liquid realization in a common language for $R\Gamma$, trace, and $K$-theory.

## AR.6 HRR and GRR

**Core theorem AR.6 (HRR and GRR formulas).** In the smooth proper case,

$$
\chi(X,E)=\int_X\operatorname{ch}(E)\operatorname{td}(T_X),
$$

For a proper map between smooth complex algebraic varieties or a holomorphic map between compact complex manifolds, let $a\in K_0(\operatorname{Perf}(X))$. Grothendieck–Riemann–Roch gives

$$
\operatorname{ch}([Rf_*]a)\operatorname{td}(T_Y)
=
f_\ast(\operatorname{ch}(a)\operatorname{td}(T_X)).
$$

**In these lectures.** Chapter 7 and Appendices P, U, AE, AK, AP, and AQ give the formal algebra of Chern and Todd classes, HRR for line bundles on $\mathbb P^n$, formal consequences of general GRR, and the deformation-to-the-normal-cone reduction.

**External input.** The algebraic proof uses the localized Chern character, excess intersection, and related results. CS26 Theorem 14.9 gives the Hodge cohomology formula on compact complex manifolds. Lecture XV identifies two pushforwards through Hochschild homology. For the $K$-groups, cohomology, and pushforwards in each version see External Input Theorem 7.5.

**Condensed formulation.** The Euler characteristic on the left uses finiteness from AR.3. The characteristic class formula on the right needs compatibility with GAGA, pushforward, and trace.

## AR.7 The Six Operations

**Core theorem AR.7 ($f_!,f^!,\otimes,R\mathcal Hom$ in complex geometry).** For a morphism $f$ satisfying the relevant six-functor hypotheses, ordinary and compactly supported pushforward, pullback, exceptional pullback, tensor product, and internal Hom form a six-functor structure compatible with condensed or analytic language.

**In these lectures.** Chapter 8 and Volume II, Appendices F and L, derive $f^!$ and the internal Hom formulas once $f_!$, the projection formula, and the adjunctions are given.

**External input.** CS26 Theorem 12.15 constructs $f_!$ on the categories $C_X$ of Hausdorff complex analytic spaces and proves the projection formula, composition, and base change. Lecture XIII studies the right adjoint. Proposition 13.1 gives base change of $f^!$ for smooth maps, and Theorem 13.6 identifies the relative canonical object.

**Application.** Chapter 8 identifies the categories, the proper comparison, and the preservation properties needed to restrict to coherent objects.

## AR.8 Summary of Inputs and Consequences

| Topic | Classical input | Clausen–Scholze or analytic input | Formal consequence in these lectures |
| --- | --- | --- | --- |
| Models | Complex analytic spaces and coherent sheaves | Condensed or analytic realization | Dictionary and categorical comparisons |
| Dolbeault | Dolbeault lemma and Hodge–Fredholm closed range and finiteness | Liquid structure of Fréchet terms | Parameter lifting, cohomology comparison, perfection |
| Finiteness | Grauert or Hodge theorem | Compactness and perfection | Finite or perfect $R\Gamma$ |
| Serre duality | Trace and dualizing complex | $f^!$ and closed monoidal compatibility | Perfect pairings and Ext–Serre duality |
| GAGA | Serre–Grothendieck GAGA | Analytic coherent comparison | Derived equivalences and cohomology comparison |
| HRR and GRR | Chern and Todd classes, GRR | Compatibility of pushforward and trace | Euler characteristic formula |
| Six operations | Verdier and Grothendieck duality | Analytic six-functor results | Consequences of projection and internal Hom |

## AR.9 Combined Consequences

**Theorem AR.8 (compatibility of the complex geometry inputs).** Given the external inputs in AR.1–AR.7, Dolbeault cohomology, finiteness, Serre or Grothendieck duality, GAGA, and HRR or GRR can all be expressed in condensed, analytic, or liquid language. Their formal dependencies follow within Volume III.

**Proof.** AR.1 supplies the objects and categories. AR.2 gives a liquid Dolbeault realization of classical global sections. AR.3 supplies finite-dimensional cohomology, which together with bounds on degrees yields a finite alternating sum for the Euler characteristic and a perfect classical realization. AR.4 gives a trace pairing. AR.5 compares algebraic and analytic coherent geometry, and AR.6 relates the Euler characteristic to characteristic classes. AR.7 gives the corresponding six-functor constructions and their scopes.

## Exercises

1. Explain why AR.3 is a common prerequisite for AR.4 and AR.6.
2. Explain the role of properness in the GAGA comparison of AR.5.
3. Write AR.2 as three steps: the classical Hodge and Dolbeault inputs, the liquid membership input, and the lifting argument in these lectures.
4. Identify the category in CS26 Theorem 12.15 in AR.7 and what must be checked to restrict $f_!$ to $D_{\mathrm{pc}}$.
