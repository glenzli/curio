# Chapter 42 — Factorization Homology, $E_n$-Algebras, and Nonabelian Poincaré Duality

Given an algebraic value on each small disk, how can we compute the value on the whole manifold? The circle gives a minimal gluing example. Cover it by two open arcs with two overlap components, giving the left and right actions of the algebra. We define the construction by the higher colimits of [Chapter 18](18_limits_adjunctions_in_infinity_categories.md), then use excision to compute Hochschild homology from this example.

## 42.1 The disk category and $E_n$-algebras

**Definition 42.1.** Let $\operatorname{Disk}^{fr}_n$ be the symmetric monoidal $\infty$-category of finite disjoint unions of copies of $\mathbb R^n$ with their standard framing, with disjoint union as tensor product. Morphisms are smooth open embeddings with a specified compatibility homotopy between the framing pulled back by the derivative and the framing on the source. We abbreviate this category as $\operatorname{Disk}_n$. For another tangential structure, use the same structure for disks and manifolds.

**Definition 42.2.** Let $C^\otimes$ be a symmetric monoidal $\infty$-category. An $E_n$-algebra in $C$ is a symmetric monoidal functor

$$
A:\operatorname{Disk}_n\to C.
$$

Write $\operatorname{Alg}_{E_n}(C)$ for their $\infty$-category.

**Proposition 42.3.** For an $E_n$-algebra $A$, the value of $A$ on the single disk $\mathbb R^n$ determines its values on objects of $\operatorname{Disk}_n$.

**Proof.** The symmetric monoidal structure gives

$$
A\left(\bigsqcup_{i\in I}\mathbb R^n\right)\simeq\bigotimes_{i\in I}A(\mathbb R^n).
$$

The empty union gives the tensor unit. To specify the functor on morphisms also requires multiplications induced by embeddings of multiple disks, with their coherences. $\square$

## 42.2 Defining factorization homology by Kan extension

**Definition 42.4.** Let $\operatorname{Mfld}^{fr}_n$ be the symmetric monoidal $\infty$-category of framed smooth $n$-manifolds and framed open embeddings. The arrows include the framing compatibility homotopy of Definition 42.1. The tensor product is disjoint union. We abbreviate the category as $\operatorname{Mfld}_n$ and write its inclusion as

$$
i:\operatorname{Disk}_n\hookrightarrow\operatorname{Mfld}_n.
$$

**Definition 42.5.** Suppose the underlying category of $C^\otimes$ is presentable and the tensor product preserves small colimits separately. The factorization homology of an $E_n$-algebra $A:\operatorname{Disk}_n\to C$ is the left Kan extension of $A$ along $i$, with value at $M$ given by

$$
\int_M A\simeq\operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_{n/M}}A(U).
$$

The index objects are embeddings of finite unions of disks into $M$. Each union gives a tensor product of values. The embeddings in the index diagram give the structure maps between them. The formula yields the symmetric monoidal structure of the extension.

**Proposition 42.6.** For $M=\mathbb R^n$ there is a natural equivalence

$$
\int_{\mathbb R^n}A\simeq A(\mathbb R^n).
$$

**Proof.** In $\operatorname{Disk}_{n/\mathbb R^n}$ the identity embedding is terminal. Its mapping space from any $U\hookrightarrow\mathbb R^n$ is contractible, so the pointwise colimit is $A(\mathbb R^n)$. $\square$

## 42.3 Disjoint union and the tensor product

**Proposition 42.7.** Factorization homology takes disjoint unions to tensor products

$$
\int_{M\sqcup N}A\simeq\left(\int_MA\right)\otimes\left(\int_NA\right).
$$

**Proof.** Each connected disk in an embedding into $M\sqcup N$ lies on exactly one side. This assignment splits the source into the two disk unions $U_M,U_N$. Morphisms and their compatibility homotopies in the slice preserve the assignment, since $M$ and $N$ are open and closed complements. Splitting and taking the disjoint union are inverse and give

$$
\operatorname{Disk}_{n/(M\sqcup N)}
\simeq \operatorname{Disk}_{n/M}\times\operatorname{Disk}_{n/N}.
$$

Over this product of indexing categories, the symmetric monoidality of $A$ gives coefficients $A(U_M)\otimes A(U_N)$. Take colimits over one side and then the other. The tensor product preserves both colimits separately, giving the equivalence. All parenthesizations and permutations of finite disjoint unions split the same source by its target components, so the comparisons inherit the monoidal coherences of $A$. $\square$

**Example 42.8.** If $M=\varnothing$, then

$$
\int_{\varnothing}A\simeq\mathbb 1_C.
$$

The empty disk union is the only one that embeds in the empty manifold. Hence the formula of Definition 42.5 yields the monoidal unit of $A$.

## 42.4 Excision

**Definition 42.9.** A collar gluing expresses $M$ as

$$
M=M_-\cup_{N\times\mathbb R}M_+.
$$

