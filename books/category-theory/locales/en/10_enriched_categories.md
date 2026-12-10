# Chapter 10 — Enriched Categories, Weighted Limits, and the Enriched Yoneda Lemma

Chapter 9 computed an internal Hom with even and odd degrees. When an element of each of two Hom objects has a degree, we can require the degree of their composite to be the sum. An enriched category expresses this rule as a composition morphism using the tensor product in the base category. Chapter 11 records ordinary naturality equations using an end. Here we use internal Hom to write an equalizer that checks all degrees at once.

Here $\mathcal V$ denotes the base category for enrichment. An enriched category is small if its set of objects is $\mathcal U$-small.

## 10.1 Enriched Categories

**Definition 10.1.** Let $(\mathcal V,\otimes,\mathbb 1)$ be a monoidal category. A category enriched over $\mathcal V$ (a $\mathcal V$-enriched category), denoted by $\mathcal A$, consists of the following data.

1. A class of objects $\operatorname{Ob}(\mathcal A)$.
2. For every $A,B$, a Hom object
   $$
   \mathcal A(A,B)\in\mathcal V.
   $$
3. For every $A,B,C$, a composition morphism
   $$
   \mathcal A(B,C)\otimes\mathcal A(A,B)\to\mathcal A(A,C).
   $$
4. For every $A$, a unit morphism
   $$
   \mathbb 1\to\mathcal A(A,A).
   $$

Write composition as $m_{A,B,C}$ and the unit as $j_A$. Starting from $(\mathcal A(C,D)\otimes\mathcal A(B,C))\otimes\mathcal A(A,B)$, composing the first two factors and then the third agrees with applying the associativity constraint and composing the last two factors first. In symbols,

$$
m_{A,B,D}\circ(m_{B,C,D}\otimes\operatorname{id})
=m_{A,C,D}\circ(\operatorname{id}\otimes m_{A,B,C})\circ\alpha .
$$

Insert $j_B$ to the left of $\mathcal A(A,B)$ and compose. The resulting morphism must equal the left unit constraint $\lambda$. Inserting $j_A$ on the right and composing must give the right unit constraint $\rho$.

**Example 10.2.** When $\mathcal V=\mathbf{Set}$ and $\otimes=\times$, the $\mathcal V$-enriched categories are precisely ordinary categories.

**Example 10.3.** When $\mathcal V=\mathbf{Ab}$ and $\otimes=\otimes_{\mathbb Z}$, a $\mathcal V$-enriched category is a preadditive category. The Hom objects are abelian groups and composition is bilinear.

**Example 10.4.** Take the poset $([0,\infty],\geq)$ as the base category with addition as tensor and $0$ as unit, and with $x+\infty=\infty$. Write a Hom object as $d(A,B)$. A unit morphism exists exactly when $d(A,A)=0$. A composition morphism exists exactly when $d(B,C)+d(A,B)\ge d(A,C)$, the triangle inequality. Since all parallel morphisms are equal, the associativity and unit laws follow whenever the structure morphisms exist. The distances may be asymmetric or infinite, and distinct objects may have zero distance.

Now enrich over the parity-graded sets of [Chapter 9](09_closed_categories_and_day_convolution.md) with convolution $\star$ as tensor product. Construct a category with just one object $*$, denoted by $\mathcal A$. Take its Hom object to be $M$ from Example 9.16, with a single even element $e$ and a single odd element $t$. In $M\star M$ let $(m,n)$ compose to $mn$, where $e$ is the unit and $tt=e$. This multiplication preserves degree because odd plus odd is even. It is the multiplication of the two-element group and is therefore associative. The enriched unit $I\to M$ selects $e$, so the unit laws hold as well.

## 10.2 Enriched Functors

**Definition 10.5.** A $\mathcal V$-enriched functor $F:\mathcal A\to\mathcal B$ consists of an object function $A\mapsto F A$ and Hom morphisms

$$
F_{A,B}:\mathcal A(A,B)\to\mathcal B(F A,F B)
$$

compatible with units and composition.

If $\mathcal V$ is locally small, every enriched category has an underlying ordinary category with Hom sets

