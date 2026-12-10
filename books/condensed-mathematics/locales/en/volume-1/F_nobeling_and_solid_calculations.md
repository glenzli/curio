# Appendix F — Nöbeling's Theorem and Solid Calculations

## F.0 Purpose

Chapter 12 uses Nöbeling's theorem to obtain a large supply of projective generators of product form in solid abelian groups. We collect the relevant calculations here and prove directly verifiable special cases. The general theorem is an external input, used again in Volume II. The full proof in Bergman's version is in the cited source.

## F.1 Locally constant integer-valued functions

For a profinite set $S$, write

$$
C(S,\mathbb Z)
$$

for the abelian group of continuous functions $S\to\mathbb Z$ into the discrete integers.

**Proposition F.1.** If

$$
S=\varprojlim_i S_i
$$

is an inverse limit of finite discrete sets, then

$$
C(S,\mathbb Z)\cong\varinjlim_i C(S_i,\mathbb Z).
$$

**Proof.** The image of any continuous function $f:S\to\mathbb Z$ is compact and hence finite. The fibers $f^{-1}(n)$ for $n\in f(S)$ are clopen and give a finite clopen partition of $S$. The partition is pulled back from some finite quotient $S_i$, through which $f$ then factors. The map in the other direction is given by pullback. $\square$

**Proposition F.2.** If $S$ is a metrizable profinite space, then $C(S,\mathbb Z)$ is a free abelian group.

**Proof.** Choose a countable cofinal tower of finite quotients.

$$
S\to\cdots\to S_n\to S_{n-1}\to\cdots\to S_0.
$$

We then have

$$
C(S,\mathbb Z)=\varinjlim_n C(S_n,\mathbb Z).
$$

Each $C(S_n,\mathbb Z)$ is free of finite rank. If $q:S_{n+1}\to S_n$ is surjective, then pullback

$$
q^*:C(S_n,\mathbb Z)\hookrightarrow C(S_{n+1},\mathbb Z)
$$

turns a function into one that is constant on each fiber. Choose a point in each fiber. This splits $C(S_{n+1},\mathbb Z)$ into the functions constant along fibers and the part given by differences within fibers, so the image of $q^*$ is a direct summand.

Choosing a complement recursively at each step gives

$$
C(S,\mathbb Z)\cong C(S_0,\mathbb Z)\oplus\bigoplus_{n\ge0} Q_n
$$

where each $Q_n$ is free abelian of finite rank. Therefore $C(S,\mathbb Z)$ is free. $\square$

## F.2 Nöbeling's theorem

**Theorem F.3 (Nöbeling).** For every profinite set $S$, the abelian group $C(S,\mathbb Z)$ is free.

**Proof idea.** A countable tower cannot handle the nonmetrizable case. The proof of Nöbeling and Bergman embeds $S$ in a Cantor cube

$$
\{0,1\}^I
$$

and uses induction on a well-order of finite-support coordinate conditions to build a basis from indicators of clopen conditions. The key is to control the compatibility across infinitely many coordinates. A filtered union of free abelian groups can fail to be free in general.

The book uses the following two consequences.

1. The group $C(S,\mathbb Z)$ has a free basis.
2. Accordingly, $\operatorname{Hom}(C(S,\mathbb Z),-)$ is computed as a product over the basis.

All later solid calculations use these two consequences.

## F.3 Integer-valued measures and $\mathbb Z^\square[S]$

**Definition F.4.** The group of integer-valued measures on $S$ is defined by

$$
M(S,\mathbb Z)=\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z).
$$

For $\mu\in M(S,\mathbb Z)$ and $f\in C(S,\mathbb Z)$, write

$$
\int_S f\,d\mu=\mu(f).
$$

**Proposition F.5.** If $S=\varprojlim_iS_i$, then

$$
M(S,\mathbb Z)\cong\varprojlim_i\mathbb Z[S_i].
$$

**Proof.** By Proposition F.1,

$$
C(S,\mathbb Z)=\varinjlim_iC(S_i,\mathbb Z).
$$

and hence

$$
\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z)
\cong
\varprojlim_i\operatorname{Hom}(C(S_i,\mathbb Z),\mathbb Z).
$$

On a finite set $S_i$ the natural pairing

$$
\mathbb Z[S_i]\times C(S_i,\mathbb Z)\to\mathbb Z,
\qquad
\left(\sum n_s[s],f\right)\mapsto\sum n_sf(s),
$$

