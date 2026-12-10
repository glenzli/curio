# Chapter 47 — Stratified Homotopy, Exit-Path Categories, and Constructible Sheaves

A local system on a punctured disk is governed by monodromy around the origin. Adding a stalk at the origin also requires specifying how it fits the data on the punctured disk. The exit-path $\infty$-category encodes homotopy within strata as well as the direction from the closed stratum to the open stratum. We use the hypersheaves of [Chapter 21](21_higher_topos_theory.md) and the open–closed gluing of [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) to compute the gluing target on the disk.

## 47.1 Stratified spaces

**Definition 47.1.** A stratified space is a topological space $X$ with a continuous map

$$
\pi:X\to P
$$

to a poset $P$ with its Alexandrov topology, whose opens are upward-closed subsets. Each fiber $X_p=\pi^{-1}(p)$ is a stratum.

**Definition 47.2.** A stratified space is conically stratified if every $x\in X_p$ has a stratified open neighborhood homeomorphic to

$$
V\times C(L),
$$

Here $V$ identifies by the cone-tip slice with an open neighborhood in $X_p$, and $L$ is stratified by $P_{>p}$. The open cone is $C(L)=\{*\}\sqcup(L\times\mathbb R_{>0})$. Opens containing the cone point contain some $\{*\}\cup(L\times(0,\epsilon))$, and away from the cone point we use the product topology. The stratum $V\times\{*\}$ is labeled $p$, and $L$ gives the remaining labels. See [Lurie, *Higher Algebra*, Definitions A.5.3 and A.5.5](https://www.math.ias.edu/~lurie/papers/HA.pdf).

**Example 47.3.** Stratify $\mathbb C^d$ for $d\ge1$ by the origin and its open complement. Polar coordinates around the origin give the open cone on $S^{2d-1}$, and a small ball around any other point lies entirely in the open stratum. This Whitney stratification is conical.

## 47.2 Exit paths

**Definition 47.4.** In a stratified space $X\to P$, an exit path in the broad sense is a path $\gamma:[0,1]\to X$ whose stratum label is nondecreasing in time, so $t\le t'$ implies $\pi(\gamma(t))\le\pi(\gamma(t'))$. The simplicial set below also fixes a particular stratification on each simplex.

**Definition 47.5.** The vertices of the exit-path simplicial set $\operatorname{Exit}(X)$ are points of $X$. The standard stratum label of a point $(t_0,\ldots,t_n)$ of the topological simplex $|\Delta^n|$ is the greatest index $i$ for which $t_i>0$. Choose a nondecreasing chain

$$
p_0\le p_1\le\cdots\le p_n
$$

as the stratum labeling $[n]\to P$. An exit simplex is a stratum-preserving continuous map

$$
|\Delta^n|\longrightarrow X.
$$

Face and degeneracy maps come from the affine map associated to a monotone $[m]\to[n]$, which carries the largest nonzero coordinate index to the corresponding index. With this convention, a cross-stratum $1$-simplex starts in the lower stratum and is in the higher stratum at every positive parameter. A path that stays in the closed stratum for a positive time before exiting satisfies the monotonicity of Definition 47.4 but is not a cross-stratum $1$-simplex under this convention.

**External Theorem 47.6.** If $X$ is conically stratified, the stratum-label projection $\operatorname{Exit}(X)\to N(P)$ is an inner fibration, so $\operatorname{Exit}(X)$ is a quasicategory. Its equivalences are exactly the paths that stay in a single stratum. See [Lurie, *Higher Algebra*, Definition A.6.2 and Theorem A.6.4](https://www.math.ias.edu/~lurie/papers/HA.pdf).

**Proposition 47.7.** If $X$ has one stratum, then $\operatorname{Exit}(X)$ is equivalent to the fundamental $\infty$-groupoid of $X$.

**Proof.** In the one-stratum case the order condition is automatic, so every singular simplex is an exit simplex. The exit simplicial set is therefore the singular complex of $X$. This Kan complex represents the fundamental $\infty$-groupoid of $X$. $\square$

## 47.3 Direction in a two-stratum space

**Proposition 47.8.** Suppose $X$ has closed stratum $Z$ and open stratum $U$, ordered by $Z<U$. If an exit path crosses strata, it goes from $Z$ into $U$.

**Proof.** The stratum label is nondecreasing by definition, so after entering $U$ the path stays in $U$. For example, stratify $[0,\infty)$ into $\{0\}$ and $(0,\infty)$. The path $t\mapsto t$ on $[0,1]$ crosses the two strata. There are no cross-stratum paths between two disconnected single-point strata. $\square$

**Proposition 47.9.** Restricting $\operatorname{Exit}(X)$ to the exit simplices lying in a single stratum $X_p$ gives the singular complex of $X_p$, representing $\Pi_\infty(X_p)$.

**Proof.** If a simplex $\Delta^n\to X$ lands in $X_p$, its stratum label stays at $p$, so the exit condition is automatic. These exit simplices are exactly the ordinary singular simplices of $X_p$. The singular complex represents the fundamental $\infty$-groupoid, giving $\Pi_\infty(X_p)$. $\square$

## 47.4 Constructible sheaves

**Definition 47.10.** Let $X$ be stratified. A sheaf of spaces $F$ is constructible if its restriction to each stratum is locally constant. A $C$-valued hypersheaf is hyperconstructible if its hyperrestriction to each stratum is locally equivalent to a constant hypersheaf. A constant hypersheaf is the hypersheafification of a constant presheaf. Hyperrestriction takes inverse image of the sheaf and then hypercompletes. See [Chapter 21](21_higher_topos_theory.md) on hyperdescent and hypercompletion.

**External Theorem 47.11 (Exit-path classification).** Let $X$ be conically stratified with locally weakly contractible strata. Write $\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)$ for hyperconstructible $C$-valued hypersheaves. Suppose $C$ is a presentable $\infty$-category and hyperrestrictions to the strata are jointly conservative on all $C$-valued hypersheaves. Then

