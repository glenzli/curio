# Appendix C: Type checks for solid, analytic, and liquid objects

## C.1 Why types matter

Many formulas in Volume IV look alike.

$$
M\otimes N,\qquad
M\otimes^LN,\qquad
M\otimes^{L,\square}N.
$$

They have different meanings in different categories. Before computing, answer the following questions.

1. In which category do the objects live: $\mathbf{Ab}$, $\mathbf{CondAb}$, solid modules, analytic modules, or liquid vector spaces?
2. Is the tensor product derived?
3. Does the computation require solidification, analytic localization, or liquid localization?
4. Are infinite limits preserved in the chosen category?

Without these answers a formally correct formula can have the wrong type.

## C.2 Checking the solid tensor product at finite levels

For finite sets $S,T$,

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z[S\times T].
$$

Check the types as follows.

1. We have $\mathbb Z^\square[S]=\mathbb Z[S]$ because $S$ is finite.
2. The object $\mathbb Z[S]$ is finite free, so there is no higher Tor.
3. Finite free objects are already solid, so solidification gives the same object.
4. The ordinary free module formula gives $\mathbb Z[S]\otimes\mathbb Z[T]\cong\mathbb Z[S\times T]$.

Thus the formula at finite levels is elementary.

## C.3 The input theorem at profinite levels

For profinite $S,T$, the formula

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T]
$$

requires further inputs beyond ordinary algebra and C.2.

1. Profinite sets are inverse limits of finite sets.
2. Solid free objects are compatible with these inverse limits.
3. The solid derived tensor product is compatible with the corresponding complete limits.
4. Solid theory gives the required vanishing or control of higher derived terms.

Use this formula as a fundamental theorem of the solid tensor product. In a formalization, begin by taking it as a theorem parameter. An ordinary tensor product library does not provide these inputs.

## C.4 What the ordinary tensor counterexample tells us about types

The counterexample

$$
\left(\prod_n\mathbb Z\right)\otimes\mathbb Q
\not\cong
\prod_n\mathbb Q
$$

shows that the tensor product in $\mathbf{Ab}$ fails to have the infinite-product behavior required for solid calculations. One purpose of solidification is to obtain the required tensor behavior for profinite objects and measure objects.

The ordinary tensor product answers the corresponding question in its own category.

## C.5 Finite and infinite tests for analytic rings

In examples of analytic rings, the formula at finite levels is usually

$$
A^\square[S]\cong A[S]
\quad(S\text{ finite}).
$$

For an infinite profinite set one writes

$$
A^\square[S]=\varprojlim_iA[S_i],
\qquad S=\varprojlim_iS_i.
$$

Check the following type information.

1. Are the $S_i$ finite?
2. In which category is the limit taken?
3. Does $A$ have additional analytic structure?
4. For a Huber pair, has $A^+$ been specified?
5. Is the rational localization taken in the category of analytic rings?

## C.6 What to specify for a Huber pair

For a discrete Huber pair $(A,A^+)$, specify the following when writing $(A,A^+)^\square$.

1. The underlying ring $A$.
2. The subring of bounded elements $A^+$.
3. The allowed rational localizations.
4. The category of analytic modules.
5. The comparison functor with ordinary $A$-modules.

The notation $A^\square$ alone leaves the geometric boundary conditions encoded by $A^+$ unspecified. The coherence and $f^!$ questions of Volume II typically depend on those conditions.

## C.7 Liquid localization and Banach completion

Banach completion supplies limits of Cauchy sequences.

$$
V\mapsto\widehat V.
$$

Liquid localization is a categorical construction relative to measure test objects. A typical criterion uses

$$
\operatorname{Hom}(\mathcal M_{<p}[S],V).
$$

The constructions therefore operate at different levels.

1. Banach completion is a topological completion of an individual object.
2. The liquid condition describes how an object in the condensed or analytic category responds to test objects.
3. The liquid tensor product is a tensor structure on a category and goes beyond a tensor norm.

## C.8 Type checks for the Dolbeault complex

When using Volume III's Dolbeault complex in calculations of Volume IV, check the following.

1. The topological vector space structure of each term $\mathcal A^{p,q}(X)$.
2. Continuity of $\bar\partial$.
3. Whether condensation is termwise.
4. Whether passage to the liquid or analytic category requires localization.
5. Whether cohomology is taken in an algebraic, topological, condensed, or liquid derived category.

These choices determine the correct types for Serre duality, the Dolbeault resolution, and GAGA comparison in condensed mathematics.
