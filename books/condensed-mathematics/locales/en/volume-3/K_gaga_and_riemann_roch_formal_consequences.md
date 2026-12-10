# Appendix K: Formal Consequences of GAGA and Riemann–Roch

## K.0 Aim

Chapters 6 and 7 take GAGA and Riemann–Roch as input theorems. Here we prove formal consequences of those inputs.

1. The GAGA equivalence of abelian categories induces an equivalence of bounded derived categories.
2. The cohomology comparison gives a natural isomorphism of $R\Gamma$.
3. GAGA preserves the Euler characteristic.
4. Compatibility of $K$-theory, the Chern character, and the trace gives the Riemann–Roch formula.

Serre GAGA and the constructions of the Chern character and Todd class are external inputs.

## K.1 From Abelian GAGA to Derived GAGA

Let $X$ be a proper $\mathbb C$-scheme and let $X^{an}$ be its analytification. Suppose

$$
\operatorname{an}:\operatorname{Coh}(X)\to\operatorname{Coh}(X^{an})
$$

is an exact equivalence.

**Proposition K.1.** The exact equivalence $\operatorname{an}$ induces an equivalence of triangulated categories

$$
D^b(\operatorname{Coh}(X))
\simeq
D^b(\operatorname{Coh}(X^{an})).
$$

**Proof.** Apply the exact functor termwise to bounded complexes to obtain

$$
K^b(\operatorname{Coh}(X))
\to
K^b(\operatorname{Coh}(X^{an})).
$$

Exactness makes $\operatorname{an}$ preserve acyclic complexes and quasi-isomorphisms. Thus it descends to the derived categories. The termwise exact quasi-inverse of the abelian equivalence descends as well. The two composites are naturally isomorphic to the identity functors, giving the triangulated equivalence.

**Input theorem K.2 (GAGA cohomology comparison).** For every $\mathcal F\in\operatorname{Coh}(X)$ the natural map

$$
H^i(X,\mathcal F)\to H^i(X^{an},\mathcal F^{an})
$$

is an isomorphism.

**Proposition K.3.** Input Theorem K.2 is equivalent to the derived global section comparison

$$
R\Gamma(X,\mathcal F)
\simeq
R\Gamma(X^{an},\mathcal F^{an})
$$

in $D^b(\mathbf C)$ for all coherent sheaves. The same comparison map constructed in Chapter 6 is also an isomorphism for objects in $D^b_{\operatorname{coh}}(X)$.

**Proof.** Taking cohomology of the $R\Gamma$ isomorphism gives K.2. Conversely, for a coherent sheaf $\mathcal F$, the comparison is a quasi-isomorphism because it induces isomorphisms on every cohomology group. An object of $D^b_{\operatorname{coh}}(X)$ is built from finitely many coherent sheaf shifts by cohomological truncation. Flat analytification and both $R\Gamma$ functors are triangulated, so the long exact sequences of the truncation triangles propagate the isomorphism.

## K.2 GAGA Preserves the Euler Characteristic

**Definition K.4.** For $E\in D^b_{\operatorname{coh}}(X)$, let

$$
\chi(X,E)=
\sum_i(-1)^i\dim_\mathbb C H^i(R\Gamma(X,E)).
$$

Properness and coherent finiteness make this sum finite.

**Proposition K.5.** If the $R\Gamma$ comparison of GAGA holds, then

$$
\chi(X,E)=\chi(X^{an},E^{an}).
$$

**Proof.** Proposition K.3 identifies

$$
R\Gamma(X,E)\simeq R\Gamma(X^{an},E^{an})
$$

in $D^b(\mathbf C)$. Isomorphic complexes have isomorphic cohomology groups, hence equal degreewise dimensions and alternating sums.

## K.3 The $K$-Theory Form

Let $K_0(X)$ be the Grothendieck group of coherent sheaves. A short exact sequence

$$
0\to A\to B\to C\to0
$$

gives the relation

$$
[B]=[A]+[C].
$$

**Proposition K.6.** The Euler characteristic defines a group homomorphism

$$
\chi_X:K_0(X)\to\mathbb Z.
$$

**Proof.** A short exact sequence yields a long exact cohomology sequence. In a finite-dimensional long exact sequence, the alternating sum of dimensions is zero. Hence

