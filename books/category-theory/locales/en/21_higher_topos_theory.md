# Chapter 21 — Higher Topos Theory

Chapter 14 uses an equalizer to test whether sections glue. For space-valued sections, compatibility of two restrictions on an overlap can be given by a path. On a triple overlap, two composite paths must also be compared. The Čech nerve encodes these conditions together. We first compute it for a surjection from three points to two, then use a hypercover with one vertex and two edges to see the difference between fixing one cover and covering the matching object in each degree. [Chapter 14](14_sites_sheaves_and_topoi.md)

## 21.1 spaces

**Definition 21.1.** Write $\mathcal S$ for the $\infty$-category of spaces, modeled by the homotopy theory of Kan complexes or by anima. The category of sets embeds as the discrete spaces.

**Remark 21.2.** For an arbitrary space, specifying compatibility between two points requires choosing a path. In a discrete space a path, when it exists, is unique and corresponds to equality of the points.

## 21.2 $\infty$-sheaves

**Definition 21.3.** A small $\infty$-site $(\mathcal C,J)$ consists of a small $\infty$-category $\mathcal C$ and a Grothendieck topology $J$ on its homotopy category $h\mathcal C$. A covering sieve corresponds to $R\hookrightarrow y(U)$ in the presheaf category $\mathcal P(\mathcal C)=\operatorname{Fun}(\mathcal C^{op},\mathcal S)$. The space $R(V)$ consists of the connected components of $\operatorname{Map}_{\mathcal C}(V,U)$ whose homotopy classes belong to the sieve. A space-valued presheaf $F$ is an $\infty$-sheaf if for every such covering sieve the restriction map

$$
F(U)\simeq\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),F)
\longrightarrow \operatorname{Map}_{\mathcal P(\mathcal C)}(R,F)
$$

is an equivalence, where $y(U)$ is the presheaf represented by $U$. [Lurie, HTT, §6.2.2](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=597)

On an ordinary site, suppose the covering family $\{U_i\to U\}$ generates the covering sieve $R$ and that the required iterated pullbacks exist. The presheaf map $\coprod_i y(U_i)\to R$ is a surjection of sets at each object. By the groupoid argument for each fiber in the finite-set calculation below, its Čech nerve realizes to $R$ pointwise. Taking the mapping space from this realization to $F$ expresses the covering sieve condition by requiring

$$
F(U)\longrightarrow
\lim_{[n]\in\Delta}
\prod_{i_0,\ldots,i_n}F(U_{i_0}\times_U\cdots\times_U U_{i_n})
$$

to be an equivalence. The indexing category $\Delta$ on the right includes all face and degeneracy maps.

**Definition 21.4.** Write

$$
\operatorname{Sh}_\infty(\mathcal C,J)
$$

for the $\infty$-category of $\infty$-sheaves.

**Proposition 21.5.** On an ordinary site admitting finite intersections of covering families, a set-valued presheaf $F:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$ is an ordinary sheaf if and only if $F$, viewed as a discrete space-valued presheaf, satisfies the Čech $\infty$-sheaf condition.

**Proof.** Regard sets as discrete spaces. For a covering family $\{U_i\to U\}$, the ordinary sheaf condition says that the following diagram is an equalizer.

$$
F(U)\longrightarrow \prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_UU_j).
$$

The discrete embedding preserves limits. In the corresponding set-valued cosimplicial diagram, every higher component is obtained by restricting a section of a covering object to an intersection. Pairwise compatibility makes this restriction independent of the choice of covering object, and degeneracy maps are compatible with these restrictions. The displayed equalizer therefore gives the whole limit, proving the equivalence of the sheaf conditions. $\square$

### The Čech Nerve of a Cover

**Definition 21.D.** Suppose $\mathcal X$ has finite limits. The Čech nerve of a morphism $f:U\to X$ is the augmented simplicial object $\check C(f)_\bullet\to X$ with $n$th level $U^{\times_X(n+1)}$. The face maps omit one coordinate and the degeneracy maps repeat one. If the geometric realization exists and the map induced by the augmentation,

$$
|\check C(f)_\bullet|\longrightarrow X
$$

is an equivalence, then $f$ is an effective epimorphism.

**Proposition 21.E.** In the nerve of an ordinary Grothendieck topos, the effective epimorphisms are exactly the ordinary epimorphisms.

**Proof.** In an ordinary category the colimit of a Čech nerve is the coequalizer of its two projections $U\times_XU\rightrightarrows U$. Every epimorphism in a Grothendieck topos is regular and is the coequalizer of its kernel pair. Conversely, every such coequalizer is an epimorphism. $\square$

