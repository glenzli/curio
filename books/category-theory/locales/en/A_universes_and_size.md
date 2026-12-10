# Appendix A — Set-Theoretic Universes and Size

To construct a functor category, estimate the sizes of its object set and its sets of natural transformations separately. This appendix sets the universe conventions for the book and uses estimates for products and disjoint unions to analyze the sizes of functor categories, presheaf categories, cone categories, and comma categories.

## A.1 Grothendieck Universes and Their Metatheoretic Status

**Definition A.1.** A Grothendieck universe $\mathcal U$ is a nonempty set satisfying the following conditions.

1. If $x\in\mathcal U$ and $y\in x$, then $y\in\mathcal U$.
2. If $x,y\in\mathcal U$, then $\{x,y\}\in\mathcal U$.
3. If $x\in\mathcal U$, then its power set satisfies $\mathcal P(x)\in\mathcal U$.
4. If $I\in\mathcal U$ and $(x_i)_{i\in I}$ is a family of elements of $\mathcal U$, then
   $$
   \bigcup_{i\in I}x_i\in\mathcal U.
   $$

A set is $\mathcal U$-small if it is in bijection with an element of $\mathcal U$. When a specific representative is chosen, we usually take the set itself to belong to $\mathcal U$.

These axioms imply that $\mathcal U$ is closed under finite products, subsets, quotients, and function sets. For example, if $A,B\in\mathcal U$, then

$$
B^A\subseteq\mathcal P(A\times B),
$$

so the function set $B^A$ is in $\mathcal U$.

If $I\in\mathcal U$ and each $B_i\in\mathcal U$, then $B=\bigcup_{i\in I} B_i\in\mathcal U$. The product $\prod_i B_i$ is a subset of the function set $B^I$, and the disjoint union $\coprod_i B_i$ is a subset of $I\times B$. Both belong to $\mathcal U$. If the index and the factors are given only as $\mathcal U$-small, first choose representatives in $\mathcal U$ and transport the product and disjoint union along the bijections.

**Metatheoretic Assumption A.2.** We fix three nested Grothendieck universes

$$
\omega\in\mathcal U\in\mathcal V\in\mathcal W.
$$

We require $\omega$ to belong to $\mathcal U$, so even the lowest level contains countable indexing sets, such as the object set of the simplex category used to define simplicial sets. Transitivity gives $\mathcal U\subseteq\mathcal V\subseteq\mathcal W$. In the usual ZFC implementation, these universes require corresponding large-cardinal assumptions. The arguments below use their closure properties.

## A.2 Size Conventions for Categories

**Definition A.3.** Let $\mathcal C$ be an ordinary category.

1. A category $\mathcal C$ is $\mathcal U$-small if its object set $\operatorname{Ob}(\mathcal C)$ and its set of all morphisms
   $$
   \operatorname{Mor}(\mathcal C)
   =\coprod_{X,Y\in\operatorname{Ob}(\mathcal C)}\mathcal C(X,Y)
   $$
   are both $\mathcal U$-small.
2. A category $\mathcal C$ is locally $\mathcal U$-small if for all objects $X,Y$ the Hom class $\mathcal C(X,Y)$ is a $\mathcal U$-small set.
3. A category $\mathcal C$ is essentially $\mathcal U$-small if it is equivalent to a $\mathcal U$-small category.

“Large” is relative to the universe. For example, $\mathbf{Set}_{\mathcal U}$ is large relative to $\mathcal U$ and small relative to $\mathcal V$. Size arguments therefore specify the universe.

**Convention A.4.** In the chapters on ordinary category theory, a category has the following size profile unless specified otherwise:

$$
\operatorname{Ob}(\mathcal C),\operatorname{Mor}(\mathcal C)\text{ are }\mathcal V\text{-small},
\qquad
\mathcal C(X,Y)\text{ is }\mathcal U\text{-small}.
$$

The default category is thus $\mathcal V$-small and locally $\mathcal U$-small. The unqualified term “small category” means $\mathcal U$-small, and “all small limits or colimits” refers to limits or colimits indexed by $\mathcal U$-small categories. If the index category is small only at the level of $\mathcal V$, the text specifies “$\mathcal V$-small limits” explicitly.

## A.3 $\mathbf{Set}$, $\mathbf{Cat}$, and Functor Categories

**Proposition A.5.** The category of sets $\mathbf{Set}_{\mathcal U}$ is $\mathcal V$-small and locally $\mathcal U$-small, and fails to be $\mathcal U$-small. The category of all $\mathcal U$-small categories and functors $\mathbf{Cat}_{\mathcal U}$ has the same size profile.

