# Chapter 4: Why Coherent Cohomology Becomes Finite-Dimensional

The analytic Čech complex for $\mathcal O(-3)$ on the projective line consists of infinite-dimensional function spaces. The calculation in §4.5 shows why eliminating the two tails of the Laurent series leaves only two coefficients. For general compact complex manifolds and holomorphic vector bundles, finiteness comes from the finite-dimensional harmonic representatives given by the Hodge–Fredholm theorem. For coherent sheaves it follows either by propagating finiteness through a finite locally free resolution or by applying Grauert's theorem directly.

## 4.1 Čech Computation Alone Does Not Give Finiteness

If $\mathfrak U=\{U_i\}$ is a finite Stein cover whose nonempty finite intersections are Stein, Cartan's Theorem B gives

$$
R\Gamma(X,\mathcal F)
\simeq
C^\bullet(\mathfrak U,\mathcal F)
$$

for a coherent sheaf $\mathcal F$. First Theorem B removes higher cohomology on the intersections. The Čech comparison then gives the displayed equivalence. Even for the disk $U=\Delta$,

$$
\mathcal O(\Delta)
=
\left\{
\sum_{m\ge0}a_mz^m:
\text{the power series converges on }\Delta
\right\}
$$

contains infinitely many linearly independent monomials and is already the degree-zero cohomology of the Čech complex for that single chart. Finiteness for a general compact complex space requires additional analytic or geometric input.
[Cartan's Theorem B and Čech comparison in Appendix V](V_stein_cartan_and_coherent_sheaf_tools.md)

## 4.2 The Hodge–Fredholm Mechanism

Let

$$
\cdots\to H^{q-1}\xrightarrow{d_{q-1}}H^q
\xrightarrow{d_q}H^{q+1}\to\cdots
$$

be a Hilbert complex with closed densely defined operators $d_q$ satisfying $d_qd_{q-1}=0$. Define

$$
\Delta_q=d_{q-1}d_{q-1}^*+d_q^*d_q,
\qquad
\mathcal H^q=\ker\Delta_q.
$$

By the definition of the adjoint, for $x$ in the domain of $\Delta_q$,

$$
\langle\Delta_qx,x\rangle
=
\|d_qx\|^2+\|d_{q-1}^*x\|^2,
$$

so $\mathcal H^q=\ker d_q\cap\ker d_{q-1}^*$.

**External input theorem 4.1 (elliptic Hodge–Fredholm theorem).** For a compact Hermitian complex manifold $X$ and a holomorphic vector bundle $E$ with a Hermitian metric, the Dolbeault Laplacian $\Delta_{\bar\partial,q}:W^{s+2}\to W^s$ is Fredholm, where $W^s$ denotes the Sobolev space of $E$-valued $(0,q)$-forms and $s$ is a nonnegative integer. In $H^q=W^0=L^2$, the closed Dolbeault operator and its Hilbert adjoint give the orthogonal decomposition

$$
H^q
=
\operatorname{im}\bar\partial_{q-1}
\oplus
\mathcal H^{0,q}(X,E)
\oplus
\operatorname{im}\bar\partial_q^*.
$$

Both images are closed and $\mathcal H^{0,q}(X,E)$ is finite-dimensional. Elliptic regularity makes the harmonic Sobolev vectors smooth. Let $P_q$ denote the harmonic projection. The Green operator $G_q$ is the inverse of $\Delta_q$ on the orthogonal complement of the harmonic space and zero on the harmonic part. It maps smooth forms continuously to smooth forms and satisfies $\Delta_qG_q=1-P_q$.
[Demailly, Chapter VI, §2, Sobolev decompositions (2.7)–(2.8), p. 290](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=290) ·
[Chapter VI, Theorem (7.1), smooth Dolbeault decomposition, p. 309](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=309)

**Proposition 4.2.** Under External Input Theorem 4.1, the natural map

$$
\mathcal H^{0,q}(X,E)
\longrightarrow
H^q\bigl(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial\bigr)
$$

is an isomorphism.

**Proof.** A harmonic form $h$ that is a boundary $h=\bar\partial a$ lies in both the harmonic summand and the $\operatorname{im}\bar\partial$ summand of the orthogonal direct sum. Thus $h=0$, proving injectivity.

Conversely, take a closed smooth form $x$. Using $\Delta_qG_q=1-P_q$, decompose it as

$$
x=P_qx+\bar\partial_{q-1}\bar\partial_{q-1}^*G_qx
       +\bar\partial_q^*\bar\partial_q G_qx .
$$

The last term is orthogonal to $\ker\bar\partial_q$, because $\langle y,\bar\partial_q^*b\rangle=\langle\bar\partial_qy,b\rangle=0$ for $y\in\ker\bar\partial_q$. The first two terms and $x$ are all closed, so the last term is zero. We have $x-P_qx=\bar\partial_{q-1}a$ with smooth preimage $a=\bar\partial_{q-1}^*G_qx$. Every class therefore has a smooth harmonic representative.

Chapter 3's Dolbeault computation and the harmonic representative theorem together give the vector bundle case.

**Corollary 4.3.** If $X$ is compact and $E$ is a holomorphic vector bundle, then $H^q(X,\mathcal O(E))$ is finite-dimensional.

**Proof.** Theorem 3.8 identifies sheaf cohomology with Dolbeault cohomology. Proposition 4.2 identifies the latter with the finite-dimensional harmonic space in External Input Theorem 4.1.

## 4.3 How a Finite Resolution Propagates Finiteness

Suppose a coherent sheaf $\mathcal F$ has a global finite locally free resolution

$$
E^{-m}\to\cdots\to E^0\to\mathcal F\to0.
$$

Putting $E^\bullet$ in degrees $[-m,0]$ gives $E^\bullet\simeq\mathcal F$.

**Theorem 4.4.** If all the $H^q(X,E^p)$ are finite-dimensional, so are all the $H^k(X,\mathcal F)$.

**Proof.** Use the bounded hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E^p)
\Longrightarrow
\mathbb H^{p+q}(X,E^\bullet)
=
H^{p+q}(X,\mathcal F).
$$