$$
\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq
\operatorname{Fun}(\operatorname{Exit}(X),C).
$$

Joint conservativity holds for compactly generated $C$, for example $\mathcal S$. If the corresponding sheaf categories on $X$ and on each stratum are already hypercomplete, the left side is the ordinary category of constructible sheaves. The equivalence evaluates at a point by taking its stalk, with covariant transport along $\operatorname{Exit}(X)$. See [Porta–Teyssier, *Topological exodromy with coefficients*, Theorem 5.4.1, Remark 5.4.2, and Corollary 6.2.5](https://arxiv.org/abs/2211.05004).

**Proposition 47.12.** In the one-stratum case, the theorem identifies locally constant hypersheaves with representations of the fundamental $\infty$-groupoid.

**Proof.** In the one-stratum case of Theorem 47.11, $\operatorname{Exit}(X)\simeq\Pi_\infty(X)$, and hyperconstructibility is hyper-local constancy. Hence

$$
\operatorname{Loc}^{\mathrm{hyp}}(X;\mathcal S)\simeq\operatorname{Fun}(\Pi_\infty(X),\mathcal S),
$$

Under the hypercompleteness condition in Theorem 47.11, the left side can also be read as ordinary locally constant sheaves. $\square$

## 47.5 Recollement and exit-path classification

**Proposition 47.13.** In the setting of Theorem 47.11, suppose $j:U\hookrightarrow X$ and $i:Z\hookrightarrow X$ come from an open set of stratum labels and its closed complement, respectively. A global hyperconstructible sheaf is classified by $F_U$, $F_Z$, and a morphism $F_Z\to i^*j_*F_U$. Here inverse image means hyperrestriction.

**Proof.** Use the open–closed recollement for hypersheaves. [Porta–Teyssier, Corollary 6.7.2](https://arxiv.org/abs/2211.05004). Recover the global object by the pullback

$$
j_*F_U\times_{i_*i^*j_*F_U}i_*F_Z.
$$

Its restrictions to $U$ and $Z$ are $F_U$ and $F_Z$, respectively. For a global object, take both restrictions and the gluing map induced by the unit, then form this pullback. Joint conservativity of the restrictions recovers the original object. This is natural in morphisms and gives an equivalence with the category of gluing data. $\square$

**Calculation on a punctured disk.** Take $C=\mathcal D(\Lambda)$ and $Z=\{0\}$. The local system on the open stratum is given by a complex $M$ and monodromy $T:M\simeq M$. The stalk $i^*j_*F_U$ comes from derived sections over small punctured disks around the origin. A restriction to a smaller disk is an equivalence, since the inclusion of concentric punctured disks is a homotopy equivalence. Thus any one small punctured disk computes the stalk. This is the conical example of [Porta–Teyssier, Lemma 6.7.3](https://arxiv.org/abs/2211.05004).

The circle has one vertex and one edge. Specifying a homotopy between a section and its transport along the edge gives the homotopy equalizer of $\operatorname{id}_M$ and $T$, namely $\operatorname{fib}(T-\operatorname{id}_M)$. Thus for the object $N$ on the closed stratum, gluing requires a map $N\to\operatorname{fib}(T-\operatorname{id}_M)$. If $T=\operatorname{id}_M$, the target is $M\oplus M[-1]$. For $M=\Lambda[1]$ the cohomology has one copy of $\Lambda$ in each of degrees $-1$ and $0$, recovering the two stalk degrees of Chapter 31 for $d=1$.

## 47.6 The categorical description of perverse sheaves

**Definition 47.14.** With complex algebraic or analytic stratifications and field coefficients as in Chapter 31, a perverse sheaf is a bounded constructible complex with finite-dimensional stalks lying in the heart of the perverse t-structure. Complex dimension determines the perversity, as in [Definition 31.5](31_perverse_sheaves_recollement_and_t_structures.md).

**Proposition 47.15.** Suppose the two strata satisfy the hypotheses of 47.11 and 47.14. With stable coefficients, the fiber of the gluing map $F_Z\to i^*j_*F_U$ is the corestriction $i^!F$ to the closed stratum. Thus for such a two-stratum space, support and cosupport conditions test the degrees of the closed-stratum object and this fiber, respectively.

**Proof.** In the stable category, open–closed localization from [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md) gives $i_*i^!F\to F\to j_*j^*F$. Applying $i^*$ and using $i^*i_*\simeq\operatorname{id}$ gives the fiber sequence $i^!F\to F_Z\to i^*j_*F_U$. Thus the two conditions apply to $F_Z$ and the fiber, respectively, while the open part has its own perverse condition. For the punctured disk the closed stratum has dimension $0$, so $N$ must have no positive-degree cohomology and $\operatorname{fib}(N\to\operatorname{fib}(T-\operatorname{id}_M))$ no negative-degree cohomology. $\square$

## 47.7 Stratified factorization homology

**External Theorem 47.16.** Take a class $\mathcal B$ of basics of conically smooth stratified spaces, and a presentable symmetric monoidal target whose tensor preserves small colimits separately. As in [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md), left Kan extend a $\operatorname{Disk}(\mathcal B)$-algebra along the inclusion of finite disjoint unions of basics into $\mathcal B$-manifolds. The resulting stratified factorization homology satisfies tensor excision along stratified collars. Use the same tangential structure for the basics and their embeddings. See [Ayala–Francis–Tanaka, *Factorization homology of stratified spaces*, Definition 2.14 and Theorem 2.43](https://arxiv.org/abs/1409.0848).

**Proposition 47.17.** With smooth $n$-dimensional basics and the framing of Chapter 42, stratified factorization homology recovers ordinary factorization homology.

**Proof.** In the one-stratum case the only local model is ordinary $\mathbb R^n$. The stratified $\operatorname{Disk}$-category reduces to $\operatorname{Disk}_n$ and stratified open embeddings become ordinary open embeddings. Thus the left Kan extension is the one in Chapter 42. $\square$

## 47.8 Classifying constructible sheaves by exit paths

On a punctured disk, directed transport maps the closed stalk to the homotopy fixed points of open-stratum monodromy. Perversity constrains the degrees of the stalk and of the fiber of this map. The same gluing data therefore classify the sheaf and allow a test of cosupport.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-47)

<div data-mb-exercise="ct-47-1">

**Exercise 47.1.** Define a stratified space.

</div>

<div data-mb-exercise="ct-47-2">

**Exercise 47.2.** Define a conically stratified space.

</div>

<div data-mb-exercise="ct-47-3">

**Exercise 47.3.** Define an exit path.

</div>

<div data-mb-exercise="ct-47-4">

**Exercise 47.4.** Define $\operatorname{Exit}(X)$.

</div>

<div data-mb-exercise="ct-47-5">

**Exercise 47.5.** Prove that in the single-stratum case $\operatorname{Exit}(X)$ is a fundamental $\infty$-groupoid.

</div>

<div data-mb-exercise="ct-47-6">

**Exercise 47.6.** Explain the direction of exit paths in a two-stratum space.

</div>

<div data-mb-exercise="ct-47-7">

**Exercise 47.7.** Define a constructible sheaf.

</div>

<div data-mb-exercise="ct-47-8">

**Exercise 47.8.** State the exit-path classification theorem.

</div>

<div data-mb-exercise="ct-47-9">

**Exercise 47.9.** Explain how the one-stratum case recovers classification of locally constant sheaves.

</div>

<div data-mb-exercise="ct-47-10">

**Exercise 47.10.** Write the gluing data in an open–closed decomposition. For a local system $(M,T)$ on a punctured disk, compute the gluing target and the costalk at the closed point.

</div>

<div data-mb-exercise="ct-47-11">

**Exercise 47.11.** Explain the relation between perverse and constructible sheaves.

</div>

<div data-mb-exercise="ct-47-12">

**Exercise 47.12.** In the two-stratum case of Proposition 47.15, explain how to check support and cosupport from the gluing map at the closed stratum.

</div>

<div data-mb-exercise="ct-47-13">

**Exercise 47.13.** State the definition and excision property of stratified factorization homology.

</div>

<div data-mb-exercise="ct-47-14">

**Exercise 47.14.** Prove that the one-stratum case gives ordinary factorization homology.

</div>

<div data-mb-exercise="ct-47-15">

**Exercise 47.15.** Prove that exit simplices within one stratum are exactly its singular simplices.

</div>
