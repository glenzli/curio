# Chapter 39 — Goodwillie Calculus, Excisive Functors, and Derivatives of Functors

The Goodwillie tower approximates a homotopy functor by $n$-excisive functors. We use squares and cubes to define the degree of approximation, then ask how derivatives determine successive layers and when the limit recovers the original functor. The final example uses $\pi_0$ to construct a tower whose approximations all vanish. To get started with excision, follow a homotopy pushout square and test whether its image is a homotopy pullback.

## 39.1 Excisive functors

**Definition 39.1.** Let $C,D$ be pointed $\infty$-categories with finite limits and colimits. A functor $F:C\to D$ is reduced if $F(0)\simeq0$.

**Definition 39.2.** A functor $F:C\to D$ is $1$-excisive if it sends homotopy pushout squares to homotopy pullback squares. A reduced $1$-excisive functor is also called linear. If $D$ is stable, pullback squares in $D$ are also pushout squares.

**Proposition 39.3.** If $D$ is stable, a functor $F:C\to D$ preserving pushouts is $1$-excisive. In particular, exact functors of stable categories satisfy this condition.

**Proof.** A pushout square in $C$ stays a pushout under $F$, and a pushout square in $D$ is a pullback. $\square$

**Definition 39.4.** For $n\ge0$, a functor $F:C\to D$ is $n$-excisive if it sends strongly cocartesian $(n+1)$-cubes to cartesian cubes. Strongly cocartesian means that every two-dimensional face is a pushout. Cartesian means that the map from the initial vertex to the limit of the diagram of the remaining vertices is an equivalence.

**Example 39.5.** For $n=0$, every single arrow is strongly cocartesian. Thus a $0$-excisive functor sends all maps to equivalences and, on a domain with a terminal object, is naturally equivalent to a constant functor. The suspension spectrum functor $\Sigma^\infty:\mathcal S_*\to\mathbf{Sp}$ preserves pushouts, so it is reduced and $1$-excisive.

## 39.2 Taylor approximation and the Goodwillie tower

**External Theorem 39.6.** Let $C$ have finite colimits and a terminal object, and let $D$ have finite limits and sequential colimits that commute with finite limits. For example, $D$ can be $\mathcal S_*$ or $\mathbf{Sp}$. Each $F:C\to D$ then has a universal $n$-excisive approximation

$$
F\to P_nF,
$$

meaning that for any $n$-excisive functor $G$, precomposition induces an equivalence of mapping spaces $\operatorname{Map}(P_nF,G)\simeq\operatorname{Map}(F,G)$. The approximation functor $P_n$ itself preserves finite limits. [Lurie, *Higher Algebra*, Theorem 6.1.1.10](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=1016)

For functors on pointed spaces, the construction can be written $T_nF(X)=\lim_{\varnothing\ne U\subseteq\{1,\ldots,n+1\}}F(X*U)$, where $X*U$ glues a copy of the cone for each index in $U$ along $X$. The functor $P_nF$ is the colimit of $F\to T_nF\to T_n^2F\to\cdots$. [Goodwillie, *Calculus III*, §1](https://arxiv.org/abs/math/0310481)

**Definition 39.7.** The Goodwillie tower is the natural tower

$$
\cdots\to P_nF\to P_{n-1}F\to\cdots\to P_1F\to P_0F.
$$

where $P_0F$ is constant at $F(*)$ and $*$ is terminal in the domain. If the target has a zero object and $n\ge1$, define the $n$th layer as the fiber

$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F).
$$

**External Theorem 39.8 (Homogeneity of the layers).** Under the hypotheses of Theorem 39.6, if the target $D$ has a zero object, the layer of degree $n$, for each $n\ge1$,

$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F)
$$

is $n$-homogeneous. In particular it is $n$-excisive and satisfies

$$
P_{n-1}(D_nF)\simeq0.
$$

