# Chapter 25 — Enriched Profunctors, Equipments, and the Beck–Chevalley Condition

When Hom objects lie in a closed monoidal category $\mathcal V$, profunctor values also lie in $\mathcal V$ and compose by an enriched coend. An equipment accommodates enriched functors as vertical morphisms, enriched profunctors as horizontal morphisms, and double cells between them. It gives one setting for companions, conjoints, and the mate correspondence. A Beck–Chevalley condition then expresses invertibility of a specified mate.

We use enriched categories, coends, bicategories, Cartesian fibrations, and presentable $\infty$-categories. We first construct composition in the ordinary enriched setting and then describe analogous constructions for indexed categories and higher correspondences. Invertibility of a base-change map depends on hypotheses such as exactness of the square and existence of adjoints.

## 25.1 Enriched Profunctors

**Definition 25.1.** Let $\mathcal V$ be a cocomplete closed symmetric monoidal category whose tensor product separately preserves colimits. For small $\mathcal V$-enriched categories $\mathcal A,\mathcal B$, a $\mathcal V$-profunctor from $\mathcal A$ to $\mathcal B$ is a $\mathcal V$-enriched functor

$$
M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
$$

denoted

$$
M:\mathcal A\nrightarrow\mathcal B.
$$

**Example 25.2.** If $\mathcal V=\mathbf{Set}$, Definition 25.1 gives ordinary profunctors. If $\mathcal V=\mathbf{Ab}$, it gives additive profunctors. For a spectrum-valued version, use a model of spectra as the enrichment base or use the $\infty$-category of spectra in a higher enriched category.

**Definition 25.3.** The enriched identity profunctor is given by the Hom objects

$$
\operatorname{id}_{\mathcal A}(a,a')=\mathcal A(a,a').
$$

## 25.2 Enriched Coend Composition

**Definition 25.4.** Given

$$
M:\mathcal A\nrightarrow\mathcal B,\qquad
N:\mathcal B\nrightarrow\mathcal C,
$$

define the composite $N\circ M:\mathcal A\nrightarrow\mathcal C$ by the enriched coend

$$
(N\circ M)(a,c)=
\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
$$

**External Theorem 25.5.** Under these hypotheses, small $\mathcal V$-enriched categories, $\mathcal V$-profunctors, and enriched natural transformations form a bicategory $\mathbf{Prof}_{\mathcal V}$. Enriched co-Yoneda gives the unit laws, and Fubini for enriched coends gives associativity.

**Proposition 25.6.** The enriched identity profunctor is a unit for the composition of Definition 25.4.

**Proof.** The left unit at $(a,b)$ is

