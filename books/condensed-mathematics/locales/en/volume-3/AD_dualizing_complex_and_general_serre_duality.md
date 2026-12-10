# Appendix AD: Dualizing Complexes and General Serre Duality

## AD.0 Aim

Appendix AA proves Serre duality for vector bundles. A general coherent sheaf requires a dualizing complex. We state general Grothendieck–Serre duality precisely and derive the Ext–Serre pairing used in Volume III.

The existence of a dualizing complex and the Grothendieck duality theorem are inputs.

## AD.1 The Dualizing Complex

**Definition AD.1.** Let $X$ be a proper complex analytic space. An object

$$
\omega_X^\bullet\in D^b_{\operatorname{coh}}(X)
$$

is a dualizing complex if the functor

$$
D_X(-)=R\mathcal Hom_X(-,\omega_X^\bullet)
$$

is an anti-equivalence of $D^b_{\operatorname{coh}}(X)$ and the natural map

$$
\mathcal F\to D_XD_X\mathcal F
$$

is an isomorphism.

**Input theorem AD.2 (existence of dualizing complexes).** A proper complex analytic space $X$ has a dualizing complex $\omega_X^\bullet$.

Use the dualizing complex normalized relative to the structure map $X\to *$. This normalization includes the trace used in AD.3. The biduality condition of AD.1 by itself also holds for shifts of a dualizing complex. On a complex manifold of dimension $n$, the normalized object satisfies

$$
\omega_X^\bullet\simeq\omega_X[n].
$$

## AD.2 Global Duality

**Input theorem AD.3 (Grothendieck–Serre duality over a point).** Let $X$ be a proper complex analytic space and let $\mathcal F\in D^b_{\operatorname{coh}}(X)$. For $\omega_X^\bullet$ normalized relative to a point, there is a natural isomorphism

$$
R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,\mathcal F),\mathbb C)
\simeq
R\Gamma(X,D_X\mathcal F).
$$

compatible with the trace map

$$
R\Gamma(X,\omega_X^\bullet)\to\mathbb C
$$

The classical analytic source for AD.2 and AD.3 is [Ramis–Ruget, *Complexe dualisant et théorèmes de dualité en géométrie analytique complexe*](https://www.numdam.org/item/PMIHES_1970__38__77_0/).

## AD.3 The Ext–Serre Pairing

**Theorem AD.4.** For a compact complex manifold $X$ of dimension $n$ and a coherent analytic sheaf $\mathcal F$, there is a natural perfect pairing

$$
H^i(X,\mathcal F)
\times
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)
\to
\mathbb C.
$$

**Proof.** Apply AD.3 to $\mathcal F$ and use $\omega_X^\bullet\simeq\omega_X[n]$ in the smooth case. The right side is

$$
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X[n])).
$$

with $(-i)$th cohomology

$$
H^{-i}R\Gamma(R\mathcal Hom(\mathcal F,\omega_X[n]))
=
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X).
$$

The left-hand side is the derived dual of $R\Gamma(X,\mathcal F)$. Linear duality for complex vector spaces is exact and contravariant, so its $(-i)$th cohomology is $H^i(X,\mathcal F)^\vee$. Grauert finiteness gives $\dim_{\mathbb C} H^i(X,\mathcal F)<\infty$, so the following isomorphism corresponds to a perfect pairing.

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X),
$$

## AD.4 Recovering the Vector Bundle Case

If $\mathcal F=\mathcal O(E)$ is the sheaf of sections of a vector bundle, then

$$
R\mathcal Hom(\mathcal O(E),\omega_X)
\simeq
\mathcal O(E^\vee)\otimes\omega_X.
$$

Thus AD.4 specializes to

$$
H^i(X,\mathcal O(E))^\vee
\cong
H^{n-i}(X,\mathcal O(E^\vee\otimes\omega_X)),
$$

which is the conclusion of Appendix AA.

## AD.5 Relation to the Six Operations

Let $f:X\to *$. Grothendieck–Serre duality can be written as

$$
R\operatorname{Hom}(Rf_\ast\mathcal F,\mathbb C)
\simeq
Rf_\ast R\mathcal Hom(\mathcal F,f^!\mathbb C).
$$

where

$$
f^!\mathbb C\simeq\omega_X^\bullet.
$$

In the condensed analytic six-functor formalism, Proposition 5.7 uses $f_!\dashv f^!$ to obtain a formula of the same form. The smooth identification of Clausen–Scholze includes the case of a complex manifold mapping to a point. For general singular spaces, we use the classical dualizing complex and its trace as in AD.2 and AD.3.

## Exercises

1. In the case of a smooth curve, write AD.4 as two pairings for $H^0$ and $H^1$.
2. Prove that AD.4 agrees with AA.3 for vector bundles.
3. Identify where finite dimensionality enters the proof of AD.4.
4. Explain which singular cases require a dualizing complex in place of a canonical bundle.
