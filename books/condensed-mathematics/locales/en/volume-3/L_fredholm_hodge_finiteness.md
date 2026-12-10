# Appendix L: The Fredholm–Hodge Argument for Finiteness

## L.0 Aim

Chapter 4 uses elliptic regularity or Fredholmness to obtain finite-dimensional cohomology. We spell out the argument in steps.

1. Define the Laplacian and harmonic vectors of a Hilbert complex.
2. Identify cohomology with the harmonic space by Hodge decomposition.
3. Use the Fredholm or elliptic input to find a finite-dimensional harmonic space.
4. Conclude that Dolbeault cohomology is finite-dimensional.

Elliptic regularity, the closed-range theorem, and Fredholmness of elliptic operators are analytic inputs, including their underlying differential equation estimates.

## L.1 Hilbert Complexes

Let

$$
\cdots\to H^{q-1}\xrightarrow d H^q\xrightarrow d H^{q+1}\to\cdots
$$

be a complex of bounded or closed densely defined operators on Hilbert spaces, with $d^2=0$. Write $d^\ast$ for the Hilbert adjoint.

**Definition L.1.** The Laplacian in degree $q$ is

$$
\Delta_q=d_{q-1}d_{q-1}^\ast+d_q^\ast d_q.
$$

and the harmonic space is

$$
\mathcal H^q=\ker\Delta_q.
$$

**Lemma L.2.** If $x$ is in the domain of $\Delta_q$, then

$$
\langle\Delta_qx,x\rangle
=
\|d_qx\|^2+\|d_{q-1}^\ast x\|^2.
$$

and hence

$$
\mathcal H^q=\ker d_q\cap\ker d_{q-1}^\ast.
$$

**Proof.** The definition of the adjoint gives

$$
\langle d_{q-1}d_{q-1}^\ast x,x\rangle
=
\langle d_{q-1}^\ast x,d_{q-1}^\ast x\rangle,
$$

and

$$
\langle d_q^\ast d_qx,x\rangle
=
\langle d_qx,d_qx\rangle.
$$

Add the two identities. The sum of the two squared norms is zero precisely when both vanish.

## L.2 Consequences of Hodge Decomposition

**Input theorem L.3 (strong Hodge decomposition hypothesis).** Suppose $d_{q-1}$ and $d_q$ are closed densely defined operators, the consecutive composite is zero, the two relevant images are closed, and each $H^q$ admits the orthogonal decomposition

$$
H^q
=
\operatorname{im}d_{q-1}
\oplus
\mathcal H^q
\oplus
\operatorname{im}d_q^\ast.
$$

**Theorem L.4.** Under L.3, the natural map

$$
\mathcal H^q\to H^q_{\operatorname{coh}}
:=
\ker d_q/\operatorname{im}d_{q-1}
$$

is an isomorphism.

**Proof.** For injectivity, let $h\in\mathcal H^q$ be of the form $h=d_{q-1}y$. The orthogonal decomposition makes $\mathcal H^q$ orthogonal to $\operatorname{im}d_{q-1}$, so $h=0$.

For surjectivity, if $y\in\ker d_q$ and $v=d_q^*b\in\operatorname{im}d_q^*$, adjointness gives

$$
\langle y,v\rangle=\langle d_qy,b\rangle=0.
$$

Thus $\ker d_q\perp\operatorname{im}d_q^*$. Both $\operatorname{im}d_{q-1}$ and $\mathcal H^q$ are contained in $\ker d_q$. Intersect the orthogonal decomposition in L.3 with $\ker d_q$ to get

$$
\ker d_q=\operatorname{im}d_{q-1}\oplus\mathcal H^q.
$$

Each cocycle is therefore $d_{q-1}a+h$ with unique boundary and harmonic components. The class is represented by $h$, proving surjectivity. The argument uses only unbounded operator composites defined on their given domains.

**Corollary L.5.** If $\mathcal H^q$ is finite-dimensional, then $H^q_{\operatorname{coh}}$ is finite-dimensional.

