# Chapter 28 — The Six-Functor Formalism, Base Change, and the Projection Formula

In geometry, pullback, direct image, direct image with proper support, and exceptional pullback belong to a coherent system of adjunctions, base-change maps, projection formulas, localization, and duality. A six-functor formalism associates a stable closed monoidal $\infty$-category $\mathcal D(X)$ to each geometric object $X$ and provides, for a morphism $f:X\to Y$,

$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes_X-,\quad \underline{\operatorname{Hom}}_X(-,-).
$$

The organizing principle is coherence among the functors. We first specify abstractly the classes of morphisms to which the operations apply. The mate correspondence then explains base change, the closed structure determines the type of the projection formula, and localization triangles and Verdier duality fit into the same setting. Examples from sheaves, étale sheaves, motivic sheaves, $D$-modules, and quasi-coherent sheaves use the hypotheses of their respective sources.

The chapter combines adjunctions, closed monoidal structures, Kan extensions, topoi, Cartesian fibrations, presentable stable $\infty$-categories, Beck–Chevalley conditions, and dg enhancements. Each formula indicates the kind of square, any properness or smoothness assumptions, and whether the operation is $*$ or $!$, so it can be applied under the hypotheses of its own geometric theory.

## 28.1 Abstract Data of a Six-Functor Formalism

**Definition 28.1.** Let $\mathcal B$ be an $\infty$-category with pullbacks, called the base category. A stable coefficient system is a contravariant functor

$$
\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}})
$$

Here $\operatorname{Pr}^L_{\operatorname{st}}$ denotes the $\infty$-category of stable presentable $\infty$-categories and small-colimit-preserving exact functors, and $\operatorname{CAlg}$ denotes commutative algebra objects in the closed symmetric monoidal structure.

For $X\in\mathcal B$, write $\mathcal D(X)$. For $f:X\to Y$, write

$$
f^*:\mathcal D(Y)\to\mathcal D(X).
$$

**Definition 28.2.** If each $f^*$ preserves small colimits, the adjoint functor theorem for presentable categories gives a right adjoint

$$
f^*:\mathcal D(Y)\rightleftarrows\mathcal D(X):f_*.
$$

call $f_*$ the direct image, or ordinary pushforward.

**Definition 28.3.** A six-functor formalism specifies the following additional data on a stable coefficient system.

1. For appropriate morphisms $f:X\to Y$, the left adjoint
   $$
   f_!:\mathcal D(X)\rightleftarrows\mathcal D(Y):f^!;
   $$
2. The closed monoidal structure in each $\mathcal D(X)$,
   $$
   -\otimes_X-,\qquad \underline{\operatorname{Hom}}_X(-,-);
   $$
3. Beck–Chevalley equivalences for Cartesian squares
   $$
   \begin{array}{c}
   X'\xrightarrow{g'}X\\
   \downarrow f'\quad\downarrow f\\
   Y'\xrightarrow{g}Y
   \end{array}
   $$
   of this form.
4. The projection formula and coherence for units, composition, and localization.

**Remark 28.4.** In concrete geometric settings, the existence of $f_!$ and $f^!$ and the validity of base change and the projection formula are substantial theorems proved for each theory.

## 28.2 Adjunctions and Basic Relations between Functors

**Proposition 28.5.** If $f^*$ is strong symmetric monoidal, its structure comparisons give natural equivalences

$$
f^*\mathbb 1_Y\simeq\mathbb 1_X,\qquad
f^*(A\otimes_YB)\simeq f^*A\otimes_Xf^*B.
$$

**Proof.** These two comparisons are the unit and binary tensor constraints of the strong symmetric monoidal structure. They are equivalences and satisfy monoidal coherence. $\square$

**Proposition 28.6.** Suppose $f^*\dashv f_*$ and assume that $f^*$ is strong symmetric monoidal. For each $A\in\mathcal D(Y)$ and $B\in\mathcal D(X)$, there is a natural equivalence

$$
f_*\,\underline{\operatorname{Hom}}_X(f^*A,B)\simeq
\underline{\operatorname{Hom}}_Y(A,f_*B).
$$

**Proof.** For any $C\in\mathcal D(Y)$, the closed structure and adjunction give a chain of natural equivalences

$$
\operatorname{Map}_Y(C,f_*\underline{\operatorname{Hom}}_X(f^*A,B))
\simeq
\operatorname{Map}_X(f^*C,\underline{\operatorname{Hom}}_X(f^*A,B))
$$