**A calculation with finite sets.** Let $p:\{a,b,c\}\to\{0,1\}$ send $a,b$ to $0$ and $c$ to $1$. Level $n$ consists of $(n+1)$-tuples in the same fiber and is thus $\{a,b\}^{n+1}\sqcup\{(c,\ldots,c)\}$. Level $1$ has five elements, the four arrows between the elements $a,b$ and the identity arrow of $c$. Each nonempty fiber gives a groupoid with exactly one arrow between any fixed source and target, so each object is terminal. Regarding these sets as discrete spaces, the realization has two contractible components and recovers $\{0,1\}$. The same contraction applies to any nonempty fiber, so the Čech nerve of a surjection of sets realizes in spaces to the target set. Deleting $c$ gives a realization with only $\{0\}$, whose augmentation to $\{0,1\}$ fails to be an equivalence.

### Covering the Matching Objects Degree by Degree

**Definition 21.A.** Let $\mathcal X$ be an $\infty$-category with finite limits. A hypercover of an object $U\in\mathcal X$ is an augmented simplicial object

$$
U_\bullet\to U
$$

such that $U_0\to U$ is an effective epimorphism as in Definition 21.D and for every $n\ge1$ the natural map

$$
U_n\to M_n(U_\bullet)
$$

is also an effective epimorphism, where

$$
M_n(U_\bullet)=(\operatorname{cosk}_{n-1}U_\bullet)_n
$$

is the $n$th matching object formed from the data in dimensions below $n$ in the slice $\mathcal X_{/U}$. For example, $M_1=U_0\times_U U_0$, and $M_2$ records a triangular boundary consisting of three edges agreeing at their endpoints. In the $\infty$-category of sheaves on a site, a covering family induces an effective epimorphism from the coproduct of the sheafified representables in the family to the sheafified representable of the target.

**Definition 21.B.** An object $F\in\mathcal X$ satisfies hyperdescent if for every hypercover $U_\bullet\to U$ the natural map

$$
\operatorname{Map}_{\mathcal X}(U,F)\longrightarrow
\lim_{[n]\in\Delta}\operatorname{Map}_{\mathcal X}(U_n,F)
$$

is an equivalence. The Čech nerve of an effective epimorphism consists of fiber powers of $U_0$ in the slice, so all higher matching maps are equivalences. A general hypercover may choose a separate effective epimorphism onto each matching object.

In sets, take a hypercover $V_\bullet\to *$ with $V_0=*$ and $V_1=\{e,a\}$, both edges going from the sole vertex to itself, and with degenerate edge $e$. In the remaining degrees take the coskeleton $\operatorname{cosk}_1$ of this one-dimensional data. The matching map at level one is $\{e,a\}\to *$, and the matching maps from level two onward are isomorphisms. For instance $V_2$ has $2^3=8$ elements. The map $V_0\to *$ is the identity, with a Čech nerve consisting of a single element per level, so $V_\bullet$ is a hypercover of a different form.

**External Theorem 21.C.** For a small $\infty$-site $(\mathcal C,J)$, the inclusion $\operatorname{Sh}_\infty(\mathcal C,J)\hookrightarrow\mathcal P(\mathcal C)$ has a left adjoint. This sheafification functor preserves finite limits and gives an accessible localization. The covering sieve condition of Definition 21.3 characterizes the local objects. Hyperdescent corresponds to the subsequent hypercompletion in External Theorem 21.L. [Lurie, HTT, §6.2.2 and Proposition 6.2.2.7](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=597)

## 21.3 $\infty$-topos

**Definition 21.6.** An $\infty$-topos is an $\infty$-category equivalent to a left exact accessible localization of the $\infty$-category $\mathcal P(\mathcal C)$ of space-valued presheaves on some small $\infty$-category $\mathcal C$. External Theorem 21.C provides examples from sites.

**Proposition 21.7.** $\mathcal S$ is an $\infty$-topos.

**Proof.** Take the trivial topology on the small terminal category $*$. Then

$$
\operatorname{Fun}(*^{\operatorname{op}},\mathcal S)\simeq\mathcal S
$$

and the sheaf condition is vacuous. $\square$

## 21.4 The Higher Giraud Theorem

**External Theorem 21.8 (The higher Giraud theorem).** An $\infty$-category $\mathcal X$ is an $\infty$-topos if and only if it satisfies all four conditions below. [Lurie, HTT, Theorem 6.1.0.6](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=544)

