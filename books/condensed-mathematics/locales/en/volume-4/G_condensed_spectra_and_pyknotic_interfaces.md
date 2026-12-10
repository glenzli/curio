# Appendix G: Condensed spectra, pyknotic objects, and homotopy

This appendix proves stability of the category of spectrum-valued sheaves, the Eilenberg–Mac Lane embedding, and detection of the zero object. See [Chapter 8](08_catalogue_and_open_problems.md) for mapping spectra and relative tensor products of cyclic groups.

## G.1 Space-valued and spectrum-valued sheaves

Let $\mathcal C$ be the compact Hausdorff site in a fixed universe, and let $\operatorname{Sp}$ be the stable $\infty$-category of spectra. Check descent on Čech diagrams for sheaves and on hypercover diagrams for hypercomplete sheaves, using Chapter 8, Definition 8.1.1.

**Proposition G.2 (Stability of spectrum-valued sheaves).** The categories of spectrum-valued sheaves and hypercomplete spectrum-valued sheaves are stable $\infty$-categories.

**Proof.** The presheaf category

$$
\operatorname{Fun}(\mathcal C^{op},\operatorname{Sp})
$$

is pointwise stable. Fix a Čech diagram or a hypercover diagram. Evaluation and totalization preserve limits, so the objects satisfying descent for the diagram are closed under fibers. The zero spectrum satisfies descent. Suspension and looping are autoequivalences of spectra and hence preserve these limits. The full subcategory contains zero and is closed under fibers and suspension inside a stable category, so it is stable.

## G.2 The Eilenberg–Mac Lane embedding

A sheaf $A$ of abelian groups gives the Eilenberg–Mac Lane object $HA$ in the heart of spectrum-valued hypersheaves. Its only nonzero homotopy sheaf is $\pi_0(HA)=A$. In general, defining its derived sections at each object by $H(A(S))$ misses higher cohomology. If $S$ has higher sheaf cohomology, $R\Gamma(S,HA)$ also has homotopy groups in negative degrees.

**Proposition G.3.** The functor $H:\mathbf{CondAb}\to
\operatorname{Shv}^{\wedge}(\mathcal C,\operatorname{Sp})$ is fully faithful onto the Eilenberg–Mac Lane objects.

**Proof.** The Eilenberg–Mac Lane correspondence identifies condensed abelian groups with the heart of the $t$-structure. On the heart, $\pi_0$ identifies morphisms with morphisms of abelian sheaves. If $i>0$, then $\Sigma^iHA$ is at least $i$-connective whereas $HB$ is $0$-coconnective. Thus $\pi_i\operatorname{Map}(HA,HB)=[\Sigma^iHA,HB]=0$. The mapping spaces are discrete with points given by morphisms in the heart, so $H$ is fully faithful.

**Scope G.4.** Full faithfulness compares mapping spaces. The negative homotopy groups corresponding to higher Ext are computed in the stable derived category of abelian groups. The cyclic group example in Chapter 8 compares linear mapping spectra directly in $H\underline{\mathbb Z}$-modules. The operation $\mathrm{Sq}^2$ gives an additional stable map after forgetting linearity.

## G.3 Specifying coefficients in comparisons of sites

On the same site and universe, the degree-zero objects of Proposition G.3 correspond to the discrete pyknotic abelian groups of Appendix E. For the geometric pro-étale comparison, see [Chapter 7](07_pro_etale_and_condensed.md).

## G.4 Exactness for condensed spectra

For hypercompleteness check full totalization for each hypercover, as in [Chapter 8, Definition 8.1.1](08_catalogue_and_open_problems.md).

**Corollary G.7.** If each homotopy sheaf

$$
\pi_n(E)
$$

of a hypercomplete spectrum-valued sheaf $E$ is zero, then $E\simeq0$.

**Proof.** By Corollary 8.1.4 in Chapter 8, it suffices to test $E|_{\mathbf{ED}}$ on the fixed hypercomplete condensed site. For $P\in\mathbf{ED}$, the truncations in this model are pointwise, so $(\pi_nE)(P)\cong\pi_n(E(P))$. Thus $E(P)\simeq0$ for every $P$, and $E\simeq0$.

## G.5 Passing to solid and analytic structures

**External Input G.8 (Monoidal localization of condensed modules).** For the analytic ring $(A,\mathcal M)$ used in Volume II, the category of complete modules is a reflective subcategory of $D(A)$, with completion a symmetric monoidal left adjoint. Completeness is detected by global derived Hom along $A[\underline S]\to\mathcal M[S]$. Proposition 8.4.1 expresses this as orthogonality to each Dirac cofiber, and the stable localization theorem of Volume II gives the generators of the kernel. For analytic rings see Scholze, *Lectures on Condensed Mathematics*, Definition 7.4 and Proposition 7.5. For the solid and $p$-liquid examples see Corollary 6.1 and Theorem 7.11, respectively.

**Scope G.9.** The tensor product in G.8 is taken in modules over the specified condensed coefficient ring. With sphere spectrum coefficients or a different spectral measure theory, first specify the ring, modules, and test morphisms. Then verify that the kernel is a tensor ideal and check descent for the intended geometric operations.

## G.6 Priorities for formalization

For porting these notes to a proof assistant, a dependency order is

1. Set-valued and abelian group-valued sheaves.
2. Stone and profinite spaces, and comparison of sites.
3. Projective resolutions, Ext, and Tor.
4. Stability of spectrum-valued sheaves.
5. The abstract Bousfield localization theorem.
6. Solid and analytic generating cones and the tensor-ideal input.

The first four items can be formalized independently. The last two require more higher category theory in the libraries.

## Exercises

[Solutions to Appendix G](SOLUTIONS.md#appendix-g)

1. Compare the spectrum-valued sheaf condition with the equalizer condition for abelian sheaves.
2. Prove that the category of spectrum-valued sheaves is closed under fibers.
3. Let $E$ be a hypercomplete condensed spectrum on the fixed test level. Prove that if every homotopy sheaf $\pi_n(E)$
   is zero, then $E\simeq0$.
4. Following G.8–G.9, suppose we want a monoidal localization for a family of Dirac maps in spectrum-valued sheaves.
   How should we specify the coefficients and test maps, construct the reflection, and check descent of the tensor product?
