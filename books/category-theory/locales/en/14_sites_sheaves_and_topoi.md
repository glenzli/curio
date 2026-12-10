# Chapter 14 — Sites, Sheaves, and Grothendieck Topoi

A presheaf records data on each test object. A Grothendieck topology specifies which families provide enough local data, using covering sieves, and the sheaf condition expresses unique gluing of matching families to global sections as a limit. Sheafification is a left exact reflection from presheaves to sheaves. A Grothendieck topos abstracts the categories obtained in this way from sites. We start with covering sieves and representable presheaves, prove several forms of the sheaf condition, and explain how Giraud's axioms characterize topoi.

We use the Yoneda notation of Chapter 2 for presheaves and sieves. Lemma 12.B will give preservation of finite limits by sheafification, and Giraud's theorem uses the effective equivalence relations of Chapter 13.

## 14.1 Grothendieck Topologies

**Definition 14.1.** Let $\mathcal C$ be a small category. A sieve on an object $U$ is a set of morphisms into $U$ closed under precomposition. It thus determines a full subcategory of the slice $\mathcal C/U$ and a subpresheaf of the representable $yU$. Given $f:V\to U$, the pullback sieve $f^*S$ consists of the morphisms satisfying $fg\in S$, with domain and codomain as in $g:W\to V$.

A Grothendieck topology $J$ assigns to each object $U$ a collection $J(U)$ of sieves, called covering sieves, subject to the following axioms.

1. The maximal sieve $\mathcal C/U$ covers $U$.
2. If $S$ covers $U$ and $f:V\to U$, then the pullback sieve $f^*S$ covers $V$.
3. Suppose $S$ covers $U$ and that $R$ is a sieve on $U$. If for every $f:V\to U$ belonging to $S$ the sieve $f^*R$ covers $V$, then $R$ covers $U$.

The pair $(\mathcal C,J)$ is a site.

## 14.2 The Sheaf Condition

**Definition 14.2.** A presheaf $F:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$ is a sheaf if for every object $U$ and every covering sieve $S$ the restriction map

$$
F(U)\to\operatorname{Nat}(S,F)
$$

is a bijection. Here $S$ is regarded as a subpresheaf of $yU$.

**Proposition 14.3.** Suppose we choose small families of morphisms, each generating a covering sieve, and suppose every covering sieve contains at least one such family. Suppose each chosen family has pairwise pullbacks $U_i\times_U U_j$. Then a presheaf $F$ is a sheaf if and only if for every chosen family the following is an equalizer diagram in $\mathbf{Set}$.

$$
F(U)\to\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j)
$$

**Proof.** Let the covering family $\{f_i:U_i\to U\}$ generate the sieve $S_0$. A matching family $\alpha:S_0\to F$ gives, at $f_i$, the element $s_i\in F(U_i)$. The two composites from each overlap $U_i\times_U U_j$ into $U$ agree, so by naturality

$$
s_i|_{U_i\times_U U_j}=s_j|_{U_i\times_U U_j}
$$

for all $i,j$. Conversely, suppose $(s_i)$ satisfies these equations. For $g:V\to U$ in $S_0$, choose a factorization $g=f_i h$ and assign the value $F(h)(s_i)$. Any two factorizations give a map from $V$ to the relevant pullback, so agreement on overlaps makes this value independent of the factorization. The assignment is compatible with precomposition and gives a unique natural transformation $S_0\to F$. This identifies $\operatorname{Nat}(S_0,F)$ with the equalizer.

Now suppose each chosen covering family satisfies the equalizer condition. Given a matching family on a covering sieve $S$, denoted by $\alpha:S\to F$, choose one of the covering families contained in $S$ and let $S_0$ be its generated sieve. By the equalizer condition, $\alpha|_{S_0}$ comes from a unique $s\in F(U)$. For any $g:V\to U$ in $S$, the sections $F(g)(s)$ and $\alpha_V(g)$ agree after restriction along every arrow of $g^*S_0$. Since $g^*S_0$ is covering, it contains a chosen covering family, and uniqueness in its equalizer condition gives $F(g)(s)=\alpha_V(g)$. Thus $s$ glues the matching family on all of $S$, and uniqueness on $S_0$ gives uniqueness of this gluing. $\square$

## 14.3 Subcanonical Topologies

**Definition 14.4.** If every representable presheaf $yU$ is a sheaf, the topology $J$ is called subcanonical.

