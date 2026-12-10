# Chapter 2 — Universal Properties and the Yoneda Lemma

There is exactly one morphism from each test object to a terminal object. If we replace “exactly one” with data supplied by another functor, we arrive at the basic representability question. The Yoneda lemma shows how to construct and recognize natural transformations out of a representable presheaf. At the end of the chapter we compute the components for the single-arrow category from Chapter 1.

We continue with the size conventions of Chapter 1. Theorem 2.7 shows that the set of natural transformations out of a representable presheaf is $\mathcal U$-small.

## 2.1 Terminal and Initial Objects

**Definition 2.1.** Let $\mathcal C$ be a locally $\mathcal U$-small category. An object $1\in\mathcal C$ is terminal if for every $X\in\mathcal C$ the set $\mathcal C(X,1)$ has exactly one element.

An object $0\in\mathcal C$ is initial if for every $X\in\mathcal C$ the set $\mathcal C(0,X)$ has exactly one element.

**Proposition 2.2.** If $1$ and $1'$ are both terminal in $\mathcal C$, there is a unique isomorphism $1\cong 1'$.

**Proof.** Since $1'$ is terminal, there is a unique morphism $u:1\to 1'$. Since $1$ is terminal, there is a unique morphism $v:1'\to 1$. The composite $v\circ u:1\to 1$ must be the unique morphism $1\to 1$, namely $\operatorname{id}_1$. Similarly $u\circ v=\operatorname{id}_{1'}$, so $u$ is an isomorphism. If $w:1\to1'$ is another isomorphism, it is in particular a morphism $1\to1'$. By terminality of $1'$ it equals $u$. $\square$

**Example 2.3.** In $\mathbf{Set}_{\mathcal U}$, every singleton is terminal and the empty set is initial. In $\mathbf{Grp}$, the trivial group is both terminal and initial.

## 2.2 Universal Elements and Representable Functors

**Definition 2.4.** Let $\mathcal C$ be locally $\mathcal U$-small, and let $F:\mathcal C\to\mathbf{Set}_{\mathcal U}$. A representation of $F$ consists of an object $A\in\mathcal C$ and a natural isomorphism

$$
\theta:\mathcal C(A,-)\xrightarrow{\cong}F.
$$

If such a representation exists, $F$ is representable.

Here $\theta$ is natural in $X\in\mathcal C$, with components of type

$$
\theta_X:\mathcal C(A,X)\longrightarrow F(X).
$$

A representation of a contravariant functor $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$ consists of an object $A$ and a natural isomorphism

$$
\mathcal C(-,A)\xrightarrow{\cong}P.
$$

In this case the components

$$
\theta_X:\mathcal C(X,A)\longrightarrow P(X)
$$

are natural in $X\in\mathcal C^{\operatorname{op}}$. The two kinds of representation have opposite Hom directions, so the word “representable” alone does not fix the variance.

**Definition 2.5.** Let $F:\mathcal C\to\mathbf{Set}_{\mathcal U}$. A covariant universal element is a pair $(A,u)$ with $A\in\mathcal C$ and $u\in F(A)$ such that for every $X\in\mathcal C$ and every $x\in F(X)$ there is a unique morphism $f:A\to X$ satisfying

$$
F(f)(u)=x.
$$

If $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$, a contravariant universal element is a pair $(A,u)$ with $u\in P(A)$ such that for every $X\in\mathcal C$ and $x\in P(X)$ there is a unique morphism $f:X\to A$ satisfying

$$
P(f)(u)=x.
$$

In the covariant case, the universal arrow goes from $A$ to the test object. In the contravariant case, it goes from the test object to $A$.

**Proposition 2.6.** The functor $F:\mathcal C\to\mathbf{Set}_{\mathcal U}$ is representable if and only if $F$ has a covariant universal element.

**Proof.** If $\theta:\mathcal C(A,-)\cong F$, take

$$
u=\theta_A(\operatorname{id}_A)\in F(A).
$$

Given $x\in F(X)$, bijectivity of $\theta_X:\mathcal C(A,X)\to F(X)$ gives a unique $f:A\to X$ with $\theta_X(f)=x$. Naturality gives

$$
\theta_X(f)=F(f)(\theta_A(\operatorname{id}_A))=F(f)(u),
$$

