# Appendix Z: Elliptic Complexes and the Hodge Theorem

## Z.0 Aim

Coherent cohomology finiteness and Serre duality both use elliptic regularity, Fredholmness, and Hodge decomposition. We state the relevant inputs and show that they imply finite-dimensional cohomology.

The construction of a pseudodifferential parametrix is an input from elliptic analysis. The argument here starts from the resulting parametrix or Fredholm theorem.

## Z.1 Hilbert Complexes

Let

$$
0\to H^0\xrightarrow{d_0}H^1\xrightarrow{d_1}\cdots\xrightarrow{d_{m-1}}H^m\to0
$$

be a complex of closed densely defined linear operators on Hilbert spaces, with $d_{q+1}d_q=0$. Define the cohomology

$$
\mathcal H^q_d=\ker d_q/\operatorname{im}d_{q-1}.
$$

Suppose each $d_q$ has Hilbert adjoint $d_q^\ast$. Define the Laplacian

$$
\Delta_q=d_{q-1}d_{q-1}^\ast+d_q^\ast d_q.
$$

**Lemma Z.1.** We have

$$
\ker\Delta_q=\ker d_q\cap\ker d_{q-1}^\ast.
$$

**Proof.** If $\Delta_q u=0$, then

$$
0=\langle\Delta_q u,u\rangle
=
\|d_q u\|^2+\|d_{q-1}^\ast u\|^2.
$$

so $d_q u=0$ and $d_{q-1}^\ast u=0$. Conversely, substitute those two equations in the definition.

## Z.2 The Elliptic Input

**Input theorem Z.2 (elliptic Fredholm–Hodge theorem).** Let $X$ be a compact smooth manifold without boundary and let $E^\bullet$ be a complex of finite-rank smooth vector bundles,

$$
\Gamma(E^0)\xrightarrow{D_0}\Gamma(E^1)\to\cdots\to\Gamma(E^m),
$$

with elliptic differential operator complex $D^\bullet$. Upon Sobolev completion the Laplacian

$$
\Delta_q=D_{q-1}D_{q-1}^\ast+D_q^\ast D_q
$$

has the following properties.

1. Its kernel $\ker\Delta_q$ is finite-dimensional and consists of smooth sections.
2. The image $\operatorname{im}D_{q-1}$ is closed.
3. There is an orthogonal decomposition
   $$
   H^q=\operatorname{im}D_{q-1}
   \oplus
   \ker\Delta_q
   \oplus
   \operatorname{im}D_q^\ast
   $$

## Z.3 The Formal Consequence of the Hodge Theorem

**Theorem Z.3.** Under the hypotheses of Z.2, the natural map

$$
\ker\Delta_q\to
\ker D_q/\operatorname{im}D_{q-1}
$$

is an isomorphism. In particular, cohomology is finite-dimensional.

**Proof.** If $h\in\ker\Delta_q$, Lemma Z.1 gives $D_qh=0$, so $h$ defines a cohomology class.

For injectivity, suppose $h=D_{q-1}v$ and $h\in\ker D_{q-1}^\ast$. Then

$$
\|h\|^2=\langle h,D_{q-1}v\rangle
=
\langle D_{q-1}^\ast h,v\rangle=0.
$$

and hence $h=0$.

For surjectivity, take $u\in\ker D_q$. For every $b\in\operatorname{Dom}D_q^\ast$, adjointness gives $\langle u,D_q^\ast b\rangle=\langle D_qu,b\rangle=0$. Thus the $\operatorname{im}D_q^\ast$ component of $u$ vanishes in the decomposition of Z.2. We have $u=D_{q-1}a+h$, so $h$ represents the quotient class.

## Z.4 The Dolbeault Complex

Let $X$ be a compact complex manifold and let $E$ be a Hermitian holomorphic vector bundle. Its Dolbeault complex

$$
\Gamma(X,\mathcal A^{0,0}(E))
\xrightarrow{\bar\partial}
\Gamma(X,\mathcal A^{0,1}(E))
\to\cdots
$$

is elliptic.

**Input theorem Z.4 (Dolbeault ellipticity).** The Dolbeault Laplacian

$$
\Delta_{\bar\partial}
=
\bar\partial\bar\partial^\ast+\bar\partial^\ast\bar\partial
$$

satisfies the Fredholm–Hodge input of Z.2.

**Corollary Z.5.** For a compact complex manifold $X$ and holomorphic vector bundle $E$,

$$
H^q(X,\mathcal O(E))
\cong
\ker\Delta_{\bar\partial,q}
$$

and the left side is finite-dimensional.

**Proof.** The Dolbeault resolution identifies sheaf cohomology with smooth Dolbeault cohomology. The Green operator argument of Proposition 4.2 gives smooth harmonic representatives: for a smooth closed form $\alpha$, the identity $\alpha-P_q\alpha=\bar\partial(\bar\partial^\ast G_q\alpha)$ has a smooth preimage in parentheses. By Z.2 and Z.4, the harmonic space is finite-dimensional and Sobolev harmonic vectors are smooth sections.

## Z.5 Passage to the Condensed or Analytic Category

Corollary Z.5 is a classical finite-dimensional vector space statement. Its condensed or analytic counterpart requires the following checks.

1. Condensation of the Sobolev or Fréchet spaces and their liquid structure.
2. Continuity of $\bar\partial$, $\bar\partial^\ast$, and the Green operator.
3. The image of the harmonic projection carries its usual Euclidean topology and corresponds to a finite free coefficient module in the target category.
4. Compatibility of the Hodge decomposition with comparison of derived global sections.

These checks concern the additional structures in the target category.

## Exercises

[Solutions for Appendix Z](../SOLUTIONS.md#appendix-z).

1. Prove the reverse inclusion in Lemma Z.1.
2. Prove Z.3 directly for a finite-dimensional Hilbert complex.
3. Explain why closedness of $\operatorname{im}D_{q-1}$ is needed for cohomology to be Hausdorff.
4. Explain how Z.5 combines with the finiteness propagation of Appendix X.