$$
\mathcal V(\mathbb 1,\mathcal A(A,B)).
$$

Composition uses $\mathbb1\cong\mathbb1\otimes\mathbb1$, the tensor of the two input morphisms, and enriched composition. The identity is $j_A$. The ordinary associativity and unit laws follow from the enriched laws.

For the one-object enriched category just constructed, $I$ has one even element. Therefore there is only one morphism from $I$ to $M$, the one selecting $e$. The underlying ordinary category has just one identity morphism. The odd element $t$ still appears in the enriched naturality equations.

When $\mathcal V$ is right closed, it enriches over itself using internal Hom. The enriched composition $[Y,Z]\otimes[X,Y]\to[X,Z]$ is the transpose of two successive evaluations, and the unit $\mathbb1\to[X,X]$ is the transpose of the left unit constraint $\mathbb1\otimes X\to X$. Transposing either composite of three internal Homs evaluates them in the same order, proving associativity. If $\mathcal V$ is symmetric, one can also take the enriched opposite $\mathcal A^{\operatorname{op}}$. It exchanges the sources and targets in the Hom objects and uses symmetry to switch the two tensor factors for reversed composition.

## 10.3 Enriched Natural Transformations and Enriched Functor Categories

**Definition 10.6.** Let $\mathcal V$ be a closed symmetric monoidal category in which the products and equalizer below exist. For example, this holds if $\mathcal A$ is small and $\mathcal V$ has small limits. For enriched functors $F,G:\mathcal A\to\mathcal B$, the object of enriched natural transformations is the equalizer

$$
\operatorname{Nat}_{\mathcal V}(F,G)
\longrightarrow
\prod_A\mathcal B(F A,G A)
\rightrightarrows
\prod_{A,B}[\mathcal A(A,B),\mathcal B(F A,G B)].
$$

The two arrows take component $A$ and postcompose with $G_{A,B}$, or take component $B$ and precompose with $F_{A,B}$, respectively. More explicitly, a family $x_A:T\to\mathcal B(F A,G A)$ comes from a morphism into the equalizer if and only if, for each $A,B$, the following composites out of $T\otimes\mathcal A(A,B)$ are equal.

$$
\begin{aligned}
T\otimes\mathcal A(A,B)&\xrightarrow{\;\text{swap}\;}
\mathcal A(A,B)\otimes T
\xrightarrow{G_{A,B}\otimes x_A}
\mathcal B(G A,G B)\otimes\mathcal B(F A,G A)
\xrightarrow{m_{\mathcal B}}\mathcal B(F A,G B),\\
T\otimes\mathcal A(A,B)&\xrightarrow{x_B\otimes F_{A,B}}
\mathcal B(F B,G B)\otimes\mathcal B(F A,F B)
\xrightarrow{m_{\mathcal B}}\mathcal B(F A,G B).
\end{aligned}
$$

This is the compatibility condition for the enriched end $\int_A\mathcal B(F A,G A)$. Taking $T=\mathbb1$ gives the component condition for an enriched natural transformation. Composition of the objects of enriched natural transformations comes from enriched composition at each $A$. For $F,G,H$, use first the compatibility equation for $H$ and the components from $G$ to $H$, then the equation for $G$ and the components from $F$ to $G$. This gives the compatibility equation for $F,H$ for the composite components. The enriched unit components come from the units of $\mathcal B$. After projecting to each component, the composition and unit axioms reduce to those of $\mathcal B$. Thus the enriched functors and these Hom objects form the enriched functor category

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A,\mathcal B).
$$

**Proposition 10.7.** If $\mathcal V=\mathbf{Set}$, Definition 10.6 recovers the ordinary set of natural transformations.

**Proof.** In $\mathbf{Set}$, take a singleton as the test object. The family $x_A$ is then a family of morphisms $FA\to GA$. For every $u\in\mathcal A(A,B)$, compatibility means that $G(u)x_A=x_BF(u)$. This is the same equalizer as the set of natural transformations in Proposition 11.6. $\square$