so $(A,u)$ is universal.

Conversely, if $(A,u)$ is universal, define

$$
\theta_X:\mathcal C(A,X)\to F(X),\qquad f\mapsto F(f)(u).
$$

Universality makes each $\theta_X$ a bijection. For $g:X\to Y$,

$$
F(g)(\theta_X(f))=F(g)(F(f)(u))=F(g\circ f)(u)=\theta_Y(g\circ f),
$$

so $\theta$ is natural. $\square$

To specify the type of uniqueness, define the covariant category of elements $\operatorname{El}(F)$. Its objects are $(X,x)$, and a morphism

$$
f:(X,x)\to(Y,y)
$$

is subject to $F(f)(x)=y$ and is a morphism $f:X\to Y$ of the original category. Definition 2.5 says precisely that $(A,u)$ is initial in $\operatorname{El}(F)$. For a contravariant $P$, a morphism $f:(X,x)\to(Y,y)$ must satisfy $P(f)(y)=x$. A contravariant universal element is then terminal in $\operatorname{El}(P)$. Uniqueness of a representing object means that between two representations equipped with universal elements there is exactly one isomorphism preserving those elements. The underlying objects may admit other isomorphisms.

## 2.3 The Yoneda Lemma

**Theorem 2.7 (Yoneda Lemma).** Let $\mathcal C$ be a $\mathcal V$-small, locally $\mathcal U$-small category, let $F:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$ be a presheaf, and fix $A\in\mathcal C$. There is a natural bijection

$$
\operatorname{Nat}(\mathcal C(-,A),F)\cong F(A).
$$

In particular, the left-hand side is a $\mathcal U$-small set. The bijection sends a natural transformation $\alpha:\mathcal C(-,A)\Rightarrow F$ to

$$
\alpha_A(\operatorname{id}_A)\in F(A).
$$

Denote this map by $Y_{A,F}$. It is natural in both $A$ and $F$ in the following sense.

1. If $h:A\to B$ and $\alpha:yB\Rightarrow F$, then
   $$
   Y_{A,F}\bigl(\alpha\circ y(h)\bigr)
   =F(h)\bigl(Y_{B,F}(\alpha)\bigr).
   $$
   Both sides are elements of $F(A)$. The variable $A$ is contravariant.
2. If $\sigma:F\Rightarrow G$ and $\alpha:yA\Rightarrow F$, then
   $$
   Y_{A,G}(\sigma\circ\alpha)
   =\sigma_A\bigl(Y_{A,F}(\alpha)\bigr).
   $$
   The presheaf variable is covariant.

**Proof.** Given $a\in F(A)$, define a natural transformation $\alpha^a:\mathcal C(-,A)\Rightarrow F$ as follows. For an object $X$ and a morphism $f:X\to A$, set

$$
\alpha^a_X(f)=F(f)(a)\in F(X).
$$

If $u:Y\to X$, the naturality condition is

$$
F(u)(\alpha^a_X(f))=F(u)(F(f)(a))=F(f\circ u)(a)=\alpha^a_Y(f\circ u).
$$

This is exactly the functoriality of the contravariant functor $F$.

Conversely, given a natural transformation $\alpha$, set $a=\alpha_A(\operatorname{id}_A)$. For any $f:X\to A$, the naturality square gives

$$
\alpha_X(f)=F(f)(\alpha_A(\operatorname{id}_A))=F(f)(a).
$$

so $\alpha=\alpha^a$. Composing the two constructions in the other order gives

$$
Y_{A,F}(\alpha^a)=\alpha^a_A(\operatorname{id}_A)
=F(\operatorname{id}_A)(a)=a,
$$

Thus the two constructions are inverses.

It remains to verify naturality in both variables. If $h:A\to B$, the natural transformation $y(h):yA\Rightarrow yB$ has component at $X$ sending $f:X\to A$ to $h f:X\to B$. Consequently

$$
\begin{aligned}
Y_{A,F}(\alpha\circ y(h))
&=(\alpha\circ y(h))_A(\operatorname{id}_A)\\
&=\alpha_A(h)\\
&=F(h)\bigl(\alpha_B(\operatorname{id}_B)\bigr)\\
&=F(h)\bigl(Y_{B,F}(\alpha)\bigr),
\end{aligned}
$$