1. $\mathcal X$ is presentable.
2. Small colimits are universal. For each $Y\to X$, the pullback functor $\mathcal X_{/X}\to\mathcal X_{/Y}$ preserves small colimits.
3. Coproducts are disjoint. Binary coproduct squares formed by pushing out over the initial object are pullback squares. Together with condition 2, this says that each coproduct inclusion is a monomorphism and that the intersection of two distinct summands is initial.
4. Every internal groupoid object is effective. See Definition 21.F and External Theorem 21.G.

**Definition 21.F.** An internal groupoid object in an $\infty$-category $\mathcal X$ with finite limits is a functor

$$
G_\bullet:\Delta^{op}\to\mathcal X
$$

for which every decomposition $[n]=A\cup B$ into two ordered subsets $A,B\subseteq[n]$ intersecting in a singleton $\{i\}$ induces a restriction equivalence $G_n\to G(A)\times_{G(\{i\})}G(B)$. Here $G(A)$ denotes evaluation on the ordered set $A$. Joining the segments at an endpoint gives the Segal composition condition. Allowing them to meet at other vertices requires the arrows to be invertible. [Lurie, HTT, Proposition 6.1.2.6 and Definition 6.1.2.7](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=559)

**External Theorem 21.G.** In an $\infty$-topos, every internal groupoid object $G_\bullet$ is effective, meaning the comparison $G_\bullet\to\check C(G_0\to |G_\bullet|)$ is an equivalence. Here $\check C$ is the Čech nerve of the augmentation to the geometric realization. This is the fourth axiom of the higher Giraud theorem.

## 21.5 Truncation, Postnikov Towers, and Ordinary Topoi

**Definition 21.9.** In an $\infty$-topos $\mathcal X$, an object $A$ is $0$-truncated if $\operatorname{Map}_{\mathcal X}(T,A)$ is equivalent to a discrete space for every $T\in\mathcal X$. The full $\infty$-category of $0$-truncated objects is equivalent to the nerve of an ordinary category, denoted $\mathcal X_{\le0}$.

**External Theorem 21.10.** If $X$ is an $\infty$-topos, then $X_{\le0}$ is a Grothendieck topos. For $X=\operatorname{Sh}_\infty(\mathcal C,J)$, its $0$-truncated part recovers the topos of set-valued sheaves.

**Definition 21.H.** For an integer $n\ge -2$, an object $A\in\mathcal X$ is $n$-truncated if for every $T\in\mathcal X$ the mapping space

$$
\operatorname{Map}_{\mathcal X}(T,A)
$$

is $n$-truncated. A $(-2)$-truncated space is contractible, and a $(-1)$-truncated space is empty or contractible. In $\mathcal X$, the $(-2)$-truncated objects are the terminal objects. A $(-1)$-truncated object is also called subterminal. For $n\ge0$, an $n$-truncated space has zero homotopy groups in degrees $i>n$ at every base point.

**External Theorem 21.I.** In an $\infty$-topos $\mathcal X$, the inclusion

$$
\mathcal X_{\le n}\hookrightarrow\mathcal X
$$

has a left adjoint

$$
\tau_{\le n}:\mathcal X\to\mathcal X_{\le n},
$$

called the $n$-truncation functor. The natural transition maps between these truncations form the Postnikov tower

$$
\cdots\to\tau_{\le n}X\to\tau_{\le n-1}X\to\cdots\to\tau_{\le0}X.
$$

Presentability ensures that the truncation functor exists as a reflector. [Lurie, HTT, Proposition 5.5.6.18](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=515)

Truncation can change pullbacks. In $\mathcal S$, take the two maps $*\to S^1\leftarrow *$ with the same base point of the circle. Their pullback is $\Omega S^1$, whose $0$-truncation is the discrete space $\mathbb Z$. Applying $0$-truncation to each entry first gives $*\to *\leftarrow *$, whose pullback is $*$.

**Example 21.J.** In $\mathcal S$, $0$-truncated objects are sets, $1$-truncated objects are homotopy types of groupoids, and $n$-truncated objects are homotopy types whose homotopy groups vanish above $n$. The functor $\tau_{\le n}$ is ordinary Postnikov truncation.

**Definition 21.K.** In an $\infty$-topos $\mathcal X$, a morphism $U\to V$ is $\infty$-connective if, as an object of the slice $\mathcal X_{/V}$, its truncation at every finite level is terminal $\operatorname{id}_V$. An object $F$ is hypercomplete if every such morphism induces an equivalence

$$
\operatorname{Map}_{\mathcal X}(V,F)\longrightarrow
\operatorname{Map}_{\mathcal X}(U,F).
$$

The hypercomplete objects form a full $\infty$-category $\widehat{\mathcal X}$. If every object of $\mathcal X$ is hypercomplete, call $\mathcal X$ hypercomplete.

