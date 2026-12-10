# Chapter 4 — Condensed Abelian Groups

The map $j:\mathbb R_{\rm disc}\to\mathbb R$ from the [preface](00_preface_and_plan.md) is an epimorphism of topological abelian groups. Is the induced condensed morphism still epic? To answer, we first put pointwise group structures on the condensed site and then read the epimorphism criterion from the sheafified cokernel.

## 4.1 Definition

**Definition 4.1.** A condensed abelian group is an abelian-group-valued sheaf on the site

$$
(\mathbf{CHaus},J_{\operatorname{surj}})
$$

that is, a contravariant functor

$$
A:\mathbf{CHaus}^{\operatorname{op}}\to \mathbf{Ab}
$$

such that after forgetting the abelian group structures the composite

$$
\mathbf{CHaus}^{\operatorname{op}}
\xrightarrow{A}
\mathbf{Ab}
\to
\mathbf{Set}
$$

is a condensed set.

We denote the category of condensed abelian groups by

$$
\mathbf{CondAb}.
$$

Equivalently, for every finite jointly surjective cover $\{S_i\to S\}_{i=1}^n$, the sequence

$$
A(S)\longrightarrow \prod_i A(S_i)
\rightrightarrows
\prod_{i,j}A(S_i\times_S S_j)
$$

is an equalizer in $\mathbf{Ab}$.

**Remark 4.2.** The forgetful functor $\mathbf{Ab}\to\mathbf{Set}$ computes equalizers on underlying sets. Both restriction maps are homomorphisms, so the matching families form a subgroup of the product and gluing is a homomorphism.

## 4.2 Group objects in condensed sets

**Proposition 4.3.** Condensed abelian groups are equivalent to abelian group objects in $\mathbf{CondSet}$.

**Proof.** The objectwise product of two condensed sets satisfies the sheaf condition because matching families in its two coordinates glue separately. The terminal object is the singleton sheaf. For an abelian-group-valued sheaf $A$, each $A(S)$ is an abelian group. Addition, zero, and negation give natural transformations

$$
A\times A\to A,\qquad \underline *\to A,\qquad A\to A,
$$

satisfying the abelian group axioms. These axioms are commuting diagrams that hold at every $S$, so they hold in $\mathbf{CondSet}$.

Conversely, if $X$ is an abelian group object in $\mathbf{CondSet}$, its structure maps give an abelian group structure on each $X(S)$. Restriction along each morphism $S'\to S$ respects the group operations, so we get a functor $\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}$. The sheaf condition already holds because $X$ is a condensed set. The two constructions are inverse. $\square$

## 4.3 Examples from topological abelian groups

**Definition 4.4.** Let $G$ be a $\mathcal U$-small topological abelian group. Define

$$
\underline G(S)=\operatorname{Cont}(S,G),
\qquad S\in\mathbf{CHaus}.
$$

Continuity of addition and negation in $G$ makes $\operatorname{Cont}(S,G)$ an abelian group, with pointwise addition

$$
(\varphi+\psi)(s)=\varphi(s)+\psi(s).
$$

**Proposition 4.5.** For any topological abelian group $G$, $\underline G$ is a condensed abelian group.

**Proof.** Proposition 3.7 proves the sheaf condition for the underlying presheaf of sets. Pointwise addition, zero, and negation commute with the restriction maps, giving an abelian-group-valued sheaf. $\square$

**Example 4.6.** Give an ordinary abelian group $M$ the discrete topology. Then $\underline M$ is a condensed abelian group. For a nonempty connected compact Hausdorff space $S$ we have

$$
\underline M(S)\cong M.
$$

For a finite discrete space $S=\{1,\dots,n\}$, we have

$$
\underline M(S)\cong M^n.
$$

## 4.4 Kernels and cokernels

