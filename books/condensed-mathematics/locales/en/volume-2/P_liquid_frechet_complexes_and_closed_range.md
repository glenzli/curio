# Appendix P. Liquid Objects, Fréchet Complexes, and Closed Range

## P.0 Purpose

Volume III uses Dolbeault complexes, elliptic operators, and Hodge theory. Their classical terms and morphisms are Fréchet spaces and continuous linear operators. To use them in condensed mathematics we must specify how they enter liquid or analytic module categories. We address two questions.

1. When does a Fréchet complex have Hausdorff cohomology?
2. What is needed to compare liquid realization with classical Fréchet cohomology?

## P.1 Fréchet Complexes

Let

$$
E^\bullet:\quad
E^0\xrightarrow{d^0}E^1\xrightarrow{d^1}E^2\to\cdots
$$

be a complex of Fréchet spaces and continuous linear maps.

**Definition P.1.** The topological cohomology in degree $q$ is

$$
H^q_{\mathrm{top}}(E^\bullet)
=
\ker d^q/\operatorname{im}d^{q-1}
$$

with its quotient topology. If $\operatorname{im}d^{q-1}$ is closed in $\ker d^q$, the quotient is Fréchet.

**Proposition P.2 (Closed image gives Hausdorff cohomology).** If $\operatorname{im}d^{q-1}\subset\ker d^q$ is closed, then $H^q_{\mathrm{top}}(E^\bullet)$ is a Hausdorff Fréchet space.

**Proof.** The space $\ker d^q$ is a closed subspace of the Fréchet space $E^q$, so it is Fréchet. The quotient by a closed subspace is again Hausdorff Fréchet. ∎

**Limit P.3.** When the image is not closed, the algebraic quotient still exists, but its quotient topology is non-Hausdorff. The classical formulations of continuous duality, Fredholmness, and Hodge decomposition do not apply to this quotient.

## P.2 Finiteness for Fredholm Complexes

**Definition P.4.** A Fréchet complex $E^\bullet$ is Fredholm in degree $q$ if $\operatorname{im}d^{q-1}$ is closed and

$$
\dim_\mathbb C H^q_{\mathrm{top}}(E^\bullet)<\infty.
$$

**External Input Theorem P.5 (Elliptic Fréchet complexes).** Equip a finite-order elliptic differential complex on a compact smooth manifold without boundary with Hermitian or Riemannian metrics. Its complex of global smooth sections has closed image and finite-dimensional cohomology in every degree. The Green operator and orthogonal projections are continuous in the smooth Fréchet topology and give the topological direct sum

$$
E^q=\operatorname{im}d^{q-1}\oplus\mathcal H^q\oplus\operatorname{im}(d^q)^\ast.
$$

In particular, $\ker d^q=\operatorname{im}d^{q-1}\oplus\mathcal H^q$, and both $E^{q-1}\twoheadrightarrow\operatorname{im}d^{q-1}$ and $\ker d^q\twoheadrightarrow\mathcal H^q$ have continuous linear sections.

**Source and scope.** Parametrices, elliptic regularity, continuity of the Green operator, and Hodge decomposition are classical inputs recorded in D.8. Proposition P.6 gives their formal consequences.

**Proposition P.6 (Hodge decomposition implies Fredholmness).** If the decomposition of P.5 holds and $\mathcal H^q$ is finite-dimensional, then $E^\bullet$ is Fredholm in degree $q$ and

$$
H^q_{\mathrm{top}}(E^\bullet)\cong\mathcal H^q.
$$

**Proof.** P.5 gives the topological direct sum $\ker d^q=\operatorname{im}d^{q-1}\oplus\mathcal H^q$. Its first summand is closed. The quotient map restricts to a continuous linear bijection on $\mathcal H^q$, with inverse induced by the continuous Hodge projection. Thus $H^q_{\mathrm{top}}(E^\bullet)\cong\mathcal H^q$. Finiteness of the latter makes the complex Fredholm in this degree. ∎

## P.3 Condensation, Liquid Objects, and Strictness

Fix $0<p\le1$. For a Fréchet space $E$ define

$$
\mathcal L_p(E):=\underline E,
\qquad
\underline E(S)=\operatorname{Cont}(S,E).
$$

**External Input Theorem P.7 (Fréchet spaces give liquid objects).** For a real Fréchet space, $\underline E$ is $p$-liquid. Continuous linear maps induce liquid morphisms.