Since $E^\bullet$ is bounded, only finitely many values of $p$ and thus finitely many terms contribute to a fixed total degree. The page $E_1^{p,q}$ is finite-dimensional by hypothesis. Each subsequent page satisfies

$$
E_{r+1}^{p,q}
=
\ker(d_r:E_r^{p,q}\to E_r^{p+r,q-r+1})
/
\operatorname{im}(d_r:E_r^{p-r,q+r-1}\to E_r^{p,q}),
$$

so it remains a finite-dimensional subquotient. Convergence gives $H^k(X,\mathcal F)$ a finite filtration with graded pieces $E_\infty^{p,k-p}$. An extension of finitely many finite-dimensional pieces is finite-dimensional.

For a resolution of length one, the mechanism is the long exact cohomology sequence of

$$
0\to E^{-1}\to E^0\to\mathcal F\to0
$$

In that sequence $H^q(\mathcal F)$ is an extension of a finite-dimensional kernel by a finite-dimensional cokernel. Appendix M gives the general finite-filtration and two-out-of-three arguments. Appendix X writes out the full hypercohomology calculation of this example.

A global resolution is an additional hypothesis beyond the local resolutions in Chapter 2. The general statement uses the following deeper input.

**External input theorem 4.5 (Cartan–Serre–Grauert finiteness).** If $X$ is a compact complex space and $\mathcal F$ a coherent analytic sheaf, each $H^q(X,\mathcal F)$ is a finite-dimensional complex vector space, with only finitely many nonzero degrees.

For $f:X\to *$, Grauert's direct image theorem gives finiteness in each degree. Compactness gives finite complex dimension of $X$, and coherent cohomology vanishes for $q>\dim X$.
[Appendix AC](AC_grauert_direct_image_and_finiteness.md) ·
[Demailly, Chapter IX, Corollary (4.15)(a), p. 428](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=428)

For a coherent sheaf $\mathcal F$ with a global finite vector bundle resolution on a complex manifold, Theorem 4.4 and Corollary 4.3 give the reduction within these lectures. External Input Theorem 4.5 covers the general case without such a global resolution.

