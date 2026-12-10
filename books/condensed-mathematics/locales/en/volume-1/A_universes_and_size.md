# Appendix A — Universes, Cardinal Bounds, and Smallness

## Purpose of this appendix

Defining a sheaf on all profinite spaces requires a size convention, since the test category is large. Forming a cone over all test objects in the definitions of solid and analytic objects also requires a set of indices. This appendix fixes the working level for the book and distinguishes those fixed-level categories from their unrestricted large versions.

## A.1 Universes and cardinal data

**Definition A.1.** A Grothendieck universe $\mathcal U$ is a set satisfying the following conditions.

1. If $x\in y\in\mathcal U$, then $x\in\mathcal U$.
2. If $x,y\in\mathcal U$, then $\{x,y\}\in\mathcal U$.
3. If $x\in\mathcal U$, then $\mathcal P(x)\in\mathcal U$.
4. If $I\in\mathcal U$ and $x_i\in\mathcal U$ for every $i\in I$,
   then $\bigcup_{i\in I}x_i\in\mathcal U$.

A set belonging to $\mathcal U$ is called $\mathcal U$-small.

**Convention A.2 (the working level).** Fix the following data.

1. An uncountable strong limit cardinal $\kappa$, so that for every $\lambda<\kappa$,
   $2^\lambda<\kappa$.
2. Two Grothendieck universes $\mathcal U\in\mathcal V$ such that
   $\kappa\in\mathcal U$.
3. Chosen skeletons in $\mathcal V$ of the $\kappa$-small test categories.

Write $\mathbf{CHaus}_\kappa$, $\mathbf{ProFin}_\kappa$, and $\mathbf{ED}_\kappa$ for chosen skeletons of compact Hausdorff, profinite, and extremally disconnected compact Hausdorff spaces, respectively, whose underlying sets have cardinality strictly less than $\kappa$. The same bound applies when we omit the subscripts. Choose compatible skeletons from spaces with underlying set an ordinal $\alpha<\kappa$, as in Proposition A.4.

Sheaves take values in $\mathbf{Set}_{\mathcal U}$ or $\mathbf{Ab}_{\mathcal U}$. Presheaf and sheaf categories and their functors are considered in $\mathcal V$. Small limits, colimits, and direct sums at the fixed level are indexed by $\mathcal U$-small categories. This gives the following conventions.

| Expression | Type and size |
| --- | --- |
| $S\in\mathbf{ProFin}_\kappa$ | The underlying set of $S$ has cardinality $<\kappa$ |
| $X(S)$ | A $\mathcal U$-small set |
| Direct sum or cone over all $S$ | A set-indexed construction over the objects of the chosen skeleton |
| $\mathbf{CondSet}_\kappa$ | $\operatorname{Sh}(\mathbf{CHaus}_\kappa;\mathbf{Set}_{\mathcal U})$ |

These conventions govern size. Categories at different $\kappa$ are related by the comparison described below.

## A.2 Why the strong limit condition is needed

**Proposition A.3.** Let $X$ be a compact Hausdorff space whose underlying set has cardinality $<\kappa$. There is an $E\in\mathbf{ED}_\kappa$ and a continuous surjection $E\twoheadrightarrow X$.

