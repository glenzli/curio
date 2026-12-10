# Appendix R: The Analytic Proof of Local Dolbeault Exactness

To solve a local $\bar\partial$ equation on a complex manifold, first use a one-variable fundamental solution in one differential direction. Closedness then controls the remaining components. We develop those steps in order.

## R.1 The One-Variable Cauchy–Green Operator

Let $D\subset\mathbb C$ be a disk, extend $f\in C_c^\infty(D)$ by zero to the plane, and write $dA$ for planar area measure.

**Theorem R.1 (Cauchy–Green formula).** The convolution $Tf=(1/(\pi z))*f$ is smooth, with expression on $D$

$$
(Tf)(z)=\frac1{2\pi i}\int_D
\frac{f(\zeta)}{\zeta-z}\,d\zeta\wedge d\bar\zeta,
\qquad
\partial_{\bar z}Tf=f.
$$

For fixed compact support $K\Subset D$, $T$ is continuous for the seminorms on smooth functions given by derivatives of all orders.

**Proof.** Substitute $\eta=z-\zeta$ in the integral to obtain

$$
(Tf)(z)=\frac1\pi\int_{\mathbb C}\frac{f(z-\eta)}{\eta}\,dA(\eta).
$$

As $z$ varies in a fixed compact set $L$, choose $R$ so that all $z-K$ lie in $|\eta|<R$. The kernel $|\eta|^{-1}$ is integrable on this disk and its normalized integral is $2R$. Thus any real derivative can be applied to $f$. Its supremum over $L$ is bounded by $2R$ times the supremum of the corresponding derivative of $f$. If $f$ depends smoothly on other variables with support in the same $K$, one can differentiate in those variables in the same way.

On the annulus $\varepsilon<|\eta|<R$, $\partial_{\bar z}(f(z-\eta)/\eta)=-\partial_{\bar\eta}(f(z-\eta)/\eta)$. Using $d(g\,d\eta)=2i\,\partial_{\bar\eta}g\,dA$ and Stokes' formula, the outer circular term vanishes. Reorient the inner circle counterclockwise to obtain

$$
\partial_{\bar z}(Tf)(z)
=\lim_{\varepsilon\to0^+}\frac{1}{2\pi i}
\int_{|\eta|=\varepsilon}\frac{f(z-\eta)}{\eta}\,d\eta
=f(z).
$$

The last step uses uniform convergence of $f(z-\eta)$ to $f(z)$ on the shrinking circle.
[Demailly, Chapter I, formula (3.2) and Corollary (3.4)](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=21)

## R.2 Eliminating One Differential Direction

Write the smooth form $\alpha$ as $d\bar z_j\wedge\gamma+\eta$ with neither $\gamma$ nor $\eta$ containing $d\bar z_j$. Choose a cutoff $\chi_j(z_j)$ compactly supported in the $j$th disk and equal to one on the smaller disk. Let $H_j\alpha=T_j(\chi_j\gamma)$ where $T_j$ integrates coefficientwise in $z_j$ alone.

**Lemma R.2 (eliminating component $j$).** On the smaller disk,

$$
\bar\partial_j H_j\alpha=d\bar z_j\wedge\gamma,
\qquad
\bar\partial_j=d\bar z_j\wedge\partial_{\bar z_j}.
$$

**Proof.** By R.1, $\partial_{\bar z_j}T_j(\chi_j\gamma)=\chi_j\gamma$. If $d\bar z_j$ was in position $r$ of a monomial, moving it to the front contributes $(-1)^{r-1}$. Multiplying it back in and restoring the order contributes the same sign.

## R.3 Eliminating the Variables in Succession

**Theorem R.3 (local Dolbeault–Poincaré lemma on a polydisk).** Let $q>0$ and let $\alpha$ be a smooth closed $(0,q)$-form on a polydisk $P$. For every $x\in P$ there is a neighborhood $V\subset P$ and $\beta\in\mathcal A^{0,q-1}(V)$ with $\bar\partial\beta=\alpha|_V$.

**Proof.** Start with the last variable and take $\beta_n=H_n\alpha$. By Lemma R.2, $\alpha_1=\alpha-\bar\partial\beta_n$ has no $d\bar z_n$ term on the smaller disk. It is still closed, so the coefficients of $\bar\partial\alpha_1$ containing $d\bar z_n$ vanish. Therefore the coefficients of $\alpha_1$ are holomorphic in $z_n$.

Repeat in the remaining directions, shrinking only the disk in the integration variable at each step. The cutoff depends only on that variable, and integration commutes with $\partial_{\bar z_k}$ for the variables already treated. The corresponding $d\bar z_k$ components stay zero. After every direction has been treated, the residual positive-degree form is zero. On the final small polydisk $V$ take $\beta=\sum_j\beta_j|_V$ to obtain $\bar\partial\beta=\alpha|_V$.

**Remark R.4.** For fixed inner and outer polydisks and fixed cutoffs, differentiation, restriction, and integration are continuous linear maps. Different neighborhoods may use different cutoffs, since exactness of the sheaf complex is checked using local preimages.

## R.4 Vector Bundle Coefficients

Let $E$ be a holomorphic vector bundle on a complex manifold $X$. Choose a local holomorphic trivialization

$$
E|_U\simeq U\times\mathbb C^r.
$$

under which

$$
\mathcal A^{0,q}(E)|_U\simeq
(\mathcal A^{0,q}_U)^{\oplus r},
$$

and $\bar\partial_E$ is the usual $\bar\partial$ on each component.

**Corollary R.5 (local exactness with coefficients).** For $q>0$,

$$
\ker\bigl(\bar\partial:\mathcal A^{0,q}(E)\to\mathcal A^{0,q+1}(E)\bigr)
=
\operatorname{im}\bigl(\bar\partial:\mathcal A^{0,q-1}(E)\to\mathcal A^{0,q}(E)\bigr)
$$

as sheaves.

**Proof.** Check the equality on small neighborhoods of each point. A holomorphic trivialization reduces it to $r$ scalar cases, each covered by Theorem R.3.

**Corollary R.6 (the kernel in degree zero).** We have

$$
\ker\bigl(\bar\partial:\mathcal A^{0,0}(E)\to\mathcal A^{0,1}(E)\bigr)
=
\mathcal O(E).
$$

**Proof.** In a holomorphic trivialization, $\bar\partial f=0$ says that each component satisfies the Cauchy–Riemann equations. For smooth functions these equations are equivalent to holomorphicity.

## R.5 Relation to the Liquid or Analytic Formulation

On a fixed open set, smooth form sections carry the Fréchet topology of derivative seminorms on compact subsets, and $\bar\partial$ is continuous. The construction gives a continuous local solution operator between fixed inner and outer polydisks. Cohomology after condensing the whole Dolbeault complex additionally requires control of the closed ranges and quotient maps of the global differentials.
[Chapter 3](03_dolbeault_complexes_and_liquid_modules.md#36-cohomology-after-condensing-the-dolbeault-complex)

## Exercises

[Solutions for Appendix R](../SOLUTIONS.md#appendix-r).

1. For $n=1,q=1$, use R.1 directly to prove local solvability of $\bar\partial u=f\,d\bar z$.
2. For $n=2,q=1$, give the action of $H_1,H_2$ on $a\,d\bar z_1+b\,d\bar z_2$ and verify Lemma R.2.
3. Explain why the cutoff equals one on the inner disk. Which previously established condition can fail if every step cuts off in all variables at once?
4. For the trivial bundle $E=\mathcal O^r$, write Corollary R.5 in matrix form.
