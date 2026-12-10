# Appendix G. Čech Descent and Totalization

## G.0 Purpose

Chapter 6 uses rational Čech descent. This appendix develops the Čech nerve, totalization, descent for ordinary sheaves and stable-category-valued functors, and consequences of the rational descent theorem.

Scholze's rational descent theorem is an external input. We prove here the formal consequences that follow once a functor satisfies Čech descent.

## G.1 Cech nerve

Let $\mathcal C$ be a category with fiber products and $u:U\to X$ a morphism. Define the augmented simplicial object

$$
U^\bullet_X\to X
$$

by

$$
U^n_X
=\underbrace{U\times_X\cdots\times_XU}_{n+1\ \text{factors}},
\qquad n\ge0.
$$

The face maps delete one factor and the degeneracy maps repeat one.

If the cover is a finite family $\{U_i\to X\}_{i=1}^r$ and finite coproducts in $\mathcal C$ are preserved by pullback, as in compact Hausdorff spaces, put

$$
U=\coprod_{i=1}^rU_i.
$$

Then

$$
U^n_X\cong
\coprod_{i_0,\ldots,i_n}
U_{i_0}\times_X\cdots\times_XU_{i_n}.
$$

**Definition G.1.** Let $\mathcal D$ admit cosimplicial limits. A contravariant functor $F:\mathcal C^{op}\to\mathcal D$ satisfies Čech descent, meaning that the value $F$ for the cover $U\to X$ gives the natural map

$$
F(X)\longrightarrow
\operatorname{Tot}\bigl(F(U^\bullet_X)\bigr)
$$

as an isomorphism or equivalence in $\mathcal D$.

Here

$$
\operatorname{Tot}\bigl(F(U^\bullet_X)\bigr)
=
\lim_{[n]\in\Delta}F(U^n_X).
$$

## G.2 Čech Descent for Set-Valued Sheaves

**Proposition G.2.** If $F$ is a set-valued sheaf and $U\to X$ is a cover on its site, then

$$
F(X)\cong\operatorname{Tot}\bigl(F(U^\bullet_X)\bigr).
$$

**Proof.** A point of the totalization is a family

$$
(s_n)_{n\ge0},\qquad s_n\in F(U^n_X),
$$

satisfying all the cosimplicial compatibility conditions. Any coordinate projection from $U^n_X\to U$ is induced by a map $[0]\to[n]$ in $\Delta$ selecting a vertex. Compatibility with that map says $s_n$ is the restriction of $s_0\in F(U)$ along the projection. In particular, the two projections $U^1_X\rightrightarrows U$ give exactly the degree-one condition that $s_0$ match on $U\times_X U$.

The sheaf condition gives a unique $s\in F(X)$ with

$$
u^\ast s=s_0.
$$

By functoriality, restricting $s$ in all degrees gives the original family and satisfies every cosimplicial condition. Thus $F(X)\to\operatorname{Tot}(F(U^\bullet_X))$ is a bijection. ∎

**Corollary G.3.** If $A$ is an abelian-group-valued sheaf, then

$$
A(X)\cong\operatorname{Tot}\bigl(A(U^\bullet_X)\bigr)
$$

in the category of abelian groups.

**Proof.** Forgetting the group structure, Proposition G.2 gives a bijection. The restriction maps are homomorphisms, so the bijection is an isomorphism of groups. ∎

## G.3 Descent with Values in Stable Categories

Let $\mathcal D$ be a stable $\infty$-category with small limits. The following formal properties do not require choosing a model of $\infty$-categories.

**Definition G.4.** A contravariant functor $F:\mathcal C^{op}\to\mathcal D$ satisfies $\mathcal D$-valued descent for the cover $U\to X$ if the natural map

$$
F(X)\to\operatorname{Tot}F(U^\bullet_X)
$$

is an equivalence in $\mathcal D$.

**Proposition G.5 (Local equivalences give a global equivalence).** Let $f:F\to G$ be a morphism of $\mathcal D$-valued contravariant functors. Suppose $F$ and $G$ satisfy descent for the cover $U\to X$, and for every $n\ge0$ the map

$$
f(U^n_X):F(U^n_X)\to G(U^n_X)
$$

is an equivalence. Then

$$
f(X):F(X)\to G(X)
$$

is an equivalence.

**Proof.** There is a commutative square

$$
\begin{array}{ccc}
F(X) & \longrightarrow & \operatorname{Tot}F(U^\bullet_X)\\
{\scriptstyle f(X)}\downarrow & & \downarrow{\scriptstyle \operatorname{Tot}f(U^\bullet_X)}\\
G(X) & \longrightarrow & \operatorname{Tot}G(U^\bullet_X)
\end{array}
$$

with both horizontal arrows equivalences. The right vertical arrow is the limit of degreewise equivalences and hence an equivalence. The left vertical arrow is an equivalence by two-out-of-three. ∎

**Proposition G.6 (Local vanishing of a fiber implies global vanishing).** Suppose $F:\mathcal C^{op}\to\mathcal D$ satisfies descent for $U\to X$. If for every $n\ge0$,

$$
F(U^n_X)\simeq0,
$$

then $F(X)\simeq0$.

**Proof.** The totalization of the zero cosimplicial object is zero. Thus

$$
F(X)\simeq\operatorname{Tot}F(U^\bullet_X)\simeq0.
$$

