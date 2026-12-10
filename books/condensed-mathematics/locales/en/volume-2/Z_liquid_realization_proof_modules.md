# Appendix Z. Classical Spaces and Their Liquid Objects

## Z.0 Purpose

The operation sometimes called liquid realization has three distinct parts.

1. The construction of $E\mapsto\underline E$ in this book.
2. An external theorem testing whether $\underline E$ is $p$-liquid.
3. Local profinite lifting, used here to test preservation of short exact sequences and cohomology.

This specifies the domain and the object constructed, without adding a separate operation $\mathcal T_p$ or a separate object
$E_{\mathrm{liq}}$.

## Z.1 Condensation of Topological Vector Spaces

Let $E$ be a $\mathcal U$-small Hausdorff real topological vector space and define

$$
\underline E(S)=\operatorname{Cont}(S,E),
\qquad S\in\mathbf{CHaus}_\kappa.
$$

**Proposition Z.1.** The object $\underline E$ is a condensed $\underline{\mathbb R}$-module, and a continuous linear map $u:E\to F$ induces a condensed linear map
$\underline u:\underline E\to\underline F$.

**Proof.** For a finite jointly surjective cover $q:\coprod_iS_i\to S$, the map $q$ is a quotient map. Compatible continuous maps $S_i\to E$ glue to a continuous map constant on the fibers of $q$. This descends uniquely to a continuous map $S\to E$. The empty cover gives $\operatorname{Cont}(\varnothing,E)=*$. Addition and scalar multiplication are pointwise. Postcomposition by a continuous linear map gives the natural transformation. ∎

**Limit Z.2.** Proposition Z.1 constructs a condensed module. It is $p$-liquid only if it meets the Hom extension condition. Recovering a continuous map from an arbitrary condensed morphism also requires $E$ to be $\kappa$-compactly generated.

## Z.2 The Liquid Criterion

Fix $0<p\le1$.

**External Input Theorem Z.3 (CS26).** The condensation of a $p$-Banach space is $p$-liquid. Inverse limits preserve $p$-liquidity. Thus for every $0<p\le1$ the condensation of any real Fréchet space is $p$-liquid.

**Source and scope.** CS26, Theorem 2.14, Lemma 2.16, and the following corollary on inverse limits. These results test the objects. The next section handles exactness.

**Definition Z.4.** For the objects of Z.3, write

$$
\mathcal L_p(E):=\underline E\in\mathbf{Liquid}_p.
$$

This is the definition of the notation.

## Z.3 Epimorphisms and Local Lifting

**Definition Z.5.** Use the $\kappa$-condensed-effectiveness of Definition 5.8. Call a continuous linear surjection $q:E\twoheadrightarrow F$ condensed-effective if every continuous parameter family on a profinite test object lifts continuously to $E$ after a finite jointly surjective cover.

**Proposition Z.6.** The map $\underline q:\underline E\to\underline F$ is an epimorphism of condensed sets, and hence of condensed abelian groups, exactly when $q$ is condensed-effective.

**Proof.** A morphism of sheaves is an epimorphism exactly when every target section locally comes from a source section. Writing the site object as $S$ and the section as a continuous map $S\to F$ gives the condition of Z.5. Passing from $\mathbf{CHaus}_\kappa$ to $\mathbf{ProFin}_\kappa$ uses the site comparison in Volume I, Chapter 5, and the existence of extremally disconnected covers at the same size level in Appendix A.3. These results justify checking profinite test objects alone. ∎

**Corollary Z.7 (Continuous sections).** If $q$ has a continuous section, linear or not, then $q$ is condensed-effective. If in a short exact sequence of topological vector spaces

$$
0\to E'\to E\xrightarrow{q}E''\to0
$$

the map $E'\cong\ker q$ is a homeomorphism onto its image and $q$ has a continuous section, condensation gives an exact sequence. A linear section splits this sequence in condensed abelian groups.

**Proof.** Compose the section with any $f:S\to E''$ to get a global lift. This gives an epimorphism by Z.6. Condensation preserves kernels, so the sequence is exact. A continuous section in general gives a morphism of condensed sets. If it is linear, it induces a condensed linear right inverse and gives a split exact sequence. ∎

**Remark Z.8 (Surjections of Fréchet spaces).** When a continuous linear surjection has Fréchet source and target, Chapter 5, Proposition 5.10 and Corollary 5.11, lift every profinite parameter family on its original test object. Continuous sections from the Hodge and Green operators give lifts directly.

## Z.4 Cohomology of Complexes with Closed Range

