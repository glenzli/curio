# Appendix X: Passing Finiteness from Vector Bundles to Coherent Cohomology

## X.0 Aim

The main finiteness inputs in Volume III are Grauert's theorem and Hodge–Fredholm theory. The following formal reduction explains how vector bundle Hodge theory propagates through a resolution.

> If a coherent sheaf has a finite locally free resolution and vector bundle cohomology is finite-dimensional, then the coherent sheaf has finite-dimensional cohomology.

Grauert's theorem also applies when no global finite vector bundle resolution is given.

## X.1 Hypercohomology of Finite Complexes

Let $X$ be a compact complex space and let $E^\bullet$ be a bounded complex

$$
E^{-m}\to\cdots\to E^0
$$

with every $E^{-p}$ a holomorphic vector bundle.

**Hypothesis X.1 (vector bundle finiteness).** For every holomorphic vector bundle $E$ and every $q$,

$$
\dim_{\mathbb C}H^q(X,E)<\infty.
$$

**Proposition X.2.** Under X.1, the hypercohomology

$$
\mathbb H^k(X,E^\bullet)
$$

is finite-dimensional for all $k$.

**Proof.** Use the hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E^p)
\Rightarrow
\mathbb H^{p+q}(X,E^\bullet).
$$

Since $E^\bullet$ is bounded and $X$ has finite dimension, only finitely many terms $E_1^{p,q}$ contribute in a fixed total degree $k$. Each of these is finite-dimensional by X.1. Each subsequent page is formed by kernels and cokernels on the preceding page, so finite dimensionality propagates. The convergence filtration is finite, making the abutment $\mathbb H^k$ finite-dimensional.

## X.2 Finiteness from a Resolution

**Theorem X.3.** Let $\mathcal F$ be a coherent analytic sheaf with a finite locally free resolution

$$
E^\bullet\to\mathcal F.
$$

If X.1 holds, then

$$
\dim_{\mathbb C}H^k(X,\mathcal F)<\infty
$$

for all $k$.

**Proof.** The resolution $E^\bullet\to\mathcal F$ is a quasi-isomorphism, so

$$
R\Gamma(X,\mathcal F)
\simeq
R\Gamma(X,E^\bullet).
$$

The cohomology of the right side is $\mathbb H^k(X,E^\bullet)$, finite-dimensional by Proposition X.2.

## X.3 The Long Exact Sequence for a Two-Term Resolution

To illustrate X.3, take the short exact sequence

$$
0\to E_1\to E_0\to\mathcal F\to0
$$

with $E_i$ vector bundles. The long exact sequence gives

$$
\cdots\to H^q(X,E_1)\to H^q(X,E_0)
\to H^q(X,\mathcal F)
\to H^{q+1}(X,E_1)\to\cdots.
$$

Thus $H^q(X,\mathcal F)$ is an extension of a kernel by a cokernel between finite-dimensional spaces, and is finite-dimensional. This is the length-one case of the spectral sequence argument.

## X.4 Relation to Grauert Finiteness

**Input theorem X.4 (Grauert finiteness).** For a compact complex space $X$ and a coherent analytic sheaf $\mathcal F$, the groups $H^q(X,\mathcal F)$ are finite-dimensional.

The formal reduction X.3 uses both of the following hypotheses.

1. Cohomology of every vector bundle on $X$ is finite-dimensional.
2. The sheaf $\mathcal F$ has a global finite locally free resolution.

Grauert finiteness covers the case where the second condition is unavailable.

## X.5 Types in the Condensed or Analytic Version

In condensed or analytic language, each step in X.3 needs a corresponding statement in the appropriate category.

1. The map $E^\bullet\to\mathcal F$ is a quasi-isomorphism in the analytic derived category.
2. The functor $R\Gamma$ is derived global sections with values in the target analytic or liquid derived category.
3. A bounded filtration or a $t$-structure gives the spectral sequence.
4. Finite dimensionality refers to finite-dimensional complex vector spaces with their usual Euclidean topology. Their condensations are finite free $\underline{\mathbb C}$-modules with that topology.

Finiteness as an ordinary vector space alone leaves the compatibility of these topological enhancements to be checked.

## Exercises

[Solutions for Appendix X](../SOLUTIONS.md#appendix-x).

1. Write the two short exact sequences used to prove finiteness for a three-term resolution.
2. Prove that a finite filtration by finite-dimensional subquotients in Proposition X.2 makes the whole space finite-dimensional.
3. Identify where X.3 requires a global finite locally free resolution of the coherent sheaf.
4. Explain the additional case covered by Grauert finiteness compared with X.3.
