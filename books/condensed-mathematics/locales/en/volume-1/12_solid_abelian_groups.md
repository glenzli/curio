# Chapter 12 — Solid Abelian Groups

Assign integer coefficients to the points of each finite discrete quotient $S_i$, adding the coefficients in each fiber whenever the quotient is coarsened. Even though the compatible coefficient data are finite at each level, they may need infinitely many points to record. Taking the inverse limit of the free groups gives the measure object $\mathbb Z^\square[S]$. It places finite Dirac combinations in a larger coefficient object. Solidity is defined by the universal property of extending maps to this measure object.

The test objects of this chapter belong to $\mathbf{ProFin}_\kappa$. The product decompositions of the measure objects are indexed by sets of cardinality less than $\kappa$. For small limits, colimits, and passage between levels, we use Appendix A's fixed-level conventions.

## 12.1 From free condensed groups to free solid groups

For $S\in\mathbf{ProFin}_\kappa$, write its inverse limit presentation

$$
S=\varprojlim_i S_i,
$$

where $S_i$ runs through the finite discrete quotients of $S$. The transition maps come from refinements of finite clopen partitions.

In Chapter 7, $\mathbb Z[\underline S]$ denotes the free condensed abelian group on $\underline S$. Solid theory introduces another object.

**Definition 12.1.** The integer-valued measure object on a profinite set $S=\varprojlim_i S_i$ is

$$
\mathbb Z^\square[S]
=
\varprojlim_i \mathbb Z[\underline{S_i}]
$$

where the limit is taken in $\mathbf{CondAb}$. The quotient $S_j\to S_i$ induces the morphism sending a basis element $[s]$ to $[\bar s]$, which adds coefficients along fibers. Evaluation at a test object preserves this limit by the representation as Hom in Proposition 7.3. Input Theorem 12.9 gives the free solid universal property of this object.

The Dirac maps on the finite quotients are compatible, and give a morphism of condensed sets

$$
\underline S\longrightarrow U(\mathbb Z^\square[S]),
$$

where $U$ is the forgetful functor. The universal property of the free group gives a morphism of condensed abelian groups

$$
\mathbb Z[\underline S]\to \mathbb Z^\square[S].
$$

**Remark 12.2.** When $S$ is finite discrete, the system stabilizes and

$$
\mathbb Z^\square[S]\cong \mathbb Z[\underline S].
$$

The two constructions can differ for infinite profinite sets.

## 12.2 Integer-valued measures

Let

$$
C(S,\mathbb Z)
$$

denote the abelian group of continuous functions from the profinite set $S$ to the discrete group $\mathbb Z$.

**Proposition 12.3.** The global sections of $\mathbb Z^\square[S]$ identify with

$$
M(S,\mathbb Z)=\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z),
$$

the group of integer-valued measures on $S$.

**Proof.** If $S=\varprojlim_i S_i$, then

$$
C(S,\mathbb Z)=\varinjlim_i C(S_i,\mathbb Z)
$$

since a continuous map $S\to\mathbb Z$ has finitely many fibers, all clopen. These fibers give a finite clopen partition and hence the finite quotient through which the map factors. If two functions pull back to the same function on $S$, they agree on a common refinement because $S$ surjects onto that quotient. Therefore

$$
\varprojlim_i \mathbb Z[S_i]
\cong
\varprojlim_i \operatorname{Hom}(C(S_i,\mathbb Z),\mathbb Z)
\cong
\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z).
$$

The isomorphism at a finite quotient sends $(a_s)_s$ to $(f\mapsto\sum_{s\in S_i}a_sf(s))$. Under this pairing the summation of coefficients when fibers are merged is the dual of pullback of functions. $\square$

In particular, the measure $\mu$ assigns $\mu(\mathbf 1_V)$ to each clopen subset $V\subset S$, where $\mathbf 1_V$ is the indicator. Indicators add for disjoint clopen sets, so the assignment is finitely additive. Conversely, express an integer-valued continuous function as a linear combination of indicators of its finitely many clopen fibers. Finite additivity makes the value independent of refinement of the partition, giving back $\mu$.

