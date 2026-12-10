# Chapter 8. Categorical Language for Complex Geometry

Let $X$ be a compact complex manifold of dimension $n$ and write $f:X\to *$. Serre duality takes global sections and then dualizes. A local duality formula first takes Hom on $X$ and then takes global sections. The adjunction and projection formula of Chapter 7 explain the agreement of these two orders. The calculation requires a choice of coefficient category and the value of $f^!$ on its unit.

## 8.1 Complexes in the Liquid Category

Take a holomorphic vector bundle $E$. Write $\mathcal A^{0,q}(E)$ for the sheaf of smooth $E$-valued forms of type $(0,q)$. Its global sections with $\bar\partial$ form a Fréchet complex. The local Dolbeault lemma and the acyclicity of the sheaves of smooth forms make this complex compute classical $R\Gamma(X,\mathcal O(E))$. Condense it term by term. Chapter 5 gives a $p$-liquid structure, and the complex-linear differential preserves the complex structure given by termwise multiplication by $i$. To compare cohomology in degree $q$, first check that $B^q=\operatorname{im}\bar\partial^{q-1}$ is closed. Then apply parameter lifting to the surjections onto $B^q$ and $Z^q/B^q$, where $Z^q=\ker\bar\partial^q$. Volume III writes two Čech classes as smooth representatives for $\mathcal O(-3)$ on $\mathbb P^1$ and verifies closedness by integration. [The Dolbeault model](../volume-3/03_dolbeault_complexes_and_liquid_modules.md#36-cohomology-after-condensing-the-dolbeault-complex) · [The projective-line computation](../volume-3/04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology)

Degreewise finiteness of classical $R\Gamma(X,\mathcal F)$ comes from Grauert's direct image theorem. If cohomology is also bounded, choose representatives in each degree to obtain a quasi-isomorphism from a bounded finite-dimensional complex. Identifying $f_*\mathcal F$ in the analytic category requires the corresponding comparison theorem. [Finiteness and boundedness](../volume-3/04_finiteness_of_coherent_cohomology.md) · [Scope of the analytic comparison](../volume-3/AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 8.2 From Compactly Supported Pushforward to Serre Duality

**External Input 8.1 (A compact complex manifold mapping to a point).** Write $\mathcal C_X$ for the category of liquid quasi-coherent complexes in CS26, $\mathcal C_*$ for the category of complex coefficients on the point, and $\mathbf 1_*$ for its unit. For the map $f$ above, proper comparison gives $f_!\simeq f_*$, and relative duality gives $f^!\mathbf1_*\simeq\omega_X[n]$. The projection formula holds in these categories.
[CS26 Theorems 12.15, 13.6](https://arxiv.org/abs/2605.11731v1)

Take $F\in\mathcal C_X$ and test the internal dual of $f_*F$ on arbitrary $P\in\mathcal C_*$. Write $\operatorname{Map}_*$ and $\operatorname{Map}_X$ for the mapping spaces in the two categories. By External Input 8.1,

$$
\begin{aligned}
\operatorname{Map}_*(P\otimes f_*F,\mathbf1_*)
&\simeq\operatorname{Map}_*(f_!(f^*P\otimes F),\mathbf1_*)\\
&\simeq\operatorname{Map}_X(f^*P\otimes F,\omega_X[n])\\
&\simeq\operatorname{Map}_*(P,f_*R\underline{\operatorname{Hom}}_{\mathcal C_X}(F,\omega_X[n])).
\end{aligned}
$$

The first step uses proper comparison and the projection formula. The next two use the two adjunctions and the definition of internal Hom. Yoneda gives the equivalence in $\mathcal C_*$

$$
R\underline{\operatorname{Hom}}_{\mathcal C_*}(f_*F,\mathbf1_*)
\simeq
f_*R\underline{\operatorname{Hom}}_{\mathcal C_X}(F,\omega_X[n]).
$$

For a classical coherent sheaf $\mathcal F$, let $F$ be its realization in $\mathcal C_X$. Compatibility of coherent realization with the classical derived operations identifies $f_*F$ with the realization of classical derived global sections and compares the internal Hom on the right with classical derived sheaf Hom. This gives, in $D(\mathbb C)$,

$$
R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,\mathcal F),\mathbb C)
\simeq R\Gamma\bigl(X,R\mathcal Hom_X(\mathcal F,\omega_X)[n]\bigr).
$$

