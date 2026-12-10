# Chapter 5 — Representable Functors, Density, and Generators

In the [single-arrow example from Chapter 2](02_universal_properties_and_yoneda.md), the two maps $y1\to P$ agree after restriction along $y0\to y1$. Take the pushout of the two copies of $y1$ over this copy of $y0$, then adjoin the copy contributed by $b$, namely $y0$, to recover the original $P$. In general, how does a presheaf determine which representables to use and which identifications to impose in the colimit? The category of elements records those data. The density theorem uses them to express the colimit.

For the category of elements and the density theorem, $\mathcal C$ is a $\mathcal U$-small category and presheaves take values in $\mathbf{Set}_{\mathcal U}$. The general definitions of generators and projectives also apply in larger categories such as $\mathbf{Set}_{\mathcal U}$ and $\mathbf{Grp}$.

## 5.1 The Category of Elements

**Definition 5.1.** Let $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$ be a presheaf. Its *category of elements* $\int_{\mathcal C}P$ is defined as follows.

- An object is a pair $(C,x)$ with $C\in\mathcal C$ and $x\in P(C)$.
- A morphism from $(C,x)$ to $(D,y)$ is a morphism $f:C\to D$ satisfying
  $$
  P(f)(y)=x.
  $$

Composition comes from composition in $\mathcal C$.

Its set of objects is the $\mathcal U$-small disjoint union $\coprod_{C\in\operatorname{Ob}(\mathcal C)}P(C)$. Its set of morphisms is a subset of the set of triples consisting of an element of $\operatorname{Mor}(\mathcal C)$ and element data at both ends. Thus $\int_{\mathcal C}P$ is a $\mathcal U$-small category.

**Proposition 5.2.** $\int_{\mathcal C}P$ is a category.

**Proof.** If $f:(C,x)\to(D,y)$ and $g:(D,y)\to(E,z)$, then $P(f)(y)=x$ and $P(g)(z)=y$. By contravariant functoriality,

$$
P(g\circ f)(z)=P(f)(P(g)(z))=P(f)(y)=x.
$$

so $g\circ f$ is a morphism in $(C,x)\to(E,z)$. The identity axiom follows from $P(\operatorname{id}_C)=\operatorname{id}_{P(C)}$. $\square$

For the presheaf $P$ of Example 2.16, the category of elements has four objects $(0,a),(0,b),(1,u),(1,v)$. There are exactly two nonidentity arrows, from $(0,a)$ to $(1,u)$ and $(1,v)$ respectively, since $P(s)(u)=P(s)(v)=a$. The object $(0,b)$ is isolated. The two equal restrictions from Chapter 2 now appear as two arrows with common source $(0,a)$.

## 5.2 Presheaves as Colimits of Representables

**Theorem 5.3 (Density theorem for presheaves).** For every presheaf $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$ there is a natural isomorphism in the presheaf category

$$
P\cong\operatorname{colim}_{(C,x)\in\int_{\mathcal C}P} yC
$$

where $yC=\mathcal C(-,C)$.

**Proof.** By the Yoneda lemma, the element $x\in P(C)$ corresponds to the natural transformation

$$
yC\to P.
$$

These natural transformations form a cocone from $(C,x)\mapsto yC$ to $P$. Indeed, in the category of elements, $f:(C,x)\to(D,y)$ satisfies $P(f)(y)=x$, and under the Yoneda correspondence this is precisely compatibility after precomposition along $y(f)$. The cocone induces a morphism

$$
\operatorname{colim}_{(C,x)}yC\to P.
$$

Compute this at each object $A\in\mathcal C$. Since colimits of presheaves are pointwise, the left-hand side at $A$ is the set

$$
\operatorname{colim}_{(C,x)}\mathcal C(A,C).
$$

Call this map $\Theta_A$.

First prove surjectivity. Given $a\in P(A)$, the triple $(A,a,\operatorname{id}_A)$ defines an element on the left, and

$$
\Theta_A(A,a,\operatorname{id}_A)=P(\operatorname{id}_A)(a)=a.
$$

For injectivity, suppose

$$
\Theta_A(C,x,f)=\Theta_A(D,y,g),
$$

that is,

$$
P(f)(x)=P(g)(y)=a\in P(A).
$$

In the category of elements, $(A,a)$ is an object, and $f:A\to C$ gives a morphism

$$
(A,a)\to(C,x)
$$

since $P(f)(x)=a$. Likewise $g:A\to D$ gives a morphism $(A,a)\to(D,y)$. In the colimit set

$$
\operatorname{colim}_{(E,z)}\mathcal C(A,E)
$$