More generally, for a profinite test object $T$,

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z)).
$$

For a finite discrete $S_i$, Yoneda and Proposition 3.2A show that $\underline{S_i}$ is the coproduct of $|S_i|$ representable points. The free group functor preserves coproducts and $\mathbb Z[\underline *]\cong\underline{\mathbb Z}$ by the degree-zero case of Proposition 8.6. Finite direct sums therefore give

$$
\mathbb Z[\underline{S_i}](T)
\cong
C(T,\mathbb Z[S_i])
\cong
\operatorname{Hom}(C(S_i,\mathbb Z),C(T,\mathbb Z)),
$$

and we then take the inverse limit over $i$. These isomorphisms are natural under pullback of the test object $T$.

## 12.3 Solid abelian groups

**Definition 12.4.** A condensed abelian group $A$ is solid if for every $S\in\mathbf{ProFin}_\kappa$, the natural map

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z^\square[S],A)
\longrightarrow
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong A(S)
$$

is bijective.

Equivalently, every morphism of condensed sets

$$
f:\underline S\to U(A)
$$

extends uniquely to

$$
\tilde f:\mathbb Z^\square[S]\to A.
$$

**Interpretation.** For an integer-valued measure $\mu\in\mathbb Z^\square[S](*)$, the extension gives $\tilde f(*)(\mu)\in A(*)$. Taking $\mu=\delta_s$ recovers the value of $f$ at the point $s$.

## 12.4 Solidity of complexes

**Definition 12.5.** An object $C\in D(\mathbf{CondAb})$ is a solid complex if for every profinite set $S$ the natural map

$$
R\operatorname{Hom}(\mathbb Z^\square[S],C)
\longrightarrow
R\operatorname{Hom}(\mathbb Z[\underline S],C)
$$

is an isomorphism.

The right-hand side is the right derived functor of evaluation $A\mapsto A(S)$, and can be written as

$$
R\Gamma(S,C).
$$

**Remark 12.6.** Here $R\operatorname{Hom}(-,C)$ takes values in the derived category of ordinary abelian groups. It can be computed from a [K-injective replacement in Appendix H](H_exact_sheafification_and_derived_tools.md#h4-sheaves-of-modules-and-projective-and-flat-resolutions) $C\to I^\bullet$ by applying Hom degreewise. For $A[0]$, degree-zero cohomology of the comparison is precisely the map of Definition 12.4. Thus solidity of $A[0]$ implies solidity of $A$. The converse uses S26 Theorem 5.8(ii).

## 12.5 Nöbeling's theorem

Solid theory relies on the following algebraic result.

**External input theorem 12.7 (Nöbeling).** For every $S\in\mathbf{ProFin}_\kappa$, the abelian group

$$
C(S,\mathbb Z)
$$

is free.

**Source and scope.** S26 Theorem 5.4 gives Bergman's version of the proof. A23 Theorem `Nobeling` gives a formalizable version. Appendices F and P of Volume I prove finite, countable, and filtered algebraic steps. We use the full transfinite construction for general profinite spaces as an external input.

**Corollary 12.8.** For every $S\in\mathbf{ProFin}_\kappa$, there is a set $I$ with $|I|<\kappa$ such that

$$
\mathbb Z^\square[S]\cong \prod_I \underline{\mathbb Z}
$$

as condensed abelian groups.

**Proof.** By Nöbeling's theorem,

$$
C(S,\mathbb Z)\cong \bigoplus_I \mathbb Z.
$$

We must check that the size of the basis is below the bound. If $S$ is infinite, then

$$
|C(S,\mathbb Z)|
\le |\mathbb Z|^{|S|}
\le 2^{|S|}<\kappa,
$$

where the last step uses that $\kappa$ is an uncountable strong limit. If $S$ is finite, $|C(S,\mathbb Z)|\le\aleph_0<\kappa$, with $C(S,\mathbb Z)=0$ when $S=\varnothing$. Thus every basis $I$ has cardinality less than $\kappa$.

For every profinite test object $T$ we obtain

$$
\mathbb Z^\square[S](T)
\cong
\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))
\cong
\operatorname{Hom}\left(\bigoplus_I\mathbb Z,C(T,\mathbb Z)\right)
\cong
\prod_I C(T,\mathbb Z)
\cong
\left(\prod_I\underline{\mathbb Z}\right)(T).
$$

