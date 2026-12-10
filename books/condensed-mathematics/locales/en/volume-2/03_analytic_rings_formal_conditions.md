# Chapter 3. The Axioms of an Analytic Ring

The previous two chapters fixed the integer-coefficient measures $\mathbb Z^\square[S]$. Over a general condensed ring $A$ we can choose different measure modules $\mathcal M[S]$. The first step is to specify the Dirac maps $A[\underline S]\to\mathcal M[S]$ and test them against complexes built from direct sums of measure modules. The analytic ring axiom requires this test to hold for internal derived Hom. Theorem 3.5 turns that axiom into an extension criterion for arbitrary $A$-modules and provides the corresponding analyticization functor.

## 3.0 Types and Variance

Fix an associative unital condensed ring $A\in\mathbf{CondRing}_\kappa$. Let $A\text{-}\mathbf{Mod}$ be the category of left $A$-modules in condensed abelian groups, and let $D(A)$ be its unbounded derived category. We assume that $A$ is commutative only when discussing symmetric monoidal structures.

For $S\in\mathbf{ED}_\kappa$, let $A[\underline S]$ denote the free condensed left $A$-module on the condensed set $\underline S$. For $M,N\in D(A)$, the internal Hom $R\underline{\operatorname{Hom}}_A(M,N)$ takes values in $D(\mathbf{CondAb}_\kappa)$. The unadorned $R\operatorname{Hom}_A$ denotes the ordinary derived Hom complex after taking global sections.

More explicitly, if $T$ is an extremally disconnected test space, the derived sections of the internal Hom over $T$ are given by

$$
R\Gamma(T,R\underline{\operatorname{Hom}}_A(M,N))
\simeq R\operatorname{Hom}_A\!\left(M\otimes_{\underline{\mathbb Z}}^L
\mathbb Z[\underline T],N\right).
$$

The free condensed group represents sections by Volume I. The formula follows by the tensor–internal Hom adjunction. When $T=*$, the tensor factor is the unit and the formula recovers only global Hom. The internal comparison in the analytic axiom retains the parameter information over each $T$. [Discussion after S26, Definition 7.4](https://arxiv.org/html/2605.03658v1)

## 3.1 Theory of measures

**Definition 3.1 (Theory of measures, S26, Definition 7.1).** A theory of measures over a condensed ring $A$ consists of the following data.

1. A covariant functor
   $$
   \mathcal M:\mathbf{ED}_\kappa\longrightarrow A\text{-}\mathbf{Mod},
   \qquad S\longmapsto\mathcal M[S];
   $$
2. For every finite disjoint union of extremally disconnected spaces, the natural map induced by the inclusions is an isomorphism. Since finite coproducts in $A$-modules are finite products, the isomorphism can be written as
   $$
   \mathcal M[S]\oplus\mathcal M[T]\xrightarrow{\ \sim\ }\mathcal M[S\sqcup T],
   \qquad \mathcal M[\varnothing]\cong0;
   $$
3. A Dirac map natural in $S$
   $$
   \delta_S:\underline S\longrightarrow U(\mathcal M[S]),
   $$
   where $U$ forgets the $A$-module structure.

By the free module adjunction, $\delta_S$ extends uniquely to an $A$-linear morphism

$$
A[\underline S]\longrightarrow\mathcal M[S].
$$

Until it satisfies the axiom in the next section, the pair $(A,\mathcal M)$ is called **pre-analytic data**.

**Limit 3.2 (Nondiscrete base rings).** For discrete $A$, the finite disjoint union condition permits an additive extension of $S\mapsto\mathcal M[S]$ to morphisms between free modules $A[\underline S]$. For general condensed rings this extension is not a formal consequence of Definition 3.1. Covariance for continuous maps alone supplies no covariance for arbitrary morphisms of free $A$-modules.

## 3.2 The Analytic Axiom

**Definition 3.3 (Analytic ring, S26, Definition 7.4).** Pre-analytic data $(A,\mathcal M)$ form an analytic ring if the following condition holds for every complex in nonnegative homological degrees

$$
C_\bullet:\quad \cdots\longrightarrow C_2\longrightarrow C_1
\longrightarrow C_0\longrightarrow0,
$$

whose terms $C_i$ are set-indexed direct sums of objects $\mathcal M[T]$ with $T\in\mathbf{ED}_\kappa$. For every $S\in\mathbf{ED}_\kappa$ there is an equivalence

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C_\bullet)
\xrightarrow{\ \sim\ }
R\underline{\operatorname{Hom}}_A(A[\underline S],C_\bullet)
$$