The third equality is the naturality of the transformation $\alpha:yB\Rightarrow F$ between contravariant functors at $h:A\to B$. If $\sigma:F\Rightarrow G$, then

$$
Y_{A,G}(\sigma\alpha)
=(\sigma\alpha)_A(\operatorname{id}_A)
=\sigma_A(\alpha_A(\operatorname{id}_A))
=\sigma_A(Y_{A,F}(\alpha)).
$$

Thus the bijection is natural in both variables. $\square$

**Corollary 2.8.** Under the size conventions of Theorem 2.7, the Yoneda embedding

$$
y:\mathcal C\to\widehat{\mathcal C},\qquad A\mapsto\mathcal C(-,A)
$$

is fully faithful. If $\mathcal C$ is small only at the $\mathcal V$ level, the target $\widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set}_{\mathcal U})$ should be regarded as a locally $\mathcal V$-small category.

**Proof.** For $A,B\in\mathcal C$, apply the Yoneda lemma to $F=\mathcal C(-,B)$ to get

$$
\operatorname{Nat}(\mathcal C(-,A),\mathcal C(-,B))\cong \mathcal C(A,B).
$$

The inverse bijection $\mathcal C(A,B)\to\widehat{\mathcal C}(yA,yB)$ sends $f:A\to B$ to the natural transformation given by postcomposition with $f$ at each object. This is exactly the action of $y$ on Hom sets, so $y$ is fully faithful. $\square$

## 2.4 Using the Yoneda Lemma

**Proposition 2.9.** If $A,B\in\mathcal C$ and there is a natural isomorphism

$$
\mathcal C(-,A)\cong \mathcal C(-,B),
$$

then $A\cong B$.

**Proof.** By Corollary 2.8, the given natural isomorphism corresponds to a unique morphism in $\mathcal C(A,B)$, written $f:A\to B$. Its inverse transformation corresponds to $g:B\to A$. Composition of natural transformations corresponds to composition of morphisms, so $g\circ f=\operatorname{id}_A$ and $f\circ g=\operatorname{id}_B$. Thus the induced $f$ is an isomorphism uniquely determined by the given natural isomorphism. A different natural isomorphism may induce a different underlying isomorphism. $\square$

**Example 2.10.** If a $\mathcal U$-small set $S$ represents the functor

$$
\mathbf{Set}_{\mathcal U}(A,-):
\mathbf{Set}_{\mathcal U}\to\mathbf{Set}_{\mathcal U},
$$

then $S$ and $A$ are isomorphic. Apply Proposition 2.9 to $\mathbf{Set}_{\mathcal U}^{\operatorname{op}}$ to derive this from the given covariant natural isomorphism.

## 2.5 Representability, Variance, and Naturality

**Proposition 2.11.** Suppose that $F:\mathcal C\to\mathbf{Set}_{\mathcal U}$ is represented by $(A,u)$ and that $F$ is also represented by $(B,v)$. There is a unique isomorphism $\phi:A\to B$ such that

$$
F(\phi)(u)=v.
$$

**Proof.** Apply the universality of $(A,u)$ to $v\in F(B)$ to obtain a unique $\phi:A\to B$ with $F(\phi)(u)=v$. Apply the universality of $(B,v)$ to $u\in F(A)$ to obtain a unique $\psi:B\to A$ with $F(\psi)(v)=u$. Then

$$
F(\psi\phi)(u)=F(\psi)(F(\phi)(u))=F(\psi)(v)=u.
$$

But $\operatorname{id}_A$ also satisfies $F(\operatorname{id}_A)(u)=u$. By the uniqueness for $(A,u)$, $\psi\phi=\operatorname{id}_A$. Similarly $\phi\psi=\operatorname{id}_B$, so $\phi$ is an isomorphism. If $\phi'$ also satisfies $F(\phi')(u)=v$, the uniqueness for $(A,u)$ gives $\phi'=\phi$. $\square$

**Example 2.12 (Uniqueness of the Isomorphism Preserving the Universal Element).** Let

$$
F:\mathbf{Set}_{\mathcal U}\to\mathbf{Set}_{\mathcal U},
\qquad F(X)=X\times X.
$$

