# Chapter 53 — $\infty$-Cosmoi and Model-Independent Higher Category Theory

Chapter 15 describes adjunctions using units, counits, and triangle identities, whereas Chapter 18 uses mapping spaces. The homotopy $2$-category of an $\infty$-cosmos organizes the first description, and comma objects give an enriched version of the second. By examining the pullbacks defining comma objects, we determine what model structure these descriptions use. We first fix the two endpoints of an ordinary comma object and compute its fiber as a Hom set, then identify the corresponding mapping space in a higher model.

## 53.1 Objects of an $\infty$-Cosmos

**Definition 53.1.** An $\infty$-cosmos is a simplicially enriched category $\mathcal K$ whose mapping objects are quasi-categories, together with a class of morphisms called isofibrations satisfying the following axioms.

1. In the simplicially enriched sense, there exist a terminal object, small products, pullbacks of isofibrations along arbitrary morphisms, limits of countable towers of isofibrations, and cotensors by small simplicial sets.
2. The isofibrations contain the isomorphisms and all morphisms to the terminal object. They are closed under composition, small products, pullbacks, inverse limits of countable towers, and Leibniz cotensor with simplicial monomorphisms. In particular, if $g:E\to B$ is an isofibration and $i:U\hookrightarrow V$ is a monomorphism, then the induced map $E^V\to E^U\times_{B^U}B^V$ is an isofibration.
3. If $g:E\to B$ is an isofibration, postcomposition for any $X\in\mathcal K$ gives an isofibration $\operatorname{map}_{\mathcal K}(X,E)\to\operatorname{map}_{\mathcal K}(X,B)$ of quasi-categories.

