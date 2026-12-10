# Chapter 6: Continuity and exactness in liquidification

Passing from Banach or Fréchet spaces to condensed objects raises two questions. Membership in the liquid subcategory is detected by Hom from measure objects. Preservation of a topological exact sequence requires continuous local lifts of parameter families. The lifting must be checked even when every term is liquid. If a continuous section is available, exactness can be checked directly on each test space.

Keep the $\kappa$-test level fixed in Volume I and fix $0<p\le1$. We first evaluate Banach and Fréchet objects on compact parameter spaces, then work through the levels of $C^\infty([0,1])=\varprojlim_m C^m([0,1])$. Finally, integration gives a continuous section of the derivative $d/dx$. The dense inclusion $\ell^1\hookrightarrow c_0$ then shows how the Hausdorff topological quotient and the condensed cokernel can differ.

## 6.1 Banach spaces

For a Banach space $V$, the candidate liquid object is its condensation.

$$
\underline V(S)=\operatorname{Cont}(S,V),
\qquad S\in\mathbf{CHaus}_\kappa.
$$

Condensation gives the object. Being liquid is an additional property of that object. For every $S\in\mathbf{ProFin}_\kappa$, the Dirac map must induce an isomorphism

$$
\operatorname{Hom}_{\underline{\mathbb R}}(\mathcal M_{<p}[S],\underline V)
\xrightarrow{\sim}
\operatorname{Hom}_{\underline{\mathbb R}}(\underline{\mathbb R}[\underline S],\underline V)
\cong \underline V(S).
$$

Here $\mathcal M_{<p}=\bigcup_{0<q<p}\mathcal M_q$. Replacing it with $\mathcal M_p$ alone or with ordinary Radon measures changes the statement.

**External Input Theorem 6.1.1 (Membership of classical complete spaces).** The condensation $\underline V$ of every real Banach space is $p$-liquid for all $0<p\le1$. More generally, condensations of $p$-Banach spaces and complete locally $p$-convex spaces are $p$-liquid.

**Source and scope.** This is Input D.6 in Volume II, namely CS26, Theorem 2.14, Lemma 2.16, and the ensuing inverse limit corollary. It determines whether a single condensed object $\underline V$ is $p$-liquid. For a continuous linear surjection of Banach spaces, Section 6.4 proves surjectivity after condensation separately, using the open mapping theorem and lifting of parameter families.

**Example 6.1.2.** For a finite discrete set $S$,

$$
\underline V(S)\cong V^S.
$$

For an infinite profinite set $S$, $\underline V(S)$ consists of continuous maps among all set maps $S\to V$.

**Proof.** Every map from a finite discrete space is continuous, giving $V^S$. For a general profinite $S$, condensation takes continuous maps by definition. Continuity is with respect to the compact totally disconnected topology of $S$ and the norm topology of $V$. For example, the map must send sufficiently small clopen pieces into small neighborhoods in $V$. An arbitrary set map need not do so.

## 6.2 Fréchet spaces

The space of holomorphic functions $\mathcal O(U)$ is often a Fréchet space. In Volume III, the terms of the Dolbeault complex belong in the liquid category to retain their topology and continuity.

Suppose

$$
V=\varprojlim_nV_n
$$

is a countable inverse limit presentation by Banach spaces, equipped with the inverse limit topology. For compact Hausdorff $S$, the natural map

$$
\operatorname{Cont}(S,V)\to
\varprojlim_n\operatorname{Cont}(S,V_n)
$$

is an isomorphism.

**Proof.** A map $f:S\to V$ gives compatible coordinate maps $f_n:S\to V_n$, each continuous. Conversely, a compatible continuous family $(f_n)$ gives a unique map $f:S\to V$ by the inverse limit property on sets. By the definition of the inverse limit topology, $f$ is continuous if and only if every $f_n$ is continuous.

