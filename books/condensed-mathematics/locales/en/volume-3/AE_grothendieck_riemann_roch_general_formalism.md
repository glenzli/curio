# Appendix AE: The General Form of Grothendieck–Riemann–Roch

## AE.0 Aim

Appendix U proves HRR for line bundles on $\mathbb P^n$. We state Grothendieck–Riemann–Roch precisely and derive HRR, additivity, and functoriality from it.

We take GRR itself as an input theorem.

## AE.1 K-Theory and the Chern Character

Let $X$ be a smooth proper complex algebraic variety or a compact complex manifold. Write

$$
K^0(X)
$$

for the Grothendieck group of vector bundles.

**Input theorem AE.1 (the Chern character).** There is a ring homomorphism

$$
\operatorname{ch}:K^0(X)\to H^{2\ast}(X,\mathbb Q)
$$

with the following properties.

1. $\operatorname{ch}(E\oplus F)=\operatorname{ch}(E)+\operatorname{ch}(F)$.
2. $\operatorname{ch}(E\otimes F)=\operatorname{ch}(E)\operatorname{ch}(F)$.
3. For a line bundle $L$, $\operatorname{ch}(L)=e^{c_1(L)}$.

**Input theorem AE.2 (the Todd class).** For every vector bundle $E$, there is a class

$$
\operatorname{td}(E)\in H^{2\ast}(X,\mathbb Q)
$$

multiplicative in short exact sequences, and for a line bundle $L$ it satisfies

$$
\operatorname{td}(L)=\frac{x}{1-e^{-x}},
\qquad x=c_1(L).
$$

## AE.2 Statement of GRR

**Input theorem AE.3 (Grothendieck–Riemann–Roch).** Work in either of the settings of External Input Theorem 7.5. For

$$
f:X\to Y
$$

and any $a\in K_0(\operatorname{Perf}(X))$,

$$
\operatorname{ch}([Rf_\ast]a)\operatorname{td}(T_Y)
=
f_\ast\bigl(\operatorname{ch}(a)\operatorname{td}(T_X)\bigr)
$$

in the corresponding singular or Hodge cohomology. The left side first pushes forward in the category of perfect complexes and then takes the $K$-group class. If $E$ is a vector bundle, one can write $[Rf_\ast E]=\sum_i(-1)^i[R^if_\ast E]$ in the coherent $G$-group, since the higher direct images are coherent sheaves.

## AE.3 HRR as the Case of a Map to a Point

**Theorem AE.4 (HRR).** If $X$ is smooth and proper and $E$ is a vector bundle, then

$$
\chi(X,E)
=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

**Proof.** Take $f:X\to *$. The Todd class of a point is $1$, and

$$
[Rf_\ast E]
=
\sum_i(-1)^i[H^i(X,E)]
$$

corresponds to the integer $\chi(X,E)$ in $K^0(*)\cong\mathbb Z$. The formula of AE.3 becomes

$$
\operatorname{ch}(Rf_\ast E)
=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

whose left side is $\chi(X,E)$.

## AE.4 Additivity

**Proposition AE.5.** The map defined by the right side of HRR,

$$
K^0(X)\to\mathbb Q,\qquad
[E]\mapsto\int_X\operatorname{ch}(E)\operatorname{td}(T_X)
$$

is a group homomorphism.

**Proof.** Proposition 7.4 and the Whitney formula make the Chern character additive for short exact sequences. Integration is linear and the Todd class is fixed. For the relation $[E]=[E']+[E'']$ from a short exact sequence we therefore get

$$
\int_X\operatorname{ch}(E)\operatorname{td}(T_X)
=
\int_X(\operatorname{ch}(E')+\operatorname{ch}(E''))\operatorname{td}(T_X).
$$

## AE.5 Compatibility with Composition

**Proposition AE.6.** If $X\xrightarrow fY\xrightarrow gZ$ and the composite are all in one of the settings of AE.3, then GRR is compatible with composition.

**Proof.** Let $E$ be a perfect complex on $X$, with $\operatorname{ch}$ below applied to the class represented by a complex. Apply GRR to $f$.

$$
\operatorname{ch}(Rf_\ast E)\operatorname{td}(T_Y)
=
f_\ast(\operatorname{ch}(E)\operatorname{td}(T_X)).
$$

Apply it next to $g$ and $Rf_\ast E$.

$$
\operatorname{ch}(Rg_\ast Rf_\ast E)\operatorname{td}(T_Z)
=
g_\ast(\operatorname{ch}(Rf_\ast E)\operatorname{td}(T_Y)).
$$

Substitute the first formula and use projection and composition of pushforwards,

$$
g_\ast f_\ast=(g\circ f)_\ast
$$

to get

$$
\operatorname{ch}(R(g\circ f)_\ast E)\operatorname{td}(T_Z)
=
(g\circ f)_\ast(\operatorname{ch}(E)\operatorname{td}(T_X)).
$$

## AE.6 Passage to the Condensed or Analytic Category

In the condensed or analytic framework, GRR requires compatibility of the following structures.

1. $K$-theory of coherent or perfect objects.
2. The trace map and Euler characteristic.
3. Analytic or topological realization of the Chern character.
4. Proper pushforward and $f_!$.
5. Duality and the Todd correction.

Appendix U verifies the model of line bundles on $\mathbb P^n$. This appendix spells out the formal consequences of accepting general GRR.

## Exercises

1. Derive AE.4 from AE.3.
2. Prove AE.5.
3. Identify the two functoriality formulas used in AE.6.
4. Explain why singular spaces call for $G$-theory or the language of perfect complexes.
