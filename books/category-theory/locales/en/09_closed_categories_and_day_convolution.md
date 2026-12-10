# Chapter 9 — Closed Categories, Tensor–Hom Adjunctions, and Day Convolution

A function of two arguments in sets can be transposed into a map to a function set. A closed monoidal category expresses this as $-\otimes X\dashv[X,-]$. We first see how the adjunction gives evaluation, then use Chapter 11's coends to extend the tensor on a small monoidal category to presheaves. Our example of parity-graded sets will also give an internal Hom with separate components for maps that preserve degrees and maps that switch them.

## 9.1 Closed Monoidal Categories

**Definition 9.1.** A monoidal category $(\mathcal C,\otimes,\mathbb 1)$ is right closed if for each $X\in\mathcal C$ the functor

$$
-\otimes X:\mathcal C\to\mathcal C
$$

has a right adjoint, denoted by

$$
[X,-]:\mathcal C\to\mathcal C.
$$

Equivalently, there is a natural isomorphism

$$
\mathcal C(Y\otimes X,Z)\cong\mathcal C(Y,[X,Z]).
$$

If every $X\otimes-$ has a right adjoint, the category is called left closed. A category with both structures is biclosed. Symmetry gives natural isomorphisms between the two tensor functors, so left and right closure are equivalent in a symmetric monoidal category.

**Example 9.2.** The category $\mathbf{Set}$ is closed under Cartesian product, with the function set as internal Hom:

$$
[X,Z]=Z^X.
$$

The adjunction bijection is currying:

$$
\mathbf{Set}(Y\times X,Z)\cong\mathbf{Set}(Y,Z^X).
$$

**Example 9.3.** The category $\mathbf{Vect}_k$ is closed under tensor product, with the space of linear maps $\operatorname{Hom}_k(X,Z)$ as internal Hom. The adjunction is

$$
\mathbf{Vect}_k(Y\otimes_k X,Z)\cong
\mathbf{Vect}_k(Y,\operatorname{Hom}_k(X,Z)).
$$

## 9.2 Evaluation and the Adjunction Unit

**Definition 9.4.** The evaluation morphism for a closed structure is the transpose of $\operatorname{id}_{[X,Z]}$ under the adjunction:

$$
\operatorname{ev}_{X,Z}:[X,Z]\otimes X\to Z.
$$

For every $f:Y\otimes X\to Z$, its curried form $\bar f:Y\to[X,Z]$ satisfies

$$
\operatorname{ev}_{X,Z}\circ(\bar f\otimes\operatorname{id}_X)=f
$$

The transpose of $\operatorname{id}_{Y\otimes X}$, namely $\eta^X_Y:Y\to[X,Y\otimes X]$, is the unit of the adjunction, and $\operatorname{ev}_{X,Z}$ is the counit. Transposition can be written as $\bar f=[X,f]\circ\eta^X_Y$.

Internal Hom is contravariant in $X$ and covariant in $Z$. Given $u:X'\to X$ and $v:Z\to Z'$, the morphism $[X,Z]\to[X',Z']$ is the transpose of the composite

$$
[X,Z]\otimes X'
\xrightarrow{\operatorname{id}\otimes u}
[X,Z]\otimes X
\xrightarrow{\operatorname{ev}_{X,Z}} Z
\xrightarrow{v} Z'
$$

Uniqueness of transposes gives the identity and composition laws.

**Proposition 9.5.** In a right closed monoidal category, the functor $-\otimes X$ preserves all existing small colimits.

**Proof.** The functor $-\otimes X$ is a left adjoint, so Theorem 4.7 applies. $\square$

## 9.3 Cartesian Closed Categories

**Definition 9.6.** Let $\mathcal C$ have finite products. If for every $X$ the product functor $-\times X$ has a right adjoint $(-)^X$, then $\mathcal C$ is called Cartesian closed.

**Example 9.7.** The exponentials of $\mathbf{Set}$ were computed in Example 9.2. For a small category $\mathcal C$, the exponential of presheaves $X,Z$ is

$$
Z^X(U)=\operatorname{Nat}(yU\times X,Z).
$$

Restriction precomposes in the $yU$ variable. By Theorem 5.3, any $P$ is a small colimit of representables. The product $-\times X$ is computed pointwise and preserves this colimit, since each $-\times X(U)$ is a left adjoint. Thus both $\operatorname{Nat}(P,Z^X)$ and $\operatorname{Nat}(P\times X,Z)$ are sets of families of elements of the respective $\operatorname{Nat}(yU\times X,Z)$ compatible over the category of elements. The resulting bijection is natural in $P,Z$.

