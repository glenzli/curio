# Appendix W: Regular Local Rings and Finite Resolutions of Coherent Sheaves

## W.0 Aim

Serre duality, finiteness, and Riemann–Roch for general coherent sheaves all need ways to relate coherent sheaves to vector bundles or locally free sheaves. We give the needed local algebra.

1. The local ring of a complex manifold is regular.
2. Finite modules over regular local rings admit finite free resolutions.
3. A coherent sheaf has a finite locally free resolution near each point.
4. Sheaf Hom and Ext admit local computations from those resolutions.

Hilbert syzygy, Auslander–Buchsbaum, and regularity of analytic local rings are commutative algebra inputs. We prove how these inputs give the indicated statements about sheaves.

## W.1 Regular Local Rings

**Definition W.1.** A Noetherian local ring $(R,\mathfrak m,k)$ is regular if

$$
\dim_k\mathfrak m/\mathfrak m^2=\dim R.
$$

**Input theorem W.2 (regularity of complex manifold local rings).** If $X$ is a complex manifold of dimension $n$ and $x\in X$, then the local ring

$$
\mathcal O_{X,x}
$$

is a regular Noetherian local ring of dimension $n$.

In a coordinate neighborhood it identifies with the convergent power series ring

$$
\mathbb C\{z_1,\ldots,z_n\}.
$$

**Input theorem W.3 (finite global dimension of regular local rings).** If $R$ is a regular local ring of dimension $n$, then every finitely generated $R$-module $M$ has a finite free resolution of length at most $n$.

$$
0\to R^{r_n}\to\cdots\to R^{r_0}\to M\to0.
$$

## W.2 From Stalks to Sheaves

**Lemma W.4.** Let $\mathcal F$ be a coherent analytic sheaf on a complex space $X$. If there is a finite presentation at the stalk at $x$,

$$
\mathcal O_{X,x}^{\oplus a}
\xrightarrow{\phi_x}
\mathcal O_{X,x}^{\oplus b}
\to
\mathcal F_x
\to0,
$$

then there is an open neighborhood $U$ of $x$ and maps

$$
\mathcal O_U^{\oplus a}
\xrightarrow{\phi}
\mathcal O_U^{\oplus b}
\to
\mathcal F|_U
\to0
$$

whose stalk at $x$ is the given presentation.

**Proof.** Choose holomorphic representatives of the entries of $\phi_x$ and local sections representing the images of the basis of $\mathcal O_{X,x}^{\oplus b}$ in $\mathcal F_x$. The finitely many components of the composite have zero germs at $x$, so shrink the neighborhood to make the composite zero. The second map factors through $\operatorname{coker}\phi$. The induced map $\operatorname{coker}\phi\to\mathcal F|_U$ is an isomorphism at the stalk at $x$, and its kernel and cokernel are coherent. A coherent sheaf with zero stalk vanishes nearby. Shrinking again gives the exact sequence.

**Theorem W.5 (local finite locally free resolutions).** Let $X$ be a complex manifold of dimension $n$ and let $\mathcal F$ be a coherent analytic sheaf. Each $x\in X$ has an open neighborhood $U$ with an exact sequence

$$
0\to\mathcal E^{-n}\to\cdots\to\mathcal E^{-1}\to
\mathcal E^0\to\mathcal F|_U\to0,
$$

in which each $\mathcal E^{-i}$ is a finite-rank locally free $\mathcal O_U$-module.

**Proof.** By W.2 and W.3 the finite $\mathcal O_{X,x}$-module $\mathcal F_x$ has a finite free resolution of length at most $n$. Take local representatives for the matrices and augmentation. Every consecutive composite vanishes at the stalk at $x$, and its domain is finite free, so each composite vanishes after shrinking. This gives a complex. Its cohomology sheaves are coherent and vanish at the stalk at $x$. Only finitely many occur, so shrinking to a common smaller neighborhood gives an exact resolution.

**Corollary W.6 (local Ext finiteness).** Under W.5, for every coherent sheaf $\mathcal G$, the sheaf

$$
\mathcal Ext^q_{\mathcal O_X}(\mathcal F,\mathcal G)
$$

is coherent and vanishes for $q>n$.

**Proof.** On the neighborhood in W.5, use $\mathcal E^\bullet\to\mathcal F$ to compute

$$
\mathcal Ext^q(\mathcal F,\mathcal G)
=
H^q(\mathcal Hom(\mathcal E^\bullet,\mathcal G)).
$$

Each $\mathcal Hom(\mathcal E^{-i},\mathcal G)$ is coherent, so the cohomology sheaves of the finite complex are coherent. Its length is at most $n$, giving the claimed vanishing.

## W.3 Global Finite Resolutions

**Scope W.7.** Theorem W.5 gives local resolutions. A global finite vector bundle resolution

$$
0\to E^{-n}\to\cdots\to E^0\to\mathcal F\to0.
$$

requires enough vector bundles on the space, or a resolution property. Smooth projective algebraic varieties have ample supplies of line bundles and vector bundles. General compact complex manifolds need not have the same global property.

**Proposition W.8 (computing Ext with a global resolution).** If $\mathcal F$ has a finite locally free resolution $E^\bullet\to\mathcal F$, then

$$
R\mathcal Hom(\mathcal F,\mathcal G)
\simeq
\mathcal Hom(E^\bullet,\mathcal G)
$$

in the derived category.

**Proof.** Finite locally free sheaves can compute the derived functor of $\mathcal Hom(-,\mathcal G)$ because Hom from such a sheaf is exactly tensoring with its dual, an exact operation. Thus a finite locally free resolution computes derived sheaf Hom.

## W.4 Use in Serre Duality

If $X$ is smooth and proper of complex dimension $n$ and $\mathcal F$ has a finite locally free resolution, the general form of Serre duality reduces to vector bundle duality and duality for finite complexes.

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X[n])).
$$

Appendix O proves the homological algebra of the reduction. This appendix supplies local finite resolutions and identifies the additional global hypothesis.

## Exercises

[Solutions for Appendix W](../SOLUTIONS.md#appendix-w).

1. Prove that $\mathbb C\{z\}$ is a one-dimensional regular local ring and give the form of a length-one free resolution of a finite module.
2. Give a local free resolution of the skyscraper sheaf $\mathbb C_p$ on a smooth curve.
3. Prove the vanishing $\mathcal Ext^q=0$ for $q>n$ in W.6.
4. Explain why local finite resolutions need not glue into a global finite resolution.
