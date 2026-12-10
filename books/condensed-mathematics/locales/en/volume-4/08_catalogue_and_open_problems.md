# Chapter 8: Condensed spectra, analytic localization, and the six operations

Chapter 3 used a length-one resolution to compute Ext and Tor for cyclic condensed abelian groups. In a stable category, the same resolution computes homotopy groups of an $H\underline{\mathbb Z}$-linear mapping spectrum and of a relative tensor product. The coefficients determine which category these objects inhabit. After forgetting linearity, there can be additional stable maps between spectra, such as Steenrod operations.

We begin with spectrum-valued descent and extremally disconnected test objects. The cyclic group calculation then compares global maps, internal Hom, and relative tensor products. Finally we give a condition under which localizations induce geometric operations and return to theorems in complex analytic and solid geometry.

## 8.1 From equalizers to hyperdescent

Let $\mathcal C$ be the compact Hausdorff site in the fixed universe, and let $\operatorname{Sp}$ be the stable $\infty$-category of spectra.

**Definition 8.1.1 (Hypercomplete condensed spectra in this volume).** We call a functor

$$
E:\mathcal C^{op}\longrightarrow\operatorname{Sp}
$$

satisfying hyperdescent a hypercomplete condensed spectrum. These form the category $\operatorname{CondSp}^{\wedge}$. For ordinary spectrum-valued sheaves the defining requirement is Čech descent. Hypercompleteness requires descent for all hypercovers.

Precisely, for every hypercover $U_\bullet\to h_U$, the natural map must be an equivalence

$$
E(U)\xrightarrow{\sim}
\operatorname{Tot}_{[r]\in\Delta}E(U_r).
$$

Here $h_U$ is the presheaf represented by $U$. In a model in which each level is a formal coproduct of representables $U_r=\coprod_\alpha h_{U_{r,\alpha}}$, the notation $E(U_r)$ means $\prod_\alpha E(U_{r,\alpha})$. For a finite covering family $\{V_i\to U\}$, the degree-$r$ value of the Čech diagram is the product of the values on all $V_{i_0}\times_U\cdots\times_U V_{i_r}$. For a single covering arrow $V\to U$, this level is $E(V^{\times_U(r+1)})$.

**Proposition 8.1.2 (Descent for discrete spaces).** Let $F$ be a presheaf of sets, with values viewed as discrete spaces. Čech descent for a finite family $\{V_i\to U\}$ is equivalent to the equalizer condition

$$
F(U)\longrightarrow\prod_i F(V_i)
\rightrightarrows\prod_{i,j}F(V_i\times_UV_j).
$$

**Proof.** The homotopy limit of discrete spaces is the set-theoretic limit. A family of sections in degree zero restricts to every iterated fiber product along any of its projections. If the restrictions agree on all double intersections, two projections from a higher intersection can be compared through their double intersection. Hence the section is independent of the chosen projection. Functoriality of the presheaf gives compatibility with faces and degeneracies. Conversely, compatibility in degree one already requires equality of the two maps. Thus the totalization is the equalizer on the right.

