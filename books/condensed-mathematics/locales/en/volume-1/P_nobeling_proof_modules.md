# Appendix P — Proofs Related to Nöbeling's Theorem

## P.0 Purpose

Solid theory uses Nöbeling's theorem, which states that

$$
C(S,\mathbb Z)
$$

is a free abelian group for every profinite space $S$. Appendix F explains its role in solid calculations. Here we break the proof into finite and countable cases, the transfinite induction for the general case, and the concrete formula by which the theorem enters the study of solid objects.

We use Asgeirsson's formalization for the full general case. This appendix proves the finite and countable cases and explains what the induction requires in general.

## P.1 The finite and countable profinite cases

For a finite discrete set $S$,

$$
C(S,\mathbb Z)\cong\mathbb Z^S
$$

is a finite-rank free abelian group.

Let

$$
S=\varprojlim_n S_n
$$

be a countable inverse limit of finite discrete $S_n$ with surjective transition maps $S_{n+1}\to S_n$. Then

$$
C(S,\mathbb Z)=\varinjlim_n C(S_n,\mathbb Z),
$$

because every continuous function from a compact space to discrete $\mathbb Z$ has finite image and clopen fibers, so it factors through some finite quotient $S_n$.

**Proposition P.1 (freeness for countable towers).** In this countable presentation, $C(S,\mathbb Z)$ is free abelian.

**Proof.** Each

$$
C(S_n,\mathbb Z)
$$

is finite free. Surjectivity of $S_{n+1}\to S_n$ induces an injection

$$
C(S_n,\mathbb Z)\hookrightarrow C(S_{n+1},\mathbb Z).
$$

Write $q:S_{n+1}\to S_n$ for the transition map. Choose one point of each fiber to get a continuous section $s:S_n\to S_{n+1}$. Pullback along $s$ gives a homomorphism

$$
C(S_{n+1},\mathbb Z)\to C(S_n,\mathbb Z)
$$

left inverse to $q^*$. Hence

$$
C(S_{n+1},\mathbb Z)\cong C(S_n,\mathbb Z)\oplus Q_n
$$

with $Q_n$ finite free. Induction gives

$$
\varinjlim_nC(S_n,\mathbb Z)
\cong
C(S_0,\mathbb Z)\oplus\bigoplus_{n\ge0}Q_n,
$$

so the group is free. $\square$

## P.2 Transfinite filtrations for general profinite spaces

Every profinite space is a cofiltered inverse limit of finite discrete quotients. Its function group is a filtered colimit of the groups of functions on finite quotients.

$$
C(S,\mathbb Z)=\varinjlim_{S\to T,\ T\ \mathrm{finite}}C(T,\mathbb Z).
$$

This system need not be a countable chain, so P.1 cannot be applied directly.

**Input theorem P.2 (filtration form of Nöbeling's theorem).** For every profinite $S$, there is an ordinal $\lambda$ and a filtration by subgroups $(F_\alpha)_{\alpha\le\lambda}$ satisfying

$$
0=F_0\subseteq F_1\subseteq\cdots\subseteq F_\lambda=C(S,\mathbb Z).
$$

At every nonzero limit ordinal $\beta\le\lambda$, we have $F_\beta=\bigcup_{\alpha<\beta}F_\alpha$. Each successor quotient $F_{\alpha+1}/F_\alpha$ for $\alpha<\lambda$ is free abelian.

**Source.** The Nöbeling theorem of A23 constructs a basis of $C(S,\mathbb Z)$. Well-order the basis and take $F_\alpha$ as the span of an initial segment to get the stated filtration. The content of the construction comes from the transfinite induction in the original paper. The following lemma shows why such a filtration suffices to recover a free basis.

## P.3 From a filtration to a basis

**Lemma P.3 (transfinite free extension).** Let $(F_\alpha)_{\alpha\le\lambda}$ be an increasing filtration beginning at zero and satisfying the limit and successor conditions of P.2. Then $F_\lambda$ is free.

**Proof.** Start with the empty basis of $F_0=0$. Since the successor quotient is free, the short exact sequence

$$
0\to F_\alpha\to F_{\alpha+1}\to F_{\alpha+1}/F_\alpha\to0
$$

splits. Let $Q_\alpha$ be the complementary summand chosen by a splitting. Then

$$
F_{\alpha+1}\cong F_\alpha\oplus Q_\alpha,
$$

Combine bases of $F_\alpha$ and $Q_\alpha$ to obtain a basis of $F_{\alpha+1}$. At a limit stage take the union of the previous bases. Every group element belongs to an earlier $F_\alpha$, and every finite linear relation lies at some earlier stage as well. Thus the union generates and is linearly independent. Transfinite induction gives a basis of $F_\lambda$. $\square$

**Remark P.4.** The splittings use freeness of each successor quotient.

## P.4 Use in solid calculations

For a profinite $S$, Scholze's free solid object satisfies

$$
\mathbb Z^\square[S]\simeq \prod_{i\in I}\underline{\mathbb Z}
$$

where $I$ is a basis of $C(S,\mathbb Z)$.

**Proposition P.5 (restriction along coordinate inclusions).** For a condensed abelian group $A$, restriction along each coordinate inclusion gives a map

$$
\operatorname{Hom}\left(\prod_{i\in I}\underline{\mathbb Z},A\right)
\to
\prod_{i\in I} A(*).
$$

For $I=\mathbb N$ and $A=\underline{\mathbb Z}$, it is the inclusion $\bigoplus_{\mathbb N}\mathbb Z\hookrightarrow\prod_{\mathbb N}\mathbb Z$.

**Proof.** Each coordinate inclusion $\underline{\mathbb Z}\to\prod_I\underline{\mathbb Z}$ is zero in all the other coordinates. Compose a morphism with each inclusion and use $\operatorname{Hom}(\underline{\mathbb Z},A)\cong A(*)$ to obtain the stated restriction map.

For $I=\mathbb N$ put $G=\prod_{\mathbb N}\mathbb Z_{\mathrm{disc}}$ with the product topology. Then $\underline G=\prod_{\mathbb N}\underline{\mathbb Z}$, since $S\to G$ is continuous precisely when each coordinate map is continuous. The group $G$ is metrizable and hence $\kappa$-compactly generated. Indeed, for a point where a set containing the point fails to be a neighborhood, choose a sequence outside the set tending to the point. The sequence and its limit form a countable compact test space detecting the failure. By Theorem 3.16 the condensed homomorphisms into $\underline{\mathbb Z}$ are exactly the continuous group homomorphisms $G\to\mathbb Z_{\mathrm{disc}}$.

The kernel of a continuous homomorphism contains a neighborhood of zero restricting only finitely many coordinates, so the homomorphism factors through projection to those coordinates. Conversely, any finitely supported family of coefficients gives a continuous homomorphism. Restriction along the coordinate inclusions reads off these coefficients. Thus the restriction map is the inclusion of the finitely supported families into all families. $\square$

**Scope P.6.** A basis of $C(S,\mathbb Z)$ requires a choice, so the isomorphism of $\mathbb Z^\square[S]$ with a product $\prod_I\underline{\mathbb Z}$ is noncanonical. The universal property makes the constructions in solid theory independent of that choice.

## Exercises

1. Prove that a continuous map $S\to\mathbb Z$ factors through a finite discrete quotient.
2. Give the rank of $Q_n$ in Proposition P.1.
3. Prove that linear independence is preserved at a limit stage in Lemma P.3.
4. Explain how Nöbeling's theorem enters the calculation of product-form measure objects and compact projective generators.
