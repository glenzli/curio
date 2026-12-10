# Chapter 6. Discrete Huber Pairs and Analytic Rings

A discrete ring $A$ alone does not specify which elements should be bounded under a valuation or which rational subdomains should occur in affine space. Add an integrally closed subring $A^+$ to obtain a Huber pair. The condition $|A^+|\le1$ then specifies the points of $\operatorname{Spa}(A,A^+)$. Choosing $|g_i|\le|f|\ne0$ gives a rational subset described by a ring of fractional coordinates. The geometric step is to make analytic modules satisfy descent for these localizations.

Volume I, Chapter 15, introduces Huber pairs and valuations. Chapters 3 and 4 provide the formal language of analytic rings and localization. We state the external input that constructs $(A,A^+)^\square$ from $(A,A^+)$, then write out the coordinate ring of a rational localization and its Čech nerve. Appendix Y derives categorical descent from compatibility of the localizations on overlaps and joint conservativity for a finite cover.

## 6.1 Discrete Huber Pairs

**Definition 6.1.** A discrete Huber pair is a pair

$$
(A,A^+)
$$

where $A$ is a commutative unital ring with the discrete topology and $A^+\subset A$ is a unital subring integrally closed in $A$. Thus each element of $A$ integral over $A^+$ already lies in $A^+$. For the discrete topology, every element of $A$ is power-bounded. A morphism of discrete Huber pairs is a ring map $A\to B$ taking $A^+$ into $B^+$.

Typical examples are the following.

1. $(\mathbb Z,\mathbb Z)$.
2. For any discrete ring $A$, take $(A,A)$.
3. For a $\mathbb Z$-algebra $A$, take $(A,A_{\mathbb Z}^+)$, where $A_{\mathbb Z}^+$ is the integral closure of the image of $\mathbb Z$ in $A$.

## 6.2 Spa

**Definition 6.2.** The set $\operatorname{Spa}(A,A^+)$ consists of equivalence classes of multiplicative valuations on $A$ satisfying

$$
|a|\le1,\qquad a\in A^+
$$

A valuation takes values in a totally ordered abelian group with a least element $0$ adjoined. It preserves $0,1$ and satisfies multiplicativity and $|a+b|\le\max(|a|,|b|)$. Equivalent valuations induce the same comparisons between elements of $A$.

A rational subset has the form

$$
U\left(\frac{g_1,\ldots,g_n}{f}\right)
=
\{x\mid |f(x)|\ne0\ \text{and for every }1\le i\le n,\ |g_i(x)|\le |f(x)|\}.
$$

Here $f,g_1,\ldots,g_n\in A$. When $n=0$ there are no numerator inequalities, so the set is given by $|f(x)|\ne0$. These subsets form a basis for the topology. Taking $n=0,f=1$ gives the whole space. The intersection of two rational subsets has denominator $ff'$ and numerators $g_if'$ and $g'_jf$. If both denominators are nonzero, they can be cancelled in the inequalities.

## 6.3 Constructing Analytic Rings

**Input Theorem 6.3 (Scholze).** A discrete Huber pair $(A,A^+)$ functorially determines an analytic ring

$$
(A,A^+)^\square.
$$

For a finitely generated $\mathbb Z$-algebra $A$, we retain the notation $A^\square=(A,A)^\square$ from Volume I, with measure objects $A^\square[S]=\varprojlim_i A[S_i]$. We also write $(A,A_{\mathbb Z}^+)^\square$ for the analytic structure relative to $\mathbb Z$. The original lectures also use $(A,\mathbb Z)_\square$ for this structure. See S26, Proposition 7.8, Remark 7.9, Theorem 8.1, and the beginning of Lecture IX for the construction and the two special cases.

## 6.4 Rational localization

Let

$$
U=U\left(\frac{g_1,\ldots,g_n}{f}\right)
\subset\operatorname{Spa}(A,A^+).
$$