See the axiom list in the cited definition. [Riehl–Verity, *Elements of $\infty$-Category Theory*, Definition 1.2.1](https://emilyriehl.github.io/files/elements.pdf)

**External Theorem 53.2.** Quasi-categories, complete Segal spaces, and naturally marked quasi-categories each carry $\infty$-cosmos structures. In the cosmos of quasi-categories, $\operatorname{map}_{\mathcal K}(A,B)=\operatorname{Fun}(A,B)$, so this enriched mapping object can contain noninvertible natural transformations. Its maximal Kan subcomplex retains only the natural equivalences. Other models use the corresponding enriched mapping objects and specified isofibrations. [Riehl–Verity, *Elements of $\infty$-Category Theory*, §1.2 and Appendix E](https://emilyriehl.github.io/files/elements.pdf)

**Definition 53.3.** The objects of an $\infty$-cosmos are called $\infty$-categories, and the mapping objects are written

$$
\operatorname{map}_{\mathcal K}(A,B).
$$

## 53.2 Homotopy 2-category

**Definition 53.4.** The homotopy 2-category $\mathcal K_2$ of an $\infty$-cosmos $\mathcal K$ has the same objects and Hom categories

$$
\mathcal K_2(A,B)=h\operatorname{map}_{\mathcal K}(A,B).
$$

**Proposition 53.5.** If $\operatorname{map}_{\mathcal K}(A,B)$ is a quasi-category, then $h\operatorname{map}_{\mathcal K}(A,B)$ is an ordinary category.

**Proof.** Apply Theorem 18.2 to $\operatorname{map}_{\mathcal K}(A,B)$. Enriched composition is a map of simplicial sets, and $h$ preserves finite products because edge homotopies and composition are computed componentwise. These homotopy categories therefore form a strict $2$-category. $\square$

## 53.3 Equivalences and Isofibrations

**Definition 53.6.** A morphism $f:A\to B$ in an $\infty$-cosmos is an equivalence if for every $X$, postcomposition $\operatorname{map}_{\mathcal K}(X,A)\to\operatorname{map}_{\mathcal K}(X,B)$ is an equivalence of quasi-categories. Equivalently, $f$ is an equivalence in $\mathcal K_2$. [Riehl–Verity, Lemma 1.2.15](https://emilyriehl.github.io/files/elements.pdf)

**Convention 53.7.** An isofibration is a morphism in the specified class of Definition 53.1. In the quasi-category model these are inner fibrations satisfying equivalence lifting. In a general $\mathcal K$, the lifting property can be applied in each $\operatorname{map}_{\mathcal K}(X,-)$.

**Proposition 53.8.** A pullback of an isofibration is an isofibration.

**Proof.** This is an $\infty$-cosmos axiom. It ensures that slices, comma objects, and changes of base stay within the required class of fibrations. $\square$

## 53.4 Adjunctions

**Definition 53.9.** An adjunction in an $\infty$-cosmos is an adjunction in the homotopy 2-category $\mathcal K_2$, consisting of 1-morphisms

$$
f:A\rightleftarrows B:u
$$

with unit and counit 2-morphisms satisfying the triangle identities.

**External Theorem 53.10.** In any $\infty$-cosmos, an adjunction between $f:A\to B$ and $u:B\to A$ induces an equivalence $f\downarrow B\simeq A\downarrow u$ of comma objects over $A\times B$. In the quasi-category model this comparison is equivalent to the natural equivalence $\operatorname{Map}_B(fa,b)\simeq\operatorname{Map}_A(a,ub)$ of Chapter 18 and can conversely characterize the adjunction. [Riehl–Verity, *Elements of $\infty$-Category Theory*, §4.1 and Appendix F.1](https://emilyriehl.github.io/files/elements.pdf)

At $(a,b)$, the comparison sends $\phi:fa\to b$ to $u(\phi)\eta_a$, and its inverse sends $\psi:a\to ub$ to $\varepsilon_b f(\psi)$. Naturality and the triangle identities make the two operations inverse on mapping spaces. In ordinary categories, the same formula gives the Hom-set bijection of the adjunction.

**Proposition 53.11.** In the quasi-category model, let $f:A\rightleftarrows B:u$ be an adjunction with $f\dashv u$. If $D:J\to A$ has a colimit $c$, then $fc$ is a colimit of $fD$.

**Proof.** For every $y\in B$, the mapping-space characterizations of the adjunction and colimit give

$$
\operatorname{Map}_B(fc,y)
\simeq
\operatorname{Map}_A(c,uy)
\simeq
\lim_{j\in J^{op}}\operatorname{Map}_A(Dj,uy)
\simeq
\lim_{j\in J^{op}}\operatorname{Map}_B(fDj,y).
$$

This is the universal property of $fc$ as a colimit. The equivalences are in spaces and retain the higher coherence that would be lost by using ordinary set bijections in the Hom categories $\mathcal K_2(-,-)$. $\square$

## 53.5 Modules and Weighted Limits

**Definition 53.12.** With the variance of Chapter 24, a module $M:A\nrightarrow B$ is given by an isofibration $M\to A\times B$. It is a Cartesian fibration in the slice over $B$, corresponding to contravariance in $A$. It is a cocartesian fibration in the slice over $A$, corresponding to covariance in $B$. As an object of $\mathcal K/(A\times B)$ it must also be groupoidal, meaning that the mapping quasi-category into it from any object of the slice is a Kan complex. This is the module definition of Riehl and Verity with its two ends ordered according to our variance convention. [Riehl–Verity, *Kan extensions and the calculus of modules for $\infty$-categories*, Definition 3.1.1](https://arxiv.org/abs/1507.01460)

**External Theorem 53.13.** In any $\infty$-cosmos the modules form a virtual double category in which one can formulate pointwise Kan extensions. Enriched limits weighted by small flexible weights always exist and are preserved by cosmos functors preserving the limits specified in the axioms. Flexible weights are obtained by successive attachments using boundary inclusions tensored with representable weights. Existence of a composite of modules or of a pointwise Kan extension still requires checking representability in each case. [Riehl–Verity, *Elements of $\infty$-Category Theory*, Proposition 6.2.8 and Chapter 8](https://emilyriehl.github.io/files/elements.pdf)

Given a small simplicially enriched indexing category $\mathcal J$, a diagram $D:\mathcal J\to\mathcal K$, and a weight $W:\mathcal J\to\mathbf{sSet}$, the enriched limit $L$ requires for each $X$ a natural isomorphism between $\operatorname{map}_{\mathcal K}(X,L)$ and the simplicial set of enriched natural transformations from $W$ to $\operatorname{map}_{\mathcal K}(X,D-)$. This isomorphism defines the enriched limit. The higher universal property it represents depends on the weight.

**Proposition 53.14.** A morphism $f:A\to B$ induces a representable module.

**Proof.** The Leibniz cotensor of the terminal morphism $B\to1$ with the monomorphism $\partial\Delta^1\hookrightarrow\Delta^1$ is the endpoint isofibration $B^{\Delta^1}\to B\times B$. Pull it back along $f\times\operatorname{id}_B:A\times B\to B\times B$ to obtain the comma object $f\downarrow B$. The arrow object is the module represented by the identity functor. Changing base along functors in the two components preserves both lifting properties of Definition 53.12 and groupoidality. Thus $f\downarrow B$ represents the desired module. In the quasi-category model its fiber at $(a,b)$ is equivalent to $\operatorname{Map}_B(fa,b)$. $\square$ [Riehl–Verity, *Elements of $\infty$-Category Theory*, §§3.4 and 7.2](https://emilyriehl.github.io/files/elements.pdf)

## 53.6 The Meaning of Model Independence

**Proposition 53.15.** Let $F:\mathcal K\to\mathcal L$ be a simplicially enriched functor preserving the structures specified in Definition 53.1. Suppose it is essentially surjective on objects and an equivalence on every mapping quasi-category. Then $F$ induces a biequivalence of homotopy $2$-categories and preserves and reflects adjunctions defined by given units and counits.

**Proof.** On taking homotopy categories, equivalences of mapping quasi-categories give equivalences of Hom categories. Together with essential surjectivity on objects this gives a biequivalence. A $2$-functor preserves units, counits, and composition and hence the triangle identities. Each Hom functor is also faithful, so triangle identities holding in the target hold in the source. Model invariance for modules and pointwise Kan extensions uses a further comparison at the level of virtual double categories. $\square$ [Riehl–Verity, *Elements of $\infty$-Category Theory*, §11.3](https://emilyriehl.github.io/files/elements.pdf)

**Proposition 53.16.** Equivalences in an $\infty$-cosmos satisfy $2$-out-of-$3$.

**Proof.** By definition, $f$ is an equivalence if and only if it is an equivalence in the homotopy 2-category $\mathcal K_2$. In any 2-category, equivalence 1-morphisms satisfy $2$-out-of-$3$. If $f,g$ are equivalences, a quasi-inverse to $gf$ is obtained by composing their quasi-inverses in reverse order. If $gf$ and $f$ are equivalences, then $g\simeq (gf)f^{-1}$ is an equivalence. The other case is dual. Thus equivalences in $\mathcal K$ also satisfy $2$-out-of-$3$. $\square$

## 53.7 Two Descriptions of the Same Comma Object

Take an ordinary functor $f:A\to B$ and use its nerve in the quasi-category model. The objects of $f\downarrow B$ are $(a,b,fa\to b)$. A morphism is a pair of arrows making the corresponding square commute. Fixing $(a,b)$ gives the discrete set $B(fa,b)$. In a general model one can still form the arrow object and pull it back along its endpoints. The fiber is then a mapping space in place of the Hom set. This connects the representable profunctor of Chapter 24 with the module of Definition 53.12.

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-53)

<div data-mb-exercise="ct-53-1">

**Exercise 53.1.** Define an $\infty$-cosmos.

</div>

<div data-mb-exercise="ct-53-2">

**Exercise 53.2.** Give examples of models that form an $\infty$-cosmos.

</div>

<div data-mb-exercise="ct-53-3">

**Exercise 53.3.** Define the homotopy 2-category $\mathcal K_2$.

</div>

<div data-mb-exercise="ct-53-4">

**Exercise 53.4.** Prove that the homotopy category of a quasi-category is an ordinary category.

</div>

<div data-mb-exercise="ct-53-5">

**Exercise 53.5.** Define an equivalence in an $\infty$-cosmos.

</div>

<div data-mb-exercise="ct-53-6">

**Exercise 53.6.** Define an isofibration.

</div>

<div data-mb-exercise="ct-53-7">

**Exercise 53.7.** Explain why isofibrations are stable under pullback.

</div>

<div data-mb-exercise="ct-53-8">

**Exercise 53.8.** Define an adjunction in an $\infty$-cosmos.

</div>

<div data-mb-exercise="ct-53-9">

**Exercise 53.9.** Prove that a left adjoint preserves colimits specified by their representing property.

</div>

<div data-mb-exercise="ct-53-10">

**Exercise 53.10.** Define modules or profunctors in this setting.

</div>

<div data-mb-exercise="ct-53-11">

**Exercise 53.11.** Explain how a morphism induces a representable module.

</div>

<div data-mb-exercise="ct-53-12">

**Exercise 53.12.** Explain in what sense the theory of an $\infty$-cosmos is model independent.

</div>

<div data-mb-exercise="ct-53-13">

**Exercise 53.13.** Prove that equivalences in an $\infty$-cosmos satisfy $2$-out-of-$3$.

</div>
