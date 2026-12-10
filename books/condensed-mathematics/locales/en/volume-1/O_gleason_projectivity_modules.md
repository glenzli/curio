# Appendix O — Proofs for Gleason's Projectivity Theorem

## O.0 Purpose

Chapters 6 and 7 use Gleason's theorem. The extremally disconnected compact Hausdorff spaces are exactly the projective objects of $\mathbf{CHaus}$ with respect to surjections. Section O.3 gives a Boolean-algebra proof for Stone spaces. Section O.4 takes a minimal closed subspace still surjecting onto the target and uses extremal disconnectedness of the target to find a section.

## O.1 Completeness of the regular open algebra

Let $X$ be compact Hausdorff. Write

$$
\operatorname{RO}(X)=\{U\subset X\mid U=\operatorname{int}\overline U\}.
$$

The Boolean operations are

$$
U\wedge V=U\cap V,\qquad
U^\complement=\operatorname{int}(X\setminus U),
$$

and

$$
U\vee V=\operatorname{int}\overline{U\cup V}.
$$

**Proposition O.1.** The algebra $\operatorname{RO}(X)$ is a complete Boolean algebra.

**Proof.** Appendix J verifies the finite Boolean operations. For any family $\{U_i\}_{i\in I}\subset\operatorname{RO}(X)$, define

$$
\bigvee_{i\in I}U_i
=
\operatorname{int}\overline{\bigcup_{i\in I}U_i}.
$$

This set is regular open and contains every $U_i$. If $V\in\operatorname{RO}(X)$ contains every $U_i$, then

$$
\bigcup_iU_i\subset V\subset\overline V,
$$

so

$$
\overline{\bigcup_iU_i}\subset\overline V.
$$

Taking interiors gives $\bigvee_iU_i\subset\operatorname{int}\overline V=V$. This proves the least upper bound property. Arbitrary meets are defined by De Morgan's formula.

$$
\bigwedge_iU_i=\left(\bigvee_iU_i^\complement\right)^\complement.
$$

This gives completeness. $\square$

## O.2 Regular open sets are clopen in extremally disconnected spaces

**Proposition O.2.** If $E$ is extremally disconnected compact Hausdorff, then

$$
\operatorname{RO}(E)=\operatorname{Clop}(E).
$$

**Proof.** For clopen $C$ we have $\operatorname{int}\overline C=C$, so $C\in\operatorname{RO}(E)$. Conversely, let $U\in\operatorname{RO}(E)$. Extremal disconnectedness makes $\overline U$ open, and it is also closed. Regular openness gives

$$
U=\operatorname{int}\overline U=\overline U.
$$

Thus $U$ is clopen. $\square$

**Corollary O.3.** For extremally disconnected compact Hausdorff $E$, $\operatorname{Clop}(E)$ is a complete Boolean algebra.

**Proof.** Apply O.1 and O.2. $\square$

## O.3 The Sikorski extension theorem and Stone spaces

**Input theorem O.4 (Sikorski extension theorem).** Let $B$ be a Boolean algebra and $A\subset B$ a Boolean subalgebra. If $C$ is a complete Boolean algebra, every Boolean homomorphism

$$
\varphi:A\to C
$$

extends to a Boolean homomorphism

$$
\widetilde\varphi:B\to C.
$$

This theorem constructs lifts directly in the category of Stone spaces.

**Proposition O.5 (projectivity in Stone spaces).** If $E=\operatorname{Stone}(C)$ for a complete Boolean algebra $C$, then $E$ is projective with respect to surjections of Stone spaces.

**Proof.** Stone duality takes a continuous surjection of Stone spaces

$$
p:Y\to X
$$

to a Boolean algebra injection

$$
p^\ast:\operatorname{Clop}(X)\hookrightarrow\operatorname{Clop}(Y).
$$

Given $f:E\to X$, its dual is

$$
f^\ast:\operatorname{Clop}(X)\to C.
$$

By O.4, $f^\ast$ extends along $p^\ast$ to

$$
g^\ast:\operatorname{Clop}(Y)\to C.
$$

Stone duality takes $g^\ast$ to $g:E\to Y$ satisfying

$$
p\circ g=f.
$$

as required. $\square$

## O.4 Lifting for compact Hausdorff spaces

