# Chapter 54 — Orthogonality, Factorization Systems, and Weak Factorization Systems

When a function is factored as a surjection onto its image followed by the inclusion of the image, the image is determined up to a unique isomorphism. Factoring the same function as an injection into a disjoint union followed by a surjection can give several choices of lift. The two factorizations illustrate an orthogonal factorization system and a weak factorization system, respectively. The latter also occurs in the model category axioms of Chapter 16. Put two elements into a fiber of the surjection on the right and check whether an element outside the image of the injection on the left can be sent to either of them.

## 54.1 Orthogonality

**Definition 54.1.** Let $\mathcal C$ be a category with morphisms $f:A\to B$ and $g:X\to Y$. Say that $f$ is left orthogonal to $g$, written $f\perp g$, if for every commutative square

$$
\begin{array}{ccc}
A&\to&X\\
\downarrow f&&\downarrow g\\
B&\to&Y
\end{array}
$$

there is a unique diagonal filler $B\to X$ making both triangles commute.

**Definition 54.2.** For a class of morphisms $\mathcal S$, define

$$
{}^\perp\mathcal S=\{f\mid f\perp s,\ \forall s\in\mathcal S\},
\qquad
\mathcal S^\perp=\{g\mid s\perp g,\ \forall s\in\mathcal S\}.
$$

**Proposition 54.3.** If $\mathcal S\subseteq\mathcal T$, then

$$
{}^\perp\mathcal T\subseteq{}^\perp\mathcal S,\qquad
\mathcal T^\perp\subseteq\mathcal S^\perp.
$$

**Proof.** If $f\in{}^\perp\mathcal T$, then $f$ is left orthogonal to every morphism in $\mathcal T$. Since $\mathcal S\subseteq\mathcal T$, it is left orthogonal to every morphism in $\mathcal S$, so $f\in{}^\perp\mathcal S$. Right orthogonality is handled the same way. $\square$

## 54.2 Orthogonal Factorization Systems

**Definition 54.4.** An orthogonal factorization system on a category $\mathcal C$ consists of two classes of morphisms $(\mathcal E,\mathcal M)$ with the following properties.

1. Every morphism $f$ factors as
   $$
   f=m e,\qquad e\in\mathcal E,\ m\in\mathcal M.
   $$
2. $\mathcal E={}^\perp\mathcal M$ and $\mathcal M=\mathcal E^\perp$.

**Proposition 54.5.** An orthogonal factorization is unique up to unique isomorphism.

**Proof.** Let $f=me=m'e'$ be two factorizations with $e,e'\in\mathcal E$ and $m,m'\in\mathcal M$. Consider the commutative square