Both approximations $P_nF$ and $P_{n-1}F$ are $n$-excisive, and taking fibers preserves that property. By Theorem 39.6, $P_{n-1}$ preserves fibers, and universality gives $P_{n-1}P_nF\simeq P_{n-1}F\simeq P_{n-1}P_{n-1}F$. Therefore $P_{n-1}(D_nF)\simeq0$. [Goodwillie, *Calculus III*, Proposition 1.17](https://arxiv.org/abs/math/0310481)

**Definition 39.9.** Let $n\ge1$. A functor $H$ is $n$-homogeneous if it is $n$-excisive and $P_{n-1}H\simeq0$.

## 39.3 Cross-effects

**Definition 39.10.** For a reduced functor $F:C\to D$, define the second cross-effect by

$$
\operatorname{cr}_2F(X,Y)=\operatorname{fib}\bigl(F(X\vee Y)\to F(X)\times F(Y)\bigr).
$$

More generally, $\operatorname{cr}_nF(X_1,\dots,X_n)$ is the total fiber of the cube of values of $F$ on wedges indexed by all subsets. In the direction of deleting an index, use the wedge projections.

**Proposition 39.11.** If $F$ is reduced and $1$-excisive, then $\operatorname{cr}_2F\simeq0$.

**Proof.** The two projections and the maps to zero form a pushout square

$$
\begin{array}{ccc}
X\vee Y &\longrightarrow & X\\
\downarrow &&\downarrow\\
Y &\longrightarrow & 0.
\end{array}
$$

Indeed, when mapping to any $Z$, the projections specify respectively that the second and first coordinates of $\operatorname{Map}(X,Z)\times\operatorname{Map}(Y,Z)$ are zero. The resulting two subdiagrams have homotopy pullback a point, namely $\operatorname{Map}(0,Z)$. Thus $1$-excision sends the square above to a pullback, giving

$$
F(X\vee Y)\simeq F(X)\times_{F(0)}F(Y).
$$

Since $F$ is reduced, $F(0)=0$, so $F(X\vee Y)\simeq F(X)\times F(Y)$ and the fiber is zero. $\square$

**Proposition 39.12.** Permuting the inputs gives natural reordering equivalences of cross-effects. In particular, the diagonal value $\operatorname{cr}_nF(X,\dots,X)$ carries a natural $\Sigma_n$-action.

**Proof.** The cross-effect $\operatorname{cr}_nF$ is defined as the total fiber of the cube using the wedges $\bigvee_{i\in S}X_i$ for all subsets $S\subseteq\{1,\dots,n\}$. Permutations of $\{1,\dots,n\}$ permute the cube, and the total fiber is natural under diagram isomorphisms, giving the $\Sigma_n$-action. $\square$

## 39.4 Derivatives and homogeneous functors

**External Theorem 39.13.** Let $n\ge1$ and let $F:\mathcal S_*\to\mathbf{Sp}$ be reduced and finitary, meaning it preserves filtered colimits. Its $n$th homogeneous layer is given by a spectrum $\partial_nF$ with $\Sigma_n$-action via

$$
D_nF(X)\simeq \bigl(\partial_nF\wedge (\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
$$

The spectrum $\partial_nF$ is the $n$th Goodwillie derivative of $F$. The group acts both on the coefficient spectrum and on the $n$ smash factors. If the target is $\mathcal S_*$, take $\Omega^\infty$ of the right-hand side under the same hypotheses. The formula classifies the homogeneous layer $D_nF$. The whole approximation $P_nF$ also depends on the attaching data between layers. [Goodwillie, *Calculus III*, Theorems 2.1 and 3.5 and §5](https://arxiv.org/abs/math/0310481)

**Example 39.14.** The first derivative of $\operatorname{id}_{\mathcal S_*}$ is the sphere spectrum, so $D_1\operatorname{id}_{\mathcal S_*}(X)\simeq\Omega^\infty\Sigma^\infty X$. Together the derivatives form the operad used in the chain rule. [Arone–Ching, *Operads and Chain Rules for the Calculus of Functors*, §§14–15](https://arxiv.org/abs/0902.0399)

**Proposition 39.15.** If $F:\mathcal S_*\to\mathbf{Sp}$ is a $1$-homogeneous functor preserving filtered colimits, then there is a spectrum $E$ such that

$$
F(X)\simeq E\wedge \Sigma^\infty X.
$$

**Proof.** This is Theorem 39.13 for $n=1$. The group $\Sigma_1$ is trivial and the formula becomes

$$
D_1F(X)\simeq \partial_1F\wedge\Sigma^\infty X.
$$

Since $F$ is already $1$-homogeneous, $F\simeq D_1F$. Set $E=\partial_1F$ and stabilize the pointed space to $\Sigma^\infty X$ to obtain the conclusion. $\square$

## 39.5 The chain rule and operad structure

**External Theorem 39.16 (Goodwillie chain rule).** Let each of $\mathcal B,\mathcal C,\mathcal D$ be $\mathcal S_*$ or $\mathbf{Sp}$. Suppose $G:\mathcal B\to\mathcal C$ and $F:\mathcal C\to\mathcal D$ are both reduced and the outer functor $F$ preserves filtered colimits. The chain rule is expressed by the derived relative bar construction

$$
\partial_*(F\circ G)
\simeq
B\bigl(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G\bigr),
$$

where $\partial_*\operatorname{id}_{\mathcal C}$ is an operad and $\partial_*F$ and $\partial_*G$ have the corresponding right and left module structures. For $\mathcal C=\mathbf{Sp}$, the derivative operad of the identity is the unit for the composition product, so the formula simplifies to

$$
\partial_*(F\circ G)\simeq\partial_*F\circ\partial_*G.
$$

**Remark 39.17.** For $\mathcal C=\mathcal S_*$ the intermediate operad consists of the derivatives in Example 39.14. The relative bar construction uses both the right module action on $\partial_*F$ and the left module action on $\partial_*G$ to form the composite. [Arone–Ching, *Operads and Chain Rules for the Calculus of Functors*, §21](https://arxiv.org/abs/0902.0399)

## 39.6 Convergence

**Definition 39.18.** If the natural map

$$
F(X)\to\lim_nP_nF(X)
$$

is an equivalence, the Goodwillie tower converges at $X$.

**External Theorem 39.19.** Let $F$ go from $\mathcal S_*$ to $\mathcal S_*$ or $\mathbf{Sp}$ and be $\rho$-analytic in Goodwillie's quantitative sense. If $X$ is a $\rho$-connected pointed space, meaning $X\to *$ is $(\rho+1)$-connected, the connectivity of the comparison $F(X)\to P_nF(X)$ tends to infinity as $n\to\infty$. Consequently

$$
F(X)\simeq\lim_nP_nF(X).
$$

In particular the identity functor of pointed spaces is $1$-analytic, so its tower converges on simply connected spaces. The theorem uses the stage-by-stage connectivity estimates given by analyticity. [Goodwillie, *Calculus II*, §4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/goodwillie-calc2.pdf) [Goodwillie, *Calculus III*, Proposition 1.5](https://arxiv.org/abs/math/0310481)

**Proposition 39.20.** If $F\simeq P_NF$ is $N$-excisive, its Goodwillie tower is constant from stage $N$ and converges at every $X$.

**Proof.** If $F$ is already $N$-excisive, then for $n\ge N$ we have $P_nF\simeq F$, since $F$ itself satisfies $n$-excision and the universal property gives an inverse to $F\to P_nF$. The tower is therefore constant at $F$ from stage $N$ and has limit $F$. $\square$

## 39.7 Information the tower misses

Take $F(X)=\Sigma^\infty(\pi_0X)$, viewing $\pi_0X$ as a discrete pointed space. This functor is reduced and preserves filtered colimits, since $\pi_0$ commutes with filtered colimits of spaces and filtered colimits of discrete spaces stay discrete. For each nonempty $U$, the join $X*U$ consists of cones glued along a nonempty space $X$, so it is connected. Thus $F(X*U)\simeq0$ and $T_nF\simeq0$, and the construction following Theorem 39.6 gives $P_nF\simeq0$ for all stages. But $F(S^0)\simeq\mathbb S$, so at $S^0$ the tower fails to recover $F(S^0)$.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-39)

<div data-mb-exercise="ct-39-1">

**Exercise 39.1.** Define a reduced functor.

</div>

<div data-mb-exercise="ct-39-2">

**Exercise 39.2.** Define a $1$-excisive functor.

</div>

<div data-mb-exercise="ct-39-3">

**Exercise 39.3.** If $D$ is stable, prove that a pushout-preserving functor $F:C\to D$ is $1$-excisive.

</div>

<div data-mb-exercise="ct-39-4">

**Exercise 39.4.** Define an $n$-excisive functor.

</div>

<div data-mb-exercise="ct-39-5">

**Exercise 39.5.** State the universal property of $P_nF$.

</div>

<div data-mb-exercise="ct-39-6">

**Exercise 39.6.** Define the Goodwillie tower and $D_nF$.

</div>

<div data-mb-exercise="ct-39-7">

**Exercise 39.7.** Define an $n$-homogeneous functor.

</div>

<div data-mb-exercise="ct-39-8">

**Exercise 39.8.** Write the definition of $\operatorname{cr}_2F$.

</div>

<div data-mb-exercise="ct-39-9">

**Exercise 39.9.** Prove that the second cross-effect of a reduced $1$-excisive functor vanishes.

</div>

<div data-mb-exercise="ct-39-10">

**Exercise 39.10.** Explain the source of the $\Sigma_n$-action on cross-effects.

</div>

<div data-mb-exercise="ct-39-11">

**Exercise 39.11.** For a reduced functor preserving filtered colimits, write the derivative formula for the $n$th homogeneous layer with target spectra and with target pointed spaces.

</div>

<div data-mb-exercise="ct-39-12">

**Exercise 39.12.** State the Goodwillie chain rule.

</div>

<div data-mb-exercise="ct-39-13">

**Exercise 39.13.** Define convergence of the Goodwillie tower at an object.

</div>
