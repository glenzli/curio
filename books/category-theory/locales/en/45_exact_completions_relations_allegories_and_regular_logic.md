# Chapter 45 — Exact Completions, Relations, Allegories, and Regular Logic

Chapter 41 uses images to interpret existential quantification. Here images eliminate the middle variable in a composite of relations, and we ask when an internal equivalence relation comes from a quotient. The universal property of a free completion depends on whether the input functors must preserve existing images. Start with composition of relations in sets, then identify the pullback that finds compatible inputs and the image that eliminates the middle variable in a regular category.

## 45.1 Internal relations and composition

**Definition 45.1.** Let $\mathcal C$ have finite limits. A relation between objects $X,Y$ is a subobject of the product $X\times Y$

$$
R\hookrightarrow X\times Y.
$$

and is denoted $R:X\nrightarrow Y$.

**Definition 45.2.** If $\mathcal C$ is regular, the composite $S\circ R:X\nrightarrow Z$ of relations $R:X\nrightarrow Y$ and $S:Y\nrightarrow Z$ is the subobject

$$
\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr)\hookrightarrow X\times Z
$$

with all projections taken from $X\times Y\times Z$.

**Proposition 45.3.** In $\mathbf{Set}$, this is ordinary relational composition.

**Proof.** Pull back $R\subseteq X\times Y$ and $S\subseteq Y\times Z$ to $X\times Y\times Z$ and intersect. The result consists of triples $(x,y,z)$ with $xRy$ and $ySz$. Taking the image along $\pi_{XZ}$ is existential quantification, giving pairs $(x,z)$ for which some $y$ satisfies $xRy$ and $ySz$. This is ordinary relational composition. $\square$

Take $R=\{(a,0),(b,0),(c,1)\}$, the graph of the function in Chapter 41, and $S=\{(0,u),(1,v),(1,w)\}$. The conjunction leaves the four triples $(a,0,u),(b,0,u),(c,1,v),(c,1,w)$. Projecting away the middle coordinate gives $S\circ R=\{(a,u),(b,u),(c,v),(c,w)\}$.

## 45.2 Functions as relations

**Definition 45.4.** The graph relation $\Gamma_f:X\nrightarrow Y$ of a map $f:X\to Y$ is the monomorphism

$$
X\xrightarrow{(\operatorname{id}_X,f)}X\times Y.
$$

**Proposition 45.5.** In a regular category, maps $f:X\to Y$ and $g:Y\to Z$ satisfy

$$
\Gamma_g\circ\Gamma_f=\Gamma_{gf}.
$$

**Proof.** The fiber product of the two graphs is formed along $f:X\to Y$ and $\operatorname{id}_Y:Y\to Y$, so it is represented by $X$. The map to $X\times Z$ is $(\operatorname{id}_X,gf)$, a monomorphism whose image is $\Gamma_{gf}$. $\square$

**Proposition 45.6.** For any $X$, $\Gamma_{\operatorname{id}_X}$ is the identity relation given by the diagonal $\Delta_X:X\to X\times X$. Moreover, any relation $R$ satisfies $(R^\circ)^\circ=R$.

**Proof.** By definition, $\Gamma_{\operatorname{id}_X}$ is

$$
X\xrightarrow{(\operatorname{id}_X,\operatorname{id}_X)}X\times X,
$$

the diagonal subobject, which is the identity relation. For $R\hookrightarrow X\times Y$, its converse $R^\circ$ is the subobject obtained by the symmetry $X\times Y\cong Y\times X$. The symmetry is involutive, so taking the converse again recovers $R\hookrightarrow X\times Y$. $\square$

**Proposition 45.7.** In a regular category, relational composition has the diagonal as unit and is associative. Moreover, if $R\le R'$ and $S\le S'$, then $S\circ R\le S'\circ R'$.

**Proof.** The unit laws come from

