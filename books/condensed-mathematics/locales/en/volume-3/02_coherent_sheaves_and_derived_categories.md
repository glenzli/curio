# Chapter 2: Coherent Sheaves, Perfect Complexes, and a Point-Supported Example

The line bundle $\mathcal O(-3)$ from the prologue has a free generator on each coordinate chart. The skyscraper sheaf $\mathbb C_0$ at the origin of the disk also has a single generator, which satisfies the relation $z\cdot 1=0$. These two objects illustrate local freeness and local finite presentation, respectively. The two-term free resolution given by multiplication by $z$ also computes the sheaf Ext of $\mathbb C_0$, leading to a third finiteness condition at the level of complexes.

## 2.1 The Local Meaning of Coherence

**Definition 2.1.** A locally finitely generated $\mathcal O_X$-module $\mathcal F$ on a complex analytic space is coherent if, for every open set $U$ and every map $\mathcal O_U^{\oplus n}\to\mathcal F|_U$, the kernel is locally finitely generated. Apply this condition to a local surjection from a finite free sheaf to obtain a presentation near each point.

$$
\mathcal O_U^{\oplus m}
\longrightarrow
\mathcal O_U^{\oplus n}
\longrightarrow
\mathcal F|_U
\longrightarrow0,
$$

Conversely, if $\mathcal O_X$ itself is coherent, any sheaf with such local finite presentations is coherent.

