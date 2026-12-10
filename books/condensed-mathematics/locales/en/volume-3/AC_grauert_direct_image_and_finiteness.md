# Appendix AC: Grauert's Direct Image Theorem and Finiteness

## AC.0 Aim

The coherent cohomology of a family of compact complex spaces gives higher direct images on the base. First use Grauert's theorem to obtain coherence of the higher direct images, then determine when derived pushforward is perfect.

## AC.1 Grauert's Direct Image Theorem

**Input theorem AC.1 (Grauert's direct image theorem).** Let

$$
f:X\to Y
$$

be a proper holomorphic map and let $\mathcal F$ be a coherent analytic sheaf on $X$. For each $q\ge0$,

$$
R^qf_\ast\mathcal F
$$

is a coherent analytic sheaf on $Y$.
[Grauert, §6, Hauptsatz I, p. 59](https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf#page=58) ·
[Demailly, Chapter IX, Theorem (5.1), p. 429](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=429)

If the complex dimension of the fibers is bounded above by $d$, we also obtain a cohomological degree bound. At any $y$, topological proper base change computes $(R^qf_*\mathcal F)_y$ as $H^q(f^{-1}(y),\mathcal F|_{f^{-1}(y)})$. The restriction here is the inverse image sheaf on the underlying topological space. The covering dimension of the fiber is at most $2d$, by triangulation of semianalytic sets in local analytic charts. The fibers are compact and metrizable, so any open cover has a refinement of multiplicity at most $2d+1$. Comparing Čech and sheaf cohomology, the displayed stalks vanish for $q>2d$, hence $R^qf_*\mathcal F=0$.
[Topological proper base change](https://stacks.math.columbia.edu/tag/09V4) ·
[Łojasiewicz's local triangulation](https://numdam.org/item/ASNSP_1964_3_18_4_449_0/)

**Input theorem AC.2 (Grauert semicontinuity and base change).** Under AC.1, suppose also that $\mathcal F$ is flat over $Y$. The function

$$
y\mapsto \dim_{\mathbb C}H^q(X_y,\mathcal F|_{X_y})
$$

is upper semicontinuous. If $Y$ is reduced and this function is constant on an open neighborhood, then $R^qf_*\mathcal F$ is locally free there and, for each $y$ in that neighborhood, the base-change map

$$
(R^qf_\ast\mathcal F)_y\otimes_{\mathcal O_{Y,y}}\mathbb C(y)
\to
H^q(X_y,\mathcal F|_{X_y})
$$

is an isomorphism. Consider the local finite free complex computing fiber cohomology. The ranks of its two adjacent differentials are lower semicontinuous, and constancy of $h^q$ makes their sum constant. Each rank is therefore locally constant. For a rank-$r$ differential, invert a nonzero $r$-minor on a neighborhood. Because the base is reduced, the $(r+1)$-minors that vanish at every point vanish as functions. Elimination then leaves just an invertible block of rank $r$. In degree $q$, take the kernel of the outgoing differential and quotient by the image of the incoming differential. Both operations commute with taking fibers, and the resulting sheaf is locally free. Appendix AN gives an algebraic example in which base change fails.
[Douady, §8, Theorem 3, p. 62](https://www.numdam.org/article/AST_1974__16__49_0.pdf#page=15) ·
[Siu, Theorem G–R, p. 203](https://people.math.harvard.edu/~siu/siu_reprints/siu_deformation_dimension_cohomology_math_ann1971.pdf#page=2) ·
[Appendix AN, §AN.3](AN_grauert_banach_complex_and_direct_images.md)

## AC.2 Finiteness on Compact Spaces

**Theorem AC.3 (finite-dimensional coherent cohomology).** For compact complex $X$ and a coherent analytic sheaf $\mathcal F$,

$$
\dim_{\mathbb C}H^q(X,\mathcal F)<\infty
$$

for every $q$.

**Proof.** Let

$$
f:X\to *
$$

be the proper holomorphic map to a point. By Grauert's direct image theorem,

$$
R^qf_\ast\mathcal F
$$

is coherent on the point. Coherent analytic sheaves on a point are equivalent to finite-dimensional complex vector spaces. Since

$$
R^qf_\ast\mathcal F
=
H^q(X,\mathcal F).
$$

it follows that $H^q(X,\mathcal F)$ is finite-dimensional.

## AC.3 Relation to the Hodge Method for Vector Bundles

Appendices Z–AA prove the Hodge–Fredholm approach for vector bundles. Appendix X propagates vector bundle finiteness to a sheaf $\mathcal F$ that has a global finite locally free resolution.

Grauert's theorem applies also to sheaves without a global finite locally free resolution and allows singular compact complex spaces.

## AC.4 The Derived Direct Image

Combine coherence in AC.1 with the degree bound above.

**Corollary AC.4.** Let $f:X\to Y$ be proper with uniformly bounded fiber dimension, and let $\mathcal F\in D^b_{\operatorname{coh}}(X)$. Then

$$
Rf_\ast\mathcal F\in D^b_{\operatorname{coh}}(Y).
$$

**Proof.** The hypercohomology spectral sequence for the bounded complex is

$$
E_2^{p,q}=R^pf_\ast H^q(\mathcal F)
\Rightarrow
H^{p+q}(Rf_\ast\mathcal F).
$$

Each $H^q(\mathcal F)$ is coherent, so AC.1 gives coherence of $R^pf_\ast H^q(\mathcal F)$. Only finitely many $q$ occur. For these sheaves, AC.1 gives a uniform cutoff at sufficiently large $p$. Coherent sheaves are closed under kernels, cokernels, and extensions, so the spectral sequence gives bounded coherent cohomology.

If $Y$ is smooth, the local finite locally free resolutions for bounded coherent complexes in Chapter 2 show that $Rf_*\mathcal F$ is perfect. In particular, this applies to the structure map $X\to *$.

**Example AC.4.1 (pushforward to a singular point).** Take the union of intersecting lines $Y=\{UV=0\}\subset\mathbb P^2_{[U:V:W]}$ and let $i:\{p\}\hookrightarrow Y$ embed their intersection $p=[0:0:1]$. On the point, $\mathcal O_{\{p\}}$ is free of rank one. Sections of $i_*$ over opens containing $p$ equal the original module and those over other opens are zero, so $i_*$ is exact. Thus $Ri_*\mathcal O_{\{p\}}$ is a coherent skyscraper sheaf in degree zero.

The stalk at $p$ is $k=A/(u,v)$, with $A=\mathbb C\{u,v\}/(uv)$. It has a free resolution

$$
\cdots\longrightarrow A^2
\xrightarrow{\operatorname{diag}(u,v)} A^2
\xrightarrow{\operatorname{diag}(v,u)} A^2
\xrightarrow{(u\;\;v)} A\longrightarrow k\longrightarrow0 .
$$

The first two types of diagonal differential alternate. Because $(u)\cap(v)=0$, $\operatorname{Ann}(u)=(v)$, and $\operatorname{Ann}(v)=(u)$, the kernel at each step is the image. Tensoring with $k$ kills every differential, giving $\operatorname{Tor}^A_j(k,k)\cong k^2$ for each $j\ge1$. Thus the stalk has no finite free resolution and the direct image complex is not perfect. A pushforward on $K_0(\operatorname{Perf})$ in relative Riemann–Roch requires a separate check of perfection.

## AC.5 Passage to the Condensed or Analytic Category

In the Clausen–Scholze setting, Grauert's finite-dimensionality must be upgraded to a finiteness statement in the analytic or liquid category.

1. The underlying cohomology of $R\Gamma(X,\mathcal F)$ is finite-dimensional.
2. The object is perfect or compact in the analytic or liquid derived category.
3. Proper pushforward compares with classical $Rf_\ast$.
4. Trace and duality are compatible with the comparison.

AC.3 proves the first statement.

## Exercises

1. Prove that coherent analytic sheaves on a point are equivalent to finite-dimensional complex vector spaces.
2. Use AC.1 to prove finite-dimensionality of coherent sheaf cohomology on a compact Riemann surface.
3. With a uniform upper bound on fiber dimension, explain how boundedness of the input complex gives lower and upper degree bounds for the output.
4. Explain in what sense Grauert finiteness is stronger than the propagation of finiteness in Appendix X.
