# Chapter 6 — Extremally Disconnected Spaces

Take the convergent-sequence space $S=\mathbb N_{\ge1}\cup\{\infty\}$ from the [preface](00_preface_and_plan.md). Let $S_{\rm e}$ and $S_{\rm o}$ consist of the even and odd points, respectively, together with their limit points. Both are closed subspaces of $S$ with clopen bases and hence are profinite. The inclusions give a finite jointly surjective family

$$
S_{\rm e}\sqcup S_{\rm o}\longrightarrow S.
$$

Each integer has a preimage in exactly one summand. If there were a continuous section, the inverse image along it of the summand containing $\sigma(\infty)$ would be an open neighborhood of $\infty$. It would therefore contain all sufficiently large integers. This contradicts the existence of arbitrarily large integers of both parities, so the cover has no continuous section.

Turning local lifts for a sheaf epimorphism into global lifts requires sections of covers of the test object. Gleason's theorem characterizes compact Hausdorff spaces with this lifting property by the closures of their open sets. The same even–odd cover will acquire a linear section in free condensed abelian groups. There we can follow how the difference between the two limit points enters the gluing. [The linear section in Chapter 7](07_free_objects_and_projectives.md#a-linear-section-of-the-evenodd-cover)

## 6.1 Definition

**Definition 6.1.** A topological space $E$ is extremally disconnected if the closure $\overline U$ of every open set $U\subset E$ is open.

If $E$ is also compact Hausdorff, it is an extremally disconnected compact Hausdorff space. The skeleton of these spaces at the fixed cardinal bound is denoted by $\mathbf{ED}_\kappa$, or $\mathbf{ED}$ for short.

**Example 6.2.** A finite discrete space is extremally disconnected, as is any discrete space.

**Example 6.3.** Give $C=\{0,1\}^{\mathbb N}$ the product topology, and let $U$ consist of sequences whose first $1$ is at an even position. At any fixed position this condition is determined by a finite initial segment, so $U$ is open. Every basic neighborhood of the all-zero sequence contains both a sequence with its first $1$ at an even position and one with its first $1$ at an odd position. The latter has an open neighborhood disjoint from $U$. Thus the all-zero sequence belongs to $\overline U$ and is outside its interior. This gives a profinite space that is not extremally disconnected.

**Remark 6.4.** An extremally disconnected compact Hausdorff space is often called a Stonean space. If $U$ is an open neighborhood of $x$, regularity of compact Hausdorff spaces gives an open set $V$ with $x\in V\subseteq\overline V\subseteq U$. Extremal disconnectedness makes $\overline V$ clopen, so the space has a clopen basis and is profinite.

## 6.2 Projectivity

The importance of extremally disconnected spaces stems from the following classical theorem.

**Theorem 6.5 (Gleason).** For a compact Hausdorff space $E$, the following are equivalent.

1. The space $E$ is extremally disconnected.
2. For every surjection $q:X\to Y$ of compact Hausdorff spaces and continuous map $f:E\to Y$, there is a continuous $\tilde f:E\to X$ with
   $$
   q\circ \tilde f=f.
   $$

Thus the extremally disconnected compact Hausdorff spaces are precisely the projective objects of $\mathbf{CHaus}$ with respect to surjections.

