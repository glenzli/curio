# Appendix N: Fine Sheaves and the Dolbeault Resolution

## N.0 Aim

Appendix R proves that the Dolbeault complex of a holomorphic vector bundle is exact as a complex of sheaves. Here we prove acyclicity of the sheaves of smooth forms by a Čech homotopy and explain how the resolution computes derived global sections.
[Proof of local exactness](R_dolbeault_local_poincare_details.md)

## N.1 Fine Sheaves

Let $X$ be a paracompact Hausdorff space and let $\mathcal F$ be a sheaf of abelian groups on $X$.

**Definition N.1.** The sheaf $\mathcal F$ is fine if every locally finite open cover $\{U_i\}_{i\in I}$ admits sheaf endomorphisms

$$
\theta_i:\mathcal F\to\mathcal F
$$

with the following properties.

1. $\operatorname{supp}(\theta_i)\subset U_i$, where the support is the closure of the points on whose stalks $\theta_i$ is nonzero. Thus each $x\notin U_i$ has a neighborhood on which $\theta_i$ is zero.
2. For every open $V\subset X$ and $s\in\mathcal F(V)$, the sum

   $$
   \sum_{i\in I}\theta_i(s)
   $$

   is locally finite on $V$ and hence well-defined.
3. We have

   $$
   \sum_{i\in I}\theta_i=\operatorname{id}_{\mathcal F}.
   $$

**Input theorem N.2 (partition of unity).** On a paracompact smooth manifold $X$, any locally finite open cover $\{U_i\}$ admits a smooth partition of unity $\{\rho_i\}$ with

$$
\operatorname{supp}(\rho_i)\subset U_i,\qquad
\sum_i\rho_i=1
$$

and the sum is locally finite.

**Proposition N.3 (fineness of smooth forms).** If $E$ is a smooth complex vector bundle, the sheaf of smooth $E$-valued $k$-forms

$$
\mathcal A_X^k(E)
$$

is fine. In particular, on a complex manifold the sheaf

$$
\mathcal A_X^{p,q}(E)
$$

is fine.

**Proof.** For a locally finite open cover $\{U_i\}$ choose a subordinate partition of unity $\{\rho_i\}$. Set

$$
\theta_i(\alpha)=\rho_i\alpha
$$

for each local smooth form $\alpha$. Multiplication by $\rho_i$ is a sheaf endomorphism supported in $\operatorname{supp}(\rho_i)\subset U_i$. Local finiteness makes $\sum_i\rho_i\alpha$ well-defined on every open set, and

$$
\sum_i\theta_i(\alpha)=\left(\sum_i\rho_i\right)\alpha=\alpha.
$$

Thus $\mathcal A_X^k(E)$ is fine. Forms of type $(p,q)$ are direct summands after complexification and decomposition by bidegree. Multiplication by $\rho_i$ preserves bidegree, so the same proof applies.

## N.2 Čech Vanishing for Fine Sheaves

Let $\mathfrak U=\{U_i\}_{i\in I}$ be a locally finite open cover and fix a total order on $I$. For a sheaf $\mathcal F$, write the Čech $p$-cochains as

$$
C^p(\mathfrak U,\mathcal F)
=
\prod_{i_0<\cdots<i_p}\mathcal F(U_{i_0\cdots i_p}).
$$

**Proposition N.4 (Čech homotopy for fine sheaves).** If $\mathcal F$ is fine, then

$$
\check H^p(\mathfrak U,\mathcal F)=0,\qquad p>0.
$$

**Proof.** Take the endomorphisms $\theta_i$ of Definition N.1 for the cover. For $p>0$ define the homotopy operator

$$
K:C^p(\mathfrak U,\mathcal F)\to C^{p-1}(\mathfrak U,\mathcal F)
$$

by putting, for $c\in C^p$ on $U_{i_0\cdots i_{p-1}}$,

$$
(Kc)_{i_0\cdots i_{p-1}}
=
\sum_{j\in I}
\theta_j\left(
c_{j\,i_0\cdots i_{p-1}}
|_{U_{j\,i_0\cdots i_{p-1}}}
\right)
$$

and extending each summand to $U_{i_0\cdots i_{p-1}}$ using the support condition. The sum is well-defined by local finiteness. Reorder indices with the alternating Čech sign if they are not increasing, and use zero when an index repeats.

The definition of the Čech differential $\delta$ gives

$$
\delta K+K\delta=\operatorname{id}_{C^p}
$$

in degrees $p>0$. The alternating terms deleting an index in $\delta$ and the terms inserting $j$ in $K$ cancel in pairs, leaving

$$
\sum_j\theta_j(c_{i_0\cdots i_p})
=c_{i_0\cdots i_p}.
$$

Thus every cocycle of degree $p>0$ is a coboundary and Čech cohomology vanishes.

**Input theorem N.5 (Čech–sheaf comparison on paracompact spaces).** On a paracompact Hausdorff space, sheaf cohomology is the colimit of Čech cohomology groups over refinements of open covers.

$$
\varinjlim_{\mathfrak U}\check H^p(\mathfrak U,\mathcal F)
\xrightarrow{\ \sim\ } H^p(X,\mathcal F).
$$

Locally finite open covers are cofinal.
[Demailly, Chapter IV, Theorem (5.21), p. 211](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=211)