**Example 14.5.** The usual open-cover topology on the category of open subsets of a topological space is subcanonical. For an open subset $V$, the presheaf $yV(U)$ has a singleton value when $U\subseteq V$ and is empty otherwise. Suppose $U=\bigcup_iU_i$. A matching family exists exactly when for every member of the cover $U_i\subseteq V$, which is equivalent to $U\subseteq V$. When a matching family exists, both the family and its gluing are unique. Thus Proposition 14.3 gives the sheaf condition.

## 14.4 Sheafification

**Definition 14.6.** A presheaf $F$ is separated if for every covering sieve $S$ the map

$$
F(U)\to\operatorname{Nat}(S,F)
$$

is injective. Thus sections that agree locally agree globally. The sheaf condition additionally requires a global gluing for each matching family.

**Construction 14.7 (The plus construction).** For a presheaf $F$, define a presheaf $F^+$:

$$
F^+(U)=\operatorname*{colim}_{S\in (J(U),\,\supseteq)}\operatorname{Nat}(S,F).
$$

The arrows go from a covering sieve $S$ to a covering refinement $T\subseteq S$, with restriction map $\operatorname{Nat}(S,F)\to\operatorname{Nat}(T,F)$. The intersection of two covering sieves is covering. If $f\in S$, then $f^*(S\cap T)=f^*T$ is covering, so the locality axiom of Definition 14.1 gives that $S\cap T$ is covering. Thus the indexing category is filtered. An element is represented by a matching family on a covering sieve, and two representatives are equivalent exactly when they agree on a common covering refinement.

