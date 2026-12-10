# Appendix F: Classical Input Theorems in Complex Geometry

## F.0 Aim

The main chapters of Volume III use Dolbeault, Cartan, finiteness, Serre duality, GAGA, and Riemann–Roch. Here we state the precise inputs and identify the consequences proved within the volume.

1. The notation $X$ denotes a complex manifold or a complex analytic space. In statements about integration and Serre duality, $X$ is a compact complex manifold of dimension $n$ unless otherwise specified.
2. The sheaf $\mathcal O_X$ consists of holomorphic functions.
3. For a holomorphic vector bundle $E$, $\mathcal O(E)$ is its sheaf of holomorphic sections.
4. The sheaf $\mathcal A_X^{p,q}(E)$ consists of smooth $E$-valued $(p,q)$-forms.
5. The canonical bundle is $\omega_X=\Omega_X^n$.

## F.1 The Dolbeault Resolution

**Input theorem F.1 (Dolbeault lemma with coefficients).** Let $X$ be a complex manifold and let $E$ be a holomorphic vector bundle. The complex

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

is a resolution of $\mathcal O(E)$. It is exact in positive degrees and its kernel in degree zero is the sheaf of holomorphic sections.

The local result in Chapter 3 follows from the one-variable Cauchy–Green formula and successive elimination of variables.
[Appendix R](R_dolbeault_local_poincare_details.md)

**Corollary F.2.** If $X$ is a paracompact complex manifold, then

$$
H^i(X,\mathcal O(E))
\cong
H^i(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial).
$$

**Proof.** By F.1, $\mathcal A_X^{0,\bullet}(E)$ resolves $\mathcal O(E)$. Each $\mathcal A_X^{0,q}(E)$ is fine because multiplication by a smooth partition of unity defines the required endomorphisms on smooth forms. Fine sheaves on paracompact spaces are acyclic, so this is an acyclic resolution. The complex of its global sections computes sheaf cohomology, giving the isomorphism.

Appendix N develops fine sheaves, the Čech homotopy, and the argument using acyclic resolutions.

## F.2 Cartan's Theorems A and B and Stein Acyclicity

**Input theorem F.3 (Cartan's Theorem A).** If $U$ is Stein and $\mathcal F$ is a coherent analytic sheaf, global sections generate $\mathcal F$. In other words, for each $x\in U$ the natural map

$$
\Gamma(U,\mathcal F)\otimes_{\mathbb C}\mathcal O_{U,x}
\to
\mathcal F_x
$$

is surjective.

**Input theorem F.4 (Cartan's Theorem B).** If $U$ is Stein and $\mathcal F$ is a coherent analytic sheaf, then

$$
H^i(U,\mathcal F)=0
\qquad (i>0).
$$

**Corollary F.5 (coherent cohomology computed by a Stein cover).** Suppose $X$ has a finite open cover $\mathfrak U=\{U_i\}$ whose finite intersections

$$
U_{i_0\cdots i_p}=U_{i_0}\cap\cdots\cap U_{i_p}
$$

are Stein. For a coherent analytic sheaf $\mathcal F$, the Čech complex

$$
\check C^p(\mathfrak U,\mathcal F)
=
\prod_{i_0<\cdots<i_p}
\Gamma(U_{i_0\cdots i_p},\mathcal F)
$$

computes $H^\bullet(X,\mathcal F)$.

**Proof.** By Cartan's Theorem B, higher cohomology on all finite intersections vanishes. The cover $\mathfrak U$ is thus acyclic for $\mathcal F$. The Čech-to-derived spectral sequence

$$
E_1^{p,q}=
\prod_{i_0<\cdots<i_p}
H^q(U_{i_0\cdots i_p},\mathcal F)
\Rightarrow
H^{p+q}(X,\mathcal F)
$$

has zero rows for $q>0$ and therefore reduces to the cohomology of the Čech complex.

Appendix V uses Cartan's Theorems A and B to obtain finite generation, exactness of global sections on short exact sequences, and acyclic Stein covers.

## F.3 Finiteness of Coherent Cohomology

**Input theorem F.6 (Grauert finiteness).** For compact complex $X$ and a coherent analytic sheaf $\mathcal F$,

$$
\dim_{\mathbb C}H^i(X,\mathcal F)<\infty
$$

for every $i$, and the nonzero groups lie in a finite range.

**Analytic input F.7 (Hodge–Fredholm for vector bundles).** Let $X$ be a compact complex manifold and $E$ a holomorphic vector bundle, with Hermitian metrics chosen. The Dolbeault Laplacian

$$
\Delta_{\bar\partial}
=
\bar\partial\bar\partial^\ast+\bar\partial^\ast\bar\partial
$$

is elliptic, its space of harmonic forms

$$
\mathcal H^{0,q}(X,E)=\ker\Delta_{\bar\partial}
$$

is finite-dimensional, and the natural map

$$
\mathcal H^{0,q}(X,E)
\to
H^q(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial)
$$

is an isomorphism.

**Corollary F.8.** Assuming F.7, the groups $H^q(X,\mathcal O(E))$ are finite-dimensional.

**Proof.** By F.2, the complex of global sections of the Dolbeault complex computes $H^q(X,\mathcal O(E))$. By F.7, that cohomology is isomorphic to a finite-dimensional harmonic space. Appendix L develops the formal finiteness argument from the Fredholm–Hodge input.

A global finite locally free resolution propagates vector bundle finiteness to a coherent sheaf. See Appendix X. Appendix W gives the local finite locally free resolutions and the boundary of their globalization.

## F.4 Serre Duality

**Input theorem F.9 (Serre duality for vector bundles).** Let $X$ be a compact complex manifold with $\dim_{\mathbb C}X=n$ and let $E$ be a holomorphic vector bundle. Integration induces a perfect pairing

$$
H^q(X,\mathcal O(E))
\times
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X))
\to
\mathbb C.
$$