After [Chapter 14](14_sites_sheaves_and_topoi.md), the same formula can be used for exponentials of sheaves. If $X,Z$ is a sheaf and $S\subseteq yU$ is a covering sieve, precomposing with the sheafified map $aS\to a(yU)$ gives, under the adjunction, precisely the bijection in the sheaf condition. Hence $aS\to a(yU)$ is an isomorphism. Sheafification preserves products, so $a(S\times X)\cong a(yU\times X)$, and the sheafification adjunction then gives $\operatorname{Nat}(yU\times X,Z)\cong\operatorname{Nat}(S\times X,Z)$. This is the sheaf condition for $Z^X$ as constructed above. Products of sheaves are computed in presheaves, so the same natural bijection gives exponentials of sheaves.

**Proposition 9.8.** In a category with finite products, suppose both pairs $(E,\operatorname{ev})$ and $(E',\operatorname{ev}')$ give an exponential of $Z$ by $X$. Then there is a unique isomorphism $i:E\to E'$ with $\operatorname{ev}'\circ(i\times\operatorname{id}_X)=\operatorname{ev}$.

**Proof.** The object $Z^X$ represents the functor

$$
Y\longmapsto\mathcal C(Y\times X,Z).
$$

The evaluation maps of the two exponentials are the universal elements of these contravariant representations. Proposition 2.9, in its form preserving the universal elements, gives a unique isomorphism between the representations compatible with those elements. Here compatibility is precisely the equation $\operatorname{ev}'\circ(i\times\operatorname{id}_X)=\operatorname{ev}$. $\square$

## 9.4 Day Convolution

**Definition 9.9.** Let $\mathcal C$ be a small monoidal category, and let $\widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})$. Define the Day convolution of presheaves $P,Q$ by the formula

$$
(P\star Q)(c)=
\int^{a,b\in\mathcal C}
P(a)\times Q(b)\times\mathcal C(c,a\otimes b)
$$

By Proposition 11.8, its elements are represented by triples $(p,q,h)$, where $p\in P(a)$, $q\in Q(b)$, and $h:c\to a\otimes b$. For $u:a\to a'$ and $v:b\to b'$, and for $p'\in P(a')$ and $q'\in Q(b')$, the generating relations are

$$
(P(u)(p'),\,Q(v)(q'),\,h)\sim(p',\,q',\,(u\otimes v)\circ h).
$$

These relations are stable under precomposition in $h$, so restriction along $c'\to c$ is given by precomposition. Natural transformations of $P,Q$ act on the respective entries $p,q$ and preserve the relations by naturality. This gives a bifunctor $\star$.

Convolution can also be viewed as a pointwise Kan extension. Let $(P\boxtimes Q)(a,b)=P(a)\times Q(b)$ and take its left extension along $\otimes^{\operatorname{op}}:(\mathcal C\times\mathcal C)^{\operatorname{op}}\to\mathcal C^{\operatorname{op}}$. The objects of the comma category in Theorem 6.5 are indexed by $h:c\to a\otimes b$. Its morphisms impose exactly the relations above in the colimit, so the pointwise formula gives the same presheaf.

**External Theorem 9.10.** Day convolution makes $\widehat{\mathcal C}$ monoidal with unit $y(\mathbb1)$. The Yoneda embedding

$$
y:\mathcal C\to\widehat{\mathcal C}
$$

is strong monoidal with structure isomorphisms

$$
y(a)\star y(b)\cong y(a\otimes b).
$$