where $N$ is a transverse $(n-1)$-manifold, the overlap has specified product coordinates, and the framings agree there. A continuous map $M\to[-1,1]$ can encode these data, with the inverse image of the open interval a product collar along $N$ and with $M_-$ and $M_+$ the inverse images of $[-1,1)$ and $(-1,1]$, respectively.

**External Theorem 42.10 (Excision for factorization homology).** For an $E_n$-algebra $A$, the decomposition above induces a natural equivalence

$$
\int_MA\simeq
\left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
\left(\int_{M_+}A\right).
$$

**Proposition 42.11.** Suppose a manifold is obtained from local pieces of known value by finitely many collar gluings, and one knows the algebra values on the collars and the actions on both sides. Its factorization homology can then be computed step by step.

**Proof.** At each step, apply Theorem 42.10, replacing the two pieces by a relative tensor product over the value on the common collar. For initial pieces that are finite disjoint unions of disks, Propositions 42.6 and 42.7 give the values. $\square$

## 42.5 Gluing two open arcs into a circle

**External Theorem 42.12.** Let $C$ satisfy the presentability and tensor hypotheses of Definition 42.5. For $A\in\operatorname{Alg}_{E_1}(C)$, the circle with translation-invariant framing satisfies

$$
\int_{S^1}A\simeq A\otimes_{A^e}A\simeq HH(A),
\qquad A^e=A\otimes A^{op}.
$$