$$
\simeq
\operatorname{Map}_X(f^*C\otimes f^*A,B)
\simeq
\operatorname{Map}_X(f^*(C\otimes A),B)
\simeq
\operatorname{Map}_Y(C\otimes A,f_*B)
$$

$$
\simeq
\operatorname{Map}_Y(C,\underline{\operatorname{Hom}}_Y(A,f_*B)).
$$

The mapping spaces from the test object $C$ to the two objects are naturally equivalent. Yoneda gives the equivalence of objects. $\square$

## 28.3 Base Change

**Definition 28.7.** For a Cartesian square

$$
\begin{array}{c}
X'\xrightarrow{g'}X\\
\downarrow f'\quad\downarrow f\\
Y'\xrightarrow{g}Y
\end{array}
$$

the ordinary base-change morphism is

$$
g^*f_*\to f'_*g'^*.
$$

The exceptional base-change morphism is

$$
g^*f_!\to f'_!g'^*.
$$

The square satisfies ordinary or exceptional base change when the corresponding morphism is an equivalence.

**Proposition 28.8.** The ordinary base-change morphism is constructed naturally from adjunction units and counits.

**Proof.** Start with $g^*f_*$ and insert the adjunction unit $\operatorname{id}\to f'_*f'^*$ to obtain

$$
g^*f_*\to f'_*f'^*g^*f_*.
$$

The Cartesian square gives a coherent equivalence $f'^*g^*\simeq g'^*f^*$. Hence we obtain

$$
g^*f_*\to f'_*g'^*f^*f_*.
$$

Then use the counit $f^*f_*\to\operatorname{id}$ to obtain

$$
g^*f_*\to f'_*g'^*.
$$

Naturality follows from the unit, the counit, and pseudofunctorial coherence. $\square$

**Remark 28.9.** Exceptional base change uses an exchange transformation specified separately by the six-functor formalism,

$$
g^*f_!\longrightarrow f'_!g'^*
$$

together with its compatibility with composition, units, and mates. Taking the right adjoints of both composite functors reverses the direction of the comparison and gives $g'_*f'^!\to f^!g_*$. In concrete sheaf theories, compactifications or support conditions can construct the exchange transformation, and further arguments prove its invertibility on specified squares.

**External Theorem 28.10 (Two standard base-change theorems).** Let $f$ be a proper map of locally compact Hausdorff spaces and let $g$ be any continuous base change between locally compact Hausdorff spaces. For bounded-below complexes of abelian sheaves, the comparison of Proposition 28.8 gives

$$
g^*Rf_*\simeq Rf'_*g'^*.
$$

Here $g^*,g'^*$ denote inverse image of sheaves. For the étale sites of schemes, if $f$ is proper, the corresponding equivalence holds for torsion abelian sheaves and for bounded-below complexes with torsion cohomology sheaves. The version for complexes follows from base change of the higher direct images and the bounded-below hypercohomology spectral sequence. [Stacks Project, Topological and étale proper base change](https://stacks.math.columbia.edu/tag/09V4) [Étale Theorem 59.91.11](https://stacks.math.columbia.edu/tag/095T)

## 28.4 The Projection Formula

**Definition 28.11.** For $f:X\to Y$, the projection formula says that the natural map

$$
f_!(A\otimes_X f^*B)\to f_!A\otimes_Y B
$$

is an equivalence. For the ordinary pushforward $f_*$, the comparison constructed directly from the adjunction goes in the direction

$$
f_*A\otimes_Y B\longrightarrow f_*(A\otimes_X f^*B).
$$

The last comparison corresponds to expressing $f^*(f_*A\otimes_Y B)$ as $f^*f_*A\otimes_X f^*B$ and then applying the counit of $f^*\dashv f_*$. If $B$ is dualizable, strong symmetric monoidality of $f^*$ preserves the dual of $B$. The comparison of Proposition 28.6 applied to $B^\vee$ then gives invertibility of this projection comparison.

**Proposition 28.12.** Suppose $f_!$ has a $\mathcal D(Y)$-linear structure and take the projection comparison to be the map specified by that structure. Then the projection formula holds. Here $\mathcal D(X)$ is a $\mathcal D(Y)$-module category via $f^*$.

**Proof.** $\mathcal D(Y)$-linearity means that for $A\in\mathcal D(X)$ and $B\in\mathcal D(Y)$ the structural equivalence