The two-element set $2=\{0,1\}$ and $u=(0,1)\in F(2)$ specify a universal element. For $(x_0,x_1)\in X\times X$, the unique $f:2\to X$ is determined by $f(0)=x_0,f(1)=x_1$. The underlying set $2$ has a nontrivial automorphism $s$ exchanging $0,1$. However,

$$
F(s)(u)=(1,0)\ne(0,1)=u.
$$

so $s$ is not an automorphism of the representation $(2,u)$. The uniqueness in Proposition 2.11 concerns the category of objects equipped with universal elements. Forgetting the universal element leaves the category $\mathbf{Set}_{\mathcal U}$.

**Example 2.13 (A Nonrepresentable Functor).** Some set-valued functors fail to be representable. Consider the power set functor

$$
\mathcal P:\mathbf{Set}_{\mathcal U}\to\mathbf{Set}_{\mathcal U},
\qquad X\mapsto\mathcal P(X)
$$

which sends a morphism $f:X\to Y$ to the direct image function $\mathcal P(f):\mathcal P(X)\to\mathcal P(Y)$. If $\mathcal P$ were represented by a set $A$, there would be a natural isomorphism

$$
\mathbf{Set}(A,X)\cong\mathcal P(X)
$$

for all sets $X$. Take $X=\varnothing$. If $A\ne\varnothing$, then $\mathbf{Set}(A,\varnothing)=\varnothing$, but $\mathcal P(\varnothing)=\{\varnothing\}$, a contradiction. Thus $A=\varnothing$. Taking $X=\{0,1\}$ now gives

$$
\mathbf{Set}(\varnothing,X)
$$

as a singleton, whereas $\mathcal P(X)$ has four elements. This is again a contradiction, so $\mathcal P$ is not representable.

**Example 2.14 (Check Variance First).** In the category of finite-dimensional vector spaces $\mathbf{Vect}^{\mathrm{fd}}_k$, dualization has type

$$
D=(-)^*:
(\mathbf{Vect}^{\mathrm{fd}}_k)^{\operatorname{op}}
\longrightarrow\mathbf{Vect}^{\mathrm{fd}}_k,
$$

whereas the identity functor has type

$$
\operatorname{id}:\mathbf{Vect}^{\mathrm{fd}}_k
\longrightarrow\mathbf{Vect}^{\mathrm{fd}}_k.
$$

Their source categories differ, so the expression “$\operatorname{id}\Rightarrow D$” has no natural transformation type. One can compare $\operatorname{id}$ with the covariant double-dual functor $D^2=(-)^{**}$. The evaluation maps

$$
\iota_V:V\to V^{**},\qquad
\iota_V(v)(\lambda)=\lambda(v)
$$

form a natural transformation. On the finite-dimensional subcategory each $\iota_V$ is an isomorphism.

**Example 2.15 (Objectwise and Natural Isomorphism).** Let $k$ be a field of characteristic different from $2$ that is $\mathcal U$-small. Let $BC_2$ be the one-object category associated with the cyclic group $C_2=\{1,s\}$, which is $\mathcal U$-small. Define two functors

$$
R_{\mathrm{triv}},R_{\mathrm{sgn}}:BC_2\to\mathbf{Vect}_k
$$

both sending the unique object to the one-dimensional space $k$, with the actions

$$
R_{\mathrm{triv}}(s)=\operatorname{id}_k,
\qquad
R_{\mathrm{sgn}}(s)=-\operatorname{id}_k.
$$

Their values at the object are isomorphic. If $\alpha:R_{\mathrm{triv}}\Rightarrow R_{\mathrm{sgn}}$ were a natural transformation, the naturality of its unique component $\alpha_*:k\to k$ at $s$ would require

$$
(-\operatorname{id}_k)\alpha_*
=\alpha_*\operatorname{id}_k,
$$

or equivalently $2\alpha_*=0$. The characteristic assumption gives $\alpha_*=0$, which is not invertible. Thus $R_{\mathrm{triv}}$ and $R_{\mathrm{sgn}}$ are objectwise isomorphic but not naturally isomorphic. The obstruction lies in the naturality square for the group action.

## 2.6 A Yoneda Calculation on a Single Arrow

