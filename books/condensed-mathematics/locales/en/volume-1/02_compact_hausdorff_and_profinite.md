# Chapter 2 — Compact Hausdorff and Profinite Spaces

Given finitely many jointly surjective maps from compact Hausdorff spaces to $S$, we can combine them into a single quotient map and descend continuous functions compatible on the fibers to $S$. We first check that covers admit pullback and compose. We then use the quotient topology to prove the sheaf condition for representable presheaves. Finally, we consider profinite spaces, which are built from finite discrete quotients. For example, on the cover of a circle by its closed upper and lower semicircles, the matching conditions must be checked separately at each common endpoint.

## 2.1 The category of compact Hausdorff spaces

**Definition 2.1.** Let $\mathbf{CHaus}_\kappa$ denote a skeleton of compact Hausdorff spaces whose underlying sets have cardinality less than the $\kappa$ fixed in Appendix A. Morphisms are continuous maps. This chapter abbreviates the category to $\mathbf{CHaus}$. All limits and covers are calculated at the fixed size level.

Taking a skeleton means choosing one representative of every homeomorphism class. We may perform the usual topological constructions and then pass to the chosen representative by a homeomorphism. A finite product of finitely many sets of cardinality less than an infinite cardinal $\kappa$, and any subset of such a product, still has cardinality less than $\kappa$. Thus finite limits stay at the same level.

**Proposition 2.2.** The category $\mathbf{CHaus}$ has finite limits.

**Proof.** The terminal object is the one-point space $*$, which is compact Hausdorff. A product $X\times Y$ of two compact Hausdorff spaces is again compact Hausdorff. Given two continuous maps

$$
f,g:X\to Y,
$$

their equalizer is

$$
\operatorname{Eq}(f,g)=\{x\in X\mid f(x)=g(x)\}.
$$

Since $Y$ is Hausdorff, its diagonal $\Delta_Y\subset Y\times Y$ is closed. The map $(f,g):X\to Y\times Y$ is continuous, so the equalizer is a closed subspace of $X$ and is again compact Hausdorff. All finite limits can be constructed from the terminal object, finite products, and equalizers. $\square$

## 2.2 Finite jointly surjective covers

**Definition 2.3.** Let $S\in\mathbf{CHaus}$. A finite family of morphisms

$$
\{S_i\to S\}_{i=1}^n,\qquad n\ge 0,
$$

is a finite jointly surjective cover if the induced map

$$
\coprod_{i=1}^n S_i\longrightarrow S
$$

is surjective on the underlying sets.

Here $\coprod$ denotes the finite disjoint union. A finite disjoint union of compact Hausdorff spaces is compact Hausdorff. For $n=0$ the source is empty, so the empty family covers exactly $S=\varnothing$.

**Source.** This convention follows the finite jointly surjective topology in Definitions 1.2 and 2.1 of S26. The explicit sheaf conditions there include $F(\varnothing)=*$. Appendix A explains the cardinal bound in this book.

**Proposition 2.4.** Finite jointly surjective covers are stable under pullback.

**Proof.** Let $\{S_i\to S\}_{i=1}^n$ be a finite jointly surjective cover and $T\to S$ any continuous map. We must show that

$$
\{T\times_S S_i\to T\}_{i=1}^n
$$

is jointly surjective.

If $n=0$, then $S=\varnothing$, and the existence of $T\to S$ forces $T=\varnothing$. The pullback is the empty family covering $T$. Assume henceforth $n>0$.

Take $t\in T$ and let $s$ be its image in $S$. Surjectivity of $\coprod_i S_i\to S$ gives an $i$ and a point $s_i\in S_i$ mapping to $s$. Then $(t,s_i)\in T\times_S S_i$ maps to $t$, proving joint surjectivity. The pullback family has the same finite number of members as the original one. $\square$

**Proposition 2.5.** Finite jointly surjective covers are stable under composition.

**Proof.** Suppose $\{S_i\to S\}_{i=1}^n$ is jointly surjective and that $\{S_{ij}\to S_i\}_{j=1}^{m_i}$ is jointly surjective for each $i$. Given $s\in S$, first choose $i$ and $s_i\in S_i$ mapping to $s$, then choose $j$ and $s_{ij}\in S_{ij}$ mapping to $s_i$. The composite sends $s_{ij}$ to $s$. Hence the composite family is jointly surjective. $\square$

Finite jointly surjective covers therefore give a pretopology on $\mathbf{CHaus}$. We denote the site by

$$
(\mathbf{CHaus},J_{\operatorname{surj}}).
$$

## 2.3 Surjections and quotient maps

The proof that representable presheaves are sheaves requires a basic topological fact.

**Lemma 2.6.** A surjective continuous map $q:X\to Y$ between compact Hausdorff spaces is closed and hence is a quotient map.

**Proof.** Let $C\subset X$ be closed. Since $X$ is compact, $C$ is compact. Its image $q(C)$ is compact by continuity and hence closed since $Y$ is Hausdorff. Thus $q$ is closed.

A surjective continuous closed map is a quotient map. In fact, if $U\subset Y$ and $q^{-1}(U)$ is open, then $X\setminus q^{-1}(U)=q^{-1}(Y\setminus U)$ is closed. Closedness and surjectivity of $q$ give that $q(q^{-1}(Y\setminus U))=Y\setminus U$ is closed. Thus $U$ is open. $\square$

**Corollary 2.7.** If $\{S_i\to S\}_{i=1}^n$ is a finite jointly surjective cover, then

$$
q:\coprod_{i=1}^n S_i\to S
$$

is a quotient map.

