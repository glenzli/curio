# Chapter 5: From the Integration Pairing to Serre Duality

Chapter 4 left two Laurent coefficients in $H^1(\mathbb P^1,\mathcal O(-3))$. Which global sections extract them separately? The answer comes from the canonical bundle. On a compact complex manifold of dimension $n$, wedge an $E$-valued $(0,i)$-form with an $E^\vee\otimes\omega_X$-valued $(0,n-i)$-form to obtain an integrable $(n,n)$-form. Stokes' theorem first makes the integral descend to cohomology. Nondegeneracy in Serre duality then yields the derived formula. On the projective line we can check it directly by residues.

## 5.1 The Chain-Level Dolbeault Pairing

Let $X$ be a compact complex manifold without boundary, $\dim_\mathbb C X=n$, let $E$ be a holomorphic vector bundle, and let

$$
\omega_X=\Omega_X^n
$$

be the canonical bundle. Put

$$
C^i=\Gamma(X,\mathcal A_X^{0,i}(E)),
\qquad
D^{n-i}
=
\Gamma(X,\mathcal A_X^{0,n-i}(E^\vee\otimes\omega_X)).
$$

Contract the $E$ and $E^\vee$ coefficients, then take the wedge product in the order written. Locally place the holomorphic $n$-form of $\omega_X$ to the right of the antiholomorphic factor, so $\eta\otimes\theta$ corresponds to $\eta\wedge\theta$. This gives

$$
\langle\alpha,\beta\rangle
=
\int_X\operatorname{ev}(\alpha\wedge\beta).
$$

**Proposition 5.1 (chain-level compatibility).** If $\alpha\in C^i$ and $\beta\in D^{n-i-1}$, then

$$
\langle\bar\partial\alpha,\beta\rangle
=
(-1)^{i+1}
\langle\alpha,\bar\partial\beta\rangle.
$$

**Proof.** The Leibniz rule gives

$$
\bar\partial\operatorname{ev}(\alpha\wedge\beta)
=
\operatorname{ev}(\bar\partial\alpha\wedge\beta)
+
(-1)^i
\operatorname{ev}(\alpha\wedge\bar\partial\beta).
$$

The left-hand side is a top-degree $\bar\partial$-exact form. Regard it as the corresponding component of the de Rham differential and apply Stokes' theorem using $\partial X=\varnothing$ to get

$$
\int_X\bar\partial
\operatorname{ev}(\alpha\wedge\beta)=0.
$$

Rearranging gives the identity.

**Corollary 5.2.** Integration induces a well-defined pairing

$$
H^i(X,E)
\times
H^{n-i}(X,E^\vee\otimes\omega_X)
\longrightarrow\mathbb C.
$$

**Proof.** Chapter 3 identifies both groups with Dolbeault cohomology. If $\alpha$ is replaced by $\alpha+\bar\partial a$ and $\beta$ is a cocycle, Proposition 5.1 gives

$$
\langle\bar\partial a,\beta\rangle
=
(-1)^i\langle a,\bar\partial\beta\rangle=0.
$$

If $\beta$ is replaced by $\beta+\bar\partial b$ and $\alpha$ is a cocycle, apply Proposition 5.1 again to move $\bar\partial$ from $b$ to $\alpha$, giving

$$
\langle\alpha,\bar\partial b\rangle
=(-1)^{i+1}\langle\bar\partial\alpha,b\rangle=0.
$$

The pairing therefore depends only on the two cohomology classes.

## 5.2 Perfect Pairings and Derived Duality

For a complex of complex vector spaces $D^\bullet$, take the algebraic linear dual term by term and define

$$
(D^\vee)^k=\operatorname{Hom}_\mathbb C(D^{-k},\mathbb C),
\qquad
d_{D^\vee}(\varphi)=(-1)^{k+1}\varphi\circ d_D.
$$