This proves the claim. ∎

**Proposition G.7 (Mapping into an object satisfying descent).** Suppose $F$ satisfies descent for $U\to X$ and $T\in\mathcal D$. Then

$$
\operatorname{Map}_{\mathcal D}(T,F(X))
\simeq
\operatorname{Tot}
\operatorname{Map}_{\mathcal D}(T,F(U^\bullet_X)).
$$

**Proof.** The universal property of a limit says the representable functor $\operatorname{Map}_{\mathcal D}(T,-)$ preserves limits. Hence

$$
\operatorname{Map}(T,F(X))
\simeq
\operatorname{Map}\left(T,\operatorname{Tot}F(U^\bullet_X)\right)
\simeq
\operatorname{Tot}\operatorname{Map}(T,F(U^\bullet_X)).
$$

This proves the equivalence. ∎

**Warning G.8.** Starting from $F(X)\simeq\operatorname{Tot}F(U^\bullet_X)$, use of $\operatorname{Map}(-,T)$ in the first variable reverses the cosimplicial diagram to a simplicial diagram. The limit projections $F(X)\to F(U_X^n)$ give a comparison arrow

$$
\operatorname*{colim}_{[n]\in\Delta^{op}}\operatorname{Map}(F(U^n_X),T)
\longrightarrow
\operatorname{Map}(F(X),T).
$$

Čech descent alone does not show that this arrow is an equivalence. A separate colimit presentation of $F(X)$ would allow $\operatorname{Map}(-,T)$ to turn that colimit into a limit of mapping spaces.

## G.4 The Rational Čech Descent Input

Let $(A,A^+)$ be a discrete Huber pair and put

$$
X=\operatorname{Spa}(A,A^+).
$$

Let $U_i\subset X$ be a finite rational cover, take $U=\coprod_iU_i$, and let $U_X^\bullet$ denote the Čech nerve.

**External Input Theorem G.9 (Rational Čech descent).** For the analytic rings of Volume II, Appendix D.7, the stable derived $\infty$-category of analytic modules satisfies

$$
D(X)\simeq
\operatorname{Tot}D(U_X^\bullet),
$$

where $D(U_X^n)$ is the product of the derived categories of analytic modules on the rational overlaps. See S26, Theorem 9.8. Appendix Y proves this equivalence using compatibility and joint conservativity of Huber rational localizations.

**Consequences used in the book.**

1. An analytic module restricts to a rational cover, and a compatible family of local objects recovers it.
2. Morphisms of analytic modules can be detected on a rational cover.
3. A morphism of analytic modules that is an equivalence on all Čech overlaps is an equivalence globally.

These consequences use the global restriction equivalence of G.9.

## G.5 Formal Consequences

**Corollary G.10 (Detection of equivalences by rational localizations).** Let $M,N\in D(X)$, and let $f:M\to N$ be a morphism. Suppose for the rational localizations at every degree of the Čech nerve,

$$
f|_{U^n_X}:M|_{U^n_X}\to N|_{U^n_X}
$$

are equivalences. Then $f$ is an equivalence.

**Proof.** Theorem G.9 is an equivalence of stable categories with a totalization

$$
D(X)\simeq\operatorname{Tot}D(U_X^\bullet).
$$

In a limit of categories, a map is an equivalence exactly when each of its projections is an equivalence. The hypothesis says that $f$ is an equivalence in every component of $D(U_X^n)$. Thus $f$ is an equivalence in $D(X)$. ∎

**Corollary G.11 (Detection of zero objects by rational localization).** Let $M\in D(X)$. If for every $n\ge0$,

$$
M|_{U^n_X}\simeq0,
$$

then $M\simeq0$.

**Proof.** By G.9, the object $M$ corresponds to the compatible family $\{M|_{U_X^n}\}_n$ in the totalization. When every component is zero, the family is zero. Thus $M\simeq0$. ∎

**Corollary G.12 (Local fiber criterion).** Let $f:M\to N$ be a morphism in $D(X)$. If for every $n\ge0$,

$$
\operatorname{Fib}(f)|_{U^n_X}\simeq0,
$$

then $f$ is an equivalence.

**Proof.** Corollary G.11 gives $\operatorname{Fib}(f)\simeq0$. In a stable category a morphism is an equivalence exactly when its fiber vanishes. ∎

## G.6 Relation to Chapter 6

Čech descent in Chapter 6 operates at the following levels.

1. The sheaf axiom gives Čech descent for set-valued or abelian-group-valued sheaves, as in Proposition G.2.
2. Stable-category-valued descent is expressed by a totalization, as in Definition G.4.
3. Rational descent for analytic module categories uses Theorem G.9 and Appendix Y.
4. Detection of local equivalences, local zero objects, and fibers follows from that equivalence.

## G.7 Exercises

**Exercise G.1.** Under the hypotheses of §G.1 on finite coproducts and pullback, write the components of $U^0_X$ and $U^1_X$ for a two-member cover $U_1,U_2\to X$.

**Exercise G.2.** Prove that in Proposition G.2 the higher compatibility conditions of the totalization follow from the matching condition in degree one.

**Exercise G.3.** Let $\mathcal D$ be a stable category. Prove that if the cofiber of $f$ vanishes, then $f$ is an equivalence.

**Exercise G.4.** Explain why the direction in Warning G.8 matters for the projection formula and Grothendieck duality.