$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB
$$

is part of the module functor structure. It is compatible with tensor associativity and units in $\mathcal D(Y)$ and is precisely the projection formula. $\square$

**Proposition 28.13.** If the projection formula holds for $f$ and $g$, then it holds for $gf$ under the six-functor composition coherence for $gf$.

**Proof.** Let $f:X\to Y$ and $g:Y\to Z$. For $A\in\mathcal D(X)$ and $C\in\mathcal D(Z)$,

$$
(gf)_!(A\otimes f^*g^*C)\simeq
g_!f_!(A\otimes f^*g^*C).
$$

Apply the projection formula for $f$ to obtain

$$
g_!(f_!A\otimes g^*C).
$$

Then apply the projection formula for $g$ to obtain

$$
g_!f_!A\otimes C\simeq (gf)_!A\otimes C.
$$

The six-functor composition coherence makes the equivalences natural. $\square$

## 28.5 Proper Pushforward, Open Extension, and Localization

**Definition 28.14.** If the base category has a specified class of proper morphisms, a six-functor formalism typically requires a natural equivalence for proper $f$,

$$
f_!\simeq f_*.
$$

called proper pushforward compatibility.

**Proposition 28.15.** Suppose $f,f'$ are proper, and that the two proper identifications $f_!\simeq f_*$ and $f'_!\simeq f'_*$ identify the given exceptional base-change comparison with the ordinary comparison of Proposition 28.8. If the exceptional comparison is invertible, then so is the ordinary comparison.

**Proof.** Under these two compatible proper identifications, the exceptional base-change equivalence

$$
g^*f_!\simeq f'_!g'^*
$$

is identified with

$$
g^*f_*\simeq f'_*g'^*.
$$

$\square$

**Definition 28.16.** For an open embedding $j:U\hookrightarrow X$, the functor $j_!$ is extension by zero. For a closed embedding $i:Z\hookrightarrow X$, the functor $i_*$ is usually pushforward with closed support.

**External Theorem 28.17 (Recollement localization).** In classical sheaf-theoretic six-functor formalisms, if $j:U\hookrightarrow X$ is an open embedding and $i:Z\hookrightarrow X$ its closed complement, there is a natural cofiber sequence

$$
j_!j^*K\to K\to i_*i^*K
$$

and its dual form,

$$
i_*i^!K\to K\to j_*j^*K.
$$

These sequences form a recollement structure.

**Proposition 28.18.** If the recollement sequences hold, then $K\simeq0$ if and only if $j^*K\simeq0$ and $i^*K\simeq0$.

**Proof.** If $K\simeq0$, then $j^*K\simeq0$ and $i^*K\simeq0$ because the functors preserve zero objects. Conversely, if $j^*K\simeq0$ and $i^*K\simeq0$, the cofiber sequence

$$
j_!j^*K\to K\to i_*i^*K
$$

has zero at both ends, so the middle term $K$ is zero. $\square$

## 28.6 Verdier Duality and Exceptional Pullback

**Definition 28.19.** If $p_X:X\to *$ is the structure map to the terminal object, define the dualizing object

$$
\omega_X=p_X^!\mathbb 1_*.
$$

The Verdier duality functor is

$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X).
$$

**Proposition 28.20.** If $K$ is dualizable in $\mathcal D(X)$, then for every $L$ the natural map given by evaluation,

$$
\mathbb D_X(K)\otimes_X L\to\underline{\operatorname{Hom}}_X(K,L\otimes_X\omega_X)
$$

is an equivalence, and $\mathbb D_X(K)\simeq K^\vee\otimes_X\omega_X$.

**Proof.** Dualizability of $K$ means that

$$
\underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM
$$

naturally for all $M$. Taking $M=\omega_X$ gives

$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)\simeq K^\vee\otimes_X\omega_X.
$$

Under this identification the given map is $(K^\vee\otimes_X\omega_X)\otimes_XL\simeq K^\vee\otimes_X(L\otimes_X\omega_X)$, which is invertible by associativity and symmetry of the tensor product. $\square$

**External Theorem 28.21 (Verdier duality formulas).** In a sheaf-theoretic six-functor formalism, suppose the relevant $f_!\dashv f^!$ and exceptional pullbacks along structure maps exist. Assume the projection formula for exceptional pushforward and composition coherence $p_X^!\simeq f^!p_Y^!$. For $K\in\mathcal D(Y)$ and $A\in\mathcal D(X)$ there are natural equivalences

