# Appendix G: Dependencies of the Main Complex Geometry Theorems

## G.0 Aim

This appendix traces the main theorems of Volume III to their classical and condensed or analytic inputs, and identifies the steps proved in these lectures.

## G.1 The Dolbeault Computation

The target equivalence in the derived category is

$$
R\Gamma(X,\mathcal O(E))
\simeq
\Gamma(X,\mathcal A_X^{0,\bullet}(E))
$$

It depends on the following results.

1. Input F.1, the Dolbeault resolution.
2. Acyclicity of fine sheaves, applied to $\mathcal A_X^{0,q}(E)$.
3. Computation of derived global sections using acyclic resolutions.

These lectures prove the following.

1. F.2 derives Dolbeault cohomology from F.1 and fine sheaf acyclicity.
2. Volume IV, §6.3.1, explains how to condense a complex with continuous differentials to a complex of condensed vector spaces.

The condensed or analytic formulation needs further inputs.

1. Input F.14(1) realizes the Dolbeault complex in the analytic or liquid setting.
2. Input F.14(2) identifies derived global sections after realization.

## G.2 Finiteness of Cohomology

The target is

$$
\dim_\mathbb C H^i(X,\mathcal F)<\infty.
$$

For vector bundles it depends on the following.

1. F.2 computes Dolbeault cohomology.
2. F.7 is the Fredholm–Hodge theorem for the Dolbeault Laplacian.
3. The space of harmonic forms is finite-dimensional.

For general coherent sheaves it uses the following.

1. Local finite presentation.
2. A finite Stein cover or a finiteness theorem for analytic spaces.
3. Cartan's Theorem B and the Čech-to-derived spectral sequence.
4. Grauert finiteness, or coherent finiteness as in F.6.

These lectures prove the following.

1. A bounded complex of finite-dimensional vector spaces has finite-dimensional cohomology.
2. An acyclic Stein cover gives a Čech complex computing cohomology.

The remaining inputs are the following.

1. Existence and coherent control of suitable finite Stein covers of compact complex spaces.
2. Elliptic regularity or Grauert finiteness.

## G.3 Serre Duality

The target is

$$
H^q(X,\mathcal O(E))^\vee
\cong
H^{n-q}(X,\mathcal O(E^\vee\otimes\omega_X)).
$$

It uses the following.

1. The Dolbeault calculation of §G.1.
2. The integration pairing
   $$
   \int_X\operatorname{tr}(\alpha\wedge\beta).
   $$
3. Stokes' theorem and the Leibniz rule, which make the pairing descend to cohomology.
4. The Hodge star or elliptic theory, giving nondegeneracy.
5. Finiteness, turning nondegeneracy into a perfect pairing.

These lectures establish compatibility with $\bar\partial$ and give an explicit form of the pairing on Riemann surfaces.

Perfection and the Ext form of Serre duality for arbitrary coherent sheaves use external input.

In the condensed or analytic formulation,

1. $f^!$ supplies the dualizing object.
2. The trace map corresponds to integration.
3. The counit of $f_!\dashv f^!$ gives the abstract Serre pairing.

## G.4 GAGA

The target is

$$
\operatorname{Coh}(X)
\simeq
\operatorname{Coh}(X^{an})
$$

and

$$
H^i(X,\mathcal F)\cong H^i(X^{an},\mathcal F^{an}).
$$

The dependencies are the following.

1. Properness of $X$ over $\mathbb C$.
2. Analytification of algebraic coherent sheaves.
3. Control at infinity through properness, yielding algebraization of analytic coherent sheaves.
4. The cohomology comparison.

These lectures give the $\mathbb A^1$ example, where analytic functions exceed algebraic polynomials if properness is dropped. They also give the example of projective-line line bundle cohomology agreeing with the classical formula.

Algebraization of analytic coherent sheaves and the proof of general cohomology comparison are external inputs.

The condensed or analytic formulation places algebraic and analytic coherent theory in a common analytic derived framework and states the $R\Gamma$ comparison at the derived level.

## G.5 Riemann–Roch

The target is

$$
\chi(X,E)=\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

It uses the following.

1. Finiteness, which makes $\chi(X,E)$ well-defined.
2. Construction and additivity of the Chern character.
3. Construction of the Todd class.
4. Trace or integration.
5. Compatibility between pushforward and characteristic classes.

These lectures prove the formula for $\mathcal O(d)$ on $\mathbb P^1$ and expand the low-degree terms of the Chern character formally.

External inputs include the full splitting principle, a proof of Grothendieck–Riemann–Roch using deformation to the normal cone or $K$-theory, and general compatibility of condensed or analytic trace with characteristic classes.

## G.6 The Six Operations

Chapter 8 of Volume III treats the six operations as a direction for further study, taking the full formalism as input. Its construction requires the following.

1. Define the categories of spaces or analytic stacks.
2. Construct $f^*,Rf_*,f_!,f^!$.
3. Prove the adjunctions.
4. Prove base change.
5. Prove the projection formula.
6. Prove Verdier or Serre duality.

Volume II introduces $f_!$ and $f^!$ in an affine finite-type setting. The full six-functor formalism requires the remaining results.

## G.7 Reading the Main Theorems

For each main theorem in Volume III, determine the following.

1. Is it a classical theorem, a condensed or analytic formulation, or a consequence proved here?
2. Does it require compactness or properness?
3. Does it require coherence?
4. Does it require finite dimensionality?
5. Which Dolbeault, Cartan, Hodge, GAGA, or HRR inputs does it use?
6. Does it take place in a liquid or analytic derived category?
7. Does forgetting the condensed structure recover the classical statement?

These questions specify what must be clear for each theorem in the current text.