The empty cover gives the empty product. Combining a finite family into a single coproduct map also requires $F$ to send finite coproducts to products, as in [Volume I, Proposition 3.2A](../volume-1/03_condensed_sets.md#combining-a-covering-family-into-one-surjection). For spectrum-valued functors take the limit of the whole Čech diagram.

**Example 8.1.2A (Homotopy equalizer for a two-point cover).** In the site of finite sets, take the surjection $P=\{0,1\}\to *$. Put $K=H\mathbb Z$ and let $E(S)=\prod_{s\in S}K$. Then $E(*)\simeq K$, and level $r$ of the Čech diagram is $K^{P^{r+1}}$. The cover has a section $*\to P$. Inserting the chosen point before each tuple contracts the augmented Čech nerve, whose geometric realization is therefore contractible. Taking function spectra into $K$ turns this realization into a limit, so the full Čech totalization is $K$.

Keep just the two parallel coface maps $K^2\rightrightarrows K^4$ and take their homotopy equalizer. In spectra, this is the fiber of their difference. With coordinates ordered $(00,01,10,11)$, the difference on $\pi_0$ is

$$
(a,b)\longmapsto(0,b-a,a-b,0).
$$

Its kernel is the diagonal and is isomorphic to $\mathbb Z$. Taking the $00$ and $11$ coordinates and the sum of the off-diagonal coordinates gives a surjection $\mathbb Z^4\to\mathbb Z^3$ with kernel precisely the image of the difference map. The cokernel is therefore $\mathbb Z^3$. The long exact sequence of the fiber puts these two groups in degrees $0$ and $-1$ of the homotopy equalizer. The full descent diagram also has degeneracies and higher Čech levels. Exercise 8.6 adds the degree-$2$ condition and shows that every degree-$1$ datum satisfying it is in the image of the difference map.

**External Input 8.1.3 (Hypercomplete comparison on the extremally disconnected basis).** In the compact Hausdorff site fixed in Volume I, let $\mathbf{ED}$ be the full subcategory of extremally disconnected objects. Restriction gives the equivalence

$$
\operatorname{Shv}^{\wedge}(\mathcal C,\mathcal S)
\simeq \operatorname{Fun}^{\times}(\mathbf{ED}^{op},\mathcal S),
$$

The functors on the right carry finite coproducts, including the empty one, to finite products. See Aoki, Corollary A.7, for hypercomplete comparison on a basis, and Haine et al., Section 2.1, for the application to compact Hausdorff, profinite, and extremally disconnected objects. For a finite jointly surjective family on $\mathbf{ED}$, the surjection from the coproduct onto the covered object has a section. Its branches give a refinement by a clopen decomposition.

**Corollary 8.1.4 (Spectrum-valued comparison).** Restriction gives

$$
\operatorname{CondSp}^{\wedge}
\simeq\operatorname{Fun}^{\times}(\mathbf{ED}^{op},\operatorname{Sp}).
$$

**Proof.** A spectrum object is a sequence of pointed space-valued objects with $X_j\simeq\Omega X_{j+1}$. Equivalence 8.1.3 preserves limits, so pointed objects and loop objects correspond term by term. The space-valued functors at each level preserve finite products precisely when the associated spectrum-valued functor does.

Thus finite-product-preserving data on $\mathbf{ED}$ extend to a hypercomplete condensed spectrum. For a presheaf already given on all of $\mathcal C$, checking hypercompleteness also requires checking that it agrees with this extension. On the right-hand functor category, each $\pi_i$ is computed pointwise, since the Postnikov truncations of spectra preserve finite products.

## 8.2 Eilenberg–Mac Lane objects and derived sections

A condensed abelian group $A$ gives an Eilenberg–Mac Lane object $HA$ in the heart of the stable sheaf category, with homotopy sheaves

$$
\pi_0(HA)=A,
\qquad
\pi_i(HA)=0\quad(i\ne0).
$$

Write $\Gamma(U,HA)$ for the section spectrum over $U$. For $s\ge0$, suspend $HA$ $s$ times and take the zeroth space to obtain the pointed Eilenberg–Mac Lane sheaf $K(A,s)$. The zeroth space is evaluated testwise and commutes with sections. Taking sections of spectra preserves limits and, in a stable category, finite colimits, so it commutes with suspension. Since $K(A,s)$ represents sheaf cohomology, we get

$$
\pi_{-s}\Gamma(U,HA)
=\pi_0\bigl(\Omega^\infty\Sigma^s\Gamma(U,HA)\bigr)
\cong\pi_0\Gamma(U,K(A,s))
\cong H^s(U,A).
$$

The grading rule is $\pi_0(\Sigma^s E)=\pi_{-s}(E)$. [Lurie, Higher Topos Theory, Definition 7.2.2.14 and Remark 7.2.2.17](https://people.math.harvard.edu/~lurie/papers/highertopoi.pdf#page=745)

With Volume I's notation, sections are the functor $A\mapsto A(U)=\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline U],A)$. Apply it to an injective resolution of $A$ and take degree-$s$ cohomology to obtain both $H^s(U,A)$ and $\operatorname{Ext}^s_{\mathbf{CondAb}}(\mathbb Z[\underline U],A)$. For extremally disconnected $U$, the object $\mathbb Z[\underline U]$ is projective, so both groups vanish for $s>0$. [Evaluation and projectivity in Volume I, Chapter 7](../volume-1/07_free_objects_and_projectives.md) · [Stacks Project, Section 21.2](https://stacks.math.columbia.edu/tag/01FT)

Place $A,B$ in degree zero in the stable derived category $D=D(\mathbf{CondAb})$ of condensed abelian groups. For $r\ge0$, the relation between homotopy groups, suspension, and derived Ext is

$$
\pi_{-r}\operatorname{Map}_{D}(A,B)
=[\Sigma^{-r}A,B]
\cong[A,\Sigma^r B]
\cong\operatorname{Ext}^r_{\mathbf{CondAb}}(A,B).
$$

Here $[X,Y]$ is the morphism group in the homotopy category of $D$, and $\Sigma^r B$ is the cochain shift $B[r]$. Write $R=H\underline{\mathbb Z}$ and let $\operatorname{Mod}_R$ denote the category of $R$-modules in hypercomplete condensed spectra. The objects $HA,HB$ are naturally $R$-modules. Next we compute maps and tensor products directly in $\operatorname{Mod}_R$ using a cofiber sequence and compare with Ext and Tor from Chapter 3. Write $\operatorname{Map}_R$ for the global linear mapping spectrum and $\underline{\operatorname{Hom}}_R$ for the internal linear Hom. The former has ordinary abelian homotopy groups. The latter has condensed abelian homotopy sheaves.

## 8.3 Linear mapping spectra and relative tensor products of cyclic modules

Take integers $n,m\ge1$ and write

$$
A=\underline{\mathbb Z}/n,
\qquad
B=\underline{\mathbb Z}/m,
\qquad
g=\gcd(n,m).
$$

The object $A$ has a length-one free resolution

$$
0\longrightarrow\underline{\mathbb Z}
\xrightarrow{n}
\underline{\mathbb Z}
\longrightarrow A\longrightarrow0.
$$

In $R$-modules, $HA\simeq\operatorname{cofib}(R\xrightarrow{n}R)$. The homotopy sheaves of $R$ are concentrated in degree zero, and multiplication by $n$ is injective on $\underline{\mathbb Z}$. The long exact sequence of the cofiber gives $A$ in degree zero and zero elsewhere. The correspondence in the heart therefore identifies the cofiber with $HA$.

### Linear maps

Apply internal $\underline{\operatorname{Hom}}_R(-,HB)$ contravariantly to the cofiber sequence. With $\underline{\operatorname{Hom}}_R(R,HB)\simeq HB$, this gives the fiber sequence

$$
\underline{\operatorname{Hom}}_R(HA,HB)\longrightarrow HB\xrightarrow{n}HB.
$$

On $\mathbb Z/m$, the kernel of multiplication by $n$ is generated by $m/g$ and the image by $g$. Both kernel and cokernel are thus isomorphic to $\mathbb Z/g$. In condensed abelian groups, the kernel and cokernel are the discrete object $\underline{\mathbb Z/g}$. Condensation of discrete groups preserves short exact sequences. Lifts through a quotient map with finite codomain can be chosen value by value. The long exact sequence of the fiber gives

$$
\pi_0\underline{\operatorname{Hom}}_R(HA,HB)
\cong\pi_{-1}\underline{\operatorname{Hom}}_R(HA,HB)
\cong\underline{\mathbb Z/g}.
$$

with all other homotopy sheaves zero. The global mapping spectrum is the section spectrum of this internal object at the point. The point belongs to $\mathbf{ED}$, so evaluation of a homotopy sheaf there is computed by pointwise homotopy groups. Thus

$$
\pi_0\operatorname{Map}_R(HA,HB)
\cong\pi_{-1}\operatorname{Map}_R(HA,HB)
\cong\mathbb Z/g
$$

and all other homotopy groups vanish. This agrees with the two-term projective calculation of $\operatorname{Hom}(A,B)$ and $\operatorname{Ext}^1(A,B)$ and the higher vanishing of Ext in Chapter 3.

### Relative tensor products

The relative tensor functor $-\otimes_R HB$ preserves colimits, so it gives the cofiber sequence

$$
HB\xrightarrow{n}HB\longrightarrow HA\otimes_R HB.
$$

Here $\otimes_R$ already denotes the derived relative tensor product. The long exact sequence gives

$$
\pi_0(HA\otimes_R HB)\cong\pi_1(HA\otimes_R HB)
\cong\underline{\mathbb Z/g},
$$

with all other homotopy sheaves zero. The two-term tensor complex in Chapter 3 gives the same condensed groups as $\operatorname{Tor}_0(A,B)$ and $\operatorname{Tor}_1(A,B)$, respectively. The ordinary tensor product gives only the degree-zero group.

**Counterexample 8.3.1 (Forgetting linearity).** Take $n=m=2$. In ordinary spectra the stable Steenrod operation $\mathrm{Sq}^2:H\mathbb F_2\to\Sigma^2H\mathbb F_2$ is nonzero. For example, it sends the generator $x$ of $H^2(\mathbb{CP}^2;\mathbb F_2)$ to $x^2\ne0$. See the stable cohomology operations in the [sources](SOURCES.md). Send a spectrum $K$ to the functor on extremally disconnected test objects given by

$$
P\longmapsto \varinjlim_{\mathcal P} K^{\mathcal P},
$$

where $\mathcal P$ ranges over finite clopen partitions of $P$ and refinement copies the coordinate of each piece. A partition across two components refines to one on each component, and finite products commute with filtered colimits of spectra. Hence the functor takes finite disjoint unions to products. By Corollary 8.1.4, it gives a hypercomplete condensed spectrum with value $K$ at the point. The construction is natural in $K$ and commutes with suspension. For $K=H\mathbb F_2$, pointwise homotopy sheaves identify this object with $H\underline{\mathbb F_2}$. Thus $\mathrm{Sq}^2$ defines a nonzero degree-$-2$ class of the global mapping spectrum in ordinary condensed spectra, detected by evaluation at the point. The $R$-linear mapping spectrum vanishes in this degree.

## 8.4 Dirac cones and stable localization

For an analytic ring $(A,\mathcal M)$ with specified measure objects, Chapter 5 uses the cofiber of the Dirac map in $D(A)$.

$$
K_S^{\mathcal M}
=\operatorname{cofib}\bigl(A[\underline S]\to\mathcal M[S]\bigr).
$$

**Proposition 8.4.1 (Orthogonality criterion for the Dirac map).** For any $E\in D(A)$,

$$
\operatorname{Map}_{D(A)}(K_S^{\mathcal M},E)\simeq0
\quad\Longleftrightarrow\quad
\operatorname{Map}_{D(A)}(\mathcal M[S],E)
\xrightarrow{\sim}\operatorname{Map}_{D(A)}(A[\underline S],E).
$$

**Proof.** Take mapping spectra in the first variable of the cofiber sequence to obtain a fiber sequence. The map from the second term to the third is an equivalence precisely when the first term vanishes. See [Chapter 5](05_analytic_ring_examples.md) for the internal Hom version and comparison with global Hom over an analytic ring.

For a fixed small test family, the presentable stable localization theorem in Volume II gives a reflective localization whose local objects are globally orthogonal to these cofibers. To identify it with the complete modules over a chosen analytic ring and use the corresponding relative tensor product, check the measure objects and the analytic ring axioms. [Appendix G](G_condensed_spectra_and_pyknotic_interfaces.md) lists the inputs.

## 8.5 Adjunctions and six operations in a localization

Let $f:\mathcal X\to\mathcal Y$ be a morphism of $\infty$-topoi induced by sites or geometric objects. Stabilization first gives the adjunction

$$
f^*: \operatorname{Sp}(\mathcal Y)
\rightleftarrows
\operatorname{Sp}(\mathcal X):f_*.
$$

The theories of Section 8.6 also construct compactly supported pushforward and exceptional inverse image in their respective coefficient categories. Together with pullback, pushforward, and internal Hom, the three adjunctions are

$$
f^*\dashv f_* ,
\qquad
f_!\dashv f^!,
\qquad
-\otimes E\dashv\underline{\operatorname{Hom}}(E,-).
$$

Construction of $f_!\dashv f^!$, base change, and the projection formula requires the geometric category, coefficient category, and class of morphisms.

**Proposition 8.5.1 (Descent criterion for a left adjoint).** Let $L_1,L_2$ be exact reflective localizations of presentable stable categories $\mathcal D_1,\mathcal D_2$, respectively. Let $T:\mathcal D_1\rightleftarrows
\mathcal D_2:U$ be an adjunction of the ambient categories. Then $L_2T$ descends along $L_1$ precisely when $U$ takes local objects of $\mathcal D_2$ to local objects of $\mathcal D_1$. If a set of objects $K_s$ generates the source kernel, it suffices to check $L_2T(K_s)\simeq0$.

**Proof.** By the universal property of localization, descent is equivalent to $T$ carrying source local equivalences to target local equivalences. For a source map $a:x\to x'$, this means that $\operatorname{Map}(Tx',y)\to\operatorname{Map}(Tx,y)$ is an equivalence for every target local object $y$. Adjunction identifies this with the test on $a$ using $Uy$. Validity for all source local equivalences means precisely that $Uy$ is source local. In a stable category, local equivalences are maps whose cofibers lie in the kernel. Since $L_2T$ preserves colimits and is exact, if it kills the $K_s$, it kills the whole localizing subcategory they generate.

**Example 8.5.2 (A rationalized representative does not compute base change modulo $p$).** Take a prime $p$. Use $L_1=-\otimes_{\mathbb Z}^{\mathbb L}\mathbb Q$ on the source, the identity localization on the target, and $T=-\otimes_{\mathbb Z}^{\mathbb L}\mathbb F_p$. Multiplication by $p$, viewed as $p:\mathbb Z\to\mathbb Z$, becomes an equivalence under $L_1$, so its cofiber $\mathbb Z/p$ lies in the source kernel. Under $T$, the same map becomes $0:\mathbb F_p\to\mathbb F_p$, and its cofiber has degree-zero homology $\mathbb F_p$. Thus $T$ takes $0$ and $\mathbb Z/p$ to different objects even though their rationalizations agree.

For example take $T=f^*$. If it sends the source Dirac cones into the target localization kernel, then

$$
f^*_{\mathrm{an}}(L_{\mathcal Y}E)\simeq L_{\mathcal X}(f^*E).
$$

For the other adjunctions, base change, and projection formulas, also check the natural transformations and compatibilities supplied by the geometric theory.

## 8.6 Two constructions of the six operations

**External Input 8.6.1 (Coherent six operations on complex analytic spaces).** Theorem 12.15 of the 2026 Clausen–Scholze notes constructs a colimit-preserving $f_!$ on the specified quasi-coherent categories for maps of Hausdorff complex analytic spaces. It gives base change and the projection formula. The adjoint functor theorem for presentable categories supplies the right adjoint $f^!$. [Volume III, Chapter 8](../volume-3/08_six_functors_and_outlook.md) discusses when one can identify $f^!\mathcal O_Y$ and how to use these operations for coherent objects.

**External Input 8.6.2 (Light solid geometry).** Rodríguez Camargo's *Notes on Solid Geometry* gives quasi-coherent six operations for affinoid analytic stacks in the light setting. Corollary 6.3.4 specifies the class of $!$-able morphisms, and Corollary 6.3.19 and Definition 6.3.23 extend the theory from an essentially small geometric basis. Theorem 5.6.8 gives rational cover descent for discrete Huber pairs and can be read alongside Chapter 6 of Volume II. These statements use light profinite test objects. To compare with the full test site fixed here, specify a comparison functor. Lecture IX of Scholze's *Six-Functor Formalisms* offers another route from solid modules to the six operations. See the [sources](SOURCES.md) for references and numbering.

## 8.7 Comparison problems and further reading

**Spectrum-valued stabilization of the pro-étale comparison.** Stabilizing Wolf's equivalence from Chapter 7 gives an equivalence between spectrum objects in the hypercomplete pro-étale $\infty$-topos of $X$ and spectrum objects in $\operatorname{Fun}^{\mathrm{cts}}(\operatorname{Gal}(X),\operatorname{Pyk}(\mathcal S))$. A further question is how chosen coefficients and Dirac-to-measure maps correspond under that equivalence and how it interacts with the chosen solid or analytic localization. [Appendix E](E_current_directions_pyknotic_and_homotopy.md) gives a contrasting example involving the condensed fundamental group.

**Solid duality for formal neighborhoods.** Gao's November 2026 preprint studies formal completions of smooth proper $\mathbb Z$- or $\mathbb F_p$-schemes along closed subschemes. Theorem 1.1 recovers perfect complexes on the formal neighborhood and their inverse limit mapping objects by solid-enriched Cauchy completion. Theorem 1.2 gives internal solid Serre duality on the puncture. It requires the original enriched Serre autoequivalence to preserve the thick subcategory along which completion is taken. The induced autoequivalence shifted by $[-1]$ gives the duality. [Original preprint](https://arxiv.org/abs/2611.39426v1)

**Faithfully flat descent and locally analytic representations.** Theorems 1.5–1.6 of Mikami's 2026 *Fppf-descent for condensed animated rings* give solid module descent for discrete animated rings and animated affinoid algebras. The discrete case assumes faithful flatness and finite presentation on $\pi_0$. Chapter 6 of Volume II treats descent for rational open covers. Comparing the two results identifies the covers and base changes each uses. [Journal article](https://doi.org/10.1017/nmj.2026.10124)

Mikami's accepted manuscript of December 4, 2026 uses the six operations for solid $\mathcal D$-stacks to study finiteness and duality of cohomology for families of $(\varphi,\Gamma)$-modules. Read from the locally analytic representations in Section 2.2 to Section 3.3 to see which duality properties of geometric morphisms the finiteness proof uses. [Accepted manuscript](https://arxiv.org/abs/2504.01780v3)

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-8)