$$
\begin{array}{ccc}
\operatorname{dom}f&\xrightarrow{e'}&\operatorname{dom}m'\\
\downarrow e&&\downarrow m'\\
\operatorname{dom}m&\xrightarrow{m}&\operatorname{cod}f .
\end{array}
$$

By $e\perp m'$, there is a unique $u:\operatorname{dom}m\to\operatorname{dom}m'$ with $ue=e'$ and $m'u=m$. Symmetrically, $e'\perp m$ gives $v:\operatorname{dom}m'\to\operatorname{dom}m$. The composite $vu$ and the identity $\operatorname{id}$ fill the same orthogonality square, so uniqueness gives $vu=\operatorname{id}$. Similarly, $uv=\operatorname{id}$. $\square$

## 54.3 The Epi–Mono Factorization in Sets

**Proposition 54.6.** In $\mathbf{Set}$, surjections and injections form an orthogonal factorization system.

**Proof.** Every function $f:X\to Y$ factors as

$$
X\twoheadrightarrow \operatorname{im}(f)\hookrightarrow Y.
$$

Let $e:A\twoheadrightarrow B$ be surjective and $m:X\hookrightarrow Y$ injective. Given a commutative square, define a filler $h:B\to X$ as follows. For $b\in B$, set $h(b)$ equal to the value of the top map $A\to X$ on the fiber $e^{-1}(b)$. The fiber is nonempty and its elements have the same image in $Y$. Injectivity therefore gives a common image in $X$. Commutativity of the square gives commutativity of the lower triangle, and surjectivity makes $h$ unique.

It remains to show that each orthogonal class contains only the stated morphisms. If $f=me$ is left orthogonal to every injection, take the square with $f$ on the left, the image inclusion $m$ on the right, $e$ on top, and the identity on the bottom. A lift gives a right inverse of $m$, so $m$ is an isomorphism and $f$ is surjective. If $f=me$ is right orthogonal to every surjection, take the square with the surjection $e$ onto its image on the left, $f$ on the right, the identity on top, and $m$ on the bottom. A lift gives $e$ a left inverse, making $e$ an isomorphism and $f$ injective. $\square$

## 54.4 Reflective Localization and Orthogonal Objects

**Definition 54.7.** Given a class of morphisms $\mathcal S$, an object $X$ is $\mathcal S$-local if for each $s:A\to B$ the induced map

$$
\mathcal C(B,X)\to\mathcal C(A,X)
$$

is a bijection.

**Proposition 54.8.** Assuming $\mathcal C$ has a terminal object, $X$ is $\mathcal S$-local if and only if every $s\in\mathcal S$ is orthogonal to the terminal morphism $X\to1$.

**Proof.** Specifying the square

$$
\begin{array}{ccc}
A&\to&X\\
\downarrow s&&\downarrow\\
B&\to&1
\end{array}
$$

is equivalent to giving a map $A\to X$. A diagonal filler $B\to X$ extends that map along $s$. Existence and uniqueness of the filler is equivalent to $\mathcal C(B,X)\to\mathcal C(A,X)$ being a bijection. $\square$

In an $\infty$-category, the same condition asks that the comparison of mapping spaces

$$
\operatorname{Map}(B,X)\longrightarrow
\operatorname{Map}(A,X)\times_{\operatorname{Map}(A,Y)}
\operatorname{Map}(B,Y)
$$

be an equivalence. A point on the right gives a coherently commutative square, and its homotopy fiber is the space of fillers. Taking $Y$ terminal gives the criterion for local objects from Chapter 23. Mapping spaces in the nerve of an ordinary category are discrete, recovering Definition 54.1. [Lurie, HTT, Definition 5.2.8.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

## 54.5 Weak Factorization Systems

**Definition 54.9.** A weak factorization system consists of two classes of morphisms $(\mathcal L,\mathcal R)$ satisfying the following conditions.

1. Every morphism factors as $r l$ with $l\in\mathcal L$ and $r\in\mathcal R$.
2. $\mathcal L$ consists of all morphisms with the left lifting property against $\mathcal R$.
3. $\mathcal R$ consists of all morphisms with the right lifting property against $\mathcal L$.

The lifting properties require existence of a filler. For a family $\mathcal S$ of morphisms, write ${}^\square\mathcal S$ for the class of morphisms with the left lifting property against each member of the family and $\mathcal S^\square$ for the corresponding right lifting class.

**Proposition 54.10.** Every orthogonal factorization system gives a weak factorization system.

**Proof.** An orthogonal factorization system gives factorizations and fillers between the two classes. We must check that the corresponding existence-only lifting properties characterize the original classes. Suppose $f:X\to Y$ has the left lifting property against every morphism in $\mathcal M$, and take a factorization $f=me$ with $e:X\to Z$ and $m:Z\to Y$. In the square with $f$ on the left, $m$ on the right, $e$ on top, and $\operatorname{id}_Y$ on the bottom, a lift gives $s:Y\to Z$ satisfying $sf=e$ and $ms=\operatorname{id}_Y$.

In the square with $e$ on the left, $m$ on the right, $e$ on top, and $m$ on the bottom, both $\operatorname{id}_Z$ and $sm$ are fillers. Uniqueness by $e\perp m$ gives $sm=\operatorname{id}_Z$. Thus $m$ is an isomorphism. Postcomposition with an isomorphism preserves left orthogonality, hence $f\in\mathcal E$. The dual argument gives $\mathcal M$ as the entire right lifting class. $\square$

## 54.6 Closure Properties

**Proposition 54.11.** In a weak factorization system $(\mathcal L,\mathcal R)$, both $\mathcal L$ and $\mathcal R$ are closed under retracts.

**Proof.** Suppose $f$ is a retract of $g\in\mathcal L$. Given $r\in\mathcal R$ and a commutative square with $f$ on the left, use the retract data to extend it to a commutative square with $g$ on the left. Since $g$ has the left lifting property against $r$, the larger square admits a filler. Compose back along the retract to fill the original square. Thus $f\in{}^\square\mathcal R=\mathcal L$. The argument for $\mathcal R$ is dual. $\square$

**Proposition 54.12.** In an orthogonal factorization system $(\mathcal E,\mathcal M)$, both $\mathcal E$ and $\mathcal M$ contain all isomorphisms and are closed under composition.

**Proof.** Isomorphisms are orthogonal to all morphisms. For a commutative square, composing with the inverse isomorphism gives a unique filler. Thus all isomorphisms belong to ${}^\perp\mathcal M=\mathcal E$ and to $\mathcal E^\perp=\mathcal M$.

If $e_1,e_2\in\mathcal E$, take any $m\in\mathcal M$ and a square with left edge $e_2e_1$. Use $e_1\perp m$ to obtain the unique first-stage filler and $e_2\perp m$ to obtain the unique second-stage filler. Uniqueness follows at each stage. Thus $e_2e_1\perp m$ and hence $e_2e_1\in\mathcal E$. Closure of $\mathcal M$ under composition is dual. $\square$

## 54.7 The Weak Factorization into an Injection and a Surjection

Under the choice conventions of Appendix A, injections and surjections in that order also form a weak factorization system in $\mathbf{Set}$. A function $f:X\to Y$ factors as the left inclusion into $X\amalg Y$ followed by the surjection $[f,\operatorname{id}_Y]$ onto $Y$. In a square with an injection on the left and a surjection on the right, the filler is specified on the subset. On its complement choose a preimage under the surjection for each element. A function with the right lifting property against $\varnothing\to *$ must be surjective. A function that identifies two distinct elements fails the left lifting property in the square with top edge $X\to\{0,1\}$ separating those elements and right edge $\{0,1\}\to*$. Thus the left class consists exactly of the injections.

Taking $\varnothing\to *$ on the left and $\{0,1\}\to*$ on the right gives a single square with two fillers. This allows a direct comparison between the lifting property in a weak factorization and the orthogonality of the image factorization.

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-54)

<div data-mb-exercise="ct-54-1">

**Exercise 54.1.** Define $f\perp g$.

</div>

<div data-mb-exercise="ct-54-2">

**Exercise 54.2.** Show that $\mathcal S\subseteq\mathcal T$ gives reverse inclusions on orthogonal classes.

</div>

<div data-mb-exercise="ct-54-3">

**Exercise 54.3.** Define an orthogonal factorization system.

</div>

<div data-mb-exercise="ct-54-4">

**Exercise 54.4.** Prove that orthogonal factorizations are unique up to unique isomorphism.

</div>

<div data-mb-exercise="ct-54-5">

**Exercise 54.5.** Prove that surjections followed by injections form an orthogonal factorization system in $\mathbf{Set}$.

</div>

<div data-mb-exercise="ct-54-6">

**Exercise 54.6.** Define an $\mathcal S$-local object.

</div>

<div data-mb-exercise="ct-54-7">

**Exercise 54.7.** Show that local objects are characterized by orthogonality to the corresponding terminal morphisms.

</div>

<div data-mb-exercise="ct-54-8">

**Exercise 54.8.** Define a weak factorization system.

</div>

<div data-mb-exercise="ct-54-9">

**Exercise 54.9.** Explain why an orthogonal factorization system gives a weak factorization system.

</div>

<div data-mb-exercise="ct-54-10">

**Exercise 54.10.** Prove that both classes of a weak factorization system are closed under retracts.

</div>

<div data-mb-exercise="ct-54-11">

**Exercise 54.11.** Prove that both classes of an orthogonal factorization system contain the isomorphisms and are closed under composition.

</div>