**Proposition 10.8.** Under the existence hypotheses of Definition 10.6, the Hom object for enriched functors $F,G:\mathcal A^{\operatorname{op}}\to\mathcal V$ is

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(F,G)
=
\int_{B\in\mathcal A^{\operatorname{op}}}[F(B),G(B)].
$$

**Proof.** In the self-enrichment of $\mathcal V$ the Hom objects are internal Homs $[X,Y]$. Substitute these in Definition 10.6. $\square$

## 10.4 Enriched Presheaves and the Enriched Yoneda Lemma

**Definition 10.9.** Let $\mathcal V$ be closed symmetric monoidal with all small limits, and let $\mathcal A$ be a small $\mathcal V$-enriched category. An enriched presheaf on $\mathcal A$ is an enriched functor

$$
\mathcal A^{\operatorname{op}}\to\mathcal V.
$$

The enriched Yoneda embedding sends $A$ to the enriched representable presheaf

$$
\mathcal A(-,A):\mathcal A^{\operatorname{op}}\to\mathcal V.
$$

The presheaf action is the transpose of enriched composition $\mathcal A(B,A)\otimes\mathcal A(C,B)\to\mathcal A(C,A)$. To make these presheaves into an enriched functor, given $A,A'$, for each $B$ transpose the composite

$$
\mathcal A(A,A')\otimes\mathcal A(B,A)\longrightarrow\mathcal A(B,A')
$$

to obtain a component from $\mathcal A(A,A')$ to $[\mathcal A(B,A),\mathcal A(B,A')]$. The family agrees along the two paths in Definition 10.6. Precomposing first by $B$ and then postcomposing by $A$ agrees with performing the two compositions in reverse order by enriched associativity. Thus the family factors through the object of enriched natural transformations and gives the Hom morphism of the Yoneda embedding. Preservation of units and composition can be checked after transposing each component, where it reduces to the enriched unit and associativity laws, respectively.

**Theorem 10.10 (Enriched Yoneda lemma).** For an enriched presheaf $F:\mathcal A^{\operatorname{op}}\to\mathcal V$ there is a natural isomorphism in $\mathcal V$

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(\mathcal A(-,A),F)\cong F(A),
$$

with the left side interpreted as a Hom object in the enriched functor category.

**Proof.** By Proposition 10.8, the left side is the end

$$
\int_{B\in\mathcal A^{\operatorname{op}}}[\mathcal A(B,A),F(B)].
$$

By Definition 10.6, a morphism from an object $X\in\mathcal V$ into this enriched end is given by a compatible family of components. Transposing the components gives

$$
\widetilde\theta_B:X\otimes\mathcal A(B,A)\to F(B).
$$

Write $\rho_{C,B}:F(B)\otimes\mathcal A(C,B)\to F(C)$ for the contravariant action of the enriched presheaf. From $(X\otimes\mathcal A(B,A))\otimes\mathcal A(C,B)$, compatibility requires that applying $\widetilde\theta_B$ and then $\rho_{C,B}$ agree with applying the associativity constraint and $m_{C,B,A}$ and then applying $\widetilde\theta_C$.

On the other hand, a morphism $u:X\to F(A)$ gives, by the action of the enriched presheaf $F$, the composite

$$
X\otimes\mathcal A(B,A)
\xrightarrow{u\otimes\operatorname{id}}
F(A)\otimes\mathcal A(B,A)
\longrightarrow F(B),
$$

The last arrow is $\rho_{B,A}$. The family satisfies the compatibility condition because the enriched functor $F$ preserves composition.

Conversely, given a compatible family $\widetilde\theta_B$, take $B=A$ and compose with the unit $\mathbb1\to\mathcal A(A,A)$ to obtain

$$
X\cong X\otimes\mathbb1
\to X\otimes\mathcal A(A,A)
\xrightarrow{\widetilde\theta_A}F(A).
$$

The constructions are inverse. For the family constructed from $u:X\to F(A)$, composing with the unit at $B=A$ recovers $u$ by the enriched functor unit law. For the other direction, apply compatibility to $\mathcal A(B,A)$, inserting the unit of the representable presheaf at $A$, namely $j_A$. On the side that uses the representable action first, composing $\mathcal A(A,A)\otimes\mathcal A(B,A)\to\mathcal A(B,A)$ with $j_A$ gives the identity, so this side gives $\widetilde\theta_B$. On the other side, first restrict $\widetilde\theta_A$ along $j_A$ to obtain $u$ and then apply the contravariant action of $F$. Thus each $\widetilde\theta_B$ is recovered. Hence for every $X$ there is a natural bijection

