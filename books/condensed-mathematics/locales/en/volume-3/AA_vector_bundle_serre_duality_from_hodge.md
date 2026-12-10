# Appendix AA: Serre Duality for Vector Bundles from Hodge Theory

## AA.0 Aim

Perfection of the pairing is the substantive part of general Serre duality. Appendix J gives the chain-level pairing and its derived formulation, and Appendix T proves the line bundle case on $\mathbb P^n$. This appendix gives the structure of the classical Hodge-theoretic proof for vector bundles.

Let $X$ be a compact Hermitian complex manifold with $\dim_{\mathbb C}X=n$, and let $E$ be a holomorphic vector bundle with a Hermitian metric. The aim is to obtain the perfect pairing

$$
H^q(X,\mathcal O(E))
\times
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X))
\to
\mathbb C.
$$

## AA.1 The Dolbeault Pairing

The Dolbeault complexes give

$$
H^q(X,\mathcal O(E))
\cong
H^q(\Gamma\mathcal A^{0,\bullet}(E),\bar\partial).
$$

and

$$
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X))
\cong
H^{n-q}(\Gamma\mathcal A^{0,\bullet}(E^\vee\otimes\omega_X),\bar\partial).
$$

For

$$
\alpha\in\mathcal A^{0,q}(E),
\qquad
\beta\in\mathcal A^{0,n-q}(E^\vee\otimes\omega_X),
$$

contraction $E\otimes E^\vee\to\mathcal O_X$ and wedge product give an $(n,n)$-form

$$
\langle\alpha,\beta\rangle.
$$

Define

$$
P(\alpha,\beta)=\int_X\langle\alpha,\beta\rangle.
$$

**Proposition AA.1.** The pairing $P$ descends to Dolbeault cohomology.

**Proof.** The Leibniz rule gives

$$
\bar\partial\langle\alpha,\beta\rangle
=
\langle\bar\partial\alpha,\beta\rangle
 +(-1)^q\langle\alpha,\bar\partial\beta\rangle.
$$

If $\alpha=\bar\partial\gamma$ and $\beta$ is closed, apply the Leibniz rule to $\langle\gamma,\beta\rangle$. This is an $(n,n-1)$-form $\eta$, so $\partial\eta=0$ and Stokes' theorem gives $\int_X\bar\partial\eta=\int_X d\eta=0$. If $\alpha$ is closed and $\beta$ is a boundary, apply the Leibniz rule and Stokes' theorem to the pairing with the second factor one degree lower. Thus the pairing of closed forms depends only on their cohomology classes.

## AA.2 The Hodge Star Input

**Input theorem AA.2 (Hodge star and Serre duality).** The Hermitian metrics give a conjugate-linear Hodge-star isomorphism

$$
\star_E:
\mathcal A^{0,q}(E)
\to
\mathcal A^{0,n-q}(E^\vee\otimes\omega_X)
$$

with the following properties.

1. The map $\star_E$ takes $\bar\partial$-harmonic $E$-valued $(0,q)$-forms isomorphically to harmonic $(0,n-q)$-forms valued in $E^\vee\otimes\omega_X$.
2. Fix the volume form, complex conjugation, and the order of wedge factors. One can then normalize $\star_E$ by a unit complex number depending only on $(n,q)$ so that for harmonic $\alpha$,
   $$
   \int_X\langle\alpha,\star_E\alpha\rangle
   =
   \|\alpha\|^2.
   $$

The theorem uses Hermitian linear algebra and compatibility of the Dolbeault Laplacian with the Hodge star.

## AA.3 Perfection

**Theorem AA.3 (Serre duality for vector bundles).** Under the input of AA.2, the pairing

$$
H^q(X,\mathcal O(E))
\times
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X))
\to
\mathbb C
$$

is perfect.

**Proof.** Appendix Z gives a unique harmonic representative for each cohomology class. The pairing can therefore be restricted to the finite-dimensional harmonic spaces

$$
\mathcal H^{0,q}(E)
\times
\mathcal H^{0,n-q}(E^\vee\otimes\omega_X).
$$

For $0\ne[\alpha]$ take its harmonic representative $\alpha\ne0$. By AA.2 the form $\star_E\alpha$ is in the second harmonic space and satisfies

$$
P(\alpha,\star_E\alpha)=\|\alpha\|^2\ne0.
$$

Thus the left kernel is zero, and the linear map from the first finite-dimensional space to the dual of the second is injective. The dimensions agree because $\star_E$ is a conjugate-linear isomorphism of the harmonic spaces. The injection is therefore an isomorphism. The same argument gives zero right kernel.

## AA.4 From Vector Bundles to Coherent Sheaves

If a coherent sheaf $\mathcal F$ admits a finite locally free resolution, the homological algebra of Appendix O extends vector bundle Serre duality to

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X[n])).
$$

In the absence of a global finite locally free resolution one uses a dualizing complex and the general theory of Grothendieck–Serre duality, which lies beyond this appendix.

## AA.5 Passage to the Condensed or Analytic Category

In condensed or analytic duality, each object in AA.3 also carries a topology or analytic structure. The categorical statement requires the following facts.

1. The harmonic projection is a morphism of analytic or liquid objects.
2. Finite-dimensional harmonic spaces with their usual Euclidean topology correspond to finite free $\underline{\mathbb C}$-modules. In general their condensations are not discrete.
3. The integration trace equals the counit of $f_!\dashv f^!$.
4. The Hodge star is compatible with analytic realization.

These are the structural questions for coherent duality in the setting of Clausen–Scholze.

## Exercises

1. Prove that the boundary term in Proposition AA.1 integrates to zero.
2. Fix a volume element at a point and use the wedge and contraction pairing of AA.2 to show that a nonzero vector pairs nontrivially with its Hodge dual.
3. Explain why finite dimensionality in AA.3 lets the injection become an isomorphism.
4. State the additional assumptions needed to pass from vector bundle Serre duality to coherent sheaf Serre duality.
