# Appendix O: From Vector Bundle Duality to the Ext Form for Coherent Sheaves

## O.0 Aim

Chapter 5 states Serre duality first for vector bundles and then in Ext form for coherent sheaves. We prove the conditional statement:

> If a coherent sheaf $\mathcal F$ has a finite locally free resolution and Serre duality for vector bundles is known, then $\mathcal F$ satisfies Ext–Serre duality.

Finite resolutions allow homological algebra to propagate vector bundle duality to coherent sheaves. Existence of global finite resolutions for general coherent sheaves, the dualizing complex on singular spaces, and perfection are external inputs.

## O.1 Finite Locally Free Resolutions

Let $X$ be a compact complex manifold of dimension $n$ and let $\omega_X$ be its canonical bundle.

**Definition O.1.** Here a coherent analytic sheaf $\mathcal F$ has a finite locally free resolution of length $m$ if there is an exact sequence

$$
0\to E^{-m}\to E^{-m+1}\to\cdots\to E^0\to\mathcal F\to0
$$

where each $E^{-i}$ is the sheaf of sections of a holomorphic vector bundle.

Regard $E^\bullet$ as a bounded complex in degrees $[-m,0]$. There is a quasi-isomorphism

$$
E^\bullet\simeq\mathcal F.
$$

**Input O.2.** On a regular scheme in smooth algebraic geometry, coherent sheaves locally have finite free resolutions. On an analytic manifold there are also local finite free resolutions. A global finite resolution requires additional hypotheses.

## O.2 A Model for Derived Hom

**Proposition O.3.** If $\mathcal F\simeq E^\bullet$ as in O.1, then

$$
R\mathcal Hom_X(\mathcal F,\omega_X)
\simeq
\mathcal Hom_X(E^\bullet,\omega_X)
$$

where the right side is the dual complex with terms

$$
\mathcal Hom_X(E^{-i},\omega_X)
\cong
(E^{-i})^\vee\otimes\omega_X
$$

**Proof.** Locally free sheaves compute derived Hom in the first variable. For a finite-rank locally free $E$,

$$
\mathcal Hom_X(E,-)
\cong
E^\vee\otimes -
$$

is exact. The finite locally free resolution therefore computes $R\mathcal Hom_X(-,\omega_X)$ by the displayed model.

**Corollary O.4.** There is a natural isomorphism

$$
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)
\cong
H^{n-i}\left(R\Gamma(X,\mathcal Hom_X(E^\bullet,\omega_X))\right).
$$

**Proof.** By the definition of Ext and Proposition O.3,

$$
\operatorname{Ext}^{k}_X(\mathcal F,\omega_X)
=
H^k R\Gamma R\mathcal Hom_X(\mathcal F,\omega_X).
$$

Take $k=n-i$.

## O.3 Serre Duality for Complexes of Vector Bundles

**Input theorem O.5 (vector bundle Serre duality).** For each holomorphic vector bundle $E$, the natural pairing given by cup product, evaluation, and the Serre trace is perfect,

$$
H^q(X,E)
\times
H^{n-q}(X,E^\vee\otimes\omega_X)
\to
\mathbb C.
$$

or equivalently,

$$
R\Gamma(X,E)
\simeq
R\operatorname{Hom}_\mathbb C
\left(R\Gamma(X,E^\vee\otimes\omega_X),\mathbb C\right)[-n].
$$

**Proposition O.6 (bounded complexes).** Let $E^\bullet$ be a bounded complex of holomorphic vector bundles $E^a$. Assuming O.5, there is a natural derived equivalence

$$
R\Gamma(X,E^\bullet)
\simeq
R\operatorname{Hom}_\mathbb C
\left(
R\Gamma(X,\mathcal Hom_X(E^\bullet,\omega_X)),
\mathbb C
\right)[-n].
$$

