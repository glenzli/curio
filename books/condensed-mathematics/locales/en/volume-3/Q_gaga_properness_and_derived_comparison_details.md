# Appendix Q: Properness, Counterexamples, and Derived Comparison in GAGA

## Q.0 Aim

Chapter 6 takes GAGA as an input. This appendix develops three points.

1. Properness is essential.
2. The equivalence of coherent abelian categories extends to their bounded derived categories.
3. Cohomology comparison is equivalent to $R\Gamma$ comparison.

Serre GAGA remains an input. We prove its formal consequences and give a counterexample without properness.

## Q.1 A Nonproper Counterexample: The Affine Line

Let

$$
X=\mathbb A^1_\mathbb C,
\qquad
X^{an}=\mathbb C.
$$

The algebraic global functions form

$$
\Gamma(X,\mathcal O_X)=\mathbb C[z].
$$

and the analytic global functions form

$$
\Gamma(X^{an},\mathcal O_{X^{an}})=\mathcal O(\mathbb C),
$$

the ring of entire functions.

**Proposition Q.1.** The natural map

$$
\mathbb C[z]\to\mathcal O(\mathbb C)
$$

is not surjective.

**Proof.** The function $e^z$ is entire. A polynomial has polynomial growth at infinity, while $e^x$ along the real axis grows faster than every polynomial. Hence $e^z\notin\mathbb C[z]$.

**Corollary Q.2.** On $X=\mathbb A^1_\mathbb C$, the comparison of global sections for algebraic and analytic coherent sheaves can fail.

**Proof.** The comparison for the structure sheaf $\mathcal O$ is already not an isomorphism.

## Q.2 From an Exact Equivalence to a Derived Equivalence

Let $\mathcal A,\mathcal B$ be abelian categories and $F:\mathcal A\to\mathcal B$ an exact equivalence.

**Proposition Q.3.** The functor $F$ induces a triangulated equivalence

$$
D^b(\mathcal A)\simeq D^b(\mathcal B).
$$

**Proof.** Applying $F$ termwise to bounded complexes gives

$$
C^b(\mathcal A)\to C^b(\mathcal B).
$$

Exactness makes $K^\bullet$ acyclic if and only if $F(K^\bullet)$ is acyclic, so $F$ preserves and reflects quasi-isomorphisms. It descends to the derived categories obtained by localization. An exact quasi-inverse $G$ likewise induces $D^b(\mathcal B)\to D^b(\mathcal A)$. The two composites are naturally isomorphic to the identity functors.

## Q.3 From Cohomology Comparison to $R\Gamma$ Comparison

Let $X$ be a proper $\mathbb C$-scheme and $\operatorname{an}$ the analytification functor. Suppose GAGA gives an isomorphism on cohomology for each coherent sheaf $\mathcal F$,

$$
H^i(X,\mathcal F)\cong H^i(X^{an},\mathcal F^{an}).
$$

**Proposition Q.4.** For every $\mathcal F\in\operatorname{Coh}(X)$ the natural map

$$
R\Gamma(X,\mathcal F)
\to
R\Gamma(X^{an},\mathcal F^{an})
$$

is an isomorphism in $D^b(\mathbb C)$.

**Proof.** Both sides are bounded complexes of complex vector spaces. A map of complexes is a quasi-isomorphism if it induces an isomorphism on every cohomology group. That condition is the hypothesis.

**Proposition Q.5.** The natural comparison constructed in Proposition 6.4 is an isomorphism for all

$$
E\in D^b(\operatorname{Coh}(X))
$$

**Proof.** Let $\mathcal T$ be the full subcategory of objects for which

$$
R\Gamma(X,E)\to R\Gamma(X^{an},E^{an})
$$

is an isomorphism. It is closed under shifts and taking the third term of a distinguished triangle when two terms belong to it, since $R\Gamma$ is triangulated and isomorphisms in triangles satisfy two-out-of-three. It contains each coherent sheaf in degree zero. The filtration by brutal truncations constructs any bounded complex by finitely many cones from shifted terms. Thus $\mathcal T=D^b(\operatorname{Coh}(X))$.

## Q.4 Compatibility of Euler Characteristics

**Corollary Q.6.** If $E\in D^b(\operatorname{Coh}(X))$, then

$$
\chi(X,E)=\chi(X^{an},E^{an}).
$$

**Proof.** By Proposition Q.5 the derived global sections are isomorphic, so the cohomology dimensions agree in every degree and give the same alternating sum.

## Q.5 Scope of the Condensed or Analytic Comparison

Proposition Q.3 derives bounded complexes inside the category of coherent sheaves. The category $D^b_{\operatorname{coh}}(X)$ is instead the full subcategory of the derived category of all $\mathcal O_X$-modules whose cohomology is bounded and coherent. Corollary 6.7 obtains the latter comparison by using Ext groups and truncation triangles. External Input Theorem 6.6 also records a pseudo-coherent equivalence in the liquid category.

External Input Theorem 6.6 gives the Clausen–Scholze liquid quasi-coherent equivalence for proper complex algebraic schemes. Q.4 and Q.5 give classical global section comparison. Stronger comparisons of relative trace or duality require the conditions in Chapters 5 and 8.

## Q.6 Exercises

[Solutions for Appendix Q](../SOLUTIONS.md#appendix-q).

**Exercise Q.1.** Prove that $\sin z$ is another entire nonpolynomial function on $\mathbb C$.

**Exercise Q.2.** Explain why an exact quasi-inverse exists in Proposition Q.3.

**Exercise Q.3.** Use the brutal filtration to show that a bounded complex is built from shifts of its terms by finitely many cones.

**Exercise Q.4.** Explain where Corollary Q.6 needs coherent cohomology to be finite-dimensional and bounded.