Convolution coherence is an external result. Taking $\mathcal C^{\operatorname{op}}$ as the source in Day's construction, the kernel of the convolution formula is $\mathcal C(c,a\otimes b)$. Day's equation (3.1) and Theorem 3.3 give the tensor, unit, and coherence used here. See [Day, *On Closed Categories of Functors*, §3](https://people.math.rochester.edu/faculty/doug/otherpapers/DayReport.pdf#page=19).

For representable presheaves, take $p:a'\to a$, $q:b'\to b$, and $h:c\to a'\otimes b'$. Sending a triple to $(p\otimes q)\circ h$ gives a natural map to $\mathcal C(c,a\otimes b)$. The relations make this well defined, and every triple is equivalent to $(\operatorname{id}_a,\operatorname{id}_b,(p\otimes q)\circ h)$. This gives the calculation on representables in the theorem directly.

Compatibility with associativity can also be checked on representatives. Composing the structure maps in the two layers of coends represents an element of the triple convolution by $p:a'\to a$, $q:b'\to b$, $r:d'\to d$, and $h:c\to(a'\otimes b')\otimes d'$. The associator reassociates $h$, and the two composites of the Yoneda structure isomorphisms give

$$
\alpha_{a,b,d}\bigl((p\otimes q)\otimes r\bigr)h,\qquad
\bigl(p\otimes(q\otimes r)\bigr)\alpha_{a',b',d'}h.
$$

These arrows are equal by naturality of $\alpha$. For the unit condition, take representatives of $f:b'\to\mathbb1$ and $p:a'\to a$ and use the coend relation to absorb $f$ into the structure arrow. The comparison is then between $\lambda_a(\operatorname{id}_{\mathbb1}\otimes p)$ and $p\lambda_{a'}$. These are equal by naturality of the left unit constraint. The right unit condition uses the right unit constraint.
## 9.5 Basic Computations with Closed Structures

**Proposition 9.11 (Internal Hom from the unit).** In a right closed monoidal category, for any object $Z$ there is a natural isomorphism

$$
[\mathbb1,Z]\cong Z.
$$

**Proof.** For any $Y$, the closed structure and the right unit constraint give natural bijections

$$
\mathcal C(Y,[\mathbb1,Z])
\cong
\mathcal C(Y\otimes\mathbb1,Z)
\cong
\mathcal C(Y,Z).
$$

Thus $[\mathbb1,Z]$ and $Z$ represent the same Hom functor, and uniqueness of representations gives a natural isomorphism. $\square$

**Proposition 9.12 (The exponential law).** In a right closed monoidal category there is a natural isomorphism

$$
[X\otimes Y,Z]\cong [X,[Y,Z]].
$$

**Proof.** For any $T$, repeated use of the closed structure together with the associativity constraint gives

$$
\begin{aligned}
\mathcal C(T,[X\otimes Y,Z])
&\cong \mathcal C(T\otimes(X\otimes Y),Z)\\
&\cong \mathcal C((T\otimes X)\otimes Y,Z)\\
&\cong \mathcal C(T\otimes X,[Y,Z])\\
&\cong \mathcal C(T,[X,[Y,Z]]).
\end{aligned}
$$

The associativity constraint and tensor–Hom adjunction give these bijections, natural in $T,X,Y,Z$ with $X,Y$ contravariant. The Yoneda lemma gives the desired natural isomorphism. $\square$

**Example 9.13 (Closed structure in a poset).** Regard a poset $P$ with finite meets as a category. The empty meet is its greatest element. A Cartesian closed structure requires that for each $x,z\in P$ there be an element $z^x$ such that for all $y\in P$

$$
y\wedge x\le z
\quad\Longleftrightarrow\quad
y\le z^x.
$$

Here $z^x$ is the greatest element satisfying $y\wedge x\le z$, called the Heyting implication.

**Example 9.14 (A nonclosed monoidal structure).** The category $(\mathbf{Set},\sqcup,\varnothing)$ is symmetric monoidal and fails to be closed. If for some nonempty set $X$ the functor $-\sqcup X$ had a right adjoint, it would preserve initial objects as a left adjoint. However,

$$
\varnothing\sqcup X\cong X\ne\varnothing,
$$

a contradiction. Thus a monoidal structure need not have a closed structure.

**Proposition 9.15 (Computing the Day convolution unit).** Let $\mathcal C$ be a small monoidal category. The presheaf $y(\mathbb1)=\mathcal C(-,\mathbb1)$ is a unit for Day convolution, so there are natural isomorphisms for each presheaf $P$

$$
y(\mathbb1)\star P\cong P,\qquad
P\star y(\mathbb1)\cong P.
$$

**Proof.** For the left unit computation, use Theorem 11.13 to express the double coend as two successive coends and integrate over $a$ first. With $b$ fixed, products of sets preserve colimits in each variable, so $P(b)$ can be taken outside the inner coend. Covariant co-Yoneda identifies the inner coend with $\mathcal C(c,\mathbb1\otimes b)$, and the left unit constraint then gives

$$
(y(\mathbb1)\star P)(c)
\cong
\int^b P(b)\times\mathcal C(c,\mathbb1\otimes b)
\cong
\int^b P(b)\times\mathcal C(c,b)
\cong P(c).
$$

The last step is contravariant co-Yoneda. All isomorphisms are natural in $c,P$. For the right unit, first integrate over $b$, then repeat the calculation with the right unit constraint. $\square$

## 9.6 Convolution and Internal Hom for Parity-Graded Sets

**Example 9.16.** For the discrete category of parity degrees $\mathcal G$ from Chapter 8, a presheaf is a pair of sets $P=(P_0,P_1)$, and a morphism is a pair of degree-preserving functions. By Example 11.14,

$$
(P\star Q)_d=\coprod_{i+j=d}P_i\times Q_j.
$$

For example, take $P_0=\{a,b\}$ and $P_1=\{c\}$, and $M_0=\{e\}$ and $M_1=\{t\}$. Dropping disjoint union labels where the names of the elements recover them, the two components are

$$
(P\star M)_0\cong\{(a,e),(b,e),(c,t)\},\qquad
(P\star M)_1\cong\{(a,t),(b,t),(c,e)\}.
$$

The convolution unit $I=y(0)$ is a singleton in even degree and empty in odd degree. Swapping the entries of a pair gives the symmetry, since $i+j=j+i$. The associator reparenthesizes triples. In fixed degrees, both paths of each pentagon, triangle, and hexagon give the same order of elements with the same disjoint union labels, so the structure is symmetric monoidal.

**Proposition 9.17.** This parity-graded monoidal category is closed with internal Hom given by the following formula.

$$
[Q,R]_d=\prod_{j\in G}\mathbf{Set}(Q_j,R_{d+j}).
$$

**Proof.** A morphism $P\star Q\to R$ is equivalent, component by component, to a family of functions $P_i\times Q_j\to R_{i+j}$. Curry by Example 9.2 for each $i,j$, then group by $i$ over the different $j$. The result is a family of functions $P_i\to\prod_j\mathbf{Set}(Q_j,R_{i+j})$, that is, $P\to[Q,R]$. The constructions are inverse and natural in $P,Q,R$. Evaluation takes $\bigl((f_j)_j,q\bigr)$ to $f_j(q)$, where $q\in Q_j$. $\square$

Ordinary morphisms between graded sets correspond to $[Q,R]_0$, while $[Q,R]_1$ records families of functions that switch the two degrees. Chapter 10 will impose compatibility with composition on this internal Hom to obtain an object of enriched natural transformations.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-9)

<div data-mb-exercise="ct-9-1">

**Exercise 9.1.** Give the evaluation map in $\mathbf{Set}$, denoted by $Z^X\times X\to Z$, and verify the currying formula.

</div>

<div data-mb-exercise="ct-9-2">

**Exercise 9.2.** Show that if $\mathcal C$ is closed monoidal, then $-\otimes X$ preserves initial objects.

</div>

<div data-mb-exercise="ct-9-3">

**Exercise 9.3.** For finite-dimensional vector spaces, compare internal Hom with the tensor using the dual, $X^*\otimes Z$.

</div>

<div data-mb-exercise="ct-9-4">

**Exercise 9.4.** Use the Yoneda lemma to verify that the value of $y(a)\star y(b)$ is isomorphic to $\mathcal C(-,a\otimes b)$.

</div>

<div data-mb-exercise="ct-9-5">

**Exercise 9.5.** In the category of Example 9.16 take $\Pi=y(1)$. Use the degreewise coend formula to compute both components of $\Pi\star P$ and compute $\Pi\star\Pi$. Decide whether $\Pi$ is the convolution unit.

</div>

<div data-mb-exercise="ct-9-6">

**Exercise 9.6.** Show that the isomorphism in Proposition 9.11 is natural in $Z$.

</div>

<div data-mb-exercise="ct-9-7">

**Exercise 9.7.** In a Cartesian closed category, write Proposition 9.12 as the usual exponential law $(Z^Y)^X\cong Z^{X\times Y}$.

</div>

<div data-mb-exercise="ct-9-8">

**Exercise 9.8.** Prove that if $X\ne\varnothing$, then $-\sqcup X:\mathbf{Set}\to\mathbf{Set}$ has no right adjoint.

</div>

<div data-mb-exercise="ct-9-9">

**Exercise 9.9.** Compute $P\star y(\mathbb1)$ step by step using co-Yoneda.

</div>

<div data-mb-exercise="ct-9-10">

**Exercise 9.10.** Let $P$ be a poset with finite meets. Show that $P$ is Cartesian closed as a category if and only if for each $x$ the map $(-)\wedge x$ has a right adjoint in the order-theoretic sense.

</div>