$$
f^!\mathbb D_Y(K)\simeq \mathbb D_X(f^*K),
$$

and

$$
\mathbb D_Y f_!A\simeq f_*\mathbb D_XA.
$$

For the first formula, take a test object $T\in\mathcal D(X)$. Use $f_!\dashv f^!$, the closed structure, the projection formula, and $f^!\omega_Y\simeq\omega_X$ to obtain

$$
\begin{aligned}
\operatorname{Map}_X(T,f^!\mathbb D_YK)
&\simeq \operatorname{Map}_Y(f_!T\otimes_Y K,\omega_Y)\\
&\simeq \operatorname{Map}_Y(f_!(T\otimes_X f^*K),\omega_Y)\\
&\simeq \operatorname{Map}_X(T\otimes_X f^*K,\omega_X)\\
&\simeq \operatorname{Map}_X(T,\mathbb D_X f^*K).
\end{aligned}
$$

For the second formula, take $S\in\mathcal D(Y)$. Applying the closed structure, the projection formula, and $f_!\dashv f^!$ in succession converts $\operatorname{Map}_Y(S,\mathbb D_Y f_!A)$ into $\operatorname{Map}_X(f^*S\otimes_X A,\omega_X)$. The closed structure and $f^*\dashv f_*$ then give $\operatorname{Map}_Y(S,f_*\mathbb D_XA)$. Both calculations are natural in the test object, so Yoneda gives the equivalences. When $f$ is proper and $f_!\simeq f_*$, the left-hand side of the second formula can also be written $\mathbb D_Y f_*A$. Using $\mathbb D_X$ as a contravariant equivalence requires the biduality theorem of the theory, with its finiteness assumptions. [Scholze, Six-Functor Formalisms, Lecture I](https://ncatlab.org/nlab/files/Scholze-SixOperations.pdf#page=9)

## 28.7 Testing Ordinary Base Change on Mapping Spaces

**Proposition 28.22.** Fix the square of Definition 28.7 and $A\in\mathcal D(X)$. The ordinary base-change comparison at $A$ is an equivalence if and only if for every $B\in\mathcal D(Y')$ the map of mapping spaces

$$
\operatorname{Map}_{Y'}(B,g^*f_*A)
\longrightarrow
\operatorname{Map}_{X'}(f'^*B,g'^*A)
$$

is an equivalence. It sends $u:B\to g^*f_*A$ to the composite

$$
f'^*B\xrightarrow{f'^*u}f'^*g^*f_*A
\simeq g'^* f^*f_*A\xrightarrow{g'^*\varepsilon_A}g'^*A,
$$

where $\varepsilon$ is the counit of $f^*\dashv f_*$.

**Proof.** Apply $\operatorname{Map}_{Y'}(B,-)$ to the comparison of Proposition 28.8 and then use $f'^*\dashv f'_*$ on the target. The triangle identity cancels the inserted unit of Proposition 28.8 under this adjunction correspondence and gives the stated composite. The higher Yoneda lemma detects invertibility by testing against every $B$. $\square$

**Remark 28.23.** The two comparisons of Example 25.12 are mates of the same reindexing square. Proposition 25.13 computes the canonical dependent-sum comparison, and Proposition 28.22 tests the right-pushforward comparison. For exceptional pushforward, the concrete theory supplies the comparison and its invertibility hypotheses, as in Remark 28.9.

## 28.8 Low-Dimensional Coherence Checks

**Proposition 28.24.** For an identity morphism $\operatorname{id}_X:X\to X$, the six-functor operations

$$
\operatorname{id}_X^*,\quad \operatorname{id}_{X*},\quad \operatorname{id}_{X!},\quad \operatorname{id}_X^!
$$

are compatible with the identity functor. The corresponding base-change maps and projection formulas become identity comparisons.

**Proof.** A stable coefficient system is a contravariant functor, so it sends identities to identities. When the additional operations $f_!,f^!$ are coherent under composition, the identity morphism also has the identity functor as its left and right adjoints. In the all-identity square, the unit–counit composite in Proposition 28.8 is the adjunction triangle identity. The projection formula becomes

$$
A\otimes_XB\simeq A\otimes_XB.
$$

$\square$

**Proposition 28.25.** If $f:X\to Y$ and $g:Y\to Z$ satisfy proper pushforward compatibility, then their composite $gf$ does also.

**Proof.** Proper compatibility gives $f_!\simeq f_*$ and $g_!\simeq g_*$. By six-functor composition coherence,

$$
(gf)_!\simeq g_!f_!,\qquad (gf)_*\simeq g_*f_*.
$$

Substituting the first two equivalences gives

$$
(gf)_!\simeq g_!f_!\simeq g_*f_*\simeq(gf)_*.
$$

$\square$

**Proposition 28.26.** Suppose the recollement sequence

$$
j_!j^*K\to K\to i_*i^*K
$$

holds. Then $\ker(j^*)$ is generated by the essential image of the closed part. Indeed, if $j^*K\simeq0$, then $K\simeq i_*i^*K$.

**Proof.** In the cofiber sequence, $j^*K\simeq0$ implies that the first term satisfies $j_!j^*K\simeq0$. Thus the cofiber sequence becomes

$$
0\to K\to i_*i^*K,
$$

and stability implies $K\simeq i_*i^*K$. $\square$

## 28.9 Coherence of the Six Operations

A six-functor formalism consists of an indexed system of stable closed monoidal presentable $\infty$-categories, adjunctions, base change, the projection formula, proper compatibility, recollement, and Verdier duality. It connects local-to-global principles for topoi and sheaves with stable homotopy theory, Morita theory, and higher base change. Existence of the six operations in a concrete geometric theory is a substantial external theorem. The abstract structure and coherence relations developed here specify what can be checked once those operations are given.

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-28)

<div data-mb-exercise="ct-28-1">

**Exercise 28.1.** Define a stable coefficient system $\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}})$.