**Proof.** The object set of $\mathbf{Set}_{\mathcal U}$ can be taken to be $\mathcal U$ itself. Since $\mathcal U\in\mathcal V$, it is $\mathcal V$-small. For $A,B\in\mathcal U$ the function set satisfies $B^A\in\mathcal U$, so the Hom sets are $\mathcal U$-small. The set $\mathcal U$ cannot be in bijection with any $x\in\mathcal U$, since $\mathcal P(x)\in\mathcal U$ and transitivity would give an injection $\mathcal P(x)\hookrightarrow\mathcal U\cong x$, contradicting Cantor's theorem. Thus $\mathbf{Set}_{\mathcal U}$ fails to be $\mathcal U$-small.

To construct $\mathbf{Cat}_{\mathcal U}$, encode categories with object and morphism sets in $\mathcal U$. Closure lets us encode the source, target, identity, and composition maps in a finite tuple in $\mathcal U$. Every $\mathcal U$-small category can be transported to such a category along bijections on its sets of objects and morphisms. All the category codes form a subset of $\mathcal U$. Every functor can be encoded as a triple of two category codes and a functor code. Thus both total sets are $\mathcal V$-small. For fixed $\mathcal C,\mathcal D$, the functors form the subset of a product of two $\mathcal U$-small function sets cut out by the functoriality equations, so $\mathbf{Cat}_{\mathcal U}$ is locally $\mathcal U$-small. The discrete category construction injects the set $\mathcal U$ into the object set of $\mathbf{Cat}_{\mathcal U}$. If this object set were in bijection with some $x\in\mathcal U$, there would be an injection $\mathcal U\hookrightarrow x$. Since $x\subseteq\mathcal U$, Cantor–Bernstein would give $x\cong\mathcal U$, contradicting the Cantor argument in the preceding paragraph. Thus the object set of $\mathbf{Cat}_{\mathcal U}$ exceeds the level of $\mathcal U$. $\square$

**Proposition A.6 (Size of sets of natural transformations).** Let $\mathcal C$ be $\mathcal U$-small and let $\mathcal D$ be $\mathcal V$-small and locally $\mathcal U$-small. If $F,G:\mathcal C\to\mathcal D$, then $\operatorname{Nat}(F,G)$ is a $\mathcal U$-small set.

Thus $\operatorname{Fun}(\mathcal C,\mathcal D)$ is $\mathcal V$-small and locally $\mathcal U$-small. If $\mathcal C$ is only $\mathcal V$-small, the same argument generally gives $\operatorname{Nat}(F,G)$ as $\mathcal V$-small, and the following example shows that it can fail to be $\mathcal U$-small.

**Proof.** Natural transformations are families in the product

$$
\prod_{C\in\operatorname{Ob}(\mathcal C)}
\mathcal D(F(C),G(C))
$$

that satisfy all the naturality equations. The index set and every factor are $\mathcal U$-small, so the product and the subset are $\mathcal U$-small. All functors and all natural transformations can be encoded with $\mathcal V$-small data.

When $\mathcal C$ is the discrete category on $\mathcal U$, take constant functors $F,G:\mathcal C\to\mathbf{Set}_{\mathcal U}$ at $1$ and $2$, respectively. Each component can be chosen independently, so $\operatorname{Nat}(F,G)\cong 2^{\mathcal U}$. This is a $\mathcal V$-small set with cardinality strictly greater than that of $\mathcal U$ by Cantor's theorem, and thus it exceeds the level of $\mathcal U$. $\square$

## A.4 Presheaf, Cone, and Comma Categories

**Proposition A.7 (Size of presheaf categories).** If $\mathcal C$ is $\mathcal U$-small, then

$$
\widehat{\mathcal C}
=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set}_{\mathcal U})
$$

is $\mathcal V$-small and locally $\mathcal U$-small. It is $\mathcal U$-small if and only if $\mathcal C$ is empty.

**Proof.** The object values, arrow values, and functoriality equations of a presheaf form $\mathcal U$-small data. The possible $\mathcal U$-small sets used as values form $\mathcal U\in\mathcal V$. Thus the codes for all presheaves form a $\mathcal V$-small set.

If $F,G$ are presheaves, then $\operatorname{Nat}(F,G)$ is the subset of

$$
\prod_{C\in\operatorname{Ob}(\mathcal C)}
\mathbf{Set}_{\mathcal U}(F(C),G(C))
$$

cut out by the naturality equations. Proposition A.6 gives that this subset is $\mathcal U$-small. If $\mathcal C$ is nonempty, fix an object $c$. For every $A\in\mathcal U$, take the corresponding constant presheaf. Evaluating at $c$ recovers $A$, so the constant presheaves give an injection from $\mathcal U$ into the presheaf object set. The cardinality argument in Proposition A.5 shows that this object set exceeds the level of $\mathcal U$. If $\mathcal C$ is empty, there is only the empty diagram and its identity transformation, so the presheaf category is terminal. $\square$

