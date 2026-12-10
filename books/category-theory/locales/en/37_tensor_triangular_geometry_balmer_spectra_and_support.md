# Chapter 37 — Tensor Triangular Geometry, the Balmer Spectrum, and Support

When Chapter 26 inverts $m$, the perfect complex $\mathbb Z/m$ goes to zero. The Balmer support of an object records the prime points at which it is nonzero. Extension of scalars induces a map in the opposite direction on spectra, and inverting $m$ retains exactly the primes outside the support. Over the integers, we can compute the primes at which the localized cofiber stays nonzero and compare the answer with the open subset obtained by inverting the integer.

## 37.1 Tensor triangulated categories

**Definition 37.1.** A tensor triangulated category, or tt-category, is an essentially small idempotent-complete triangulated category $T$ equipped with an exact symmetric monoidal structure

$$
\otimes:T\times T\to T,\qquad \mathbb 1\in T,
$$

such that $\otimes$ preserves distinguished triangles separately in each variable.

A tt-functor here is exact and strong symmetric monoidal, so it preserves the unit and tensor product. Starting with a small idempotent-complete stable symmetric monoidal $\infty$-category $C$, require the tensor product to preserve finite colimits separately, and take $T=hC$. We then use the shorthand $\operatorname{Spc}(C)=\operatorname{Spc}(hC)$.

**Definition 37.2.** A thick tensor ideal of $T$ is a full triangulated subcategory $I\subseteq T$ with the following properties.

1. $I$ is closed under direct summands.
2. If $x\in I$ and $t\in T$, then $x\otimes t\in I$.

**Proposition 37.3.** Any family of objects $S\subseteq T$ generates a smallest thick tensor ideal, denoted $\langle S\rangle_\otimes$.

**Proof.** Intersect all thick tensor ideals containing $S$. The intersection is closed under shifts, cones, finite sums, direct summands, and tensoring with any object. It is therefore a thick tensor ideal. By construction it is contained in every thick tensor ideal that contains $S$, so it is the smallest. $\square$

## 37.2 Prime ideals and the Balmer spectrum

**Definition 37.4.** A proper thick tensor ideal $\mathfrak p\subsetneq T$ is prime if

$$
x\otimes y\in\mathfrak p
$$

implies $x\in\mathfrak p$ or $y\in\mathfrak p$.

**Definition 37.5.** The Balmer spectrum is the set of prime thick tensor ideals

$$
\operatorname{Spc}(T)=\{\mathfrak p\subset T\mid \mathfrak p\text{ prime}\}.
$$

For $x\in T$, define its support

$$
\operatorname{supp}(x)=\{\mathfrak p\in\operatorname{Spc}(T)\mid x\notin\mathfrak p\}.
$$