in $D(\mathbf{CondAb}_\kappa)$. The arrow is induced contravariantly in the first variable by $A[\underline S]\to\mathcal M[S]$.

**Quantifiers.** The axiom ranges over this whole class of complexes, which may be unbounded to the left. A single $\mathcal M[T]$, finite direct sums, or bounded complexes do not exhaust the test. A degree-zero Hom check alone does not show that pre-analytic data form an analytic ring.

## 3.3 The Heart and Derived Local Objects

**Definition 3.4.** A condensed left $A$-module $N$ is an $(A,\mathcal M)$-analytic module if for each $S\in\mathbf{ED}_\kappa$ the natural map

$$
\operatorname{Hom}_A(\mathcal M[S],N)
\longrightarrow
\operatorname{Hom}_A(A[\underline S],N)
\cong N(S)
$$

is an isomorphism. Write the full subcategory of these objects as
$(A,\mathcal M)\text{-}\mathbf{Mod}$.

**External Input Theorem 3.5 (Structure theorem for analytic rings, Scholze).** Suppose $(A,\mathcal M)$ satisfies Definition 3.3. Then the following hold.

1. The category $(A,\mathcal M)\text{-}\mathbf{Mod}$ is abelian and closed under all limits, colimits, and extensions. The $\mathcal M[S]$ form a family of compact projective generators.
2. The inclusion has a left adjoint
   $$
   L^0_{(A,\mathcal M)}:A\text{-}\mathbf{Mod}
   \longrightarrow(A,\mathcal M)\text{-}\mathbf{Mod},
   $$
   uniquely determined by extending $A[\underline S]\mapsto\mathcal M[S]$ under colimits.
3. The natural functor
   $$
   D((A,\mathcal M)\text{-}\mathbf{Mod})\longrightarrow D(A)
   $$
   is fully faithful. Its essential image consists of complexes satisfying, for each extremally disconnected $S$,
   $$
   R\operatorname{Hom}_A(\mathcal M[S],C)
   \xrightarrow{\sim}
   R\operatorname{Hom}_A(A[\underline S],C)
   $$
   where $C$ is the complex being tested. The corresponding internal derived Hom comparison is also an equivalence. Equivalently, every $H^n(C)$ is an analytic module.
4. The inclusion of this derived full subcategory has a left adjoint
   $$
   L_{(A,\mathcal M)}:D(A)\longrightarrow D(A,\mathcal M),
   $$
   given by the total left derived functor of $L^0_{(A,\mathcal M)}$.
5. If $A$ is commutative, the heart and the derived category each have a unique symmetric monoidal tensor product making the corresponding analyticization functor symmetric monoidal.

**Source and scope.** This is S26, Proposition 7.5. Appendices C, E, K, O, and X prove the general results on reflective localization and tensor descent used here. The implication from the axiom in Definition 3.3 to all the structure statements above is an external input.

**Warning 3.6 (Underived and derived tensor products).** As S26, Warning 7.6, notes, in full generality the derived analytic tensor product need not be known to be the total left derived functor of analytic tensor on the heart. This comparison asks that for all extremally disconnected $S,T$ the analyticization of $S\times T$, computed by a simplicial resolution by extremally disconnected objects, be concentrated in degree zero. The product $S\times T$ need not be extremally disconnected, so the resolution computes the derived measure object. Chapter 4, §4.4, explains why it occurs in the tensor product of two free analytic modules.

## 3.4 The Cofiber Criterion as a Consequence of the Axiom

For $S\in\mathbf{ED}_\kappa$, define in the stable enhancement

$$
K_S^{\mathcal M}
=\operatorname{cofib}\left(A[\underline S]\to\mathcal M[S]\right).
$$

**Proposition 3.7 (Cofiber criterion for local objects).** For $C\in D(A)$, the following are equivalent.

1. For every $S$,
   $$
   R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
   \to R\underline{\operatorname{Hom}}_A(A[\underline S],C)
   $$
   is an equivalence.
2. For every $S$,
   $$
   R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)\simeq0.
   $$

**Proof.** Apply $R\underline{\operatorname{Hom}}_A(-,C)$, contravariant in the first variable, to the defining cofiber sequence. This gives the fiber sequence

$$
R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C).
$$

In a stable category the second arrow is an equivalence exactly when its fiber vanishes. Impose the condition for each $S$. ∎