These isomorphisms are compatible with pullback of $T$ and give an isomorphism of condensed abelian groups. $\square$

## 12.6 The structure theorem for the solid category

**External input theorem 12.9 (Scholze).** Let $\mathbf{Solid}$ be the full subcategory of solid abelian groups. Then the following hold.

1. The category $\mathbf{Solid}$ is a full abelian subcategory of $\mathbf{CondAb}$.
2. It is closed under all limits, colimits, and extensions allowed in the fixed universe.
3. For all sets $I$ with $|I|<\kappa$, the objects
   $\prod_I\underline{\mathbb Z}$ form a family of compact projective generators.
4. The inclusion
   $$
   \mathbf{Solid}\hookrightarrow \mathbf{CondAb}
   $$
   has a left adjoint
   $$
   M\mapsto M^\square.
   $$
5. This left adjoint preserves colimits and satisfies
   $$
   \mathbb Z[\underline S]^\square\simeq \mathbb Z^\square[S].
   $$

**Source and scope.** This is S26 Theorem 5.8(i) at the fixed $\kappa$-level. See also Corollary 6.1(i) for the precise description of compact projectives. The proof uses Nöbeling's theorem, the test for solid complexes, and an analysis of derived Hom out of $\mathbb Z^\square[S]$. Volume I takes the theorem as an external structural input. Volume II proves the formal localization consequences of this input. The key computations themselves are in S26 Lecture VI.

## 12.7 The solidification functor

**Definition 12.10.** The left adjoint

$$
(-)^\square:\mathbf{CondAb}\to\mathbf{Solid}
$$

is called solidification.

For a condensed abelian group $M$, the natural map

$$
M\to M^\square
$$

is the unit of the reflective adjunction. Precomposing with it gives a bijection for every solid abelian group $A$.

$$
\operatorname{Hom}_{\mathbf{Solid}}(M^\square,A)
\cong
\operatorname{Hom}_{\mathbf{CondAb}}(M,A).
$$

## 12.8 From Dirac combinations to integer-valued measures

The object $\mathbb Z^\square[S]$ combines free groups on finite quotients in an inverse limit. Solidity asks that maps out of the formal Dirac combinations of points extend uniquely to these integer-valued measures. Nöbeling's theorem makes $C(S,\mathbb Z)$ free, giving the noncanonical product model $\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$. The reflector and derived localization are external structural inputs recorded in Volume II. The next chapter uses this input to see how solidification after the ordinary tensor product gives a tensor product of solid objects.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-12)

<div data-mb-exercise="v1-12-1">

**Exercise 12.1.** Prove that $\mathbb Z^\square[S]\cong\mathbb Z[\underline S]$ for finite discrete $S$.

</div>

<div data-mb-exercise="v1-12-2">

**Exercise 12.2.** Let $S=\varprojlim_iS_i$. Explain why a continuous map $S\to\mathbb Z$ must factor through some finite quotient $S_i$.

</div>

<div data-mb-exercise="v1-12-3">

**Exercise 12.3.** Use Nöbeling's theorem to prove Corollary 12.8.

</div>

<div data-mb-exercise="v1-12-4">

**Exercise 12.4.** Let $A$ be solid and $f:\underline S\to U(A)$ a morphism of condensed sets. Define $\int_S f\,d\mu\in A(*)$ for $\mu\in M(S,\mathbb Z)$, check additivity in the measure, and compute the value for a Dirac measure.

</div>