**Proposition A.8 (Sizes of recurring indexing categories).** Let $\mathcal J$ and $\mathcal C$ be $\mathcal U$-small categories and let $\mathcal D$ be locally $\mathcal U$-small.

1. For a diagram $D:\mathcal J\to\mathcal D$, morphisms of cones preserving every leg form $\mathcal U$-small Hom sets. If the cone vertices range over a $\mathcal V$-small category, the cone category is $\mathcal V$-small and locally $\mathcal U$-small.
2. For a functor $K:\mathcal C\to\mathcal D$ and an object $d\in\mathcal D$, the comma categories $K/d$ and $d/K$ are both $\mathcal U$-small.

**Proof.** Morphisms between two fixed cones form the subset of $\mathcal D(X,Y)$ satisfying specified equations and are therefore $\mathcal U$-small. All cone data consist of a vertex from a $\mathcal V$-small set of choices and a $\mathcal U$-small family of Hom elements. Thus the cone category is $\mathcal V$-small.

The object set of $K/d$ is

$$
\coprod_{c\in\operatorname{Ob}(\mathcal C)}\mathcal D(Kc,d),
$$

This is a $\mathcal U$-small set. A morphism is encoded by two objects and a morphism of $\operatorname{Mor}(\mathcal C)$ subject to a commutativity equation, so the set of morphisms is also $\mathcal U$-small. For $d/K$, reverse the direction of the Hom sets. $\square$

## A.5 Changing Universes and the Limits of Completeness

The inclusion maps give fully faithful functors

$$
i_{\mathcal U,\mathcal V}:\mathbf{Set}_{\mathcal U}\hookrightarrow
\mathbf{Set}_{\mathcal V}.
$$

These let us study $\mathcal U$-small objects at the level of $\mathcal V$. Completeness for $\mathcal U$-small diagrams alone does not give completeness for $\mathcal V$-small diagrams.

**Example A.9 (The size of the index category matters).** The category $\mathbf{Set}_{\mathcal U}$ has all $\mathcal U$-small limits and colimits because the products, disjoint unions, subsets, and quotients involved still belong to $\mathcal U$. It lacks some $\mathcal V$-small products.

Specifically, use $\mathcal U$ itself as a $\mathcal V$-small discrete index set and consider the diagram constant at the two-element set $2$. If the product $Q$ existed in $\mathbf{Set}_{\mathcal U}$, its universal property on Hom sets out of the singleton $1$ would give a bijection

$$
Q\cong\mathbf{Set}_{\mathcal U}(1,Q)\cong
\prod_{u\in\mathcal U}\mathbf{Set}_{\mathcal U}(1,2)\cong 2^{\mathcal U}.
$$

By Cantor's theorem, the cardinality of $2^{\mathcal U}$ is strictly greater than that of $\mathcal U$, so it cannot be in bijection with an element of $\mathcal U$ and therefore fails to be $\mathcal U$-small. Yet $Q$ must be $\mathcal U$-small by definition, a contradiction. Thus the universe matters in claims about existence of all small products.

## A.6 Choice and Independence of Choices

**Metatheoretic Assumption A.10.** We use the axiom of choice for $\mathcal V$-small families. For example, if $F:\mathcal C\to\mathcal D$ is essentially surjective and $\operatorname{Ob}(\mathcal D)$ is $\mathcal V$-small, one can choose for every $D\in\mathcal D$ an object $G(D)$ and an isomorphism $F(GD)\cong D$. This is where Theorem 1.24 uses choice.

This principle is restricted to families within the fixed universes, and makes no simultaneous choice of representatives for proper classes extending beyond them. A chosen quasi-inverse is unique up to a natural isomorphism compatible with the adjunction or equivalence structure. Proving uniqueness of that isomorphism requires a separate universal-property argument.

**Source Note A.11.** The universe conventions follow the Grothendieck universes of SGA 4 listed in `SOURCES.md`. The size conventions for ordinary categories, functor categories, and presheaf categories follow Mac Lane and Riehl. All the results A.5–A.9 above are proved from the definitions in this appendix.

When using ordinary Yoneda or pointwise Kan extension, first check the smallness of the source category. Then apply Propositions A.6 and A.8 to compute the levels of natural transformation sets and comma categories, respectively.

## Exercises

[View solutions for this appendix](SOLUTIONS.md#appendix-a)

<div data-mb-exercise="ct-a-1">

**Exercise A.1.** Explain why $\mathbf{Set}_{\mathcal U}$ cannot be a $\mathcal U$-small category.

</div>

<div data-mb-exercise="ct-a-2">

**Exercise A.2.** Prove that the functors between two $\mathcal U$-small categories form a $\mathcal U$-small set.

</div>

<div data-mb-exercise="ct-a-3">

**Exercise A.3.** Locate the use of choice in Theorem 1.24 and explain why the default size conventions require only $\mathcal V$-small choice.

</div>
