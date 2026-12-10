# Prelude: Turning definitions into verifiable computations

The same multiplication map can yield two groups isomorphic to $\mathbb Z/3$. In condensed mathematics, the types of the outputs matter too. Take a two-term resolution of $\underline{\mathbb Z/6}$ and set $A=\underline{\mathbb Z/15}$. The finite-group calculation is

$$
6:\mathbb Z/15\longrightarrow\mathbb Z/15,
\qquad
\ker(6)=\{0,5,10\},
\qquad
\operatorname{im}(6)=\{0,3,6,9,12\}.
$$

The cokernel is $\mathbb Z/3$ and computes the global group $\operatorname{Ext}^1$. Tensoring in the category of condensed abelian groups gives $\operatorname{Tor}_1$ as the discrete condensed group $\underline{\mathbb Z/3}$. [Chapter 3](03_ext_tor_computation_templates.md) proves both formulas and explains the difference in output types. [Chapter 8](08_catalogue_and_open_problems.md) uses the same resolution to compute a linear mapping spectrum.

## Where to read next

- To decide whether sections glue, start with the finite covers in [Chapter 2](02_site_and_sheaf_computations.md).
  For machine-checkable equations expressing the gluing condition, go back to [Chapter 1](01_formalized_condensed_mathematics.md).
- To compare finite Dirac combinations with integer-valued measures, start with [the one-point compactification in Chapter 5](05_analytic_ring_examples.md).
  For the external product of measures on two profinite parameter spaces, see [Chapter 4](04_solid_tensor_examples.md).
- To see how continuous operators affect exactness, work through differentiation and integration in [Chapter 6](06_liquid_functional_analysis_examples.md)
  before reading the example with nonclosed image.
- Readers who know sheaf theory can start with [Chapter 7](07_pro_etale_and_condensed.md) to see how finite branches
  enter the pro-étale comparison, then choose between the condensed fundamental group and condensed spectra.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#prelude)

<div data-mb-exercise="v4-0-1">

**Exercise 0.1.** Given integers $m,n\ge1$, set $A=\underline{\mathbb Z/m}$. Compute
$A(*)[n]$ and $A(*)/nA(*)$ in terms of $\gcd(m,n)$.

</div>

<div data-mb-exercise="v4-0-2">

**Exercise 0.2.** In the [two-term resolution for a nonzero integer in Chapter 3](03_ext_tor_computation_templates.md#36-worked-exampleunderlinemathbb-zn), identify the projectivity needed to compute Ext, the flatness needed to compute Tor, and the right exactness needed to identify degree-zero homology of the tensor complex with the ordinary tensor product.

</div>

<div data-mb-exercise="v4-0-3">

**Exercise 0.3.** Give a two-term complex of topological vector spaces. Write down its algebraic cokernel and its Hausdorff topological cokernel, and identify the step that taking a closure changes.

</div>
