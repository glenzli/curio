# Chapter 40 — Motivic Homotopy, $\mathbb A^1$-Localization, and the Six Operations

How can smooth schemes give a category with both algebraic homotopies and stable cofibers? First require Nisnevich descent, then invert the affine-line projections, and finally choose a suspension object to make invertible. We use [localization from Chapter 23](23_presentable_infinity_categories_and_localizations.md) and [stabilization from Chapter 20](20_stable_infinity_categories_and_spectra.md). One object runs through the chapter, the Tate sphere obtained from the affine line relative to its punctured open complement.

## 40.1 From smooth schemes through two localizations

**Definition 40.1.** Let $S$ be a quasi-compact quasi-separated base scheme. In the chosen universe, let $\operatorname{Sm}_S$ be the category of smooth finitely presented schemes over $S$. The category of space-valued presheaves is

$$
\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S).
$$

**Definition 40.2.** The Nisnevich topology is a Grothendieck topology on $\operatorname{Sm}_S$. A family $\{U_i\to X\}$ of étale maps is a cover if and only if for each $x\in X$ there is a point $u$ of some $U_i$ over $x$ inducing an isomorphism $\kappa(x)\to\kappa(u)$ of residue fields. Nisnevich sheaves of spaces form the $\infty$-topos

$$
\operatorname{Shv}_{Nis}(\operatorname{Sm}_S).
$$

**Definition 40.3.** Write $y_{\mathrm{Nis}}(X)$ for the Nisnevich sheafification of the presheaf represented by $X$. The category of motivic spaces $\mathbf H(S)$ is the localization of $\operatorname{Shv}_{Nis}(\operatorname{Sm}_S)$ at all maps induced by the projections

$$
y_{\mathrm{Nis}}(X\times_S\mathbb A^1_S)\longrightarrow y_{\mathrm{Nis}}(X)
$$

taken as an accessible localization.

**Proposition 40.4.** $\mathbf H(S)$ is a presentable $\infty$-category.

**Proof.** Nisnevich sheafification is an accessible localization of a presentable presheaf category. Definition 40.3 then inverts a small family of maps, giving another presentable category. $\square$

## 40.2 Maps identified by affine-line projections

**Definition 40.5.** A Nisnevich sheaf $F$ is $\mathbb A^1$-invariant if for every $X\in\operatorname{Sm}_S$ the map

$$
F(X)\to F(X\times\mathbb A^1)
$$

is an equivalence.

**Proposition 40.6.** $\mathbf H(S)$ identifies with the reflective subcategory of $\mathbb A^1$-invariant Nisnevich sheaves.

**Proof.** Take mapping spaces from the arrows of Definition 40.3 into $F$. The sheafification adjunction and Yoneda identify the induced maps with those of Definition 40.5. $\square$

**Example 40.7 (Contracting the affine line).** Let $i_0,i_1:\mathbb A^1_S\to \mathbb A^1_S\times_S\mathbb A^1_S$ be the sections given by taking the second coordinate to be $0$ and $1$. In $\mathbf H(S)$ the sections both invert the same projection and are therefore homotopic. Composing with multiplication $(x,t)\mapsto tx$ makes the zero map and identity of the affine line homotopic. This explains the choice of projections to invert in Definition 40.3.

## 40.3 The Tate sphere as a suspension object

**Definition 40.8.** The Tate sphere is the cofiber in the category $\mathbf H_*(S)$ of pointed motivic spaces

$$
T=\operatorname{cofib}\bigl((\mathbb A^1_S\setminus0)_+\longrightarrow(\mathbb A^1_S)_+\bigr).
$$

Here $(-)_+$ adjoins a disjoint base point. By Example 40.7, $\mathbb A^1_S$ is contractible, so the cofiber gives the unreduced suspension of $\mathbb G_m$. Collapsing the path between the two suspension vertices through $1$ gives the equivalent reduced suspension $S^1\wedge(\mathbb G_m,1)$. The stabilization with respect to $T$ is

$$
\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S)).
$$

