# Chapter 16 — Model Categories and Homotopy Categories

To regard a class of morphisms in a category as equivalences, first formally adjoin their inverses to obtain an ordinary localization. A Quillen model structure provides two replacements for computing morphisms after localization. Replace the source and target, then take homotopy classes of maps between the replacements. We describe the two replacements and use an example with one arrow to distinguish the definition of localization from its computation.

## 16.1 The Definition of a Model Category

**Definition 16.1.** A model category is a complete and cocomplete category $\mathcal M$ together with three classes of morphisms.

- Weak equivalences $W$.
- Fibrations $Fib$.
- Cofibrations $Cof$.

All three classes contain the isomorphisms and are closed under retracts in the arrow category. For composable $f,g$, if any two of $f,g,gf$ are weak equivalences then so is the third. Definition 16.2 gives the lifting axiom. There are two required factorizations functorial in the arrows.

1. A cofibration followed by a fibration that is also a weak equivalence.
2. A cofibration that is also a weak equivalence followed by a fibration.

A fibration or cofibration that is also a weak equivalence is called trivial.

**Definition 16.2.** The lifting axiom requires that if $i$ is a cofibration and $p$ is a fibration and at least one of them is a weak equivalence, then any commutative square

$$
\begin{matrix}
A&\to&X\\
\downarrow i&&\downarrow p\\
B&\to&Y
\end{matrix}
$$

has a diagonal filler $B\to X$.

If $\varnothing\to X$ is a cofibration, call $X$ cofibrant. If $Y\to *$ is a fibration, call $Y$ fibrant. Factoring $\varnothing\to X$ in the first way gives a cofibrant replacement $QX\xrightarrow{\sim}X$. Factoring $Y\to *$ in the second way gives a fibrant replacement $Y\xrightarrow{\sim}RY$.

The two factorizations and the lifting axiom give the weak factorization systems $(Cof,Fib\cap W)$ and $(Cof\cap W,Fib)$ of Chapter 54. For example, suppose $u$ has the left lifting property with respect to all trivial fibrations. Factor it as $u=pi$ with $i$ a cofibration and $p$ a trivial fibration. Take the lift of the square with left edge $u$, right edge $p$, top edge $i$, and identity bottom edge. This exhibits $u$ as a retract of $i$ in the arrow category. Thus $u$ is also a cofibration. The same retract argument or its dual proves the other characterizations.

**Example 16.3.** Topological spaces, simplicial sets, and chain complexes admit model structures for suitable choices of weak equivalences, fibrations, and cofibrations. In the Kan–Quillen model structure on simplicial sets, weak equivalences are the weak homotopy equivalences and fibrations are the Kan fibrations.

## 16.2 Formal Inversion and the Homotopy Category

**Definition 16.4.** The homotopy category $\operatorname{Ho}(\mathcal M)$ of a model category $\mathcal M$ is the localization obtained by formally inverting the weak equivalences,

$$
\mathcal M[W^{-1}].
$$

This means giving a functor $\ell:\mathcal M\to\mathcal M[W^{-1}]$. For every ordinary category $\mathcal D$, precomposition by $\ell$ identifies functors $\mathcal M[W^{-1}]\to\mathcal D$ with functors $\mathcal M\to\mathcal D$ sending $W$ to isomorphisms. It also identifies the natural transformations between them. The definition requires a category and the class of morphisms to invert, so it also applies to the ordinary category in the following example.

**Inverting one arrow.** Take $[1]=\{0\xrightarrow{w}1\}$ and require $w$ to be invertible. Adjoin the inverse arrow $w^{-1}:1\to0$ and impose $w^{-1}w=\operatorname{id}_0$ and $ww^{-1}=\operatorname{id}_1$. The two relations reduce every string of morphisms. The resulting groupoid $J$ has two objects and exactly one morphism between any ordered pair of objects. Given $[1]\to\mathcal D$ with invertible image of $w$, the only possible image of $w^{-1}$ is the inverse of that image. The extension is therefore unique. Naturality at $w$ implies naturality at $w^{-1}$ by composing the two sides of the commutativity equality with the appropriate inverse arrows. This verifies the universal property of localization. In particular, $J$ is equivalent to the terminal category.

