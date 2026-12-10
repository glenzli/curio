# Appendix A: Proof Roadmap for the Complex Geometry Theorems

## A.0 Aim

Volume III repeatedly uses deep theorems in complex geometry due to Clausen–Scholze as external inputs. This appendix collects their proof strategies and identifies the tools from the first two volumes needed at each step.

## A.1 Finiteness of Coherent Cohomology

**Goal.** For a compact complex manifold $X$ and a coherent sheaf $\mathcal F$, prove

$$
\dim_{\mathbb C}H^i(X,\mathcal F)<\infty.
$$

**Proof strategy.**

1. Use a local resolution to express a coherent sheaf as the cokernel of a map between finite free $\mathcal O_X$-modules.
2. Use the Dolbeault resolution to represent $R\Gamma(X,\mathcal F)$ by a complex of global differential forms.
3. Place the spaces of differential forms in the category of liquid vector spaces.
4. Use elliptic operators or Fredholm theory to prove that the cohomology of the complex is finite-dimensional.
5. Express finite dimensionality in terms of compactness or perfection in the condensed or analytic category.

**Dependencies in the first two volumes.**

- Volume II, Chapter 5 introduces liquid vector spaces.
- Volume II, Chapter 7 introduces $f_!$ and coherent duality.

## A.2 Serre Duality

**Goal.** Let $X$ be a compact complex manifold of dimension $n$. Prove that the pairing

$$
H^i(X,\mathcal F)\times
\operatorname{Ext}^{n-i}(\mathcal F,\omega_X)
\to\mathbb C
$$

is perfect.

**Proof strategy.**

1. Describe both sides by Dolbeault complexes.
2. Construct the integration pairing
   $$
   \int_X \alpha\wedge\beta.
   $$
3. Verify compatibility of the pairing with $\bar\partial$ so that it descends to cohomology.
4. Use the finiteness theorem to upgrade a nondegenerate pairing to a perfect pairing.
5. Identify it categorically with the trace or counit of $f_!\dashv f^!$.

**Continuity check.** The integration pairing must be continuous in the liquid or analytic category and compatible with derived Hom.

## A.3 GAGA

**Goal.** For a proper complex algebraic variety $X$, compare algebraic and analytic coherent theory.

$$
D_{\operatorname{coh}}(X)
\simeq
D_{\operatorname{coh}}(X^{an}).
$$

**Proof strategy.**

1. Construct the analytification functor
   $$
   \mathcal F\mapsto\mathcal F^{an}.
   $$
2. Prove the comparison of coherent objects locally on affine or Stein opens.
3. Use properness to obtain finiteness of cohomology and descent.
4. Glue the local comparisons by Čech descent.
5. Prove compatibility of the comparison functor with derived global sections.

**Role of properness.** GAGA need not hold without properness. Properness supplies the cohomological control needed for gluing.

## A.4 Riemann–Roch

**Goal.** For a compact complex manifold $X$ and a vector bundle $E$, prove

$$
\chi(X,E)=\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

**Proof strategy.**

1. Use finiteness to define the Euler characteristic.
2. Express classes of vector bundles or perfect complexes in $K$-theory.
3. Construct the Chern character and the Todd class.
4. Express the Euler characteristic using a trace map.
5. Prove compatibility of the trace with the characteristic classes.

**Geometric input.** The condensed or analytic framework provides the homological algebra. Constructing the characteristic classes still requires independent geometric input.

## A.5 The Six-Functor Formalism

**Goal.** Place the preceding theorems in the formalism of

$$
f^*,f_*,f_!,f^!,\otimes,R\mathcal Hom
$$

**Proof strategy.**

1. Construct the six functors on affine and local models.
2. Verify base change, the projection formula, and the adjunctions.
3. Glue by descent on more general spaces.
4. Compare $f_!$ with $f_*$ for proper maps.
5. Use $f^!$ to express the dualizing sheaf and the trace.

## A.6 Summary

The proofs of the theorems in Volume III depend on three strands.

1. The analytic model using Dolbeault complexes and liquid vector spaces.
2. The language of coherent duality provided by $f_!$, $f^!$, and the trace.
3. The geometric comparisons underlying GAGA and characteristic classes.

These lectures explain the proof strategies and their categorical formulations. The complete proofs are in the lectures of Clausen–Scholze.
