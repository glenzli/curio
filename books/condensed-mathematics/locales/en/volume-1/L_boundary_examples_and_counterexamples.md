# Appendix L — Boundary Examples and Counterexamples

## L.0 Purpose

Counterexamples explain where the hypotheses of the foundational results of Volume I matter. This appendix collects five such cases.

1. A sheaf epimorphism can fail to be objectwise surjective.
2. A separated presheaf can fail the gluing existence condition.
3. Without cover density, restriction can lose overlaps needed for gluing.
4. Ordinary tensor products can fail to preserve infinite products.
5. Topological abelian groups can fail the abelian category axioms.

Each example marks a limit of the direct analogy with point-set topology or ordinary algebra.

## L.1 A sheaf epimorphism that fails to be surjective on sections

Let $X=S^1$ and consider the sheaves on the topological space $X$ given by

$$
\mathcal C^0_\mathbb R(U)=\{U\to\mathbb R\text{ continuous}\},
$$

$$
\mathcal C^0_{S^1}(U)=\{U\to S^1\text{ continuous}\}.
$$

Exponentiation gives the sheaf morphism

$$
\exp(2\pi i-):\mathcal C^0_\mathbb R\to\mathcal C^0_{S^1}.
$$

**Proposition L.1.** This morphism is a sheaf epimorphism on the open-set site and fails to be surjective upon evaluation on the whole open set $X$.

**Proof.** Let $U$ be open and $g:U\to S^1$ continuous. Every $u\in U$ has a neighborhood $V$ such that $g|_V$ lands in the complement of a point in $S^1$. This arc admits a continuous branch of the argument, so $g|_V=\exp(2\pi if_V)$. This gives local surjectivity and hence a sheaf epimorphism.

Take the section $g=\operatorname{id}_{S^1}$ over the whole space. If it had a continuous lift $f:S^1\to\mathbb R$, then $t\mapsto f(\exp(2\pi it))-t$ would be continuous and integer-valued on $[0,1]$, and hence constant. But $\exp(2\pi i\cdot 0)=\exp(2\pi i\cdot1)$ makes its endpoint values differ by $1$, a contradiction. $\square$