$$
\exists x'\,(x=x'\wedge R(x',y))\;\Longleftrightarrow\;R(x,y)
$$

and the analogous right-hand formula. Categorically, this takes a pullback along the diagonal followed by its image. The universal property of pullback and uniqueness of images identify the resulting subobject with $R$.

For $T:Z\nrightarrow W$, both associations give the image of $R\times_Y S\times_Z T\to X\times W$. For example, in forming $S\circ R$, the map $R\times_Y S\to S\circ R$ is a regular epimorphism. It remains so after pullback along $T$ over $Z$. Thus composing $S\circ R$ with $T$ gives the same final image. The argument for forming $T\circ S$ first is the same. Both associations interpret the same formula

$$
\exists y\,\exists z\,(R(x,y)\wedge S(y,z)\wedge T(z,w)).
$$

Monotonicity follows because pullback, finite intersection, and image all preserve subobject order. $\square$

## 45.3 Regular completion

**Definition 45.8.** The regular completion of a finitely complete category $\mathcal C$ is a regular category $\mathcal C_{\mathrm{reg}}$ with a finite-limit-preserving functor

$$
i:\mathcal C\to\mathcal C_{\mathrm{reg}}
$$

such that for any regular category $\mathcal R$, precomposition induces an equivalence

$$
\operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal R)\simeq\operatorname{Lex}(\mathcal C,\mathcal R),
$$

where the objects of $\operatorname{Lex}$ preserve finite limits, the objects of $\operatorname{Reg}$ also preserve regular epimorphisms, and the arrows in both are natural transformations.

**External Theorem 45.9.** Every small finitely complete category has a regular completion with fully faithful unit $i$. One model is the full subcategory of its presheaf category consisting of the images of maps between representables, including objects isomorphic to such images. [Hu–Tholen, *A note on free regular and exact completions and their infinitary generalizations*, Definition 2.1, Theorem 2.3, Corollary 2.4, and Theorem 3.4(a)](https://tac.mta.ca/tac/volumes/1996/n10/n10.pdf).

**Remark 45.10 (When the unit is an equivalence).** If all finite-limit-preserving functors from $\mathcal C$ to regular categories already preserve regular epimorphisms, then a regular $\mathcal C$ satisfies the free universal property. The hypothesis is substantive. Take a small skeleton of finite abelian groups, which is exact. The functor $\operatorname{Hom}(\mathbb Z/2,-):\mathcal C\to\mathbf{FinSet}$ preserves finite limits. For the quotient $\mathbb Z/4\twoheadrightarrow\mathbb Z/2$, both source homomorphisms, sending the generator to $0$ or $2$, give the zero homomorphism after reduction modulo $2$. Thus the functor fails to preserve this regular epimorphism, and the unit of Definition 45.8 fails to be an equivalence in this example.

## 45.4 Exact categories and exact completions

**Definition 45.11.** A regular category $\mathcal E$ is Barr-exact if every internal equivalence relation is the kernel pair of a map. Here exactness is in the sense of Barr. Quillen exact structures on additive categories use a different definition.

**Definition 45.12.** Let $\operatorname{Ex}$ denote regular functors between exact categories and their natural transformations. For a regular category $\mathcal C$, its exact completion $\mathcal C_{\mathrm{ex/reg}}$, also written $\mathcal C_{\mathrm{ex}}$, has a regular unit $j:\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$ such that precomposition gives

$$
\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)
\simeq \operatorname{Reg}(\mathcal C,\mathcal E)
$$

for every exact category $\mathcal E$. If $\mathcal C$ is regarded as a finitely complete category, use the completion $\mathcal C_{\mathrm{ex/lex}}$ instead. Its unit preserves finite limits and precomposition gives

$$
\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)
\simeq \operatorname{Lex}(\mathcal C,\mathcal E).
$$

