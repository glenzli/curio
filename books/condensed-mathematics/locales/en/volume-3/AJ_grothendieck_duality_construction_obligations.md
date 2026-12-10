# Appendix AJ: Constructing the Functors in Grothendieck Duality

## AJ.0 Aim

Appendix AD takes Grothendieck–Serre duality as an input. This appendix identifies the steps needed to construct general $f^!$ and the dualizing complex.

1. Construct $f^!$ for a smooth morphism.
2. Construct $f^!$ for a closed immersion.
3. Factor proper morphisms in the relevant settings.
4. Construct the trace.
5. Establish base change and the projection formula.

The appendix presents the formal construction, with the full six-functor theorem as an input.

## AJ.1 Smooth Morphisms

**Input theorem AJ.1.** If $f:X\to Y$ is smooth of relative dimension $d$, then

$$
f^!(-)=Lf^\ast(-)\otimes\omega_{X/Y}[d].
$$

where

$$
\omega_{X/Y}=\det\Omega^1_{X/Y}.
$$

For the derived liquid quasi-coherent category of Clausen–Scholze, this is [CS26, Theorem 13.6](https://arxiv.org/pdf/2605.11731v1#page=124).

**Proposition AJ.2.** If $Y=*$ and $X$ is smooth of dimension $d$, then

$$
f^!\mathbb C\simeq\omega_X[d].
$$

**Proof.** Substitute into AJ.1 and use $\omega_{X/*}=\omega_X$.

## AJ.2 Closed Immersions

Let $i:Z\hookrightarrow X$ be a regular closed immersion of codimension $c$ with normal bundle $N_{Z/X}$.

**Input theorem AJ.3 (duality for regular immersions).** We have

$$
i^!(-)\simeq
Li^\ast(-)\otimes\det(N_{Z/X})[-c].
$$

or equivalently, for $\mathcal O_Z$,

$$
R\mathcal Hom_X(i_\ast\mathcal O_Z,\mathcal O_X)
\simeq
i_\ast\det(N_{Z/X})[-c].
$$

**Proof outline.** Locally a regular sequence defines the immersion and its Koszul complex resolves $i_\ast\mathcal O_Z$. Dualizing the Koszul complex gives the determinant and shift. The complete proof checks gluing for the local regular sequences.

## AJ.3 Factoring Proper Morphisms

**Proposition AJ.4 (scope of the embedding factorization).** Locally on the source and target of a classical complex analytic map $f:X\to Y$, there is a factorization

$$
X\xrightarrow{i}P\xrightarrow{p}Y
$$

with $i$ a closed immersion and $p$ the projection from a product of an open polydisk and the target. For a projective scheme morphism, its projective factorization can use $p:\mathbb P_Y^N\to Y$.

**Proof.** Take a local zero-locus embedding $X_0\hookrightarrow U\subset\mathbb C^N$ on the source. Shrink source and target so that $f(X_0)\subset V$, where $V$ is an analytic coordinate neighborhood of the target. The graph of $f|_{X_0}$ is a closed analytic subspace of $X_0\times V$. Compose the graph embedding with $X_0\times V\hookrightarrow U\times V$ to get $i$. The projective case is the definition of a projective morphism by embedding.

In either factorization, $i$ may fail to be regular. Use the normal bundle formula of AJ.3 for immersions whose regularity has been checked. The right adjoint of a general closed immersion is computed by derived sheaf Hom from $i_*\mathcal O_Z$.

**Construction AJ.5.** Define

$$
f^!=i^!p^!.
$$

**Input theorem AJ.6 (independence of factorization).** Different embedding factorizations give naturally isomorphic $f^!$, satisfying the composition law

$$
(g\circ f)^!\simeq f^!g^!.
$$

## AJ.4 Trace

**Construction AJ.7 (trace as counit).** If pushforward for proper $f:X\to Y$ has right adjoint $f^!$ in the chosen category, its counit is

$$
Rf_\ast f^!(-)\to \operatorname{id}.
$$

For $Y=*$ this gives

$$
R\Gamma(X,\omega_X^\bullet)\to\mathbb C.
$$

Boundedness requires a separate check. In the [analytic double point of Example 2.4.1](02_coherent_sheaves_and_derived_categories.md), embed the reduced point $k$ in $A$ by $i$. Its right adjoint on $A$-modules is computed by $R\operatorname{Hom}_A(k,-)$. Applying $\operatorname{Hom}_A(-,k)$ to the periodic free resolution in the example makes all differentials zero, so $\operatorname{Ext}_A^q(k,k)\cong k$ for every $q\ge0$. Thus the bounded coherent object $k$ on the target becomes cohomologically unbounded above after $i^!$.

**Input AJ.8 (normalizing the classical Serre trace).** For a compact complex manifold $X$ of dimension $n$, the classical analytic duality trace with the Dolbeault normalization of Chapter 5 is integration,

$$
\int_X:\ H^n(X,\omega_X)\to\mathbb C.
$$

See [Serre's classical duality](SOURCES.md). For $X=\mathbb P^n$, Appendix T gives the Čech residue calculation.

## AJ.5 Projection Formula and Duality

**Input theorem AJ.9 (Grothendieck duality).** For a classical proper analytic map $f$ and $F\in D^b_{\operatorname{coh}}(X)$, $G\in D^b_{\operatorname{coh}}(Y)$, there is a natural isomorphism in a derived category containing $f^!G$,

$$
R\mathcal Hom_Y(Rf_\ast F,G)
\simeq
Rf_\ast R\mathcal Hom_X(F,f^!G).
$$

For classical analytic relative duality see [Ramis–Ruget–Verdier, *Dualité relative en géométrie analytique complexe*](https://doi.org/10.1007/BF01406078).

**Corollary AJ.10.** Taking $Y=*$ and $G=\mathbb C$ gives the global duality of Appendix AD.

**Proof.** With $Y=*$, the left side is $R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,F),\mathbb C)$ and the right side is $R\Gamma(X,R\mathcal Hom(F,f^!\mathbb C))$.

## Exercises

1. Write $f^!\mathbb C$ for the map of a smooth curve $X$ to a point.
2. Let $i:D\hookrightarrow X$ be an effective Cartier divisor. Compute $i^!\mathcal O_X$ using the Koszul complex.
3. Explain why AJ.6 is a central step in the construction of $f^!$.
4. Deduce AD.3 from AJ.9.
