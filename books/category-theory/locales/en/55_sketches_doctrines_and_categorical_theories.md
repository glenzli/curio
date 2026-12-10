# Chapter 55 — Sketches, Doctrines, and Categorical Theories

Group multiplication is defined on every pair of elements, while composition in a category is defined on pairs of arrows whose target and source agree. A sketch can specify a product for the former inputs or a pullback for the latter. We describe models by these universal properties and compute one sketch specifying both limits and colimits, to see how the kinds of specified diagrams affect the model category.

## 55.1 Sketch

**Definition 55.1.** A sketch here consists of a $\mathcal U$-small category $\mathcal S$, a $\mathcal U$-small family of specified cones, and a $\mathcal U$-small family of specified cocones, each with $\mathcal U$-small indexing category. A pure limit sketch specifies only cones. A finite-limit sketch further requires each specified cone to have an indexing category with finitely many morphisms. The total number of specified cones may be infinite.

**Definition 55.2.** A model of a sketch $\mathcal S$ in $\mathcal C$ is a functor

$$
M:\mathcal S\to\mathcal C
$$

taking the specified cones to limit cones and the specified cocones to colimit cocones. Its morphisms are natural transformations. Only the specified diagrams are required to have the corresponding universal properties.

For example, let $\mathcal S$ contain $A,B,D$ and maps $D\to A,D\to B$ and specify this cone as a binary product. A model in $\mathbf{Set}$ makes $M(D)\to M(A)\times M(B)$ a bijection. The component at $D$ of a natural transformation between two models is determined by its components at $A,B$ and these two bijections.

**Proposition 55.3.** If a sketch specifies no cones or cocones, its $\mathcal C$-model category is the functor category $\operatorname{Fun}(\mathcal S,\mathcal C)$.

**Proof.** With no specified structure, every functor $\mathcal S\to\mathcal C$ satisfies the model conditions. Since the morphisms are natural transformations, the model category is $\operatorname{Fun}(\mathcal S,\mathcal C)$. $\square$

## 55.2 Finite-product theories

**Definition 55.4.** A single-sorted Lawvere theory is a small category $\mathbb T$ with finite products and a distinguished object $t$ such that every object is isomorphic to some finite power $t^n$. Its model in a category $\mathcal C$ with finite products is a finite-product-preserving functor

$$
\mathbb T\to\mathcal C.
$$

A many-sorted theory specifies a family of generators. An arbitrary small category with finite products is a broader notion than the usual Lawvere theory.

**Proposition 55.5.** Finite-product theories can describe group objects.

**Proof.** Group theory has a sort $G$, operations $m:G\times G\to G$, unit $e:1\to G$, and inverse $i:G\to G$, with the associativity, unit, and inverse axioms. These axioms are commutativity equations in finite-product diagrams. Organizing the generating objects and arrows into a finite-product theory $\mathbb T_{\mathrm{Grp}}$ makes the finite-product-preserving functors $\mathbb T_{\mathrm{Grp}}\to\mathcal C$ precisely the group objects in $\mathcal C$ satisfying these axioms. $\square$

## 55.3 Doctrine

**Definition 55.6.** We use doctrine as a general term specifying a class of structures, the corresponding theory objects, and the functors preserving that structure. Examples include

- finite product doctrine；
- finite limit doctrine；
- regular doctrine；
- coherent doctrine；
- geometric doctrine。

**Definition 55.7.** A $\mathsf D$-theory is a small category with $\mathsf D$-structure. A $\mathsf D$-model is a functor preserving $\mathsf D$-structure.

**Proposition 55.8.** Suppose the same pair of categories $\mathbb T,\mathcal C$ has compatible $\mathsf D'$- and $\mathsf D$-structures, and every functor preserving $\mathsf D'$-structure also preserves the underlying $\mathsf D$-structure. Forgetting the stronger preservation condition gives a full inclusion of model categories.

**Proof.** The hypothesis gives an inclusion on objects

