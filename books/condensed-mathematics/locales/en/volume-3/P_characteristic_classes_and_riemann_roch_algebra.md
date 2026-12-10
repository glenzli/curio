# Appendix P: Characteristic Classes, the Chern Character, and Riemann–Roch

## P.0 Aim

Chapter 7 and Appendix K use the Chern character, Todd class, and Riemann–Roch. Here we develop the formal algebra they require.

1. Using the axioms for Chern classes.
2. Reducing vector bundle calculations to line bundle roots by the splitting principle.
3. The Chern character and Todd class formulas.
4. Compatibility with direct sums, tensor products, and $K$-theory.
5. The algebraic structure of Riemann–Roch after the geometric inputs are accepted.

Singular and de Rham cohomology, the cycle class map, and Chern–Weil theory are classical geometric inputs.

## P.1 Axioms for Chern Classes

Let $X$ be a compact complex manifold or a smooth proper complex algebraic variety. The total Chern class of a complex vector bundle $E$ is

$$
c(E)=1+c_1(E)+c_2(E)+\cdots+c_r(E),
$$

where $r=\operatorname{rk}E$ and $c_i(E)\in H^{2i}(X,\mathbb Q)$.

We use the following properties as inputs.

1. **Naturality.** For $f:Y\to X$,
   $$
   c(f^*E)=f^*c(E).
   $$
