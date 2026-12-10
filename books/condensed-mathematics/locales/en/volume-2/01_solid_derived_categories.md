# Chapter 1. The Solid Derived Category

Volume I uses the map $\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ to test a single condensed abelian group for solidity. Applying this criterion term by term to a complex is not invariant under quasi-isomorphism and does not directly give a derived tensor product. The derived criterion depends only on the cofiber of the map. Write $K_S$ for this cofiber. A complex $C$ is solid exactly when $R\operatorname{Hom}(K_S,C)\simeq0$. Right orthogonality turns the extension problem for objects into a localization problem in a stable category.

We use the free solid objects of Volume I, Chapter 12, the Nöbeling calculation of Appendix F, and the derived tools of Appendix G. Throughout we work at a fixed $\kappa$-level in the unbounded derived $\infty$-category. We prove formal consequences such as the cofiber criterion and take the existence of the solidification reflection as an external input. Finite and infinite profinite examples show why an infinite test object is needed to see a strict difference between ordinary free objects and free solid objects.

## 1.0 Categories and Types of Hom

We adopt the fixed $\kappa$-level of Volume I, Appendix A, so $\mathbf{CondAb}=\mathbf{CondAb}_\kappa$ and all profinite test objects lie in $\mathbf{ProFin}_\kappa$. The notation $D(\mathbf{CondAb})$ refers to the stable $\infty$-categorical enhancement of the **unbounded** derived category. A distinguished triangle belongs to its homotopy category.

For $M,C\in D(\mathbf{CondAb})$, the derived Hom complex $R\operatorname{Hom}(M,C)$ takes values in $D(\mathbf{Ab}_{\mathcal U})$. The internal condensed Hom is $R\underline{\operatorname{Hom}}(M,C)$. In the former notation, “$\simeq0$” means that the complex is zero in the derived category. We use the cohomological shift convention $H^i(C[n])=H^{i+n}(C)$. For a map $P\to Q$, we use the cofiber in the stable enhancement to represent the triangle
$P\to Q\to\operatorname{cofib}(P\to Q)\to P[1]$.

## 1.1 Solid Complexes

Let $C\in D(\mathbf{CondAb})$.

**Definition 1.1.** Suppose that for every $S\in\mathbf{ProFin}_\kappa$ the natural map

$$
R\operatorname{Hom}(\mathbb Z^\square[S],C)
\longrightarrow
R\operatorname{Hom}(\mathbb Z[\underline S],C)
$$

is an isomorphism. Then $C$ is called a solid complex.

The right-hand side can be written as

$$
R\Gamma(S,C).
$$

The free-object adjunction $\operatorname{Hom}(\mathbb Z[\underline S],M)\cong M(S)$ gives this notation. For extremally disconnected $S$, taking sections is exact, so $R\Gamma(S,C)$ can be computed by taking sections over $S$ term by term. For general $S$, $R\Gamma(S,C)$ means derived sections. Definition 1.1 asks that restriction along the Dirac map identify the extension problem with these derived sections in all degrees.
[Projective free objects in Volume I](../volume-1/07_free_objects_and_projectives.md)

## 1.2 The Solid Derived Category

**Definition 1.2.** The solid derived category is denoted by

$$
D_{\square}(\mathbb Z)
\subset D(\mathbf{CondAb}),
$$

and is the full subcategory of solid complexes.

**Proposition 1.3.** If $C\simeq C'$ are isomorphic in $D(\mathbf{CondAb})$, then $C$ is solid if and only if $C'$ is solid.

**Proof.** Definition 1.1 uses only $R\operatorname{Hom}$ and an isomorphism condition in the derived category. Isomorphic objects yield naturally isomorphic Hom complexes, so the solid condition is preserved. ∎

## 1.3 The Localization Perspective

For each profinite set $S$ there is a natural map

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S].
$$

Write its cone as

$$
K_S=\operatorname{Cone}(\mathbb Z[\underline S]\to\mathbb Z^\square[S]).
$$

