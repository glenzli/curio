# Chapter 1 — Sites, Covers, and the Sheaf Condition

Suppose we specify continuous maps $S_i\to T$ on the members $S_i\to S$ of the cover from the preface. A single parameter can have several preimages in two members of the cover. For the local maps to define a map $S\to T$, they must take the same value at these preimages. The fiber product $S_i\times_S S_j$ records the pairs to be compared.

This chapter abstracts the rules for covers into a Grothendieck pretopology and uses an equalizer to express the unique gluing of sections. Chapter 2 checks that finite jointly surjective families of compact Hausdorff spaces satisfy these rules.

## 1.0 Size and the empty cover

Here $\mathcal C$ is a small category in the universe fixed in Appendix A of Volume I, and $\mathbf{Set}$ is the category of sets at the same working level. Basic covers of the condensed site are finite, and **the empty family is allowed**. If $\mathcal C$ has an initial object $0$ covered by the empty family, the sheaf condition includes $F(0)\cong *$. On the condensed site this gives $F(\varnothing)=*$. Checking only nonempty covers omits this degenerate condition.

## 1.1 Presheaves

**Definition 1.1.** Let $\mathcal C$ be a small category as above. A set-valued presheaf on $\mathcal C$ is a contravariant functor

$$
F:\mathcal C^{\operatorname{op}}\to \mathbf{Set}.
$$

For a morphism $f:V\to U$ of $\mathcal C$, $F$ gives a restriction map

$$
F(f):F(U)\to F(V).
$$

We usually write $f^*s=s|_V=F(f)(s)$. When there are several arrows $V\to U$, the notation $f^*s$ specifies which arrow is used. Morphisms of presheaves are natural transformations. Set-valued presheaves and their morphisms form the category $\widehat{\mathcal C}$, also denoted by $\operatorname{PSh}(\mathcal C;\mathbf{Set})$.

**Example 1.2.** For $U\in\mathcal C$, the representable presheaf is defined by

$$
h_U(V)=\operatorname{Hom}_{\mathcal C}(V,U).
$$

For $g:V'\to V$, restriction is by precomposition.

