# Chapter 14 — Analytic Rings

Chapter 12 used the Dirac map $\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ to decide which continuous families extend along the integer-valued measure object. For a condensed ring $A$, we must specify the allowed measure modules $\mathcal M[S]$ and the extension criterion. This chapter keeps both levels visible, the Hom condition for a single module and the condition for complexes needed for derived operations.

## 14.1 A theory of measures

Let $A$ be a condensed ring.

**Definition 14.1.** A theory of measures on $A$ consists of the following data.

1. A functor
   $$
   \mathcal M:\mathbf{ED}\to A\text{-}\mathbf{Mod},
   \qquad S\mapsto \mathcal M[S],
   $$
   where $\mathbf{ED}$ is the category of extremally disconnected compact Hausdorff spaces and $A\text{-}\mathbf{Mod}$ is the category of $A$-modules in condensed abelian groups.
2. For any finite family $(S_i)_i$, the inclusions of the summands induce an isomorphism
   $$
   \bigoplus_i\mathcal M[S_i]\xrightarrow{\sim}\mathcal M\!\left[\coprod_i S_i\right].
   $$
   Finite direct sums are also products. The empty family gives $\mathcal M[\varnothing]=0$.
3. A Dirac map natural in $S$,
   $$
   d_S:A[\underline S]\to \mathcal M[S],
   $$
   where $A[\underline S]$ is the free condensed $A$-module on $\underline S$. Equivalently, there is a natural morphism from $\underline S$ to the underlying condensed set of $\mathcal M[S]$.

**Proposition 14.1A (Dirac maps on finite spaces).** If $d_*:A\to\mathcal M[*]$ is an isomorphism, then $d_S$ is an isomorphism for every finite discrete $S$.

**Proof.** For any condensed set $X$, the cover by points gives $X(S)\cong\prod_{s\in S}X(*)$. By Yoneda, $\underline S$ is the coproduct of its points. The free module $A[\underline S]$ is the direct sum of free modules $A[\underline *]\cong A$ of the points. By Definition 14.1, $\mathcal M[S]$ is the direct sum of the corresponding measure modules. Naturality of $d_S$ along the inclusions of the summands makes $d_S$ the sum of the maps $d_*$. For the empty space both sides are zero. $\square$

When $d_*$ is an isomorphism, finite discrete spaces thus test only the point condition. Distinct extension properties of measure theories can become visible only on infinite test spaces.

## 14.2 Examples

**Example 14.2.** The $\mathbb Z^\square$-valued theory of measures is given by

$$
S\mapsto \mathbb Z^\square[S]
$$

in the notation of Chapter 12.

**Example 14.3.** For the $p$-adic integers $\mathbb Z_p$, define

$$
\mathbb Z_{p}^{\square}[S]
=
\varprojlim_i \mathbb Z_p[S_i],
\qquad S=\varprojlim_iS_i.
$$

These are $\mathbb Z_p$-valued measures on $S$, with $\mathbb Z_p$ given the $p$-adic topology. The inverse limit is taken in condensed $\underline{\mathbb Z_p}$-modules. The object $\mathbb Z_p[S_i]$ denotes the sum of finitely many copies of $\underline{\mathbb Z_p}$ indexed by the points of $S_i$. The transition maps sum along fibers.

**Example 14.4.** For a finitely generated $\mathbb Z$-algebra $A$ with the discrete topology, define

$$
A^\square[S]
=
\varprojlim_i A[S_i]
$$

on extremally disconnected $S=\varprojlim_iS_i$, with limits taken in condensed $\underline A$-modules. The global sections are $A$-valued measures given by compatible data over the finite discrete quotients. At each quotient the Dirac map sends a point to the basis element of its block. These maps are compatible and give $d_S$.

## 14.3 Analytic rings

Derive the internal Hom of Section 11.1 in the second variable and write it as $R\underline{\operatorname{Hom}}_A(M,C)$. This is a complex of condensed abelian groups. Its evaluation on an extremally disconnected test object $T$ is computed by ordinary derived Hom $R\operatorname{Hom}_A(M\otimes_{\underline{\mathbb Z}}\mathbb Z[\underline T],C)$. For ordinary internal Hom, Proposition 10.6 identifies $T$-sections with morphisms out of $A[\underline T]$. Use the tensor adjunction of Chapter 11 and the free-module formula $A[\underline T]\otimes_A M\cong \mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}M$ to get the evaluation formula for ordinary Hom. This formula applies degreewise to a K-injective replacement of the second variable because evaluation on extremally disconnected objects is exact. [Evaluation formula after S26 Definition 7.4](https://arxiv.org/html/2605.03658v1)

**Definition 14.5.** An analytic ring is a condensed ring $A$ together with a theory of measures $\mathcal M$, written

$$
(A,\mathcal M),
$$

subject to the following condition. For every complex

$$
C:\cdots\to C_2\to C_1\to C_0\to 0
$$

whose terms $C_i$ are direct sums of objects $\mathcal M[T]$ with $T\in\mathbf{ED}$, and for every $S\in\mathbf{ED}$, the natural map

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C)
$$

