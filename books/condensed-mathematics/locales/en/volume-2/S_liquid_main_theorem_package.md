# Appendix S. The Main Structure Results for Liquid Objects

## S.0 Purpose

This appendix collects the results for liquid objects. A classical space is first condensed, and an external theorem determines when it is $p$-liquid. Exactness and comparison for Fréchet complexes with closed range follow from the lifting theorem for open surjections in Chapter 5.

## S.1 Input Theorems and Liquid Objects

Fix $0<p\le1$.

**External Input Theorem S.1 (The $p$-liquid analytic ring).** The theory of measures $(\underline{\mathbb R},\mathcal M_{<p})$ is an analytic ring. Its category of analytic modules is equivalent to $\mathbf{Liquid}_p$, with fully faithful embedding

$$
D(\mathbf{Liquid}_p)\hookrightarrow D(\mathbf{CondAb}).
$$

The essential image is detected on cohomology objects. Liquidification and the liquid tensor product exist.

**Source and scope.** S26, Theorem 7.11, and CS26, Theorem 3.11. The construction of $\mathcal M_{<p}$ and the proof of the analytic axiom are external.

**Definition S.2.** A condensed abelian group $V$ is $p$-liquid if for every $f:\underline S\to V$ the map $S\in\mathbf{ProFin}_\kappa$ extends uniquely to

$$
\mathcal M_{<p}[S]\longrightarrow V.
$$

By S.1 the condition gives $V$ a unique condensed $\mathbb R$-module structure and is equivalent to the analytic-module Hom criterion.

## S.2 Condensation of Classical Spaces

**External Input Theorem S.3 (Banach and Fréchet spaces give liquid objects).** The condensation $\underline E$ of a $p$-Banach space is $p$-liquid. Inverse limits preserve $p$-liquidity. Thus the condensation of any real Fréchet space is $p$-liquid for every $0<p\le1$.

**Source and scope.** CS26, Theorem 2.14, Lemma 2.16, and the corollary on inverse limits test the objects. Corollary 5.11 compares Fréchet cokernels.

**Definition S.4 (Realization notation).** For the classical spaces above, define

$$
\mathcal L_p(E):=\underline E,
\qquad
\underline E(S)=\operatorname{Cont}(S,E).
$$

This operation is condensation. Continuous linear maps induce liquid morphisms on each test object.

**Limit S.5 (Four distinct types).** Distinguish the following for the same underlying vector space.

1. The abstract vector space.
2. The topological Banach or Fréchet space $E$.
3. The condensed module $\underline E$.
4. The additional property $\underline E\in\mathbf{Liquid}_p$.

Theorem S.3 supplies the last property in the Banach and Fréchet cases.

## S.3 Finite-Dimensional Objects

**Proposition S.6.** If $V$ is a real vector space of dimension $n$, then

$$
\mathcal L_p(V)\cong\underline{\mathbb R}^{\oplus n}.
$$

and it is compact, dualizable, and perfect.

**Proof.** Choose a linear isomorphism $V\cong\mathbb R^n$. Such an isomorphism between finite-dimensional Hausdorff vector spaces is automatically a homeomorphism. Condensation preserves finite products on each test object, and finite products coincide with finite coproducts in an abelian category. Taking $S=*$ in Theorem 5.3 gives the compact projective object $\mathcal M_{<p}[*]\cong\underline{\mathbb R}$, also the liquid tensor unit. The unit is dualizable and finite direct sums of it are perfect. All the listed properties are closed under finite direct sums. ∎

## S.4 Fréchet Complexes and Strictness

Let

$$
E^\bullet:\cdots\to E^{q-1}\xrightarrow{d^{q-1}}E^q
\xrightarrow{d^q}E^{q+1}\to\cdots
$$

be a Fréchet complex, and write

$$
B^q=\operatorname{im}d^{q-1},\quad
Z^q=\ker d^q,\quad
H^q_{\mathrm{top}}=Z^q/B^q.
$$

**Definition S.7.** The complex has **closed range** in degree $q$ if $B^q$ is closed in $Z^q$. It is **condensed-strict** in degree $q$ if in addition the two surjections

