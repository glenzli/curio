# Appendix B. Worked Examples and Type Checks

## B.0 Purpose

The objects of Volume II are abstract. These examples and type checks identify the mathematical objects and operations behind the formulas.

## B.1 Finite Discrete Test Objects

Let $S=\{1,\ldots,n\}$ be a finite discrete set. Then

$$
\mathbb Z^\square[S]\cong\mathbb Z[\underline S]\cong\underline{\mathbb Z}^{\oplus n}.
$$

Therefore

$$
\mathbb Z^\square[S]\otimes^{L,\square}\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T]
$$

reduces to the ordinary free abelian group formula

$$
\mathbb Z^n\otimes\mathbb Z^m\cong\mathbb Z^{nm}.
$$

## B.2 Infinite Profinite Objects

Let $S=\mathbb Z_p$. This is a profinite space. Volume I, Appendix F, shows that

$$
C(S,\mathbb Z)
$$

is free abelian, so there is a set $I$ such that

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}.
$$

The set $I$ depends on the choice of basis. The object $\mathbb Z^\square[S]$ itself is canonical.

## B.3 Type Check for Analyticization

Let $(A,\mathcal M)$ be a commutative analytic ring. In the formula

$$
C\otimes_{(A,\mathcal M)}^LD
=
L_{(A,\mathcal M)}(C\otimes_A^LD)
$$

the types are as follows.

1. We have $C,D\in D(A,\mathcal M)$, also regarded as objects of $D(A)$.
2. Form $C\otimes_A^LD$ first in $D(A)$.
3. The result need not be analytic, so apply $L_{(A,\mathcal M)}$.
4. The final result belongs to $D(A,\mathcal M)$.

Thus the analytic tensor product is ordinary tensor product followed by localization.

## B.4 The Unit of a Solid Ring

The solid tensor unit is

$$
\mathbb Z^\square,
$$

It is the solidification of the ambient tensor unit $\underline{\mathbb Z}$. Since $\underline{\mathbb Z}=\mathbb Z^\square[*]$ is already solid, the unit of solidification gives the canonical equivalence. For a solid ring, the unit map is written in the solid category as

$$
\mathbb Z^\square\to R.
$$

## B.5 The Criterion for $p$-Liquid Objects

If $V$ is a $p$-liquid real vector space, then for extremally disconnected $S$,

$$
\operatorname{Hom}_{\mathbb R}(\mathcal M_{<p}[S],V)
\cong
V(S).
$$

The formula says that sections from $S$ to $V$ are integrable against the allowed measures in $\mathcal M_{<p}[S]$.

## B.6 Type Check for Rational Localization

Given the rational subset

$$
U=U\left(\frac{g_1,\ldots,g_n}{f}\right)
\subset\operatorname{Spa}(A,A^+),
$$

localization produces the Huber pair

$$
(B,B^+)
$$

and the analytic ring map

$$
(A,A^+)^\square\to(B,B^+)^\square.
$$

The associated restriction functor goes in the direction

$$
D((A,A^+)^\square)\to D((B,B^+)^\square).
$$

from modules on the whole space to modules on the open subspace.

## B.7 Type Check for the Projection Formula

Let

$$
f:\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z.
$$

If

$$
M\in D(\mathbb Z^\square),
\qquad
N\in D(A^\square),
$$

then

$$
f^*M=M\otimes_{\mathbb Z^\square}^LA^\square
\in D(A^\square).
$$

so

$$
f^*M\otimes_{A^\square}^LN
\in D(A^\square),
$$

is in the domain of $f_!$. The right-hand side

$$
M\otimes_{\mathbb Z^\square}^Lf_!N
$$

also lies in $D(\mathbb Z^\square)$. Both sides of the projection formula thus have the same type.

## B.8 Distinctions to Keep in Mind

1. Solidification and $p$-adic completion are distinct operations. They interact in the $p$-adic example.
2. The liquid category extends the perspective of Banach spaces by imposing an extension condition for measures.
3. An analytic ring includes a theory of measures $\mathcal M$ as part of its structure.
4. The functor $f_!$ is a pushforward with compact supports that accounts for boundary data.
5. Volume II develops the language used to state the complex-geometric theorems proved in Volume III.

## Exercises

**Exercise B.1.** For a finite set $S,T$, write down the correspondence of bases for $\mathbb Z[S]\otimes\mathbb Z[T]\cong\mathbb Z[S\times T]$.

**Exercise B.2.** Explain why $\prod_I\mathbb Z\otimes\prod_J\mathbb Z$ should not be replaced by $\prod_{I\times J}\mathbb Z$ in the category of ordinary abelian groups.

**Exercise B.3.** Give a type check of the analyticization formula.

**Exercise B.4.** State the categories to which the two sides of the projection formula for $f_!$ belong.
