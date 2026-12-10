# Chapter 1: A machine-checkable specification of matching families

Suppose we have a function on $\{0,1\}$ and another on $\{1,2\}$, with the same value on $\{1\}$. To implement gluing in a proof assistant, first construct the type of pairs of functions satisfying the compatibility condition. Then give restriction and gluing as mutually inverse maps. This three-point example identifies the types and equations to specify and leads to the corresponding Mathlib sheaf condition.

## 1.1 Input data and universe levels

Fix a Grothendieck universe $\mathcal U$. Let $\mathcal C$ be a $\mathcal U$-small category with an initial object and finite fiber products. Let

$$
F:\mathcal C^{op}\to\mathbf{Set}_{\mathcal U}
$$

be a presheaf. A cover indexed by a finite type $I$ consists of an object $U$, objects $U_i$, morphisms $p_i:U_i\to U$, and a proof that this family belongs to the given pretopology.

For $i,j\in I$, choose the pullback square

$$
\begin{matrix}
U_{ij}&\xrightarrow{\pi_2}&U_j\\
\downarrow\pi_1&&\downarrow p_j\\
U_i&\xrightarrow{p_i}&U .
\end{matrix}
$$

Compatibility uses both projections, including when $i=j$. With the universal property of the pullback specified, two maps whose composites to $U$ agree induce a unique map to the intersection object.

The specification includes the case of an empty indexing type, $I=\varnothing$. If the empty family covers the initial object $0$, the sheaf condition forces $F(0)$ to be a singleton. Requiring covers to be nonempty in the implementation would lose this case.

## 1.2 Matching families and the restriction map

**Definition 1.1.** The set of matching families for a cover $\mathfrak U=(U_i\to U)_{i\in I}$ is

$$
\operatorname{Match}_F(\mathfrak U)
=
\left\{
(s_i)\in\prod_iF(U_i):
F(\pi_1)(s_i)=F(\pi_2)(s_j)
\text{ in }F(U_{ij})\ \forall i,j
\right\}.
$$

Presheaf functoriality defines the restriction

$$
\rho:F(U)\longrightarrow\operatorname{Match}_F(\mathfrak U),
\qquad
s\longmapsto(F(p_i)(s))_i.
$$

It lands in the subtype of matching families because $p_i\pi_1=p_j\pi_2$. After applying the contravariant functor, the two composites of restrictions agree.

**Proposition 1.2.** The presheaf $F$ satisfies the sheaf condition for the cover $\mathfrak U$ if and only if $\rho$ is a bijection.

**Proof.** Under the sheaf condition, each matching family has a unique gluing $s\in F(U)$. Let $\operatorname{glue}$ send the family to this $s$. The restriction condition for gluing gives $\rho\circ\operatorname{glue}=\operatorname{id}$, and uniqueness gives $\operatorname{glue}\circ\rho=\operatorname{id}$. Hence $\rho$ is bijective.

Conversely, if $\rho$ is bijective, take the unique preimage $\rho^{-1}(m)$ of a matching family $m$. Its restrictions are exactly $m$. This proves existence. If two global sections glue the same matching family, their images under $\rho$ agree, so injectivity makes them equal. This proves uniqueness.

For formalization, split the proof into three reusable statements. Restriction takes values in the matching families. Gluing followed by restriction is the identity. Restriction followed by gluing is the identity. The last two statements are easier to reuse in a later equalizer proof than a uniqueness quantifier.

## 1.3 Restriction and gluing on a three-point set

In the category of finite sets take

$$
U=\{0,1,2\},\qquad
U_0=\{0,1\},\qquad
U_1=\{1,2\},
$$

with the inclusions as covering morphisms. Fix a finite set $T$ and take the representable presheaf

$$
h_T(A)=\operatorname{Map}(A,T).
$$

The intersection is $U_{01}=\{1\}$. A matching family consists of two functions

$$
f_0:\{0,1\}\to T,
\qquad
f_1:\{1,2\}\to T
$$

such that $f_0(1)=f_1(1)$. Define their gluing pointwise by

$$
f(0)=f_0(0),\qquad
f(1)=f_0(1)=f_1(1),\qquad
f(2)=f_1(2).
$$

This gives a unique function $f:U\to T$, and in particular the explicit bijection

$$
T^3
\xrightarrow{\sim}
T^2\times_TT^2.
$$

