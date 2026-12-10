# Chapter 24 — Profunctors, Cauchy Completion, and Correspondences

Every functor $F:\mathcal C\to\mathcal D$ gives a set $\mathcal D(Fc,d)$ contravariantly in $c$ and covariantly in $d$. Given only such sets and their functorial actions, when can we recover a functor $F$? First we compose bifunctors by coends. Then, starting with the smallest nonempty source category, we prove that the generalized points with right adjoints are precisely the retracts of representable functors. Chapter 56 gives the constructions of idempotent splittings and the Karoubi envelope. [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md)

## 24.1 Profunctor

**Definition 24.1.** Let $\mathcal C,\mathcal D$ be small categories. A profunctor from $\mathcal C$ to $\mathcal D$ is a functor

$$
P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
$$

written

$$
P:\mathcal C\nrightarrow\mathcal D.
$$

For $c\in\mathcal C,d\in\mathcal D$, the set $P(c,d)$ can be viewed as the set of generalized morphisms from $c$ to $d$.

**Example 24.2.** Any functor $F:\mathcal C\to\mathcal D$ gives two profunctors,

$$
F_*:\mathcal C\nrightarrow\mathcal D,\qquad
F_*(c,d)=\mathcal D(Fc,d),
$$

and

$$
F^*:\mathcal D\nrightarrow\mathcal C,\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

called the companion and conjoint of $F$, respectively.

**Definition 24.3.** The identity profunctor is the Hom bifunctor

$$
\operatorname{id}_{\mathcal C}(c,c')=\mathcal C(c,c').
$$

## 24.2 Coend Composition

**Definition 24.4.** Given

$$
P:\mathcal C\nrightarrow\mathcal D,\qquad
Q:\mathcal D\nrightarrow\mathcal E,
$$

define the composite $Q\circ P:\mathcal C\nrightarrow\mathcal E$ by the coend

$$
(Q\circ P)(c,e)=
\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
$$

Its elements may be written as classes $[p,q]$ with $p\in P(c,d)$ and $q\in Q(d,e)$, modulo the balancing relations for the action of morphisms in $\mathcal D$.

**Proposition 24.5.** Identity profunctors are units for coend composition.

$$
P\circ\operatorname{id}_{\mathcal C}\cong P,\qquad
\operatorname{id}_{\mathcal D}\circ P\cong P.
$$

**Proof.** The first formula evaluated at $(c,d)$ is

