# Prologue — Scope, Sources, and Standards of Rigor

Given two functions $f:A\to S$ and $g:A\to T$, there is a unique function $a\mapsto(f(a),g(a))$ from $A$ to $S\times T$ whose composites with the two projections are $f$ and $g$, respectively. This property characterizes the product and its projections and tells us how to construct a morphism from any object into the product. This book introduces universal properties through concrete questions of this kind. To get started, you need only be familiar with sets, functions, composition, and partial orders. Groups and vector spaces appear in the relevant examples.

## 0.1 From Ordinary Categories to $\infty$-Categories

In an ordinary category, morphisms into a product correspond naturally and bijectively to pairs of morphisms into its two factors. In an $\infty$-category, morphisms can be related by homotopies, and the homotopies themselves can have higher compatibility data. The universal property of a product now compares two spaces. One records all morphisms into the product and their homotopies. The other is the product of the mapping spaces into the two factors. Chapter 17 develops the quasi-category model used in this book. Chapter 18 returns to products and limits and explains how this model recovers the ordinary constructions.

## 0.2 Standards of Rigor

Definitions specify the data and axioms. Proofs make clear which hypotheses a construction uses and where its naturality comes from. To read a universal property, start by writing down an arbitrary test object and the morphism to be constructed. Then check the compatibility conditions and prove existence and uniqueness separately. In the product example, $a\mapsto(f(a),g(a))$ gives existence, and uniqueness follows because the two components of the function are already determined. See [Appendix C](C_universal_property_templates.md) for common proof templates.

## 0.3 Set Theory and Size Conventions

We fix Grothendieck universes

$$
\mathcal U\in\mathcal V\in\mathcal W.
$$

We require $\omega\in\mathcal U$. By default, sets are $\mathcal U$-small, and small categories are $\mathcal U$-small. The notation $\mathbf{Cat}_{\mathcal U}$ uses category encodings in $\mathcal U$, with the set of objects and the set of all morphisms small at the $\mathcal V$ level.

Unless stated otherwise, ordinary categories are small at the $\mathcal V$ level and locally $\mathcal U$-small. In phrases such as “small diagram” and “all small limits,” small means $\mathcal U$-small. If the source category is small only at the $\mathcal V$ level, the set of natural transformations is likewise generally small only at the $\mathcal V$ level. The notation $\operatorname{Nat}$ or $\operatorname{Fun}$ does not change that size. A chapter that shifts size levels, for instance to discuss locally presentable categories or higher topoi, states its conventions at the start.

The existence of nested universes and the axiom of choice for $\mathcal V$-small families are metatheoretic assumptions of this book. See [Appendix A](A_universes_and_size.md) for precise definitions, size estimates for common constructions, and an example in $\mathbf{Set}_{\mathcal U}$ of a $\mathcal V$-small product that fails to exist.

## 0.4 Sources and Citations

The text labels substantial results used directly as “External Theorem” and states the version needed in that chapter. You can look up references by topic or use the chapter number to find a result's hypotheses, source, and role in the book. See the [Bibliography](SOURCES.md), [Chapter-by-Chapter Source Notes](CHAPTER_SOURCE_NOTES.md), and [Theorem Source Index](D_theorem_source_index.md).

## 0.5 Checking Your Understanding

After reading Chapters 1–4, try writing down the test object, cone, and unique comparison morphism for a product or pullback. Then explain why an adjoint preserves the appropriate limit or colimit. Chapters 5 and 6 carry on with the same small presheaf. They reconstruct it from representables and then compute an extension using a comma category.

When you move to higher categories, try recovering objects, morphisms, and composition from the nerve of an ordinary category. Then compare the universal property in an ordinary slice with its formulation in terms of mapping spaces. For model comparisons, stable categories, or sheaf theory, choose a route that fits your question. Specialized chapters generally require some background and indicate where to begin. See the [Table of Contents](README.md).

## 0.6 Reading Conventions

We use the following conventions.

First, “unique” means that the relevant set has exactly one element. For example, the definition of a terminal object $1$ requires that, for every $X$, the Hom set $\mathcal C(X,1)$ have exactly one element. It follows that any two terminal objects have exactly one isomorphism between them.

Second, when a morphism is called “canonical,” we specify the data that determine it. For example, the canonical isomorphism between two product structures is determined by compatibility with both projections.

Third, we distinguish three levels of sameness.

- Strict equality means that two expressions are equal as the specified data.
- An isomorphism is an invertible morphism in an ordinary category.
- An equivalence is either an equivalence of categories or an equivalence in an $\infty$-category, as the context specifies.

Fourth, we state the choice principles we use in the text or in Appendix A. For instance, to construct a quasi-inverse to a fully faithful and essentially surjective functor, choose a preimage representative and an isomorphism for each target object. To prove full faithfulness and essential surjectivity from given quasi-inverse data, use those data directly.

## 0.7 Reviewing Proofs and Exercises

The chapter exercises test definitions, calculations, and proofs. The cumulative exercises combine tools from several chapters. You can return to Exercises 0.3–0.5 after reading Chapters 1 and 2. See the [Chapter Solutions](SOLUTIONS.md), [Cumulative Exercises](COMPREHENSIVE_EXERCISES.md), and [Cumulative Solutions](COMPREHENSIVE_SOLUTIONS.md).

## Exercises

[View solutions for this chapter](SOLUTIONS.md#preface)

<div data-mb-exercise="ct-0-1">

**Exercise 0.1.** Explain why “the category of all small categories” raises a size issue unless a universe is specified.

</div>

<div data-mb-exercise="ct-0-2">

**Exercise 0.2.** State a candidate universal property for a familiar construction. Specify its input, output, compatibility conditions, and the test object in which it should be natural.

</div>

<div data-mb-exercise="ct-0-3">

**Exercise 0.3.** What data or equations define an isomorphism and an equivalence in ordinary category theory? Give two equivalent categories with different numbers of objects.

</div>

<div data-mb-exercise="ct-0-4">

**Exercise 0.4.** Explain why any two terminal objects have exactly one isomorphism between them. Give a category with two distinct terminal objects.

</div>

<div data-mb-exercise="ct-0-5">

**Exercise 0.5.** Give an example of a categorical object whose construction requires a choice of representatives, and explain why that choice does not affect the conclusion of uniqueness up to isomorphism.

</div>