**External Theorem 21.L.** The inclusion $\widehat{\mathcal X}\hookrightarrow\mathcal X$ has a left adjoint called hypercompletion. It is a left exact accessible localization inverting all $\infty$-connective morphisms. Its local objects are exactly the objects of Definition 21.B. In the $\infty$-category of sheaves on a site these are called hypersheaves. [Lurie, HTT, §6.5.2 and Corollary 6.5.3.13](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=698)

Every finitely truncated object is hypercomplete. For an $n$-truncated $F$, the projection $V\times F\to V$ in the slice is also $n$-truncated. Thus the mapping space from $U\to V$ to the projection can be computed by first truncating $U\to V$, giving the equivalence of Definition 21.K. Hypercomplete objects are closed under limits, because both mapping-space functors preserve limits in the target. Hence if $X\to\lim_{n\ge0}\tau_{\le n}X$ is an equivalence, then $X$ is hypercomplete. The comparison can fail to be an equivalence even in a hypercomplete $\infty$-topos, where some Postnikov towers may fail to converge. [Mondal–Reinecke, On Postnikov completeness for replete topoi, Example 3.17](https://arxiv.org/abs/2210.14146)

## 21.6 Geometric Morphisms and Points

**Definition 21.M.** A geometric morphism between $\infty$-topoi

$$
f:\mathcal X\to\mathcal Y
$$

is given by an adjunction

$$
f^*:\mathcal Y\rightleftarrows\mathcal X:f_*
$$

in which $f^*$ is the left adjoint and preserves finite limits. A point of $\mathcal Y$ is a geometric morphism with source $\mathcal S$,

$$
\mathcal S\to\mathcal Y,
$$

whose inverse image functor goes from $\mathcal Y$ to $\mathcal S$.

**Example 21.N.** If $X$ is a topological space, its space-valued sheaves form an $\infty$-topos

$$
\operatorname{Sh}_\infty(X).
$$

A point $x\in X$ gives a geometric morphism

$$
\mathcal S\to\operatorname{Sh}_\infty(X),
$$

whose inverse image is the stalk functor

$$
F\mapsto F_x.
$$

Taking the stalk preserves finite limits. It is computed by a filtered colimit over the neighborhood system, and filtered colimits in spaces commute with finite limits in this case.

**External Theorem 21.O.** A continuous map $f:X\to Y$ induces a geometric morphism

$$
\operatorname{Sh}_\infty(X)\to\operatorname{Sh}_\infty(Y),
$$

whose inverse image is the sheafified pullback and whose direct image evaluates a sheaf on inverse images of open sets. This is the space-valued version of the ordinary geometric morphism for sheaves.

## 21.7 Limits and Truncation in Categories of Sheaves

**Proposition 21.P.** If $F_\alpha$ is a small diagram in $\operatorname{Sh}_\infty(\mathcal C,J)$, its limit is computed pointwise in the presheaf category.

**Proof.** Put

$$
G(U)=\lim_\alpha F_\alpha(U).
$$

For a covering sieve $R\hookrightarrow y(U)$, use the fact that mapping-space functors preserve limits in the target to obtain

$$
\begin{aligned}
\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),G)
&\simeq \lim_\alpha\operatorname{Map}_{\mathcal P(\mathcal C)}(y(U),F_\alpha)\\
&\simeq \lim_\alpha\operatorname{Map}_{\mathcal P(\mathcal C)}(R,F_\alpha)\\
&\simeq \operatorname{Map}_{\mathcal P(\mathcal C)}(R,G).
\end{aligned}
$$

The middle equivalence uses the sheaf condition for each $F_\alpha$. In the Čech formula this step interchanges the limits over the diagram and over the Čech indexing category. Thus $G$ is a sheaf. Since the inclusion

$$
\operatorname{Sh}_\infty(\mathcal C,J)\hookrightarrow\operatorname{Fun}(\mathcal C^{op},\mathcal S)
$$

is fully faithful, the presheaf limit has the same universal property in the category of sheaves. $\square$

**Corollary 21.Q.** The terminal object and finite products in $\operatorname{Sh}_\infty(\mathcal C,J)$ are computed pointwise.

**Proof.** Terminal objects and finite products are limits, so Proposition 21.P applies. $\square$

**Proposition 21.R.** Suppose the underlying site is ordinary. If $F$ is an $\infty$-sheaf and each $F(U)$ is $0$-truncated, then $F$ can be regarded as a set-valued sheaf.

