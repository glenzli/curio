# Chapter 5. An Introduction to Liquid Vector Spaces

Each refinement of the uniform probability measure on Cantor space halves the mass of each block. The total mass remains $1$, but summing the $q$th powers of the masses for $0<q<1$ amplifies the effect of refinement. The calculation shows how controlled measures over the reals change the continuous families that qualify as measure inputs. We then use the extension criterion to identify the condensations of Banach and Fréchet spaces and study their short exact sequences by lifting profinite parameter families.

## 5.1 Measure Objects of Type $<p$

Fix $0<p\le1$. For a finite set $F$ and $x=(x_s)_{s\in F}\in\mathbb R^{\oplus F}$, write

$$
\|x\|_q=\sum_{s\in F}|x_s|^q,
\qquad 0<q\le1.
$$

We do not take the $q$th root. The triangle inequality thus follows from $|a+b|^q\le |a|^q+|b|^q$. For $S=\varprojlim_iS_i\in\mathbf{ProFin}_\kappa$ we use the formulas

$$
\mathcal M_q(S)_{\le C}
=\varprojlim_i
\{x\in\mathbb R^{\oplus S_i}\mid \|x\|_q\le C\},
$$

The transition maps sum over the fibers of the maps between finite quotients. By the triangle inequality, summation does not increase $\|x\|_q$, so balls of a given radius form an inverse system. Each finite-stage ball is a closed bounded subset of a finite-dimensional real vector space. With their usual topologies, the inverse limit is compact Hausdorff. Condense the balls and take their filtered union in condensed sets.

$$
\mathcal M_q[S]=\bigcup_{C>0}\underline{\mathcal M_q(S)_{\le C}},
\qquad
\mathcal M_{<p}[S]=\bigcup_{0<q<p}\mathcal M_q[S].
$$

If $0<q<r\le1$ and $\|x\|_q\le C$, then each coordinate satisfies $|x_s|\le C^{1/q}$, so $\|x\|_r\le C^{r/q}$. The bound is independent of the finite stage and gives
$\mathcal M_q[S]\subseteq\mathcal M_r[S]$.
The standard basis vectors at the finite stages give a natural Dirac map $\underline S\to\mathcal M_{<p}[S]$. The full construction of these inverse limits, the filtered union, and its condensed $\mathbb R$-module structure is part of the next input theorem. The formulas fix our convention for $<p$.

**Example 5.1 (Uniform probability measure on Cantor space).** Let $S=\{0,1\}^{\mathbb N}$, and let $S_n=\{0,1\}^n$ be the finite quotient by the prefix of length $n$. Give each point of $S_n$ weight $2^{-n}$. The weights of the two extensions of length $n+1$ sum to the weight of their parent. The finite-stage vectors therefore give a compatible family $\mu$.

These quotients suffice to check a uniform bound. A continuous map to a finite discrete set depends on finitely many coordinates, since its fibers are clopen and can be covered by finitely many cylinder sets. On this system of quotients we obtain

$$
\|\mu_n\|_q=\sum_{s\in S_n}|2^{-n}|^q=2^{n(1-q)}.
$$

At $q=1$ the uniform radius $C=1$ suffices. At any $0<q<1$ the right-hand side is unbounded as $n$ increases. Thus $\mu\in\mathcal M_1[S](*)$, and for every $0<p\le1$ we have
$\mu\notin\mathcal M_{<p}[S](*)$.
The vector at each finite quotient has finite mass. Belonging to $\mathcal M_q[S](*)$ requires a single bound valid at all finite stages. ∎

The convergent sequence space of Chapter 1 supplies an infinitely supported measure that satisfies the bound. Give the singleton $\{n\}$ mass $2^{-n}$ and take total mass $1$. The partition retaining the first $N$ points and one tail block has tail mass $2^{-N}$. These partitions test every finite quotient because any continuous discrete-valued function is constant near $\infty$. The corresponding $q$-mass is