is an isomorphism in $D(\mathbf{CondAb})$. The arrow is precomposition with $d_S$. Setting $T=*$ in the evaluation formula gives ordinary derived Hom. When the analytic ring axiom holds, Input Theorem 14.8 separately gives a criterion for analytic module complexes using ordinary derived Hom for all extremally disconnected $S$.

**Remark 14.6.** We use an ordinary condensed ring as base and test spaces at the fixed $\kappa$-level.

## 14.4 Analytic modules

**Definition 14.7.** Let $(A,\mathcal M)$ be an analytic ring. An $A$-module $N$ is an $(A,\mathcal M)$-module if for every extremally disconnected $S$, the map induced by precomposition with $d_S$,

$$
\operatorname{Hom}_A(\mathcal M[S],N)
\longrightarrow
\operatorname{Hom}_A(A[\underline S],N)
\cong
N(S)
$$

is an isomorphism. The final isomorphism uses the free module universal property and the Yoneda lemma.

These objects form a full subcategory of $A$-modules, denoted by

$$
(A,\mathcal M)\text{-}\mathbf{Mod}.
$$

**Input theorem 14.8 (Scholze).** Let $(A,\mathcal M)$ be an analytic ring. Then the following statements hold.

1. The analytic derived category $D(A,\mathcal M)\subset D(A)$ is the full subcategory described by this test.
   For every extremally disconnected $S$, precomposition along $d_S$ gives an equivalence $R\operatorname{Hom}_A(\mathcal M[S],C)\simeq R\operatorname{Hom}_A(A[\underline S],C)$. An equivalent test uses derived internal Hom for the same family of spaces $S$.
2. The inclusion has a left adjoint $L_{(A,\mathcal M)}:D(A)\to D(A,\mathcal M)$, called analyticization below.
3. If $A$ is commutative, $D(A,\mathcal M)$ has a symmetric monoidal tensor product denoted by
   $\otimes^L_{(A,\mathcal M)}$. It is computed by first taking the derived tensor in $D(A)$ and then applying $L_{(A,\mathcal M)}$. This uses closure of the kernel of analyticization under derived tensoring with arbitrary complexes.

**Source.** S26 Proposition 7.5 gives complete modules and their derived category. The tensor structure over a commutative ring uses the tensor compatibility in the same proposition. See [Input Theorem D.4 of Volume II](../volume-2/D_precise_input_theorem_register.md) for the localization formulation. S26 Warning 7.6 discusses when this tensor structure is computed as the left derived functor of the tensor product of ordinary complete modules. Analyticity in Example 14.2 comes from S26 Corollary 6.1(iv) and Definition 7.4. Example 14.3 uses Proposition 7.8(i) and Example 14.4 uses Theorem 8.1.

## 14.5 Relation to solid abelian groups

For the condensed ring of integers, taking $\mathcal M[S]=\mathbb Z^\square[S]$ in Definition 14.7 recovers solid abelian groups. Definition 14.7 tests only extremally disconnected spaces, compatibly with the test on all profinite spaces in Chapter 12. See S26 Proposition 5.6, Theorem 5.8(i), and Proposition 7.5.

## 14.6 A caution for the real numbers

Classical bounded real-valued Radon measures yield $(\underline{\mathbb R},\mathcal M_1)$, which fails the analytic ring axiom (S26 Example 7.10). S26 Theorem 7.11 instead uses measures with an $\ell^q$ bound on finite quotients and takes a filtered colimit over $0<q<p\le1$. The construction and the analytic ring criterion are developed in [Chapter 5 of Volume II](../volume-2/05_liquid_vector_spaces.md).

## 14.7 Allowed measures determine the analytic modules

A single discrete ring can carry different analytic structures. The next chapter uses a choice of bounded elements in the analytic structure and computes local coordinates on a rational open.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-14)

<div data-mb-exercise="v1-14-1">

**Exercise 14.1.** Check that the $\mathbb Z^\square$-valued measure theory sends finite disjoint unions to products.

</div>

<div data-mb-exercise="v1-14-2">

**Exercise 14.2.** Compare the Hom tests in the definitions of solid abelian group and analytic module.

</div>

<div data-mb-exercise="v1-14-3">

**Exercise 14.3.** For a finitely generated $\mathbb Z$-algebra $A$, explain why $A^\square[S]=\varprojlim_iA[S_i]$ can be viewed as $A$-valued measures.

</div>

<div data-mb-exercise="v1-14-4">

**Exercise 14.4.** Explain why the analytic ring axioms for a theory of Radon measures on the real numbers cannot simply be assumed.

</div>
