# Chapter 49 — Derivators, Homotopy Kan Extensions, and Stable Derivators

Send a discrete two-point set to a point on each side. The homotopy pushout in spaces is a circle, while the ordinary pushout of the same diagram in the homotopy category of spaces is a point. A derivator retains the homotopy category $\mathbb D(I)$ of diagrams together with the underlying $\mathbb D(*)$, and left Kan extension along $I\to *$ then gives the homotopy pushout.

## 49.1 Prederivators

**Definition 49.1.** Let $\mathbf{Cat}$ be the 2-category of small categories, and take $\mathbf{CAT}$ in a larger universe. A prederivator is a strict 2-functor

$$
\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}.
$$

The category $\mathbf{Cat}^{op}$ reverses 1-morphisms and retains the direction of 2-morphisms. For a small category $I$, $\mathbb D(I)$ is the category assigned to $I$-shaped diagrams.

**Definition 49.2.** For a functor $u:I\to J$, write

$$
u^*=\mathbb D(u):\mathbb D(J)\to\mathbb D(I)
$$

for restriction.

**Proposition 49.3.** A prederivator reverses composition of functors into composition of restrictions.

**Proof.** Since $\mathbb D$ is a strict 2-functor on $\mathbf{Cat}^{op}$, when $I\xrightarrow uJ\xrightarrow vK$, composition is reversed in $\mathbf{Cat}^{op}$. Thus

$$
(vu)^*=\mathbb D(vu)=\mathbb D(u)\mathbb D(v)=u^*v^*.
$$

Identities likewise induce identity restrictions. $\square$

## 49.2 The derivator axioms

**Definition 49.4.** A derivator is a prederivator satisfying the following four axioms. [Groth, *Derivators, pointed derivators, and stable derivators*, Definition 1.5](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf)

1. $\mathbb D$ sends small coproducts of diagram categories to products of categories.
2. For each $I$, the point evaluation functors $i^*:\mathbb D(I)\to\mathbb D(*)$ are jointly conservative.
3. Each $u^*$ has left and right adjoints
   $$
   u_! \dashv u^*\dashv u_*.
   $$
4. Left and right Kan extensions satisfy homotopy versions of the pointwise formulas.

**External Theorem 49.5.** Each combinatorial model category determines by

$$
\mathbb D_{\mathcal M}(I)=\operatorname{Ho}(\mathcal M^I)
$$

a strong derivator, taking $I$-shaped diagrams and inverting pointwise weak equivalences. For strength, see 49.11. Theorem 49.14 gives the corresponding homotopy derivator from an $\infty$-category. [Groth, Proposition 1.30](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf)

## 49.3 Homotopy Kan extensions

**Definition 49.6.** In a derivator, $u_!$ is the homotopy left Kan extension and $u_*$ the homotopy right Kan extension.

**Proposition 49.7.** For the unique functor $u:I\to *$, the functors $u_!$ and $u_*$ give $I$-shaped homotopy colimits and homotopy limits, respectively.

**Proof.** Restriction $u^*:\mathbb D(*)\to\mathbb D(I)$ gives constant diagrams. For $X\in\mathbb D(I)$ and $Y\in\mathbb D(*)$, the adjunctions are characterized by $\operatorname{Hom}_{\mathbb D(*)}(u_!X,Y)\cong\operatorname{Hom}_{\mathbb D(I)}(X,u^*Y)$ and $\operatorname{Hom}_{\mathbb D(*)}(Y,u_*X)\cong\operatorname{Hom}_{\mathbb D(I)}(u^*Y,X)$. Using arrows of $\mathbb D(I)$ gives exactly the universal properties for the homotopy colimit and homotopy limit. $\square$

**Calculating with the two fold maps.** In the derivator of spaces, take $*\leftarrow\{0,1\}\to *$. A double mapping cylinder computes the homotopy pushout. Put one interval at each point of the middle set. Glue all left endpoints to the left point and all right endpoints to the right point. The result has two edges between two vertices, forming $S^1$.

For the ordinary pushout in $h\mathcal S$, the arrows from the two endpoints to a test space $Y$ each specify an element of $\pi_0Y$. Both restrictions to the two middle points agree precisely when the endpoints select the same component. Thus the set of ordinary cocones is $\pi_0Y$ and is represented by $*$. The mapping space from the homotopy pushout to $Y$ retains two paths with the same endpoints, corresponding to the two edges.

## 49.4 Pointwise formulas and comma categories

**External Theorem 49.8.** Expand the pointwise axiom of Definition 49.4. For $u:I\to J$ and $j\in J$, the left formula uses the category $(u/j)$ with objects $(i,u(i)\to j)$ and the right formula uses $(j/u)$ with objects $(i,j\to u(i))$. Restrict $X$ along their projections to $I$ to get the natural isomorphism

$$
j^*u_!X\simeq \operatorname{hocolim}_{(u/j)} X|_{(u/j)}
$$

and the dual formula for right Kan extension

$$
j^*u_*X\simeq \operatorname{holim}_{(j/u)} X|_{(j/u)}.
$$

**Proposition 49.9.** If $u:I\to J$ is an equivalence of categories, then $u^*$ is an equivalence.

**Proof.** Let $v:J\to I$ be a quasi-inverse, with natural isomorphisms $vu\cong\operatorname{id}_I$ and $uv\cong\operatorname{id}_J$. A prederivator is a 2-functor, so it preserves natural isomorphisms. Thus

$$
u^*v^*\cong(uv)^*\cong\operatorname{id},\qquad
v^*u^*\cong(vu)^*\cong\operatorname{id}.
$$

and $u^*$ is an equivalence. $\square$

## 49.5 Stable derivators