**Scope 3.8.** For arbitrary pre-analytic data, inverting the Dirac maps and all their integer shifts defines a general reflective localization. The local objects are defined by global Hom. Theorem 3.5 relates this global criterion to the internal criterion, the derived category of analytic modules, and the tensor-ideal property over a commutative base. See [presentable localization](K_monoidal_bousfield_localization_details.md) and [failures for measure data](I_analytic_ring_axioms_and_failure_modes.md).

## 3.5 The Solid and Liquid Cases

**Morphisms of analytic rings.** Let $(A,\mathcal M)$ and $(B,\mathcal N)$ be analytic rings. A morphism of analytic rings is a condensed ring morphism $A\to B$ such that for every $S\in\mathbf{ED}_\kappa$ the scalar restriction of $\mathcal N[S]$ is an $(A,\mathcal M)$-analytic module. This is the definition preceding S26, Proposition 7.7. We express its derived base change as an adjunction. Write $L_B=L_{(B,\mathcal N)}$ and let $\operatorname{Res}_A$ denote restriction of scalars. Each target analytic module is a colimit of objects $\mathcal N[S]$. Scalar restriction preserves colimits, and the source analytic modules are closed under colimits, so restriction takes target analytic modules to source analytic modules. The derived assertion follows from $t$-exactness of restriction and Theorem 3.5(3). For a source analytic complex $C$ and a target analytic complex $D$, first use the analyticization adjunction at the target and then the ordinary extension-of-scalars adjunction to obtain

$$
\operatorname{Map}_{D(B)}\bigl(L_B(B\otimes_A^LC),D\bigr)
\simeq
\operatorname{Map}_{D(A)}(C,\operatorname{Res}_A D).
$$

Thus analytic base change applies $L_B$ after ordinary derived extension of scalars. Both analytic derived categories are full subcategories of their ambient categories, so the two sides already give their mapping spaces. If $C$ starts as an arbitrary $A$-complex, the right-hand side depends only on its analyticization $L_{(A,\mathcal M)}C$ at the source, since $\operatorname{Res}_A D$ is already analytic. The two-step functor therefore factors through source analyticization. Chapter 4, Example 4.8, computes it when the base ring map is the identity and the measures change.

**Example 3.9 (The solid analytic ring).** Take the discrete condensed ring $A=\underline{\mathbb Z}$ and set

$$
\mathcal M[S]=\mathbb Z^\square[S].
$$

S26, Theorem 5.8 and Proposition 7.5, assert that this is an analytic ring and that

$$
(\mathbb Z,\mathbb Z^\square)\text{-}\mathbf{Mod}=\mathbf{Solid},
\qquad
D(\mathbb Z,\mathbb Z^\square)=D_\square(\mathbb Z).
$$

These equalities are identifications supplied by the external structure theorem. Substitution in the definitions by itself does not prove them.

**Counterexample 3.10 (Ordinary Radon measures).** On the real numbers $\underline{\mathbb R}$ with their usual topology, bounded signed Radon measures $\mathcal M_1[S]$ define a theory of measures that fails the analytic axiom. Ribe's non-locally convex extension gives the obstruction. S26, Example 7.10, records the failure, and Theorem 7.11 repairs it using $\mathcal M_{<p}$ and $0<p\le1$. Chapter 5 defines the corresponding $p$-liquid modules.

## 3.6 The Definitions, the Axiom, and the Structure Theorem

Definition 3.3 tests complexes built from measure modules. Once the axiom holds, Theorem 3.5(3) uses global derived Hom to identify which arbitrary complexes are analytic. Chapter 4 uses this identification to compute analyticization on free modules.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-3)

<div data-mb-exercise="v2-3-1">

**Exercise 3.1.** Explain why the empty disjoint union in Definition 3.1 forces
$\mathcal M[\varnothing]=0$.

</div>

<div data-mb-exercise="v2-3-2">

**Exercise 3.2.** Prove Proposition 3.7 and indicate that it uses internal derived Hom.

</div>

<div data-mb-exercise="v2-3-3">

**Exercise 3.3.** Explain why checking the Hom equivalence only for $C=\mathcal M[T][0]$ is weaker than Definition 3.3.

</div>

<div data-mb-exercise="v2-3-4">

**Exercise 3.4.** Identify the two conclusions of S26, Theorem 5.8, used to obtain Example 3.9 from solid theory.

</div>

<div data-mb-exercise="v2-3-5">

**Exercise 3.5.** Explain where concentration in degree zero from Warning 3.6 enters the comparison of the underived and derived tensor products.

</div>