**Proof.** Put $D=|X|$ and let $E$ be the Stone space of the Boolean algebra $\mathcal P(D)$, namely the Stone–Čech compactification of the discrete set $D$. By [Appendix N.2](N_stone_duality_full_proof.md#n2-stone-spaces), $E$ is compact Hausdorff, its points are ultrafilters on $D$, and the sets $\widehat B=\{\mathfrak u\mid B\in\mathfrak u\}$ for $B\subseteq D$ form a clopen basis.

For an ultrafilter $\mathfrak u$, the family $(\overline B)_{B\in\mathfrak u}$ of closed subsets of $X$ has the finite intersection property and hence a common point. Every open neighborhood $V$ of that point belongs to $\mathfrak u$. Otherwise its closed complement would belong to $\mathfrak u$, contradicting membership of the point in all the $\overline B$. Two distinct common points have disjoint neighborhoods that would both belong to $\mathfrak u$, so this point is unique. Let $p:E\to X$ assign it. Given an open neighborhood $U$ of $p(\mathfrak u)$, choose an open neighborhood $V$ with $\overline V\subseteq U$. The construction gives $\mathfrak u\in\widehat V$ and $p(\widehat V)\subseteq\overline V$, proving continuity. On the principal ultrafilter at $d\in D$, the value is $d$, so $p$ is surjective.

To check extremal disconnectedness, express an open set as

$$
U=\bigcup_{j\in J}\widehat{A_j}.
$$

Put $A=\bigcup_jA_j$. Then $\overline U=\widehat A$. The inclusion from left to right follows from $U\subseteq\widehat A$. For the reverse inclusion, an ultrafilter $x\in\widehat A$ has $A\cap B\ne\varnothing$ for every basic clopen neighborhood $\widehat B$. Since

$$
A\cap B=\bigcup_j(A_j\cap B),
$$

some $A_j\cap B\ne\varnothing$, so $\widehat B\cap U\ne\varnothing$. Thus $x\in\overline U$. The closure of each open set is clopen, so $E$ is extremally disconnected.

Finally, the points of $E$ are ultrafilters on $D$, so

$$
|E|\le 2^{2^{|X|}}<\kappa,
$$

The last inequality applies the strong limit condition twice. Hence $E$ stays within the fixed test level. $\square$

The cardinal estimate keeps CHaus, ProFin, and ED at the same level in the site comparisons. Enlarging a universe alone would leave this estimate unproved.

## A.3 Skeletons and set-indexed constructions

**Proposition A.4.** The isomorphism classes of $\kappa$-small compact Hausdorff spaces have a $\mathcal U$-small set of representatives. The same holds for their profinite and extremally disconnected subclasses.

**Proof.** A set of cardinality less than $\kappa$ is equipotent to some ordinal $\alpha<\kappa$. A topology on the fixed underlying set $\alpha$ is an element of $\mathcal P(\mathcal P(\alpha))$. As $\kappa\in\mathcal U$ and $\mathcal U$ is closed under power sets and $\mathcal U$-small unions, the set of all these topologies belongs to $\mathcal U$. Select those satisfying the compact Hausdorff condition, then use the axiom of choice in the ambient ZFC to take one representative of each isomorphism class. The profinite and extremally disconnected cases are obtained by imposing the corresponding properties. $\square$

Thus the direct sums of generators in Chapter 7, the Dirac-to-measure cones for solidity, and the analytic ring tests are all indexed by sets.

## A.4 Fixed levels and large condensed categories

**External input theorem A.5 (change of bound, Scholze).** Let $\kappa<\kappa'$ be uncountable strong limit cardinals with $\kappa'\in\mathcal U$, using the same category of values at both bounds. The restriction functor

$$
\mathbf{CondSet}_{\kappa'}\longrightarrow\mathbf{CondSet}_\kappa
$$

has a left adjoint $i_{\kappa,\kappa'}$ given by left Kan extension followed by sheafification. This left adjoint is fully faithful, preserves all small colimits, and preserves those limits whose indexing category has fewer than $\operatorname{cf}(\kappa)$ morphisms, in particular finite limits. Scholze's large category of condensed sets is the filtered 2-colimit along these fully faithful transition functors, ranging over all uncountable strong limit cardinals.

**Source and scope.** This is the formulation of S26 Proposition 2.9 and Definition 2.11 used here. The filteredness estimate for the left Kan extension uses the cofinality of the old bound, since the old test spaces being assembled all have cardinality less than $\kappa$. We use the estimate as an input, and the main text of the four volumes works at one fixed $\kappa$-level.

**Counterexample A.6 (countable products).** Take $\kappa=\beth_\omega$ and $\kappa'=\beth_{\omega_1}$, where $\beth_0=\aleph_0$, $\beth_{\alpha+1}=2^{\beth_\alpha}$, and at limit stages we take the supremum. The cofinalities of these bounds are $\aleph_0$ and $\aleph_1$, respectively. Give $S_n=\{0,1\}^{\beth_n}$ the product topology. Then $S_n\in\mathbf{ProFin}_\kappa$, while $T=\prod_{n\ge0}S_n$ has cardinality $2^\kappa$, which lies between $\kappa$ and $\kappa'$. The comparison map

$$
i_{\kappa,\kappa'}\!\left(\prod_{n\ge0}\underline{S_n}\right)
\longrightarrow\prod_{n\ge0}i_{\kappa,\kappa'}(\underline{S_n})
\simeq\underline T
$$

has image at the test object $T$ that omits $\operatorname{id}_T$.

**Proof.** By Yoneda and the adjunction for $i_{\kappa,\kappa'}$, a representable sheaf on the old site maps to the representable with the same representing object on the new site. The right-hand side is therefore represented by $T$. Write $F=\prod_n\underline{S_n}$ for the product on the old site. By the left Kan extension formula in A.5 and local representation under sheafification in [Appendix H](H_exact_sheafification_and_derived_tools.md), each section on the left is represented by presheaf sections on a finite jointly surjective cover $\{T_a\to T\}_a$. Each local presheaf section comes from an element of $F(S)$ for some $S\in\mathbf{ProFin}_\kappa$ and a continuous map $T_a\to S$. Its image in $\underline T(T_a)$ factors through $S$, so its image has cardinality less than $\kappa$. If $\operatorname{id}_T$ lifted, this would give a finite cover of $T$ in which each covering map has image of cardinality less than $\kappa$. Their finite union still has cardinality less than $\kappa$, contradicting $|T|=2^\kappa$. $\square$

## A.5 Summary

Condensed, solid, analytic, and liquid categories appearing without subscripts are interpreted at the fixed $\kappa$-level. The test objects lie in small skeletons, the universe for sheaf values and Hom sets is specified, and passage between levels uses Input Theorem A.5.

## Exercises

**Exercise A.1.** Explain why every Hom set in the category of $\kappa$-small sets has cardinality less than $\kappa$, whereas its skeleton cannot have fewer than $\kappa$ morphisms in total. Hint: consider the maps from a point to objects of different cardinalities.

**Exercise A.2.** Explain how Proposition A.4 bounds the index set of the direct sum of generators in Chapter 7.

**Exercise A.3.** Identify the two applications of the strong limit condition in Proposition A.3.

**Exercise A.4.** Theorem A.5 guarantees compatibility with limits only when the indexing category has fewer than $\operatorname{cf}(\kappa)$ morphisms. Explain why this does not give unrestricted compatibility with products.