<div data-mb-exercise="v4-8-1">

**Exercise 8.1.** Fix a nonzero spectrum $K=H\mathbb Z$. Let $E(S)=K$ for nonempty $S$ and $E(\varnothing)=0$, with identity restrictions between nonempty objects. Check that the entire Čech diagram satisfies descent for each single surjection and for the empty cover. Then compute the totalization and comparison map for the cover of a two-point space by its two points.

</div>

<div data-mb-exercise="v4-8-2">

**Exercise 8.2.** Take $n=6,m=15$. Compute the kernel and cokernel of multiplication by $6$ on $\mathbb Z/15$ element by element. Write down the nonzero homotopy groups of the corresponding global $R$-linear mapping spectrum and the nonzero homotopy sheaves of the relative tensor spectrum with their values at the point.

</div>

<div data-mb-exercise="v4-8-3">

**Exercise 8.3.** Derive the long exact sequence for the tensor spectrum of Section 8.3 directly from the cofiber sequence, without Tor notation.

</div>

<div data-mb-exercise="v4-8-4">

**Exercise 8.4.** Suppose $T$ satisfies the generator condition of Proposition 8.5.1. Write down the descended functor's value on $L_1E$ and prove that the formula is independent of the representative $E$.

</div>

<div data-mb-exercise="v4-8-5">

**Exercise 8.5.** Write down the first three levels of the spectrum-valued Čech totalization for the finite object $U_I$ of Chapter 7. Explain why it contracts to a finite product when the cover is by disjoint branches.

</div>

<div data-mb-exercise="v4-8-6">

**Exercise 8.6.** In Example 8.1.2A, express the degree-$-1$ homotopy group of the fiber of the difference map $K^2\to K^4$ using coordinates $(00,01,10,11)$. For degree-$1$ data $(u_{ij})$, write the Čech differential on $(0,0,0)$, $(1,1,1)$, and $(0,1,0)$. Use these conditions to show that every degree-$1$ cocycle is already a coboundary.

</div>