$$
\sum_{n=1}^N2^{-nq}+2^{-Nq}\le \frac{1}{2^q-1}+1 .
$$

For each $0<p\le1$, take $q=p/2$ to obtain a section of $\mathcal M_{<p}[S]$ over the point. Each atom has positive mass, and the decay of the weights gives the uniform bound.

S26, Example 7.10, uses Ribe's extension to show that the analytic axiom fails for $\mathcal M_1$. For measures at fixed $0<p<1$, CS26, Lecture 3, gives a different obstruction: a nonzero condensed linear map on the associated sequence space vanishes on every basis vector. Example 5.1 only computes the measure object. The analytic ring assertion for $\mathcal M_{<p}$ is an external input in the next section. [S26, Example 7.10](https://arxiv.org/abs/2605.03658v1) · [CS26, Lecture 3](https://arxiv.org/abs/2605.11731v1)

## 5.2 The Definition and Structure of $p$-Liquid Objects

**Definition 5.2 (CS26, Definition 2.13).** A condensed abelian group $V$ is $p$-liquid if for every $S\in\mathbf{ProFin}_\kappa$ and every morphism of condensed sets $f:\underline S\to U(V)$ there is a unique morphism of condensed abelian groups

$$
\widetilde f:\mathcal M_{<p}[S]\longrightarrow V
$$

extending $f$. Write $\mathbf{Liquid}_p$ for the full subcategory.

**External Input Theorem 5.3 (Main theorem for liquid objects).** For $0<p\le1$ the following hold.

1. The pair $(\underline{\mathbb R},\mathcal M_{<p})$ is an analytic ring.
2. For a condensed $\mathbb R$-module $V$, Definition 5.2 is equivalent to the analytic-module Hom criterion
   $$
   \operatorname{Hom}_{\mathbb R}(\mathcal M_{<p}[S],V)
   \xrightarrow{\sim}V(S);
   $$
3. Every $p$-liquid condensed abelian group has a unique and functorial condensed $\mathbb R$-module structure.
4. The abelian subcategory $\mathbf{Liquid}_p$ is closed under all limits, colimits, extensions, and internal Hom. The $\mathcal M_{<p}[S]$ for extremally disconnected $S$ form a family of free compact projective generators.
5. The functor $D(\mathbf{Liquid}_p)\to D(\mathbf{CondAb})$ is fully faithful, with essential image detected by cohomology objects. Liquidification exists as a left adjoint, and the liquid tensor product exists.

**Source and scope.** The analytic ring assertion is S26, Theorem 7.11. The condensed abelian group version is CS26, Theorem 3.11. SA26, Theorem 6.5, gives the condensed real vector space version, whose proof reduces to Theorem 9.1 through Lectures VII–IX. See the [sources for Volume II](SOURCES.md) for versions and locations.

Derived $p$-liquid complexes are therefore precisely the objects satisfying

$$
R\underline{\operatorname{Hom}}_{\mathbb R}
(\mathcal M_{<p}[S],C)
\xrightarrow{\sim}
R\underline{\operatorname{Hom}}_{\mathbb R}
(\mathbb R[\underline S],C)
$$

for $C\in D(\mathbf{Cond}(\mathbb R))$.

## 5.3 Liquid Objects from Banach and Fréchet Spaces

**Definition 5.4.** A $p$-Banach space is a real vector space $E$ with a $p$-norm $\|\cdot\|:E\to\mathbb R_{\ge0}$. The function satisfies positive definiteness, the triangle inequality, and

$$
\|\lambda x\|=|\lambda|^p\|x\|.
$$

We require $E$ to be complete for the metric $d(x,y)=\|x-y\|$ and use the topology it induces. Raising an ordinary Banach norm to the $p$th power gives a $p$-Banach structure for any $0<p\le1$ with the original topology.

**External Input Theorem 5.5 (Liquid criterion for classical spaces).** For each $p$-Banach space $E$, the associated condensed module