$$
h_U(V)\to h_U(V'),\qquad
\varphi\mapsto \varphi\circ g.
$$

This gives the Yoneda embedding

$$
y:\mathcal C\to \widehat{\mathcal C},
\qquad U\mapsto h_U.
$$

By the Yoneda lemma, a natural transformation $h_U\to F$ is determined by its value $s\in F(U)$ at $\operatorname{id}_U\in h_U(U)$. Its value at $g:V\to U$ must be $g^*s$. Conversely, this formula always defines a natural transformation.

## 1.2 Covering families and pretopologies

**Definition 1.3.** Suppose $\mathcal C$ has fiber products. A Grothendieck pretopology designates certain families

$$
\{U_i\to U\}_{i\in I}
$$

as covers of each object $U$, subject to the following conditions.

1. A family consisting of a single isomorphism is a cover.
2. If $\{U_i\to U\}$ is a cover and $V\to U$ is any morphism, its pullback family
   $$
   \{V\times_U U_i\to V\}_{i\in I}
   $$
   is a cover.
3. If $\{U_i\to U\}$ is a cover and $\{U_{ij}\to U_i\}_j$ covers every $U_i$, the composite family
   $$
   \{U_{ij}\to U_i\to U\}_{i,j}
   $$
   is a cover.

We allow $I=\varnothing$. In this case, items 2 and 3 are interpreted according to the usual categorical conventions for empty families.

A category equipped with a pretopology is called a site and is denoted by $(\mathcal C,J)$.

The condensed site uses finite jointly surjective families as basic covers. The definition also accommodates infinite covers. For example, the site of open sets below allows arbitrary small open covers.

## 1.3 Matching families and the sheaf condition

Let $F$ be a presheaf on $\mathcal C$ and $\{U_i\to U\}_{i\in I}$ a covering family. A matching family is a family

$$
(s_i)_{i\in I}\in \prod_i F(U_i)
$$

satisfying the following condition. For every pair of indices $i,j$, let $\pi_1:U_i\times_U U_j\to U_i$ and $\pi_2:U_i\times_U U_j\to U_j$ be the projections. The matching condition is

$$
\pi_1^*s_i=\pi_2^*s_j\quad\text{in }F(U_i\times_U U_j).
$$

The set of matching families is the equalizer of the following two arrows. At coordinate $(i,j)$ they take the left- and right-hand sides of the preceding equality respectively.

$$
\prod_i F(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j).
$$

**Definition 1.4.** A presheaf $F$ is separated if, for every covering family $\{U_i\to U\}$, the map

$$
F(U)\to \prod_i F(U_i)
$$

is injective. Functoriality of restriction ensures that its image consists of matching families. Equivalently, two sections that agree on every member of a cover are equal.

**Definition 1.5.** A presheaf $F$ is a sheaf if, for every covering family $\{U_i\to U\}$, the sequence

$$
F(U)\longrightarrow \prod_i F(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j)
$$

is an equalizer in $\mathbf{Set}$.

In other words, every matching family has a unique gluing.

$$
s\in F(U),\qquad s|_{U_i}=s_i.
$$

**Remark 1.6.** The sheaf condition asserts both existence and uniqueness. A separated presheaf requires uniqueness of gluing even when a matching family has no gluing.

**Boundary case 1.6A (the empty object).** Suppose $\mathcal C$ has an initial object $0$ covered by the empty family. Definition 1.5 for this cover gives

$$
F(0)\longrightarrow \prod_{i\in\varnothing}F(U_i)=*.
$$

The second product on the right is also a singleton, so the equalizer is $*$. Thus a sheaf satisfies $F(0)\cong *$. This condition is independent of the sheaf condition for nonempty covers. Take the constant presheaf $F(V)=\{0,1\}$ with all restriction maps the identity. For any nonempty cover, the matching conditions require the same value in every component, so every matching family glues uniquely. Yet $F(0)$ has two elements.

## 1.4 Subcanonical topologies

**Definition 1.7.** A topology on a site $(\mathcal C,J)$ is subcanonical if every representable presheaf $h_U$ is a sheaf.

Sheaves and natural transformations between them form the full subcategory $\operatorname{Sh}(\mathcal C,J)$ of presheaves. For a subcanonical topology, the Yoneda embedding has its image in this full subcategory and hence gives a fully faithful functor

$$
\mathcal C\hookrightarrow \operatorname{Sh}(\mathcal C,J).
$$

In condensed mathematics, the finite jointly surjective topology on compact Hausdorff spaces is subcanonical. The proof comes in Chapter 2, where we show that a surjective closed map of compact Hausdorff spaces is a quotient map.

## 1.5 Expanding the equalizer condition

Suppose $\{U_1\to U,U_2\to U\}$ is a cover. The sheaf condition for $F$ says that the following is an equalizer.

$$
F(U)\to F(U_1)\times F(U_2)
\rightrightarrows
F(U_1\times_U U_1)
\times F(U_1\times_U U_2)
\times F(U_2\times_U U_1)
\times F(U_2\times_U U_2)
$$

Interchanging two distinct indices gives the same compatibility condition, so each unordered pair of distinct indices needs checking only once. If the cover maps are monomorphisms, as with open embeddings, then $U_i\times_U U_i\simeq U_i$ and both projections on each self-overlap are the identity. For general finite jointly surjective covers we must also compare the two restrictions on self-overlaps.

### Self-overlaps for noninjective cover maps

**Example 1.6B (self-overlap).** Give $U=\{0,1,2\}$, $V=\{a,b,c\}$, and $W=\{1,2\}$ their discrete topologies. Let $V\to U$ send $a,b,c$ to $0,0,1$ respectively, and take the inclusion $W\hookrightarrow U$. These two maps form a jointly surjective cover. Consider the following functions with values in $\{0,1\}$.

$$
f_V(a)=0,\qquad f_V(b)=1,\qquad f_V(c)=0,\qquad f_W\equiv 0.
$$

Both functions take the value $0$ on the mixed overlap $V\times_U W=\{(c,1)\}$. The self-overlap $V\times_U V$ contains $(a,b)$, however, where the two pullbacks have values $0$ and $1$. If a global function glued them, both values would be its value at $0$. In Volume IV this failure becomes a nonzero [component of the Čech differential](../volume-4/02_site_and_sheaf_computations.md#22-self-overlaps-and-triple-intersections-in-a-two-member-cover).

## 1.6 Example — Sheaves on the open covers of a topological space

Let $X$ be a topological space, and let $\operatorname{Open}(X)$ be the category of its open sets ordered by inclusion. Its covering families are open covers $\{U_i\subset U\}$. A presheaf

$$
F:\operatorname{Open}(X)^{\operatorname{op}}\to \mathbf{Set}
$$

is a sheaf in the usual sense if and only if, for every open cover, local sections compatible on the intersections glue uniquely.

The covers in a site of test spaces are maps between compact Hausdorff spaces. Example 1.6B shows that noninjective cover maps introduce new constraints on self-overlaps.

## 1.7 From the equalizer to a concrete site

On the compact Hausdorff site, the matching conditions first give a gluing of the underlying sets. The next chapter shows that covers can be pulled back and uses the quotient topology to make this gluing a continuous map.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-1)

<div data-mb-exercise="v1-1-1">

**Exercise 1.1.** Prove that a sheaf $F$ is a separated presheaf.

</div>

<div data-mb-exercise="v1-1-2">

**Exercise 1.2.** Suppose $\mathcal C$ has fiber products. Write out in full the equalizer expressing the sheaf condition for a three-member cover $\{U_1,U_2,U_3\}\to U$.

</div>

<div data-mb-exercise="v1-1-3">

**Exercise 1.3.** Let $X$ be a topological space. Explain why the intersections in the usual sheaf condition for open covers are the fiber products $U_i\times_U U_j$.

</div>

<div data-mb-exercise="v1-1-4">

**Exercise 1.4.** Give an example of a presheaf satisfying uniqueness of gluing on covers for which existence of gluing fails.

</div>

<div data-mb-exercise="v1-1-5">

**Exercise 1.5.** Let $F$ be a sheaf on the compact Hausdorff test site. Write down the equalizer for the empty cover and prove $F(\varnothing)\cong *$. For the constant presheaf in Boundary Case 1.6A, check the cover $\{\operatorname{id}_{\varnothing}\}$ separately and describe the condition it imposes on $F(\varnothing)$.

</div>
