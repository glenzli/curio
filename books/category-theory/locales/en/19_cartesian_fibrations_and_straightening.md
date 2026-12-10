# Chapter 19 — Cartesian Fibrations and Straightening

Pulling $Y\to t$ back along $s\to t$ gives $Y\times_t s\to s$. Consider the morphisms with target $s$ or $t$ as objects of different fibers. Pullback then transports objects from the target fiber to the source fiber. We express this operation by a unique factorization property in the total category. The Grothendieck construction then compares restriction functors given fiberwise with a total category equipped with Cartesian lifts. Sections record compatible choices of objects across all the fibers.

## 19.1 Cartesian Edges

**Definition 19.1.** Let $p:X\to S$ be an inner fibration of quasi-categories, meaning that it has the right lifting property with respect to the inner horn inclusions of Chapter 17. An edge $e:x\to y$ is $p$-Cartesian if for every $z\in X$, the comparison map induced by postcomposition with $e$ and application of $p$,

$$
\operatorname{Map}_X(z,x)\to\operatorname{Map}_X(z,y)
\times_{\operatorname{Map}_S(pz,py)}
\operatorname{Map}_S(pz,px)
$$

is an equivalence, where the fiber product is computed in $\mathcal S$. Appendix E gives an equivalent last horn lifting condition in which the last edge of the simplex to be lifted is specified to be $e$. [Lurie, Kerodon, Proposition 5.1.2.1](https://kerodon.net/tag/01TL)

A point on the right of the comparison consists of an edge $z\to y$ in the total space, an edge $pz\to px$ in the base, and a homotopy relating the two composites from $pz$ to $py$. The equivalence says that the space of factorizations of this data through $e$ is contractible. It applies the pullback criterion of Chapter 18 to a square of mapping spaces.

**Definition 19.2.** An inner fibration $p:X\to S$ is a Cartesian fibration if for every edge $\alpha:s\to t$ and every $y\in X_t$ there exists a $p$-Cartesian edge $x\to y$ over $\alpha$.

A coCartesian fibration is defined dually.

## 19.2 The Analogue in Ordinary Categories

**Example 19.5.** The nerve of an ordinary Grothendieck fibration $p:E\to B$ gives a Cartesian fibration

$$
N(E)\to N(B).
$$

The nerve of any ordinary functor is an inner fibration. The unique inner horn filler in the total category maps to a filler of the given inner horn in the base, so its image is the specified base simplex. Proposition 18.6 identifies the mapping spaces with discrete spaces. Definition 19.1 is therefore the unique factorization property of ordinary Grothendieck Cartesian morphisms. In particular, the existence of ordinary Cartesian lifts carries over to the nerve.

For example, in an ordinary category $\mathcal A$ with pullbacks, consider the codomain projection $\operatorname{Fun}([1],\mathcal A)\to\mathcal A$. Objects of the fiber $\mathcal A_{/t}$ are morphisms $y:Y\to t$. For $\alpha:s\to t$, the Cartesian lift with target $y$ is the square formed by $Y\times_t s\to Y$ and $\alpha$. More explicitly, given $z:Z\to r$, $\beta:r\to s$, and $u:Z\to Y$ satisfying $y u=\alpha\beta z$, the pullback property gives a unique map $Z\to Y\times_t s$ with components $u$ and $\beta z$. This is the unique factorization over $\beta$.

## 19.3 The Ordinary Grothendieck Construction

**Definition 19.A.** Let $F:B^{\operatorname{op}}\to\mathbf{Cat}$ be a functor. Its Grothendieck construction is denoted by

$$
\int_BF.
$$

An object is a pair $(b,x)$ with $b\in B$ and $x\in F(b)$. A morphism from $(b,x)$ to $(c,y)$ is a pair

$$
(\alpha:b\to c,\ \varphi:x\to F(\alpha)(y)),
$$

where $\varphi$ is a morphism in $F(b)$. For composable pairs

$$
(b,x)\xrightarrow{(\alpha,\varphi)}(c,y)
\xrightarrow{(\beta,\psi)}(d,z),
$$

define their composite by

$$
(\beta\alpha,\ F(\alpha)(\psi)\circ\varphi).
$$

**Proposition 19.B.** The projection

$$
\pi:\int_BF\to B,\qquad (b,x)\mapsto b
$$

is an ordinary Grothendieck fibration.

**Proof.** First check that $\int_BF$ is a category. Its identity morphisms are

$$
(\operatorname{id}_b,\operatorname{id}_x):(b,x)\to(b,x).
$$

Associativity follows from associativity in $B$, functoriality of $F$, and associativity in each fiber category $F(b)$.

Given $\alpha:b\to c$ and an object $(c,y)$, consider the morphism

$$
(\alpha,\operatorname{id}_{F(\alpha)y}):(b,F(\alpha)y)\to(c,y).
$$

which lies over $\alpha$. Suppose we have a morphism

$$
(\gamma,\theta):(a,z)\to(c,y)
$$

and a given factorization $\gamma=\alpha\beta$ where $\beta:a\to b$. Since $F$ is contravariant,

$$
F(\gamma)y=F(\beta)F(\alpha)y.
$$

Thus $\theta:z\to F(\gamma)y$ can also be regarded as

$$
\theta:z\to F(\beta)(F(\alpha)y),
$$

and yields a unique morphism

$$
(\beta,\theta):(a,z)\to(b,F(\alpha)y)
$$

over $\beta$. The composition formula identifies its composite with $(\alpha,\operatorname{id})$ as $(\gamma,\theta)$. The equation forces the second component of the factor in the Grothendieck construction, proving uniqueness. Hence the morphism is Cartesian, and there is a Cartesian lift for every $\alpha$ and $(c,y)$. $\square$

A given morphism $(\alpha,\varphi):(b,x)\to(c,y)$ is Cartesian if and only if $\varphi:x\to F(\alpha)y$ is an isomorphism. If $\varphi$ is invertible, then the morphism factors as the vertical isomorphism $(\operatorname{id}_b,\varphi)$ followed by the standard lift; it thus has the same unique factorization property. Conversely, if $(\alpha,\varphi)$ is Cartesian, factor the standard lift through it to obtain $\psi:F(\alpha)y\to x$ with $\varphi\psi=\operatorname{id}_{F(\alpha)y}$. Now factor $(\alpha,\varphi)$ through itself. Both $\psi\varphi$ and $\operatorname{id}_x$ give such a factorization, and uniqueness forces $\psi\varphi=\operatorname{id}_x$.

**Proposition 19.12.** In the ordinary Grothendieck construction $\int_BF$, the morphisms over $\operatorname{id}_b$,

$$
(b,x)\to(b,y)
$$

are precisely the morphisms $x\to y$ in the fiber category $F(b)$.

**Proof.** By Definition 19.A, a morphism is given by

$$
(\alpha:b\to c,\ \varphi:x\to F(\alpha)(y))
$$

If it covers $\operatorname{id}_b$, then $c=b$ and $\alpha=\operatorname{id}_b$. By functoriality, $F(\operatorname{id}_b)=\operatorname{id}_{F(b)}$, so the second component is a morphism of $F(b)$ of the form

$$
\varphi:x\to y.
$$

Conversely, any $\varphi:x\to y$ gives $(\operatorname{id}_b,\varphi)$. $\square$

## 19.4 Transport Functors and Straightening

**Example 19.C (Low-dimensional straightening over $[1]$).** Put $B=[1]$, the category with unique nonidentity arrow $0\to1$. Giving a contravariant functor

$$
F:[1]^{\operatorname{op}}\to\mathbf{Cat},
$$

amounts to giving two categories

$$
\mathcal A=F(0),\qquad \mathcal B=F(1)
$$

and a functor

$$
u=F(0\to1):\mathcal B\to\mathcal A.
$$

The objects of the Grothendieck construction $\int_{[1]}F$ are $(0,a)$ and $(1,b)$, where $a\in\mathcal A$ and $b\in\mathcal B$. Within a fiber, the morphisms are those of $\mathcal A$ or $\mathcal B$. Morphisms between fibers go only from $0$ to $1$.

$$
(0,a)\to(1,b)
$$

They are given by morphisms in $\mathcal A$ of the form

$$
a\to u(b)
$$

The Cartesian lift over $0\to1$ with target $b\in\mathcal B$ is

$$
(0,u b)\xrightarrow{(0\to1,\operatorname{id}_{u b})}(1,b).
$$

The formula also gives a directly computable counterexample. Take $\mathcal B$ to be the one-object terminal category and $\mathcal A$ to be the category with one object $a$ and endomorphism monoid $M=\{1,e\}$, where $e^2=e\ne1$. Write $x=(0,a)$ and $y=(1,b)$ for the objects of the total category and $c_1,c_e$ for its two morphisms from $x$ to $y$. Both lie over $\alpha:0\to1$, and $c_r\circ m=c_{rm}$ for $r,m\in M$. The standard lift is $c_1$.

Taking nerves gives $p:X=N(\int_{[1]}F)\to\Delta^1$. To test $c_e$ by Definition 19.1, take $z=x$. Proposition 18.6 makes all the relevant mapping spaces discrete. Both $\operatorname{Map}_{\Delta^1}(0,0)$ and $\operatorname{Map}_{\Delta^1}(0,1)$ in the base are singletons, so the map under test becomes

$$
M\longrightarrow\{c_1,c_e\},\qquad
1\longmapsto c_e,\quad e\longmapsto c_e.
$$

It follows that $c_1$ cannot factor through $c_e$, while $c_e$ itself has two factorizations. The last horn tests the same equation. Assign vertices $x,x,y$ to $\Lambda^2_2$ and assign its edges $12$ and $02$ to $c_e,c_1$, respectively. The base triangle is $s_0\alpha$ with vertices $0,0,1$. A filler must supply an edge $m$ at $01$ satisfying $c_e\circ m=c_1$. The computation above shows that no such edge exists. If edge $02$ is changed to $c_e$, each of $1$ and $e$ gives a filler. The inner horn in Section 17.7 starts with the two short edges to obtain a composite. This last horn starts with the composite and the last edge and asks for the first edge. [Lurie, Kerodon, §5.1](https://kerodon.net/tag/01T1)

**Definition 19.D.** Let $p:X\to S$ be a Cartesian fibration and $\alpha:s\to t$ an edge of $S$. For $y\in X_t$ choose a Cartesian edge over $\alpha$,

$$
\alpha^*y\to y.
$$

The space of choices of this lift together with its source object is contractible. The lift induces a transport functor

$$
\alpha^*:X_t\to X_s.
$$

To compare two lifts, apply Definition 19.1 to each one with the source of the other as test object, and take the homotopy fiber over $\operatorname{id}_s$ in the base mapping space. The inner fibration condition ensures that this homotopy fiber computes the mapping space within the fiber category. Each factorization gives a fiber morphism from the source of one lift to the source of the other, with a contractible space of choices of the morphism and its compatible triangle. A composite of these fiber morphisms solves the same factorization problem as the identity, so the morphisms are inverse equivalences. [Lurie, Kerodon, §4.6.1](https://kerodon.net/tag/01J4)

The transport functor is called restriction along $\alpha$. For an edge $y\to y'$ in the fiber, postcompose $\alpha^*y\to y$ with that edge to $y'$ and factor through the Cartesian lift of $y'$ to obtain $\alpha^*y\to\alpha^*y'$. The straightening theorem below organizes these factorizations and their higher compatibilities into a contravariant functor.

**Proposition 19.E.** Suppose a $2$-simplex of the base category gives $\alpha:s\to t$, $\beta:t\to u$, and long edge $\gamma:s\to u$. Then there is a natural equivalence

$$
\gamma^*\simeq\alpha^*\beta^*.
$$

**Proof.** For $z\in X_u$, take a Cartesian lift

$$
\beta^*z\to z
$$

over $\beta$ and then a Cartesian lift

$$
\alpha^*\beta^*z\to\beta^*z
$$

over $\alpha$. The inner fibration axiom fills the two edges over the specified base triangle, so the long edge lies over $\gamma$. The pasting of the two mapping-space pullback squares is again a pullback, and hence the long edge is Cartesian. The edge $\gamma^*z\to z$ is another lift of the same base edge. The Cartesian universal property gives a natural equivalence between the two. $\square$

**Example 19.F (Coherence over $[2]$).** Suppose

$$
F:[2]^{op}\to\mathbf{Cat}
$$

gives three categories $\mathcal C_0,\mathcal C_1,\mathcal C_2$ and the restriction functors

$$
u_{01}:\mathcal C_1\to\mathcal C_0,\qquad
u_{12}:\mathcal C_2\to\mathcal C_1,\qquad
u_{02}:\mathcal C_2\to\mathcal C_0,
$$

Then functoriality gives

$$
u_{02}=u_{01}u_{12}.
$$

For $\infty$-categories, the equality becomes a specified equivalence together with higher coherence. Proposition 19.E exhibits this coherence on a $2$-simplex.

**External Theorem 19.7 (Straightening and unstraightening).** For a small $\infty$-category $S$, let $\mathcal{Cat}_\infty$ be the $\infty$-category of small $\infty$-categories in the same universe. There is an equivalence of $\infty$-categories

$$
\operatorname{Fun}(S^{\operatorname{op}},\mathcal{Cat}_\infty)
\simeq
\operatorname{CartFib}(S),
$$

whose right-hand side consists of Cartesian fibrations over $S$ with small fibers and of functors over $S$ preserving Cartesian edges. Dually,

$$
\operatorname{Fun}(S,\mathcal{Cat}_\infty)
\simeq
\operatorname{coCartFib}_{/S}.
$$

The same size conventions apply to both equivalences. [Lurie, HTT, Theorem 3.2.0.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**Remark 19.8.** In ordinary category theory, pseudofunctors $B^{\operatorname{op}}\to\mathbf{Cat}$ are equivalent to Grothendieck fibrations over $B$. Theorem 19.7 is the $\infty$-categorical version.

**External Theorem 19.I.** Under straightening and unstraightening, functors over $S$ between Cartesian fibrations that preserve Cartesian edges correspond to natural transformations

$$
F\to G
$$

where $F,G:S^{op}\to\mathcal{Cat}_\infty$ are the corresponding straightened functors.

## 19.5 Cartesian Sections and Limits

**Definition 19.G.** Let $p:X\to S$ be a Cartesian fibration. A section is a functor satisfying $p\sigma=\operatorname{id}_S$,

$$
\sigma:S\to X.
$$

If $\sigma$ sends every edge of $S$ to a $p$-Cartesian edge, then $\sigma$ is called a Cartesian section. The $\infty$-category of Cartesian sections is denoted by

$$
\operatorname{Sect}^{Cart}_S(X).
$$

**External Theorem 19.H.** If $p:X\to S$ corresponds under straightening to the functor

$$
F:S^{op}\to\mathcal{Cat}_\infty,
$$

then there is a natural equivalence

$$
\operatorname{Sect}^{Cart}_S(X)\simeq\lim_{s\in S^{op}}F(s).
$$

Under the straightening equivalence, a Cartesian section is a natural transformation from the diagram constant at the terminal category to $F$. More generally, for any test category $A$, a functor from $A$ to the category of sections corresponds to a coherent cone from the constant diagram $A$ to $F$. The correspondence is natural in $A$ and gives the stated universal property of the limit.

## 19.6 Fibrations over a Point and Constant Families

**Proposition 19.11 (Base a point).** The map $p:X\to\Delta^0$ is a Cartesian fibration if and only if $X$ is a quasi-category. In that case the degenerate edge at each object supplies the required Cartesian lift.

**Proof.** A map to $\Delta^0$ is an inner fibration if and only if $X$ admits fillers for all inner horns. Over a point, the comparison of Definition 19.1 reduces to $\operatorname{Map}_X(z,x)\to\operatorname{Map}_X(z,y)$. If it is an equivalence for all $z$, take connected components and apply ordinary Yoneda in $hX$ to see that $x\to y$ is an isomorphism. Conversely, postcomposition with an equivalence edge is an equivalence of spaces because postcomposition with a homotopy inverse gives its homotopy inverse. Thus the identity edge of each $y$ gives the required lift. $\square$

**Example 19.13 (A constant ordinary family).** Let $F:B^{op}\to\mathbf{Cat}$ be constant at the category $\mathcal A$ with all restriction functors equal to the identity. Then $\int_BF$ is isomorphic to $B\times\mathcal A$. The Cartesian lift for the projection to $B$ along $\alpha:b\to c$ with target $(c,a)$ is

$$
(b,a)\xrightarrow{(\alpha,\operatorname{id}_a)}(c,a).
$$

An arbitrary section corresponds to a functor $H:B\to\mathcal A$ and has lift $(\alpha,H(\alpha))$ over the base edge $\alpha$. By the discrete version of Definition 19.1, that edge is Cartesian if and only if $H(\alpha)$ is an isomorphism. Cartesian sections therefore correspond to functors sending every morphism of $B$ to an isomorphism.

Take the groupoid $B=\mathcal A=BC_2$ of Chapter 18. Functors correspond to group homomorphisms $C_2\to C_2$, so there are just the identity homomorphism and the one sending every element to $1$. A natural transformation between two such functors is given by a group element conjugating the corresponding homomorphisms. Since $C_2$ is abelian, the two distinct objects admit no natural transformation between them and each has automorphism group $C_2$. The category of sections is therefore $BC_2\amalg BC_2$. Even in this constant diagram, sections can carry nontrivial automorphisms along base edges.

## 19.7 Pointwise Kan Extensions

**Definition 19.9.** Given $K:C\to D$ and $F:C\to E$, a left Kan extension along $K$ consists of $\bar F:D\to E$ and a natural transformation $\eta:F\to\bar F K$. For every $G:D\to E$, precomposition by $K$ followed by composition with $\eta$ must induce an equivalence

$$
\operatorname{Map}_{\operatorname{Fun}(D,E)}(\bar F,G)
\longrightarrow
\operatorname{Map}_{\operatorname{Fun}(C,E)}(F,GK).
$$

If every $F$ has a left Kan extension, these extensions define a left adjoint to precomposition $K^*$. The following theorem computes the extension pointwise.

**External Theorem 19.10.** For $d\in D$, let $K/d=C\times_D D_{/d}$, where $D_{/d}\to D$ takes the source of an arrow into $d$. If the diagram $K/d\to C\xrightarrow{F}E$ has a colimit for each $d$, then the left Kan extension exists and

$$
(\operatorname{Lan}_K F)(d)\simeq
\operatorname{colim}_{K/d}\bigl(F\circ(K/d\to C)\bigr).
$$

In particular, the existence condition holds for small $C,D$ and for $E$ admitting all small colimits. A right Kan extension uses the dual slices and limits. [Lurie, HTT, §4.3.2–§4.3.3](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=301)

## 19.8 The Marked Simplicial-Set Model

When taking replacements in a model structure, we need the Cartesian edges selected by the lifts to be carried along with the total space. A marked simplicial set records these edges as additional data.

**Definition 19.3.** A marked simplicial set is a pair $(X,E)$, where $X$ is a simplicial set and $E\subseteq X_1$ contains all degenerate edges. For a quasi-category $C$, write $C^\natural$ when all equivalence edges are marked, $C^\sharp$ when all edges are marked, and $C^\flat$ when only the degenerate edges are marked.

**External Theorem 19.4.** For a fixed quasi-category $S$, the slice $\mathbf{sSet}^{+}_{/S^\sharp}$ of marked simplicial sets has a Cartesian model structure. Its fibrant objects are Cartesian fibrations $p:X\to S$ with exactly the $p$-Cartesian edges marked. Write $X^\natural_p$ for this marking relative to $p$. [Lurie, HTT, Proposition 3.1.3.7 and Proposition 3.1.4.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**External Theorem 19.6.** For an ordinary Grothendieck fibration $p:E\to B$, mark all the edges of $N(E)$ corresponding to ordinary $p$-Cartesian morphisms. By Example 19.5 and External Theorem 19.4,

$$
N(E)^\natural_{N(p)}\to N(B)^\sharp
$$

is a fibrant object in the Cartesian model structure.

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-19)

<div data-mb-exercise="ct-19-1">

**Exercise 19.1.** Recall the definition of a Cartesian lift in an ordinary Grothendieck fibration.

</div>

<div data-mb-exercise="ct-19-2">

**Exercise 19.2.** Explain why a coCartesian fibration corresponds to a covariant functor $S\to\mathcal{Cat}_\infty$.

</div>

<div data-mb-exercise="ct-19-3">

**Exercise 19.3.** For an ordinary functor $F:B^{\operatorname{op}}\to\mathbf{Cat}$, describe the objects and morphisms of its Grothendieck construction.

</div>

<div data-mb-exercise="ct-19-4">

**Exercise 19.4.** Compare the pointwise formula for Kan extensions in Chapter 6 with External Theorem 19.10.

</div>

<div data-mb-exercise="ct-19-5">

**Exercise 19.5.** Find the horn lifting definition of a Cartesian fibration in HTT and compare it with the mapping-space definition.

</div>

<div data-mb-exercise="ct-19-6">

**Exercise 19.6.** Compare $C^\natural$, $C^\sharp$, and $C^\flat$.

</div>

<div data-mb-exercise="ct-19-7">

**Exercise 19.7.** Explain why marked simplicial sets suit the task of recording Cartesian edges.

</div>

<div data-mb-exercise="ct-19-8">

**Exercise 19.8.** Explain how the unique factorization property of a Cartesian arrow in an ordinary Grothendieck fibration corresponds to the homotopy pullback condition on mapping spaces.

</div>

<div data-mb-exercise="ct-19-9">

**Exercise 19.9.** Verify that the identity morphisms of Definition 19.A are units for composition.

</div>

<div data-mb-exercise="ct-19-10">

**Exercise 19.10.** In Proposition 19.B, suppose $B=[1]$ and $F(0)=\mathcal A,F(1)=\mathcal B,F(0\to1)=u:\mathcal B\to\mathcal A$. Describe the objects, fibers, and morphisms between different fibers of $\int_BF$.

</div>

<div data-mb-exercise="ct-19-11">

**Exercise 19.11.** In Example 19.C, prove that $(0,u b)\to(1,b)$ satisfies the unique factorization property of an ordinary Cartesian arrow.

</div>

<div data-mb-exercise="ct-19-12">

**Exercise 19.12.** For a Cartesian fibration $p:X\to S$, explain why $\alpha^*y$ is unique up to equivalence.

</div>

<div data-mb-exercise="ct-19-13">

**Exercise 19.13.** Prove that a composite of Cartesian arrows in an ordinary Grothendieck fibration is Cartesian.

</div>

<div data-mb-exercise="ct-19-14">

**Exercise 19.14.** For $F:[2]^{op}\to\mathbf{Cat}$, express what $u_{02}=u_{01}u_{12}$ says about an object $x\in\mathcal C_2$.

</div>

<div data-mb-exercise="ct-19-15">

**Exercise 19.15.** For $S=[1]$, use Definition 19.G to describe the data of a Cartesian section.

</div>

<div data-mb-exercise="ct-19-16">

**Exercise 19.16.** Use External Theorem 19.H to explain why descent data can be regarded as Cartesian sections of a Cartesian fibration.

</div>

<div data-mb-exercise="ct-19-17">

**Exercise 19.17.** Prove the converse in Proposition 19.12. A morphism of the fiber category gives a morphism in the Grothendieck construction over an identity.

</div>

<div data-mb-exercise="ct-19-18">

**Exercise 19.18.** For a constant functor $F:B^{op}\to\mathbf{Cat}$, construct the maps on objects and morphisms of $\int_BF\cong B\times\mathcal A$.

</div>

<div data-mb-exercise="ct-19-19">

**Exercise 19.19.** When $S=\Delta^0$, use Theorem 19.H to explain how Cartesian sections relate to the total space itself.

</div>