On the left, one copy of $T$ corresponds to each point of $U$. The fiber product on the right compares the second coordinate of the first function with the first coordinate of the second function, since both are the value at $1$.

If $f_0(1)\ne f_1(1)$, there is no proof of the equality required for a matching family. Chapter 2 treats covers with nonmonomorphic covering maps. A function on a single member of such a cover must also satisfy compatibility on its double fiber product with itself.

## 1.4 The categorical equalizer formulation

When the target is an ordinary category $\mathcal E$ with finite limits, take products in $\mathcal E$ in place of set products. The two arrows

$$
\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_{ij})
$$

are induced by restriction along the two projections. The restriction map $F(U)\to\prod_iF(U_i)$ gives a cone. The sheaf condition says this is a limit cone. For spectrum-valued objects, take the limit of the whole Čech diagram as in [Chapter 8](08_catalogue_and_open_problems.md).

## 1.5 Additional obligations for compact Hausdorff representables

For a finite jointly surjective family $S_i\to S$ of compact Hausdorff spaces, set $q:\coprod_iS_i\to S$. The proof of [Proposition 2.3.1 in Chapter 2](02_site_and_sheaf_computations.md#23-the-sheaf-condition-for-representables) has four steps. The finite coproduct is compact. Compactness of the domain and the Hausdorff property of the target make $q$ closed, hence a quotient map. Combine a matching family into one continuous function on the coproduct and check that it is constant on the fibers of $q$. Finally, descend along the quotient map to get the unique continuous function $S\to T$. The equality in the third step can be checked on the underlying sets.

## 1.6 A reusable decomposition of the basis-site comparison

In the covering density criterion of [Volume I, Appendix B](../volume-1/B_site_comparison_theorem.md), extension along the full subsite $\mathcal D\hookrightarrow\mathcal C$ is given by a limit over a slice category

$$
\widetilde H(U)
=
\varprojlim_{(D\to U)\in(\mathcal D/U)^{op}}H(D).
$$

To formalize this, first fix the universe of the slice indexing category. Composition gives the functor $\mathcal D/V\to\mathcal D/U$ and thus the restriction map. For intersections outside $\mathcal D$, test matching using a $\mathcal D$-cover of the intersection. Writing $H(D_i\times_U D_j)$ directly can fall outside the domain of $H$.

## 1.7 Existing Mathlib constructions

The references here use the Mathlib documentation available in December 2026. `Mathlib.Condensed.Basic` defines `Condensed` for the coherent topology on `CompHaus` and uses Lean universe levels to manage the sizes of objects. `Mathlib.Condensed.Equivalence` compares sheaves for the coherent topologies on `CompHaus`, `Profinite`, and `Stonean`. The target category must have limits of the corresponding indexing shapes. [Proposition 3.2A in Volume I](../volume-1/03_condensed_sets.md#combining-a-covering-family-into-one-surjection) proves that testing finite disjoint unions and single surjections suffices for the sheaf condition on the compact Hausdorff test site. The corresponding Mathlib construction is `Condensed.ofSheafCompHaus`. Nöbeling's theorem appears as `LocallyConstant.freeOfProfinite`.

`LightCondensed` uses the different test site `LightProfinite`. The documentation in `Mathlib.Condensed.Solid` notes that `CondensedMod.IsSolid` still presents a definitional issue for general coefficient rings. Check the site, coefficients, and theorem hypotheses before reusing these declarations. The [list of sources](SOURCES.md) points to the public documentation used here to check the precise coverage.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-1)

<div data-mb-exercise="v4-1-1">

**Exercise 1.1.** For the [three-point-set example](#13-restriction-and-gluing-on-a-three-point-set), write down the two composites of $\rho$ and $\operatorname{glue}$ and check pointwise that they are identity maps.

</div>

<div data-mb-exercise="v4-1-2">

**Exercise 1.2.** Suppose the empty family covers the initial object $0$. Compute $\operatorname{Match}_F(\varnothing)$ and deduce that a sheaf must satisfy $F(0)\cong *$.

</div>

<div data-mb-exercise="v4-1-3">

**Exercise 1.3.** In the four steps of Section 1.5, identify the input and output at each step. Specify where finiteness, compactness, the Hausdorff property, and the quotient topology are used.

</div>