**Proposition 1.4.** A complex $C$ is solid if and only if for every profinite $S$,

$$
R\operatorname{Hom}(K_S,C)\simeq0.
$$

**Proof.** To the triangle

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]\to K_S\to
$$

apply $R\operatorname{Hom}(-,C)$ to obtain the triangle

$$
R\operatorname{Hom}(K_S,C)\to
R\operatorname{Hom}(\mathbb Z^\square[S],C)\to
R\operatorname{Hom}(\mathbb Z[\underline S],C)\to.
$$

The middle arrow is an isomorphism exactly when the first term vanishes. ∎

In terms of mapping spaces, the solid complexes are the objects local with respect to the following maps and all their integer shifts.

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]
$$

Equivalently, use mapping spectra and test only the unshifted maps. The next section identifies the reflection.

## 1.4 solidification

**External Input Theorem 1.5 (Derived identification of solid complexes, Scholze).** The inclusion

$$
D_{\square}(\mathbb Z)\hookrightarrow D(\mathbf{CondAb})
$$

has a left adjoint

$$
L^\square:D(\mathbf{CondAb})\to D_{\square}(\mathbb Z).
$$

and $L^\square$ is the reflective Bousfield localization that makes all the maps

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]
$$

equivalences. For every solid object $C$ the natural map

$$
R\operatorname{Hom}(L^\square M,C)\to R\operatorname{Hom}(M,C)
$$

is an equivalence.

More precisely, the natural functor

$$
D(\mathbf{Solid})\longrightarrow D(\mathbf{CondAb})
$$

is fully faithful, and its essential image consists exactly of the solid complexes of Definition 1.1. The functor $L^\square$ is the total left derived functor of solidification $(-)^\square$ on the heart.

**Source and scope.** This is S26, Theorem 5.8(ii). Upgrading the ordinary Hom criterion to the internal $R\underline{\operatorname{Hom}}$ criterion also uses S26, Corollary 6.1(iv). The decomposition and the measure calculations in Theorem 5.8 are external inputs. We use only the claims about the essential image, the adjunction, and the derived functor stated here.

**Definition 1.6.** The object $L^\square C$ is the derived solidification of $C$.

If $M$ is a condensed abelian group, the object $M^\square$ of Volume I is its solidification on the heart. The total left derivation statement of Theorem 1.5 gives a natural isomorphism $H^0(L^\square(M[0]))\cong M^\square$. Vanishing of other left derived homology groups would require a separate result on amplitude or exactness.

## 1.5 Generators of the Solid Objects

Volume I, Appendix F, proves that for every profinite set $S$ there is a set $I$ such that

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}.
$$

Thus solid theory can be tested on products of the form

$$
P_I=\prod_I\underline{\mathbb Z}
$$


**External Input Theorem 1.7 (Solid generators, Scholze).** For every set $I$ satisfying $|I|<\kappa$, the object

$$
P_I=\prod_I\underline{\mathbb Z}
$$

is compact projective in $\mathbf{Solid}$. These objects form a generating family, and every compact projective solid object is isomorphic to some $P_I$. Accordingly, the compact objects of $D_\square(\mathbb Z)$ are precisely those represented by bounded complexes of these $P_I$.

**Source and scope.** The statements on the heart are from S26, Theorem 5.8(i) and Corollary 6.1(i). The description of derived compact objects is Corollary 6.1(ii). S26 allows any small set $I$ in the large condensed category. The fixed $\kappa$-level version in this book quantifies only over $|I|<\kappa$. Results across size levels also use Appendix A.5.

**Use in this volume.** This theorem is used below to compute solid tensor products and study solid modules. Volume I explains why $P_I$ occurs. Scholze's structure theorem ensures that these objects generate the whole solid category.

## 1.6 Truncation and the Heart

**External Input Theorem 1.8 (Cohomological criterion, Scholze).** For $C\in D(\mathbf{CondAb})$, the following are equivalent.