Cover $S^1$ by two open arcs whose intersection has two interval components, and use them for a collar gluing. Each arc gives a copy of $A$. In the collar coordinate the two overlap components have opposite directions, so their associative algebra is $A\otimes A^{op}$. The actions on the two sides are left and right multiplication on $A$. Excision gives the displayed relative tensor product. One computes $HH(A)$ by realizing the cyclic bar object $[m]\mapsto A^{\otimes(m+1)}$. This model comes from the bimodule bar resolution of $A$, in which the two outer free factors are absorbed by the other copy of $A$ upon taking the relative tensor product. See [Ayala–Francis, *Factorization homology of topological manifolds*, Theorem 3.19](https://arxiv.org/pdf/1206.5522#page=19).

**Proposition 42.13.** Under the hypotheses of Theorem 42.12, $HH(A)$ has a circle action induced by rotation.

**Proof.** Rotations preserve the framing and induce a coherent action on $\operatorname{Disk}_{1/S^1}$ and the pointwise colimit. Transport this action along the equivalence in Theorem 42.12 to $HH(A)$. $\square$

**Example 42.A (Conjugacy classes on the circle).** Regard a discrete group $G$ as an associative algebra under cartesian product in spaces and in ordinary sets. In spaces, the cyclic bar realization is the classifying space of an action groupoid. Its objects are elements of $G$ and its arrows are labeled conjugations $x\xrightarrow{h}h^{-1}xh$. Explicitly, an $m$-simplex $(g_0,\ldots,g_m)$ of the cyclic bar corresponds to a string of arrows starting at $x=g_1\cdots g_mg_0$ and labeled successively by $g_1,\ldots,g_m$. The first face changes the starting object to $g_1^{-1}xg_1$, an inner face multiplies adjacent labels, and the last face drops the last label and keeps $x$. Inserting the unit gives a degeneracy. The starting object and labels recover $g_0$, so this is an isomorphism of simplicial sets.

Each conjugacy orbit gives a connected component. In the component of $x$, the full subgroupoid on the object $x$ gives an equivalence with the one-object groupoid with automorphism group $C_G(x)=\{h\mid hx=xh\}$. In particular, for $G=S_3$ choose the identity, a transposition, and a 3-cycle. Their centralizers are $S_3,C_2,C_3$, respectively. Thus the space-valued factorization homology is $BS_3\sqcup BC_2\sqcup BC_3$. For set-valued factorization homology, geometric realization is the ordinary colimit and identifies vertices along edges, leaving the three conjugacy classes.

## 42.6 Nonabelian Poincaré duality

**Definition 42.14.** For $n\ge1$, an $E_n$-space $A$ is grouplike if $\pi_0(A)$ is a group under the induced $E_n$-multiplication.

**External Theorem 42.15 (Nonabelian Poincaré duality).** If $A$ is a grouplike $E_n$-space and $M$ is a framed $n$-manifold, possibly noncompact but using compact support, then

$$
\int_MA\simeq \operatorname{Map}_c(M,B^nA),
$$

Here $B^nA$ is the pointed $n$-fold delooping, and the right-hand side is the homotopy colimit over compact supports of the spaces of maps that are based outside the compact subset. The framing converts the section space for a general tangential structure into this mapping space. See [Ayala–Francis, Corollary 4.6](https://arxiv.org/pdf/1206.5522#page=27).

**Proposition 42.16.** For $M=\mathbb R^n$, nonabelian Poincaré duality agrees with Proposition 42.6.

**Proof.** Proposition 42.6 gives $\int_{\mathbb R^n}A\simeq A$. Take $n\ge1$ as in Definition 42.14. Closed balls are cofinal among compact supports. A map that is based off a closed ball is equivalent to a based map from the sphere formed by collapsing its boundary to a point. Enlarging the radius gives a collapse map of degree one between the quotient spheres, inducing an equivalence on based mapping spaces. Thus the compactly supported mapping space is

$$
\Omega^nB^nA\simeq A,
$$

with the last equivalence given by $A$ being grouplike and admitting an $n$-fold delooping. $\square$

## 42.7 Factorization algebras and local constancy

**Definition 42.17.** A prefactorization algebra on a manifold $M$ assigns a value $F(V)$ to each open $V$ and gives structure maps for finite pairwise disjoint opens $U_1,\ldots,U_k\subseteq V$ that respect permutations, units, and composition

$$
F(U_1)\otimes\cdots\otimes F(U_k)\longrightarrow F(V).
$$

**Definition 42.18.** A factorization algebra satisfies cosheaf descent for Weiss covers on its unary part. A Weiss cover of a nonempty open must contain each finite subset in some cover member. The descent colimit uses nonempty finite intersections and their unary inclusions. The factorization algebra is locally constant if every inclusion of disks induces an equivalence. It is multiplicative if the disjoint-union structure map $F(U_1)\otimes\cdots\otimes F(U_k)\to F(\bigsqcup_iU_i)$ is an equivalence.

**External Theorem 42.19.** Give $\mathbb R^n$ the standard framing, and take a target category satisfying the presentability and tensor conditions of Definition 42.5. In the unital multiplicative model, $E_n$-algebras classify locally constant factorization algebras on $\mathbb R^n$. The comparison takes the disk value to the algebra object and the structure maps of multidisk embeddings to the $E_n$-operations. See [Ginot, Theorem 9](https://arxiv.org/abs/1307.5213) and [Karlsson–Scheimbauer–Walde, Corollary 5.3.6](https://arxiv.org/abs/2403.19472).

**Proposition 42.20.** Let $M$ be a connected framed manifold. For the factorization algebra arising from the comparison of Theorem 42.19, factorization homology identifies with its global cosections on $M$.

**Proof.** On the framed manifold $M$, $A$ specifies the local disk data. The comparison theorem computes global cosections by homotopy extension of these data. Its pointwise colimit at $M$ is precisely Definition 42.5. See [Ginot, Theorem 8 and Example 19](https://arxiv.org/abs/1307.5213). $\square$

The two actions in the circle calculation return in [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md), which writes this gluing as a Morita trace. The companion book *Operad Theory: From Algebraic Operations to Infinity-Operads* develops Weiss indexing diagrams and multiplication over disjoint opens. [Chapter 20, Factorization algebras and geometric applications](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/operad-theory/20_factorization_algebras_fukaya_categories_and_geometry.md)

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-42)

<div data-mb-exercise="ct-42-1">

**Exercise 42.1.** Define $\operatorname{Disk}_n$.

</div>

<div data-mb-exercise="ct-42-2">

**Exercise 42.2.** Define an $E_n$-algebra as a symmetric monoidal functor.

</div>

<div data-mb-exercise="ct-42-3">

**Exercise 42.3.** Prove that the value of an $E_n$-algebra on finite disjoint unions of disks is determined by $A(\mathbb R^n)$.

</div>

<div data-mb-exercise="ct-42-4">

**Exercise 42.4.** Write the definition of factorization homology as a left Kan extension.

</div>

<div data-mb-exercise="ct-42-5">

**Exercise 42.5.** Prove $\int_{\mathbb R^n}A\simeq A(\mathbb R^n)$.

</div>

<div data-mb-exercise="ct-42-6">

**Exercise 42.6.** Prove $\int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA$.

</div>

<div data-mb-exercise="ct-42-7">

**Exercise 42.7.** State excision for factorization homology.

</div>

<div data-mb-exercise="ct-42-8">

**Exercise 42.8.** Explain how excision computes factorization homology of manifolds recursively.

</div>

<div data-mb-exercise="ct-42-9">

**Exercise 42.9.** State the relation between $\int_{S^1}A$ and Hochschild homology. Use Example 42.A to compute the space-valued and set-valued factorization homology for the discrete group $C_2$.

</div>

<div data-mb-exercise="ct-42-10">

**Exercise 42.10.** Explain the origin of the circle action on $HH(A)$.

</div>

<div data-mb-exercise="ct-42-11">

**Exercise 42.11.** Define a grouplike $E_n$-space.

</div>

<div data-mb-exercise="ct-42-12">

**Exercise 42.12.** State nonabelian Poincaré duality.

</div>

<div data-mb-exercise="ct-42-13">

**Exercise 42.13.** Check that nonabelian Poincaré duality agrees with the local calculation on $\mathbb R^n$.

</div>

<div data-mb-exercise="ct-42-14">

**Exercise 42.14.** Explain the disjoint-union multiplication, Weiss descent, and multiplicativity of a factorization algebra. State the hypotheses of the comparison of locally constant factorization algebras on $\mathbb R^n$ with $E_n$-algebras.

</div>