$$
\mathcal V\left(X,\int_B[\mathcal A(B,A),F(B)]\right)
\cong
\mathcal V(X,F(A)).
$$

By the ordinary Yoneda lemma in $\mathcal V$, this gives the required isomorphism. It is enriched natural in $F$ because postcomposition commutes with evaluation at the unit. Contravariant enriched naturality in $A$ can be checked on the enriched Hom object $\mathcal A(A,A')$. Precompose the component $A'$ with the corresponding morphism of representable presheaves, then evaluate at the unit at $A$. The result agrees with evaluating at the unit at $A'$ and then applying the contravariant action of $F$. This is precisely the compatibility equation in Definition 10.6. $\square$

## 10.5 Weighted Limits

**Definition 10.11.** Suppose $\mathcal V$ is closed symmetric monoidal and that the required Hom objects of the enriched functor categories exist. For example, take a small enriched category $\mathcal J$ and suppose $\mathcal V$ has small limits. For an enriched diagram $D:\mathcal J\to\mathcal A$ and a weight $W:\mathcal J\to\mathcal V$, a weighted limit of $D$ with weight $W$ is an object $\{W,D\}\in\mathcal A$ with, for every $A\in\mathcal A$, an isomorphism enriched natural in $A$

$$
\mathcal A(A,\{W,D\})
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J,\mathcal V)(W,\mathcal A(A,D-)).
$$

A weighted colimit uses a contravariant weight $W:\mathcal J^{\operatorname{op}}\to\mathcal V$. Its universal property is an isomorphism enriched natural in $A$.

$$
\mathcal A(W\star D,A)
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J^{\operatorname{op}},\mathcal V)(W,\mathcal A(D-,A)).
$$

**Remark 10.12.** When $\mathcal V=\mathbf{Set}$, the constant singleton weight gives ordinary conical limits and colimits. For limits, a natural transformation from the constant singleton functor to $\mathcal A(A,D-)$ is a compatible family of projections from $A$.

## 10.6 Enriched Full Faithfulness, Tensors, and Existence

**Example 10.13 (One-object enriched categories).** A one-object $\mathcal V$-enriched category is equivalent to an algebra object of $\mathcal V$. If its sole object is $*$, the Hom object $M=\mathcal A(*,*)$ has composition

$$
M\otimes M\to M
$$

and unit $\mathbb1\to M$. The enriched associativity and unit laws are the algebra object axioms. The Hom morphism of an enriched functor between one-object enriched categories must preserve these two structures, so it is a morphism of algebra objects.

**Example 10.14 (Enriched functors between metric spaces).** Over $\mathcal V=([0,\infty],\ge,+,0)$, an enriched functor $F:X\to Y$ is a nonexpansive map. Indeed, the Hom morphism

$$
d_X(x,x')\to d_Y(Fx,Fx')
$$

exists in the poset $([0,\infty],\ge)$ if and only if

$$
d_Y(Fx,Fx')\le d_X(x,x').
$$

Thus an enriched functor does not increase distances.

**Definition 10.15.** An enriched functor $F:\mathcal A\to\mathcal B$ is enriched fully faithful if for every $A,A'\in\mathcal A$ the Hom morphism

$$
\mathcal A(A,A')\to\mathcal B(FA,FA')
$$

is an isomorphism in $\mathcal V$. If the underlying ordinary functor is essentially surjective, we call $F$ essentially surjective in the ordinary sense.

**Proposition 10.16 (Full faithfulness of the enriched Yoneda embedding).** Under the hypotheses of Theorem 10.10, the enriched Yoneda embedding

$$
y:\mathcal A\to\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V),
\qquad
A\mapsto\mathcal A(-,A)
$$

is enriched fully faithful.

**Proof.** For each $A,B$, take $F=\mathcal A(-,B)$ in Theorem 10.10 to obtain