**Proof.** Applying $\pi_0$ pointwise gives a set-valued presheaf $F_0$, and $F$ is the discrete space-valued version of $F_0$. The discrete embedding $\mathbf{Set}\hookrightarrow\mathcal S$ is a fully faithful right adjoint. The embedding it induces pointwise is also fully faithful. The covering sieve $R$ and the representable $y(U)$ are both set-valued presheaves, so the restriction equivalence of Definition 21.3 gives a restriction bijection $F_0(U)\to\operatorname{Nat}(R,F_0)$ of set-valued presheaves. This is the covering sieve condition for an ordinary sheaf. $\square$

Descent here reconstructs spaces of sections. Chapter 35 uses the same Čech indexing category for category-valued coefficient systems. In Chapter 50, the recovered sections form a groupoid of objects and isomorphisms, making it possible to see how gluing retains the automorphisms of a global object. [Chapter 35](35_barr_beck_lurie_monadicity_and_descent.md) [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md)

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-21)

<div data-mb-exercise="ct-21-1">

**Exercise 21.1.** Explain the difference between the sheaf conditions for set-valued and space-valued sheaves.

</div>

<div data-mb-exercise="ct-21-2">

**Exercise 21.2.** For the trivial site $*$, compute $\operatorname{Sh}_\infty(*,\mathrm{triv})$.

</div>

<div data-mb-exercise="ct-21-3">

**Exercise 21.3.** For the map $p:\{a,b,c\}\to\{0,1\}$ sending $a,b$ to $0$ and $c$ to $1$, count the elements in each of the first three levels of the Čech nerve. Which subset does its realization recover after deleting $c$?

</div>

<div data-mb-exercise="ct-21-4">

**Exercise 21.4.** Look up the definition of a left exact localization and explain why sheafification should preserve finite limits.

</div>

<div data-mb-exercise="ct-21-5">

**Exercise 21.5.** Compare the kinds of axioms used in the ordinary and higher Giraud theorems.

</div>

<div data-mb-exercise="ct-21-6">

**Exercise 21.6.** Prove that the $0$-truncated part of a discrete space-valued $\infty$-sheaf satisfies the ordinary sheaf condition.

</div>

<div data-mb-exercise="ct-21-7">

**Exercise 21.7.** Explain why the $0$-truncated objects in $\mathcal S$ are equivalent to sets.

</div>

<div data-mb-exercise="ct-21-8">

**Exercise 21.8.** Explain why the Čech nerve is a special case of a hypercover.

</div>

<div data-mb-exercise="ct-21-9">

**Exercise 21.9.** Compare Čech descent and hyperdescent. What additional data does hyperdescent test?

</div>

<div data-mb-exercise="ct-21-10">

**Exercise 21.10.** Write the Čech nerve of an effective epimorphism $f:U\to X$ and identify where effectiveness is used to recover the target $X$.

</div>

<div data-mb-exercise="ct-21-11">

**Exercise 21.11.** In the category of sets, relate effective epimorphisms to surjections.

</div>

<div data-mb-exercise="ct-21-12">

**Exercise 21.12.** Explain why a groupoid object is an internal homotopy equivalence relation.

</div>

<div data-mb-exercise="ct-21-13">

**Exercise 21.13.** Give examples of $0$-truncated and $1$-truncated objects in $\mathcal S$.

</div>

<div data-mb-exercise="ct-21-14">

**Exercise 21.14.** Explain the role of the Postnikov tower in an $\infty$-topos.

</div>

<div data-mb-exercise="ct-21-15">

**Exercise 21.15.** Explain how hyperdescent and hypercompletion are related.

</div>

<div data-mb-exercise="ct-21-16">

**Exercise 21.16.** State the direction of the adjunction between $f^*$ and $f_*$ for a geometric morphism of $\infty$-topoi.

</div>

<div data-mb-exercise="ct-21-17">

**Exercise 21.17.** For a point $x\in X$ of a topological space, explain why the stalk can be regarded as the inverse image of a geometric morphism.

</div>

<div data-mb-exercise="ct-21-18">

**Exercise 21.18.** Compare geometric morphisms of ordinary topoi and of $\infty$-topoi. Is the finite-limit preservation condition the same?

</div>

<div data-mb-exercise="ct-21-19">

**Exercise 21.19.** Prove that the product of two $\infty$-sheaves is computed pointwise.

</div>

<div data-mb-exercise="ct-21-20">

**Exercise 21.20.** Explain why Proposition 21.P uses the interchange of limits in the Fubini rule.

</div>

<div data-mb-exercise="ct-21-21">

**Exercise 21.21.** On an ordinary site where the required finite intersections exist, suppose $F$ is a pointwise discrete $\infty$-sheaf. Write the equalizer diagram for its associated set-valued sheaf.

</div>