Given $f:V\to U$, a representative $(S,\alpha)$ restricts to $(f^*S,\alpha')$, where $\alpha'_W(g)=\alpha_W(fg)$. Pullback of sieves and restriction of matching families respect composition, and a common covering refinement pulls back to a common covering refinement. Thus $F^+$ is a presheaf. A morphism of presheaves $F\to G$ gives $F^+\to G^+$ by postcomposition on matching families, preserving agreement on common refinements. Representing each section by its matching family on the maximal sieve gives a natural map $F\to F^+$.

**External Theorem 14.8.** On a small site as in Definition 14.1, the plus construction takes presheaves to separated presheaves. If $F$ is already separated, then $F^+$ is a sheaf. For any presheaf $F$ and sheaf $G$, precomposition along $F\to F^+\to F^{++}$ gives $\operatorname{Nat}(F^{++},G)\cong\operatorname{Nat}(F,G)$. See [Mac Lane and Moerdijk, *Sheaves in Geometry and Logic*, §III.5](https://poisson.phc.dm.unipi.it/~ciuffreda/Libri/Sheaves_in_geometry_and_logic_a_first_introduction_to_topos_theory.pdf) and [Stacks Project, Theorem 7.10.10 and Proposition 7.10.12](https://stacks.math.columbia.edu/tag/00W1).

**Example 14.A (Why apply plus twice?).** Take the two-point discrete space $X=\{x,y\}$ and a set $A$ with at least two elements. The constant presheaf $P_A$ has value $A$ on every open set, including the empty set, and identity restriction maps.

On the empty open set, the empty sieve is the finest covering sieve. It is terminal in the indexing category of Construction 14.7, so $P_A^+(\varnothing)$ is a singleton. On any nonempty open set $U$, the sieve generated by the singleton open subsets is the finest cover. If $U=X$, a matching family on it is determined by the values at the two points, denoted by $a_x,a_y$. They must restrict to the same element in $P_A(\varnothing)=A$ on the empty set, so $a_x=a_y$. On a singleton open set, there is just one value to choose. Thus after the first plus operation the value on each nonempty open set still identifies with $A$.

In the second application of plus, compute the matching families on the whole space. The sections over the two points both restrict to the unique element of $P_A^+(\varnothing)$ and can be chosen independently. Thus

$$
P_A^{++}(\varnothing)=*,\qquad
P_A^{++}(\{x\})=P_A^{++}(\{y\})=A,\qquad
P_A^{++}(X)\cong A\times A.
$$

The restrictions to the two singleton open subsets are the projections, and the unit $P_A(X)\to P_A^{++}(X)$ over the whole space is the diagonal $a\mapsto(a,a)$. The first plus operation restores uniqueness over the empty cover, and the second supplies the missing gluings.

**Theorem 14.9 (Sheafification).** For any small site $(\mathcal C,J)$, the inclusion functor

$$
i:\operatorname{Sh}(\mathcal C,J)\hookrightarrow\widehat{\mathcal C}
$$

has a left adjoint

$$
a:\widehat{\mathcal C}\to\operatorname{Sh}(\mathcal C,J),
$$

called sheafification. One can take $aF=F^{++}$, and $a$ preserves finite limits.

**Proof.** Theorem 14.8 shows that $F^{++}$ is a sheaf and that precomposing along the unit gives the adjunction bijection, natural in $F,G$. Now take a finite diagram $(F_i)$. The functor $\operatorname{Nat}(S,-)$ is a Hom functor and preserves limits. For every $U$, Construction 14.7 and Lemma 12.B give

$$
\begin{aligned}
(\lim_i F_i)^+(U)
&\cong \operatorname{colim}_{S\in J(U)}\lim_i\operatorname{Nat}(S,F_i)\\
&\cong \lim_i\operatorname{colim}_{S\in J(U)}\operatorname{Nat}(S,F_i)
 =\lim_i F_i^+(U).
\end{aligned}
$$

All the intermediate colimits are indexed by reverse inclusion of covering sieves, a filtered order. These isomorphisms are comparisons induced by the limit projections of the diagram and are therefore compatible with restriction in $U$. Thus applying plus twice preserves finite limits of presheaves. Every entry and the vertex of the resulting limit cone are sheaves. Since the inclusion is fully faithful, the cone also has the universal property in the category of sheaves. $\square$

## 14.5 Grothendieck Topoi

**Definition 14.10.** A Grothendieck topos is any category equivalent to a category of sheaves

$$
\operatorname{Sh}(\mathcal C,J)
$$

on a small site.

**Proposition 14.11.** Every presheaf category $\widehat{\mathcal C}$ is a Grothendieck topos.

**Proof.** Take the trivial topology on $\mathcal C$, in which only the maximal sieve is covering. For that sieve the restriction map $F(U)\to\operatorname{Nat}(yU,F)$ is a bijection by Yoneda, so

$$
\operatorname{Sh}(\mathcal C,J_{\mathrm{triv}})=\widehat{\mathcal C}.
$$

$\square$

**Definition 14.12.** A geometric morphism between Grothendieck topoi

$$
f:\mathcal E\to\mathcal F
$$

consists of an adjoint pair

$$
f^*:\mathcal F\rightleftarrows\mathcal E:f_*
$$

where $f^*$ is left adjoint to $f_*$ and $f^*$ preserves finite limits. The functor $f^*$ is the inverse image and $f_*$ the direct image.

**Example 14.13.** The sheafification adjunction

$$
a:\widehat{\mathcal C}\rightleftarrows\operatorname{Sh}(\mathcal C,J):i
$$

gives the geometric morphism

$$
\operatorname{Sh}(\mathcal C,J)\to\widehat{\mathcal C}
$$

with inverse image $a$, since Theorem 14.9 gives left exactness of $a$.

**External Theorem 14.14 (Giraud's theorem).** A locally small category $\mathcal E$ is equivalent to the category of sheaves on some small site if and only if the following conditions hold.

1. $\mathcal E$ has finite limits.
2. $\mathcal E$ has disjoint small coproducts stable under pullback.
3. Every internal equivalence relation has a pullback-stable quotient and is the kernel pair of its quotient map.
4. Every epimorphism is a coequalizer of a parallel pair.
5. $\mathcal E$ has a small generating family.

Coproducts are disjoint when the inclusions are monic and the pullback of distinct summands is initial. Pullback stability means that for every $V\to U$, the pullback functor from the slice $\mathcal E/U$ to $\mathcal E/V$ preserves the specified coproducts or quotients.

Later chapters use this theorem to recognize topoi. See [Johnstone, *Topos Theory*, Theorem 0.45](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Toposes/Johnstone1977ToposTheory.pdf#page=41).

## 14.6 Limits, Reflection, and Geometric Morphisms

**Proposition 14.15.** The inclusion functor

$$
i:\operatorname{Sh}(\mathcal C,J)\hookrightarrow\widehat{\mathcal C}
$$

creates all small limits. A limit in the presheaf category of a diagram of sheaves is still a sheaf and gives a limit in the sheaf category.

**Proof.** Let $F_\alpha$ be a diagram of sheaves and let $F=\lim_\alpha iF_\alpha$ be its limit in the presheaf category. For a covering sieve $S$, we have

$$
F(U)\cong\lim_\alpha F_\alpha(U),
$$

and for the sets of natural transformations,

$$
\operatorname{Nat}(S,F)\cong
\operatorname{Nat}\left(S,\lim_\alpha F_\alpha\right)
\cong
\lim_\alpha\operatorname{Nat}(S,F_\alpha),
$$

since $\operatorname{Nat}(S,-)$ is a Hom functor in the functor category and preserves limits. Each $F_\alpha$ is a sheaf, so $F_\alpha(U)\to\operatorname{Nat}(S,F_\alpha)$ is a bijection. Taking limits gives

$$
F(U)\cong\operatorname{Nat}(S,F).
$$

Thus $F$ is a sheaf. The limit cone has the universal property in the presheaf category and the inclusion is fully faithful, so the same cone gives a limit in the sheaf category. $\square$

**Proposition 14.16 (The reflection property of sheafification).** For any presheaf $F$ and sheaf $G$, the sheafification adjunction gives a natural bijection

$$
\operatorname{Sh}(\mathcal C,J)(aF,G)
\cong
\widehat{\mathcal C}(F,iG).
$$

Thus every morphism from $F$ to a sheaf factors uniquely through the unit $F\to iaF$.

**Proof.** This is the Hom form of the adjunction $a\dashv i$ from Theorem 14.9. Since $i$ is fully faithful, the unit $F\to iaF$ is precisely the universal arrow reflecting $F$ into the full subcategory of sheaves. $\square$

**Proposition 14.17.** At a fixed universe level, identify geometric morphisms with naturally isomorphic inverse image functors. Then Grothendieck topoi and these geometric morphisms form an ordinary category.

**Proof.** The identity geometric morphism comes from the identity adjunction. Its inverse image is the identity functor, which preserves all limits and in particular finite limits. If

$$
f:\mathcal E\to\mathcal F,\qquad g:\mathcal F\to\mathcal G
$$

are geometric morphisms, define the inverse image of their composite by

$$
(g f)^*=f^*\circ g^*:\mathcal G\to\mathcal E.
$$

It is a composite of left adjoints with right adjoint $g_*\circ f_*$. Finite limits are preserved first by $g^*$ and then by $f^*$, so $(g f)^*$ is left exact. Replacing $f^*$ and $g^*$ by naturally isomorphic functors gives a naturally isomorphic composite, so composition is well defined on isomorphism classes. Associativity and the identity laws follow from functor composition. $\square$

For sheaves valued in spaces, empty covers and overlaps of covering families still govern descent. When sections form spaces, the homotopies on overlaps and their higher compatibilities become part of the data. Chapter 21 expresses this in terms of a limit of a Čech diagram.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-14)

<div data-mb-exercise="ct-14-1">

**Exercise 14.1.** In the category of open sets of a topological space $X$, describe the sieve generated by an open cover.

</div>

<div data-mb-exercise="ct-14-2">

**Exercise 14.2.** Take the two-point space $X=\{x,y\}$ with only the open sets $\varnothing,\{y\},X$. For the constant presheaf $P_A$ of Example 14.A, compute the values of $P_A^+$ and $P_A^{++}$ on the three open sets. Explain why the second application of plus adds no sections on this space.

</div>

<div data-mb-exercise="ct-14-3">

**Exercise 14.3.** Explain how the Yoneda embedding of a subcanonical site takes values in the category of sheaves.

</div>

<div data-mb-exercise="ct-14-4">

**Exercise 14.4.** Prove that the inclusion of sheaves into presheaves creates finite limits and explain the role of Theorem 14.9.

</div>

<div data-mb-exercise="ct-14-5">

**Exercise 14.5.** Let $\mathcal C$ be small. Use pointwise constructions and Propositions 5.6 and 5.8 to verify the five conditions of Theorem 14.14 for $\widehat{\mathcal C}$.

</div>

<div data-mb-exercise="ct-14-6">

**Exercise 14.6.** Explain the difference between a separated presheaf and a sheaf.

</div>

<div data-mb-exercise="ct-14-7">

**Exercise 14.7.** Explain in terms of the plus construction how a matching family becomes an element of $F^+(U)$.

</div>

<div data-mb-exercise="ct-14-8">

**Exercise 14.8.** Prove that if $F$ is a sheaf, then $F$ is separated.

</div>

<div data-mb-exercise="ct-14-9">

**Exercise 14.9.** Give the direction of the adjunction between $f^*$ and $f_*$ in a geometric morphism, and explain why $f^*$ is required to be left exact.

</div>

<div data-mb-exercise="ct-14-10">

**Exercise 14.10.** Explain why the plus construction leaves presheaves unchanged for the trivial topology.

</div>

<div data-mb-exercise="ct-14-11">

**Exercise 14.11.** Prove that binary products of sheaves are given pointwise by their binary products as presheaves.

</div>

<div data-mb-exercise="ct-14-12">

**Exercise 14.12.** Use Proposition 14.16 to show that if $F$ is already a sheaf, then the unit $F\to iaF$ is an isomorphism.

</div>

<div data-mb-exercise="ct-14-13">

**Exercise 14.13.** Prove that the inverse image of the composite of two geometric morphisms is left exact.

</div>