$$
\operatorname{Fun}_{\mathcal V}(\mathcal A^{\operatorname{op}},\mathcal V)(\mathcal A(-,A),\mathcal A(-,B))
\cong
\mathcal A(A,B).
$$

The inverse isomorphism sends $\mathcal A(A,B)$ to the family induced at each object by enriched composition $\mathcal A(A,B)\otimes\mathcal A(C,A)\to\mathcal A(C,B)$. This is precisely the Hom morphism of the Yoneda embedding. Thus the embedding is enriched fully faithful. $\square$

**Definition 10.17.** Over the closed symmetric monoidal base of Definition 10.11, given $V\in\mathcal V$ and $A\in\mathcal A$, an object $V\odot A\in\mathcal A$ is called a tensor of $A$ by $V$ if for every $B$ there is an isomorphism enriched natural in $B$

$$
\mathcal A(V\odot A,B)\cong [V,\mathcal A(A,B)].
$$

An object $A^V\in\mathcal A$ is called a cotensor of $A$ by $V$ if for every $B$ there is an isomorphism enriched natural in $B$

$$
\mathcal A(B,A^V)\cong [V,\mathcal A(B,A)].
$$

**Proposition 10.18 (Weights on the unit enriched category).** Let $\mathcal J$ be the one-object unit enriched category. Let the weight be given by an object $W\in\mathcal V$ and the diagram $D:\mathcal J\to\mathcal A$ by an object $A\in\mathcal A$. If the corresponding tensor and cotensor exist, then

$$
W\star D\cong W\odot A,\qquad
\{W,D\}\cong A^W.
$$

**Proof.** The definition of a weighted colimit gives

$$
\mathcal A(W\star D,B)
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J^{\operatorname{op}},\mathcal V)(W,\mathcal A(A,B)).
$$

In this case the Hom object of the one-object enriched functor category is the internal Hom $[W,\mathcal A(A,B)]$. Thus the right side expresses the universal property of the tensor $W\odot A$. Similarly, for the weighted limit,

$$
\mathcal A(B,\{W,D\})
\cong
[W,\mathcal A(B,A)],
$$

which is precisely the universal property of the cotensor $A^W$. $\square$

For example, when $\mathcal A=\mathcal V$ is enriched over itself using internal Hom, Proposition 9.12 gives $W\odot A\cong W\otimes A$ and, after using symmetry to identify $B\otimes W$ with $W\otimes B$, also gives $A^W\cong[W,A]$. In the parity-graded $\mathcal V$, for the weight $\Pi=y(1)$ both convolution $\Pi\star A$ and internal Hom $[\Pi,A]$ switch the two degrees of $A$. Compute the former by degreewise convolution and the latter by the degreewise formula in Proposition 9.17.

**Example 10.19 (An existence boundary).** Give $\mathcal V=\mathbf{FinSet}$ its Cartesian monoidal structure and let $\mathcal A$ be a countably infinite discrete category, regarded as a $\mathbf{FinSet}$-enriched category. Take two constant enriched functors into $\mathbf{FinSet}$, one at a singleton and one at a two-element set. At each object there are two choices of natural transformation component, independent of the choices at other objects, giving infinitely many enriched natural transformations. If the Hom object of the enriched functor category existed, morphisms into it from a singleton would give these transformations. A finite set permits only finitely many such morphisms, so the Hom object does not exist.

## 10.7 An Enriched Yoneda Computation in Parity-Graded Sets

**Example 10.20.** Return to the one-object enriched category $\mathcal A$ of Section 10.1, whose Hom object is $M$ with multiplication satisfying $tt=e$. An enriched presheaf $F$ consists of a graded set $R=F(*)$ and a right action $R\star M\to R$. This action is the transpose of the enriched functor's action on internal Hom, and the enriched functor axioms become $x\cdot e=x$ and $(x\cdot m)\cdot n=x\cdot(mn)$. The representable presheaf $y(*)$ takes the value $M$ and has its own multiplication as right action.