$$
\int^{c'\in\mathcal C}\mathcal C(c,c')\times P(c',d).
$$

By co-Yoneda, this coend is naturally isomorphic to $P(c,d)$. Similarly, the second formula gives

$$
\int^{d'\in\mathcal D}P(c,d')\times\mathcal D(d',d)\cong P(c,d).
$$

Naturality follows from the naturality of the co-Yoneda isomorphisms. $\square$

**External Theorem 24.6.** Small categories, profunctors, and natural transformations of profunctors form a bicategory $\mathbf{Prof}$. Horizontal composition is the coend of Definition 24.4. Associativity comes from Fubini for coends and associativity of Cartesian products.

## 24.3 Functors as Representable Profunctors

**Proposition 24.7.** For a functor $F:\mathcal C\to\mathcal D$, the profunctors $F_*$ and $F^*$ form an adjunction in $\mathbf{Prof}$,

$$
F_*\dashv F^*.
$$

**Proof.** The unit is the transformation of profunctors

$$
\mathcal C(c,c')\to
(F^*\circ F_*)(c,c')
=
\int^{d\in\mathcal D}\mathcal D(Fc,d)\times\mathcal D(d,Fc').
$$

By co-Yoneda, the right-hand side is isomorphic to $\mathcal D(Fc,Fc')$, and the unit is the map on Hom sets induced by $F$. The counit is

$$
(F_*\circ F^*)(d,d')
=
\int^{c\in\mathcal C}\mathcal D(d,Fc)\times\mathcal D(Fc,d')
\to
\mathcal D(d,d'),
$$

and composes $d\to Fc$ with $Fc\to d'$. The triangle identities reduce to the identity laws for ordinary composition via the unit isomorphisms of co-Yoneda. $\square$

**Corollary 24.8.** If $F$ is fully faithful, then the unit $\operatorname{id}_{\mathcal C}\to F^*F_*$ is an isomorphism.

**Proof.** The component at $(c,c')$ is

$$
\mathcal C(c,c')\to\mathcal D(Fc,Fc'),
$$

This is the map on Hom sets induced by $F$. Full faithfulness makes it a bijection. $\square$

## 24.4 Cauchy Completion and Idempotent Splitting

**Definition 24.9.** An ordinary category in which every idempotent splits is called idempotent complete or Cauchy complete. Definition 56.2 gives the data of an idempotent splitting.

**Definition 24.10.** Use the Karoubi envelope from Chapter 56 as the Cauchy completion of $\mathcal C$. By Definition 56.4, its objects are $(X,e)$ where $e:X\to X$ is idempotent. A morphism from $(X,e)$ to $(Y,f)$ is a morphism $u:X\to Y$ satisfying $u=fu=ue$.

**Proposition 24.11.** $\operatorname{Kar}(\mathcal C)$ is idempotent complete. For every idempotent-complete category $\mathcal D$, precomposition along the fully faithful embedding $i:X\mapsto(X,\operatorname{id}_X)$ gives the following equivalence of categories.

$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\xrightarrow{\ \simeq\ }
\operatorname{Fun}(\mathcal C,\mathcal D)
$$

**Proof.** Idempotent completeness, full faithfulness of the embedding, and equivalence of the functor categories are Propositions 56.5, 56.6, and 56.13, respectively. $\square$

**Proposition 24.12 (Generalized points with right adjoints).** Let $\mathcal C$ be a small category and $\mathbf 1$ the terminal category. View $P:\mathcal C\to\mathbf{Set}$ as a profunctor $\mathbf 1\nrightarrow\mathcal C$. Then $P$ has a right adjoint if and only if it is a retract of a covariant representable $\mathcal C(c,-)$ in the functor category.

**Proof.** Suppose $P\dashv Q$, where $Q$ corresponds to a contravariant functor $\mathcal C^{\operatorname{op}}\to\mathbf{Set}$. The unit picks an element of the coend $\int^{c\in\mathcal C}P(c)\times Q(c)$. Choose a representative $(c,p,q)$. The components of the counit are

$$
\varepsilon_{x,y}:Q(x)\times P(y)\longrightarrow \mathcal C(x,y).
$$

This gives natural transformations $s:P\to\mathcal C(c,-)$ and $r:\mathcal C(c,-)\to P$ with $s_y(u)=\varepsilon_{c,y}(q,u)$ and $r_y(f)=P(f)(p)$. The triangle identity for $P$ says that taking $u$ to $P(\varepsilon_{c,y}(q,u))(p)$ returns $u$, hence $rs=\operatorname{id}_P$.

Conversely, suppose $rs=\operatorname{id}_P$. Covariant Yoneda gives $e:c\to c$ such that $sr$ is the idempotent natural transformation given by precomposition with $e$. The map $s$ identifies $P(y)$ with the fixed-point set $\{f:c\to y\mid fe=f\}$. Take

$$
Q(x)=\{g:x\to c\mid eg=g\}.
$$

Take the class of $(c,e,e)$ as the unit and $(g,f)\mapsto fg$ as the counit. The triangle composite on $P(y)$ sends $f$ to $fe=f$. On $Q(x)$ it sends $g$ to $eg=g$. Hence $P\dashv Q$. $\square$

**Corollary 24.21.** The category $\mathcal C$ is idempotent complete if and only if every $P:\mathbf 1\nrightarrow\mathcal C$ admitting a right adjoint is representable. For $e$ from Proposition 24.12, passage to the Karoubi envelope gives a natural identification

$$
P(y)\cong\operatorname{Kar}(\mathcal C)((c,e),i(y)).
$$

**Proof.** If $e=jp$ and $pj=\operatorname{id}_d$ with $j:d\to c$ and $p:c\to d$, then $f\mapsto fj$ and $g\mapsto gp$ give $P(y)\cong\mathcal C(d,y)$. Conversely, if $P$ is represented by $d$, apply covariant Yoneda to $r,s$ to obtain $j,p$ satisfying the same splitting equations. Each $e$ determines a $P$ as in Proposition 24.12, so representability detects whether each idempotent splits. The last formula follows from Definition 24.10 because the morphisms into $i(y)$ satisfy exactly $fe=f$. $\square$

**Example 24.22.** Take the one-object category $\mathcal C$ from Example 19.C, with object denoted by $c$ and endomorphism monoid $\{1,e\}$ where $e^2=e\ne1$. The idempotent $e$ cannot split because the only product of two elements equal to $1$ is $1\cdot1$. The corresponding $P(c)=\{e\}$ has a right adjoint. The unique representable $\mathcal C(c,-)$ has two elements at $c$, so $P$ is nonrepresentable. In $\operatorname{Kar}(\mathcal C)$ the new object $(c,e)$ represents this generalized point. [Kelly–Schmitt, §6](https://tac.mta.ca/tac/volumes/14/17/14-17abs.html)

## 24.5 Profunctors and Weighted Colimits

**Definition 24.13.** Let $W:\mathcal J^{op}\to\mathbf{Set}$ be a weight and $D:\mathcal J\to\mathcal C$ a diagram. If there is an object $W\star D\in\mathcal C$ with an isomorphism natural in every $X\in\mathcal C$,

$$
\mathcal C(W\star D,X)
\cong
\operatorname{Nat}(W,\mathcal C(D-,X)),
$$

then $W\star D$ is the weighted colimit.

**Proposition 24.14.** In $\mathbf{Set}$, a coend represents the weighted colimit.

$$
W\star D\cong\int^{j\in\mathcal J}W(j)\times D(j).
$$

**Proof.** For any set $X$,

$$
\mathbf{Set}\left(\int^{j}W(j)\times D(j),X\right)
\cong
\int_j\mathbf{Set}(W(j)\times D(j),X).
$$

Cartesian closedness gives

$$
\mathbf{Set}(W(j)\times D(j),X)
\cong
\mathbf{Set}(W(j),\mathbf{Set}(D(j),X)).
$$

The naturality condition in the end is exactly naturality of a transformation from $W$ to $\mathbf{Set}(D-,X)$, so we obtain

$$
\mathbf{Set}\left(\int^{j}W(j)\times D(j),X\right)
\cong
\operatorname{Nat}(W,\mathbf{Set}(D-,X)).
$$

Representability gives the conclusion. $\square$

## 24.6 $\infty$-correspondences

**Definition 24.15.** A space-valued profunctor between small $\infty$-categories $C,D$ is a functor

$$
C^{op}\times D\to\mathcal S.
$$

Equivalently, view it as a contravariant space-valued functor on $C\times D^{op}$. Under straightening in Chapter 19 it corresponds to a right fibration

$$
M\longrightarrow C\times D^{op}.
$$

A right fibration is a Cartesian fibration whose fibers are $\infty$-groupoids. Here its fiber over $(c,d)$ is $P(c,d)$. The map from the total space to the base and the fibration condition encode the action in both variables.

**External Theorem 24.16.** Small $\infty$-categories, space-valued profunctors

$$
C^{op}\times D\to\mathcal S
$$

and natural transformations form an $(\infty,2)$-category $\operatorname{Corr}$. Composition is given by a homotopy coend.

$$
(Q\circ P)(c,e)\simeq
\int^{d\in D}P(c,d)\times Q(d,e).
$$

This coend is computed in spaces. Even when each entry is discrete, the composite can have a nondiscrete homotopy type. For the bar construction of Example 22.AB with a point carrying a trivial action at each end, the homotopy coend over the one-object groupoid $BC_2$ is the classifying space of that groupoid. Chapter 25 places this horizontal composition in a setting that also has vertical functors. [Ruit, Formal category theory in $\infty$-equipments I, §3–5](https://arxiv.org/abs/2308.03583)

## 24.7 Representable Profunctors, Relations, and Boundary Cases

**Definition 24.17.** A profunctor $P:\mathcal C\nrightarrow\mathcal D$ is right representable if there exist a functor $F:\mathcal C\to\mathcal D$ and a natural isomorphism

$$
P(c,d)\cong\mathcal D(Fc,d).
$$

It is left representable if there exist a functor $G:\mathcal D\to\mathcal C$ and a natural isomorphism

$$
P(c,d)\cong\mathcal C(c,Gd).
$$

**Proposition 24.18.** If $P$ is both right representable as $F_*$ and left representable as $G^*$, then $F\dashv G$.

**Proof.** The two representations give a natural isomorphism

$$
\mathcal D(Fc,d)\cong P(c,d)\cong\mathcal C(c,Gd).
$$

Natural in $c,d$, this is precisely the Hom-set characterization of $F\dashv G$. $\square$

**Example 24.19 (Discrete categories).** If $\mathcal C,\mathcal D$ are discrete categories, a profunctor

$$
P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}
$$

simply specifies a set $P(c,d)$ for each pair of objects $(c,d)$. If every $P(c,d)$ has at most one element, it is equivalent to a binary relation from $\operatorname{Ob}\mathcal C$ to $\operatorname{Ob}\mathcal D$. With a discrete middle category, the coend is the disjoint union of the sets $P(c,d)\times Q(d,e)$. Taking whether the result is nonempty gives relational composition.

$$
(Q\circ P)(c,e)\ne\varnothing
\quad\Longleftrightarrow\quad
\exists d,\ P(c,d)\ne\varnothing,\ Q(d,e)\ne\varnothing.
$$

Set-valued composition retains the middle objects. For example, let the end categories each have one object and the middle category have two, with every specified set a singleton. The composite then has two elements.

**Proposition 24.20.** A functor $F:\mathcal C\to\mathcal D$ is fully faithful if and only if the unit of the profunctor adjunction $F_*\dashv F^*$,

$$
\operatorname{id}_{\mathcal C}\to F^*F_*
$$

is an isomorphism.

**Proof.** Corollary 24.8 identifies the components of the unit as the maps on Hom sets induced by $F$. If the unit is invertible, these maps are bijections, making $F$ fully faithful. $\square$

The next chapter replaces sets by the base of enriched categories and asks how the colimits needed for composition and the adjunction data vary across squares.

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-24)

<div data-mb-exercise="ct-24-1">

**Exercise 24.1.** Given a functor $F:\mathcal C\to\mathcal D$, define $F_*$ and $F^*$.

</div>

<div data-mb-exercise="ct-24-2">

**Exercise 24.2.** For profunctors $P,Q$, give the coend formula for $(Q\circ P)(c,e)$.

</div>

<div data-mb-exercise="ct-24-3">

**Exercise 24.3.** Use co-Yoneda to prove $\operatorname{id}_{\mathcal D}\circ P\cong P$.

</div>

<div data-mb-exercise="ct-24-4">

**Exercise 24.4.** Explain how the counit of Proposition 24.7 comes from composition in $\mathcal D$.

</div>

<div data-mb-exercise="ct-24-5">

**Exercise 24.5.** In finite sets, take $c=\{0,1,2\}$ and the idempotent with $e(0)=e(1)=0$ and $e(2)=2$. Find a finite set $d$ representing the functor $Y\mapsto\{f:c\to Y\mid fe=f\}$ and give the natural bijection.

</div>

<div data-mb-exercise="ct-24-6">

**Exercise 24.6.** Verify that the morphism condition $u=fu=ue$ in $\operatorname{Kar}(\mathcal C)$ is closed under composition.

</div>

<div data-mb-exercise="ct-24-7">

**Exercise 24.7.** If $\mathcal C$ is already idempotent complete, explain why $\mathcal C\to\operatorname{Kar}(\mathcal C)$ is an equivalence.

</div>

<div data-mb-exercise="ct-24-8">

**Exercise 24.8.** In $\mathbf{Set}$, express an ordinary colimit as a weighted colimit.

</div>

<div data-mb-exercise="ct-24-9">

**Exercise 24.9.** Compare the profunctor $C^{op}\times D\to\mathbf{Set}$ with the $\infty$-correspondence $C^{op}\times D\to\mathcal S$.

</div>

<div data-mb-exercise="ct-24-10">

**Exercise 24.10.** Explain how composition of bimodules in Morita theory is a higher algebra analogue of coend composition of profunctors.

</div>

<div data-mb-exercise="ct-24-11">

**Exercise 24.11.** Prove Proposition 24.18.

</div>

<div data-mb-exercise="ct-24-12">

**Exercise 24.12.** For discrete categories, verify how coend composition of profunctors gives relational composition.

</div>

<div data-mb-exercise="ct-24-13">

**Exercise 24.13.** Use Proposition 24.20 to recover the Hom-set characterization of a fully faithful functor.

</div>