$$
\underline E(S)=\operatorname{Cont}(S,E)
$$

is $p$-liquid. Inverse limits of $p$-liquid objects remain $p$-liquid. Thus the condensed module associated to any complete locally $p$-convex real topological vector space is $p$-liquid.

**Source and scope.** CS26, Theorem 2.14, gives the $q$-convex criterion for quasiseparated objects. Lemma 2.16 controls the compact subsets of $p$-Banach spaces, and the following corollary gives the inverse-limit statement. This theorem tests objects for liquidity. Exactness of a condensed sequence requires a separate argument.

**Corollary 5.6 (Fréchet spaces).** The condensed module associated to any real Fréchet space $E$ is $p$-liquid for all $0<p\le1$.

**Proof.** Let $(r_n)$ be an increasing countable family of seminorms defining the Fréchet topology. Let $E_n$ be the Banach completion of $E/\ker r_n$ for $r_n$. Since $r_n\le r_{n+1}$, the maps $E_{n+1}\to E_n$ are contractions. For a compatible family $(x_n)$, choose $v_n\in E$ whose image in $E_n$ has distance less than $2^{-n}$ from $x_n$. Fix $m$. For $n\ge m$, the image of $v_n$ approximates $x_m$ in $E_m$ to the same tolerance. Thus $(v_n)$ is Cauchy for each $r_m$. Completeness gives a limit realizing all the $x_m$ at once, and Hausdorffness makes it unique. The same seminorms define the topology of the inverse limit, so there is a topological vector space isomorphism

$$
E\cong\varprojlim_n E_n.
$$

For fixed $p$, every ordinary Banach space $E_n$ is $p$-Banach. By Input Theorem 5.5, $\underline E_n$ is $p$-liquid. Condensation preserves this inverse limit on each test object by definition, so $\underline E\cong\varprojlim_n\underline E_n$ is also $p$-liquid. ∎

## 5.4 Realization Notation

**Definition 5.7.** Let $\mathbf{TVS}^{\mathrm{liq}}_p$ be the category of Hausdorff real topological vector spaces satisfying the following conditions and continuous linear maps. Each object $E$ is $\kappa$-compactly generated, and $\underline E$ is $p$-liquid. Define

$$
\mathcal L_p:\mathbf{TVS}^{\mathrm{liq}}_p\longrightarrow\mathbf{Liquid}_p,
\qquad
\mathcal L_p(E):=\underline E.
$$

[Theorem 3.16 in Volume I](../volume-1/03_condensed_sets.md) gives full faithfulness of condensation on $\kappa$-compactly generated objects. Closedness in Banach and Fréchet spaces can be tested by convergent sequences. Since $\mathbb N\cup\{\infty\}$ is a $\kappa$-small compact test space, these metrizable spaces are $\kappa$-compactly generated. Together with Corollary 5.6, this puts them in the domain of $\mathcal L_p$.

## 5.5 Local Lifting and Exactness

By the comparison of sites in Volume I, Chapter 5, we compute condensed objects on the site $\mathbf{ProFin}_\kappa$ with finite jointly surjective covers. Volume I, Appendix A.3, ensures that each $\kappa$-small compact Hausdorff object admits a surjection from an extremally disconnected, hence profinite, object at the same size level. A sheaf epimorphism on the original $\mathbf{CHaus}_\kappa$ site can therefore be checked using only profinite test objects. This uses the site comparison.

**Definition 5.8.** A continuous surjective linear map $q:E\twoheadrightarrow F$ is $\kappa$-condensed-effective if for every $S\in\mathbf{ProFin}_\kappa$ and continuous map $f:S\to F$ there is a finite jointly surjective cover $\{S_i\to S\}$ on which each $f|_{S_i}$ has a continuous lift $S_i\to E$.

**Proposition 5.9 (Exact criterion for the cokernel).** Suppose

$$
0\longrightarrow E'\xrightarrow{i}E\xrightarrow{q}E''\longrightarrow0
$$