The relative input of Clausen–Scholze gives a separate categorical conclusion. In their definition of complex analytic spaces, pushforward $f_*:C_X\to C_Y$ along a proper map without boundary $f:X\to Y$ preserves the subcategories $D_{\mathrm{pc}}$ of pseudo-coherent complexes. Taking $Y=*$ gives finite-dimensional cohomology in each degree by pseudo-coherence. Perfection or an Euler characteristic also requires cohomology in only finitely many degrees. Their lectures use finite cohomological dimension to control this for vector bundles on compact complex manifolds.
[CS26, Theorem 12.18](https://arxiv.org/pdf/2605.11731v1#page=119) ·
[Start of Lecture XIV](https://arxiv.org/html/2605.11731v1#S14)

## 4.4 Finite Cohomology and Perfect Complexes over a Point

Write $D(\mathbb C)$ for the derived category of complex vector spaces.

**Proposition 4.6.** A complex $C^\bullet$ of complex vector spaces is perfect if and only if all its cohomology is finite-dimensional and only finitely many degrees are nonzero. For arbitrary $C^\bullet$ there is a noncanonical isomorphism in $D(\mathbb C)$,

$$
C^\bullet
\simeq
\bigoplus_q H^q(C^\bullet)[-q].
$$

**Proof.** Put $Z^q=\ker d^q$ and $B^q=\operatorname{im}d^{q-1}$. Short exact sequences of vector spaces split. Choose

$$
Z^q=B^q\oplus H_q,
\qquad
C^q=Z^q\oplus L^q,
$$

where $H_q\cong H^q(C^\bullet)$. The restricted differential $d^q:L^q\to B^{q+1}$ is an isomorphism. It is surjective by the definition of $B^{q+1}$, and its kernel is $L^q\cap Z^q=0$. Thus $C^\bullet$ splits as a direct sum of the zero-differential complex $\bigoplus_qH_q[-q]$ and the two-term isomorphism complexes $L^q\xrightarrow{\sim}B^{q+1}$. Only the neighboring two-term complexes occur in each degree, so their contractions can be added degreewise even when $C^\bullet$ is unbounded. Removing the contractible summands gives the claimed isomorphism. If only finitely many $H_q$ are nonzero and each is finite-dimensional, the right-hand side is a perfect model. Conversely, the cohomology of a bounded finite-dimensional complex consists of finite-dimensional subquotients in a bounded range.

**Corollary 4.7 (formal consequence for the condensed model).** Under the hypotheses of External Input Theorem 4.1, the $q$th cohomology of $R\Gamma_{\mathrm{Dol},p}(X,E)$ is $\underline{\mathcal H^{0,q}(X,E)}$, and the complex is a perfect liquid object. Give the harmonic space its usual finite-dimensional topology. For a general coherent sheaf $\mathcal F$, suppose there is an exact unital realization $\iota:\operatorname{Perf}(\mathbb C)\to D_{\mathrm{an}}(*)$ and a comparison isomorphism $\iota(R\Gamma(X,\mathcal F))\simeq R\Gamma_{\mathrm{an}}(X,\mathcal F)$. Then External Input Theorem 4.5 likewise gives a perfect analytic object.

**Proof.** By the decomposition of Proposition 4.2, the boundaries in the complex of smooth forms are exactly $\ker\bar\partial_q\cap\ker P_q$, a closed subspace of the Fréchet space. The projection $P_q$ gives a topological isomorphism $Z^q/B^q\simeq\mathcal H^{0,q}(X,E)$, with inverse induced by the continuous inclusion of harmonic forms. The Fréchet parameter lifting of Chapter 3 identifies cohomology after termwise condensation. The harmonic forms give a quasi-isomorphism from a zero-differential complex to the Dolbeault complex, so the latter is a finite sum of shifts of finite free $\underline{\mathbb C}$-modules. For a general coherent sheaf, External Input Theorem 4.5 and Proposition 4.6 give a classical model made up of finitely many $\mathbb C[-q]$. The assumed comparison carries these shifts to shifts of the analytic unit, giving the same conclusion.

## 4.5 Worked Example: $\mathcal O(d)$ on $\mathbb P^1$

On the analytic projective line take $U_0\cong\mathbb C_z$ and $U_\infty\cong\mathbb C_w$. The overlap is $\mathbb C^\times$ with $w=z^{-1}$. The transition function for $\mathcal O(d)$ is $e_\infty=z^de_0$. Cartan's Theorem B makes the Čech complex of this Stein cover compute cohomology.

$$
C^0=\mathcal O(\mathbb C)\oplus\mathcal O(\mathbb C),
\qquad
C^1=\mathcal O(\mathbb C^\times),
$$

$$
\delta(f_0,f_\infty)
=
z^df_\infty(z^{-1})-f_0(z).
$$

If $g=\sum_{k\in\mathbb Z}c_kz^k$ is holomorphic on $\mathbb C^\times$, its nonnegative powers form an entire function of $z$, and its negative powers form an entire function of $w=z^{-1}$. On the two charts take

$$
f_0(z)=-\sum_{k\ge0}c_kz^k,\qquad
f_\infty(w)=\sum_{k\le\min(-1,d)}c_kw^{d-k}.
$$

The second formula takes the tail of the negative-power part in $w$ and multiplies by $w^d$. Omitting terms with $k>d$ ensures $d-k\ge0$, so the product is entire including at $w=0$. Thus $g-\delta(f_0,f_\infty)$ retains only the powers

$$
z^{d+1},z^{d+2},\ldots,z^{-1}
$$

When $d\ge-1$ this interval of powers is empty. When $d\le-2$ it has $-d-1$ terms. Consequently

$$
h^1(\mathbb P^1,\mathcal O(d))
=
\begin{cases}
0,&d\ge-1,\\
-d-1,&d\le-2.
\end{cases}
$$

The kernel condition is $f_0(z)=z^df_\infty(z^{-1})$. The left side has powers $k\ge0$ only, and the right side has powers $k\le d$ only. Uniqueness of Laurent series forces both sides to use only $0\le k\le d$. For $d\ge0$ these powers all give global sections. For $d<0$ there are no available powers. Therefore

$$
h^0(\mathbb P^1,\mathcal O(d))
=
\begin{cases}
d+1,&d\ge0,\\
0,&d<0.
\end{cases}
$$

For $d=-3$ as in the prologue, $H^0=0$ and $H^1$ is two-dimensional with basis $[z^{-2}],[z^{-1}]$. Its Euler characteristic is $-2$. At general $d$ one can read off

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

Cartan's Theorem B identifies Čech and sheaf cohomology here, and the finite dimension comes from the Laurent powers that remain.

### From Laurent Representatives to Condensed Cohomology

Let $L=\mathcal O(-3)$ and write $V^q=\Gamma(X,\mathcal A_X^{0,q}(L))$ for $X=\mathbb P^1$. The calculation gives $H^0(X,L)=0$ and a basis $[c_2],[c_1]$ of $H^1(X,L)$, with $c_k=z^{-k}e_0$ for $k=1,2$. We first give smooth representatives and then determine whether $V^0\xrightarrow{\bar\partial}V^1$ has closed image.

Choose a smooth radial function $\rho_0$ equal to $1$ on $|z|\le1$ and $0$ on $|z|\ge2$, and put $\rho_\infty=1-\rho_0$. On $U_0$ and $U_\infty$ respectively take

$$
b_0=-\rho_\infty c_k,\qquad b_\infty=\rho_0 c_k.
$$

In the frame at infinity $c_k=w^{k-3}e_\infty$. The first expression vanishes near $z=0$ and the second near $w=0$, so the cutoffs remove the poles in their local formulas. On the overlap $b_\infty-b_0=c_k$. As $c_k$ is holomorphic, $\bar\partial b_0$ and $\bar\partial b_\infty$ agree and glue to a global form $\alpha_k$. In complex dimension one, the short exact Dolbeault sequence is $0\to\mathcal O(L)\to\mathcal A_X^{0,0}(L)\xrightarrow{\bar\partial}\mathcal A_X^{0,1}(L)\to0$. Its connecting map represents the $H^1$ class by the difference $b_\infty-b_0$ of two local preimages. This agrees with the Čech differential in this chapter, so $[\alpha_k]\mapsto[c_k]$.

To determine which forms belong to the image of $\bar\partial$, take $\beta_j=z^j dz\otimes e_0^\vee$ for $j=0,1$. From $e_0^\vee=w^3e_\infty^\vee$ and $dz=-w^{-2}dw$, we get $\beta_j=-w^{1-j}dw\otimes e_\infty^\vee$, which is also holomorphic at infinity. For $\eta\in V^1$ define

$$
T_j(\eta)=\frac{1}{2\pi i}\int_X\beta_j\wedge\eta .
$$

Here the $L^\vee$ and $L$ coefficients are contracted. The fixed smooth form and compactness bound $T_j$ by a $C^0$ seminorm, so $T_j$ is continuous. For $\eta=\bar\partial b$, we have $\beta_j\wedge\eta=-d(\beta_j b)$ and hence $T_j(\eta)=0$ by Stokes' formula. For $\alpha_k$ the integrand is supported in the annulus $1\le |z|\le2$, where it equals $-d(\rho_0z^{j-k}dz)$. The function $\rho_0$ vanishes on the outer boundary, and the inner boundary has clockwise orientation. Rewriting the inner boundary with the usual counterclockwise orientation gives

$$
T_j(\alpha_k)
=\frac{1}{2\pi i}\oint_{|z|=1} z^{j-k}\,dz
=\delta_{j,k-1}.
$$

Therefore $(T_1,T_0)$ sends $[\alpha_2],[\alpha_1]$ to the standard basis. These two classes already span classical cohomology by the Čech computation. Thus

$$
B^1=\operatorname{im}\bar\partial
=\ker T_0\cap\ker T_1
$$

is a closed subspace and $V^1/B^1$ is homeomorphic to $\mathbb C^2$ with its usual topology. The continuous linear map $(u,v)\mapsto u\alpha_2+v\alpha_1$ induces the inverse.

When the complex dimension is one, $V^2=0$, so every form in $V^1$ is closed. Fix a profinite parameter space $S$ and a continuous family $\eta:S\to V^1$. Put $u=T_1\circ\eta$ and $v=T_0\circ\eta$. Then $\eta-u\alpha_2-v\alpha_1:S\to B^1$ is a continuous family. Apply Fréchet lifting from Volume II to $V^0\twoheadrightarrow B^1$ to obtain a continuous lift of the remainder. The cohomology class of $\eta$ is uniquely determined by $(u,v):S\to\mathbb C^2$, and every continuous $(u,v)$ is realized by $u\alpha_2+v\alpha_1$. This is the explicit calculation in this example using the two surjections in Chapter 3.
[Fréchet lifting in Volume II](../volume-2/05_liquid_vector_spaces.md#55-local-lifting-and-exactness)

The two smooth representatives give

$$
\underline{\mathbb C^2}[-1]
\xrightarrow{\ \sim\ }
R\Gamma_{\mathrm{Dol},p}(X,L)
\qquad(0<p\le1).
$$

The right-hand side is the termwise condensed model. For its comparison with derived sections of the analytic structure sheaf, see the [comparison in §3.6](03_dolbeault_complexes_and_liquid_modules.md#36-cohomology-after-condensing-the-dolbeault-complex). Degree-zero cohomology is still zero, and the higher form degrees vanish in complex dimension one. Chapter 5 uses the same two smooth representatives to [check the integral and residue normalizations](05_serre_duality.md#normalizing-integration-and-residues).

## 4.6 What Finiteness Makes Available for Duality

The two basis vectors now correspond across the classical Čech and Dolbeault models and the termwise condensed model. The next chapter computes the same integral with holomorphic dual sections and aligns the integration and residue matrices.

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-4)

<div data-mb-exercise="v3-4-1">

**Exercise 4.1.** In the surjectivity argument for Proposition 4.2, verify $\operatorname{im}\bar\partial_q^*\perp\ker\bar\partial_q$ in detail. Explain why closed ranges allow one to obtain $\ker\bar\partial_q=\operatorname{im}\bar\partial_{q-1}\oplus\mathcal H^{0,q}$ from the Hodge decomposition.

</div>

<div data-mb-exercise="v3-4-2">

**Exercise 4.2.** Write the complete long exact sequence for a length-one resolution and prove that case of Theorem 4.4 directly.

</div>

<div data-mb-exercise="v3-4-3">

**Exercise 4.3.** Take $d=-3$ and let $g(z)=e^z+e^{1/z}$. Compute the class of $g$ in the Čech cokernel. Give entire functions $f_0,f_\infty$ for which $g-\delta(f_0,f_\infty)$ contains only the two basis monomials of that class.

</div>

<div data-mb-exercise="v3-4-4">

**Exercise 4.4.** Replace $\rho_0$ by another smooth cutoff with the same endpoint conditions. Write the difference between the new and old $\alpha_k$ and prove that they give the same Dolbeault cohomology class.

</div>