**Proof.** Construct one natural map for the induction. Cup product and evaluation give $R\Gamma(X,E^\bullet)\otimes^{\mathbf L}R\Gamma(X,\mathcal Hom_X(E^\bullet,\omega_X))\to R\Gamma(X,\omega_X)$. Compose with the Serre trace $R\Gamma(X,\omega_X)\to\mathbb C[-n]$. The trace is given by truncating to $H^n(X,\omega_X)[-n]$ and using the trace of Chapter 5, since the Dolbeault resolution gives $H^{>n}(X,\omega_X)=0$. The tensor–internal Hom adjunction gives a natural map from the left side to the right.

For a complex concentrated in one degree, $E^a[-a]$, the map is an isomorphism by O.5 and compatibility with shifts. Both sides are triangulated functors, since the two contravariant dualizations on the right compose to a covariant functor. Thus if two of the comparison maps in a truncation triangle are isomorphisms, so is the third. Finite induction on terms gives the result for all bounded $E^\bullet$.

## O.4 The Conditional Ext–Serre Duality Formula

**Theorem O.7 (Ext–Serre duality with a finite resolution).** Assume that $\mathcal F$ is coherent with a finite locally free resolution and assume O.5. Then there is a natural isomorphism

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X).
$$

**Proof.** Choose a finite locally free resolution $E^\bullet\simeq\mathcal F$. By O.6,

$$
R\Gamma(X,E^\bullet)
\simeq
R\operatorname{Hom}_\mathbb C
\left(
R\Gamma(X,\mathcal Hom_X(E^\bullet,\omega_X)),
\mathbb C
\right)[-n].
$$

The left side is equivalent to $R\Gamma(X,\mathcal F)$. By O.3, the expression inside the parentheses on the right is equivalent to

$$
R\Gamma(X,R\mathcal Hom_X(\mathcal F,\omega_X)).
$$

Take the $i$th cohomology and apply the identity for finite-dimensional perfect complexes,

$$
H^i(R\operatorname{Hom}_\mathbb C(C,\mathbb C)[-n])
\cong
H^{n-i}(C)^\vee,
$$

to obtain

$$
H^i(X,\mathcal F)
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)^\vee.
$$

The relevant cohomology and Ext groups are finite-dimensional under O.5 and the finite resolution hypothesis. Taking finite-dimensional linear duals once more gives the claimed form.

**Scope O.8.** The reduction has the following requirements.

1. Induction on the resolution needs finitely many terms.
2. Identifying an object with its double dual uses finite-dimensional cohomology.
3. On a nonsmooth $X$, the role of $\omega_X$ may be played by a dualizing complex.
4. In the six-functor setting of Appendix J, properness identifies $f_!$ on the dualized side with ordinary pushforward.

## O.5 The Same Argument with the Six Operations

In the setting of Appendix J, take $f:X\to *$. Write $f_*$ for derived ordinary pushforward. J.8 gives

$$
R\operatorname{Hom}(f_!F,\mathbb C)
\simeq
f_*R\mathcal Hom(F,f^!\mathbb C).
$$

For proper $f$, $f_!\simeq f_*$. If $F=\mathcal F$ comes from a finite locally free resolution, it is a perfect object. In the smooth compact complex case, the term on the right,

$$
R\mathcal Hom(F,f^!\mathbb C)
$$

corresponds to

$$
R\mathcal Hom(\mathcal F,\omega_X[n]).
$$

Thus O.7 is a complex geometric model of Proposition J.8.

## O.6 Exercises

[Solutions for Appendix O](../SOLUTIONS.md#appendix-o-2).

**Exercise O.1.** Prove $\mathcal Hom(E,-)\cong E^\vee\otimes-$ for a locally free sheaf $E$ of finite rank.

**Exercise O.2.** For a two-term resolution $0\to E^{-1}\xrightarrow{u}E^0\to\mathcal F\to0$, write the two terms and degrees of $\mathcal Hom(E^\bullet,\omega_X)$. Use the J.2 convention to give its differential.

**Exercise O.3.** Check the effect of the shift $[-n]$ on degrees in Theorem O.7.

**Exercise O.4.** Identify which side of the six-functor equivalence in Appendix J contains ordinary pushforward $f_*$ and which contains compactly supported pushforward $f_!$. Give a nonproper structure map for which they differ.