**External Theorem 16.5.** Let $\mathcal M$ be a model category. If $QA$ is a cofibrant replacement of $A$ and $RB$ is a fibrant replacement of $B$, then

$$
\operatorname{Ho}(\mathcal M)(A,B)\cong[QA,RB],
$$

The right side is the quotient of the morphisms by the model category's homotopy relation. Factor the fold map $QA\amalg QA\to QA$ as the cofibration $QA\amalg QA\to\operatorname{Cyl}(QA)$ followed by a trivial fibration. Two morphisms $QA\to RB$ are left homotopic if they are the restrictions of a map $\operatorname{Cyl}(QA)\to RB$. For a cofibrant source and a fibrant target, left homotopy agrees with the dually defined right homotopy and gives the quotient above. In a simplicial model category, this set is $\pi_0\operatorname{Map}_{\mathcal M}(QA,RB)$, as in Chapter 29.

## 16.3 Quillen Adjunctions

**Definition 16.6.** An adjunction between two model categories

$$
F:\mathcal M\rightleftarrows\mathcal N:G
$$

is a Quillen adjunction if $F$ preserves cofibrations and trivial cofibrations, or equivalently if $G$ preserves fibrations and trivial fibrations.

**Proposition 16.13.** The left adjoint of a Quillen adjunction preserves cofibrant objects and the right adjoint preserves fibrant objects.

**Proof.** Let $F:\mathcal M\rightleftarrows\mathcal N:G$ be a Quillen adjunction. If $X$ is cofibrant, the morphism $\varnothing\to X$ from the initial object to $X$ is a cofibration. A left adjoint preserves the initial object and in this case also preserves cofibrations, so

$$
\varnothing\cong F\varnothing\to FX
$$

is a cofibration. Thus $FX$ is cofibrant. The right adjoint preserves the terminal object and fibrations, proving the dual assertion for fibrant objects. $\square$

**Definition 16.7.** A Quillen adjunction is a Quillen equivalence if its derived adjunction of External Theorem 16.8 is an adjoint equivalence of ordinary categories.

**External Theorem 16.8.** A Quillen adjunction induces a total left derived functor and a total right derived functor

$$
\mathbb L F:\operatorname{Ho}(\mathcal M)\rightleftarrows
\operatorname{Ho}(\mathcal N):\mathbb R G.
$$

To construct the left derived functor, take cofibrant replacement and then apply $F$. For the right derived functor, take fibrant replacement and then apply $G$. The full proof uses model category replacements, Ken Brown's lemma, and the localization property of the homotopy category. See Quillen, Hovey, and Hirschhorn.