Taking cohomology in degree $-i$ gives

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X).
$$

When $\mathcal F$ is locally free, the derived sheaf Hom in the formula is computed by $\mathcal F^\vee\otimes\omega_X$. [Serre duality in Volume III](../volume-3/05_serre_duality.md)

**Example 8.2 (A sheaf supported at a point of a curve).** Take a compact complex curve $X$ and a point $x\in X$. Let $\mathbb C_x$ be the coherent sheaf supported at that point. The local resolution of Volume III, §2.3, shows that $R\mathcal Hom_X(\mathbb C_x,\omega_X)$ has cohomology only in degree $1$, a one-dimensional sheaf supported at $x$. Every restriction map of a point-supported sheaf is surjective. Thus after taking derived global sections, $\operatorname{Ext}_X^1(\mathbb C_x,\omega_X)$ is one-dimensional, in agreement with $H^0(X,\mathbb C_x)^\vee$. The ordinary dual sheaf $\mathcal Hom_X(\mathbb C_x,\mathcal O_X)$ is zero. [Volume III, §2.3](../volume-3/02_coherent_sheaves_and_derived_categories.md)

## 8.3 The Objects in GAGA and Riemann–Roch

GAGA starts with a proper finite-type $\mathbb C$-scheme $X_{\mathrm{alg}}$ and its analytification $X_{\mathrm{alg}}^{\mathrm{an}}$. CS26, Theorem 13.10, compares the categories $D_{\mathrm{pc}}$ of pseudocoherent complexes. Full faithfulness already gives a cohomology comparison. Indeed, $H^i(X_{\mathrm{alg}},\mathcal F)$ is a derived morphism group from the structure sheaf to $\mathcal F[i]$, and analytification sends the two objects to $\mathcal O_{X^{\mathrm{an}}}$ and $\mathcal F^{\mathrm{an}}[i]$, respectively. For the classical comparison of bounded coherent cohomology, see [GAGA in Volume III](../volume-3/06_gaga.md).

CS26, Theorem 14.9, starts with maps of compact complex manifolds and perfect complexes. In Hodge cohomology it compares pushforward with the Chern character after multiplication by the Todd class. Taking the target to be a point gives Hirzebruch–Riemann–Roch. This comparison uses geometric objects on complex manifolds directly. [Riemann–Roch in Volume III](../volume-3/07_hirzebruch_riemann_roch.md)

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-8)

<div data-mb-exercise="v2-8-1">

**Exercise 8.1.** Take cohomology in degree $-i$ in the formula of §8.2 and check why the right-hand side is
$\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X)$.

</div>

<div data-mb-exercise="v2-8-2">

**Exercise 8.2.** Give an object of $D(\mathbb C)$ with finite-dimensional cohomology in each degree but unbounded cohomology, and explain why it is not perfect.

</div>

<div data-mb-exercise="v2-8-3">

**Exercise 8.3.** In a local coordinate $z$ on the curve, use the two-term resolution in Volume III, §2.3, to compute cohomology in degrees $0$ and $1$ for $R\mathcal Hom_X(\mathbb C_x,\omega_X)$ and verify Example 8.2.

</div>

<div data-mb-exercise="v2-8-4">

**Exercise 8.4.** List the source objects for CS26 GAGA and for Riemann–Roch in Hodge cohomology. Which comparison first analytifies an algebraic scheme?

</div>
