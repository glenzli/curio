# Chapter 5: From Dirac combinations to measures

On the convergent sequence $S=\mathbb N\cup\{\infty\}$, every continuous integer-valued function is eventually constant. Evaluating a measure on such a function can thus take only finitely many operations, even when the measure itself has infinitely many nonzero coordinates. This gives an integer-valued measure outside the finite Dirac combinations. We first state the cofiber criterion, then compute this example and its rational base change.

## 5.1 Dirac cofibers and complete modules

Fix a condensed commutative ring $A$, the test level $\mathbf{ED}_\kappa$, and a measure theory $S\mapsto\mathcal M[S]$. For each $S$, there is a natural Dirac map

$$
\delta_S:A[\underline S]\longrightarrow\mathcal M[S].
$$

Write

$$
K_S^{\mathcal M}
:=
\operatorname{cofib}(\delta_S).
$$

**Proposition 5.1.1 (Criterion for local objects).** For $C\in D(A)$, the following conditions are equivalent.

1. For each $S\in\mathbf{ED}_\kappa$, the natural map
   $$
   R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
   \longrightarrow
   R\underline{\operatorname{Hom}}_A(A[\underline S],C)
   $$
   is an equivalence.
2. For each $S\in\mathbf{ED}_\kappa$,
   $$
   R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)\simeq0.
   $$

**Proof.** To the cofiber triangle

$$
A[\underline S]\longrightarrow\mathcal M[S]
\longrightarrow K_S^{\mathcal M}\longrightarrow A[\underline S][1]
$$

apply $R\underline{\operatorname{Hom}}_A(-,C)$, contravariantly in the first variable, obtaining a fiber sequence

$$
R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C).
$$

The last arrow is an equivalence exactly when its fiber is zero. Apply this observation for every $S$.

For an analytic ring, the structure theorem in Volume II detects completeness of $C$ by global derived Hom and makes the localization kernel a tensor ideal. If $C$ is complete, the derived tensor product of $K_S^\mathcal M$ with any $D\in D(A)$ belongs to that kernel. Hence

$$
\operatorname{Map}_{D(A)}\bigl(D,R\underline{\operatorname{Hom}}_A(K_S^\mathcal M,C)\bigr)
\simeq \operatorname{Map}_{D(A)}(D\otimes_A^{\mathbb L}K_S^\mathcal M,C)
\simeq0 .
$$

It follows that internal Hom vanishes. Conversely, taking the mapping spectrum from the unit $A$ into internal Hom recovers the global orthogonality condition. [The analytic ring structure theorem in Volume II](../volume-2/03_analytic_rings_formal_conditions.md)

The axioms above use extremally disconnected test spaces. In the solid case, the structure theorem also extends $\mathbb Z^\square[S]$ and the Dirac map to profinite spaces. Complete objects are orthogonal to these extended cofibers too. The convergent sequence and Cantor space below use this extension.

## 5.2 Finite sets: the cone vanishes

Take the solid analytic ring

$$
(\mathbb Z,\mathbb Z^\square),
$$

whose degree-zero analytic modules are precisely solid abelian groups. If $S$ is finite, the Dirac map is an isomorphism of condensed abelian groups

$$
\mathbb Z[\underline S]\xrightarrow[\sim]{\delta_S}
\mathbb Z^\square[S]\cong\underline{\mathbb Z[S]}.
$$

**Proof.** The set $S$ is a coproduct of $|S|$ points. The free functor sends it to a finite direct sum of $|S|$ copies of $\underline{\mathbb Z}$. The measure object is the same discrete condensed group, by [Section 4.1](04_solid_tensor_examples.md#41-finite-sets). The Dirac map sends each generator $[s]$ to evaluation at $s$, denoted $\delta_s$. For an integer-valued measure $\mu$, take coefficients $a_s=\mu(1_{\{s\}})$. Then

$$
\mu=\sum_{s\in S}a_s\delta_s.
$$

This coordinate formula gives an inverse on discrete groups, and also after condensation. Thus $K_S^\square\simeq0$ and the finite free object is already solid.

## 5.3 A non-Dirac measure on the one-point compactification

Give

$$
S=\mathbb N\cup\{\infty\}
$$

the one-point compactification topology. This space is profinite and fails to be extremally disconnected, so we use the solid extension to profinite spaces described in Section 5.1. A continuous map $f:S\to\mathbb Z$ must eventually agree with $f(\infty)$. Let $e_n$ be the indicator function of the $n$th point. Each $f$ has a unique expression

$$
f=c\mathbf1+\sum_{n\in F}d_ne_n,
\qquad F\subset\mathbb N\text{ finite}.
$$

giving

$$
C(S,\mathbb Z)
\cong
\mathbb Z\mathbf1\oplus\bigoplus_{n\ge1}\mathbb Ze_n
$$

and

$$
\mathbb Z^\square[S](*)
=\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z)
\cong
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