Take $R_i=\{r_i,s_i\}$, with $t$ sending $r_i$ to $r_{i+1}$ and $s_i$ to $s_{i+1}$ and with $e$ fixing every element. The action preserves total degree and applying $t$ twice gives the original element, so it defines an enriched presheaf.

By Proposition 9.17, an element of the internal Hom $[M,R]_d$ is a pair of images $(f(e),f(t))$ in $R_d$ and $R_{d+1}$, respectively. Take as test object a singleton graded set concentrated at degree $d$. At this degree, enriched naturality in Definition 10.6 requires

$$
f(mn)=f(m)\cdot n .
$$

Taking $m=e,n=t$ gives $f(t)=f(e)\cdot t$. Conversely, take any $x\in R_d$ and define $f(m)=x\cdot m$. Associativity of the right action ensures that this $f$ satisfies the equation. Thus the permitted components in the two degrees are

$$
\begin{array}{c|c}
\text{Degree}&\text{Admissible }(f(e),f(t))\\
0 & (r_0,r_1),\ (s_0,s_1)\\
1 & (r_1,r_0),\ (s_1,s_0).
\end{array}
$$

The internal Hom originally has four candidate image pairs in each degree, of which enriched naturality selects two. Taking $f(e)$ gives $\operatorname{Nat}_{\mathcal V}(y(*),F)\cong R$ degree by degree. This computes the isomorphism of Theorem 10.10 in this example.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-10)

<div data-mb-exercise="ct-10-1">

**Exercise 10.1.** Prove that composition in a $\mathbf{Ab}$-enriched category is bilinear.

</div>

<div data-mb-exercise="ct-10-2">

**Exercise 10.2.** Express a preorder as a $\mathbf{2}$-enriched category, where $\mathbf{2}=\{0<1\}$.

</div>

<div data-mb-exercise="ct-10-3">

**Exercise 10.3.** For $\mathcal V=\mathbf{Cat}$, describe the relationship between $\mathcal V$-enriched categories and 2-categories.

</div>

<div data-mb-exercise="ct-10-4">

**Exercise 10.4.** When $\mathcal V=\mathbf{Set}$, explain how the constant singleton weight recovers the ordinary limit. Next take indexing category $\mathcal J=*$ and two-element weight $W(*)=\{0,1\}$. If the diagram has value $B$ and $B\times B$ exists, compute $\{W,D\}$.

</div>

<div data-mb-exercise="ct-10-5">

**Exercise 10.5.** In Example 10.20 keep each $R_i$ and the action of $e$, but let $t$ send $r_i$ to $s_{i+1}$ and $s_i$ to $r_{i+1}$. Verify that this still gives an enriched presheaf, and list the permitted image pairs for $\operatorname{Nat}_{\mathcal V}(y(*),F)$ in each of the two degrees, using the notation $(f(e),f(t))$.

</div>

<div data-mb-exercise="ct-10-6">

**Exercise 10.6.** When $\mathcal V=\mathbf{Ab}$, state Theorem 10.10 as the additive Yoneda lemma for preadditive categories.

</div>

<div data-mb-exercise="ct-10-7">

**Exercise 10.7.** Explain why the proof of Theorem 10.10 uses a closed structure.

</div>

<div data-mb-exercise="ct-10-8">

**Exercise 10.8.** Show that one-object $\mathcal V$-enriched categories are equivalent to algebra objects in $\mathcal V$.

</div>

<div data-mb-exercise="ct-10-9">

**Exercise 10.9.** Use Theorem 10.10 to show that the enriched Yoneda embedding is enriched fully faithful.

</div>

<div data-mb-exercise="ct-10-10">

**Exercise 10.10.** Over $\mathcal V=([0,\infty],\ge,+,0)$, show that existence of composition morphisms is equivalent to the triangle inequality, and check that enriched functors are precisely nonexpansive maps.

</div>

<div data-mb-exercise="ct-10-11">

**Exercise 10.11.** Expand the proof of the weighted limit part of Proposition 10.18.

</div>

<div data-mb-exercise="ct-10-12">

**Exercise 10.12.** Explain why if $\mathcal V$ lacks infinite products, a Hom object of the enriched functor category between small enriched categories can fail to exist.

</div>
