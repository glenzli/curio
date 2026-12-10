# Chapter 3: The Dolbeault Resolution and Liquid Complexes

On the overlap of the two projective-line charts, the Čech calculation asks whether a function is the difference of sections coming from the charts. On a general complex manifold, embedding the holomorphic sections of a vector bundle into a complex of smooth forms turns this global question into a $\bar\partial$ equation. Local solutions give exactness of the sheaf complex. Partitions of unity let the complex compute global cohomology. For termwise condensation we must also check how the images and quotients of the differentials retain their Fréchet topologies.

## 3.1 $(0,q)$-Forms and the Differential

Let $X$ be a complex manifold of complex dimension $n$. Throughout this chapter we take complex manifolds to be Hausdorff and second countable. Let $E\to X$ be a holomorphic vector bundle, and write $\mathcal A_X^{0,q}(E)$ for the sheaf of smooth $E$-valued $(0,q)$-forms. In local holomorphic coordinates $z_1,\ldots,z_n$ and a holomorphic frame of $E$, a section has a unique expression

$$
\alpha
=
\sum_{|J|=q}\alpha_J\,
d\bar z_{j_1}\wedge\cdots\wedge d\bar z_{j_q},
$$

in which $\alpha_J$ is a smooth $\mathbb C^r$-valued function. Define

$$
\bar\partial\alpha
=
\sum_{|J|=q}\sum_{k=1}^n
\frac{\partial\alpha_J}{\partial\bar z_k}
\,d\bar z_k\wedge d\bar z_J.
$$

Holomorphic changes of coordinates and frame commute with $\bar\partial$, so the definition is independent of the local representation.

**Proposition 3.1.** We have $\bar\partial^2=0$, making $\mathcal A_X^{0,\bullet}(E)$ a complex of sheaves in degrees $0,\ldots,n$.

**Proof.** For each coefficient $\alpha_J$, the second partial derivatives in the $(k,\ell)$ and $(\ell,k)$ terms of $\bar\partial^2$ are equal.

$$
\frac{\partial^2\alpha_J}
{\partial\bar z_k\partial\bar z_\ell}
=
\frac{\partial^2\alpha_J}
{\partial\bar z_\ell\partial\bar z_k},
$$

The exterior factors satisfy $d\bar z_k\wedge d\bar z_\ell=-d\bar z_\ell\wedge d\bar z_k$, so the two terms cancel. When $k=\ell$ the wedge product vanishes.

The kernel in degree zero consists of holomorphic sections.

$$
\ker\bigl(
\bar\partial:\mathcal A_X^{0,0}(E)\to
\mathcal A_X^{0,1}(E)
\bigr)=\mathcal O(E),
$$

Indeed in a holomorphic trivialization, $\bar\partial s=0$ says exactly that each component satisfies the Cauchy–Riemann equations.

## 3.2 Why the Complex Is Locally Exact

The one-variable Cauchy–Green operator is the analytic ingredient in local exactness. If $D'\Subset D\subset\mathbb C$ are disks and $f\in C_c^\infty(D)$, put

$$
(Tf)(z)=
\frac{1}{2\pi i}
\int_D\frac{f(\zeta)}{\zeta-z}\,
d\zeta\wedge d\bar\zeta.
$$

**Theorem 3.2 (Cauchy–Green formula and estimate).** On $D$ we have

$$
\frac{\partial}{\partial\bar z}Tf=f,
$$