Geometrically, $U$ inverts $f$ and requires $g_i/f$ to be bounded. For the corresponding discrete Huber pair $(B,B^+)$, take $B=A[1/f]$ and its bounded subring $B^+$ to be the integral closure of $A^+[g_1/f,\ldots,g_n/f]$ in $B$. Here we use the image of $A^+$ in $B$. A valuation in $U$ extends uniquely to $A[1/f]$, where it is bounded on this subring. If $b$ is integral over that subring but $|b|>1$, the highest power in its monic equation has value strictly greater than all the other terms, contrary to the valuation inequality. The valuation is thus also bounded on $B^+$. Conversely, a bounded valuation on $B^+$ restricts to a point of $U$ on $A$. The resulting map $\operatorname{Spa}(B,B^+)\simeq U$ is a homeomorphism by S26, Proposition 9.3. Put $D(U)=D((B,B^+)^\square)$. The morphism of Huber pairs induces the analytic ring map

$$
(A,A^+)^\square\to(B,B^+)^\square.
$$

**Input Theorem 6.4 (Scholze).** The forgetful functor $D(U)\to D((A,A^+)^\square)$ is fully faithful. Its left adjoint is base change by analytic tensor product along the analytic ring map above, denoted by restriction $M\mapsto M|_U$. This localization is compatible with base change of discrete Huber pairs. See S26, Propositions 10.1–10.2.

Let $L_B$ denote analyticization at the target analytic ring $(B,B^+)^\square$. Using the adjunction of Chapter 3, §3.5, first view the global analytic module $M$ as a condensed $A$-module and then compute

$$
M|_U\simeq L_B(B\otimes_A^L M).
$$

The base ring is extended along $A\to A[1/f]$, and the local bounded subring $B^+$ determines the target measures. For example, on $U(T/1)$ in §6.6, ordinary extension of scalars is the identity, and analyticization at the target changes the measures.

## 6.5 Čech Descent

**Input Theorem 6.5 (Scholze).** If $\{U_i\}$ is a finite rational cover of $\operatorname{Spa}(A,A^+)$, restriction gives an equivalence

$$
D((A,A^+)^\square)
\xrightarrow{\ \sim\ }
\operatorname{Tot}\left(
\prod_iD(U_i)\rightrightarrows
\prod_{i,j}D(U_i\cap U_j)
\rightrightarrows\cdots
\right)
$$

See S26, Theorem 9.8 and Lecture X. RC26, Theorem 5.6.8, gives the corresponding result in the light setting. Here totalization takes place in stable $\infty$-categories, incorporating objects, morphisms, and higher coherence data. [Appendix G](G_cech_descent_and_totalization.md) describes those data, and [Appendix Y](Y_rational_descent_proof_modules.md) proves finite gluing from compatibility of the localizations.

**Example 6.6 (A two-open cover over the integers).** In $\operatorname{Spa}(\mathbb Z,\mathbb Z)$, take $U_2=U(1/2)$ and $U_3=U(1/3)$, imposing $|2|=1$ and $|3|=1$, respectively. Every valuation satisfies $1=|3-2|\le\max(|2|,|3|)\le1$, so it belongs to at least one of the opens. Their intersection is $U(1/6)$. By §6.4, the underlying rings and bounded subrings on the three opens are, respectively,
$\mathbb Z[1/2]$, $\mathbb Z[1/3]$, $\mathbb Z[1/6]$.

Write $D_2,D_3,D_6$ for the derived categories of analytic modules for the three opens. Theorem 6.5 and the finite-intersection calculation for a two-open cover give $D(\mathbb Z^\square)\simeq D_2\times_{D_6}D_3$. The unit, for example, gives the two local units with their canonical identification in $D_6$. This pullback is taken in the category of $\infty$-categories and includes both objects and mapping spaces. [Finite intersections in Appendix Y](Y_rational_descent_proof_modules.md)

Now let $C$ be the cofiber of multiplication by two on the global unit. Restriction preserves units and cofibers, so restriction to $U_2$ gives the cofiber of multiplication by $2$ on $\underline{\mathbb Z[1/2]}$. Since $2$ is invertible, the cofiber is zero. On $U_3$, multiplication by $2$ is injective, with cofiber $\underline{\mathbb Z/2}$ in degree zero. Both restrictions vanish on the intersection. These local objects and their equivalence on the intersection recover $C$.