For a presheaf of abelian groups $F$, write $aF$ for its sheafification. There is a natural map $F\to aF$, along which every presheaf morphism from $F$ to a sheaf $A$ extends uniquely to a sheaf morphism $aF\to A$. By [Appendix H](H_exact_sheafification_and_derived_tools.md#h1-matching-families-and-the-plus-construction), sections of $aF$ are represented locally by sections of $F$. An element of $F(S)$ becomes zero in $aF(S)$ if and only if there is a cover on which its restrictions are zero (Lemma H.5). The constructions below use both the extension property and this local test.

**Theorem 4.7.** The category $\mathbf{CondAb}$ is abelian.

**Proof.** This is a special case of Corollary H.7 of [Appendix H](H_exact_sheafification_and_derived_tools.md). Concretely, let $f:A\to B$ be a sheaf morphism. Its kernel is computed objectwise.

$$
(\ker f)(S)=\ker(A(S)\to B(S)).
$$

Its cokernel is the sheafification of the presheaf

$$
S\longmapsto \operatorname{coker}(A(S)\to B(S)),
$$

whose universal property follows from the adjunction between sheafification and inclusion. Corollary H.7 establishes the abelian category axioms using the exactness of sheafification. $\square$

**Caution 4.8.** Let $b\in B(S)$. Its class in the cokernel presheaf restricts to zero along $S_i\to S$ exactly when $b|_{S_i}$ comes from $A(S_i)$. Thus $b$ vanishes in the cokernel sheaf exactly when there is a cover with such lifts.

## 4.5 The local criterion for epimorphisms

**Definition 4.9.** A morphism $f:A\to B$ is surjective in $\mathbf{CondAb}$ if it is an epimorphism in that abelian category, equivalently if its cokernel is zero.

By Proposition C.3 of [Appendix C](C_sheaves_of_abelian_groups.md), $f$ is epic if and only if for every test space $S$ and $b\in B(S)$ there is a cover $\{S_i\to S\}$ such that each $b|_{S_i}$ comes from an element $a_i\in A(S_i)$.

**Example 4.9A.** The map $\underline j:\underline{\mathbb R_{\rm disc}}\to\underline{\mathbb R}$ is monic. Its value on each test space is injective, so its objectwise kernel is zero. Use the convergent-sequence space $S$ from the preface with $a(n)=1/n$ and $a(\infty)=0$. This family has no lift along $j$ on any finite jointly surjective cover. By the criterion above, $\underline j$ fails to be epic. By Lemma H.5 of Appendix H, $a$ represents a nonzero section in its cokernel sheaf.

## 4.6 Free condensed abelian groups

There is a forgetful functor

$$
U:\mathbf{CondAb}\to \mathbf{CondSet}.
$$

taking a condensed abelian group to its underlying condensed set.

**Definition 4.10.** Suppose there is a condensed abelian group $\mathbb Z[X]$ with a morphism

$$
X\to U(\mathbb Z[X])
$$

giving a natural bijection for every $A\in\mathbf{CondAb}$.

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)),
$$

We then call $\mathbb Z[X]$ the free condensed abelian group on the condensed set $X$.

**Remark 4.11.** In a general sheaf category the free abelian group object is obtained by forming the free abelian group objectwise and then sheafifying. We will focus on $X=\underline S$, for which the objects $\mathbb Z[\underline S]$ serve as important generators of condensed abelian groups.

## 4.7 Objectwise kernels and local cokernels

Kernels are computed objectwise. To decide whether a section vanishes in the cokernel, check whether it lifts on a cover. Chapter 5 restricts the site to profinite spaces. Chapter 6 then identifies the test objects over which every cover splits.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-4)

<div data-mb-exercise="v1-4-1">

**Exercise 4.1.** Prove that the construction in Proposition 4.3 taking a group object to an abelian-group-valued sheaf yields a contravariant functor to $\mathbf{Ab}$.

</div>

<div data-mb-exercise="v1-4-2">

**Exercise 4.2.** Let $G$ be a topological abelian group. Prove that pointwise addition on $\operatorname{Cont}(S,G)$ makes $\underline G(S)$ an abelian group and that the restriction maps are homomorphisms.

</div>

<div data-mb-exercise="v1-4-3">

**Exercise 4.3.** Let $f:A\to B$ be a morphism of condensed abelian groups. Prove that the objectwise kernel $\ker f$ satisfies the sheaf condition.

</div>

<div data-mb-exercise="v1-4-4">

**Exercise 4.4.** Let $\pi:\mathbb R\to\mathbb R/\mathbb Z$ be the quotient map. Cover $\mathbb R/\mathbb Z$ by closed arcs admitting continuous sections and prove that $\underline\pi$ is epic in $\mathbf{CondAb}$. Explain why the identity section on $\mathbb R/\mathbb Z$ admits no global lift.

</div>