For any fixed compact support set $K\Subset D$, the operator $T$ is continuous on smooth functions supported in $K$, with $C^\infty(D')$ given the seminorms for derivatives of every order on compact sets.

**Proof.** Use Stokes' formula on an annulus. It reduces the derivative computation to an integral over a circle shrinking to a point.
[Proof in Appendix R.1](R_dolbeault_local_poincare_details.md#r1-the-one-variable-cauchygreen-operator)

On a polydisk, first write the closed form as $d\bar z_j\wedge\gamma+\eta$, with neither $\gamma$ nor $\eta$ containing a factor $d\bar z_j$. Apply a cutoff and integrate the coefficients of $\gamma$ in the variable $z_j$ alone to obtain $\beta_j$. On the smaller disk where the cutoff is one, $\bar\partial_j\beta_j=d\bar z_j\wedge\gamma$. Subtracting $\bar\partial\beta_j$ leaves a closed form with its $d\bar z_j$ component removed. Closedness then makes the remaining coefficients holomorphic in $z_j$. Subsequent integrations act only in other variables and preserve this holomorphic dependence. See [Appendix R](R_dolbeault_local_poincare_details.md#r3-eliminating-the-variables-in-succession) for the variable-by-variable proof and the parameter estimates.

**Theorem 3.3 (local Dolbeault lemma with coefficients).** For $q>0$ and $x\in X$, if $\alpha\in\mathcal A_X^{0,q}(E)(U)$ satisfies $\bar\partial\alpha=0$, then there are a neighborhood $V\subset U$ of $x$ and a form $\beta\in\mathcal A_X^{0,q-1}(E)(V)$ such that

$$
\bar\partial\beta=\alpha|_V.
$$

**Proof.** Choose a local holomorphic frame of $E$ and apply the scalar proof of Appendix R to each coefficient. Demailly also gives a proof using the Bochner–Martinelli kernel. The local lemma and the identification of the degree-zero kernel give the exact sequence of sheaves below.
[Demailly, Chapter I, §3.E, Lemma (3.29), p. 28](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=28)

$$
0\to\mathcal O(E)
\to\mathcal A_X^{0,0}(E)
\xrightarrow{\bar\partial}\cdots
\xrightarrow{\bar\partial}
\mathcal A_X^{0,n}(E)
\to0.
$$

## 3.3 Partitions of Unity Give Fine Sheaves

**Definition 3.4.** A sheaf $\mathcal G$ on a paracompact Hausdorff space $X$ is fine if for each locally finite open cover $\{U_i\}$ there are endomorphisms $\theta_i:\mathcal G\to\mathcal G$ for which $\operatorname{supp}\theta_i\subset U_i$, the sum $\sum_i\theta_i$ is locally finite, and

$$
\sum_i\theta_i=\operatorname{id}_{\mathcal G}.
$$

**External input theorem 3.5 (smooth partitions of unity).** Every locally finite open cover of a smooth manifold admits a subordinate smooth partition of unity $\{\rho_i\}$.

**Proposition 3.6.** Each $\mathcal A_X^{0,q}(E)$ is a fine sheaf.

**Proof.** For the given cover take a partition of unity $\{\rho_i\}$ and set $\theta_i(\alpha)=\rho_i\alpha$. Multiplication by a smooth function preserves type $(0,q)$, and $\operatorname{supp}\theta_i\subset\operatorname{supp}\rho_i\subset U_i$. Local finiteness ensures that the sum is defined, and

$$
\sum_i\theta_i(\alpha)
=
\left(\sum_i\rho_i\right)\alpha
=
\alpha.
$$

so Definition 3.4 applies.

## 3.4 Computing $R\Gamma$ with a Fine Resolution

A Čech homotopy exhibits acyclicity of a fine sheaf. For a locally finite cover $\mathfrak U$, write $C^p(\mathfrak U,\mathcal G)$ for the alternating Čech cochains. For $c\in C^p$ with $p>0$, define

$$
(Kc)_{i_0\cdots i_{p-1}}
=
\sum_j
\theta_j
\left(
c_{j,i_0\cdots i_{p-1}}
\big|_{U_{j,i_0\cdots i_{p-1}}}
\right),
$$

and use the support of $\theta_j$ to extend each summand to $U_{i_0\cdots i_{p-1}}$.

**Lemma 3.7.** For $p>0$ we have

$$
\delta K+K\delta=\operatorname{id}_{C^p}.
$$

Consequently $\check H^p(\mathfrak U,\mathcal G)=0$.

**Proof.** Expand the two alternating sums. The term that removes some $i_a$ and then inserts $j$ has the opposite sign to the term that first inserts $j$ and then removes the same $i_a$. These pairs cancel term by term. The only unpaired term is

$$
\sum_j\theta_j(c_{i_0\cdots i_p})
=c_{i_0\cdots i_p}.
$$

All these sums are legitimate by local finiteness.

By the standard external comparison theorem between Čech and sheaf cohomology on paracompact Hausdorff spaces, Lemma 3.7 implies that fine sheaves are acyclic for $\Gamma(X,-)$.

**Theorem 3.8 (Dolbeault computation).** For a paracompact Hausdorff complex manifold $X$ and a holomorphic vector bundle $E$, there is a natural quasi-isomorphism

$$
R\Gamma(X,\mathcal O(E))
\simeq
\Gamma(X,\mathcal A_X^{0,\bullet}(E)),
$$

and hence

$$
H^q(X,\mathcal O(E))
\cong
H^q\bigl(
\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial
\bigr).
$$

**Proof.** Theorem 3.3 gives a quasi-isomorphism from $\mathcal O(E)$ to the bounded complex of sheaves of forms. Proposition 3.6 and Lemma 3.7 show that every term is acyclic for $\Gamma(X,-)$. A bounded acyclic complex computes its own derived global sections by applying global sections termwise, so $\Gamma(X,\mathcal A_X^{0,\bullet}(E))$ naturally represents $R\Gamma(X,\mathcal O(E))$. Taking cohomology gives the claimed isomorphism.

Appendix N develops the fine Čech homotopy, acyclic resolutions, and hypercohomology in more detail. Appendix I treats finite Stein covers and the Čech-to-derived spectral sequence.

## 3.5 Worked Example: Solving a $\bar\partial$ Equation

Take a disk $D\subset\mathbb C$ and a form $\alpha=f(z)\,d\bar z$ with $f\in C_c^\infty(D)$. There are no $(0,2)$-forms in dimension one, so $\bar\partial\alpha=0$. Define

$$
u(z)=
\frac{1}{2\pi i}
\int_D\frac{f(\zeta)}{\zeta-z}\,
d\zeta\wedge d\bar\zeta.
$$

After extending $f$ by zero to $\mathbb C$, the function $u$ is smooth and on $D$ satisfies

$$
\bar\partial u=f(z)\,d\bar z=\alpha
$$

Thus the Dolbeault class of $\alpha$ vanishes on the disk. An arbitrary smooth $f$ on $D$ can grow near the boundary enough to make the integral diverge. For a solution on $D'\Subset D$, choose a cutoff that equals one near $D'$ and has compact support in $D$, then apply the same formula to the cutoff right-hand side.

## 3.6 Cohomology after Condensing the Dolbeault Complex

Suppose now that $X$ is a compact complex manifold. Write $V^q=\Gamma(X,\mathcal A_X^{0,q}(E))$ with the Fréchet topology defined by the smooth $C^\infty$ seminorms, and set the terms outside the degree range to zero. Corollary 5.6 of Volume II ensures that $\underline{V^q}$ is $p$-liquid, and the continuous linear maps $\bar\partial_q$ give the differentials. We still have to compute the boundaries and the cohomology of the condensed complex.

Let $Z^q=\ker\bar\partial_q$ and $B^q=\operatorname{im}\bar\partial_{q-1}$, both with the subspace topology. The space $Z^q$ is always closed. If $B^q$ is also closed, all terms in the following short exact sequences are Fréchet spaces, with the quotient given the quotient topology.

$$
0\to Z^{q-1}\to V^{q-1}\to B^q\to0,
\qquad
0\to B^q\to Z^q\to Z^q/B^q\to0 .
$$

On a profinite test space $S$, the closed families are precisely the continuous maps $S\to Z^q$. For a family with values in $B^q$, parameter lifting for the first surjection gives a continuous preimage $S\to V^{q-1}$, making it a boundary family. Parameter lifting for the second surjection then identifies closed families modulo boundary families with $\operatorname{Cont}(S,Z^q/B^q)$. Both short exact sequences stay exact in the liquid category after condensation, so this also computes liquid cohomology.
[Volume II, Corollaries 5.6 and 5.11](../volume-2/05_liquid_vector_spaces.md) ·
[General computation for complexes with closed ranges](../volume-2/P_liquid_frechet_complexes_and_closed_range.md)

**Definition 3.9 (liquid Dolbeault model).** Fix $0<p\le1$. For a compact complex manifold $X$ and a holomorphic vector bundle $E$, termwise condensation defines the $p$-liquid complex

$$
R\Gamma_{\mathrm{Dol},p}(X,E)
:=
\underline{\Gamma(X,\mathcal A_X^{0,\bullet}(E))}.
$$

Chapter 4 uses Hodge–Fredholm theory to verify that the images are closed and identify the quotient with a finite-dimensional harmonic space in its usual topology. For $\mathcal O(-3)$ we can also compute the closed subspace directly using two explicit smooth representatives and integration.
[An example of closed image and condensed cohomology](04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology)

**Comparison limit 3.10.** If a separate object $R\Gamma_{\mathrm{an}}(X,\mathcal O(E))$ is defined using an analytic ring or an analytic structure sheaf, identifying it with $R\Gamma_{\mathrm{Dol},p}(X,E)$ requires constructing a comparison morphism and proving it is an equivalence. The Hodge decomposition in Chapter 4 concerns the termwise condensed model above. Clausen–Scholze use separate nuclear and Fredholm methods to treat objects of the analytic category.
[Appendix AR.2](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-3)

<div data-mb-exercise="v3-3-1">

**Exercise 3.1.** Expand $\bar\partial^2f=0$ term by term in local coordinates. Identify which terms disappear by equality of mixed partial derivatives and which by antisymmetry of the wedge product.

</div>

<div data-mb-exercise="v3-3-2">

**Exercise 3.2.** Complete the computation in Lemma 3.7 for $p=1$ and verify $(\delta K+K\delta)c=c$.

</div>

<div data-mb-exercise="v3-3-3">

**Exercise 3.3.** Explain why applying the Cauchy–Green integral after a cutoff solves the equation on $D'$ for arbitrary $f\in C^\infty(D)$. Identify where the original integral might fail.

</div>