**Theorem O.6 (Gleason lifting theorem).** Let $E$ be an extremally disconnected compact Hausdorff space, $p:Y\to X$ a continuous surjection of compact Hausdorff spaces, and $f:E\to X$ a continuous map. There is a continuous $g:E\to Y$ satisfying $p\circ g=f$.

**Proof.** First show that every continuous surjection $q:W\to E$ has a section. Consider all closed subsets of $W$ mapping onto $E$. For any descending chain, intersection with a fixed fiber gives nested nonempty compact sets, so the intersection of the chain still maps onto $E$. Zorn's lemma gives a minimal closed subset $Z$. The restriction $r=q|_Z:Z\to E$ is an irreducible surjection: the image of a proper closed subset cannot cover $E$.

For an open subset $U$ of $Z$, write

$$
U^\#=E\setminus r(Z\setminus U).
$$

This is the open set of points whose entire fibers lie in $U$, since $r$ is closed. By irreducibility, $U^\#\ne\varnothing$ whenever $U$ is nonempty. Moreover, $r(U)\subseteq\overline{U^\#}$. Indeed, if $e=r(z)$ with $z\in U$, every open neighborhood $O$ of $e$ gives $z\in U\cap r^{-1}(O)$. The $\#$-set of this nonempty open lies in $U^\#\cap O$, which therefore is nonempty.

If one fiber contains two distinct points, choose disjoint open neighborhoods $U,V$ of them. The opens $U^\#$ and $V^\#$ are disjoint. Since $V^\#$ is open it misses $\overline{U^\#}$. By extremal disconnectedness $\overline{U^\#}$ is open as well, so it misses $\overline{V^\#}$. By the previous paragraph the fiber's point lies in both closures, a contradiction. Thus $r$ is bijective. A continuous bijection between compact Hausdorff spaces is a homeomorphism. Compose its inverse with $Z\hookrightarrow W$ to get a section of $q$.

For the given $p,f$, the compact Hausdorff fiber product $Y\times_X E$ surjects onto $E$ and hence admits a section. Composing the section with projection to $Y$ gives $g$. $\square$

[Gleason's original Theorem 2.5](https://doi.org/10.1215/ijm/1255454110) · [Stacks Project, Proposition 5.26.6](https://stacks.math.columbia.edu/tag/08YN)

## O.5 The converse from projectivity to extremal disconnectedness

**Theorem O.7 (converse).** If a compact Hausdorff space $E$ is projective with respect to compact Hausdorff surjections, then $E$ is extremally disconnected.

**Proof.** For an open $U\subset E$, the inclusions of the two summands give a continuous surjection $\overline U\sqcup(E\setminus U)\to E$ from compact Hausdorff spaces. Projectivity gives a continuous section $s$. Let $C$ be the first summand, corresponding to $\overline U$. It is clopen in the disjoint union, so $s^{-1}(C)$ is clopen in $E$. It contains $U$ because all preimages of points of $U$ are in the first summand. It is also contained in $\overline U$. Since $s^{-1}(C)$ is closed, it equals $\overline U$. Thus $\overline U$ is open. $\square$

## O.6 The form used in the book

Volume I needs the following corollary.

**Corollary O.8.** If $E$ is extremally disconnected compact Hausdorff, then the free condensed abelian group

$$
\mathbb Z[\underline E]
$$

is projective in $\mathbf{CondAb}$.

**Proof.** For a sheaf epimorphism $A\to B$, the morphism $\mathbb Z[\underline E]\to B$ to be lifted corresponds to $b\in B(E)$. Choose lifts on the members of a finite jointly surjective cover $\{E_i\to E\}_i$. Proposition 3.2A assembles them into a section over $E'=\coprod_i E_i$. Theorem O.6 supplies a section of $E'\to E$. Pulling back along it gives a lift in $A(E)$. $\square$

## Exercises

1. Prove that the formula for an arbitrary join in $\operatorname{RO}(X)$ gives the least upper bound.
2. Prove completeness of the clopen algebra of an extremally disconnected compact Hausdorff space.
3. Explain why a surjection of Stone spaces corresponds to an injection of Boolean algebras.
4. Identify where O.8 uses the implication from a sheaf epimorphism to lifting on a cover.