**External input theorem 2.2 (Oka coherence).** The structure sheaf $\mathcal O_X$ of a complex manifold or a local model of a complex analytic space is a coherent sheaf of rings. For general local models this follows by taking the quotient of the manifold's structure sheaf by a finitely generated ideal. Coherent sheaves are closed under kernels, cokernels, and extensions, forming the abelian category $\operatorname{Coh}(X)$.
[Demailly, Chapter II, §3.2 and Oka's Theorem (3.19)](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=88)

The local ring $\mathcal O_{X,x}\cong\mathbb C\{z_1,\ldots,z_n\}$ of a complex manifold is a regular Noetherian local ring. Another classical input is the finite global dimension of regular local rings. It implies that a coherent sheaf has a finite locally free resolution of length at most $n$ near every point. The full passage from stalks to sheaves is in [Appendix W](W_regular_local_rings_and_coherent_resolutions.md). Gluing local resolutions to a global resolution requires additional arguments, as Chapters 4 and 5 make explicit.

## 2.2 Two Derived Subcategories

**Definition 2.3.** The category $D^b_{\operatorname{coh}}(X)$ is the full subcategory of $D(\mathcal O_X)$ consisting of objects with coherent cohomology sheaves, only finitely many of which are nonzero.

**Definition 2.4.** An object $P\in D(\mathcal O_X)$ is perfect if each point has a neighborhood on which there is a bounded complex $E^\bullet$ of finite-rank locally free $\mathcal O_X$-modules with $P|_U\simeq E^\bullet$.

By Oka coherence, the cohomology sheaves of a perfect complex are coherent and their nonzero degrees are bounded on each local model. If $X$ is quasi-compact, finitely many local models give uniform upper and lower bounds, so $\operatorname{Perf}(X)\subset D^b_{\operatorname{coh}}(X)$. On a general space, global boundedness must be checked separately. For instance, taking $\mathbb C[n]$ on the $n$th point of a countable disjoint union of analytic points gives a locally perfect, globally unbounded complex.

On a complex manifold the regular local ring input gives a local finite free resolution of every coherent sheaf. Each bounded coherent complex is built from its coherent cohomology sheaves by finitely many truncation triangles, so it is perfect. Singular local rings already provide counterexamples.

**Example 2.4.1 (a coherent skyscraper sheaf at the analytic double point).** Use the local ring $A=\mathbb C[\varepsilon]/(\varepsilon^2)$ from Example 1.2 and put $k=A/(\varepsilon)$. The object $k$ is bounded coherent. Its free resolution is

$$
\cdots\xrightarrow{\ \varepsilon\ }A
\xrightarrow{\ \varepsilon\ }A
\xrightarrow{\ \varepsilon\ }A\longrightarrow k\longrightarrow0
$$

At each step the kernel and image are both $(\varepsilon)$, giving an infinite exact resolution. Put the rightmost free term in degree zero and the terms to its left in degrees $-1,-2,\ldots$. Tensoring termwise with $k$ gives $k$ in every degree and zero differentials, so $H^{-i}(k\otimes_A^L k)=\operatorname{Tor}^A_i(k,k)\cong k$ for every $i\ge0$. A bounded finite free model for $k$ would instead give a bounded model after tensoring termwise, contradicting this computation.

**Proposition 2.5.** A finite-rank locally free sheaf $E$ is dualizable in the closed monoidal derived category, with dual $E^\vee=\mathcal Hom(E,\mathcal O_X)$. Every perfect complex $P$ is dualizable, with dual $R\mathcal Hom_X(P,\mathcal O_X)$.

**Proof.** On a local trivialization $E\cong\mathcal O_X^{\oplus r}$, evaluation and coevaluation are given by the matrix pairing and the identity matrix. The triangle identities hold on each basis vector. Finite direct sums, shifts, and cones preserve dualizability, so $P$ is dualizable on each neighborhood from Definition 2.4. The natural map $R\mathcal Hom_X(P,\mathcal O_X)\otimes_X^L\mathcal G \to R\mathcal Hom_X(P,\mathcal G)$ is therefore an equivalence there. Equivalences can be checked locally, so the map is a global equivalence for every $\mathcal G$. This gives the adjunction in the closed monoidal category for $P$ and its stated dual.

## 2.3 Worked Example: The Skyscraper Sheaf at the Origin

Let $X=\Delta$, $i:\{0\}\hookrightarrow\Delta$, and denote by

$$
\mathbb C_0=i_*\mathbb C
$$

the skyscraper $\mathcal O_\Delta$-module at the origin, on which $f\in\mathcal O_{\Delta,0}$ acts by $f(0)$.

**Proposition 2.6.** There is an exact sequence

$$
0\longrightarrow\mathcal O_\Delta
\xrightarrow{\,z\,}
\mathcal O_\Delta
\longrightarrow\mathbb C_0
\longrightarrow0.
$$

**Proof.** On the stalk at $x\ne0$, the germ $z$ is invertible, so multiplication by $z$ is an isomorphism with zero cokernel. At $x=0$, the ring $\mathcal O_{\Delta,0}=\mathbb C\{z\}$ is a domain, so multiplication by $z$ is injective. Its cokernel is $\mathbb C\{z\}/(z)\cong\mathbb C$, with action given by $f\mapsto f(0)$. Exactness on stalks is equivalent to exactness of sheaves, proving the proposition.

This resolution computes derived Hom directly from two free terms.

**Proposition 2.7.** We have

$$
\mathcal Ext^q_{\mathcal O_\Delta}
(\mathbb C_0,\mathcal O_\Delta)
\cong
\begin{cases}
\mathbb C_0,&q=1,\\
0,&q\ne1.
\end{cases}
$$

**Proof.** Take internal Hom from the free resolution in degrees $-1,0$ in Proposition 2.6. With the total Hom sign convention of Chapter 5, the differential from degree zero to degree one is $-z$. Multiply the degree-one coordinate by $-1$ to obtain the isomorphic complex

$$
\mathcal O_\Delta
\xrightarrow{\,z\,}
\mathcal O_\Delta.
$$

The degree-zero kernel vanishes, and by Proposition 2.6 the degree-one cokernel is $\mathbb C_0$. There are no terms in higher degrees.

Here $\mathbb C_0$ is perfect and its derived dual has nonzero cohomology in degree one. Example 2.4.1 changes the ambient local ring and shows that a coherent sheaf supported at a single point can require an infinite free resolution.

## 2.4 A Formal Consequence of a Finite Resolution

**Proposition 2.8.** If $\mathcal F$ has a global finite locally free resolution $E^\bullet\to\mathcal F$, then

$$
R\mathcal Hom_X(\mathcal F,\mathcal G)
\simeq
\mathcal Hom_X(E^\bullet,\mathcal G)
$$

for every $\mathcal G\in D^+(\mathcal O_X)$. The right-hand side is the total Hom complex formed using a complex representing $\mathcal G$.

**Proof.** For a finite-rank locally free sheaf $E$, the functor $\mathcal Hom(E,-)\cong E^\vee\otimes-$ is exact. Replacing $\mathcal G$ by a bounded-below injective resolution gives a quasi-isomorphism from each Hom column of the original complex to the corresponding new column. Filter by the finitely many $E^p$ and successively use the long exact cohomology sequences of the short exact sequences in the filtration. The resulting map on total Hom complexes is a quasi-isomorphism.

Applying $R\Gamma$ to $E^\bullet$ gives the hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E^p)
\Longrightarrow
\mathbb H^{p+q}(X,E^\bullet).
$$