Linear functionals extend from subspaces to the whole space, so $\operatorname{Hom}_\mathbb C(-,\mathbb C)$ is an exact contravariant functor. Consequently $H^k(D^\vee)\cong H^{-k}(D^\bullet)^\vee$. The displayed complex computes $R\operatorname{Hom}_\mathbb C(D^\bullet,\mathbb C)$, including for a complex of smooth sections whose terms may be infinite-dimensional.

Proposition 5.1 is equivalent to a map of complexes

$$
\Phi:C^\bullet\longrightarrow(D^\bullet)^\vee[-n],
\qquad
\Phi(\alpha)(\beta)=\langle\alpha,\beta\rangle.
$$

In degree $i$, the shift $[-n]$ gives the target differential the sign $(-1)^n(-1)^{i-n+1}=(-1)^{i+1}$, exactly the sign in Proposition 5.1.

**External input theorem 5.3 (Serre duality for vector bundles).** The cohomology pairing above is perfect for every $i$. Its classical proof can use the Hodge star and elliptic regularity. The condensed or analytic version comes from the coherent duality input of Clausen–Scholze. Appendix AA develops the Hodge proof, and Appendix J gives the full passage from chain-level to derived duality.

**Theorem 5.4.** Assuming External Input Theorem 5.3, there is a natural equivalence

$$
R\Gamma(X,E)
\simeq
R\operatorname{Hom}_\mathbb C
\bigl(
R\Gamma(X,E^\vee\otimes\omega_X),\mathbb C
\bigr)[-n].
$$

**Proof.** [Theorem 3.8](03_dolbeault_complexes_and_liquid_modules.md#34-computing-rgamma-with-a-fine-resolution) uses $C^\bullet,D^\bullet$ to compute derived global sections of $E$ and $E^\vee\otimes\omega_X$, respectively. By exactness of dualization, the map $\Phi$ on the $i$th cohomology group is precisely

$$
H^i(X,E)
\longrightarrow
H^{n-i}(X,E^\vee\otimes\omega_X)^\vee.
$$

External Input Theorem 5.3 makes $\Phi$ an isomorphism on every cohomology group, giving the stated derived equivalence. The finiteness result of Chapter 4 also makes both sides perfect complexes.

## 5.3 From Vector Bundles to the Ext Form for Coherent Sheaves

First consider a coherent sheaf with a global finite locally free resolution $\mathcal F\simeq E^\bullet$. For a finite-rank locally free sheaf, derivation of $\mathcal Hom$ in the first variable requires no further resolution, so

$$
R\mathcal Hom_X(\mathcal F,\omega_X)
\simeq
\mathcal Hom_X(E^\bullet,\omega_X).
$$

**Theorem 5.5 (reduction by finite resolutions).** Suppose External Input Theorem 5.3 holds for the vector bundles in the resolution. Then

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X).
$$

**Proof.** First construct the natural pairing for an arbitrary bounded vector bundle complex $P$. The cup product of derived sections and the evaluation map give

$$
R\Gamma(X,P)\otimes^L_{\mathbb C}
 R\Gamma\bigl(X,R\mathcal Hom_X(P,\omega_X)\bigr)
\longrightarrow R\Gamma(X,\omega_X).
$$

On degree $n$ of the complex on the right, the integral of §5.1 gives a map to $\mathbb C$, inducing $R\Gamma(X,\omega_X)\to\mathbb C[-n]$. Stokes' formula makes it vanish on boundaries in degree $n$. For $P$ a vector bundle concentrated in one degree, the wedge product of Dolbeault complexes realizes the cup product and evaluation. The tensor–Hom adjunction therefore gives the same natural map as Theorem 5.4.

Both sides of the natural map are exact covariant functors of $P$, since the two reversals of variance on the right cancel. In a triangle, if the maps for two terms are isomorphisms, so is the third. Using termwise truncations to add the vector bundle terms of $E^\bullet$ one at a time gives