**External Theorem 45.13.** A small regular category has an $\mathrm{ex/reg}$ completion. One can represent objects by internal equivalence relations in $\mathcal C$ and morphisms by relations saturated at both ends, total and single-valued on the quotients. [Lack, *A note on the exact completion of a regular category*, Theorem 3.3 and §5](https://tac.mta.ca/tac/volumes/1999/n3/n3.pdf).

For a small finitely complete category $\mathcal C$, take a small representative of its regular completion and then the $\mathrm{ex/reg}$ completion of that category. The two equivalences by precomposition give

$$
\operatorname{Ex}\bigl((\mathcal C_{\mathrm{reg}})_{\mathrm{ex/reg}},\mathcal E\bigr)
\simeq \operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal E)
\simeq \operatorname{Lex}(\mathcal C,\mathcal E),
$$

so the two-step construction gives $\mathcal C_{\mathrm{ex/lex}}$.

**Proposition 45.14.** If $\mathcal C$ is already exact, the $\mathrm{ex/reg}$ unit $\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$ is an equivalence.

**Proof.** For exact $\mathcal C,\mathcal E$, $\operatorname{Ex}(\mathcal C,\mathcal E)=\operatorname{Reg}(\mathcal C,\mathcal E)$. Hence $\operatorname{id}_{\mathcal C}$ satisfies the $\mathrm{ex/reg}$ universal property of Definition 45.12. Uniqueness from that property makes the unit an equivalence. $\square$

## 45.5 Effective equivalence relations

**Definition 45.15.** An internal equivalence relation $R\rightrightarrows X$ is effective if there is a map $q:X\to Q$ such that $R$ is the kernel pair of $q$.

**Proposition 45.16.** In an exact category, every internal equivalence relation has a pullback-stable quotient.

**Proof.** Factor a morphism with kernel pair $R$ as $X\xrightarrow{e}Q\xrightarrow{m}Y$, where $e$ is a regular epimorphism and $m$ is a monomorphism. Since $m$ is monic, the kernel pair of $e$ is still $R$. Hence Lemma 13.A makes $e$ a quotient of $R$. After pullback along any $Q'\to Q$, $e'$ is still a regular epimorphism and its kernel pair is $R\times_Q Q'$. The same lemma makes $e'$ the quotient of that equivalence relation. $\square$

## 45.6 Allegory

**Definition 45.17.** An allegory is a locally posetal 2-category with binary meets in each Hom poset and a contravariant, identity-on-objects involution

$$
(-)^\circ:\mathcal A^{op}\to\mathcal A
$$

The involution preserves order on Hom posets and therefore binary meets. It must satisfy $(S\circ R)^\circ=R^\circ\circ S^\circ$ and the modular law

$$
(S\circ R)\wedge T
\le
S\circ\bigl(R\wedge S^\circ\circ T\bigr).
$$

If $1_X\le f^\circ f$ and $ff^\circ\le 1_Y$, call $f:X\to Y$ a map. In the calculus of relations in sets, the inequalities say that the relation is total and single-valued, respectively.