Here evaluation refers to $X$ on the open-set site. The condensed global sections defined in Chapter 3 are evaluated at a point. Local lifting of the same exponential on the condensed site uses a cover by closed arcs. [Solution to Exercise 4.4](SOLUTIONS.md#compact-parameters-and-local-lifting)

## L.2 A separated presheaf that fails gluing

Let $X$ be disconnected, for example $X=U\sqcup V$ with $U,V$ nonempty and clopen. Define the presheaf

$$
F(W)=\{\text{constant functions }W\to\mathbb Z\}.
$$

The restriction maps are ordinary restrictions of functions.

**Proposition L.2.** The presheaf $F$ is separated and fails the sheaf condition.

**Proof.** If two constant functions agree when restricted to a cover, they agree on every point and hence agree as functions. This gives separatedness.

On the cover $X=U\cup V$, take $s_U=0\in F(U)$ and $s_V=1\in F(V)$. Since $U\cap V=\varnothing$, the compatibility condition is empty. A sheaf would give a gluing $s\in F(X)$. But every allowed function on $X$ is constant and cannot take $0$ on $U$ and $1$ on $V$. Hence $F$ fails the sheaf condition. $\square$

**Significance.** The sheaf condition asks for both existence and uniqueness. Separatedness checks only uniqueness.

## L.3 What can fail in comparison with a subsite

**Example L.3 (an overlap the subsite cannot cover).** In the open-set site of the discrete space $X=\{a,b,c\}$, put $U=\{a,b\}$ and $V=\{b,c\}$. Let $\mathcal B$ be the full subcategory with objects $X,U,V$. The family $\{U,V\}$ covers $X$, but no object of $\mathcal B$ covers the overlap $\{b\}$. In fact, no object of $\mathcal B$ maps to both $U$ and $V$.

**Conclusion L.4.** In this example the sheaf $F$ of continuous maps into the discrete set $\{0,1\}$ has the covering equalizer

$$
F(X)\to F(U)\times F(V)\rightrightarrows F(U\cap V)
$$

whereas $F|_{\mathcal B}$ fails gluing for $\{U,V\}$ if matching is checked only along arrows in $\mathcal B$.

**Proof.** Take the constant function $0$ on $U$ and $1$ on $V$. Since no object in $\mathcal B$ maps into both opens, the two local functions pass the subcategory's matching test. A glued function on $X$ would have to be both $0$ and $1$ at $b$, so no gluing exists. $\square$

Under the cover-density hypothesis of Appendix B, each overlap is covered by objects of $\mathcal D$. Matching can then be checked on those objects term by term.

## L.4 Ordinary tensor products can fail to preserve infinite products

Consider the natural map

$$
\left(\prod_{n\ge1}\mathbb Z\right)\otimes_\mathbb Z\mathbb Q
\to
\prod_{n\ge1}\mathbb Q.
$$

**Proposition L.5.** This map fails to be surjective.

**Proof.** Any element of the left-hand side is a finite sum

$$
\sum_{k=1}^r a^{(k)}\otimes q_k,
\qquad
a^{(k)}\in\prod_n\mathbb Z,\ q_k\in\mathbb Q.
$$

Take an integer $N>0$ such that all $Nq_k\in\mathbb Z$. Then each coordinate of the image in $\prod_n\mathbb Q$ belongs to $\frac1N\mathbb Z$.

The sequence

$$
\left(1,\frac12,\frac13,\ldots\right)\in\prod_{n\ge1}\mathbb Q
$$

has no such common denominator. For any fixed $N$, choose $n>N$ with $n\nmid N$ and then $1/n\notin\frac1N\mathbb Z$. Hence the sequence is outside the image. $\square$

**Significance.** Infinite products are where the solid tensor product must improve on the behavior of the ordinary tensor.

## L.5 Failure of an abelian category axiom for topological abelian groups

Let $\mathbf{TopAb}$ be the category of topological abelian groups. Write $\mathbb R_{\mathrm{disc}}$ for the additive group with the discrete topology and $\mathbb R_{\mathrm{std}}$ for the group with its usual topology. The identity group homomorphism

$$
u:\mathbb R_{\mathrm{disc}}\to\mathbb R_{\mathrm{std}}
$$

is continuous because its source is discrete.

**Proposition L.6.** With the natural topologies on cokernels, images, and coimages, exactness in $\mathbf{TopAb}$ fails the stability properties of an abelian category.

**Proof.** The kernel of $u$ is $0$, so its coimage is

$$
\operatorname{coim}(u)=\mathbb R_{\mathrm{disc}}/0=\mathbb R_{\mathrm{disc}}.
$$

Its algebraic image is all of $\mathbb R$, with the subspace topology of the codomain. Thus

$$
\operatorname{im}(u)=\mathbb R_{\mathrm{std}}.
$$

canonical map

$$
\operatorname{coim}(u)\to\operatorname{im}(u)
$$

The canonical map from coimage to image is the identity bijection

$$
\mathbb R_{\mathrm{disc}}\to\mathbb R_{\mathrm{std}}.
$$

It is continuous but fails to be a homeomorphism. The inverse $\mathbb R_{\mathrm{std}}\to\mathbb R_{\mathrm{disc}}$ is discontinuous because $\{0\}$ is open in the discrete topology and fails to be open in the usual topology. Hence the canonical comparison from coimage to image is not an isomorphism. An abelian category requires this comparison to be an isomorphism for every morphism, so $\mathbf{TopAb}$ is not abelian. $\square$

**Scope.** This example establishes the failure just described. A systematic study of topological abelian groups would use a framework such as quasi-abelian or exact categories.

## L.6 Exercises

**Exercise L.1.** Suppose a continuous map $g:S^1\to S^1$ has nonzero winding number $m$. Prove that it has no global continuous argument, that is, there is no continuous $f:S^1\to\mathbb R$ with $\exp(2\pi if)=g$.

**Exercise L.2.** Modify L.2 to construct a presheaf for which gluing exists but need not be unique.

**Exercise L.3.** Give a basis of open sets $\mathcal B$ containing the empty set and closed under binary intersections. Write the matching condition on this basis and explain how to reconstruct sections on every open set from a sheaf on the basis.

**Exercise L.4.** Replace $\mathbb Q$ by $\mathbb Z[1/p]$ in Proposition L.5 and decide whether the resulting map is surjective.