$$
\chi(B)=\chi(A)+\chi(C).
$$

Thus $\chi$ respects the relations in the Grothendieck group.

**Proposition K.7.** An exact equivalence $\operatorname{an}$ induces an isomorphism

$$
K_0(X)\simeq K_0(X^{an}),
$$

compatible with the Euler characteristic homomorphisms.

**Proof.** An exact equivalence preserves short exact sequences and therefore induces the Grothendieck group isomorphism. Compatibility with Euler characteristics follows from Proposition K.5.

## K.4 The Formal Riemann–Roch Argument

Let $X$ be a compact complex manifold and let $E$ be a holomorphic vector bundle. The Riemann–Roch inputs consist of the following.

1. The Chern character
   $$
   \operatorname{ch}:K^0(X)\to H^{even}(X,\mathbb Q).
   $$
2. The Todd class
   $$
   \operatorname{td}(T_X)\in H^{even}(X,\mathbb Q).
   $$
3. The trace or integration map
   $$
   \int_X:H^{2\dim_\mathbb C X}(X,\mathbb Q)\to\mathbb Q.
   $$
4. The input theorem identifying the Euler characteristic with the characteristic number on the right.

**Proposition K.8.** If the Riemann–Roch input holds for vector bundles and both sides are additive in short exact sequences, then

$$
\chi_X(-)
=
\int_X\operatorname{ch}(-)\operatorname{td}(T_X)
$$

holds as an identity of homomorphisms $K^0(X)\to\mathbb Q$.

**Proof.** The left side is additive by Proposition K.6. On the right, $\operatorname{ch}$ is a homomorphism of $K$-theory groups. Multiplying by the fixed class $\operatorname{td}(T_X)$ and integrating still gives a homomorphism. Two homomorphisms agreeing on the generators given by vector bundles agree on $K^0(X)$.

**Proposition K.9 (the check on $\mathbb P^1$).** If $X=\mathbb P^1$ and $E=\mathcal O(d)$, then

$$
\int_{\mathbb P^1}\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^1})
=
d+1.
$$

**Proof.** Let $H\in H^2(\mathbb P^1,\mathbb Z)$ be the point class with $\int_{\mathbb P^1}H=1$. We have

$$
c_1(\mathcal O(d))=dH,
\qquad
\operatorname{ch}(\mathcal O(d))=e^{dH}=1+dH
$$

because $H^2=0$. Also

$$
c_1(T_{\mathbb P^1})=2H,
\qquad
\operatorname{td}(T_{\mathbb P^1})=1+\frac12c_1(T_{\mathbb P^1})=1+H.
$$

Multiplication gives

$$
(1+dH)(1+H)=1+(d+1)H.
$$

Integration extracts the coefficient of $H$, which is $d+1$.

**Corollary K.10.** The Čech calculation of Appendix H agrees with Riemann–Roch on $\mathbb P^1$.

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

**Proof.** Appendix H proves

$$
h^0(\mathbb P^1,\mathcal O(d))-h^1(\mathbb P^1,\mathcal O(d))=d+1
$$

for every $d\in\mathbb Z$. Proposition K.9 gives the same $d+1$ on the right-hand side of Riemann–Roch.

## K.5 Place in the Condensed or Analytic Formulation

In the condensed or analytic framework, the formal consequences of GAGA and Riemann–Roch take the following form.

1. The analytic derived category is a common target for the algebraic and analytic coherent theories.
2. The $R\Gamma$ comparison is a quasi-isomorphism between models of the same object in that target.
3. The Euler characteristic is the numerical trace of the identity.
4. Riemann–Roch computes that trace from characteristic classes.

**Scope.** The analytic derived category and the compatibility of the Chern character with trace are inputs from Clausen–Scholze and classical Riemann–Roch theory.

## Exercises

[Solutions for Appendix K](../SOLUTIONS.md#appendix-k-1).

**Exercise K.1.** Prove that the quasi-inverse of an exact equivalence is exact.

**Exercise K.2.** Use the long exact sequence to prove additivity of the alternating dimension sum in Proposition K.6.

**Exercise K.3.** Compare the values in Appendix H and Proposition K.9 for $d=-2,-1,0,1$.

**Exercise K.4.** Explain why Proposition K.8 still requires the Riemann–Roch input theorem.
