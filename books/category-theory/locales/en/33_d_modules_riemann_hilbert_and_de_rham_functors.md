# Chapter 33 — $D$-Modules, Riemann–Hilbert, and the de Rham Functor

On the complex line, the trivial connection and the analytic solutions of $s'=s$ both give constant local systems of rank one. Recovering algebraic differential equations from constructible sheaves requires control of singularities at infinity. The Riemann–Hilbert correspondence gives this recovery for regular holonomic modules and takes the standard t-structure on modules to the perverse t-structure of [Chapter 31](31_perverse_sheaves_recollement_and_t_structures.md).

## 33.1 Differential operators and $D_X$-modules

**Definition 33.1.** Let $X$ be a smooth complex algebraic variety or complex manifold of pure dimension, with structure sheaf $\mathcal O_X$ and tangent sheaf $\mathcal T_X$. The sheaf $D_X$ of differential operators is the sheaf of rings generated in $\mathcal{E}nd_{\mathbb C}(\mathcal O_X)$ by the multiplication operators from $\mathcal O_X$ and the derivations from $\mathcal T_X$. In the order filtration, multiplication operators have order $0$ and vector fields have order $1$. Besides the relations for multiplying functions and for $\mathcal O_X$-linearity in vector fields, the generators satisfy

$$
\xi f-f\xi=\xi(f),\qquad \xi\eta-\eta\xi=[\xi,\eta],
$$

where $f\in\mathcal O_X$ and $\xi,\eta\in\mathcal T_X$. In local analytic coordinates or algebraic étale coordinates, each differential operator is uniquely a finite sum $\sum_\alpha a_\alpha\partial^\alpha$. The displayed relations determine multiplication in these coordinates.

**Definition 33.2.** A left $D_X$-module is a sheaf with a left action of $D_X$. Right $D_X$-modules are defined similarly. For geometric algebraic $D_X$-modules, the underlying $\mathcal O_X$-module is required to be quasi-coherent. In the bounded derived category of left modules, write $D^b_{\operatorname{hol}}(D_X)$ and $D^b_{\operatorname{rh}}(D_X)$ for the full subcategories with holonomic and regular holonomic cohomology modules, respectively.

**Proposition 33.3.** A left $D_X$-module is equivalent to an $\mathcal O_X$-module $M$ with an integrable connection

$$
\nabla:M\to\Omega_X^1\otimes_{\mathcal O_X}M
$$

The underlying $\mathcal O_X$-module is arbitrary. Under $D_X$-coherence, finite generation and finite relations are measured over $D_X$. Coherence of the underlying $\mathcal O_X$-module is a separate condition.

**Proof.** Restricting the left $D_X$-action to $\mathcal T_X$ gives, for each vector field $\xi$, an operator $\nabla_\xi:M\to M$ satisfying the Leibniz rule

$$
\nabla_\xi(fm)=\xi(f)m+f\nabla_\xi(m).
$$

This is equivalent to giving a connection. The Lie bracket relation on vector fields in $D_X$ makes the curvature zero, so the connection is flat. Conversely, the action of $\mathcal T_X$ determined by a flat connection extends uniquely with the action of $\mathcal O_X$ to an action of $D_X$ by the defining relations of $D_X$. $\square$

## 33.2 Holonomic and regular holonomic modules

**Definition 33.4.** Choose a good filtration on a coherent $D_X$-module $M$. Its associated graded is a module over $\operatorname{gr}D_X\simeq\operatorname{Sym}\mathcal T_X$. Its support

$$
\operatorname{Char}(M)\subseteq T^*X
$$