$$
R\Gamma(X,E^\bullet)
\simeq
R\operatorname{Hom}_\mathbb C
\left(
R\Gamma(X,\mathcal Hom(E^\bullet,\omega_X)),
\mathbb C
\right)[-n].
$$

Substitute $E^\bullet\simeq\mathcal F$ and the derived Hom model above, then take the $i$th cohomology group to get

$$
H^i(X,\mathcal F)
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)^\vee.
$$

The spectral sequence of Theorem 4.4 also applies to the dual bounded vector bundle complex, so both groups are finite-dimensional. Taking double duals gives the stated isomorphism.

A general coherent sheaf may lack a global finite vector bundle resolution. On a singular space the relevant object in place of $\omega_X[n]$ is a dualizing complex.

**External input theorem 5.6 (Grothendieck–Serre duality).** For a proper complex analytic space $X$, there is an object $\omega_X^\bullet\in D^b_{\operatorname{coh}}(X)$ giving a natural equivalence for every $\mathcal F\in D^b_{\operatorname{coh}}(X)$,

$$
R\operatorname{Hom}_\mathbb C(R\Gamma(X,\mathcal F),\mathbb C)
\simeq
R\Gamma\bigl(
X,R\mathcal Hom_X(\mathcal F,\omega_X^\bullet)
\bigr).
$$

