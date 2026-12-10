# Appendix I. The Analytic Ring Axiom and Failure Modes

## I.0 Purpose

Chapter 3 gives the complex-level definition of an analytic ring from S26, Definition 7.4. This appendix separates what has to be checked for measure data, what follows from the structure theorem in Proposition 7.5, and what uses additional geometric inputs such as rational descent.

## I.1 Types of the Defining Data

Fix an associative unital condensed ring $A$ and
$\mathbf{ED}_\kappa$.

**Checklist I.1 (Theory of measures).** Specify the following data.

1. A covariant functor
   $$
   \mathcal M:\mathbf{ED}_\kappa\to A\text{-}\mathbf{Mod};
   $$
2. An $A$-linear map $f_*:\mathcal M[S]\to\mathcal M[T]$ for each continuous map $f:S\to T$, functorial for identities and composition.
3. Natural isomorphisms for finite disjoint unions, including
   $\mathcal M[\varnothing]=0$.
4. A natural Dirac map $\underline S\to U(\mathcal M[S])$, or equivalently its free extension
   $A[\underline S]\to\mathcal M[S]$.

The domain is the small skeleton $\mathbf{ED}_\kappa$, and the codomain consists of condensed $A$-modules. The values $\mathcal M[S]$ must be condensed modules, and $S$ ranges over the size-restricted skeleton.

**Proposition I.2 (Finite discrete objects).** If $S=\{s_1,\ldots,s_n\}$ is finite discrete, then

$$
\mathcal M[S]\cong\prod_{i=1}^n\mathcal M[*],
$$

with zero on the right when $n=0$.

**Proof.** Write $S$ as a disjoint union of $n$ singletons and apply I.1(3) repeatedly. The empty case is $\mathcal M[\varnothing]=0$. ∎

## I.2 What the Analytic Axiom Requires

**Checklist I.3 (S26, Definition 7.4).** In addition to I.1, verify that for every complex

$$
C_\bullet:\cdots\to C_2\to C_1\to C_0\to0
$$

and every $S\in\mathbf{ED}_\kappa$, provided each term $C_i$ is any allowed direct sum of objects $\mathcal M[T]$, the comparison

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C_\bullet)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C_\bullet)
$$

is an equivalence in $D(\mathbf{CondAb}_\kappa)$. The quantifiers range over all $S$, degrees, allowed direct sums, and differentials of this form.

**Limit I.4 (Finite tests are insufficient).** An isomorphism on the Dirac maps for finite discrete $S$ makes the analytic test automatic for those $S$. It imposes no control on infinite profinite or extremally disconnected spaces. In the solid case, the calculation for $S=\mathbb N\cup\{\infty\}$ already shows that finite tests miss product-type measures.

**Limit I.5 (Cofiber orthogonality alone).** From any I.1 data one can define

$$
K_S^{\mathcal M}=\operatorname{cofib}(A[\underline S]\to\mathcal M[S])
$$

and the class of objects right orthogonal to these cofibers. Even if the general presentable-localization theorem gives a reflection onto this class, it does not establish I.3 for every complex built from $\mathcal M[T]$. It also leaves the heart and its compact projective generators unidentified. The analytic ring axiom is stronger than existence of the localization.

## I.3 The Structure Theorem

**External Input Theorem I.6 (S26, Proposition 7.5).** Once I.3 is verified, the following hold.

1. Analytic modules form an abelian category closed under all limits, colimits, and extensions.
2. The objects $\mathcal M[S]$ are compact projective generators.
3. Analyticization on the heart is the colimit extension of $A[\underline S]\mapsto\mathcal M[S]$.
4. The derived category of analytic modules embeds fully faithfully in $D(A)$, and its essential image is detected on cohomology objects.
5. The derived inclusion has a left adjoint. A commutative base ring gives a unique compatible symmetric monoidal structure.

Appendices C, E, K, O, and X prove the general localization results in this list. The core of Scholze's argument from I.3 to I.6 is external.

**Warning I.7 (S26, Warning 7.6).** The derived category can have an analytic tensor product without a known identification with the total left derived functor of analytic tensor on the heart. The comparison also requires $\mathcal M[S\times T]$, computed by a simplicial resolution, to be concentrated in degree zero. Applying an underived formula to an unbounded complex requires this extra concentration claim.

**Limit I.8 (Geometric descent is a separate input).** Constructing analytic rings from Huber pairs, rational localization, rational Čech acyclicity, and category-valued descent are distinct theorems. Definition 7.4 and Proposition 7.5 alone do not imply compatibility of localizations and joint conservativity for a given rational cover. See Input Theorem D.7.

## I.4 Failure Modes and Counterexamples

**Failure Mode I.9 (Ordinary completion).** Adic, Banach, or sequential completion of a topological ring controls a specified filtration or Cauchy sequences. The analytic axiom tests measures on all extremally disconnected test objects and complexes of free measure modules. The completion condition does not imply the axiom.

**Failure Mode I.10 (Ordinary Radon measures).** Bounded signed Radon measures on $\mathbb R$ with its usual topology satisfy I.1 and fail I.3. Ribe's non-locally convex extension gives the obstruction in S26, Example 7.10. S26, Theorem 7.11, gives the analytic ring with $(\mathbb R,\mathcal M_{<p})$ and $0<p\le1$.

**Failure Mode I.11 (Testing only on the point).** Verifying

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C_\bullet)
\to R\underline{\operatorname{Hom}}_A(A[\underline S],C_\bullet)
$$

after evaluation on the point is weaker than the internal condensed Hom equivalence of I.3. The displayed arrow is an internal Hom arrow. Testing on the point applies only $R\Gamma(*)$ to it, whereas an internal equivalence must hold on every test object. Failures involving parameter families can be invisible at the point.

**Failure Mode I.12 (Assuming the ordinary tensor product is analytic).** Even when $M,N$ are analytic objects, the analytic tensor product is given in general by

$$
M\otimes^L_{(A,\mathcal M)}N
=L_{(A,\mathcal M)}(M\otimes_A^LN)
$$

The tensor-ideal property makes the right-hand side depend only on the localized factors. Removing the outer analyticization requires a proof that the ordinary tensor product of the given pair is already local. The two adic integer objects in Chapter 2, Example 2.10, are solid, but their ordinary tensor product has nonzero degree-zero cohomology and becomes zero after solidification.

## I.5 Order of Use

A claim that $(A,\mathcal M)$ is analytic uses these steps.

1. Give the data of I.1.
2. Verify I.3 or cite the precise external theorem.
3. Use the localization, generators, and tensor conclusions of I.6.
4. Specify separate inputs for rational descent, the underived and derived tensor comparison, and geometric realization.

## Exercises

**Exercise I.1.** For a two-point set, write down the isomorphism of Proposition I.2 and the two Dirac maps.

**Exercise I.2.** Explain why the reflection in I.5 does not by itself make $\mathcal M[S]$ projective.

**Exercise I.3.** In I.11, write the value of internal Hom on the test object $T$.

**Exercise I.4.** Locate Definition 7.4, Proposition 7.5, Warning 7.6, and rational descent in this appendix.