If $E^\bullet\simeq\mathcal F$, its abutment is $H^{p+q}(X,\mathcal F)$. Chapter 4 proves how finite dimensionality passes through this finite spectral sequence.

## 2.5 Entering the Analytic Derived Category

**External input 2.9 (local analytic realization of coherent objects).** In the local model of Theorem 1.5, finite free sheaves correspond to finite direct sums of the analytic unit and restriction is given by analytic relative tensor product. On a compact Stein local model in a complex manifold, let $\mathcal O(Z)$ be the ring of holomorphic function germs along $Z$. Clausen–Scholze describe coherent sheaves by finitely presented modules over this ring and realize them in pseudo-coherent complexes.
[CS26, Theorem 10.5, Corollary 10.7, and Lecture XII](https://arxiv.org/pdf/2605.11731v1#page=95)

Near the origin, choose a small closed disk $Z$ with $0$ in its interior. Multiplication by $z$ in $\mathcal O(Z)$ is injective. The evaluation map has kernel $(z)$, since dividing a function that vanishes at $0$ by $z$ has a holomorphic extension at $0$. Consequently the cofiber realized by this two-term matrix is the coherent skyscraper sheaf at the origin.

With this input, the short exact sequence in Proposition 2.6 becomes a triangle in the analytic derived category.

$$
\mathcal O_\Delta
\xrightarrow{z}
\mathcal O_\Delta
\longrightarrow
\mathbb C_0
\longrightarrow
\mathcal O_\Delta[1],
$$

The corresponding internal Hom is computed by the dual two-term complex. This computation uses only finite free terms. For a general derived internal Hom or comparison of global sections on a singular space, the assumptions of the coherent comparison and pushforward theorems must still be checked. See Chapters 4 and 5.

## 2.6 From Local Finite Presentations to Global Cohomology

Finite free resolutions are suited to computing internal Hom. To compute $R\Gamma(X,\mathcal O(E))$ for a vector bundle sheaf, resolve it by sheaves of smooth forms acyclic for $\Gamma$. Chapter 3 carries out this construction.

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-2)

<div data-mb-exercise="v3-2-1">

**Exercise 2.1.** For $a\in\Delta$, give a two-term locally free resolution of $\mathbb C_a$ and compute $\mathcal Ext^q(\mathbb C_a,\mathcal O_\Delta)$.

</div>

<div data-mb-exercise="v3-2-2">

**Exercise 2.2.** Prove that a finite-rank locally free sheaf $E$ satisfies $R\mathcal Hom(E,\mathcal G)\simeq E^\vee\otimes^L\mathcal G$.

</div>

<div data-mb-exercise="v3-2-3">

**Exercise 2.3.** Explain why the proof of Proposition 2.6 only needs exactness on stalks, and identify the step that fails if $z$ is replaced by the zero function.

</div>