**External Theorem 45.18.** For a regular category, the relation category $\operatorname{Rel}(\mathcal C)$ is a unitary tabular allegory. Its maps are exactly the graphs of morphisms. Conversely, for a unitary tabular allegory $\mathcal A$, its category $\operatorname{Map}(\mathcal A)$ is regular and taking its relation category recovers $\mathcal A$. [Freyd–Ščedrov, *Categories, Allegories*, 2.148 and 2.154, and Hosseini et al., §5 and Corollary 6.3](https://arxiv.org/pdf/2112.04599).

Unitary means there is an object $U$ whose identity $1_U$ is the greatest element of $\mathcal A(U,U)$, and for every $X$ there is some $s:X\to U$ with $1_X\le s^\circ s$. Tabular means every relation $R:X\nrightarrow Y$ admits a pair of maps $p:T\to X$ and $q:T\to Y$ such that $R=qp^\circ$ and $p^\circ p\wedge q^\circ q=1_T$. In $\operatorname{Rel}(\mathcal C)$ these maps are the two coordinate projections of the relation subobject.

Under this description, $\operatorname{Map}(\mathcal A)$ is exact exactly when every equivalence relation $R$ has the form $R=e^\circ e$ for a map $e$ with $ee^\circ=1$. In fact, $e^\circ e$ is the kernel pair relation of $e$, while $ee^\circ=1$ says the image of $e$ is the entire codomain, so $e$ is a regular epimorphism. Proposition 45.16 represents every effective equivalence relation by such an $e$.

**Proposition 45.19.** In $\operatorname{Rel}(\mathcal C)$, the converse obtained by exchanging the product factors satisfies $(S\circ R)^\circ=R^\circ\circ S^\circ$.

**Proof.** Swapping the pullback factors gives $R\times_Y S\cong S\times_Y R$ and exchanges the projections to $X,Z$. Send their images along $X\times Z\cong Z\times X$ to get the equality. $\square$

## 45.7 Relational calculus in regular logic

**Proposition 45.20.** The regular formula

$$
\exists y\,(R(x,y)\wedge S(y,z))
$$

is interpreted by the composite $S\circ R$.

**Proof.** Definition 45.2 first takes the meet of $\pi_{XY}^*R$ and $\pi_{YZ}^*S$ on $X\times Y\times Z$, interpreting the conjunction $R(x,y)\wedge S(y,z)$. Taking the image along $\pi_{XZ}$ interprets existential quantification $\exists_y$ in the regular category. Thus the resulting subobject interprets the formula. $\square$

## 45.8 Effective quotients and relational calculus

In $\mathbf{Set}$, consider the function from $X=\{a,b,c\}$ to $Y=\{0,1,2\}$ with $h(a)=h(b)=0$ and $h(c)=1$. Its image factorization through $\{0,1\}$ has the same kernel pair, with equivalence classes $\{a,b\}$ and $\{c\}$. Proposition 45.16 takes the arrow to the image as quotient. Chapter 55 instead starts with specified diagrams or cones to construct a category of models.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-45)

<div data-mb-exercise="ct-45-1">

**Exercise 45.1.** Define a relation $R:X\nrightarrow Y$ in $\mathcal C$.

</div>

<div data-mb-exercise="ct-45-2">

**Exercise 45.2.** Write the formula for relational composition in a regular category.

</div>

<div data-mb-exercise="ct-45-3">

**Exercise 45.3.** Prove that this formula recovers ordinary composition of relations in sets.

</div>

<div data-mb-exercise="ct-45-4">

**Exercise 45.4.** Define the graph relation of a morphism.

</div>

<div data-mb-exercise="ct-45-5">

**Exercise 45.5.** Prove $\Gamma_g\circ\Gamma_f=\Gamma_{gf}$.

</div>

<div data-mb-exercise="ct-45-6">

**Exercise 45.6.** Give the universal property of regular completion.

</div>

<div data-mb-exercise="ct-45-7">

**Exercise 45.7.** Define a Barr-exact category.

</div>

<div data-mb-exercise="ct-45-8">

**Exercise 45.8.** Give the units and universal properties of $\mathrm{ex/reg}$ and $\mathrm{ex/lex}$.

</div>

<div data-mb-exercise="ct-45-9">

**Exercise 45.9.** Prove that the $\mathrm{ex/reg}$ completion of an already exact category is equivalent to the original category.

</div>

<div data-mb-exercise="ct-45-10">

**Exercise 45.10.** Define an effective equivalence relation.

</div>

<div data-mb-exercise="ct-45-11">

**Exercise 45.11.** Explain why quotients of equivalence relations in an exact category are stable under pullback.

</div>

<div data-mb-exercise="ct-45-12">

**Exercise 45.12.** Define an allegory.

</div>

<div data-mb-exercise="ct-45-13">

**Exercise 45.13.** Describe the converse $R^\circ$ of a relation.

</div>

<div data-mb-exercise="ct-45-14">

**Exercise 45.14.** Use relational composition to interpret the regular formula $\exists y(R(x,y)\wedge S(y,z))$.

</div>

<div data-mb-exercise="ct-45-15">

**Exercise 45.15.** Prove that the diagonal relation is the unit for relational composition.

</div>

<div data-mb-exercise="ct-45-16">

**Exercise 45.16.** Write the two ways of parenthesizing relational composition as regular formulas and explain their equivalence.

</div>
