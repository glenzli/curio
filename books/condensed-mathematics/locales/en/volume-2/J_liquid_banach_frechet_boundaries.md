# Appendix J. Liquid, Banach, and Fréchet Spaces

## J.0 Purpose

Chapter 5 distinguishes liquid vector spaces from Banach spaces. This appendix makes the distinctions explicit.

1. How Banach and Fréchet spaces give condensed vector spaces.
2. Why the Banach category presents difficulties for derived homological algebra.
3. Which classical complete spaces satisfy the liquid condition.
4. What types to check when using liquid objects in complex geometry.

We take the construction of $\mathcal M_{<p}$ as an input. The precise theorem puts $p$-Banach spaces and hence Fréchet spaces in the $p$-liquid category. Exactness of sequences is a separate assertion.

## J.1 Condensation of Topological Vector Spaces

Let $V$ be a Hausdorff real topological vector space. Define the condensed set

$$
\underline V(S)=\operatorname{Cont}(S,V),
\qquad S\in\mathbf{CHaus}_\kappa.
$$

Continuity of addition and scalar multiplication makes $\underline V$ a condensed module over the condensed ring $\underline{\mathbb R}$ associated to the reals with their usual topology.

**Proposition J.1.** If $V$ is a real topological vector space, then $S\mapsto\operatorname{Cont}(S,V)$ satisfies the sheaf condition for finite covers.

**Proof.** A finite jointly surjective cover of a compact Hausdorff space by closed maps allows compatible continuous maps to a Hausdorff space to glue. Surjectivity gives uniqueness. Addition and scalar multiplication are pointwise, and continuity of the operations in $V$ preserves continuity of the resulting maps. ∎

**Limit J.2.** Proposition J.1 gives a condensed object. Liquidity of a general topological vector space still requires the Hom criterion for $\mathcal M_{<p}[S]$. Input Theorem J.7 fills this gap for Banach and Fréchet spaces.

## J.2 Homological Issues in the Banach Category

Let $\mathbf{Ban}$ be the category of Banach spaces and continuous linear maps.

**Fact J.3.** The category $\mathbf{Ban}$ is not abelian.

**Explanation.** In $\mathbf{Ban}$, the cokernel of $f:V\to W$ is $W/\overline{\operatorname{im}f}$, so its categorical image is $\overline{\operatorname{im}f}$. Its coimage is $V/\ker f$ and the comparison map has range $\operatorname{im}f$. In Example J.4 this range is properly contained in its closure, so the comparison is not an isomorphism.

**Example J.4 (A nonclosed image).** There is a compact operator $T:\ell^2\to\ell^2$, for instance

$$
T(x_1,x_2,\ldots)=\left(x_1,\frac{x_2}{2},\frac{x_3}{3},\ldots\right),
$$

with nonclosed image.

**Proof.** The vector

$$
y=(1,1/2,1/3,\ldots)
$$

belongs to $\ell^2$. If $y=T(x)$, then $x=(1,1,1,\ldots)$, which is outside $\ell^2$. Thus $y$ is not in the image. The truncated vectors

$$
y^{(N)}=(1,1/2,\ldots,1/N,0,0,\ldots)
$$

are in the image, and $y^{(N)}\to y$ in $\ell^2$. The image is therefore not closed. ∎

**Significance J.5.** Cokernels, Ext, and Tor in the Banach category involve exactness and topological closure together. The liquid and analytic categories place these function spaces in a setting suited to derived categories.

## J.3 Fréchet Spaces and the Dolbeault Complex

On a compact complex manifold $X$, the space of smooth forms

$$
\Gamma(X,\mathcal A^{p,q})
$$

is Fréchet. The Dolbeault differential

$$
\bar\partial:\Gamma(X,\mathcal A^{p,q})
\to
\Gamma(X,\mathcal A^{p,q+1})
$$

is continuous and linear.

**Proposition J.6.** After forgetting the topology, the Dolbeault complex still computes algebraic kernels, images, and cohomology. Closed image, Hausdorff quotient, and continuity of the pairing depend on the topology.

**Proof.** The kernels and images use only the linear differential, and algebraic cohomology uses a vector-space quotient. Closure, the quotient topology, and continuity of the pairing all require the original topology. ∎

## J.4 Type Checks for Liquid Objects

To use a function space in a liquid category, specify at least the following.

1. The analytic ring, for instance $(\mathbb R,\mathcal M_{<p})$.
2. The construction of the function space as a condensed $\mathbb R$-module.
3. Whether the differential is a morphism in that category of analytic modules.
4. Whether tensor products, Hom, and duals are computed in the liquid or analytic category.
5. Whether forgetting the liquid structure recovers the operator on the classical Fréchet or Banach space.

**External Input Theorem J.7 (Banach spaces and liquid objects).** Fix $0<p\le1$. Every $p$-Banach space $V$ has $p$-liquid condensation $\underline V$, and an inverse limit of such objects is still $p$-liquid. See CS26, Theorem 2.14, Lemma 2.16, and the corollary on inverse limits.

**Proposition J.8 (Fréchet spaces and liquid objects).** The condensation of a real Fréchet space is $p$-liquid for each $0<p\le1$. Every continuous linear map gives a morphism in $\mathbf{Liquid}_p$.

**Proof.** A Fréchet space is a countable inverse limit of its Banach seminorm completions. Raising an ordinary Banach norm to the $p$th power gives a $p$-Banach space. The first claim follows by J.7 and inverse-limit stability. A continuous linear map induces a map of condensed modules on each $S$ by composition with maps from the test space. Fullness of $\mathbf{Liquid}_p\subset\mathbf{CondAb}$ makes it a liquid morphism. ∎

**Remark J.9 (Fréchet exact sequences).** By the open mapping theorem, Corollary 5.11 shows that a continuous linear surjection of Fréchet spaces condenses to an epimorphism. For a continuous linear operator $u$ with closed image, the subspace $\operatorname{im}u$ and quotient $\operatorname{coker}u$ are both Fréchet, so the corollary applies. The image in Example J.4 contains all finitely supported sequences and is dense. Its Banach cokernel is zero. The point is an extremally disconnected test space and taking sections there is exact, so the condensed cokernel on the point is the nonzero algebraic quotient.

## J.5 Exercises

**Exercise J.1.** Show that compatible continuous functions glue along a finite jointly surjective cover of a compact Hausdorff space.

**Exercise J.2.** Check that $T$ in Example J.4 is compact.

**Exercise J.3.** Explain why closed range is not a condition in the category of abstract vector spaces.

**Exercise J.4.** For one term of a Dolbeault complex, list the type information needed to place it in the liquid category.

**Exercise J.5.** List separately the hypotheses that make each term of a Fréchet complex $p$-liquid and those that make cohomology commute with condensation.
