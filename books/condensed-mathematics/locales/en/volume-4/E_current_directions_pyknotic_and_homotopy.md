# Appendix E: Pyknotic objects and condensed homotopy

The condensed fundamental group of the complex affine line illustrates what pyknotic parameters record in geometry. We fix the same test site as for condensed sets, then use the condensed homotopy type of a scheme and the pro-étale comparison.

## E.1 Definition of pyknotic objects

Fix two universes. Let $\mathbf{Comp}$ be the site of compact Hausdorff spaces in the smaller universe, taken in the larger universe, with finite jointly surjective covers. These size choices are part of the definition of pyknotic objects. Let $\mathcal C$ be a presentable $\infty$-category in which $\mathcal C$-valued hypersheaves can be formed. Regard sets and abelian groups as $\infty$-categories with discrete mapping spaces.

**Definition E.1.1 (Hypercomplete convention in this appendix).** A pyknotic object in $\mathcal C$ is a functor satisfying hyperdescent

$$
F:\mathbf{Comp}^{op}\to\mathcal C.
$$

Accordingly, Barwick–Haine describe pyknotic objects as hypersheaves on compacta. Some references first take sheaves and hypercomplete separately. When $\mathcal C=\mathbf{Set}$, $0$-truncated objects are automatically hypercomplete. With the same site and universe, these are condensed sets. For $\mathcal C=\mathcal S$ we speak of pyknotic spaces or anima, and for $\mathcal C=\operatorname{Sp}$ of pyknotic spectra. When using “condensed anima” or “condensed spectrum,” specify the hypercompleteness convention.

**Proposition E.1.2 (Comparison in degree zero).** If every value of a pyknotic anima $F:\mathbf{CHaus}^{op}\to\mathcal S$ is a $0$-truncated space, then $F$ is equivalent to a condensed set. Conversely, every condensed set gives a $0$-truncated pyknotic anima.

**Proof.** The category of $0$-truncated spaces is equivalent to the category of sets, and limits of discrete spaces are computed as limits of sets. Hence a hypercomplete sheaf with discrete values gives a set-valued sheaf. Conversely, take a set-valued sheaf and a hypercover. The first level covers the double overlaps of the cover at level zero. By separatedness, the two restrictions agree on the first level exactly when they agree on the whole double overlap. The set-valued totalization uses the equalizer of the first two levels, which is precisely ordinary gluing for the degree-zero cover. The corresponding discrete-space-valued sheaf thus satisfies hyperdescent, and the two constructions are inverse.

## E.2 The homotopical sheaf condition

Let $\mathfrak U=\{U_i\to U\}$ be a finite cover. For a space-valued presheaf $F$, Čech descent requires that the map from $F(U)$ to the limit of the cosimplicial space

$$
[r]\longmapsto
\prod_{(i_0,\ldots,i_r)}
F(U_{i_0}\times_U\cdots\times_U U_{i_r})
$$

be an equivalence. When the terms are discrete, the limit is the equalizer of the first two levels. See Chapter 8, Proposition 8.1.2. With the hypercomplete convention, also check totalizations for hypercovers. [Finite covers and hypercomplete comparison](08_catalogue_and_open_problems.md)

## E.3 Condensed spectra and stabilization

**Definition E.3.1.** Write the categories of spectrum-valued sheaves and hypercomplete spectrum-valued sheaves as

$$
\operatorname{CondSp}
=
\operatorname{Shv}(\mathbf{Comp},\operatorname{Sp}),
\qquad
\operatorname{CondSp}^{\wedge}
=
\operatorname{Shv}^{\wedge}(\mathbf{Comp},\operatorname{Sp}).
$$

“Hypercomplete condensed spectra” in Chapter 8 and Appendix G means the second category. The first only requires descent for covers. The second also requires descent for every hypercover.

**Proposition E.3.2.** Both $\operatorname{CondSp}$ and $\operatorname{CondSp}^{\wedge}$ are stable $\infty$-categories.