To test for a Quillen equivalence, take any cofibrant $A\in\mathcal M$ and any fibrant $B\in\mathcal N$. The condition is that each $FA\to B$ is a weak equivalence if and only if its adjunct $A\to GB$ is a weak equivalence. If the derived adjunction is an equivalence, this follows because the weak equivalences are exactly the morphisms that become isomorphisms in the homotopy category. Conversely, apply the condition to a fibrant replacement of $FA$ to see that the derived unit is an isomorphism. Applying it to a cofibrant replacement of $GB$ gives that the derived counit is an isomorphism. [Hovey, *Model Categories*, §1.2–1.3](https://www.ams.org/books/surv/063/)

## 16.4 From Model Categories to $\infty$-Categories

**Definition 16.10.** A relative category consists of a category $\mathcal C$ and a subcategory $W\subseteq\mathcal C$ containing every object and identity morphism. Call the morphisms of $W$ weak equivalences. A model category supplies the relative category $(\mathcal M,W)$. The fibrations, cofibrations, and factorization data belong to the model structure, beyond the relative category.

**External Theorem 16.9.** The homotopy coherent nerve of a suitable fibrant replacement of the simplicial localization of a relative category $(\mathcal M,W)$, such as its hammock model, gives the $\infty$-category that inverts $W$. If $F\dashv G$ is a Quillen adjunction of model categories, restriction of $F$ to cofibrant objects and of $G$ to fibrant objects induces a higher derived adjunction between the localizations. Taking homotopy categories gives the ordinary derived adjunction of Theorem 16.8. Chapter 29 states the universal property of the localization and uses this comparison in Corollary 29.13. [Hinich, Dwyer–Kan localization revisited, §1](https://arxiv.org/abs/1311.4128) [Mazel-Gee, Quillen adjunctions induce adjunctions of quasicategories, Theorem 2.1](https://arxiv.org/abs/1501.03146)

## 16.5 The Discrete Model Structure and the Scope of the Homotopy Category

**Proposition 16.11 (The discrete model structure).** If $\mathcal C$ is complete and cocomplete, then it admits a model structure with all isomorphisms as weak equivalences and all morphisms as fibrations and cofibrations.

**Proof.** Isomorphisms are closed under composition, inversion, and retracts, and consequently satisfy two-out-of-three and retract closure. In the lifting axiom, triviality of either $i$ or $p$ makes that morphism an isomorphism. A commutative square with an isomorphism on one of these sides has a unique diagonal filler, constructed using the isomorphism. For the factorization into a trivial cofibration followed by a fibration, take

$$
X\xrightarrow{\operatorname{id}_X}X\xrightarrow{f}Y
$$

For the factorization into a cofibration followed by a trivial fibration, take

$$
X\xrightarrow{f}Y\xrightarrow{\operatorname{id}_Y}Y.
$$

The identity morphisms are isomorphisms and all morphisms are fibrations and cofibrations. This verifies the Quillen axioms. $\square$

**Example 16.12.** In the model structure of Proposition 16.11, every object is both cofibrant and fibrant, and the homotopy category is $\mathcal C$ itself. The model category axioms thus allow a case in which taking homotopy classes identifies only equal morphisms.

**Example 16.14 (What the homotopy category retains).** In the simplicial-set model of spaces, the derived mapping space from a point to $S^2$ has the homotopy type of $S^2$. The mapping space from a point to a point is contractible. Both spaces have a singleton set of connected components and therefore give the same type of Hom set in the homotopy category. The second homotopy group distinguishes the mapping spaces. Chapter 18 gives an example of equivalent homotopy categories with inequivalent higher categories.

Hom sets in the homotopy category consist of homotopy classes of morphisms. Keeping track of the homotopies and their relations requires objects that retain more information. Chapter 17 provides those objects using simplicial sets, and Chapter 29 returns to the universal property of inverting weak equivalences. [Chapter 17](17_simplicial_sets_and_quasicategories.md) [Chapter 29](29_relative_categories_simplicial_localization_and_model_comparisons.md)

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-16)

<div data-mb-exercise="ct-16-1">

**Exercise 16.1.** State the two-out-of-three axiom.

</div>

<div data-mb-exercise="ct-16-2">

**Exercise 16.2.** Define trivial fibrations and trivial cofibrations.

</div>

<div data-mb-exercise="ct-16-3">

**Exercise 16.3.** In the category of chain complexes, explain why quasi-isomorphisms are candidates for weak equivalences.

</div>

<div data-mb-exercise="ct-16-4">

**Exercise 16.4.** Explain how the homotopy category can lose higher homotopy information.

</div>

<div data-mb-exercise="ct-16-5">

**Exercise 16.5.** Look up the horn lifting definition of a Kan fibration and compare it with the inner horn condition for a quasi-category in Chapter 17.

</div>

<div data-mb-exercise="ct-16-6">

**Exercise 16.6.** Prove that if the weak equivalences in a relative category are exactly the isomorphisms, the localization is equivalent to the original category.

</div>

<div data-mb-exercise="ct-16-7">

**Exercise 16.7.** Verify the lifting axiom in the discrete model structure.

</div>

<div data-mb-exercise="ct-16-8">

**Exercise 16.8.** Prove that the left adjoint of a Quillen adjunction preserves cofibrant objects.

</div>

<div data-mb-exercise="ct-16-9">

**Exercise 16.9.** Explain why the data of a relative category do not suffice to define cofibrant replacement.

</div>

<div data-mb-exercise="ct-16-10">

**Exercise 16.10.** Explain why an equivalence of homotopy categories is weaker than a Quillen equivalence.

</div>