the morphism $(A,a)\to(C,x)$ identifies $\operatorname{id}_A\in\mathcal C(A,A)$ with $f\in\mathcal C(A,C)$, and the morphism $(A,a)\to(D,y)$ identifies $\operatorname{id}_A$ with $g$. Thus $(C,x,f)$ and $(D,y,g)$ represent the same equivalence class, so $\Theta_A$ is injective.

For a morphism $u:A'\to A$, restriction on the left takes $(C,x,f)$ to $(C,x,f u)$. The restriction on the right is $P(u)$. Thus

$$
P(u)\Theta_A(C,x,f)=P(u)P(f)(x)=P(fu)(x)=\Theta_{A'}(C,x,fu),
$$

so $\Theta$ is natural. A transformation $\sigma:P\Rightarrow Q$ induces a functor on categories of elements $(C,x)\mapsto(C,\sigma_C(x))$ that preserves the underlying arrows. By $\sigma_A P(f)=Q(f)\sigma_C$, the map $\Theta$ commutes with the induced map on colimits. Thus the resulting isomorphism of presheaves is natural in $P$. $\square$

**Remark 5.4.** This theorem says that the Yoneda embedding $y:\mathcal C\to\widehat{\mathcal C}$ is dense, meaning each object of the presheaf category is a canonical colimit of representables.

Now apply Theorem 5.3 to the category of elements from Example 2.16. Both nonidentity morphisms in the colimit diagram are $y(s):y0\to y1$, with targets labeled by $u,v$, one copy of $y1$ for each. The diagram also contains an isolated term labeled by $b$, namely $y0$. A cocone on this diagram consists of a cocone on the span defining the pushout together with an arrow from the isolated term. Thus

$$
P\cong (y1\sqcup_{y0}y1)\sqcup y0.
$$

By Proposition 3.12, the colimits on the right are pointwise. At $0$, the singletons in the two copies of $y1(0)$ are identified along $y0(0)$ to give $a$, and the isolated term contributes the singleton $b$. At $1$, we have $y0(1)=\varnothing$, and the two copies of $y1(1)$ contribute one point each, giving $u,v$. Both restrict to the point just identified as $a$. This recovers both values of $P$ and its restriction map.

## 5.3 Generators and Detection of Morphisms

**Definition 5.5.** Let $\mathcal C$ be locally small. A family of objects $\mathcal G\subseteq\operatorname{Ob}(\mathcal C)$ is a *generating family* if for any distinct morphisms $f,g:X\rightrightarrows Y$ there exist $G\in\mathcal G$ and a morphism $u:G\to X$ such that

$$
f u\neq g u.
$$

An object $G$ that forms a generating family by itself is called a *generator*.

**Proposition 5.6.** In the presheaf category $\widehat{\mathcal C}$, the representables $\{yC\}_{C\in\mathcal C}$ form a generating family.

**Proof.** Suppose $\alpha,\beta:P\rightrightarrows Q$ are distinct natural transformations. Then there exist $C\in\mathcal C$ and $x\in P(C)$ such that

$$
\alpha_C(x)\neq\beta_C(x).
$$

By the Yoneda lemma, $x$ corresponds to a natural transformation $\bar x:yC\to P$. Thus

$$
(\alpha\bar x)_C(\operatorname{id}_C)=\alpha_C(x)\neq\beta_C(x)=(\beta\bar x)_C(\operatorname{id}_C),
$$

so $\alpha\bar x\neq\beta\bar x$. $\square$

## 5.4 Projective Objects

**Definition 5.7.** Suppose an object $P$ satisfies the following lifting property. For every epimorphism $e:X\to Y$ and every morphism $f:P\to Y$ there is a lift $\tilde f:P\to X$ with $e\tilde f=f$. Then $P$ is called *projective*.

If a class of morphisms $\mathcal E$ is fixed and the property is required only for $e\in\mathcal E$, then $P$ is projective relative to $\mathcal E$.

**Proposition 5.8.** In the presheaf category $\widehat{\mathcal C}$, epimorphisms are precisely the pointwise surjections, and each representable presheaf $yC$ is projective.

**Proof.** Pointwise surjections can be canceled on the right at each object and are therefore epimorphisms. Conversely, let $\alpha:P\to Q$ be an epimorphism. In the pushout $Q\sqcup_PQ$, the two structure maps out of $Q$ agree after precomposition with $\alpha$, so they agree. Pushouts of presheaves are computed pointwise. If some $q\in Q(C)$ were outside the image of $\alpha_C$, the images of $q$ in the two copies of $Q(C)$ in the set pushout would be distinct. Indeed, the quotient relation for the pushout identifies only corresponding elements in the image of $\alpha_C$. This is a contradiction. Hence $\alpha$ is pointwise surjective.

Now let $f:yC\to Q$ be a morphism, with corresponding Yoneda element $q\in Q(C)$. Since $\alpha_C$ is surjective, choose $p\in P(C)$ with $\alpha_C(p)=q$. Under Yoneda, $p$ corresponds to the morphism $\tilde f:yC\to P$ satisfying $\alpha\tilde f=f$, since both sides correspond to $q$. $\square$

## 5.5 Boundaries of Generation and Density

**Proposition 5.9.** A small family of objects $\mathcal G$ generates $\mathcal C$ if and only if the functor

$$
(\mathcal C(G,-))_{G\in\mathcal G}:\mathcal C\to\prod_{G\in\mathcal G}\mathbf{Set}
$$

is faithful.

**Proof.** The target is a product of categories of sets. Its morphisms are families of functions. The displayed functor sends a morphism $f:X\to Y$ to the family

$$
(fu:G\to Y)_{G\in\mathcal G,\ u:G\to X}.
$$

It is faithful if and only if for any parallel morphisms $f,g:X\rightrightarrows Y$, the condition that for all $G$ and all $u:G\to X$ we have $fu=gu$ implies $f=g$. This is exactly the contrapositive formulation of the definition of a generating family. $\square$

**Example 5.10.** In $\mathbf{Set}$, a singleton $1$ is a generator. If the functions $f,g:X\rightrightarrows Y$ are distinct, there is some $x\in X$ with $f(x)\ne g(x)$, and this element corresponds to a morphism $1\to X$. In $\mathbf{Grp}$, the group of integers $\mathbb Z$ is a generator because choosing a group homomorphism $\mathbb Z\to G$ is equivalent to choosing an element of $G$.

**Example 5.11 (An object that fails to generate).** In $\mathbf{Grp}$ the trivial group $1$ fails to be a generator. For every group $G$, there is just one homomorphism from $1$ to $G$. Thus even if $f,g:G\rightrightarrows H$ are distinct group homomorphisms, precomposition with every morphism out of $1\to G$ leaves them indistinguishable.

**Example 5.12 (The essential image of a dense embedding).** In $\mathcal C=[1]$ both representable presheaves take singletons at $0$. In Example 2.16, $P(0)$ has two elements, so $P$ is isomorphic to no representable presheaf. The pushout above still gives a density decomposition of $P$. Thus a dense embedding can miss entire isomorphism classes.

The index category in Theorem 5.3 can be read directly from the presheaf category. Its objects are representables equipped with arrows to $P$, and its morphisms are maps between representables compatible with the arrows to $P$. Chapter 6 will express these triangles as a comma category and use the same colimit to compute extension along the Yoneda embedding.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-5)