**Definition 49.10.** A derivator $\mathbb D$ is pointed if $\mathbb D(*)$ has a zero object. By joint conservativity of point evaluations and preservation of initial and terminal objects by restrictions, each $\mathbb D(I)$ also has a zero object. The derivator is stable if it is pointed and the cocartesian and cartesian squares in $\mathbb D([1]\times[1])$ coincide. A cocartesian square is obtained by homotopy left Kan extension along the inclusion omitting the lower-right vertex. A cartesian square is obtained by homotopy right Kan extension along the inclusion omitting the upper-left vertex.

**External Theorem 49.11.** If a stable derivator $\mathbb D$ is also strong, then $\mathbb D(*)$ has a canonical triangulated structure given by homotopy cofibers. Strength requires that for every small category $I$ the underlying arrow functor

$$
\mathbb D(I\times[1])\longrightarrow\operatorname{Fun}([1],\mathbb D(I))
$$

be full and essentially surjective. In particular, each underlying morphism can be represented by a coherent arrow and then extended along the corner inclusion to build its cofiber. See [Groth, Definition 1.8 and Theorem 4.16](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf), where the definition of stable derivator includes strength.

**Proposition 49.12.** In a stable derivator, a homotopy pushout square of coherent diagrams is also a homotopy pullback.

**Proof.** A cocartesian square is a homotopy pushout square and a cartesian square is a homotopy pullback square. Stability identifies the two classes, so every homotopy pushout square is a homotopy pullback square. $\square$

## 49.6 Comparison with $\infty$-categories

**Definition 49.13.** The homotopy derivator of an $\infty$-category $C$ is

$$
\mathbb D_C(I)=h\operatorname{Fun}(N(I),C)
$$

where $h$ denotes the homotopy category.

**External Theorem 49.14.** If $C$ has all small limits and colimits, then $\mathbb D_C$ is a strong derivator. Its homotopy Kan extensions are obtained by taking $\infty$-categorical Kan extensions in $C$ and passing to homotopy categories. Apply the cited Lemma 4.2 to the arrow shape and to the functor $\infty$-category $\operatorname{Fun}(N(I),C)$ to obtain strength. If $C$ is also stable, then pushouts and pullbacks of coherent diagrams in $C$ coincide, so $\mathbb D_C$ is stable. [Tobias Lenz, *Homotopy (Pre-)Derivators of Cofibration Categories and Quasi-Categories*, Corollary 4.1 and Lemma 4.2](https://arxiv.org/abs/1712.07845)

**Proposition 49.15.** $\mathbb D_C(*)\simeq hC$.

**Proof.** Since $N(*)=\Delta^0$, the functor $\infty$-category $\operatorname{Fun}(\Delta^0,C)$ is equivalent to $C$. Passing to homotopy categories gives

$$
\mathbb D_C(*)=h\operatorname{Fun}(\Delta^0,C)\simeq hC.
$$

$\square$

**Proposition 49.16.** The coproduct-to-product axiom of a derivator gives

$$
\mathbb D(\varnothing)\simeq *
$$

and, for small categories $I,J$,

$$
\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J).
$$

**Proof.** The derivator axiom requires $\mathbb D$ to send small coproducts of diagram categories to products of categories. The empty coproduct is the initial small category $\varnothing$, whose image is the empty product, the terminal category. The image of the binary coproduct $I\amalg J$ is the binary product, giving the second equivalence. $\square$

## 49.7 Retaining the homotopy categories of all diagram shapes

In the fold-map example, one chooses a coherent diagram before forming the pushout. In the stable case, the cofiber of a morphism $X\to Y$ likewise starts with a coherent arrow, completed to a homotopy pushout with $X\to0$. Strength ensures that one can start from the underlying morphism.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-49)

<div data-mb-exercise="ct-49-1">

**Exercise 49.1.** Define a prederivator.

</div>

<div data-mb-exercise="ct-49-2">

**Exercise 49.2.** Prove $(vu)^*=u^*v^*$ for a prederivator.

</div>

<div data-mb-exercise="ct-49-3">

**Exercise 49.3.** List the derivator axioms.

</div>

<div data-mb-exercise="ct-49-4">

**Exercise 49.4.** Define homotopy left and right Kan extensions.

</div>

<div data-mb-exercise="ct-49-5">

**Exercise 49.5.** Explain what the two homotopy Kan extensions along $I\to *$ compute. Send a discrete three-point set to a point on each side. Compute the resulting homotopy pushout in spaces and the ordinary pushout in $h\mathcal S$.

</div>

<div data-mb-exercise="ct-49-6">

**Exercise 49.6.** Write the pointwise formula for left Kan extension.

</div>

<div data-mb-exercise="ct-49-7">

**Exercise 49.7.** Prove that equivalences of diagram categories induce equivalences of derivator values.

</div>

<div data-mb-exercise="ct-49-8">

**Exercise 49.8.** Define a stable derivator.

</div>

<div data-mb-exercise="ct-49-9">

**Exercise 49.9.** Explain how pushouts and pullbacks are related in a stable derivator.

</div>

<div data-mb-exercise="ct-49-10">

**Exercise 49.10.** State the theorem that gives a triangulated structure from a stable derivator.

</div>

<div data-mb-exercise="ct-49-11">

**Exercise 49.11.** Define $\mathbb D_C$ from an $\infty$-category $C$.

</div>

<div data-mb-exercise="ct-49-12">

**Exercise 49.12.** Prove $\mathbb D_C(*)\simeq hC$.

</div>

<div data-mb-exercise="ct-49-13">

**Exercise 49.13.** Prove that the coproduct-to-product axiom gives $\mathbb D(\varnothing)\simeq *$ and $\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J)$.

</div>