## 6.6 Example: Two Discrete Huber Pairs for $\mathbb Z[T]$

Let $A=\mathbb Z[T]$. Distinguish the two Huber pairs

$$
(A,A)
\qquad\text{and}\qquad
(A,\mathbb Z).
$$

The first pair $(A,A)$ requires $|T|\le1$ and gives the discrete adic chart of the affine scheme. The other pair $(A,\mathbb Z)$ requires only the integers to be bounded and allows valuations with $|T|>1$. For a general finite-type $\mathbb Z$-algebra, the second plus subring is the integral closure $A_{\mathbb Z}^+$ of the image of $\mathbb Z$ in $A$. In this example it is $\mathbb Z$. Indeed, substituting a positive-degree polynomial into a monic equation with integral coefficients gives a leading term whose degree strictly exceeds the degree of every other term.

For example, fix a prime $\ell$, send $T$ to $\ell^{-1}\in\mathbb Q_\ell$, and take the $\ell$-adic valuation. This gives a point of the relative analytic chart satisfying $|\mathbb Z|_\ell\le1$ and $|T|_\ell=\ell$. Thus $\operatorname{Spa}(A,A)$ is the proper rational open $U(T/1)$ in the relative chart.

The measure objects also distinguish the two structures. Take $S=\mathbb N\cup\{\infty\}$ to be the one-point compactification of the discrete set $\mathbb N$. An integer-valued continuous function is determined by its value at $\infty$ and its finitely supported deviations from that value, so $C(S,\mathbb Z)\cong\mathbb Z\oplus\bigoplus_{\mathbb N}\mathbb Z$. Using the measure formula in S26, Proposition 7.8, and the calculations of the two structures in Lecture VIII, the measure comparison on the point in this basis is

$$
\left(\prod_{n\ge0}\mathbb Z\right)\otimes_{\mathbb Z}\mathbb Z[T]
\longrightarrow \prod_{n\ge0}\mathbb Z[T].
$$

Each element on the left involves only finitely many powers $T^k$, so the polynomial sequences in its image have a uniform degree bound. The element $(T^n)_{n\ge0}$ on the right has no such bound. The comparison is therefore not surjective. Chapter 7 uses $j_!$ along an open immersion to construct compactly supported pushforward.

## 6.7 Analytic Modules on a Rational Atlas

Chapter 4 starts with one analytic ring and selects condensed modules satisfying the measure extension criterion. This chapter starts with that global category and changes coordinates and measures on each rational open, producing different restriction functors. Descent requires compatibility of the restrictions on overlaps and detection of global zero objects by the whole cover. Appendix Y uses these inputs to reconstruct the global category. Chapter 7 computes compactly supported pushforward along open immersions for the bounded chart of $\mathbb Z[T]$.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-6)

<div data-mb-exercise="v2-6-1">

**Exercise 6.1.** State the multiplicativity and triangle inequality of a valuation.

</div>

<div data-mb-exercise="v2-6-2">

**Exercise 6.2.** For $U(g/f)$, explain the meaning of $|g(x)|\le|f(x)|\ne0$.

</div>

<div data-mb-exercise="v2-6-3">

**Exercise 6.3.** For $(\mathbb Z,\mathbb Z)$, compare the trivial valuation, a $p$-adic valuation, and a valuation supported at $(p)$. Explain why the usual Archimedean absolute value fails $|\mathbb Z|\le1$ and thus does not define a point of this Spa.

</div>

<div data-mb-exercise="v2-6-4">

**Exercise 6.4.** Glue the units on the two opens of Example 6.6. Prove that the sequence of abelian groups
$0\to\mathbb Z\to\mathbb Z[1/2]\oplus\mathbb Z[1/3]\to\mathbb Z[1/6]\to0$
is exact, taking the last nonzero arrow to be the difference of the two restrictions. Identify the categorical result used to glue the analytic modules.

</div>