The closed sets in the Balmer topology are arbitrary intersections of these supports. Equivalently, the opens $U(x)=\{\mathfrak p\mid x\in\mathfrak p\}$ form a basis of quasi-compact opens. [Balmer, Definition 2.1 and Corollary 2.7](https://arxiv.org/abs/math/0409360)

**Proposition 37.6.** For $x,y\in T$,

$$
\operatorname{supp}(0)=\varnothing,\qquad
\operatorname{supp}(\mathbb 1)=\operatorname{Spc}(T),
$$

$$
\operatorname{supp}(x\oplus y)=\operatorname{supp}(x)\cup\operatorname{supp}(y),
$$

and

$$
\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
$$

**Proof.** The zero object $0$ belongs to every thick tensor ideal, so its support is empty. If $\mathbb 1\in\mathfrak p$, then $t\simeq\mathbb 1\otimes t\in\mathfrak p$ for any $t$ and hence $\mathfrak p=T$, contrary to properness. Thus $\mathbb 1$ belongs to no prime ideal. For direct sums, closure under sums and summands gives $x\oplus y\in\mathfrak p$ if and only if $x,y\in\mathfrak p$. Taking complements gives the union. For the tensor product, primality gives $x\otimes y\in\mathfrak p$ if and only if $x\in\mathfrak p$ or $y\in\mathfrak p$. Taking complements gives the intersection. $\square$

## 37.3 Thomason subsets and classification

**Definition 37.7.** A Thomason subset of a space $X$ has the form

$$
\bigcup_{\lambda\in\Lambda}Z_\lambda
$$

where each $Z_\lambda$ is closed and $X\setminus Z_\lambda$ is quasi-compact open. If $X$ is Noetherian, these are exactly the specialization-closed subsets. In a general spectral space the quasi-compact-complement condition is needed.

**External Theorem 37.8 (Balmer classification).** For a tt-category $T$, there are mutually inverse inclusion-preserving correspondences between radical thick tensor ideals (Definition 37.9) and Thomason subsets of $\operatorname{Spc}(T)$:

$$
I\longmapsto\bigcup_{x\in I}\operatorname{supp}(x),\qquad
Y\longmapsto\{x\in T\mid\operatorname{supp}(x)\subseteq Y\}.
$$

See [Balmer, *The Spectrum of Prime Ideals in Tensor Triangulated Categories*, Theorem 4.10](https://math.ucla.edu/~balmer/Pubfile/Spectrum.pdf).

**Definition 37.9.** The radical of a thick tensor ideal $I$ is

$$
\sqrt I=\{x\in T\mid x^{\otimes n}\in I\text{ for some }n\ge1\}.
$$

If all objects of $T$ are dualizable, every thick tensor ideal is radical. The triangle identities for evaluation and coevaluation make $x$ a retract of $x^{\otimes n}\otimes(x^\vee)^{\otimes(n-1)}$. In this setting, the classification applies to all thick tensor ideals, and empty support detects the zero object. [Balmer, Remark 4.3 and Theorem 4.10](https://arxiv.org/abs/math/0409360)

**Proposition 37.10.** If $I$ is a radical thick tensor ideal, then

$$
x\in I\quad\Longleftrightarrow\quad
\operatorname{supp}(x)\subseteq\bigcup_{y\in I}\operatorname{supp}(y).
$$

**Proof.** The forward implication follows from the definition of the union. For the reverse implication, apply the inverse formula in Theorem 37.8 to the Thomason subset corresponding to $I$. $\square$

## 37.4 Example: commutative rings and perfect complexes

**External Theorem 37.11.** For a commutative ring $R$,

$$
\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
$$

Under this homeomorphism, the Balmer support of a perfect complex $P$ corresponds to

$$
\{\mathfrak p\in\operatorname{Spec}R\mid P_{\mathfrak p}\not\simeq0\}.
$$

More explicitly, the prime ideal $\mathfrak p$ of the ring corresponds to the thick tensor ideal $\{P\mid P_{\mathfrak p}\simeq0\}$. [Balmer, Corollary 5.6, and Thomason's classification of perfect complexes](https://arxiv.org/abs/math/0409360)

**Proposition 37.12.** For any commutative ring $R$ and perfect $R$-complex $P$,

$$
P\simeq0\quad\Longleftrightarrow\quad\operatorname{supp}(P)=\varnothing.
$$

**Proof.** If $P\simeq0$, then every localization $P_{\mathfrak p}$ vanishes. Conversely, if $P_{\mathfrak p}\simeq0$ for all prime ideals, exactness of localization makes each $H^i(P)$ vanish after localization at any prime ideal. If some $H^i(P)$ contains a nonzero element, choose a prime ideal containing its annihilator. The element remains nonzero in that localization. Hence every $H^i(P)$ vanishes and $P\simeq0$. $\square$

## 37.5 Example: finite spectra and chromatic primes

**External Theorem 37.13.** In the category of finite $p$-local spectra, the prime thick tensor ideals are $\mathcal C_{p,n}=\{F\mid K(n-1)_*F=0\}$ for $1\le n<\infty$ and $\mathcal C_{p,\infty}=\{0\}$. Here $K(0)=H\mathbb Q$, and $\mathcal C_{p,n}$ consists of the spectra of chromatic type at least $n$. The ideals decrease as $n$ increases. The closure of the point $\mathfrak p$ consists of all $\mathfrak q\subseteq\mathfrak p$. [Balmer–Sanders, §§1–2](https://arxiv.org/abs/1508.03969)

**Proposition 37.14.** Let $0\le n<\infty$. If a finite $p$-local spectrum $F$ has type at least $n$, it belongs to the thick tensor ideal generated by any finite $p$-local spectrum of type exactly $n$.

**Proof.** The thick subcategory theorem orders the thick subcategories of finite $p$-local spectra by type. The objects of type at least $n$ are precisely the corresponding thick subcategory. This subcategory is closed under smash product and hence is a thick tensor ideal. $\square$

## 37.6 Localization in tensor triangular geometry

**Proposition 37.15.** For a thick tensor ideal $I\subseteq T$, the Verdier quotient $T/I$ canonically inherits a tensor product. Its idempotent completion $\operatorname{Kar}(T/I)$ is a tt-category, and the composite $T\to T/I\to\operatorname{Kar}(T/I)$ is a tt-functor.

**Proof.** Since $I$ is a tensor ideal, if the cone of $x\to x'$ lies in $I$, then for every $y$ the cone of $x\otimes y\to x'\otimes y$ lies in $I$. The universal property of the Verdier quotient makes the tensor product descend to $T/I$, along with its symmetric monoidal coherences from $T$. The formula $(x,e)\otimes(y,f)=(x\otimes y,e\otimes f)$ then extends the tensor product to the idempotent completion. We use the triangulated structure on that completion, for which the original exact tensor product extends to an exact tensor product. $\square$

**Remark 37.16.** Write $q:T\to\operatorname{Kar}(T/I)$ for the quotient functor. Its spectral map identifies $\operatorname{Spc}(\operatorname{Kar}(T/I))$ homeomorphically with the subspace of $\mathfrak p\supseteq I$. This subspace is the complement of $\bigcup_{x\in I}\operatorname{supp}(x)$. If $I$ is generated by a single object $x$, it is the basic open $U(x)$. [Balmer, Propositions 3.11 and 3.13](https://arxiv.org/abs/math/0409360)

## 37.7 Formal properties and functoriality of support

**Proposition 37.17.** For a distinguished triangle in $T$

$$
x\to y\to z\to \Sigma x
$$

we have

$$
\operatorname{supp}(\Sigma x)=\operatorname{supp}(x),
\qquad
\operatorname{supp}(y)\subseteq\operatorname{supp}(x)\cup\operatorname{supp}(z).
$$

**Proof.** A thick subcategory is closed under shifts, so $x\in\mathfrak p$ if and only if $\Sigma x\in\mathfrak p$, giving the first identity. If $\mathfrak p$ is outside $\operatorname{supp}(x)\cup\operatorname{supp}(z)$, then $x,z\in\mathfrak p$. Since $\mathfrak p$ is triangulated, when two terms in the triangle belong to $\mathfrak p$, the third term $y$ also belongs to $\mathfrak p$. Thus $\mathfrak p\notin\operatorname{supp}(y)$, giving the inclusion. $\square$

**Proposition 37.18.** For every $n\ge1$,

$$
\operatorname{supp}(x^{\otimes n})=\operatorname{supp}(x).
$$

Consequently, Balmer support depends only on the tensor-nilpotence radical of an object.

**Proof.** By Proposition 37.6,

$$
\operatorname{supp}(x^{\otimes n})
=\underbrace{\operatorname{supp}(x)\cap\cdots\cap\operatorname{supp}(x)}_{n\text{ times}}
=\operatorname{supp}(x).
$$

Thus a positive tensor power has the same support as the original object. $\square$

**Proposition 37.19 (Functoriality of the spectrum).** If $F:T\to T'$ is exact and strong symmetric monoidal, then for any prime $\mathfrak q\in\operatorname{Spc}(T')$, the inverse image

$$
F^{-1}(\mathfrak q)=\{x\in T\mid F(x)\in\mathfrak q\}
$$

is a prime thick tensor ideal of $T$. Thus $F$ induces a continuous map

$$
\operatorname{Spc}(T')\to\operatorname{Spc}(T).
$$

**Proof.** Because $F$ preserves triangles, direct summands, and tensor products, $F^{-1}(\mathfrak q)$ is a thick tensor ideal. It is proper, since $F(\mathbb 1_T)\simeq\mathbb 1_{T'}$ and the prime ideal $\mathfrak q$ does not contain the unit. If $x\otimes y\in F^{-1}(\mathfrak q)$, then

$$
F(x)\otimes F(y)\simeq F(x\otimes y)\in\mathfrak q.
$$

Since $\mathfrak q$ is prime, $F(x)\in\mathfrak q$ or $F(y)\in\mathfrak q$. Equivalently, $x\in F^{-1}(\mathfrak q)$ or $y\in F^{-1}(\mathfrak q)$. Continuity follows from

$$
\operatorname{Spc}(F)^{-1}(\operatorname{supp}(x))=\operatorname{supp}(F(x))
$$

because complements of supports form a basis for the topology. $\square$ [Balmer, Proposition 3.6](https://arxiv.org/abs/math/0409360)

Preservation of the unit ensures that the inverse image is proper. Take $T=T'=\operatorname{Perf}(k)$ for a field $k$. The zero functor is exact and satisfies $F(x\otimes y)\simeq F(x)\otimes F(y)$, but also sends the unit to zero. The zero ideal is prime in $T'$, since the tensor product of two nonzero perfect complexes over a field is nonzero. Its inverse image is all of $T$.

## 37.8 Inverting an integer and the resulting open subspace

For an integer $m\ge2$, the support of $\mathbb Z/m$ in $\operatorname{Perf}(\mathbb Z)$ is $V(m)=\{(p)\mid p\text{ is prime and }p\mid m\}$, since it vanishes on localizing exactly where $m$ is invertible. The unit $\mathbb Z$ generates $\operatorname{Perf}(\mathbb Z)$ under finite stable operations and retracts, so the thick subcategory generated by $\mathbb Z/m$ is already closed under tensoring with perfect complexes. The localization of Theorem 26.20 is therefore the quotient by this thick tensor ideal followed by idempotent completion. Remark 37.16 identifies the image of the spectral map as $U(\mathbb Z/m)=D(m)$, containing the generic point $(0)$ and all prime points with $p\nmid m$. This is the open embedding induced by the ring localization $\mathbb Z\to\mathbb Z[1/m]$.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-37)

<div data-mb-exercise="ct-37-1">

**Exercise 37.1.** Define a tt-category.

</div>

<div data-mb-exercise="ct-37-2">

**Exercise 37.2.** Define a thick tensor ideal.

</div>

<div data-mb-exercise="ct-37-3">

**Exercise 37.3.** Prove that a family of objects generates a smallest thick tensor ideal.

</div>

<div data-mb-exercise="ct-37-4">

**Exercise 37.4.** Define a prime thick tensor ideal.

</div>

<div data-mb-exercise="ct-37-5">

**Exercise 37.5.** Define the Balmer spectrum and the support of an object.

</div>

<div data-mb-exercise="ct-37-6">

**Exercise 37.6.** Prove $\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y)$.

</div>

<div data-mb-exercise="ct-37-7">

**Exercise 37.7.** Define a Thomason subset.

</div>

<div data-mb-exercise="ct-37-8">

**Exercise 37.8.** State the Balmer classification theorem.

</div>

<div data-mb-exercise="ct-37-9">

**Exercise 37.9.** Explain the relation between $\operatorname{Spc}(\operatorname{Perf}(R))$ and $\operatorname{Spec}R$.

</div>

<div data-mb-exercise="ct-37-10">

**Exercise 37.10.** In the Noetherian case, prove that a perfect complex with empty support is zero.

</div>

<div data-mb-exercise="ct-37-11">

**Exercise 37.11.** Explain how the tt-geometry of finite spectra relates to chromatic type.

</div>

<div data-mb-exercise="ct-37-12">

**Exercise 37.12.** Explain why a thick tensor ideal permits the tensor structure to descend to the Verdier quotient.

</div>

<div data-mb-exercise="ct-37-13">

**Exercise 37.13.** Prove that a triangle $x\to y\to z\to\Sigma x$ gives $\operatorname{supp}(y)\subseteq\operatorname{supp}(x)\cup\operatorname{supp}(z)$.

</div>

<div data-mb-exercise="ct-37-14">

**Exercise 37.14.** Prove $\operatorname{supp}(x^{\otimes n})=\operatorname{supp}(x)$.

</div>

<div data-mb-exercise="ct-37-15">

**Exercise 37.15.** Prove that a tt-functor $F:T\to T'$ induces $\operatorname{Spc}(T')\to\operatorname{Spc}(T)$. Identify where preservation of the unit is used and where the zero functor of §37.7 fails that argument.

</div>