1. $C$ solid.
2. For every $n\in\mathbb Z$, $H^n(C)$ is a solid abelian group.

The standard $t$-structure therefore restricts to $D_\square(\mathbb Z)$, and its heart is equivalent to
$\mathbf{Solid}$.

**Source and scope.** The cohomological criterion is S26, Theorem 5.8(ii). It is an external input in addition to Definition 1.1.

Thus the degree-zero cohomology of a solid complex is a solid abelian group in the sense of Volume I, and its higher cohomology objects are also solid.

## 1.7 Examples

**Example 1.9.** Let $\mathbb Z^\square[S]$ be a solid abelian group. Theorem 1.8 shows that placing it in degree $0$ gives a solid complex in the sense of Definition 1.1.

**Example 1.10.** If $P_I=\prod_I\underline{\mathbb Z}$, then $P_I$ is solid. Theorem 1.7 also gives a $\kappa$-small extremally disconnected set $S$ such that $P_I$ is a retract of some $\mathbb Z^\square[S]$. This only requires an existence statement for $S$, with the relevant $I$ chosen accordingly.

**Example 1.11 (The strict difference on an infinite test object).** Let $S=\mathbb N\cup\{\infty\}$ be the one-point compactification of the discrete set $\mathbb N$. A continuous integer-valued function is eventually constant, so

$$
C(S,\mathbb Z)
\cong
\mathbb Z\cdot1\oplus\bigoplus_{n\ge1}\mathbb Z\cdot e_n,
$$

where $e_n$ is the characteristic function of $\{n\}$. Hence

$$
\mathbb Z^\square[S]\bigl(\ast\bigr)
\cong
\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z)
\cong
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

Suppose a measure has coordinates $(m,(a_n)_{n\ge1})$. Then $m$ is its total mass and $a_n$ is the mass of the singleton $\{n\}$. On the finite quotient keeping $\{1\},\ldots,\{N\}$ and one tail block, the tail mass is $m-\sum_{n=1}^N a_n$. Splitting off the next point leaves the sum of the two new masses equal to the old tail mass. Hence any such integer coordinates give a compatible measure. The required compatibility is among finite clopen partitions. The tail mass may be unbounded as $N$ varies.

The Dirac mass $\delta_n$ has coordinates $(1,u_n)$, and $\delta_\infty$ has coordinates $(1,0)$, where $u_n=(\mathbf 1_{k=n})_{k\ge1}$. The second coordinate of a finite Dirac combination is finitely supported, so it misses, for example, $(0,(1,1,\ldots))$. Theorem 1.5 inverts this Dirac map, and Example 1.9 shows that its target is already solid. This computes the solidification of the free condensed group.

## 1.8 The Reflective Subcategory Detected by the Cones

The cofiber $K_S$ of the map expresses solidity as

$$
R\operatorname{Hom}(K_S,C)=0.
$$

The solid complexes therefore form a stable reflective subcategory cut out by right orthogonality conditions. The external input supplies its left adjoint $L^\square$. The one-point compactification also shows the condition has content. Dirac maps on finite test objects are isomorphisms, whereas an infinite $S$ allows measures of infinite support. The next chapter studies compatibility of this localization with tensor products and uses it to define rings and modules in the reflective subcategory.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-1)

<div data-mb-exercise="v2-1-1">

**Exercise 1.1.** Prove the equivalence in Proposition 1.4.

</div>

<div data-mb-exercise="v2-1-2">

**Exercise 1.2.** Explain $K_S\simeq0$ for finite discrete $S$.

</div>

<div data-mb-exercise="v2-1-3">

**Exercise 1.3.** If $C$ is solid, explain why $C[n]$ is solid as well.

</div>

<div data-mb-exercise="v2-1-4">

**Exercise 1.4.** Let $M$ be a condensed abelian group. State the universal property of $M\to L^\square M$ in the adjunction.

</div>