Let $E^\bullet$ be a Fréchet complex and write

$$
B^q=\operatorname{im}d^{q-1},\qquad
Z^q=\ker d^q,\qquad
H^q_{\mathrm{top}}=Z^q/B^q.
$$

**Proposition Z.9.** If $B^q$ is closed in $Z^q$, then $H^q_{\mathrm{top}}$ is Hausdorff Fréchet.

**Proof.** The space $Z^q$ is a closed subspace of a Fréchet space. The quotient of a Fréchet space by a closed subspace is Hausdorff, complete, and metrizable. ∎

**Definition Z.10.** Under Z.9, the complex $E^\bullet$ is condensed-strict in degree $q$ if

$$
E^{q-1}\twoheadrightarrow B^q,
\qquad
Z^q\twoheadrightarrow H^q_{\mathrm{top}}
$$

are both condensed-effective.

**Theorem Z.11 (Cohomology comparison).** If $B^q$ of $E^\bullet$ is closed in $Z^q$ in degree $q$, the complex is condensed-strict in that degree, and

$$
H^q(\mathcal L_p(E^\bullet))
\cong
\mathcal L_p(H^q_{\mathrm{top}}(E^\bullet)).
$$

**Proof.** By Z.9 and Z.8, both surjections of Definition Z.10 are condensed-effective. The construction of Z.1 preserves finite limits at each test object, so $\ker\underline d^q=\underline{Z^q}$. The first effective surjection and Z.6 show $\operatorname{im}\underline d^{q-1}=\underline{B^q}$. The second effective surjection gives

$$
\operatorname{coker}(\underline{B^q}\to\underline{Z^q})
=\underline{H^q_{\mathrm{top}}}.
$$

The quotient of the kernel by the image in the heart gives the displayed isomorphism. Theorem Z.3 places all objects in the full abelian subcategory $\mathbf{Liquid}_p$, so the computation can be made there or in $\mathbf{CondAb}$. ∎

## Z.5 Finite Dimension and Fredholmness

**Proposition Z.12.** A finite-dimensional real vector space $V$ satisfies

$$
\mathcal L_p(V)\cong\underline{\mathbb R}^{\oplus\dim V},
$$

and is a perfect liquid object.

**Proof.** Choose $V\cong\mathbb R^n$. Condensation preserves finite products, which in an abelian category are finite coproducts. The liquid unit is perfect, and finite coproducts preserve perfectness. ∎

**Corollary Z.13.** Suppose $E^\bullet$ has closed $B^q$ in degree $q$ and $H^q_{\mathrm{top}}(E^\bullet)$ is finite-dimensional. Then
$H^q(\mathcal L_p(E^\bullet))$ perfect.

**Proof.** Combine Z.11 and Z.12. ∎

## Z.6 The Dolbeault Application

**External Input Theorem Z.14 (Dolbeault–Hodge).** For a compact complex manifold $X$ and holomorphic vector bundle $E$, the Dolbeault Fréchet complex

$$
\Gamma(X,\mathcal A^{0,\bullet}(E)),\bar\partial
$$

has continuous Green operators and Hodge projections, giving a continuous decomposition into exact, coexact, and harmonic terms. The harmonic spaces are finite-dimensional and compute sheaf cohomology $H^q(X,E)$.

**Proof scope.** Parametrices, elliptic and regularity estimates, and the Dolbeault lemma belong to Input D.8. This appendix uses the continuous splittings and the identification of cohomology.

**Theorem Z.15 (Liquid Dolbeault cohomology).** Under Z.14, the Dolbeault complex is condensed-strict in each degree, and

$$
H^q\!\left(\mathcal L_p
\Gamma(X,\mathcal A^{0,\bullet}(E))\right)
\cong
\mathcal L_p(H^q(X,E))
$$

is a perfect liquid object.

**Proof.** The topological direct sum in Z.14 gives closed range. Apply Z.11, the identification with classical cohomology in Z.14, and Z.12. ∎

## Z.7 Summary

**Conclusion Z.16.** The $p$-liquid theorem tests the objects. Cohomology comparison for a Fréchet complex with closed range uses the local lifting criterion and the Fréchet lifting theorem of Chapter 5. In the Dolbeault case, closed range, identification with classical cohomology, and finiteness come from Hodge theory.

## Exercises

1. Prove Z.6.
2. Give a surjection with a continuous nonlinear section but no continuous linear section, and check that the first assertion of Z.7 still applies.
3. In Theorem Z.11, identify where the two effective surjections control the image and the cokernel, respectively.
4. Which two operators of Z.14 establish condensed strictness?