is called the characteristic variety. This closed subset is independent of the choice of good filtration. See [Hotta–Takeuchi–Tanisaki, Theorem 2.2.1 and §4.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

**External Theorem 33.5 (Bernstein inequality).** If $M$ is a nonzero coherent $D_X$-module, then

$$
\dim\operatorname{Char}(M)\ge\dim X.
$$

Each irreducible component of the characteristic variety satisfies this dimension bound. In the case of equality, $M$ is called holonomic. The zero module is also declared holonomic. See [Hotta–Takeuchi–Tanisaki, Corollary 2.3.2 and the analytic version in §4.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

**Definition 33.6.** An analytic holonomic $D_X$-module is regular if it locally admits a good filtration $F$ such that an operator of order $m$ whose principal symbol vanishes on $\operatorname{Char}(M)$ sends $F_kM$ into $F_{k+m-1}M$. The algebraic case also requires a test at infinity. Choose a smooth divisor compactification $j:X\hookrightarrow\overline X$. The algebraic module $M$ is regular if and only if $(j_*M)^{an}$ is regular. For a rank-one connection on a smooth curve, this means that at each boundary point a meromorphic basis can make the connection form have at most a simple pole. See [Hotta–Takeuchi–Tanisaki, Definition 6.1.8, Theorem 6.1.12, and §5.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

**Proposition 33.7.** If $X$ is a point, then $D_X\simeq\mathbb C$, and regular holonomic $D_X$-modules are exactly finite-dimensional complex vector spaces.

**Proof.** On a point, $\mathcal O_X=\mathbb C$ and the tangent sheaf vanishes, so $D_X=\mathbb C$. Coherence, holonomicity, and regularity together reduce to the condition of being a finite-dimensional $\mathbb C$-vector space. $\square$

## 33.3 The de Rham and solution functors

**Definition 33.8.** For a left $D_X$-module $M$, the normalized analytic de Rham complex is

$$
\operatorname{DR}_X(M)=
\left[
M^{an}\to\Omega_{X^{an}}^1\otimes_{\mathcal O_{X^{an}}}M^{an}\to\cdots\to
\Omega_{X^{an}}^{\dim X}\otimes_{\mathcal O_{X^{an}}}M^{an}
\right][\dim X],
$$

The connection gives the differential, with the first term inside the brackets in degree zero. When $X$ is a complex manifold we omit the analytification notation. The shift places holonomic modules in the perverse heart. [Hotta–Takeuchi–Tanisaki, Theorems 4.6.6 and 4.7.7](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf)

**Definition 33.9.** The contravariant solution complex with the same normalization is

$$
\operatorname{Sol}_X(M)=
\mathbb R\mathcal Hom_{D_{X^{an}}}(M^{an},\mathcal O_{X^{an}})[\dim X].
$$

Write $\mathbb D^{\mathrm{sh}}$ for Verdier duality on sheaves and $\mathbb D^D$ for holonomic duality. For holonomic complexes, $\operatorname{Sol}_X\simeq\operatorname{DR}_X\circ\mathbb D_X^D\simeq\mathbb D_{X^{an}}^{\mathrm{sh}}\circ\operatorname{DR}_X$. Contravariance in the first variable makes the solution functor reverse arrows. See [Hotta–Takeuchi–Tanisaki, Proposition 4.2.1, Corollary 4.6.5, and Proposition 4.7.9](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

**Proposition 33.10.** For the trivial connection $M=(\mathcal O_X,d)$,

$$
\operatorname{DR}_X(M)\simeq\mathbb C_X[\dim X].
$$

**Proof.** This is the analytic de Rham complex

$$
\mathcal O_X\to\Omega_X^1\to\cdots\to\Omega_X^{\dim X}.
$$

The Poincaré lemma gives a local analytic quasi-isomorphism with the constant sheaf $\mathbb C_X$. Shifting by $[\dim X]$ as in the definition gives the result. $\square$

**External Theorem 33.11 (Riemann–Hilbert correspondence).** If $X$ is a smooth complex algebraic variety, use sheaves on $X^{an}$, with a compatible algebraic stratification and finite-dimensional stalks of the cohomology sheaves. If $X$ is a complex manifold, use complex analytically constructible complexes and omit analytification. The de Rham functor gives a covariant equivalence

$$
D^b_{\operatorname{rh}}(D_X)\xrightarrow{\sim}D^b_c(X^{an},\mathbb C),
$$

while the solution functor gives the corresponding contravariant equivalence

$$
D^b_{\operatorname{rh}}(D_X)^{op}\xrightarrow{\sim}D^b_c(X^{an},\mathbb C).
$$

With the shift $[\dim X]$ used here, $\operatorname{DR}_X$ takes the standard t-structure on modules to the perverse t-structure, giving a covariant equivalence between regular holonomic modules and perverse sheaves. The functor $\operatorname{Sol}_X$ gives a contravariant equivalence between the two hearts. See [Hotta–Takeuchi–Tanisaki, Theorems 7.2.1–7.2.2, Corollary 7.2.4, and Theorem 7.2.5](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

On $X=\mathbb A^1_\mathbb C$, take the rank-one connection $M_\lambda=(\mathcal O_X,d-\lambda\,dx)$ with $\lambda\in\mathbb C$. In the order filtration, its generator satisfies $(\partial_x+\lambda)e=0$, so its associated graded module is $\mathbb C[x,\xi]/(\xi)$. The characteristic variety is the zero section, so $M_\lambda$ is holonomic. Analytic horizontal sections are generated by $e^{\lambda x}$, so all $\operatorname{DR}(M_\lambda)$ equal $\mathbb C_{X^{an}}[1]$.

For a morphism $M_\lambda\to M_\mu$, the underlying algebraic module map is multiplication by a polynomial $a(x)$. Compatibility with the connections requires $a'=(\mu-\lambda)a$. When $\lambda\ne\mu$, comparing degrees yields $a=0$, so distinct parameters give algebraic modules with no nonzero maps between them. In the coordinate $t=1/x$ at infinity, the connection form is $\lambda\,dt/t^2$. Changing basis by a meromorphic function $t^m u(t)$ with $u(0)\ne0$ adds only $m\,dt/t+du/u$. If $\lambda\ne0$, the double pole persists and the algebraic module is irregular at infinity. Thus the analytic de Rham functor is no longer full on all algebraic holonomic modules.

## 33.4 The six operations and $D$-modules

**External Theorem 33.12.** For a morphism $f:X\to Y$ between smooth complex algebraic varieties, in the bounded regular holonomic category of left $D$-modules write $f_+$ for derived direct image and $f_D^!$ for the shifted extraordinary inverse image, denoted $f^\dagger$ in the cited reference. Define

$$
f_{D,!}=\mathbb D_Y^D f_+\mathbb D_X^D,\qquad
f_D^*=\mathbb D_X^D f_D^!\mathbb D_Y^D.
$$

All four functors preserve bounded regular holonomic complexes. Under the normalized $\operatorname{DR}$ they correspond to the following sheaf operations, where $g=f^{an}$:

| On $D$-modules | On sheaves |
| --- | --- |
| $f_+$ | $Rg_*$ |
| $f_{D,!}$ | $Rg_!$ |
| $f_D^!$ | $g^!$ |
| $f_D^*$ | $g^{-1}$ |

This transports the two geometric adjunctions from [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) to $f_D^*\dashv f_+$ and $f_{D,!}\dashv f_D^!$. See [Hotta–Takeuchi–Tanisaki, Theorems 6.1.5 and 7.1.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

For analytic maps of complex manifolds, properness is sufficient for direct image to stay in the bounded regular holonomic category. Finiteness can fail. For example, map a disjoint union of countably many points to a point. The constant rank-one module on the source is regular holonomic, but its direct image has the infinite-dimensional vector space $\prod_{n\ge0}\mathbb C$. See [Hotta–Takeuchi–Tanisaki, Theorems 4.2.5 and 6.1.11](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

**Proposition 33.13.** If $f:X\to Y$ is proper, Riemann–Hilbert identifies the $D$-module direct image with the sheaf direct image.

**Proof.** Set $g=f^{an}$. Theorem 33.12 gives $\operatorname{DR}_Y(f_+M)\simeq Rg_*\operatorname{DR}_X(M)$. Properness of $g$ gives $Rg_!\simeq Rg_*$. In the analytic setting the analogous comparison uses analytic direct image, and properness ensures the output still has regular holonomic cohomology. $\square$

## 33.5 Kashiwara equivalence and closed embeddings

**External Theorem 33.14 (Kashiwara equivalence).** Let $i:Z\hookrightarrow X$ be a closed embedding of smooth complex algebraic varieties. Then $i_+$ is an exact equivalence between $D_Z$-modules with quasi-coherent underlying modules and $D_X$-modules with quasi-coherent underlying modules supported on $Z$. It restricts to coherent modules. For a closed embedding of complex manifolds, one can use the coherent version. The bounded regular holonomic version identifies $D^b_{\operatorname{rh}}(D_Z)$ with the full subcategory of $D^b_{\operatorname{rh}}(D_X)$ whose cohomology is supported on $Z$. See [Hotta–Takeuchi–Tanisaki, Theorem 1.6.1](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf) and [Schapira, *An introduction to D-modules*, Theorem 2.5.6](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/lectnotes/Dmod.pdf#page=45).

**Corollary 33.15.** In the regular holonomic setting, Kashiwara equivalence corresponds to the part of the sheaf recollement supported on the closed complement.

**Proof.** On the sheaf side, $i_*$ for the closed embedding $i$ embeds $D(Z)$ fully faithfully into the objects supported on $Z$. On the $D$-module side, Kashiwara equivalence identifies $D_Z$-modules with $D_X$-modules on $X$ supported on $Z$. Compatibility with Riemann–Hilbert identifies these descriptions, making Kashiwara equivalence an algebraic model of the closed part of the recollement. $\square$

## 33.6 Transporting structure along equivalences

**Proposition 33.16 (Transport of t-structures).** Let $\Phi:\mathcal C\simeq\mathcal D$ be an equivalence of stable $\infty$-categories, with t-structure $(\mathcal D_{\le0},\mathcal D_{\ge0})$ on $\mathcal D$. Define

$$
\mathcal C_{\le0}=\{X\in\mathcal C\mid \Phi X\in\mathcal D_{\le0}\},
\qquad
\mathcal C_{\ge0}=\{X\in\mathcal C\mid \Phi X\in\mathcal D_{\ge0}\}.
$$

This gives a t-structure on $\mathcal C$, and $\Phi$ restricts to an equivalence of hearts

$$
\mathcal C^\heartsuit\simeq\mathcal D^\heartsuit.
$$

**Proof.** The three t-structure axioms are reflected individually by $\Phi$. Closure under shifts follows from $\Phi(X[1])\simeq(\Phi X)[1]$. Orthogonality follows from the equivalence of mapping spaces

$$
\operatorname{Map}_{\mathcal C}(X,Y)\simeq
\operatorname{Map}_{\mathcal D}(\Phi X,\Phi Y).
$$

For any $X\in\mathcal C$, take the truncation triangle of $\Phi X$ in $\mathcal D$

$$
\tau_{\le0}\Phi X\to \Phi X\to \tau_{\ge1}\Phi X.
$$

and apply the quasi-inverse $\Psi$ to obtain a truncation triangle in $\mathcal C$. This gives a t-structure on $\mathcal C$. Its heart is the intersection of the two halves, which $\Phi$ sends to $\mathcal D^\heartsuit$ by definition. The quasi-inverse yields the reverse equivalence. $\square$

**Proposition 33.17 (Transport of adjunctions).** Let $\Phi_X:\mathcal C_X\simeq\mathcal D_X$ and $\Phi_Y:\mathcal C_Y\simeq\mathcal D_Y$ be equivalences. If $F:\mathcal C_X\to\mathcal C_Y$ has a right adjoint $G$, then

$$
\widetilde F=\Phi_YF\Phi_X^{-1}:\mathcal D_X\to\mathcal D_Y
$$

has right adjoint

$$
\widetilde G=\Phi_XG\Phi_Y^{-1}.
$$

**Proof.** For $A\in\mathcal D_X$ and $B\in\mathcal D_Y$, let $A'=\Phi_X^{-1}A$ and $B'=\Phi_Y^{-1}B$. There are natural equivalences of mapping spaces

$$
\operatorname{Map}_{\mathcal D_Y}(\widetilde F A,B)
\simeq
\operatorname{Map}_{\mathcal C_Y}(FA',B')
\simeq
\operatorname{Map}_{\mathcal C_X}(A',GB')
\simeq
\operatorname{Map}_{\mathcal D_X}(A,\widetilde G B).
$$

This is the defining property of $\widetilde F\dashv\widetilde G$. The proposition explains transport along equivalences. The existence of the six operations for $D$-modules is the external input in Theorem 33.12. $\square$

## 33.7 Differential equations and constructible sheaves

For a closed embedding, $i_+$ corresponds under Riemann–Hilbert to the functor $i_*$ on sheaves supported on the closed complement. On the perverse heart, Chapter 31 gives the sheaf-theoretic description of this subcategory by its closed-support criterion.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-33)

<div data-mb-exercise="ct-33-1">

**Exercise 33.1.** Define the sheaf of differential operators $D_X$.

</div>

<div data-mb-exercise="ct-33-2">

**Exercise 33.2.** Explain how left $D_X$-modules are related to flat connections.

</div>

<div data-mb-exercise="ct-33-3">

**Exercise 33.3.** Define the characteristic variety.

</div>

<div data-mb-exercise="ct-33-4">

**Exercise 33.4.** State the Bernstein inequality and the holonomicity condition.

</div>

<div data-mb-exercise="ct-33-5">

**Exercise 33.5.** Describe regular holonomic $D$-modules on a point.

</div>

<div data-mb-exercise="ct-33-6">

**Exercise 33.6.** Define the de Rham complex $\operatorname{DR}_X(M)$.

</div>

<div data-mb-exercise="ct-33-7">

**Exercise 33.7.** Compute the de Rham complex of the trivial connection.

</div>

<div data-mb-exercise="ct-33-8">

**Exercise 33.8.** State the two variance conventions of the Riemann–Hilbert correspondence. Compute the analytic de Rham complex of the algebraic connection $d-dx$ and test whether it is regular at infinity.

</div>

<div data-mb-exercise="ct-33-9">

**Exercise 33.9.** Explain the equivalence between the hearts of regular holonomic $D$-modules and perverse sheaves.

</div>

<div data-mb-exercise="ct-33-10">

**Exercise 33.10.** For algebraic regular holonomic modules, identify the sheaf operations corresponding to $f_+$, $f_{D,!}$, $f_D^!$, and $f_D^*$ under Riemann–Hilbert. Explain how the two direct images are related when $f$ is proper.

</div>

<div data-mb-exercise="ct-33-11">

**Exercise 33.11.** State Kashiwara equivalence.

</div>

<div data-mb-exercise="ct-33-12">

**Exercise 33.12.** Explain how Kashiwara equivalence relates to the part of a recollement supported on the closed complement.

</div>

<div data-mb-exercise="ct-33-13">

**Exercise 33.13.** Prove that an equivalence of stable $\infty$-categories transports t-structures and hearts from one side to the other.

</div>

<div data-mb-exercise="ct-33-14">

**Exercise 33.14.** Prove that conjugating by equivalences preserves adjunctions. Explain how this accounts for the compatibility of the six operations under Riemann–Hilbert.

</div>