is a sequence of continuous linear maps that is exact on the underlying real vector spaces, and that $i$ is a homeomorphism from $E'$ onto $\ker q$. Then the condensed sequence

$$
0\longrightarrow\underline E'\longrightarrow\underline E
\longrightarrow\underline E''\longrightarrow0
$$

is exact if and only if $q$ is $\kappa$-condensed-effective. A continuous section of $q$ suffices, even when the section is not linear.

**Proof.** Condensation preserves kernels on each test object, so $E'\cong\ker q$ gives exactness on the left and in the middle. In the sheaf category, $\underline q$ is an epimorphism exactly when sections over any test object lift after a cover. The site comparison at the start of this section allows us to test on $\mathbf{ProFin}_\kappa$ alone, which gives Definition 5.8. If $s:E''\to E$ is a continuous section, then $s\circ f$ is a global lift without passing to a cover. ∎

**Proposition 5.10 (Profinite lifting for open surjections).** Let $q:E\twoheadrightarrow F$ be a continuous open linear surjection. Suppose $E$ and $F$ are Hausdorff topological vector spaces and $E$ has a complete translation-invariant metric $d$ inducing its topology. For every profinite space $S$ and continuous map $f:S\to F$, there is a continuous map $h:S\to E$ with $q\circ h=f$.

**Proof.** Let $V_n=\{v:d(v,0)<2^{-n}\}$ for $n\ge1$, and set $V_0=E$. Each $q(V_n)$ is an open neighborhood of zero. By continuity of $q$, for every neighborhood $W\subset F$ of zero and all sufficiently large $n$, we have $q(V_n)\subset W$.

Set $r_0=f$. Given a continuous $r_n:S\to q(V_n)$, for each $s\in S$ choose $v_s\in V_n$ with $q(v_s)=r_n(s)$. The sets $r_n^{-1}(r_n(s)+q(V_{n+1}))$ form an open cover of $S$. Choose at every point a clopen neighborhood contained in a member of the cover, and extract a finite subcover by compactness. Intersections of the resulting clopen sets and their complements give a finite clopen partition refining the cover. On a block contained in the open set indexed by $s$, give $h_n$ the constant value $v_s$. Then $h_n:S\to E$ is continuous and $r_{n+1}=r_n-q\circ h_n$ has values in $q(V_{n+1})$.

For $n\ge1$, the values of each $h_n$ are at distance less than $2^{-n}$ from zero. Translation invariance gives a uniform Cauchy estimate for partial sums, so $\sum_{n\ge0}h_n$ converges uniformly in $E$ to a continuous map $h$. By $r_n\to0$ and continuity of $q$, we have $q\circ h=f$. ∎

**Corollary 5.11 (Fréchet short exact sequences).** Continuous surjective linear maps between Fréchet spaces have the profinite lifting property of Proposition 5.10. Therefore a Fréchet short exact sequence on the underlying vector spaces remains exact in $\mathbf{Liquid}_p$ after condensation.

**Proof.** The Fréchet open mapping theorem makes the surjection open. The injection $i$ is a continuous linear bijection onto the closed kernel, hence a homeomorphism by the same theorem. Propositions 5.10 and 5.9 apply. Theorem 5.3 and Corollary 5.6 give the claim in the liquid category. ∎

## 5.6 The Solid, Analytic, and Liquid Cases

| Theory | Base ring and measures | Local objects | Distinct operations |
| --- | --- | --- | --- |
| Solid | $(\mathbb Z,\mathbb Z^\square)$ | Solid abelian groups and complexes | Ordinary completion |
| Analytic | General $(A,\mathcal M)$ | $D(A,\mathcal M)$ | Arbitrary localization at cones |
| $p$-liquid | $(\underline{\mathbb R},\mathcal M_{<p})$ | $\mathbf{Liquid}_p$ | Banach completion or $\mathcal M_p$ |