or equivalently,

$$
H^q(X,\mathcal O(E))^\vee
\cong
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X)).
$$

**Compatibility F.10.** On the Dolbeault complexes the pairing

$$
(\alpha,\beta)\mapsto
\int_X\operatorname{tr}(\alpha\wedge\beta)
$$

is compatible with the $\bar\partial$ differential and descends to Dolbeault cohomology.

**Proof.** For forms of appropriate degrees, the Leibniz rule gives

$$
\bar\partial(\alpha\wedge\beta)
=
\bar\partial\alpha\wedge\beta
 +(-1)^{|\alpha|}\alpha\wedge\bar\partial\beta.
$$

On a compact manifold without boundary, Stokes' theorem gives

$$
\int_X\bar\partial(\alpha\wedge\beta)=0.
$$

Changing $\alpha$ or $\beta$ by a $\bar\partial$-boundary therefore preserves the pairing on closed forms. It depends only on the two cohomology classes.

**External input.** Perfection in F.9 uses nondegeneracy of the pairing, typically obtained via Hodge theory, elliptic regularity, and the Hodge star.

## F.5 GAGA

**Input theorem F.11 (Serre GAGA).** Let $X$ be a proper $\mathbb C$-scheme and let $X^{an}$ be its analytification. Analytification gives an equivalence of categories

$$
\operatorname{Coh}(X)
\xrightarrow{\sim}
\operatorname{Coh}(X^{an}),
$$

and for every $\mathcal F\in\operatorname{Coh}(X)$ and every $i$ the natural map

$$
H^i(X,\mathcal F)
\to
H^i(X^{an},\mathcal F^{an})
$$

is an isomorphism.

**Role of properness.** Analytification can introduce more holomorphic functions than algebraic ones when properness fails. For example, $\mathbb A^1_\mathbb C$ analytifies to $\mathbb C$, whose holomorphic functions include many nonpolynomial functions.

## F.6 Grothendieck–Hirzebruch–Riemann–Roch

**Input theorem F.12 (HRR for smooth compact complex manifolds).** Let $X$ be a compact complex manifold and $E$ a holomorphic vector bundle. Then

$$
\chi(X,E)
=
\sum_i(-1)^i\dim_{\mathbb C}H^i(X,\mathcal O(E))
=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

**Example F.13 (a low-dimensional case).** For $X=\mathbb P^1$ and $E=\mathcal O(d)$,

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

**Proof.** Let $H\in H^2(\mathbb P^1,\mathbb Z)$ be the hyperplane class, with $\int_{\mathbb P^1}H=1$. Then

$$
\operatorname{ch}(\mathcal O(d))=e^{dH}=1+dH
$$

since $H^2=0$. Also $c_1(T_{\mathbb P^1})=2H$, so

$$
\operatorname{td}(T_{\mathbb P^1})
=1+\frac12c_1(T_{\mathbb P^1})
=1+H.
$$

and hence

$$
\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^1})
=(1+dH)(1+H)=1+(d+1)H.
$$

Integrating the top-degree term gives $d+1$.

## F.7 Inputs for the Condensed or Analytic Formulation

**Input theorem F.14 (components of the Clausen–Scholze model).** For the compact complex manifolds and coherent analytic sheaves considered here, there are objects and functors in the condensed or analytic derived categories with the following properties.

1. The structure sheaf $\mathcal O_X$, coherent sheaves, and the Dolbeault complex can be realized in analytic or liquid geometry.
2. The Dolbeault resolution still computes derived global sections in that geometry.
3. Finiteness, Serre duality, GAGA, and HRR can be expressed using $f_!,f^!$, trace, and coherent objects.
4. Forgetting the condensed or analytic structure recovers the classical numbers and pairings.

**Use of the input.** These are substantial external results. Each application in the main chapters should identify the particular clause of F.14 that it uses.

## F.8 Summary

The principal arguments proved within Volume III are the following.

1. Computing sheaf cohomology from the Dolbeault resolution.
2. Computing cohomology by Čech cochains on an acyclic Stein cover.
3. Compatibility of the Dolbeault pairing with the differential.
4. The Riemann–Roch calculation on $\mathbb P^1$.

The inputs include the following.

1. Local solvability of $\bar\partial$.
2. Cartan's Theorems A and B.
3. Elliptic regularity and the Hodge theorem.
4. Perfection of the Serre duality pairing.
5. GAGA.
6. The general HRR theorem.
7. The condensed or analytic model of Clausen–Scholze.