**External Theorem 40.9.** $\mathbf{SH}(S)$ is a stable presentable symmetric monoidal $\infty$-category with the symmetric monoidal universal property of making $T$ invertible. Its homotopy category is the classical stable motivic homotopy category. See [Hoyois, *The six operations in equivariant motivic homotopy theory*, §6.1, Proposition 6.4(1), and the trivial group case of Remark 6.21](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf).

**External Theorem 40.10 (Betti realization).** For $S=\operatorname{Spec}\mathbb C$, take the homotopy type of the complex points with the analytic topology. Its colimit extension respects Nisnevich descent and $\mathbb A^1$-localization and is compatible with $T$-stabilization. This gives a symmetric monoidal functor

$$
\mathbf{SH}(\mathbb C)\longrightarrow\mathbf{Sp}.
$$

Complex points preserve finite products, so the colimit extension from presheaves is compatible with the pointed smash product. For descent, complex points send Nisnevich covers to families with local sections, so their Čech realization recovers the original space. The $\mathbb A^1$ projection becomes a projection with contractible factor. See [Dugger–Isaksen, *Topological hypercovers and $\mathbb A^1$-realizations*, §5.1 and Theorem 5.2](https://people.math.rochester.edu/faculty/doug/otherpapers/dugger-hypercover.pdf).

Under unstable Betti realization, we can compute $T$ directly. Since $\mathbb C$ is contractible, the pointed homotopy cofiber is the unreduced suspension of $\mathbb C^\times$. The deformation retraction of $\mathbb C^\times$ onto $S^1$ gives

$$
\operatorname{cofib}\bigl((\mathbb C^\times)_+\to\mathbb C_+\bigr)\simeq S^2.
$$

Thus stable Betti realization takes $T$-suspension to double suspension, and $(\mathbb G_m,1)$-suspension to single suspension.

## 40.4 Open–closed decomposition in the stable category

**External Theorem 40.11.** On Noetherian base schemes of finite Krull dimension, $\mathbf{SH}(-)$ has a six-functor formalism. Every morphism $f:X\to Y$ has $f^*\dashv f_*$. If $f$ is separated and of finite type, there is also $f_!\dashv f^!$. Together with the others, the operations are

$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes-,\quad \underline{\operatorname{Hom}}
$$

These operations satisfy base change, the projection formula, and open–closed localization from [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md). For a cartesian square with $f':X\times_Y Y'\to Y'$ the pullback of $f:X\to Y$ along $g:Y'\to Y$ and $g':X\times_YY'\to X$, we have $g^*f_!\simeq f'_!(g')^*$ and the projection formula $f_!(E\otimes f^*F)\simeq f_!E\otimes F$. If $f$ is proper, $f_!\simeq f_*$ gives the corresponding base change for ordinary direct image. If $f$ is smooth and has the exceptional operations above, then $f^!\simeq\Sigma^{T_f}f^*$, with $\Sigma^{T_f}$ the Thom twist by the relative tangent bundle. Applying absolute purity to a regular closed embedding requires the absolute purity theorem and its geometric hypotheses for the chosen coefficients. See [Hoyois, Theorem 6.18 and the trivial group case of Remark 6.21](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf).

**Proposition 40.12.** For an open embedding $j:U\hookrightarrow X$ and its closed complement $i:Z\hookrightarrow X$, there is a cofiber sequence for $E\in\mathbf{SH}(X)$

$$
j_!j^*E\to E\to i_*i^*E.
$$

**Proof.** The first arrow is the counit of $j_!\dashv j^*$ and the second is the unit of $i^*\dashv i_*$. Localization in Theorem 40.11 makes the second arrow the cofiber of the first. $\square$

## 40.5 The cofiber of an open complement and the normal bundle

**External Theorem 40.13 (Homotopy purity).** Let $S$ be a Noetherian scheme of finite Krull dimension and $i:Z\hookrightarrow X$ a closed embedding of smooth $S$-schemes with normal bundle $N_{Z/X}$. Deformation to the normal bundle gives an equivalence in $\mathbf H_*(S)$