$$
E^{q-1}\twoheadrightarrow B^q,
\qquad
Z^q\twoheadrightarrow H^q_{\mathrm{top}}
$$

satisfy the local profinite lifting condition of Chapter 5, Definition 5.8.

**Proposition S.8.** If a Fréchet complex has closed range in degree $q$, then $H^q_{\mathrm{top}}$ is Hausdorff Fréchet, the complex is condensed-strict in that degree, and

$$
H^q(\mathcal L_p(E^\bullet))
\cong
\mathcal L_p(H^q_{\mathrm{top}}(E^\bullet)).
$$

**Proof.** Proposition P.9 proves strictness using the Fréchet open mapping theorem and profinite lifting. It identifies the liquid image as $\underline{B^q}$ and the corresponding liquid cokernel as $\underline{H^q_{\mathrm{top}}}$. Taking that cokernel of the inclusion into the kernel gives the claim. ∎

**Remark S.9.** Closed range makes $B^q$ and $Z^q/B^q$ Fréchet, so Corollary 5.11 applies to the two surjections of Definition S.7. If continuous sections are available, composing with them also gives lifts.

## S.5 Fredholm and Dolbeault Complexes

**Definition S.10.** A Fréchet complex is Fredholm if it has closed range in every degree and all $H^q_{\mathrm{top}}$ are finite-dimensional.

**Corollary S.11.** If $E^\bullet$ is a Fredholm Fréchet complex, then

$$
H^q(\mathcal L_p(E^\bullet))
$$

is a perfect liquid object.

**Proof.** S.8 identifies it with the condensation of a finite-dimensional topological vector space. Apply S.6. ∎

**External Input Theorem S.12 (Dolbeault–Hodge input).** Let $X$ be a compact complex manifold and $E$ a holomorphic vector bundle. The Dolbeault Fréchet complex

$$
\Gamma(X,\mathcal A^{0,\bullet}(E)),\bar\partial
$$

has continuous Green operators and Hodge projections. All images are closed. The harmonic spaces are finite-dimensional and isomorphic to sheaf cohomology $H^q(X,E)$. The exact, coexact, and harmonic decomposition splits continuously in the smooth Fréchet topology.

**Source and scope.** This is the classical elliptic Hodge–Fredholm and Dolbeault input D.8. Parametrices and regularity estimates are external.

**Theorem S.13 (Liquid cohomology of the Dolbeault complex).** Under S.12, each term of the Dolbeault complex is $p$-liquid, the complex is condensed-strict in every degree, and

$$
H^q\!\left(\mathcal L_p
\Gamma(X,\mathcal A^{0,\bullet}(E))\right)
\cong
\mathcal L_p(H^q(X,E)).
$$

Both sides are perfect liquid objects.

**Proof.** Each term is Fréchet, hence $p$-liquid by S.3. Closed range in S.12 lets us apply S.8 to obtain strictness and the comparison isomorphism. S.12 also gives $H^q_{\mathrm{top}}\cong H^q(X,E)$. Finally, S.6 gives perfectness. ∎

## S.6 Summary of the Structure Theorems

**Theorem S.14 (Liquid structure).** Given S.1, S.3, and S.12, Volume II establishes the following results.

1. The definition and analytic category of $p$-liquid objects, and their derived Hom.
2. The liquid property for Banach and Fréchet spaces.
3. Realization by condensation as in $\mathcal L_p(E)=\underline E$.
4. The local profinite lifting criterion for exactness.
5. Cohomology comparison for Fréchet complexes with closed range.
6. Perfect liquid cohomology in the Dolbeault–Hodge case.

**Proof.** S.1–S.6 give the objects and categories. S.7–S.9 use the Fréchet lifting theorem of Chapter 5 for cohomology comparison. S.10–S.13 use the closed range and finiteness supplied by Hodge theory. ∎

## Exercises

1. Prove S.6 and identify the part of Theorem 5.3 that gives compactness.
2. Expand the argument of Appendix P.9 to prove the cohomology isomorphism of S.8.
3. Give an operator with nonclosed image and identify the first step of S.8 that fails.
4. Explain why a continuous splitting verifies both local lifting conditions in Definition S.7.