**Proof.** Appendix O first chooses a minimal closed subspace of the domain of a surjection that still maps onto the target, then uses extremal disconnectedness to construct a section. The reverse implication identifies the closure of an open set as a clopen preimage under a section. [Proof in this book](O_gleason_projectivity_modules.md#o4-lifting-for-compact-hausdorff-spaces) · [Gleason, *Projective topological spaces*, Theorem 2.5](https://doi.org/10.1215/ijm/1255454110)

**Corollary 6.6.** If $E$ is extremally disconnected and $q:X\to E$ is a surjection of compact Hausdorff spaces, then $q$ admits a continuous section

$$
\sigma:E\to X,
\qquad q\circ\sigma=\operatorname{id}_E.
$$

**Proof.** Apply Theorem 6.5 with $Y=E$ and $f=\operatorname{id}_E$. $\square$

## 6.3 Covers split over extremally disconnected spaces

**Proposition 6.7.** Suppose $E$ is extremally disconnected and

$$
\{S_i\to E\}_{i=1}^n
$$

is a finite jointly surjective cover. Then the induced surjection

$$
q:\coprod_i S_i\to E
$$

has a continuous section.

**Proof.** The finite disjoint union $\coprod_i S_i$ is compact Hausdorff and $q$ is a continuous surjection. Corollary 6.6 provides a section. $\square$

A section $\sigma:E\to\coprod_i S_i$ amounts to a finite clopen partition of $E$ and a choice of lift to one $S_i$ on each piece. Each summand of $\coprod_iS_i$ is clopen, so each $\sigma^{-1}(S_i)$ is clopen in $E$.

**Remark 6.8.** A section of a finite jointly surjective cover chooses a lift on every clopen piece. Assemble the local sections into a section on the disjoint union, then pull it back along this choice to get a lift on $E$. Section 6.5 writes these two steps as formulas.

## 6.4 Enough extremally disconnected test objects

**Theorem 6.9 (extremally disconnected covers).** For every compact Hausdorff space $K$, there is an extremally disconnected compact Hausdorff space $E$ and a surjection

$$
E\to K.
$$

**Proof.** [Proposition A.3 of Appendix A](A_universes_and_size.md#a2-why-the-strong-limit-condition-is-needed) constructs $E$ as the Stone–Čech compactification of the discrete space $|K|_{\mathrm{disc}}$ and checks the fixed cardinal bound. $\square$

If no proper closed subset of the domain maps onto $K$, the cover is irreducible and is called a Gleason projective cover. Any two such covers have a unique homeomorphism over $K$. [The regular-open construction and uniqueness](J_regular_open_and_gleason_cover_details.md)

**Corollary 6.9A (the extremally disconnected test site).** Restriction to $\mathbf{ED}_\kappa$ identifies condensed sets with contravariant set-valued functors taking finite disjoint unions to products. The empty disjoint union goes to the terminal object. The same description holds for condensed abelian groups with values in abelian groups.

**Proof.** Theorem 6.9 gives cover density and Theorem B.1 of [Appendix B](B_site_comparison_theorem.md) gives the comparison. The sections of Proposition 6.7 allow each cover to be refined by a finite clopen partition. Clopen parts are still extremally disconnected, so the sheaf condition for the induced topology reduces to the product condition for partitions by Corollary B.3. This is precisely the first condition singled out for the compact Hausdorff site in [Proposition 3.2A](03_condensed_sets.md#combining-a-covering-family-into-one-surjection). $\square$

**Corollary 6.10.** If a condensed set $X$ satisfies

$$
X(E)=\varnothing,
$$

for every nonempty extremally disconnected test space $E$, then $X$ is the initial condensed set $\underline\varnothing$. Its value on a nonempty test space is empty, and its value on the empty test space is a singleton.

**Proof.** If there were an $x\in X(S)$ for nonempty $S\in\mathbf{CHaus}_\kappa$, choose an extremally disconnected surjection $q:E\to S$. Then $E$ is nonempty and restriction gives

$$
x|_E\in X(E),
$$

contrary to the hypothesis. The empty cover gives $X(\varnothing)\cong *$, so $X\cong\underline\varnothing$. For any condensed set $Y$, a morphism from $\underline\varnothing$ to $Y$ must use an empty map on each nonempty test space and the unique map between singletons on the empty test space. These prescriptions define a unique natural transformation, so $\underline\varnothing$ is initial. $\square$

Extremally disconnected objects detect monomorphisms, epimorphisms, and isomorphisms. See [Appendix K](K_ed_cover_detection_and_effective_epimorphisms.md).

## 6.5 Exactness of evaluation on extremally disconnected spaces

**Theorem 6.11.** Let $E$ be an extremally disconnected compact Hausdorff space. The evaluation functor

$$
\operatorname{ev}_E:\mathbf{CondAb}\to\mathbf{Ab},
\qquad A\mapsto A(E)
$$

is exact.

**Proof.** Left exactness comes from objectwise computation of kernels in the sheaf category. If

$$
0\to A'\to A\to A''
$$

is left exact, then for every $S$ the sequence

$$
0\to A'(S)\to A(S)\to A''(S)
$$

is left exact.

We must show that evaluation on $E$ preserves epimorphisms. Let $f:A\to B$ be epic in $\mathbf{CondAb}$ and take $b\in B(E)$. A sheaf epimorphism has the local lifting property, so there is a cover

$$
\{S_i\to E\}_{i=1}^n
$$

and elements $a_i\in A(S_i)$ with

$$
f(a_i)=b|_{S_i}.
$$

Let $q:\coprod_iS_i\to E$. Proposition 6.7 gives a section $\sigma:E\to\coprod_iS_i$. The product condition for finite disjoint unions assembles the local elements $a_i$ into

$$
\tilde a\in A(\coprod_iS_i)
\cong \prod_i A(S_i).
$$

Restrict along $\sigma$ to obtain

$$
a=\sigma^*(\tilde a)\in A(E).
$$

Since $q\circ\sigma=\operatorname{id}_E$ and $f(\tilde a)=q^*b$, naturality gives

$$
f(a)=b.
$$

Thus $A(E)\to B(E)$ is surjective, proving exactness. $\square$

**Remark 6.12.** A point is extremally disconnected, so $A\mapsto A(*)$ is exact. In Exercise 4.4 the quotient map $\underline{\mathbb R}\to\underline{\mathbb R/\mathbb Z}$ is a sheaf epimorphism, but the identity section of the circle admits no lift. This gives a compact Hausdorff parameter for which evaluation fails to be exact. The even–odd cover at the start of the chapter shows explicitly that even a profinite parameter need not admit the continuous section used in Proposition 6.7.

## 6.6 Splitting covers turns local lifts into global lifts

Gleason projectivity splits every finite jointly surjective cover of an extremally disconnected space. Theorem 6.9 covers every compact Hausdorff space by one of these objects. Together they show that extremally disconnected spaces detect condensed objects and that local lifts for sheaf epimorphisms yield pointwise surjectivity. Hence $A\mapsto A(E)$ is exact for every extremally disconnected $E$. The next chapter represents evaluation by Hom and turns these topological test objects into projective generators.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-6)

<div data-mb-exercise="v1-6-1">

**Exercise 6.1.** Prove that every discrete space is extremally disconnected.

</div>

<div data-mb-exercise="v1-6-2">

**Exercise 6.2.** Let $E$ be extremally disconnected and $\{S_i\to E\}$ a finite jointly surjective cover. Prove that a section $\sigma:E\to\coprod_iS_i$ gives a finite clopen partition of $E$.

</div>

<div data-mb-exercise="v1-6-3">

**Exercise 6.3.** Verify in detail the naturality calculation giving $f(a)=b$ in Theorem 6.11.

</div>

<div data-mb-exercise="v1-6-4">

**Exercise 6.4.** For the two-member cover $\{S_{\rm e}\to S,S_{\rm o}\to S\}$ at the beginning of the chapter, write out the matching condition on $S$ for a condensed set $F$. Which overlap forces the sections on the even and odd summands to agree?

</div>