<div data-mb-exercise="ct-5-1">

**Exercise 5.1.** For a given presheaf $P$, give the projection functor from $\int_{\mathcal C}P\to\mathcal C$.

</div>

<div data-mb-exercise="ct-5-2">

**Exercise 5.2.** Compute the category of elements of the representable presheaf $yA$ and explain its relationship to the slice category $\mathcal C/A$.

</div>

<div data-mb-exercise="ct-5-3">

**Exercise 5.3.** Change the restriction in Example 2.16 to $u\mapsto a,\ v\mapsto b$, and call the resulting presheaf $Q$. List all nonidentity morphisms of $\int_{[1]}Q$ and use Theorem 5.3 to compute a decomposition of $Q$ into representables, including the restriction map.

</div>

<div data-mb-exercise="ct-5-4">

**Exercise 5.4.** Prove that a singleton is a generator in $\mathbf{Set}$.

</div>

<div data-mb-exercise="ct-5-5">

**Exercise 5.5.** Explain why in $\mathbf{Grp}$ the group of integers $\mathbb Z$ is a generator.

</div>

<div data-mb-exercise="ct-5-6">

**Exercise 5.6.** Show that in the case of a single generator $G$, Proposition 5.9 says exactly that $\mathcal C(G,-)$ is faithful.

</div>

<div data-mb-exercise="ct-5-7">

**Exercise 5.7.** Prove that in $\mathbf{Ab}$ the object $\mathbb Z$ is a projective generator.

</div>

<div data-mb-exercise="ct-5-8">

**Exercise 5.8.** For $\mathcal C=*$, express the density theorem concretely as the fact that every set is a coproduct of singletons.

</div>