This is the basic compatibility of Fréchet spaces with condensed test objects. Families parametrized by compact Hausdorff spaces can be checked at each Banach level.

**Corollary 6.2.1.** The condensation of every real Fréchet space $V$ is $p$-liquid for all $0<p\le1$.

**Proof.** Choose increasing countably many seminorms $r_n$ generating the topology and complete each $V/\ker r_n$ to a Banach space $V_n$. Approximate a compatible family at each level by vectors from $V$. The resulting sequence is Cauchy in each seminorm. Completeness gives $V\cong\varprojlim_n V_n$. See [Corollary 5.6 of Volume II](../volume-2/05_liquid_vector_spaces.md#53-liquid-objects-from-banach-and-fréchet-spaces) for the approximation. The testwise isomorphism above gives

$$
\underline V\cong\varprojlim_n\underline{V_n}.
$$

Input Theorem 6.1.1 makes each $\underline{V_n}$ $p$-liquid. By CS26, Theorem 3.11, liquid objects are closed under inverse limits. Thus $\underline V$ is $p$-liquid.

### Worked example: Derivative data at each level for $C^\infty([0,1])$

For $m\ge0$, put

$$
V_m=C^m([0,1]),
\qquad
\|f\|_m=\max_{0\le j\le m}\|f^{(j)}\|_\infty.
$$

Each $V_m$ is a Banach space. Forgetting the highest derivative gives a continuous injection $V_{m+1}\to V_m$, and

$$
C^\infty([0,1])\cong\varprojlim_mV_m
$$

as topological vector spaces. For a compact Hausdorff space $S$ and a map $F:S\to C^\infty([0,1])$, take $F_m:S\to C^m([0,1])$ for every $m$. Check that $F_m$ is continuous and that forgetting the highest derivative of $F_{m+1}$ gives $F_m$. After these checks, the inverse limit topology gives a unique continuous $F$, so

$$
\underline{C^\infty([0,1])}(S)
\cong
\varprojlim_m\underline{C^m([0,1])}(S).
$$

The input is a compatible system of continuous families of finitely differentiable functions. The output is a continuous family of smooth functions. If compatibility fails at any level, there is no element of the inverse limit even as a set. A finer topology on the same underlying set $C^\infty$ would also make coordinatewise continuity insufficient. Thus the inverse limit topology is part of the data of the calculation.

## 6.3 Distribution spaces

A continuous differential gives a map on condensed objects. Start with the smooth Dolbeault complex on a complex manifold $X$.

$$
0\to\mathcal A_X^{r,0}\xrightarrow{\bar\partial}
\mathcal A_X^{r,1}\xrightarrow{\bar\partial}\cdots .
$$

Global sections have the smooth topology and $\bar\partial$ is continuous and linear. The following construction uses only topological vector spaces and continuous differentials. It also applies to distributions with the weak topology.

**Proposition 6.3.1 (Condensation preserves the complex structure).** Suppose $V^\bullet$ is a complex of topological vector spaces and each differential $d^n:V^n\to V^{n+1}$ is continuous. Then

$$
\underline{V^\bullet}(S)=\operatorname{Cont}(S,V^\bullet)
$$

defines a complex of condensed vector spaces degree by degree.

**Proof.** For each compact Hausdorff $S$, composition of continuous maps is continuous, so $d^n$ induces

$$
\operatorname{Cont}(S,V^n)\to
\operatorname{Cont}(S,V^{n+1}).
$$

Since $d^{n+1}\circ d^n=0$ in $V^\bullet$, pointwise composition is zero. Contravariant functoriality in $S$ is by precomposition of continuous maps. Each term is the sheaf constructed in [Volume I, Proposition 3.7](../volume-1/03_condensed_sets.md#33-condensed-sets-arising-from-topological-spaces), with vector space operations defined pointwise.

**Example 6.3.2 (Differentiating distributions in the weak topology).** For an open set $U\subseteq\mathbb R^d$, give the space of distributions $\mathcal D'(U)$ the weak topology generated by evaluations $u\mapsto u(\phi)$ for $\phi\in C_c^\infty(U)$. Partial differentiation preserves compact support and raises the order of the relevant smooth seminorm by one on each fixed support. Define $(\partial_j u)(\phi)=-u(\partial_j\phi)$. The right side is continuous in $u$, so $\partial_j$ is continuous for the weak topology. Termwise condensation can therefore be applied to complexes of distribution-valued forms.

The proposition constructs a complex. Commuting termwise condensation with cohomology further requires control of the topology of the image and continuous local lifting for a quotient map. We calculate this next.

## 6.4 Exactness and cohomology

Termwise liquid membership does not by itself make condensation preserve cokernels. Suppose

$$
0\longrightarrow V'\longrightarrow V\xrightarrow{q}V''\longrightarrow0
$$

is a sequence of continuous linear maps exact on the underlying vector spaces. Assume the left map identifies $V'$ homeomorphically with $\ker q$ in the subspace topology. Then condensation preserves the kernel. It preserves the cokernel at the right exactly under the following condition. For each $S\in\mathbf{ProFin}_\kappa$ and continuous $f:S\to V''$, there is a finite jointly surjective cover $S_i\to S$ such that each restriction $f|_{S_i}$ lifts continuously to $V$. This is the local lifting criterion for epimorphisms on the profinite site. See [Volume I, Chapter 5](../volume-1/05_comparison_of_test_sites.md) for the comparison of the test sites.

**Sufficient Condition 6.4.1.** If $q$ has a continuous section, the local lifting condition holds and the condensed short sequence is exact. Linearity of the section is unnecessary.

**Proof.** For every $f:S\to V''$, a section $s$ gives the global continuous lift $s\circ f$.

If $V,V''$ are Fréchet spaces, a continuous linear surjection $q$ is open by the open mapping theorem. [Volume II, Chapter 5](../volume-2/05_liquid_vector_spaces.md) proves that every profinite parameter map $f:S\to V''$ lifts continuously along such a $q$. Refine finite clopen partitions successively and take a uniform limit in the complete source space. Membership in the liquid subcategory and this lifting argument use different inputs.

**Worked Example 6.4.2 (Differentiation and integration).** Consider the complex of Fréchet spaces

$$
0\longrightarrow C^\infty([0,1])
\xrightarrow{D}
C^\infty([0,1])
\longrightarrow0,
\qquad Df=f'.
$$

A continuous lift of an input $g$ is given by

$$
(Ig)(x)=\int_0^xg(t)\,dt
$$

The seminorm estimate at each order is

$$
\|Ig\|_m\le \|g\|_{\max(m-1,0)}
$$

using that the interval has length $1$. Thus $I$ is continuous and $D\circ I=\mathrm{id}$. For any compact parameter space $S$ and continuous family $G:S\to C^\infty([0,1])$, integrate pointwise to get the continuous family $I\circ G$. Therefore $\underline D$ is an epimorphism and

$$
H^0(\underline{C^\infty}\xrightarrow{\underline D}\underline{C^\infty})
\cong\underline{\mathbb R},
\qquad
H^1=0.
$$

The first formula follows because $Df=0$ exactly when $f$ is constant. The second follows from the integration section. The inputs, lifts, and cohomology outputs are all explicit, so no additional theorem on liquid exactness is needed.

**Counterexample 6.4.3 (A dense image need not give a condensed epimorphism).** Take the continuous dense inclusion

$$
\ell^1\hookrightarrow c_0.
$$

Its image is proper in $c_0$. For instance, $y=(1/n)_{n\ge1}$ belongs to $c_0$ but not to $\ell^1$. Regard $y$ as a constant section at the point. On any nonempty cover $T\to *$, a lift $T\to\ell^1$ would have composite to $c_0$ equal to $y$ at every point. This would put $y$ in the image of $\ell^1$, a contradiction. Thus

$$
\underline{\ell^1}\longrightarrow\underline{c_0}
$$

is not an epimorphism and its condensed cokernel is nonzero. Taking the closure for the Hausdorff topological cokernel gives $c_0/\overline{\ell^1}=0$. Density has not provided the local lifting condition, and the two cokernels are taken in different categories.

For a Fréchet complex $V^\bullet$, compare

$$
H^q(\underline{V^\bullet})
\quad\text{with}\quad
\underline{\ker d^q/\operatorname{im}d^{q-1}},
$$

Suppose $\operatorname{im}d^{q-1}$ is closed in $V^q$. Give $Z^q=\ker d^q$ and $B^q=\operatorname{im}d^{q-1}$ their subspace topologies, and $H^q_{\mathrm{top}}=Z^q/B^q$ the quotient topology. The spaces $Z^q,B^q$ are closed subspaces and hence Fréchet, and $H^q_{\mathrm{top}}$ is Fréchet too. The continuous surjections $V^{q-1}\twoheadrightarrow B^q$ and $Z^q\twoheadrightarrow H^q_{\mathrm{top}}$ satisfy the lifting condition above. The condensed image is therefore $\underline{B^q}$ and the condensed kernel is $\underline{Z^q}$, giving $H^q(\underline{V^\bullet})\cong\underline{H^q_{\mathrm{top}}}$.

## 6.5 The liquid criterion and completion

The Hom criterion for $\mathcal M_{<p}[S]$ governs how an object receives families parametrized by measures. Banach completion supplies limits of Cauchy sequences. Liquidification is a reflective localization defined by an analytic ring, while $V\mapsto\underline V$ forms the condensation of a classical space. The three constructions have different types.

## 6.6 Closed ranges in the Dolbeault complex

In the Fréchet complex of global Dolbeault sections, when Hodge theory gives closed range, Section 6.4 identifies the condensed cohomology in the relevant degree. Hodge and Green operators can also give continuous splittings used to construct harmonic representatives. For general distribution spaces or other topological vector spaces, check local lifting for the relevant quotient maps. Liquid membership of Banach and Fréchet spaces still comes from the measure theorem in 6.1.1 and the inverse limit argument of Section 6.2.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-6)

<div data-mb-exercise="v4-6-1">

**Exercise 6.1.** Explain how Banach completion differs from liquid localization.

</div>

<div data-mb-exercise="v4-6-2">

**Exercise 6.2.** Write down the $p$-liquid criterion and identify its test objects.

</div>

<div data-mb-exercise="v4-6-3">

**Exercise 6.3.** For the complex of smooth global Dolbeault sections on a compact complex manifold, use derivative seminorms in local coordinates to explain why $\bar\partial$ induces a condensed map. Identify the range that must be checked to compare cohomology using the Fréchet criterion in Section 6.4.

</div>

<div data-mb-exercise="v4-6-4">

**Exercise 6.4.** Let $V=\varprojlim_nV_n$ be a Fréchet space presentation. Prove that a continuous map $S\to V$ from compact Hausdorff $S$ is equivalent to a compatible family of continuous maps $S\to V_n$.

</div>

<div data-mb-exercise="v4-6-5">

**Exercise 6.5.** Suppose a continuous linear surjection $q:V\to W$ has a continuous section. Prove that $\underline q$ is an epimorphism and explain why the proof does not require the section to be linear.

</div>

<div data-mb-exercise="v4-6-6">

**Exercise 6.6.** Complete the seminorm-by-seminorm continuity estimate for $I:C^\infty([0,1])\to C^\infty([0,1])$.

</div>

<div data-mb-exercise="v4-6-7">

**Exercise 6.7.** Use $y=(1/n)$ to prove that $\underline{\ell^1}\to\underline{c_0}$ is not an epimorphism. Compare the algebraic cokernel, Hausdorff topological cokernel, and condensed cokernel.

</div>
