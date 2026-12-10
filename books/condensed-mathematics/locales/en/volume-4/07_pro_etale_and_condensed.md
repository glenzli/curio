# Chapter 7: Projective local objects on two sites

A finite set $I$ can be viewed as a compact discrete space or as the set of branches of a finite étale object $\coprod_I\operatorname{Spec}k$ over a field. The sheaf condition reduces to a finite product on both sides. We compute this equalizer and then use a split cover to construct a Čech contraction. With an infinite profinite parameter space, the spectrum of the ring of continuous $k$-valued functions gives an actual comparison functor. Wolf's theorem then leads to the higher comparison for general schemes.

## 7.1 The two sites

On the condensed side, take

$$
\mathbf{CHaus}_\kappa
$$

with its finite jointly surjective covers. Condensed sets or abelian groups are sheaves on this site. A test object carries a compact Hausdorff topology and has no structure map to a scheme.

On the geometric side, fix a scheme $X$ and take the small Bhatt–Scholze pro-étale site

$$
X_{\operatorname{proet}}.
$$

In Bhatt–Scholze's original convention, the objects are weakly étale maps $U\to X$, meaning that the map and the diagonal $U\to U\times_XU$ are both flat. The covers are fpqc covers among these objects. Filtered colimits of étale algebras can be used in affine charts because a weakly étale ring map $A\to B$ has a faithfully flat ind-étale extension $B\to C$ such that $A\to C$ is also ind-étale. See Bhatt–Scholze, Definition 4.1.1, Remark 4.1.2, and Theorem 2.3.4 for the definition, size conventions, and refinement, respectively. [Original paper](https://arxiv.org/abs/1309.1198)

The two categories are

$$
\operatorname{Shv}(\mathbf{CHaus}_\kappa)
\quad\text{and}\quad
\operatorname{Shv}(X_{\operatorname{proet}}).
$$

The sheaf constructions alone furnish no functor between these categories. In particular, a profinite set $S$ does not come with the structure of an $X$-scheme, and a pro-étale object $U\to X$ does not automatically give a compact Hausdorff space.

## 7.2 Worked example: The same equalizer shape on finite branches

Let $k$ be an algebraically closed field, let $X=\operatorname{Spec}k$, and take a finite set $I$. On the pro-étale side put

$$
U_I=\coprod_{i\in I}X\longrightarrow X.
$$

This is a finite étale object. The branch inclusions $X_i\to U_I$ form a cover, and

$$
X_i\times_{U_I}X_j
\cong
\begin{cases}
X,&i=j,\\
\varnothing,&i\ne j.
\end{cases}
$$

If $G$ is a set-valued pro-étale sheaf, its sheaf equalizer is

$$
G(U_I)\longrightarrow
\prod_{i\in I}G(X_i)
\rightrightarrows
\prod_{(i,j)\in I^2}G(X_i\times_{U_I}X_j).
$$

The off-diagonal intersections are empty, and the two restrictions on each diagonal agree. Using $G(\varnothing)=*$ gives

$$
G(U_I)\cong\prod_{i\in I}G(X).
$$

For a sheaf of abelian groups, the value at the empty object is $0$ and the conclusion is the same.

On the condensed side, give the same finite set $I$ the discrete topology and cover it by the points $\{i\}\to I$. The intersections satisfy

$$
\{i\}\times_I\{j\}
\cong
\begin{cases}
*,&i=j,\\
\varnothing,&i\ne j.
\end{cases}
$$

Thus every condensed sheaf $F$ satisfies

$$
F(I)\cong\prod_{i\in I}F(*).
$$

The inputs are $G$ and $F$, respectively. In each case we insert the cover into the sheaf equalizer and obtain a finite product. An identification between the outputs would require an identification $G(X)\cong F(*)$. The calculation shows the shared form of descent on these covers.

## 7.3 Detecting a sheaf using test objects

The following proposition depends only on the site and can be applied in both settings.

**Proposition 7.3.1 (Detection by covers).** Let $\mathcal C$ be a site and let $\mathcal P\subset\mathcal C$ be a family of objects. Suppose every $U\in\mathcal C$ has a cover $\{P_a\to U\}$ with $P_a\in\mathcal P$. If an abelian sheaf $F$ satisfies $F(P)=0$ for all $P\in\mathcal P$, then $F=0$.

**Proof.** For any $U$, choose such a cover. Separatedness gives an injection

$$
F(U)\hookrightarrow\prod_aF(P_a).
$$

The right side is zero, so $F(U)=0$. This holds for every $U$, hence $F$ is the zero sheaf.