**Corollary N.6 (acyclicity of fine sheaves).** For a fine sheaf $\mathcal F$ on a paracompact Hausdorff space $X$,

$$
H^p(X,\mathcal F)=0,\qquad p>0.
$$

**Proof.** Apply Proposition N.4 and Input Theorem N.5.

## N.3 Computing Derived Global Sections by an Acyclic Resolution

**Definition N.7.** Let $\Gamma:\mathbf{Sh}(X)\to\mathbf{Ab}$ be the global section functor. A sheaf $\mathcal G$ is $\Gamma$-acyclic if

$$
R^p\Gamma(\mathcal G)=H^p(X,\mathcal G)=0,\qquad p>0.
$$

**Theorem N.8 (acyclic resolution theorem).** Suppose

$$
0\to\mathcal F\to\mathcal G^0\to\mathcal G^1\to\cdots
$$

is a resolution of $\mathcal F$ and each $\mathcal G^q$ is $\Gamma$-acyclic. Then the natural map

$$
\Gamma(X,\mathcal G^\bullet)\longrightarrow R\Gamma(X,\mathcal G^\bullet)
$$

is an isomorphism in the derived category, and $R\Gamma(X,\mathcal G^\bullet)\simeq R\Gamma(X,\mathcal F)$. In particular,

$$
H^n(X,\mathcal F)\cong H^n(\Gamma(X,\mathcal G^\bullet)).
$$

**Proof.** For $\mathcal G^\bullet$, take the hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,\mathcal G^p)
\Rightarrow
\mathbb H^{p+q}(X,\mathcal G^\bullet).
$$

Every $\mathcal G^p$ is $\Gamma$-acyclic, so the rows $q>0$ vanish. The spectral sequence degenerates and gives

$$
\mathbb H^n(X,\mathcal G^\bullet)
\cong
H^n(\Gamma(X,\mathcal G^\bullet)).
$$

The map after degeneration is induced by the natural map from ordinary to derived global sections. The resolution $\mathcal F\to\mathcal G^\bullet$ is a quasi-isomorphism, so

$$
R\Gamma(X,\mathcal F)
\simeq
R\Gamma(X,\mathcal G^\bullet)
$$

and the cohomology on the right is the hypercohomology above.

## N.4 Consequences for the Dolbeault Resolution

Let $X$ be a paracompact complex manifold of dimension $n$, and let $E$ be a holomorphic vector bundle.

**Theorem N.9 (Dolbeault lemma with coefficients).** The complex

$$
0\to
\mathcal O(E)
\to
\mathcal A_X^{0,0}(E)
\xrightarrow{\bar\partial}
\mathcal A_X^{0,1}(E)
\xrightarrow{\bar\partial}
\cdots
\xrightarrow{\bar\partial}
\mathcal A_X^{0,n}(E)
\to0
$$

resolves $\mathcal O(E)$.

**Proof.** In a local holomorphic frame, $\bar\partial$ acts on each coefficient. Scalar local exactness gives exactness in positive degrees, and the degree-zero kernel consists precisely of holomorphic sections.
[Appendix R, Corollaries R.5–R.6](R_dolbeault_local_poincare_details.md)

**Theorem N.10 (Dolbeault cohomology computes sheaf cohomology).** Under the hypotheses of N.9,

$$
H^q(X,\mathcal O(E))
\cong
H^q\left(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial\right).
$$

**Proof.** By Proposition N.3 and Corollary N.6 the sheaves $\mathcal A_X^{0,q}(E)$ are acyclic for $\Gamma$. Theorem N.9 gives the sheaf resolution, so Theorem N.8 applies.

## N.5 Comparison with the Liquid or Analytic Version

**Comparison N.11 (termwise condensation).** For a compact complex manifold $X$ and a holomorphic vector bundle $E$, put $V^\bullet=\Gamma(X,\mathcal A_X^{0,\bullet}(E))$ and give its terms their smooth Fréchet topologies. The Fréchet realization from Volume II makes each condensation $p$-liquid. The closed-range theorem of Chapter 4 and parameter lifting from Volume II give

$$
H^q(\underline{V^\bullet})\simeq\underline{H^q(X,\mathcal O(E))},
$$

Give the finite-dimensional space on the right its usual topology. If analytic global sections are separately defined by an analytic structure sheaf, identifying them with this Dolbeault object requires a comparison equivalence.
[Chapter 3, Comparison 3.10](03_dolbeault_complexes_and_liquid_modules.md#36-cohomology-after-condensing-the-dolbeault-complex) ·
[Chapter 4, Corollary 4.7](04_finiteness_of_coherent_cohomology.md#44-finite-cohomology-and-perfect-complexes-over-a-point)

## N.6 Exercises

[Solutions for Appendix N](../SOLUTIONS.md#appendix-n-2).

**Exercise N.1.** For the cover $U_1=(-\infty,1)$, $U_2=(-1,\infty)$ of the real line, describe how to construct a subordinate smooth partition of unity.

**Exercise N.2.** Verify $\delta K+K\delta=\operatorname{id}$ in degree $p=1$ in Proposition N.4.

**Exercise N.3.** Explain why finite direct sums and direct summands of fine sheaves are fine.

**Exercise N.4.** Use Theorem N.8 to derive the computation from the truncated long exact sequence for an acyclic resolution $0\to\mathcal F\to\mathcal G^0\to\mathcal G^1\to0$.