</div>

<div data-mb-exercise="ct-28-2">

**Exercise 28.2.** Explain why $f^*$ has a right adjoint $f_*$ when it preserves small colimits.

</div>

<div data-mb-exercise="ct-28-3">

**Exercise 28.3.** List the six operations of the formalism.

</div>

<div data-mb-exercise="ct-28-4">

**Exercise 28.4.** Prove that a strong symmetric monoidal functor $f^*$ preserves the unit object and the tensor product.

</div>

<div data-mb-exercise="ct-28-5">

**Exercise 28.5.** Construct the ordinary base-change map $g^*f_*\to f'_*g'^*$.

</div>

<div data-mb-exercise="ct-28-6">

**Exercise 28.6.** Give the right mate of the exceptional base-change comparison $g^*f_!\to f'_!g'^*$ and check its direction.

</div>

<div data-mb-exercise="ct-28-7">

**Exercise 28.7.** State the projection formula.

</div>

<div data-mb-exercise="ct-28-8">

**Exercise 28.8.** Prove that the projection formula holds when $f_!$ is $\mathcal D(Y)$-linear.

</div>

<div data-mb-exercise="ct-28-9">

**Exercise 28.9.** Prove that the projection formula is closed under composition.

</div>

<div data-mb-exercise="ct-28-10">

**Exercise 28.10.** When the proper identifications agree with the base-change comparisons, explain how exceptional base change yields ordinary base change.

</div>

<div data-mb-exercise="ct-28-11">

**Exercise 28.11.** For an open–closed decomposition $U\hookrightarrow X\hookleftarrow Z$, write the two recollement cofiber sequences.

</div>

<div data-mb-exercise="ct-28-12">

**Exercise 28.12.** Use recollement to prove that $j^*$ and $i^*$ are jointly conservative.

</div>

<div data-mb-exercise="ct-28-13">

**Exercise 28.13.** Define the dualizing object and the Verdier duality functor.

</div>

<div data-mb-exercise="ct-28-14">

**Exercise 28.14.** If $K$ is dualizable, prove $\mathbb D_X(K)\simeq K^\vee\otimes\omega_X$.

</div>

<div data-mb-exercise="ct-28-15">

**Exercise 28.15.** Identify the square whose mate gives ordinary right-pushforward base change and give the mapping-space test for invertibility at $A\in\mathcal D(X)$. What data supply the comparison for exceptional pushforward?

</div>

<div data-mb-exercise="ct-28-16">

**Exercise 28.16.** Check that the projection formula for an identity morphism becomes the identity isomorphism.

</div>

<div data-mb-exercise="ct-28-17">

**Exercise 28.17.** Prove that proper pushforward compatibility is closed under composition.

</div>

<div data-mb-exercise="ct-28-18">

**Exercise 28.18.** If $j^*K=0$, use recollement to prove $K\simeq i_*i^*K$.

</div>