$$
\operatorname{Mod}_{\mathsf D'}(\mathbb T,\mathcal C)\subseteq
\operatorname{Mod}_{\mathsf D}(\mathbb T,\mathcal C)
$$

Morphisms between two structure-preserving functors are natural transformations on both sides, so the inclusion is full. $\square$

## 55.4 Essentially algebraic theories

**Definition 55.9.** An essentially algebraic theory allows partial operations whose domains are specified by finite-limit conditions. Equivalently, it can be presented by a finite-limit sketch.

**Example 55.10.** A small category gives an essentially algebraic structure consisting of sets of objects and arrows, source and target, identity, and composition. Composition is defined on the pullback

$$
\operatorname{Mor}\times_{\operatorname{Ob}}\operatorname{Mor}
$$

of composable arrows.

**Proposition 55.11.** The definition of a small category can be presented by a finite-limit sketch.

**Proof.** Use two sorts $O,M$ and arrows $s,t:M\to O$ and $e:O\to M$. Specify the pullback pairing the target $t$ of one arrow with the source $s$ of the next. This gives composable pairs. Then specify a finite-limit cone for composable triples. The composition map $c$ goes from the pair object to $M$.

Require $se=te=\operatorname{id}_O$ and that $c(f,g)$ have source $s(f)$ and target $t(g)$. On $M$ impose the unit equation $c(e(s(f)),f)=f=c(f,e(t(f)))$, and on the triple object impose the associativity equation $c(c(f,g),h)=c(f,c(g,h))$. In the diagram these equations are equalities between composites. The specified pullbacks provide the composable pairs and triples in $\mathbf{Set}$, so each model gives a small category. Reading the same data from a small category gives a model. Components of a natural transformation on $O,M$ give just the functor preserving these data. $\square$

## 55.5 Presentability

**External Theorem 55.12.** Let $\kappa$ be a $\mathcal U$-small infinite regular cardinal and $\mathcal S$ a pure limit sketch as in Definition 55.1 whose specified cones have index categories with fewer than $\kappa$ morphisms. If $\mathcal C$ is locally $\kappa$-presentable, then $\operatorname{Mod}_{\mathcal C}(\mathcal S)$ is locally $\kappa$-presentable and its inclusion into the functor category preserves $\kappa$-filtered colimits. In particular, the $\mathbf{Set}_{\mathcal U}$-models of a small finite-limit sketch form a locally finitely presentable category.

This is a consequence of the small orthogonality class theorem. Let $B$ run through a small family of $\kappa$-presentable strong generators of $\mathcal C$. For $A\in\mathcal S$, let $L_A^B$ take $X$ to the coproduct of copies of $B$ indexed by $\mathcal S(A,X)$. Its universal property gives the natural bijection

$$
\operatorname{Nat}(L_A^B,M)\cong\mathcal C(B,M(A)).
$$

For a specified cone $A\to D(j)$, a functor $M$ preserves the cone exactly when, for every $B$, precomposing along the following map induces a Hom bijection.

$$
\operatorname{colim}_{j\in\mathcal J^{\operatorname{op}}}L_{D(j)}^B
\longrightarrow L_A^B.
$$

This bijection compares $\mathcal C(B,M(A))$ with $\lim_j\mathcal C(B,M(D(j)))$, so the strong generators detect whether $M(A)\to\lim_j M(D(j))$ is an isomorphism. Each $L_A^B$ is $\kappa$-presentable by the Hom bijection and pointwise computation of colimits. The source is $\kappa$-presentable because $\kappa$-filtered colimits of sets commute with $\kappa$-small limits. Thus both ends of these maps are $\kappa$-presentable and the maps form a small set. The functor category is locally $\kappa$-presentable, so the $\kappa$-orthogonality class theorem applies. The Hom bijections persist under pointwise $\kappa$-filtered colimits, which the full inclusion therefore preserves. [Adámek–Rosický, *Locally Presentable and Accessible Categories*, the orthogonality-class direction of Theorem 1.39, and Corollaries 1.40 and 1.54](https://www.cambridge.org/core/books/abs/locally-presentable-and-accessible-categories/locally-presentable-categories/7C005833BDB95AA2D19654FE35806077).

**Proposition 55.13.** With the morphisms of Definition 55.2, the model category is a full subcategory of the functor category.

**Proof.** Models are functors $\mathcal S\to\mathcal C$ satisfying extra conditions, with natural transformations as morphisms. Preservation of the specified cones is a condition on objects, so all natural transformations between models occur. The model category is thus a full subcategory of $\operatorname{Fun}(\mathcal S,\mathcal C)$. $\square$

**Proposition 55.14.** If $F:\mathcal C\to\mathcal D$ preserves the types of limits and colimits specified by a sketch $\mathcal S$, then postcomposition gives a functor on model categories

$$
F_*:\operatorname{Mod}_{\mathcal C}(\mathcal S)\to\operatorname{Mod}_{\mathcal D}(\mathcal S).
$$

**Proof.** Let $M:\mathcal S\to\mathcal C$ be a model. On any specified cone, $M$ gives a limit cone in $\mathcal C$. Since $F$ preserves this type of limit, $FM$ gives a limit cone in $\mathcal D$. The argument for cocones is the same. Applying $F$ to a natural transformation gives a natural transformation, so postcomposition is a functor of model categories. $\square$

## 55.6 A limitation for mixed sketches

**Example 55.15.** Take the finite category generated by $0,1,X$, two parallel arrows $p,q:1\rightrightarrows X$, and $0\to1$, requiring $p,q$ to agree after precomposition with $0\to1$. Use an empty cone and cocone to require the image of $1$ to be terminal and that of $0$ to be initial. Specify the two identical legs from $0$ to the two copies of $1$ as the pullback cone for $p$ and $q$. In $\mathbf{Set}$ a model is now a set with two ordered designated points $a,b$ that must differ. Since $p,q$ both go out of a singleton, their pullback is empty exactly when $a\ne b$. The arrows of models are functions preserving $a,b$ respectively.

Take source model $\{a,b,c\}$ and target model $\{a,b\}$. Two parallel model maps fix $a,b$ and take $c$ to $a$ and $b$ respectively. Any function coequalizing them must identify $a,b$, but their images must remain distinct in any target model. Thus the parallel pair has no coequalizer. This finite mixed sketch lacks small colimits in its model category in sets, illustrating the role of the pure limit hypothesis in Theorem 55.12.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-55)

<div data-mb-exercise="ct-55-1">

**Exercise 55.1.** Define a sketch.

</div>

<div data-mb-exercise="ct-55-2">

**Exercise 55.2.** Define a model of a sketch in $\mathcal C$.

</div>

<div data-mb-exercise="ct-55-3">

**Exercise 55.3.** Prove that the model category of a sketch with no specified cones or cocones is a functor category.

</div>

<div data-mb-exercise="ct-55-4">

**Exercise 55.4.** Define a finite-product theory.

</div>

<div data-mb-exercise="ct-55-5">

**Exercise 55.5.** Explain how a finite-product theory describes group objects.

</div>

<div data-mb-exercise="ct-55-6">

**Exercise 55.6.** Define a doctrine.

</div>

<div data-mb-exercise="ct-55-7">

**Exercise 55.7.** Show how a stronger doctrine imposes stronger conditions on models.

</div>

<div data-mb-exercise="ct-55-8">

**Exercise 55.8.** Define an essentially algebraic theory.

</div>

<div data-mb-exercise="ct-55-9">

**Exercise 55.9.** Explain why a small category is an essentially algebraic structure.

</div>

<div data-mb-exercise="ct-55-10">

**Exercise 55.10.** Prove that a finite-limit sketch can present small categories.

</div>

<div data-mb-exercise="ct-55-11">

**Exercise 55.11.** State the presentability theorem for categories of models of sketches.

</div>

<div data-mb-exercise="ct-55-12">

**Exercise 55.12.** Prove that the model category is a full subcategory of the functor category.

</div>

<div data-mb-exercise="ct-55-13">

**Exercise 55.13.** Prove that a target functor preserving the specified limits and colimits sends models of the sketch to models.

</div>
