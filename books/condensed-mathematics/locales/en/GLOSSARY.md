# Glossary

By Glen Li and GPT 6.2 Sol

## A

**acyclic covering**

An open cover is acyclic for a sheaf $\mathcal F$ if every nonempty finite intersection has $H^q(U_{i_0}\cap\cdots\cap U_{i_r},\mathcal F)=0$ for $q>0$. The Čech complex of the cover then computes the cohomology of $\mathcal F$. [From Čech to derived cohomology](volume-3/I_cech_hypercohomology_and_spectral_sequences.md)

**analytic ring**

A condensed ring $A$ equipped with specified measure objects $\mathcal M[S]$ and Dirac maps. The analytic axiom says that comparison by the Dirac map is an equivalence on internal derived Hom into a complex in nonnegative homological degrees whose terms are direct sums of measure objects. This axiom enters the construction of complete modules and the derived analytic tensor product. [Analytic ring axioms](volume-2/03_analytic_rings_formal_conditions.md#32-the-analytic-axiom)

**analyticization**

The reflective localization from the ordinary derived category of $A$-modules to the complete module category $D(A,\mathcal M)$. [Analyticization](volume-2/04_analyticization_and_bousfield_localization.md)

## B

**Bousfield localization**

Localization obtained by inverting a specified family of morphisms. In the stable setting, local objects are right orthogonal to the cofibers of those morphisms, as tested by mapping spectra. The objects sent to zero form the kernel of the localization. [Stable localization](volume-2/C_bousfield_localization_formalism.md)

## C

**Cartan A/B**

Let $X$ be a Stein space and let $\mathcal F$ be a coherent analytic sheaf. Theorem A says the germs of global sections generate each stalk. Theorem B gives $H^q(X,\mathcal F)=0$ for $q>0$. [Stein spaces and Cartan's theorems](volume-3/V_stein_cartan_and_coherent_sheaf_tools.md)

**Čech nerve**

The simplicial object of a cover $U\to X$, with level $n$ the $(n+1)$-fold fiber product $U^{\times_X(n+1)}$. For a covering family, index each level by tuples, allowing repeated indices. [Čech nerves and totalization](volume-2/G_cech_descent_and_totalization.md)

**coherent sheaf**

A locally finitely generated sheaf with the property that any local morphism from a finite-rank free module to it has locally finitely generated kernel. Over a coherent sheaf of rings, local finite presentation gives this kernel condition. Oka's theorem gives coherence of the structure sheaf of a complex space. [Coherent sheaves and local resolutions](volume-3/02_coherent_sheaves_and_derived_categories.md) · [Stacks Project, Lemma 17.12.2](https://stacks.math.columbia.edu/tag/01BW)

**compact Hausdorff site**

The site of compact Hausdorff spaces within the fixed size convention, with finite jointly surjective covers. [The compact Hausdorff test site](volume-1/02_compact_hausdorff_and_profinite.md)

**condensed set**

A set-valued sheaf on the compact Hausdorff test site. The profinite and extremally disconnected test sites give equivalent descriptions with the same size convention. [Condensed sets](volume-1/03_condensed_sets.md) · [Comparison of sites](volume-1/05_comparison_of_test_sites.md)

**condensed abelian group**

An abelian group-valued sheaf on the compact Hausdorff test site. [Condensed abelian groups](volume-1/04_condensed_abelian_groups.md)

## D

**Dirac-to-measure cone**

The derived cofiber of the map $A[\underline S]\to\mathcal M[S]$ from the free module. Orthogonality to this cofiber detects the Dirac extension property. [The Dirac cofiber criterion](volume-2/03_analytic_rings_formal_conditions.md)

**Dolbeault complex**

The complex of smooth $(0,q)$-forms with values in a holomorphic vector bundle on a complex manifold, with differential $\bar\partial$. It resolves the sheaf of holomorphic sections. On a paracompact manifold, global forms compute its cohomology. For a general coherent sheaf, perform the corresponding derived computation on the chosen resolution. [Dolbeault complexes](volume-3/03_dolbeault_complexes_and_liquid_modules.md)

**dualizing complex**

A complex representing the duality functor in Grothendieck–Serre duality. The usual normalization in the smooth, pure $n$-dimensional case is $\omega_X[n]$. A duality statement on a singular space should specify the dualizing complex. [Dualizing complexes](volume-3/AD_dualizing_complex_and_general_serre_duality.md)

## E

**extremally disconnected space**

A space in which the closure of every open set is open. Among compact Hausdorff spaces, this is equivalent to projectivity with respect to surjections. [Extremally disconnected spaces and lifting](volume-1/06_extremally_disconnected_spaces.md)

## F

**fine sheaf**

A sheaf admitting endomorphism partitions of unity subordinate to locally finite covers. On a paracompact Hausdorff space, fine sheaves are acyclic for global sections and can be used to compute their derived functors. [Fine sheaves and the Dolbeault resolution](volume-3/N_fine_sheaves_and_dolbeault_resolution_details.md)

**Fréchet-liquid comparison**

Condensations of classical Fréchet spaces belong to the liquid category. Applying this construction termwise in a cohomology computation also requires checking the topologies of the relevant images and quotients, and continuous lifting of parameter families. [Fréchet complexes and closed range](volume-2/P_liquid_frechet_complexes_and_closed_range.md)

## G

**GAGA**

Analytification compares algebraic coherent sheaves on a proper finite type complex scheme with coherent sheaves on its analytic space. Classical GAGA compares coherent sheaves and their cohomology. A derived version must specify the categories of complexes. [GAGA](volume-3/06_gaga.md)

**Gleason cover**

An irreducible continuous surjection from an extremally disconnected compact Hausdorff space. Irreducibility means that no proper closed subset of the source surjects onto the target. Construct it using the Stone space of the regular open algebra. Any two such covers admit a unique homeomorphism over the target. [Irreducibility and uniqueness](volume-1/J_regular_open_and_gleason_cover_details.md#j4-extremal-disconnectedness-and-irreducibility) · [Stacks Project, Lemma 5.26.9](https://stacks.math.columbia.edu/tag/090D)

**Grothendieck–Riemann–Roch**

The Todd-corrected Chern character commutes with the appropriate proper pushforward. The notes use both the algebraic Chow group version and the Hodge cohomology version for complex manifolds, under their respective hypotheses. [Riemann–Roch](volume-3/07_hirzebruch_riemann_roch.md)

## H

**Hodge–Fredholm theorem**

An elliptic complex with a metric on a closed manifold has finite-dimensional cohomology, represented uniquely by harmonic forms. Its closed ranges and Green operators also enter topological comparison of the complexes. [Elliptic complexes and the Hodge theorem](volume-3/Z_elliptic_complexes_and_hodge_theorem.md)

**hyperdescent**

For every hypercover, the value on the object is equivalent to the totalization of the entire descent diagram. Čech descent tests the Čech nerves of covers. [Spectrum-valued Čech descent and hyperdescent](volume-4/08_catalogue_and_open_problems.md#81-from-equalizers-to-hyperdescent)

## L

**liquid vector space**

For $0<p\le1$, a condensed abelian group $V$ is $p$-liquid if for every profinite $S$ each map $\underline S\to U(V)$ of condensed sets extends uniquely to a map $\mathcal M_{<p}[S]\to V$ of condensed abelian groups. Here $U$ forgets the group structure. Such objects have a natural condensed real vector space structure. [Liquid vector spaces](volume-2/05_liquid_vector_spaces.md)

**localizing subcategory**

A full subcategory of a stable category closed under shifts, cofibers, and small colimits. [Localization of presentable stable categories](volume-2/O_presentable_localization_and_exactness.md)

## N

**Nöbeling theorem**

For a profinite set $S$, the group $C(S,\mathbb Z)$ of continuous functions to the discrete integers is free abelian. [Proofs of Nöbeling's theorem](volume-1/P_nobeling_proof_modules.md)

## P

**perfect complex**

An object of a derived category represented locally by a bounded complex of finite-rank free modules. A coherent sheaf on a singular space can have unbounded Tor-amplitude, so coherence and perfectness require separate checks. [Perfect complexes](volume-3/02_coherent_sheaves_and_derived_categories.md) · [Counterexample at a singular closed point](volume-3/AC_grauert_direct_image_and_finiteness.md#ac4-the-derived-direct-image)

**pro-étale topology**

In the Bhatt–Scholze site, objects are weakly étale schemes over $X$ and covers are fpqc. Inverse limits of étale objects with affine transition maps give local models. [The pro-étale and condensed sites](volume-4/07_pro_etale_and_condensed.md)

**pyknotic object**

A sheaf on compact Hausdorff spaces valued in a specified category and satisfying hyperdescent. With values in spaces it is a pyknotic space. With the same size conventions, the discrete-space-valued case gives condensed sets. [Pyknotic objects and condensed homotopy](volume-4/E_current_directions_pyknotic_and_homotopy.md)

## R

**regular open algebra**

The complete Boolean algebra of open sets satisfying $U=\operatorname{int}\overline U$. The supremum of a family of regular opens is the interior of the closure of their union. [The regular open algebra](volume-1/J_regular_open_and_gleason_cover_details.md)

**rational localization**

Given numerators $f_i$ and denominator $g$ satisfying the rational-domain conditions, choose the locus of a Huber pair on which the denominator is nonzero and $|f_i|\le |g|$, and construct its coordinates. In the discrete case used here, the underlying ring is $A[1/g]$, and the subring of bounded elements is the integral closure of $A^+[f_i/g]$ in it. [Rational localization of discrete Huber pairs](volume-2/06_discrete_huber_pairs_and_analytic_rings.md)

## S

**Serre duality**

Let $X$ be a compact smooth complex $n$-manifold and let $\mathcal F$ be a coherent sheaf. Serre duality identifies the linear dual of $H^i(X,\mathcal F)$ with $\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)$. General duality formulas use a suitable dualizing complex. [Serre duality](volume-3/05_serre_duality.md) · [General dualizing complexes](volume-3/AD_dualizing_complex_and_general_serre_duality.md)

**solid abelian group**

A condensed abelian group for which, for each profinite $S$, restriction along the Dirac map identifies morphisms out of $\mathbb Z^\square[S]$ with all sections over $S$. [Definition of solid abelian groups](volume-1/12_solid_abelian_groups.md)

**solidification**

The reflective left adjoint to the inclusion of the full subcategory of solid objects. There is an abelian group version and a derived version, which acts on complexes. [The solid derived category](volume-2/01_solid_derived_categories.md)

**spectra-valued sheaf**

A spectrum-valued presheaf satisfying totalization for the Čech diagram of every cover. Requiring this for every hypercover gives hypercomplete spectrum-valued sheaves. [Two descent conditions for spectra](volume-4/08_catalogue_and_open_problems.md#81-from-equalizers-to-hyperdescent)

**Stein space**

A complex space on which global holomorphic functions separate points, holomorphic hulls of compact sets are compact, and locally at every point finitely many global holomorphic functions give an embedding. [Stein spaces and coherent sheaves](volume-3/V_stein_cartan_and_coherent_sheaf_tools.md)

## T

**Todd class**

The characteristic class in Riemann–Roch that corrects the relation between the Chern character and pushforward. [Characteristic classes and Riemann–Roch](volume-3/P_characteristic_classes_and_riemann_roch_algebra.md)

## W

**Weierstrass division**

A convergent power series can be divided by a distinguished polynomial in the specified variable, with a remainder polynomial of smaller degree in that variable. [Weierstrass division and Oka coherence](volume-3/AF_weierstrass_oka_coherence_local_algebra.md)