**Proof.** The finite disjoint union $\coprod_i S_i$ is compact Hausdorff, and $q$ is a surjective continuous map between compact Hausdorff spaces. Apply Lemma 2.6. $\square$

## 2.4 Representable presheaves are sheaves

**Theorem 2.8.** The site $(\mathbf{CHaus},J_{\operatorname{surj}})$ is subcanonical. That is, for every $K\in\mathbf{CHaus}$ the representable presheaf

$$
h_K(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,K)
$$

is a sheaf.

**Proof.** Let $\{S_i\to S\}_{i=1}^n$ be a finite jointly surjective cover and let

$$
q:\coprod_i S_i\to S
$$

be the induced quotient map.

First we prove uniqueness. Suppose $f,g:S\to K$ are continuous and for every $i$ we have

$$
f|_{S_i}=g|_{S_i}.
$$

Since $\coprod_i S_i\to S$ is surjective, $f$ and $g$ agree at every point, so $f=g$.

For existence, suppose we are given a family of continuous maps

$$
f_i:S_i\to K
$$

that are compatible on every fiber product $S_i\times_S S_j$.

$$
f_i\circ \operatorname{pr}_1
=
f_j\circ \operatorname{pr}_2.
$$

These maps assemble to a continuous map

$$
\tilde f:\coprod_i S_i\to K.
$$

Compatibility ensures that two points of $\coprod_i S_i$ with the same image under $q$ have the same image under $\tilde f$. Hence there is a unique map of sets

$$
f:S\to K
$$

such that

$$
\tilde f=f\circ q.
$$

Since $q$ is a quotient map and $\tilde f$ is continuous, $f$ is continuous by the definition of the quotient topology. Thus $f\in h_K(S)$ and restricts to $f_i$ on each $S_i$. This proves the sheaf condition. $\square$

The theorem explains the choice of finite jointly surjective covers. With these covers the Yoneda embedding makes compact Hausdorff spaces themselves into condensed sets.

## 2.5 Profinite spaces

**Definition 2.9.** A profinite space is an inverse limit of finite discrete spaces. It can be represented by a directed system of finite discrete quotients, with maps from finer to coarser quotients. A point of the limit is a compatible family of points of the quotients, and its topology comes from their product topology. Equivalently, a profinite space is compact, Hausdorff, and totally disconnected.

Write $\mathbf{ProFin}_\kappa$ for the category of profinite spaces at the fixed size level. We abbreviate it to $\mathbf{ProFin}$ in this volume.

**Remark 2.10.** Total disconnectedness means that every connected component is a singleton. A clopen set is a subset that is both open and closed. In a compact Hausdorff space the connected component of a point is the intersection of all clopen sets containing the point. It follows that a totally disconnected compact Hausdorff space has a clopen basis. Exercise 2.5 verifies this step, and Appendix N.6 constructs the inverse limit from finite clopen partitions. [Equivalent characterizations of profinite spaces](https://stacks.math.columbia.edu/tag/08ZY)

**Proposition 2.11.** A finite discrete space is profinite. Closed subspaces and finite products of profinite spaces are profinite.

**Proof.** A finite discrete space is the limit of the trivial inverse system consisting of itself. If $X=\varprojlim_i X_i$ and $Y=\varprojlim_j Y_j$, with $X_i$ and $Y_j$ finite discrete, then

$$
X\times Y\simeq \varprojlim_{i,j}(X_i\times Y_j),
$$

and $X_i\times Y_j$ is finite discrete. A closed subspace remains compact Hausdorff, and total disconnectedness is inherited by subspaces. Thus a closed subspace remains profinite. $\square$

## 2.6 Why profinite spaces appear

If we choose profinite domains for the maps in a cover, finite clopen partitions can be used in the calculation of sections. Proposition 2.11 also ensures that the overlaps of these covering spaces over a compact Hausdorff base are profinite. Chapter 5 uses this property to restrict sheaves on compact Hausdorff spaces to a smaller test site.

## 2.7 Quotient maps give a subcanonical site

Finite limits allow covers to be pulled back. The stability of finite jointly surjective families gives a pretopology. Surjections from compact spaces to Hausdorff spaces are quotient maps, so compatible families glue to continuous maps. Hence

$$
(\mathbf{CHaus},J_{\operatorname{surj}})
$$

is a subcanonical site. Profinite spaces provide finite discrete approximations to the same geometry. The next chapter uses these results directly to define

$$
\mathbf{CondSet}_\kappa
=
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}}).
$$

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-2)

<div data-mb-exercise="v1-2-1">

**Exercise 2.1.** Prove that a finite disjoint union of compact Hausdorff spaces is compact Hausdorff.

</div>

<div data-mb-exercise="v1-2-2">

**Exercise 2.2.** Given maps $X\to Z\leftarrow Y$ in $\mathbf{CHaus}$, prove that $X\times_ZY$ is a closed subspace of $X\times Y$.

</div>

<div data-mb-exercise="v1-2-3">

**Exercise 2.3.** In the proof of Theorem 2.8, explain in detail how compatibility makes $\tilde f$ constant on the equivalence classes of $q$.

</div>

<div data-mb-exercise="v1-2-4">

**Exercise 2.4.** Let $A$ be an infinite discrete set. Is it a compact Hausdorff space? Is it profinite? Justify your answers.

</div>

<div data-mb-exercise="v1-2-5">

**Exercise 2.5.** Using the characterization of connected components in Remark 2.10, prove that a totally disconnected compact Hausdorff space has a clopen basis.

</div>

<div data-mb-exercise="v1-2-6">

**Exercise 2.6.** Check the pretopology axioms for pullback and composition when the empty family covers $\varnothing$. Check this degenerate case separately in Theorem 2.8.

</div>
