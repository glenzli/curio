# Chapter 1: The Condensed Language of Complex Analytic Spaces

The same origin can be defined by $z=0$ or by $z^2=0$. The point set is the same, while the local function ring of the second model retains an element whose square is zero. A complex analytic space records this information in its sheaf of local functions. Analytic operations on functions also require a topology that records uniform convergence on compact subsets. In this chapter we use the Fréchet topology on holomorphic functions on a disk to compute a continuously varying family, then use the structure sheaf of Clausen–Scholze to place the local models in analytic geometry.

## 1.1 Local Zero-Locus Models

**Definition 1.1 (complex analytic space).** A complex analytic space is a locally ringed space $(X,\mathcal O_X)$ in which every point $x\in X$ has an open neighborhood $V$ with a model given by an open subset $U\subset\mathbb C^n$ and a locally finitely generated ideal sheaf $\mathcal I\subset\mathcal O_U$, satisfying

$$
(V,\mathcal O_X|_V)
\cong
\bigl(Z(\mathcal I),\,
(\mathcal O_U/\mathcal I)|_{Z(\mathcal I)}\bigr).
$$

If $\mathcal I$ is allowed to be nonradical, the quotient structure sheaf can contain nonzero nilpotents. We use the Hausdorff, second-countable convention for classical complex spaces. If all local models can be chosen with $\mathcal I=0$, then $X$ is a complex manifold.

**Example 1.2 (the double point).** Take the ideal $(z^2)$ on the disk $\Delta$. The underlying zero locus contains only the origin, while the local ring

$$
\mathbb C\{z\}/(z^2)
$$

contains the nonzero nilpotent $\bar z$. Pointwise values of continuous functions omit the information carried by $\bar z$. The structure sheaf retains it, so the underlying topological space alone does not determine the complex analytic space.

The sections of the structure sheaf of a complex manifold are its holomorphic functions. For a rank-$r$ holomorphic vector bundle $E\to X$, write $\mathcal O(E)$ for its sheaf of holomorphic sections. On a holomorphic trivialization it is $\mathcal O_X^{\oplus r}$.

## 1.2 The Fréchet Topology on Holomorphic Functions

Let $\Delta^n=\{z\in\mathbb C^n:|z_i|<1\}$. Choose an increasing sequence $0<r_1<r_2<\cdots<1$ with $r_m\to1$ and define seminorms on $\mathcal O(\Delta^n)$ by

$$
p_m(f)=\sup_{|z_i|\le r_m}|f(z)|.
$$

**Proposition 1.3.** These seminorms make $\mathcal O(\Delta^n)$ a Fréchet space. The resulting topology is the compact-open topology of uniform convergence on compact sets.

**Proof.** The closed polydisks $\{|z_i|\le r_m\}$ exhaust the compact subsets of $\Delta^n$. The seminorms therefore generate the compact-open topology and give a metrizable locally convex structure. If $(f_j)$ is Cauchy for every $p_m$, it converges uniformly on each smaller closed polydisk to a continuous function $f_m$. Uniqueness makes the limits for different $m$ compatible, so they glue to $f:\Delta^n\to\mathbb C$. The Weierstrass convergence theorem implies that the locally uniform limit $f$ is holomorphic, and $p_m(f_j-f)\to0$. This proves completeness.

The same compact exhaustion argument applies to open subsets of a complex manifold. Restriction maps are continuous, and the bound $p_K(fg)\le p_K(f)p_K(g)$ gives continuity of multiplication. For an open cover, restriction identifies global holomorphic functions homeomorphically with compatible families of local functions. To see the topology of this identification, let $K$ be compact. At each point of $K$, choose a relatively compact open neighborhood whose closure lies in some member of the cover, then take a finite subcover. If the chosen closures are $K_a$, then $p_K$ of the glued function is controlled by the finitely many seminorms $p_{K_a}$ in the corresponding charts.

## 1.3 A Family of Functions Parametrized by a Test Space

For a compact Hausdorff space $S$, define

$$
\underline{\mathcal O(\Delta)}(S)
=
\operatorname{Cont}(S,\mathcal O(\Delta)).
$$

**Example 1.4 (identifying the families).** Start with a continuous map $\Phi:S\to\mathcal O(\Delta)$ and put

$$
F:S\times\Delta\to\mathbb C,
\qquad
F(s,z)=\Phi(s)(z).
$$

Then $F$ is continuous and every slice $F(s,-)$ is holomorphic. Conversely, each continuous function $F$ with holomorphic slices gives a unique continuous $\Phi:S\to\mathcal O(\Delta)$.