**Proposition 5.12 (An obstruction to base change from solid objects to the reals).** The usual map $\underline{\mathbb Z}\to\underline{\mathbb R}$ does not extend to a morphism of analytic rings
$\mathbb Z^\square\to(\underline{\mathbb R},\mathcal M_{<p})$.

**Proof.** By the definition of morphisms in Chapter 3, §3.5, such an analytic ring map would force every $\mathcal M_{<p}[S]$ to be solid after forgetting to condensed abelian groups. Take the point $S=*$ to get $\mathcal M_{<p}[*]\cong\underline{\mathbb R}$. However, S26, Corollary 6.1(iii), gives $L^\square\underline{\mathbb R}\simeq0$. If $\underline{\mathbb R}$ were solid, the reflection would be the identity on it, contradicting $\underline{\mathbb R}\ne0$. ∎

## 5.7 Liquid Realization and Exactness

**Example 5.13 (What closed range ensures).** Take the real Hilbert space $E=\ell^2(\mathbb N)$ and place the two-term complex $E\xrightarrow{T}E$ in degrees $0,1$, with $(Tx)_n=x_n/n$. Each finitely supported vector belongs to $\operatorname{im}T$, so the image is dense. The vector $y=(1/n)_{n\ge1}$ lies in $E$, and its only possible preimage is the constant sequence $(1,1,\ldots)$. Thus $y$ is outside the image. The Hausdorffization of the topological cokernel is zero.

The condensation of each term is $p$-liquid by Theorem 5.5. The liquid subcategory is closed under condensed cokernels, and evaluation on the point is exact. Hence $H^1$ of the condensed complex evaluates on the point to $E/\operatorname{im}T$, where $y$ gives a nonzero class. The calculation shows where closed image is used to obtain a Hausdorff Fréchet quotient that can be compared with condensed cohomology.

Being $p$-liquid requires unique extension for maps from the Dirac object to $\underline E$ over $\mathcal M_{<p}[S]$. The external input gives this property for the condensations of Banach and Fréchet spaces. Proposition 5.9 reduces identifying the cokernel of a short exact sequence to local lifting on profinite tests. For Fréchet short exact sequences, openness and completeness give a global lift over each profinite test. Appendix P applies this to complexes with closed range. Volume III uses two residue integrals to identify the closed image of $\bar\partial$ on the projective line and applies this chapter's lifting criterion to the boundary maps and cohomology quotients. [The closed-range computation](../volume-3/04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology)

Chapter 6 turns to rational localization for discrete Huber pairs.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-5)

<div data-mb-exercise="v2-5-1">

**Exercise 5.1.** For finite $S$, write down $\mathcal M_q(S)_{\le C}$ and verify that the Dirac vectors lie in one of its balls.

</div>

<div data-mb-exercise="v2-5-2">

**Exercise 5.2.** Give the adjunction that relates Definition 5.2 to the Hom criterion for analytic modules.

</div>

<div data-mb-exercise="v2-5-3">

**Exercise 5.3.** Prove that a surjection with a continuous section satisfies Definition 5.8.

</div>

<div data-mb-exercise="v2-5-4">

**Exercise 5.4.** For a Fréchet complex with closed range, explain how the closed-range hypothesis lets both surjections needed for cohomology comparison satisfy the effectiveness criterion of Proposition 5.9.

</div>

<div data-mb-exercise="v2-5-5">

**Exercise 5.5.** Use the definition of an analytic ring morphism to explain why $\underline{\mathbb Z}\to\underline{\mathbb R}$ cannot give the base change in Proposition 5.12.

</div>

<div data-mb-exercise="v2-5-6">

**Exercise 5.6.** In Example 5.1, let the two children of a cylinder of length $n$ have weights $\theta$ and $1-\theta$ times the parent weight, where $0\le\theta\le1$, and let the initial weight be $1$. Find the $q$-mass at each finite stage and determine when there is a uniform bound for $0<q<1$.

</div>