**Example 2.16 (A Presheaf on a Single Arrow).** Let $\mathcal C=[1]$ have unique nonidentity morphism $s:0\to1$. Take a contravariant presheaf $P$ with $P(0)=\{a,b\}$ and $P(1)=\{u,v\}$, and let $P(s)$ send $u,v$ both to $a$. Write $yi=\mathcal C(-,i)$ for the representable presheaf indexed by $i$.

| Presheaf | Value at $0$ | Value at $1$ | Restriction along $s$ |
| --- | --- | --- | --- |
| $y0$ | $\{\operatorname{id}_0\}$ | $\varnothing$ | Empty function |
| $y1$ | $\{s\}$ | $\{\operatorname{id}_1\}$ | $\operatorname{id}_1\mapsto s$ |
| $P$ | $\{a,b\}$ | $\{u,v\}$ | $u,v\mapsto a$ |

A natural transformation from $y0$ to $P$ is determined by the image of $\operatorname{id}_0$, which may be $a$ or $b$. For a natural transformation from $y1$ to $P$, first choose the image of $\operatorname{id}_1$ to be $u$ or $v$. Naturality then forces $s$ to map to $a$. Thus precomposing the two maps $y1\to P$ along $y(s):y0\to y1$ gives the same map $y0\to P$, whose corresponding element is $a$. This is the naturality of Theorem 2.7 in the object variable.

[Chapter 5](05_representables_density_generators.md) uses these four morphisms from representables to $P$ to reconstruct $P$ and shows where the two equal precomposites enter the colimit.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-2)

<div data-mb-exercise="ct-2-1">

**Exercise 2.1.** Prove that initial objects, if they exist, are unique up to unique isomorphism.

</div>

<div data-mb-exercise="ct-2-2">

**Exercise 2.2.** State the universal property of the binary product in $\mathbf{Set}_{\mathcal U}$, written $A\times B$, and reformulate it as a representation of a functor.

</div>

<div data-mb-exercise="ct-2-3">

**Exercise 2.3.** Let $M$ be a monoid regarded as a one-object category. Describe the algebraic structure equivalent to a set-valued presheaf on this category.

</div>

<div data-mb-exercise="ct-2-4">

**Exercise 2.4.** Prove the covariant version of the Yoneda lemma.
$$
\operatorname{Nat}(\mathcal C(A,-),F)\cong F(A).
$$

</div>

<div data-mb-exercise="ct-2-5">

**Exercise 2.5.** Prove that the Yoneda embedding reflects isomorphisms. If $y(f)$ is an isomorphism of presheaves, then $f$ is an isomorphism in $\mathcal C$.

</div>

<div data-mb-exercise="ct-2-6">

**Exercise 2.6.** Given two representations of the same covariant functor $F$, prove that a unique isomorphism between the representing objects preserves the universal elements.

</div>

<div data-mb-exercise="ct-2-7">

**Exercise 2.7.** Prove that the identity functor
$\operatorname{id}_{\mathbf{Set}_{\mathcal U}}$
is representable, and find its universal element.

</div>

<div data-mb-exercise="ct-2-8">

**Exercise 2.8.** Prove that the constant two-element functor
$\Delta 2:\mathbf{Set}_{\mathcal U}\to\mathbf{Set}_{\mathcal U}$
is not representable.

</div>

<div data-mb-exercise="ct-2-9">

**Exercise 2.9.** Let $\mathcal C$ be a $\mathcal U$-small category and suppose $Q\in\widehat{\mathcal C}$. Define the presheaf directly by
$$
P(X)=\mathcal C(X,A)\sqcup\mathcal C(X,B),
$$
with precomposition on each summand giving the action on morphisms. Compute $\operatorname{Nat}(P,Q)$ using only the universal property of coproducts of sets and the Yoneda lemma.

</div>

<div data-mb-exercise="ct-2-10">

**Exercise 2.10.** Give the domains and codomains of $(-)^*$, $(-)^{**}$, and the identity functor. Explain why the evaluation maps of Chapter 1 give $\operatorname{id}\Rightarrow(-)^{**}$, whereas the expression $\operatorname{id}\Rightarrow(-)^*$ has no natural transformation type on the category of all linear maps.

</div>