gives

$$
\mathbb Z[S_i]\cong\operatorname{Hom}(C(S_i,\mathbb Z),\mathbb Z).
$$

Substituting proves the result. $\square$

**Proposition F.6.** If $T$ is a profinite test object, then

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z)).
$$

**Proof.** By definition,

$$
\mathbb Z^\square[S]=\varprojlim_i\mathbb Z[\underline{S_i}].
$$

For finite discrete $S_i$, evaluation of $\mathbb Z[\underline{S_i}]$ on $T$ is the group of locally constant functions

$$
C(T,\mathbb Z[S_i]).
$$

Finite freeness gives

$$
C(T,\mathbb Z[S_i])
\cong
\operatorname{Hom}(C(S_i,\mathbb Z),C(T,\mathbb Z)).
$$

Take the inverse limit over $i$ and use $C(S,\mathbb Z)=\varinjlim_iC(S_i,\mathbb Z)$ to obtain the desired isomorphism. $\square$

## F.4 A product presentation

**Corollary F.7.** For every profinite set $S$ there is a set $I$ with

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}.
$$

**Proof.** By Nöbeling's theorem, choose a basis.

$$
C(S,\mathbb Z)\cong\bigoplus_I\mathbb Z.
$$

For every profinite test object $T$, Proposition F.6 gives

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}\left(\bigoplus_I\mathbb Z,C(T,\mathbb Z)\right)
\cong
\prod_I C(T,\mathbb Z)
\cong
\left(\prod_I\underline{\mathbb Z}\right)(T).
$$

These isomorphisms are natural in $T$, giving an isomorphism of condensed abelian groups. $\square$

## F.5 Examples

**Example F.8 (finite sets).** If $S$ has $n$ points, then

$$
C(S,\mathbb Z)\cong\mathbb Z^n,\qquad
M(S,\mathbb Z)\cong\mathbb Z^n,
$$

and

$$
\mathbb Z^\square[S]\cong\mathbb Z[\underline S].
$$

**Example F.9 (the Cantor set).** Let $S=\{0,1\}^{\mathbb N}$. Finite prefixes give finite quotients $S_n=\{0,1\}^n$. The proof of Proposition F.2 gives a countable free basis of $C(S,\mathbb Z)$. Hence

$$
\mathbb Z^\square[S]\cong\prod_{\mathbb N}\underline{\mathbb Z}.
$$

This isomorphism depends on the choice of basis and is noncanonical.

**Example F.10 (uncountable Cantor cubes).** If $S=\{0,1\}^{I}$ for uncountable $I$, then $C(S,\mathbb Z)$ is still free and generally has uncountable rank. This case uses Nöbeling's theorem and lies outside the countable-tower proof.

## F.6 Computing with solidity

If $A$ is solid, Definition 12.4 gives

$$
\operatorname{Hom}(\mathbb Z^\square[S],A)\cong A(S).
$$

Together with Corollary F.7 this rewrites the left-hand side as

$$
\operatorname{Hom}\left(\prod_I\underline{\mathbb Z},A\right).
$$

The central property of a solid object $A$ is thus that it receives morphisms from these product-form free objects compatibly with all profinite measures.

## F.7 Scope of the statements

1. Nöbeling's theorem concerns $C(S,\mathbb Z)$. An arbitrary torsion-free abelian group can fail to be free.
2. In $\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$, the set $I$ depends on the basis of $C(S,\mathbb Z)$ and is generally noncanonical.
3. Solidification is a left adjoint in condensed abelian groups. It differs from completion of a topological group.
4. The real numbers and general Banach spaces will need analytic and liquid structures in the later chapters.

## Exercises

**Exercise F.1.** For a surjection $q:T\to S$ of finite sets, explicitly construct a direct-sum complement to the image of $q^*:C(S,\mathbb Z)\to C(T,\mathbb Z)$.

**Exercise F.2.** Use Proposition F.2 to prove that $C(\mathbb Z_p,\mathbb Z)$ is free.

**Exercise F.3.** For $S=\{0,1\}^{\mathbb N}$, take $S_n=\{0,1\}^n$ with $n=1,2,3$. Use the complements of Exercise F.1 to write out the decomposition from $C(S_1,\mathbb Z)$ to $C(S_3,\mathbb Z)$.

**Exercise F.4.** Give an example showing how changing the basis of $C(S,\mathbb Z)$ changes the product coordinates of the same measure in Corollary F.7.