**Proof.** Impose limit conditions on Čech diagrams and on hypercover diagrams, respectively. In either case the proof of Appendix G, Proposition G.2, applies.

## E.4 Pyknotic and condensed abelian groups

**Proposition E.4.1.** With the same compacta site and universe, the ordinary category of $0$-truncated pyknotic abelian groups is equivalent to the category of condensed abelian groups.

**Proof.** An abelian group object is set-valued algebraic data. If $F:\mathbf{CHaus}^{op}\to\mathbf{Ab}$ is a sheaf, forgetting to sets yields a condensed set and the group operations are sheaf morphisms. Conversely, a condensed abelian group is, by definition, a sheaf valued in abelian groups. From the anima-valued perspective, the discrete abelian group objects are precisely $0$-truncated grouplike $E_\infty$-objects, equivalent to ordinary abelian groups.

## E.5 The condensed homotopy type

A condensed anima is a homotopy object with compact Hausdorff parameters, expressed as a hypercomplete sheaf

$$
X:\mathbf{CHaus}^{op}\to\mathcal S.
$$

A condensed set gives a condensed anima with discrete values. Another source is the condensed homotopy type of a scheme. In *The condensed homotopy type of a scheme*, Proposition 3.38, Haine, Holzschuh, Lara, Mair, Martini, and Wolf prove that for a quasicompact quasiseparated scheme $X$, its condensed homotopy type $\Pi_\infty^{\mathrm{cond}}(X)$ is equivalent to the groupoid completion of $\operatorname{Gal}(X)$ in the condensed category.

**External Example E.5.1 (The condensed fundamental group of the complex affine line).** Take $X=\mathbb A^1_{\mathbb C}$ and a geometric point $\bar x$. The proof of Corollary 7.8 gives a surjection from $\pi_1^{\mathrm{cond}}(X,\bar x)(*)$ onto the group

$$
\left(\prod_{a\in\mathbb C}\widehat{\mathbb Z}\right)
\bigg/\left(\bigoplus_{a\in\mathbb C}\widehat{\mathbb Z}\right).
$$

The tuple of all $1$s has infinite support, so its class in the quotient is nonzero. This detects a nontrivial condensed fundamental group. Theorem 8.17 of the same paper further proves that, for a quasicompact quasiseparated scheme with finitely many irreducible components, the Noohi completion of its condensed fundamental group recovers the Bhatt–Scholze pro-étale fundamental group. The first result computes the value of a condensed object at the point. The second applies a completion functor to a condensed group. See the [sources](SOURCES.md) for the inputs to both computations.

## E.6 Two uses of the same Galois category

Haine et al. groupoid-complete $\operatorname{Gal}(X)$ to get the condensed homotopy type of a scheme. Wolf studies continuous representations of $\operatorname{Gal}(X)$ in pyknotic spaces and thereby identifies the hypercomplete pro-étale $\infty$-topos of $X$. [Chapter 7, Theorem 7.6.1](07_pro_etale_and_condensed.md) gives the assumptions and reference. For linear coefficients, see the stabilization of the equivalence in Chapter 8.

## Exercises

[Solutions to Appendix E](SOLUTIONS.md#appendix-e)

**Exercise E.1.** Fix the same compact Hausdorff test site and universe. Prove that the category of pyknotic anima with objectwise $0$-truncated values is equivalent to the category of set-valued condensed sheaves.

**Exercise E.2.** For the cover in Section E.2, write the augmentation target and levels $0,1,2,3$ of its Čech nerve. Write the spaces obtained by applying $F$ and identify which maps induce the cofaces and codegeneracies.

**Exercise E.3.** Explain why $\operatorname{Shv}(\mathbf{CHaus},\operatorname{Sp})$ is stable.

**Exercise E.4.** Compare the definitions of a condensed abelian group and a $0$-truncated pyknotic abelian group.