For a smooth complex manifold of dimension $n$, $\omega_X^\bullet\simeq\omega_X[n]$. Together with Grauert finiteness from Chapter 4, taking cohomology gives a perfect pairing between coherent complexes and their duals. Appendix AD gives the endpoint degrees and the Ext form of Serre duality for a general coherent sheaf. The singular analytic case here uses [classical analytic duality of Ramis–Ruget](https://www.numdam.org/item/PMIHES_1970__38__77_0/).

## 5.4 The Trace as the Counit of an Adjunction

Let $f:X\to Y$, with closed symmetric monoidal stable categories $\mathcal D(X)$ and $\mathcal D(Y)$ at the two ends. Suppose we have

$$
f^*\dashv f_*,
\qquad
f_!\dashv f^!,
$$

and the projection formula

$$
f_!(f^*A\otimes F)\simeq A\otimes f_!F.
$$

Define the trace to be the counit of the second adjunction,

$$
\operatorname{Tr}_f:
f_!f^!\mathbf1\longrightarrow\mathbf1.
$$

**Proposition 5.7 (Hom formula for the six operations).** For $F\in\mathcal D(X)$ and $B\in\mathcal D(Y)$, there is a natural equivalence

$$
f_*R\mathcal Hom_X(F,f^!B)
\simeq
R\mathcal Hom_Y(f_!F,B).
$$

**Proof.** For every $A\in\mathcal D(Y)$, use both adjunctions, closedness, and the projection formula in succession.

$$
\begin{aligned}
\operatorname{Map}\bigl(
A,f_*R\mathcal Hom(F,f^!B)
\bigr)
&\simeq
\operatorname{Map}\bigl(
f^*A,R\mathcal Hom(F,f^!B)
\bigr)\\
&\simeq
\operatorname{Map}(f^*A\otimes F,f^!B)\\
&\simeq
\operatorname{Map}(f_!(f^*A\otimes F),B)\\
&\simeq
\operatorname{Map}(A\otimes f_!F,B)\\
&\simeq
\operatorname{Map}\bigl(
A,R\mathcal Hom(f_!F,B)
\bigr).
\end{aligned}
$$

The equivalence is natural in $A$, so the Yoneda lemma gives the conclusion.

Let $f:X\to *$ with $X$ a compact complex manifold of dimension $n$. In the category of Clausen–Scholze, the proper comparison identifies $f_!\simeq f_*$, and smooth duality gives $f^!\mathbf1\simeq\omega_X[n]$. With $B=\mathbf1$, Proposition 5.7 gives the corresponding liquid duality. Restricting to coherent objects also uses comparison of the coherent realization with classical $R\Gamma$ and $\omega_X[n]$. For a smooth map of relative dimension $n$, the formula is $f^!B\simeq f^*B\otimes_X\Omega^n_{X/Y}[n]$.
[CS26, Theorems 12.15 and 13.6](https://arxiv.org/pdf/2605.11731v1#page=124)

## 5.5 Worked Example: The Residue Matrix on $\mathbb P^1$

Take $d\ge0$. Chapter 4 gives

$$
H^0(\mathbb P^1,\mathcal O(d))
=
\bigoplus_{a=0}^d\mathbb C z^a
$$

and

$$
H^1(\mathbb P^1,\mathcal O(-d-2))
=
\bigoplus_{a=0}^d\mathbb C z^{-a-1}.
$$

Use $dz$ as the frame of the canonical bundle on the $z$-chart and $-dw$ on the $w$-chart. Since $-dw=z^{-2}dz$, its transition function is $z^{-2}$ and $\omega_{\mathbb P^1}\simeq\mathcal O(-2)$. Thus $\mathcal O(-d-2)\otimes\mathcal O(d)=\omega_{\mathbb P^1}$, and a product on the overlap can be written as $g(z)\,dz$. Normalize the Čech trace by the residue,

$$
\operatorname{Tr}[g(z)\,dz]
=
\operatorname{Res}_{z=0}g(z)\,dz
$$

A holomorphic differential from the $z$-chart has only nonnegative powers, while one from the $w$-chart has only powers at most $-2$ when expressed in $dz$. Both have zero residue, so the functional is well-defined on the Čech cokernel. The pairing first multiplies and then takes the residue. On basis elements,

$$
\operatorname{Res}_{z=0}
z^a z^{-b-1}\,dz
=
\delta_{ab}.
$$

In the orders of the two displayed sums, the residue pairing matrix is the identity.

### Normalizing Integration and Residues

Take $d=1$. In the [calculation of Chapter 4](04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology), $[\alpha_k]$ corresponds to the Laurent class $[z^{-k}]$ for $k=1,2$. Write $e_0$ for the frame of $\mathcal O(-3)$ on the $z$-chart. Then $\beta_j=z^j\,dz\otimes e_0^\vee$ for $j=0,1$ corresponds to the section $z^j$ of $\mathcal O(1)$. Contracting the line bundle coefficients gives

$$
\operatorname{Tr}([z^{j-k}\,dz])
=\frac{1}{2\pi i}\int_{\mathbb P^1}\beta_j\wedge\alpha_k
=-\frac{1}{2\pi i}\langle\alpha_k,\beta_j\rangle
=\delta_{j,k-1}.
$$

The minus sign comes from exchanging two forms of total degree one. Order the rows by $([z^{-2}],[z^{-1}])$ and the columns by $(1,z)$. The first row comes from products $z^{-2}dz,z^{-1}dz$, and the second from $z^{-1}dz,dz$. The normalized residue matrix is therefore $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. See [Appendix T](T_projective_space_serre_duality.md) for the higher-dimensional monomial calculation.

## 5.6 The Comparison Question after Duality

The residue above extracts just two Laurent coefficients. The next chapter follows each coefficient through analytification from the algebraic to the analytic Čech complex, then states the general GAGA comparison for proper spaces.

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-5)

<div data-mb-exercise="v3-5-1">

**Exercise 5.1.** Check the signs in Proposition 5.1 degree by degree. Explain how the total degree of $\alpha$ gives the factor $(-1)^i$.

</div>

<div data-mb-exercise="v3-5-2">

**Exercise 5.2.** For $d=2$, give both bases and the complete $3\times3$ pairing matrix in Example 5.5.

</div>

<div data-mb-exercise="v3-5-3">

**Exercise 5.3.** In the proof of Proposition 5.7, indicate which line uses $f^*\dashv f_*$, the tensor–Hom adjunction, $f_!\dashv f^!$, or the projection formula.

</div>