$$
X/(X\setminus Z)\simeq \operatorname{Th}(N_{Z/X}).
$$

See [Morel–Voevodsky, *$\mathbb A^1$-homotopy theory of schemes*, §3, Theorem 2.23](https://numdam.org/item/PMIHES_1999__90__45_0/) and [Hoyois, the trivial group case of Theorem 3.23](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf).

**Definition 40.14.** The Thom space of a vector bundle $V\to X$ is

$$
\operatorname{Th}(V)=V/(V\setminus X)
$$

where $X$ is embedded in $V$ by the zero section and the quotient denotes the homotopy cofiber after adjoining base points. For $V=\mathbb A^1_S$ and $X=S$, the result is $T$ from Definition 40.8.

**Proposition 40.15.** For the zero vector bundle $0_X$, $\operatorname{Th}(0_X)\simeq X_+$.

**Proof.** The zero bundle has total space $X$, with empty complement of the zero section. Its Thom space is therefore $\operatorname{cofib}(*\to X_+)\simeq X_+$. $\square$

The origin section $S\hookrightarrow\mathbb A^2_S$ has trivial normal bundle of rank two. Let $U=\mathbb A^1_S\setminus0$. Its complement is covered by $U\times_S\mathbb A^1_S$ and $\mathbb A^1_S\times_S U$, with intersection $U\times_SU$. As Nisnevich sheaves, the complement is the pushout of the two opens over their intersection. Adjoining base points gives $(X\times_S Y)_+$ equivalent to $X_+\wedge Y_+$. The smash product preserves colimits in each variable, so collapsing $U$ in the first coordinate and $U$ in the second coordinate gives

$$
\mathbb A^2_S/(\mathbb A^2_S\setminus0)\simeq T\wedge T.
$$

For $S=\operatorname{Spec}\mathbb C$, Betti realization sends this to $S^2\wedge S^2\simeq S^4$.

## 40.6 Motives as modules

**External Theorem 40.16.** Let $k$ be a perfect field and $e$ its characteristic exponent. There is a motivic Eilenberg–Mac Lane spectrum $H\mathbb Z$ with a symmetric monoidal equivalence

$$
\operatorname{Mod}_{H\mathbb Z[1/e]}(\mathbf{SH}(k))
\simeq
\mathbf{DM}(k,\mathbb Z[1/e]).
$$

The right-hand side is the stable $\infty$-category of Voevodsky motives with finite correspondences. In characteristic $0$, $e=1$. The comparison comes from a symmetric monoidal Quillen equivalence, whose positive-characteristic version requires inverting the characteristic. Over a general base scheme, comparisons also need specified transfers, coefficients, and base hypotheses. See [Röndigs–Østvær, *Modules over motivic cohomology*, main theorem in §1](https://www.sciencedirect.com/science/article/pii/S0001870808001655), [Hoyois–Kelly–Østvær, *The motivic Steenrod algebra in positive characteristic*, §5.2, Theorem 5.8](https://ems.press/content/serial-article-files/32263?nt=1), and [Elmanto–Kolderup, *On modules over motivic ring spectra*, Corollary 5.3](https://arxiv.org/abs/1708.05651).

**Remark 40.17.** With the base field and coefficients of Theorem 40.16, linearization from $\mathbf{SH}(k)$ to motives is the free $H\mathbb Z[1/e]$-module functor $X\mapsto H\mathbb Z[1/e]\otimes X$.

## 40.7 Detecting equivalences on generators

**External Theorem 40.18.** If $S$ is Noetherian of finite Krull dimension, then $\mathbf{SH}(S)$ is compactly generated. A set of compact generators is

$$
\Sigma^{p,q}\Sigma^\infty_T X_+,
$$

where $X\in\operatorname{Sm}_S$ and $p,q\in\mathbb Z$. Here $\Sigma^{p,q}$ is the composite of $p-q$ ordinary suspensions and $q$ suspensions by $(\mathbb G_m,1)$. Both suspensions are invertible in $\mathbf{SH}(S)$. For compactness and generation, see [Hoyois, Proposition 6.4(2)–(3) and the trivial group case of Remark 6.21](https://hoyois.app.uni-regensburg.de/papers/equivariant.pdf).

**Proposition 40.19 (Detection by compact generators).** Let $C$ be a compactly generated stable $\infty$-category, and let $\mathcal G\subseteq C^\omega$ be a set of compact generators. An object $X\in C$ is zero if and only if

$$
\operatorname{Map}_C(\Sigma^mG,X)\simeq *
$$

for all $G\in\mathcal G$ and $m\in\mathbb Z$. Thus a morphism $u:X\to Y$ is an equivalence if and only if

$$
\operatorname{Map}_C(\Sigma^mG,u)
$$

is an equivalence for every $G,m$.

**Proof.** Contractibility of the listed mapping spaces gives, in particular, the vanishing of $\pi_0$ in [Definition 26.2](26_compact_generation_brown_representability_and_bousfield_localization.md). Therefore $X\simeq0$. The converse follows from the universal property of zero. For a map, apply the same test to its fiber. Mapping into $\operatorname{fib}(u)$ gives the fiber of $\operatorname{Map}_C(\Sigma^mG,u)$ at the zero map. $\square$

**Remark 40.20.** For $\mathbf{SH}(S)$, the tests use the geometric generators in Theorem 40.18. To decide whether an exact realization is conservative, one also needs to check that it reflects zero objects. See Proposition 26.4.

The Tate sphere is the cofiber of the punctured open complement, realizes to $S^2$ under Betti realization, and occurs in purity as the Thom space of the trivial line bundle. The companion book *Motivic Homotopy and Six Functors* develops general base change, absolute purity, and Thom twists. [Chapter 5, The six operations and localization](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/motivic-homotopy-six-functors/05_motivic_six_operations_proper_and_localization.md) · [Chapter 6, Thom spaces and purity](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/motivic-homotopy-six-functors/06_homotopy_purity_thom_spaces_and_purity_transformations.md)

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-40)

<div data-mb-exercise="ct-40-1">

**Exercise 40.1.** Define $\operatorname{Sm}_S$ and $\mathcal P(\operatorname{Sm}_S)$.

</div>

<div data-mb-exercise="ct-40-2">

**Exercise 40.2.** Define Nisnevich sheaves of spaces.

</div>

<div data-mb-exercise="ct-40-3">

**Exercise 40.3.** Define the motivic spaces $\mathbf H(S)$.

</div>

<div data-mb-exercise="ct-40-4">

**Exercise 40.4.** Prove that $\mathbf H(S)$ is presentable.

</div>

<div data-mb-exercise="ct-40-5">

**Exercise 40.5.** Define an $\mathbb A^1$-invariant sheaf.

</div>

<div data-mb-exercise="ct-40-6">

**Exercise 40.6.** Prove that motivic spaces identify with $\mathbb A^1$-invariant Nisnevich sheaves.

</div>

<div data-mb-exercise="ct-40-7">

**Exercise 40.7.** Define the Tate sphere $T$.

</div>

<div data-mb-exercise="ct-40-8">

**Exercise 40.8.** Define $\mathbf{SH}(S)$.

</div>

<div data-mb-exercise="ct-40-9">

**Exercise 40.9.** Explain how the universal property induces complex realization.

</div>

<div data-mb-exercise="ct-40-10">

**Exercise 40.10.** State the motivic six operations.

</div>

<div data-mb-exercise="ct-40-11">

**Exercise 40.11.** Write the motivic localization triangle.

</div>

<div data-mb-exercise="ct-40-12">

**Exercise 40.12.** State homotopy purity. Use the cover by the two coordinate opens to compute $\mathbb A^2_S/(\mathbb A^2_S\setminus0)$ and find its complex Betti realization.

</div>

<div data-mb-exercise="ct-40-13">

**Exercise 40.13.** Prove $\operatorname{Th}(0_X)\simeq X_+$.

</div>

<div data-mb-exercise="ct-40-14">

**Exercise 40.14.** Explain how compact generation of $\mathbf{SH}(S)$ detects equivalences.

</div>