**Source and scope.** This uses Chapter 5, Theorem 5.5 and Corollary 5.6, following CS26, Theorem 2.14, Lemma 2.16, and inverse-limit stability. The operation $\mathcal L_p(E)$ here is condensation. Exactness for Fréchet short exact sequences follows from Chapter 5, Corollary 5.11.

Write

$$
B^q=\operatorname{im}d^{q-1},\qquad
Z^q=\ker d^q,\qquad
H^q_{\mathrm{top}}=Z^q/B^q.
$$

**Definition P.8 (Condensed strictness in degree $q$).** Assume $B^q$ is closed. The complex $E^\bullet$ is condensed-strict in degree $q$ if the two continuous surjections

$$
E^{q-1}\twoheadrightarrow B^q,
\qquad
Z^q\twoheadrightarrow H^q_{\mathrm{top}}
$$

are both $\kappa$-condensed-effective in the sense of Chapter 5, Definition 5.8. Continuous sections of both maps suffice.

**Proposition P.9 (Cohomology comparison for a complex with closed range).** If $B^q$ of a Fréchet complex $E^\bullet$ is closed in degree $q$, the complex is condensed-strict in degree $q$ and there is a natural isomorphism in $\mathbf{Liquid}_p$

$$
H^q(\mathcal L_p(E^\bullet))
\cong
\mathcal L_p(H^q_{\mathrm{top}}(E^\bullet)).
$$

**Proof.** Both $B^q$ and $Z^q$ are closed subspaces of Fréchet spaces, and $Z^q/B^q$ is Fréchet. By Corollary 5.11 the two continuous surjections in Definition P.8 are condensed-effective. Condensation preserves kernels on each test object, so

$$
\ker(\underline d^q)=\underline{Z^q}.
$$

The first condensed-effective surjection makes $\underline{E^{q-1}}\twoheadrightarrow\underline{B^q}$ an epimorphism of sheaves. The subsequent map $\underline{B^q}\hookrightarrow\underline{Z^q}$ is monic, so $\operatorname{im}(\underline d^{q-1})=\underline{B^q}$. The second effective surjection gives, by Chapter 5, Proposition 5.9, the short exact sequence

$$
0\to\underline{B^q}\to\underline{Z^q}
\to\underline{H^q_{\mathrm{top}}}\to0.
$$

Thus the kernel modulo the image for the standard $t$-structure of the derived category is $\underline{H^q_{\mathrm{top}}}$. By P.7 these objects and maps belong to the full abelian subcategory $\mathbf{Liquid}_p$, where the isomorphism also holds. ∎

**Corollary P.10 (Finite-dimensional cohomology).** Under the hypotheses of P.9, if $H^q_{\mathrm{top}}(E^\bullet)$ is finite-dimensional, both sides of the comparison are perfect liquid objects.

**Proof.** The condensation of a finite-dimensional real space is a finite direct sum of the liquid unit $\underline{\mathbb R}$. A finite direct sum of copies of the unit is dualizable and perfect. When the complex has a complex structure, multiplication by $i$ gives an internal endomorphism of the real liquid object satisfying $i^2=-1$. ∎

## P.4 Type Checks for the Dolbeault Complex

For a compact complex manifold $X$ with holomorphic vector bundle $E$, record the following data.

1. The Fréchet topology on $\Gamma(X,\mathcal A^{0,q}(E))$.
2. Continuity and complex linearity of $\bar\partial$.
3. The closed image, finite-dimensional harmonic space, and continuous Green operators supplied by the elliptic Hodge input P.5.
4. Strictness in Definition P.8 from closed range and P.9. The continuous sections in P.5 also give lifts directly.
5. The cohomology comparison P.9 and perfectness P.10. The complex structure survives as a liquid internal endomorphism.

**Remark P.11.** Proposition P.9 obtains lifting from closed range by the Fréchet open mapping theorem and completeness. For general topological vector spaces the local lifting criterion of Proposition 5.9 must be checked for the particular quotient map.

## Exercises

1. Prove that the quotient of a Fréchet space by a closed subspace is Fréchet.
2. Deduce Proposition P.6 step by step from the topological direct sum in P.5.
3. Give a continuous linear map with nonclosed image whose quotient is non-Hausdorff.
4. For the Dolbeault complex of a compact Riemann surface, list the five items of §P.4 and give a continuous section for each of the two surjections in Definition P.8.
