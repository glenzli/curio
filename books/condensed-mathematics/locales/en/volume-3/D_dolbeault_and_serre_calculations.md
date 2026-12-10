# Appendix D: Computations with Dolbeault Cohomology and Serre Duality

## D.0 Aim

This appendix gives local formulas, pairings, and type checks for the Dolbeault complex and Serre duality statements in the main chapters.

## D.1 The Dolbeault Differential

In complex coordinates

$$
z_j=x_j+iy_j
$$

we have

$$
d=\partial+\bar\partial,
$$

where

$$
\bar\partial f=
\sum_j\frac{\partial f}{\partial\bar z_j}d\bar z_j.
$$

For a $(p,q)$-form

$$
\alpha=\sum_I f_I dz_{i_1}\wedge\cdots\wedge dz_{i_p}
\wedge d\bar z_{j_1}\wedge\cdots\wedge d\bar z_{j_q},
$$

define

$$
\bar\partial\alpha=
\sum_{I,k}\frac{\partial f_I}{\partial\bar z_k}
d\bar z_k\wedge dz_{i_1}\wedge\cdots\wedge d\bar z_{j_q}.
$$

**Proposition D.1.** We have $\bar\partial^2=0$.

**Proof.** For a function $f$,

$$
\bar\partial^2 f
=
\sum_{i,j}
\frac{\partial^2 f}{\partial\bar z_i\partial\bar z_j}
d\bar z_i\wedge d\bar z_j.
$$

The second partial derivatives are symmetric in $i,j$, while $d\bar z_i\wedge d\bar z_j$ is antisymmetric, so the sum is zero. For a general form the result follows from the Leibniz rule.

## D.2 The Dolbeault Resolution

For a holomorphic vector bundle $E$ there is a complex

$$
0\to\mathcal O(E)\to\mathcal A^{0,0}(E)
\xrightarrow{\bar\partial}
\mathcal A^{0,1}(E)
\to\cdots.
$$

**Input theorem D.2 (Dolbeault lemma).** The complex resolves $\mathcal O(E)$.

Consequently

$$
R\Gamma(X,\mathcal O(E))
\simeq
\Gamma(X,\mathcal A^{0,\bullet}(E)).
$$

## D.3 Local Form of the Serre Pairing

Let $\dim_\mathbb C X=n$. If $\alpha$ is an $E$-valued $(0,i)$-form and $\beta$ is an $E^\vee\otimes\omega_X$-valued $(0,n-i)$-form, contracting the coefficients gives the $(n,n)$-form

$$
\langle\alpha,\beta\rangle.
$$

Define the pairing

$$
(\alpha,\beta)\mapsto
\int_X\langle\alpha,\beta\rangle.
$$

**Proposition D.3.** Let $X$ be compact without boundary. For an $E$-valued $(0,i)$-form $\alpha$ and an $E^\vee\otimes\omega_X$-valued $(0,n-i-1)$-form $\beta$, the pairing satisfies

$$
\int_X\langle\bar\partial\alpha,\beta\rangle
 =
(-1)^{i+1}
\int_X\langle\alpha,\bar\partial\beta\rangle.
$$

**Proof.** Use the [pairing convention from Chapter 5](05_serre_duality.md#51-the-chain-level-dolbeault-pairing), with the holomorphic top form of $\omega_X$ to the right of the antiholomorphic factors. The form $\langle\alpha,\beta\rangle$ has type $(n,n-1)$. By the Leibniz rule and the vanishing of $\bar\partial$ on holomorphic frames,

$$
\bar\partial\langle\alpha,\beta\rangle
=
\langle\bar\partial\alpha,\beta\rangle
 +(-1)^i\langle\alpha,\bar\partial\beta\rangle.
$$

The $\partial$ of an $(n,n-1)$-form vanishes by type, so its exterior derivative is its $\bar\partial$. Stokes' theorem gives

$$
\int_X\bar\partial\langle\alpha,\beta\rangle=0.
$$

Rearranging gives the formula.

## D.4 Example on a Riemann Surface

For a compact Riemann surface $X$ we have $n=1$. For a line bundle $L$, Serre duality gives

$$
H^0(X,L)^\vee
\cong
H^1(X,L^\vee\otimes\omega_X),
$$

and

$$
H^1(X,L)^\vee
\cong
H^0(X,L^\vee\otimes\omega_X).
$$

For $L=\mathcal O_X$,

$$
H^1(X,\mathcal O_X)^\vee
\cong
H^0(X,\omega_X).
$$

giving two expressions for the genus $g$,

$$
\dim H^1(X,\mathcal O_X)
=
\dim H^0(X,\omega_X).
$$

## D.5 Types in the Liquid Category

The spaces

$$
\Gamma(X,\mathcal A^{0,q}(E))
$$

in the Dolbeault complex are typically Fréchet spaces. The condensed or analytic formulation in Volume III requires realizing them as liquid vector spaces. The differential

$$
\bar\partial:\Gamma(X,\mathcal A^{0,q}(E))
\to
\Gamma(X,\mathcal A^{0,q+1}(E))
$$

must be a morphism of liquid objects.

## D.6 Summary

The Dolbeault calculation gives a concrete complex for coherent cohomology. The Serre pairing is compatible with that complex by integration and Stokes' theorem. For the condensed or analytic formulation, one also realizes the topological vector spaces and continuous operators in the liquid derived category.

## Exercises

[Solutions for Appendix D](../SOLUTIONS.md#appendix-d).

**Exercise D.1.** Compute $\bar\partial^2f=0$ directly on $\mathbb C$.

**Exercise D.2.** Write Serre duality for $\mathcal O_X$ on a compact Riemann surface.

**Exercise D.3.** Prove the sign formula of Proposition D.3.