**Proof.** They are isomorphic by Theorem L.4.

## L.3 The Fredholm Input

**Definition L.6.** A closed operator $T$ is Fredholm if $\ker T$ is finite-dimensional, $\operatorname{im}T$ is closed, and the cokernel is finite-dimensional.

**Input theorem L.7 (elliptic Fredholmness).** Let $T:\Gamma(M,E)\to\Gamma(M,F)$ be an elliptic differential operator of order $m$ on a compact smooth manifold without boundary. For any Sobolev order $s$, the continuous extension

$$
T:H^s(M,E)\to H^{s-m}(M,F)
$$

is Fredholm. In particular, the Dolbeault Laplacian

$$
\Delta_{\bar\partial,q}
$$

has finite-dimensional kernel, and the smooth harmonic forms agree with the Sobolev harmonic vectors.

**Corollary L.8.** On a compact complex manifold, the Dolbeault cohomology of a holomorphic vector bundle $E$,

$$
H^q(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial)
$$

is finite-dimensional.

**Proof.** Input L.7 gives the finite-dimensional harmonic space. To pass from the Hilbert complex back to the smooth complex, use the Green operator to choose smooth preimages for the boundary component of each closed smooth form. Proposition 4.2 proves the resulting isomorphism of smooth cohomology with the harmonic space.

## L.4 From Vector Bundles to Coherent Sheaves

For a general coherent analytic sheaf $\mathcal F$, a single vector bundle Dolbeault complex need not suffice. A common approach is the following.

1. Take finite free resolutions locally.
2. Use Cartan's Theorems A and B or analytic finite free resolutions to control passage from local to global.
3. Use spectral sequences or a finite resolution to extend finiteness from vector bundles to coherent sheaves.

**Input theorem L.9 (coherent finiteness).** This extension holds on compact complex spaces by Grauert finiteness.

**Consequence proved here.** Suppose $\mathcal F$ has a global finite vector bundle resolution

$$
0\to E_m\to\cdots\to E_0\to\mathcal F\to0,
$$

with $H^q(X,E_j)$ finite-dimensional for all $q,j$. Then every $H^q(X,\mathcal F)$ is finite-dimensional.

**Proof.** The resolution gives the finite filtration or hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E_{-p})
\Rightarrow
H^{p+q}(X,\mathcal F).
$$

Every $E_1^{p,q}$ is finite-dimensional, with only finitely many $p,q$ contributing. Every page is finite-dimensional, and finiteness of the limiting pieces yields finite-dimensional $H^n(X,\mathcal F)$.

## L.5 Condensed or Analytic Formulation

In condensed or analytic language, the conclusions have the following forms.

1. The terms of the Dolbeault complex are liquid vector spaces.
2. The operator $\bar\partial$ is a continuous linear morphism in the liquid category.
3. Fredholm–Hodge decomposition gives cohomology as a finite-dimensional object with its usual Euclidean topology. Condensing it gives a finite free module over the coefficients using that topology.
4. Finite-dimensional objects give basic examples of compact and dualizable objects in the analytic derived category.

**Scope.** The appendix derives finite-dimensional cohomology from the Fredholm–Hodge input. Elliptic regularity and the Clausen–Scholze liquid model are external inputs.

## Exercises

[Solutions for Appendix L](../SOLUTIONS.md#appendix-l-1).

**Exercise L.1.** Prove $\mathcal H^q=\ker d_q\cap\ker d_{q-1}^\ast$ in Lemma L.2.

**Exercise L.2.** In Theorem L.4, prove $\operatorname{im}d_q^*\perp\ker d_q$ and compute $\ker d_q$ directly from the strong Hodge decomposition.

**Exercise L.3.** Suppose $0\to E_1\to E_0\to\mathcal F\to0$ is a vector bundle resolution on a compact complex manifold $X$. Use Corollary L.8 and the long exact sequence to prove finite-dimensionality of the cohomology of $\mathcal F$.

**Exercise L.4.** Explain why compactness is needed in Input Theorem L.7.