**Proof.** The evaluation map $\mathcal O(\Delta)\times\Delta\to\mathbb C$ is continuous for the compact-open topology. The forward direction follows by composition. For the converse, fix $s_0\in S$, a smaller closed disk $K\subset\Delta$, and $\varepsilon>0$. The function $(s,z)\mapsto F(s,z)-F(s_0,z)$ vanishes on $\{s_0\}\times K$. For each $z\in K$, choose a product neighborhood of $(s_0,z)$ on which the absolute value of the difference is less than $\varepsilon/2$. By compactness of $K$, finitely many of the neighborhoods in the $z$ variable cover $K$. Intersect the corresponding neighborhoods of $s_0$ to obtain $\sup_{z\in K}|F(s,z)-F(s_0,z)|\le\varepsilon/2$. Applying this argument to every smaller closed disk defining the Fréchet topology proves continuity of $\Phi$. The identity $F(s,z)=\Phi(s)(z)$ holds pointwise after either composition, which proves that the two constructions are inverse.

For a finite discrete space $S=\{1,\ldots,k\}$ the result reduces to

$$
\underline{\mathcal O(\Delta)}(S)
\cong
\mathcal O(\Delta)^k.
$$

Use the convergent sequence $S=\mathbb N\cup\{\infty\}$ from Volume I as a test space, with $\Phi(n)(z)=z^n$ and $\Phi(\infty)=0$. For each $r_m<1$ we have $p_m(\Phi(n)-\Phi(\infty))=r_m^n\to0$, so the family is continuous at $\infty$. Meanwhile $\sup_{|z|<1}|z^n|=1$ for every $n$. The sequence distinguishes the compact-open topology from uniform convergence on the whole disk and gives a continuous family with an infinite profinite parameter space.
[The convergent sequence in Volume I](../volume-1/00_preface_and_plan.md)

## 1.4 From Condensation on Each Open Set to the Analytic Structure Sheaf

For a complex manifold $X$, define on each open set

$$
\underline{\mathcal O}_X(U)(S)
=
\operatorname{Cont}(S,\mathcal O_X(U)),
\qquad
S\in\mathbf{ProFin}_\kappa.
$$

For fixed $U$, this is the condensation of a topological space from Volume I. For fixed $S$, the topological gluing argument in §1.2 gives a continuous family by gluing compatible local continuous families. Equivalently, this can be checked directly using preservation of topological products and equalizers by $\operatorname{Cont}(S,-)$.

**External input theorem 1.5 (the analytic model of Clausen–Scholze).** Clausen–Scholze model complex analytic spaces using liquid rings and categorified locales. For one of their complex analytic spaces $X$, the category $C_X$ of derived liquid quasi-coherent sheaves satisfies descent for open covers. In a local affinoid model $\mathcal M(A)$, this category consists of $A$-modules in $D(\mathrm{Liq}_p(\mathbb C))$, with pullback given by relative tensor product along a ring map. The structure sheaf comes locally from the unit of the module category. See [CS26, Lectures XI–XII](https://arxiv.org/pdf/2605.11731v1#page=101).

This volume also denotes the analytic derived category by $D_{\mathrm{an}}(X)$. To realize a finite free complex for a skyscraper sheaf in Chapter 2, we use coherent comparison in a compact Stein local model.
[Source for the coherent model](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 1.5 A Question Left by the Local Model

The double point provides an $\mathcal O_X$-module to study by further imposing $\bar z=0$ in the structure sheaf. The next chapter compares this residue field with the skyscraper sheaf on the smooth disk and determines the free resolution each requires.

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-1)

<div data-mb-exercise="v3-1-1">

**Exercise 1.1.** Verify that the only prime ideal of $\mathbb C\{z\}/(z^2)$ is $(\bar z)$, and explain why the underlying space of points cannot recover the nilpotent.

</div>

<div data-mb-exercise="v3-1-2">

**Exercise 1.2.** For finite discrete $S$, prove $\operatorname{Cont}(S,\mathcal O(\Delta))\cong\mathcal O(\Delta)^S$ and describe how multiplication corresponds on the two sides.

</div>

<div data-mb-exercise="v3-1-3">

**Exercise 1.3.** Let $S$ be a profinite space. Prove that if $\Phi:S\to\mathcal O(\Delta)$ is continuous, then for each $0<r<1$ the set $\{\Phi(s)|_{|z|\le r}:s\in S\}$ is compact in the supremum norm.

</div>