$$
\int^{a'\in\mathcal A}\mathcal A(a,a')\otimes M(a',b).
$$

By enriched co-Yoneda, this object is naturally isomorphic to $M(a,b)$. For the right unit, similarly,

$$
\int^{b'\in\mathcal B}M(a,b')\otimes\mathcal B(b',b)\cong M(a,b).
$$

These isomorphisms are compatible with enriched natural transformations and give the unit laws. $\square$

## 25.3 Equipments, Companions, and Conjoints

**Definition 25.7.** An equipment is a double category with vertical morphisms, horizontal morphisms, and quadrilateral cells. Horizontal composition may satisfy the associative and unit laws via coherent isomorphisms, so horizontal morphisms and cells with identity vertical sides form a bicategory. An equipment further requires each vertical morphism $f:A\to B$ to have a companion $f_*:A\nrightarrow B$ and a conjoint $f^*:B\nrightarrow A$ with binding cells satisfying the unit relations. They give an adjunction $f_*\dashv f^*$ in the horizontal bicategory. [Shulman, Framed bicategories and monoidal fibrations, §4 and Appendix A](https://arxiv.org/abs/0706.1286)

In the equipment $\mathbf{Prof}$, the companion and conjoint of an ordinary functor $F:\mathcal C\to\mathcal D$ are precisely the profunctors from Chapter 24,

$$
F_*(c,d)=\mathcal D(Fc,d),\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

**Proposition 25.8.** In $\mathbf{Prof}_{\mathcal V}$, an enriched functor $F:\mathcal A\to\mathcal B$ has companion and conjoint

$$
F_*(a,b)=\mathcal B(Fa,b),\qquad
F^*(b,a)=\mathcal B(b,Fa).
$$

**Proof.** The construction is the same as in Proposition 24.7. The unit comes from the structure morphism of the enriched functor on Hom objects,

$$
\mathcal A(a,a')\to\mathcal B(Fa,Fa')
$$

The counit comes from the enriched composition in $\mathcal B$,

$$
\mathcal B(b,Fa)\otimes\mathcal B(Fa,b')\to\mathcal B(b,b')
$$

via the universal property of the coend. The triangle identities reduce to the enriched associative and unit laws. $\square$

## 25.4 Double Cells and Squares

**Definition 25.9.** In an equipment, a double cell has the form

$$
\begin{matrix}
A&\xRightarrow{M}&B\\
f\downarrow&&\downarrow g\\
A'&\xRightarrow{N}&B'
\end{matrix}
$$

With the convention of this book it can be represented by $M\to g^*Nf_*$, or by $g_*M\to Nf_*$ using $g_*\dashv g^*$.

In $\mathbf{Prof}$, such a double cell is the natural transformation

$$
M(a,b)\to N(fa,gb).
$$

**Example 25.10.** Suppose we have a naturality square of ordinary categories

$$
\begin{matrix}
\mathcal A&\xrightarrow{F}&\mathcal B\\
u\downarrow&&\downarrow v\\
\mathcal A'&\xrightarrow{G}&\mathcal B',
\end{matrix}
$$

and a natural transformation $\alpha:Gu\Rightarrow vF$. Then $\alpha$ induces a double cell of profunctors

$$
F_*\to v^*G_*u_*.
$$

Its component on objects is the map

$$
\mathcal B(Fa,b)\to\mathcal B'(Gu(a),v(b))
$$

given by $\varphi\mapsto v(\varphi)\circ\alpha_a$.

## 25.5 Exact Squares and the Beck–Chevalley Condition

**Definition 25.11.** A Beck–Chevalley condition refers to a specified mate. In $\mathbf{Prof}$, the naturality square of Example 25.10 is exact if its two-sided mate

$$
F_*u^*\longrightarrow v^*G_*
$$

is an isomorphism. Starting from the cell $F_*\to v^*G_*u_*$, compose on the right with $u^*$ and then apply the counit $u_*u^*\to\operatorname{id}_{\mathcal A'}$. The component is given on representatives by the map

$$
[r:a'\to ua,\ s:Fa\to b]
\longmapsto v(s)\circ\alpha_a\circ G(r)
$$

which takes values in $\mathcal B'(Ga',vb)$. Naturality ensures that the formula respects the balancing relations of the coend.

**Example 25.12.** Consider a pullback square

$$
\begin{matrix}
X'&\xrightarrow{g'}&X\\
f'\downarrow&&\downarrow f\\
Y'&\xrightarrow{g}&Y.
\end{matrix}
$$

If the pullback functors have right adjoints $f^*\dashv f_*$ and $f'^*\dashv f'_*$, the natural isomorphism comparing the two composites of pullback functors induces the right pushforward comparison

$$
g^*f_*\to f'_*g'^*.
$$

Right pushforward base change holds for the square when this comparison is an isomorphism. If the left adjoints $f_!\dashv f^*$ and $f'_!\dashv f'^*$ also exist, the same comparison of pullback functors gives $f'_!g'^*\to g^*f_!$. The example below in sets uses the left pushforward version.

**Proposition 25.13.** For the pullback square of sets in Example 25.12, write $\Sigma_f\dashv f^*$ and $\Sigma_{f'}\dashv f'^*$ for the dependent-sum adjunctions in the slice categories. The canonical left base-change comparison $\Sigma_{f'}g'^*\to g^*\Sigma_f$ is a natural isomorphism.

**Proof.** For $p:E\to X$, the functor $\Sigma_f$ replaces the structure map with $fp:E\to Y$. Writing $X'$ as $Y'\times_YX$, the source and target of the comparison are the sets $X'\times_X E$ and $Y'\times_Y E$ over $Y'$, respectively. The comparison uses the unit of $\Sigma_f\dashv f^*$ and the counit of $\Sigma_{f'}\dashv f'^*$. The unit sends $e$ to $(p(e),e)$. Rewrite the middle term using $g'^* f^*\cong f'^*g^*$ and then apply the counit to drop the $X'$ coordinate. The resulting map is

$$
((y',x),e)\longmapsto(y',e).
$$

The pullback condition gives $x=p(e)$, so the inverse map is $(y',e)\mapsto((y',p(e)),e)$. Both formulas respect the structure maps to $Y'$ and the morphisms of $E$. $\square$

## 25.6 Indexed Categories and Cartesian Fibrations

**Definition 25.14.** An indexed category is a pseudofunctor

$$
\mathcal F:B^{op}\to\mathbf{Cat}.
$$

sending $b\in B$ to the fiber category $\mathcal F(b)$ and an arrow $\alpha:b\to c$ to the reindexing functor

$$
\alpha^*:\mathcal F(c)\to\mathcal F(b).
$$

**Proposition 25.15.** An ordinary Grothendieck fibration $p:E\to B$ corresponds to an indexed category $B^{op}\to\mathbf{Cat}$ up to pseudonatural equivalence.

**Proof.** Starting with an indexed category, apply the ordinary Grothendieck construction from Chapter 19. For composition, insert the pseudofunctor's composition constraint between $\alpha^*\beta^*z$ and $(\beta\alpha)^*z$. The identity uses the identity constraint. Pseudofunctor coherence gives associativity and the identity laws. The standard lift uses an identity morphism in the fiber.

Conversely, given $p:E\to B$, choose a Cartesian lift $\alpha^*y\to y$ for $\alpha:b\to c$ and $y\in E_c$. Pull back a morphism of $E_c$ by uniquely factoring it along the lift of its target. Uniqueness gives functoriality. Comparing the chosen lift for $(\beta\alpha)^*$ with the composite of the two chosen lifts gives the pseudofunctor's composition isomorphism. The two comparisons for triple composition are compatible with the same Cartesian lift, so uniqueness of factorization makes them equal. The identity verification is analogous. The morphisms between fibers in the reconstructed category correspond to morphisms in $E$ by composition of a fiber factor with the chosen lift. Changing the choices of lift gives natural isomorphisms, so the indexed category is determined up to pseudonatural equivalence. $\square$

**Remark 25.16.** Cartesian fibrations and straightening in Chapter 19 are the $\infty$-categorical version of Proposition 25.15. Equipments also let us use profunctors as horizontal morphisms between fibers alongside functors.

## 25.7 Higher Equipments and Morita Theory

**External Theorem 25.17.** Small $\infty$-categories, functors, and space-valued profunctors form an $\infty$-equipment. The functors are vertical morphisms, and the space-valued profunctors are horizontal morphisms. With the variance of the preceding chapter, use the horizontal opposite. In an $\infty$-cosmos, modules with groupoidal fibers similarly form a virtual equipment. [Ruit, Formal category theory in $\infty$-equipments I, §3–5](https://arxiv.org/abs/2308.03583) [Riehl–Verity, Kan extensions and the calculus of modules for $\infty$-categories](https://arxiv.org/abs/1507.01460)

These models allow taking mates of comparison morphisms for composition in higher categories. The Morita calculations of Chapter 22 likewise use relative tensor products as horizontal composition of bimodules.

## 25.8 The Mate Correspondence and Low-Dimensional Exact Squares

**Definition 25.18.** Let $L:\mathcal C\rightleftarrows\mathcal D:R$ and $L':\mathcal C'\rightleftarrows\mathcal D':R'$ be adjunctions and let $A:\mathcal C'\to\mathcal C$ and $B:\mathcal D'\to\mathcal D$ be functors. Given a natural transformation

$$
\alpha:L A\to B L',
$$

its right mate is the natural transformation obtained by composing with the unit $\eta$ and the counit $\varepsilon'$,

$$
AR'\xrightarrow{\eta AR'} RLAR'
\xrightarrow{R\alpha R'} RBL'R'
\xrightarrow{RB\varepsilon'} RB.
$$

Conversely, start with $\beta:AR'\to RB$ and form $LA\to LAR'L'\to LRBL'\to BL'$, using $\eta'$ in the first step and $\varepsilon$ in the last step. The triangle identities make the two constructions inverse.

**Proposition 25.19.** In $\mathbf{Prof}$, suppose a naturality square commutes strictly,

$$
\begin{matrix}
\mathcal A&\xrightarrow{F}&\mathcal B\\
u\downarrow&&\downarrow v\\
\mathcal A'&\xrightarrow{G}&\mathcal B',
\end{matrix}
$$

meaning $vF=Gu$. Then the canonical double cell from companions and conjoints,

$$
F_*\to v^*G_*u_*
$$

identifies by co-Yoneda at each $(a,b)$ with the map on Hom sets induced by $v$ on $\mathcal B(Fa,b)$. Consequently the cell is an isomorphism when $v$ is fully faithful.

**Proof.** At $(a,b)$, the source is $\mathcal B(Fa,b)$. By co-Yoneda the target simplifies to

$$
\mathcal B'(Gu(a),v(b)).
$$

The strict equality $vF=Gu$ gives the function

$$
\mathcal B(Fa,b)\to\mathcal B'(vF(a),v(b))=\mathcal B'(Gu(a),v(b)).
$$

which is precisely the double cell obtained by applying $v$ to morphisms. If the square has a natural isomorphism $Gu\cong vF$, compose this Hom map with the precomposition bijection induced by the isomorphism. Invertibility still depends on the corresponding Hom map. $\square$

For example, take $\mathcal B=[1]$ and let the other three categories be terminal, with $F$ selecting vertex $1$. The square commutes strictly, and at $b=0$ the cell is $\varnothing\to\{*\}$. The two-sided mate can fail to be invertible even when the cell is an isomorphism. Take $\mathcal A=\mathcal B=\mathcal B'=\mathbf1$ and let $\mathcal A'$ be the discrete category with objects $a_0,a_1$, with $u$ selecting $a_0$. Now $v$ is the identity, and the cell of Proposition 25.19 is an isomorphism. At $(a_1,*)$, the source of the two-sided mate has an empty factor $\mathcal A'(a_1,a_0)$ in the coend formula and is therefore empty. Its target is a singleton.

**Example 25.20.** Fix the reindexing functors and adjunctions, always taking the comparison on the same side of Example 25.12. The mate of an identity square is the identity by the triangle identity for the unit and counit. For two squares pasted horizontally or vertically, expand the comparison for the outer rectangle by definition. Expand the unit and counit of each composite adjunction into the units and counits of its factors. Naturality and the triangle identities simplify adjacent units and counits, leaving the mates of the smaller squares composed after whiskering with the relevant functors. Hence the outer comparison is invertible if both smaller comparisons are invertible.

## 25.9 From Reindexing to Right Pushforward

Chapter 28 writes the right pushforward comparison using the counit of $f^*\dashv f_*$ and the unit of $f'^*\dashv f'_*$, then tests the result on mapping spaces. As with the two-sided mate of this chapter, first specify the edges to transpose and then test the resulting comparison for invertibility. [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md)

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-25)

<div data-mb-exercise="ct-25-1">

**Exercise 25.1.** Define a $\mathcal V$-profunctor.

</div>

<div data-mb-exercise="ct-25-2">

**Exercise 25.2.** Explain what a $\mathcal V$-profunctor is when $\mathcal V=\mathbf{Ab}$.

</div>

<div data-mb-exercise="ct-25-3">

**Exercise 25.3.** Give the coend formula for composition of enriched profunctors.

</div>

<div data-mb-exercise="ct-25-4">

**Exercise 25.4.** Use enriched co-Yoneda to prove the right unit law for the enriched identity profunctor.

</div>

<div data-mb-exercise="ct-25-5">

**Exercise 25.5.** Define companions and conjoints.

</div>

<div data-mb-exercise="ct-25-6">

**Exercise 25.6.** Give $F_*$ and $F^*$ for an enriched functor $F$.

</div>

<div data-mb-exercise="ct-25-7">

**Exercise 25.7.** Explain why a double cell in $\mathbf{Prof}$ is a natural transformation.

</div>

<div data-mb-exercise="ct-25-8">

**Exercise 25.8.** Give an intuitive account of the Beck–Chevalley condition.

</div>

<div data-mb-exercise="ct-25-9">

**Exercise 25.9.** Verify the isomorphism of Proposition 25.13 in a pullback square of sets.

</div>

<div data-mb-exercise="ct-25-10">

**Exercise 25.10.** Construct the objects and morphisms of an ordinary Grothendieck fibration from an indexed category.

</div>

<div data-mb-exercise="ct-25-11">

**Exercise 25.11.** Construct the reindexing functor $\alpha^*$ from an ordinary Grothendieck fibration.

</div>

<div data-mb-exercise="ct-25-12">

**Exercise 25.12.** Compare indexed categories and Cartesian fibrations.

</div>

<div data-mb-exercise="ct-25-13">

**Exercise 25.13.** What additional data does an equipment record beyond a bicategory?

</div>

<div data-mb-exercise="ct-25-14">

**Exercise 25.14.** Explain why the language of equipments or $(\infty,2)$-equipments is natural in Morita theory.

</div>

<div data-mb-exercise="ct-25-15">

**Exercise 25.15.** Give a unit–counit composite formula taking a left mate to a right mate.

</div>

<div data-mb-exercise="ct-25-16">

**Exercise 25.16.** In the square of Proposition 25.19, compute the double cell and the two-sided mate of Definition 25.11. Use the discrete category with two objects to exhibit different invertibility behavior.

</div>

<div data-mb-exercise="ct-25-17">

**Exercise 25.17.** Explain why exact squares are closed under pasting.

</div>