To compute the image of $\delta_S$ at the point, find the value there of the free condensed group. Sheafification of $T\mapsto\mathbb Z[\operatorname{Cont}(T,S)]$ gives $\mathbb Z[\underline S]$. Every cover of a point has a nonempty member. Choosing a point in that member gives a section of the covering map, so the sieve it generates contains $\operatorname{id}_*$. The covering sieves of the point are all maximal. Neither application of the plus construction changes the value there, and $\mathbb Z[\underline S](*)=\mathbb Z[S]$. Thus only finite sums occur in the source of the Dirac map at the point. [Volume I, Appendix H, Section H.1](../volume-1/H_exact_sheafification_and_derived_tools.md#h1-matching-families-and-the-plus-construction)

In measure coordinates, $\delta_\infty$ has value $1$ on $\mathbf1$ and $0$ on each $e_k$. The measure $\delta_n$ also has value $1$ on $\mathbf1$ and has the Kronecker delta value $\delta_{kn}$ on $e_k$. Thus $\delta_n-\delta_\infty$ changes just the $n$th coordinate among the $e_k$, and the image of the finite Dirac combinations is exactly

$$
\mathbb Z\times\bigoplus_{n\ge1}\mathbb Z
\subsetneq
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

Strict inclusion follows from the element

$$
\mu=(0,1,1,1,\ldots)
$$

It takes the value $\sum d_n$ on the continuous function $c\mathbf1+\sum d_ne_n$. The sum is always finite, so $\mu$ is a valid integer-valued measure. Infinitely many of its coordinates are nonzero, so it lies outside the image of $\delta_S(*)$. An isomorphism induces a bijection on every test object. Hence $\delta_S$ is not an isomorphism and its cofiber $K_S^\square$ is nonzero.

Given a map $\mathbb Z[\underline S]\to C$ to a solid abelian group $C$, orthogonality in Section 5.1 and $\pi_0$ of the global mapping spectrum give a unique extension along the Dirac map to the measure object. The cofiber vanishes for finite sets, so tests on finite sets alone cannot detect this extension requirement.

## 5.4 A $p$-adic Cantor system

Let $S=\{0,1\}^{\mathbb N}$ with finite quotients $S_m=\{0,1\}^m$. First compute finitely additive clopen-set measures with values in $\mathbb Z_p$. Continuous integer-valued functions factor through a finite quotient, so $C(S,\mathbb Z)=\varinjlim_m C(S_m,\mathbb Z)$. Apply $\operatorname{Hom}_{\mathbb Z}(-,\mathbb Z_p)$ to the colimit to obtain

$$
\operatorname{Hom}_{\mathbb Z}\bigl(C(S,\mathbb Z),\mathbb Z_p\bigr)
\cong
\varprojlim_m\mathbb Z_p[S_m],
$$

with transition maps given by pushforward along $S_{m+1}\to S_m$. Write the term at level $m$ as

$$
\mu_m=\sum_{x\in S_m}a_x^{(m)}[x],
\qquad a_x^{(m)}\in\mathbb Z_p,
$$

Then compatibility is exactly

$$
a_x^{(m)}
=a_{(x,0)}^{(m+1)}+a_{(x,1)}^{(m+1)}.
$$

Every clopen subset is a union of cylinder sets at some finite level. Sum the corresponding coefficients to get its mass. Compatibility makes the result independent of the level. Conversely, any finitely additive clopen-set measure gives such coefficients at each level. This computes the global coefficient group of the measures. Comparing module objects after base change of analytic rings also requires the specified analytic structures and the base change theorem. For real liquid measure objects, check the sum of the powers of the absolute values at every level. [Volume II, Chapter 5](../volume-2/05_liquid_vector_spaces.md)

## 5.5 Ordinary base change misses measures with no common denominator

Keep the space $S$ of Section 5.3. Tensoring the integer-valued measures with $\mathbb Q$ in the ordinary sense gives the natural map

$$
(\mathbb Z\times\prod_n\mathbb Z)\otimes_{\mathbb Z}\mathbb Q
\longrightarrow
\mathbb Q\times\prod_n\mathbb Q.
$$

Every element on the left can be represented as $(a,(b_n))/m$, with a common nonzero integer denominator $m$ for all coordinates. The element on the right

$$
\left(0,1,\frac12,\frac13,\ldots\right)
$$

has no common denominator, so it lies outside the image. The output thus fails to give the expected object of coordinatewise rational measures.

This computation is in ordinary abelian groups. To obtain the coordinatewise rational measure object on the right, specify the target analytic structure and apply the corresponding analytic base change theorem.

## 5.6 A rational open can change only the subring of bounded elements

A discrete Huber pair $(A,A^+)$ defines an analytic ring $(A,A^+)^\square$. Given $g,f_1,\ldots,f_r\in A$ satisfying the rational-domain hypotheses, the corresponding domain is

$$
U=\bigl\{x\in\operatorname{Spa}(A,A^+):
|g(x)|\ne0,\ |f_i(x)|\le |g(x)|\ \text{for all }i\bigr\},
$$

with coordinate ring denoted

$$
A\left\langle\frac{f_1,\ldots,f_r}{g}\right\rangle.
$$

In the discrete case the coordinates are $B=A[1/g]$. The ring $B^+$ is the integral closure of $A^+[f_1/g,\ldots,f_r/g]$ in $B$. See [Volume II, Chapter 6](../volume-2/06_discrete_huber_pairs_and_analytic_rings.md) for the coordinate calculation and the theorem on rational descent of analytic modules.

**Example 5.6.1.** Take $(A,A^+)=(\mathbb Z[T],\mathbb Z)$. If $b\in\mathbb Z[T]$ has positive degree, then in any monic equation over the integers the leading term $b^n$ has strictly greater degree than the other terms. Thus $\mathbb Z$ is integrally closed in $A$. With denominator $g=1$ and numerator $f_1=T$, the rational open $U=\{x:|T(x)|\le1\}$ has coordinates

$$
B=\mathbb Z[T],\qquad B^+=\mathbb Z[T].
$$

This is a proper open subset. For a nonzero polynomial, put $|f|=2^{\deg f}$, and put $|0|=0$. Degrees add under multiplication, and the degree of a sum is at most the maximum of the two degrees, so this is a multiplicative valuation. It is continuous since the base ring is discrete. Nonzero integers have value $1$, so this defines a point of $\operatorname{Spa}(A,A^+)$. The point has $|T|=2$ and lies outside $U$. The rational localization keeps the underlying ring and enlarges the set of elements required to be bounded.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-5)

<div data-mb-exercise="v4-5-1">

**Exercise 5.1.** Reprove Proposition 5.1.1 from the cofiber triangle, explaining why the direction of the maps reverses.

</div>

<div data-mb-exercise="v4-5-2">

**Exercise 5.2.** For $S=\mathbb N\cup\{\infty\}$, compute the values of $\delta_\infty$ and $\delta_n$ on the basis $\mathbf1,e_1,e_2,\ldots$. Express arbitrary finitely supported coordinates $(a,(b_k)_{k\ge1})$ using these measures, and hence find the image of the Dirac map at the point.

</div>

<div data-mb-exercise="v4-5-3">

**Exercise 5.3.** Choose $p$-adic coefficients on $S_m=\{0,1\}^m$ and construct a compatible lift to the next level. Explain why the lift is generally nonunique.

</div>

<div data-mb-exercise="v4-5-4">

**Exercise 5.4.** Prove that $(0,1,1/2,1/3,\ldots)$ is outside the image of the base change map of Section 5.5.

</div>

<div data-mb-exercise="v4-5-5">

**Exercise 5.5.** List the two kinds of information that are missing from the construction of a Huber rational localization if only $A$ is given, without $A^+$.

</div>