For projective lifting and the existence of covers on the condensed site, see [Volume I, Chapter 6](../volume-1/06_extremally_disconnected_spaces.md#62-projectivity). On the geometric side use w-contractible affine objects. A faithfully flat weakly étale map to such an object has a section, and every affine scheme has a cover by such objects. This uses Bhatt–Scholze, Definition 1.4, Theorem 1.5, and Lemma 4.2.7. [Original paper](https://arxiv.org/abs/1309.1198)

## 7.4 Split covers and the Čech contraction

Projective local objects are useful because they provide covers with sections. Suppose the cover $V\to P$ has a section $s:P\to V$. Its augmented Čech nerve is

$$
\cdots
V\times_PV\times_PV
\rightrightarrows
V\times_PV
\rightrightarrows
V
\longrightarrow P.
$$

**Proposition 7.4.1 (Contraction for a split cover).** Suppose $p:V\to P$ has a section and the iterated fiber products exist. For every presheaf $F$ of abelian groups, the augmented Čech cochain complex is contractible.

**Proof.** Write $V_q=V^{\times_P(q+1)}$ and $V_{-1}=P$. Let $a_q:V_q\to V_{q+1}$ insert the value of the section over the common base point before the existing coordinates, and put $a_{-1}=s$. Write $\partial_i$ for the face map deleting coordinate $i$. For $q\ge0$, we have $\partial_0a_q=\operatorname{id}$ and $\partial_i a_q=a_{q-1}\partial_{i-1}$ for $i\ge1$. Put $h^{q+1}=F(a_q)$ and $d^q=\sum_{i=0}^{q+1}(-1)^i F(\partial_i)$. Contravariance gives

$$
h^{q+1}d^q
=\operatorname{id}-d^{q-1}h^q.
$$

For $q=-1$, we have $h^0d^{-1}=F(p\circ s)=\operatorname{id}$. This gives a contraction of the entire augmented complex.

When computing a complex of free groups at an extremally disconnected test object $T$, Volume I chooses a set-theoretic section of each $\operatorname{Cont}(T,E)\twoheadrightarrow\operatorname{Cont}(T,S)$. Exactness at every $T$ suffices to check the sheafified complex. Here the section is a site morphism $s:P\to V$, so insertion of the section gives a contraction for every contravariant presheaf $F$. Extremally disconnected and w-contractible objects both supply these sections for appropriate covers. [Volume I, Appendix G, Section G.3](../volume-1/G_basic_ext_and_tor_calculations.md#g3-čech-type-resolutions)

The contraction applies to the chosen cover. For instance, on the usual site of opens of the circle $S^1$, the identity cover has a section and its positive Čech cohomology vanishes. The exponential map gives a short exact sequence of sheaves

$$
0\longrightarrow \mathbb Z_{S^1}\longrightarrow\mathcal C^0_\mathbb R
\xrightarrow{\exp(2\pi i-)}\mathcal C^0_{S^1}\longrightarrow0,
$$

where $\mathbb Z_{S^1}$ is the locally constant sheaf of integers. The identity map $S^1\to S^1$ has no continuous global logarithm. In the long exact sequence of global sections, its image under the connecting map is a nonzero class in $H^1(S^1,\mathbb Z_{S^1})$. The next chapter returns to the condensed site and identifies derived sections with the negative homotopy groups of the section spectrum. [Local lifting for the exponential map](../volume-1/L_boundary_examples_and_counterexamples.md#l1-a-sheaf-epimorphism-that-fails-to-be-surjective-on-sections) · [Section 8.2](08_catalogue_and_open_problems.md#82-eilenbergmac-lane-objects-and-derived-sections)

## 7.5 A comparison functor for profinite levels

Fix a field $k$ and $X=\operatorname{Spec}k$. Regard $k$ as discrete and take $\kappa>|k|$ when comparing size cutoffs.

**Proposition 7.5.1 (Profinite parameters over a field).** For a profinite set $S=\varprojlim_iS_i$, with $S_i$ running over finite clopen quotients, define

$$
U_S=\varprojlim_i\coprod_{s\in S_i}X
\cong\operatorname{Spec}C(S,k),
\qquad C(S,k)=\varinjlim_i k^{S_i}.
$$

Then $S\mapsto U_S$ defines a functor to $X_{\mathrm{proet}}$ preserving fiber products and taking finite jointly surjective families to covers. If $G$ is a sheaf of sets on $X_{\mathrm{proet}}$, then $S\mapsto G(U_S)$ is a sheaf on the profinite site.

**Proof.** Each continuous function $S\to k$ factors through the quotient by its finitely many nonempty clopen fibers, so $C(S,k)=\varinjlim_i k^{S_i}$. This is a filtered colimit of finite étale $k$-algebras, so $U_S\to X$ is weakly étale (Stacks Project, Tag 097N).

For an $X$-scheme $Y$, an $X$-map to $\coprod_{s\in S_i}X$ is equivalent to a clopen decomposition indexed by $S_i$, permitting empty pieces. This is a continuous map $|Y|\to S_i$. Taking the limit gives a natural bijection

$$
\operatorname{Hom}_X(Y,U_S)\cong\operatorname{Cont}(|Y|,S).
$$

The right side is functorial in $S$ and takes fiber products of spaces to fiber products of sets. Yoneda gives the claimed functor and fiber product comparison. Substituting $\operatorname{Spec}K$ for any extension $K/k$ gives the same set $S$, with base extension from $k$-rational points corresponding to the identity. Thus every point of $U_S$ comes from a $k$-rational point by applying the formula to the residue field, with a unique label $s$. A continuous map $P_i\to S$ induces the original map on points under $U_{P_i}\to U_S$. Basic opens $D(f)$ correspond to $\{s:f(s)\ne0\}$, and any clopen set arises by taking its indicator function for $f$. Hence the bijection on points is a homeomorphism.

Any morphism between objects of $X_{\mathrm{proet}}$ is weakly étale (Bhatt–Scholze, Lemma 4.1.7). For a finite jointly surjective family $P_i\to S$, the source and target are affine and $\coprod_i U_{P_i}\to U_S$ is flat, quasicompact, and surjective. It is thus an fpqc cover. Compatibility with covers and double intersections pulls the equalizer condition for $G$ back to the profinite site.

For $S=\mathbb N\cup\{\infty\}$, $C(S,k)$ is the ring of eventually constant sequences.

**Example 7.5.2 (A colimit of sections at finite levels).** Take an infinite profinite space $S$ and set $G=h_{U_S}$. Representable presheaves satisfy fpqc descent, so this is a pro-étale sheaf. [Stacks Project, Lemma 35.13.7](https://stacks.math.columbia.edu/tag/023Q) By the homeomorphism and morphism formula above, $G(U_{S_i})$ consists of maps from a finite quotient $S_i$ to $S$. Pullback along $U_S\to U_{S_i}$ gives continuous maps $S\to S$ factoring through the finite quotient. Thus the image of

$$
\varinjlim_i G(U_{S_i})\longrightarrow G(U_S)
$$

consists of continuous maps with finite image. The identity of $U_S$ corresponds to $\operatorname{id}_S$ and lies outside that image.

If $k$ is separably closed, Bhatt–Scholze, Example 4.1.10, classifies the quasicompact quasiseparated pro-étale objects over $\operatorname{Spec}k$ as the $U_S$, with covers corresponding to families with finite jointly surjective subfamilies. Over such a field, the profinite test site identifies a covering basis for the geometric site. [Original paper](https://arxiv.org/abs/1309.1198)

## 7.6 The pro-étale–pyknotic comparison

**External Input Theorem 7.6.1 (Wolf).** Let $X$ be a coherent scheme and let $\operatorname{Gal}(X)$ be its Galois category in the sense of Barwick–Glasman–Haine. The hypercomplete pro-étale $\infty$-topos of $X$ is equivalent to the category of continuous representations of $\operatorname{Gal}(X)$ in pyknotic spaces.

This comparison uses $\operatorname{Gal}(X)$, coherence of $X$, and hypercompleteness on the pro-étale side. The preceding construction $S\mapsto G(U_S)$ uses an explicit comparison functor over a field and gives a condensed set by comparison of profinite test sites. Stabilizing Wolf's equivalence provides a spectrum-valued setting. Comparing solid or analytic localization along it additionally requires identification of the corresponding Dirac-to-measure cofibers and monoidal structures.

## 7.7 Scope of the common arguments

The shared conclusions are formal. Finite disjoint branches turn sheaf values into products. Enough good test objects detect zero sheaves, and a cover with a section contracts its augmented Čech complex. These assertions apply in both settings because their proofs use only covers and the sheaf axioms. The geometric construction of the good objects, the validity of the pro-étale inverse limits, and the possible comparison functors are specific to the sites. Appendix D gives a side-by-side comparison and common pitfalls. The finite example and contraction proof are the main calculations here.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-7)

<div data-mb-exercise="v4-7-1">

**Exercise 7.1.** For $I=\{0,1,2\}$, write all nonempty intersection terms in the equalizer of Section 7.2 and explicitly construct the inverse of $G(U_I)\to G(X)^3$.

</div>

<div data-mb-exercise="v4-7-2">

**Exercise 7.2.** Generalize Proposition 7.3.1 to show that a sheaf morphism which is injective on every $P\in\mathcal P$ is injective on every object.

</div>

<div data-mb-exercise="v4-7-3">

**Exercise 7.3.** Write the first four terms of the augmented Čech complex of a cover with a section. Expand $dh+hd=\operatorname{id}$ on $F(V)$ and on $F(V\times_P V)$.

</div>

<div data-mb-exercise="v4-7-4">

**Exercise 7.4.** Let $S=\mathbb N\cup\{\infty\}$. Prove that $C(S,k)$ is the ring of eventually constant $k$-valued sequences and write it as a filtered colimit of the finite function rings $k^{S_i}$.

</div>

<div data-mb-exercise="v4-7-5">

**Exercise 7.5.** Use $S$ from Proposition 7.5.1 and a two-member jointly surjective cover $P_0,P_1\to S$. Write down the sheaf equalizer for $F_G(S)=G(U_S)$. Identify where the comparison between $U_{P_i\times_SP_j}$ and $U_{P_i}\times_{U_S}U_{P_j}$ is used.

</div>

<div data-mb-exercise="v4-7-6">

**Exercise 7.6.** Explain point by point why Theorem 7.6.1 does not assert
$\operatorname{Shv}(X_{\operatorname{proet}})\simeq
\operatorname{Shv}(\mathbf{CHaus})$.

</div>