2. **Whitney formula.** For a short exact sequence
   $$
   0\to E'\to E\to E''\to0
   $$
   one has
   $$
   c(E)=c(E')c(E'').
   $$
3. **Normalization for line bundles.** If $L$ is a line bundle, then
   $$
   c(L)=1+c_1(L).
   $$

**Input theorem P.1 (splitting principle).** For any rank-$r$ vector bundle $E$, there is a map $\pi:Y\to X$ with $\pi^*:H^\bullet(X,\mathbb Q)\to H^\bullet(Y,\mathbb Q)$ injective, such that

$$
\pi^*E
$$

admits a filtration whose graded quotients are line bundles $L_1,\ldots,L_r$.

We can consequently write, for calculations of Chern class identities,

$$
c(E)=\prod_{i=1}^r(1+x_i),
\qquad
x_i=c_1(L_i),
$$

where the $x_i$ are the Chern roots.

## P.2 The Chern Character

**Definition P.2.** For Chern roots $x_1,\ldots,x_r$ of $E$, define

$$
\operatorname{ch}(E)=\sum_{i=1}^r e^{x_i}
=
\sum_{k\ge0}\frac1{k!}\sum_{i=1}^r x_i^k.
$$

The symmetric power series descends to a cohomology class on $X$ by the splitting principle.

**Proposition P.3 (additivity for direct sums).** For vector bundles $E,F$,

$$
\operatorname{ch}(E\oplus F)=\operatorname{ch}(E)+\operatorname{ch}(F).
$$

**Proof.** On a splitting space, the roots of $E\oplus F$ are the roots $x_i$ of $E$ together with the roots $y_j$ of $F$. Therefore

$$
\operatorname{ch}(E\oplus F)
=\sum_i e^{x_i}+\sum_j e^{y_j}.
$$

Injectivity in the splitting principle makes the identity descend to $X$.

**Proposition P.4 (multiplicativity for tensor products).** For vector bundles $E,F$,

$$
\operatorname{ch}(E\otimes F)=\operatorname{ch}(E)\operatorname{ch}(F).
$$

**Proof.** On a splitting space, $E=\oplus_iL_i$ and $F=\oplus_jM_j$ have Chern roots $x_i,y_j$, respectively. The line bundle factors of the tensor product are $L_i\otimes M_j$ with roots $x_i+y_j$. Hence

$$
\operatorname{ch}(E\otimes F)
=\sum_{i,j}e^{x_i+y_j}
=\left(\sum_i e^{x_i}\right)\left(\sum_j e^{y_j}\right).
$$

**Corollary P.5.** The Chern character induces a ring homomorphism

$$
\operatorname{ch}:K^0(X)\to H^{even}(X,\mathbb Q).
$$

**Proof.** Direct sums give the addition and tensor products the multiplication of $K^0(X)$. Propositions P.3 and P.4 give compatibility with addition and multiplication. A short exact sequence gives $[E]=[E']+[E'']$ in $K^0$. The Whitney formula or splitting principle shows that its character agrees with the direct sum formula.

## P.3 The Todd Class

**Definition P.6.** For a line bundle root $x$, define the Todd factor

$$
\operatorname{td}(x)=\frac{x}{1-e^{-x}}
=
1+\frac{x}{2}+\frac{x^2}{12}-\frac{x^4}{720}+\cdots.
$$

For a vector bundle $E$ with Chern roots $x_1,\ldots,x_r$, define

$$
\operatorname{td}(E)=\prod_{i=1}^r\frac{x_i}{1-e^{-x_i}}.
$$

**Proposition P.7 (multiplicativity under direct sums).** For vector bundles $E,F$,

$$
\operatorname{td}(E\oplus F)=\operatorname{td}(E)\operatorname{td}(F).
$$

**Proof.** On the splitting space the roots of $E\oplus F$ combine the roots of $E$ and $F$. The Todd class is the product of the Todd factors over the roots, so the equality holds there and descends by the splitting principle.

**Example P.8 (curves).** For a complex curve $X$, keep only cohomological degrees at most two.

$$
\operatorname{td}(T_X)=1+\frac12c_1(T_X).
$$

The terms of higher degree lie in $H^{\ge4}(X)$ and vanish on a complex curve.

## P.4 The Euler Characteristic on $K$-Theory

Suppose $X$ is proper and coherent cohomology is finite-dimensional.

**Definition P.9.** For $E\in K^0(X)$, let

$$
\chi_X(E)=\sum_i(-1)^i\dim H^i(X,E).
$$

**Proposition P.10.** The map $\chi_X:K^0(X)\to\mathbb Z$ is a group homomorphism.

**Proof.** For a short exact sequence

$$
0\to E'\to E\to E''\to0
$$

take the long exact sequence in cohomology. The alternating dimension sum of this finite-dimensional exact sequence is zero, so

$$
\chi(E)=\chi(E')+\chi(E'').
$$

Thus $\chi_X$ respects the relations in $K^0$.

## P.5 The Formal Structure of Riemann–Roch

**Input theorem P.11 (HRR).** For a compact complex manifold $X$ and holomorphic vector bundle $E$,

$$
\chi_X(E)
=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

**Proposition P.12 (the HRR homomorphisms).** For fixed $X$, both sides of the formula define group homomorphisms from $K^0(X)$ to $\mathbb Q$.

**Proof.** Proposition P.10 gives the claim for the left side. On the right, the Chern character is a homomorphism, and multiplication by $\operatorname{td}(T_X)$ and top-degree integration are linear.

**Corollary P.13 (checking on generators).** If $K^0(X)$ is generated by vector bundle classes $[E_\alpha]$ and HRR holds for all $E_\alpha$, it holds for all elements of $K^0(X)$.

**Proof.** By P.12, both sides are homomorphisms. Homomorphisms agreeing on generators agree everywhere.

## P.6 Calculation on $\mathbb P^1$

Let $H\in H^2(\mathbb P^1,\mathbb Q)$ satisfy $\int_{\mathbb P^1}H=1$.

**Proposition P.14.** For $\mathcal O(d)$,

$$
\operatorname{ch}(\mathcal O(d))=1+dH.
$$

**Proof.** The line bundle has Chern root $c_1(\mathcal O(d))=dH$. Since $H^2=0$,

$$
e^{dH}=1+dH.
$$

**Proposition P.15.** For $\mathbb P^1$,

$$
\operatorname{td}(T_{\mathbb P^1})=1+H.
$$

**Proof.** The tangent bundle $T_{\mathbb P^1}$ is a line bundle with $c_1(T_{\mathbb P^1})=2H$. Example P.8 gives

$$
\operatorname{td}(T_{\mathbb P^1})=1+\frac12(2H)=1+H.
$$

**Corollary P.16.** The right-hand side of HRR for $\mathcal O(d)$ equals $d+1$.

**Proof.**

$$
\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^1})
=(1+dH)(1+H)=1+(d+1)H.
$$

Integration in top degree yields $d+1$.

## P.7 Relation to Condensed or Analytic Trace

In the condensed or analytic language, the Euler characteristic is the trace of the identity endomorphism. HRR computes it by integrating characteristic classes.

We prove the formal algebra of the characteristic class expression. The geometric inputs are the following.

1. Construction of Chern classes or the Chern character.
2. Compatibility of the Todd class with the tangent complex.
3. Comparison of trace and integration.
4. Compatibility of pushforward with characteristic classes in Grothendieck–Riemann–Roch.

## P.8 Exercises

[Solutions for Appendix P](../SOLUTIONS.md#appendix-p-2).

**Exercise P.1.** For line bundles $L,M$, prove $\operatorname{ch}(L\otimes M)=\operatorname{ch}(L)\operatorname{ch}(M)$.

**Exercise P.2.** Use the Chern roots to prove $\operatorname{td}(E\oplus F)=\operatorname{td}(E)\operatorname{td}(F)$.

**Exercise P.3.** Let $X$ be a compact connected smooth complex curve of genus $g$, and let $L$ be a line bundle. Reduce the right side of HRR to

$$
\deg L+1-g.
$$

**Exercise P.4.** Identify the HRR input P.11 left open by the formal algebra in this appendix.
