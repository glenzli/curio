# Chapter 13 — Regular, Barr-Exact, Abelian, and Grothendieck Categories

In categories of modules, kernels and cokernels characterize short exact sequences. In the category of groups, normal subgroups also give quotients, and the kernel pair of a quotient map records which elements it identifies. We start with biproducts and zero morphisms to do calculations in abelian categories, then extend the quotient argument to groups and other examples using kernel pairs. A Grothendieck category requires in addition that filtered colimits be exact and that a generator exist. For the necessary limits and generators, see [Chapter 3](03_limits_and_colimits.md) and [Chapter 5](05_representables_density_generators.md).

## 13.1 Zero Objects, Kernels, and Cokernels

**Definition 13.1.** A zero object of a category $\mathcal C$ is an object that is both initial and terminal, denoted by $0$. If $\mathcal C$ has a zero object, then between any $X,Y$ there is a zero morphism

$$
0_{X,Y}:X\to 0\to Y.
$$

**Definition 13.2.** In a category with a zero object, the kernel of a morphism $f:X\to Y$ is the equalizer

$$
\ker(f)\to X
$$

of $f$ and the zero morphism $0_{X,Y}$. A cokernel is dual. It is the coequalizer of $f$ and the zero morphism

$$
Y\to\operatorname{coker}(f).
$$

## 13.2 Additive and Abelian Categories

**Definition 13.3.** A category $\mathcal A$ is preadditive if each Hom set is an abelian group and composition is bilinear. It is additive if it also has finite biproducts. A biproduct combines compatible product and coproduct structures on one object. The inclusions $i_j$ and projections $p_j$ of a binary biproduct satisfy $p_j i_j=\operatorname{id}$, $p_j i_k=0$ for $j\ne k$, and $i_1p_1+i_2p_2=\operatorname{id}$. The empty biproduct is a zero object.

**Definition 13.4.** An additive category $\mathcal A$ is abelian if it satisfies the following conditions.

1. Every morphism has a kernel and a cokernel.
2. Every monomorphism is a kernel of some morphism.
3. Every epimorphism is a cokernel of some morphism.
4. For any morphism $f$, the canonical morphism
   $$
   \operatorname{coim}(f)\to\operatorname{im}(f)
   $$
   is an isomorphism.

Here $\operatorname{coim}(f)$ is the cokernel of the kernel, and $\operatorname{im}(f)$ is the kernel of the cokernel. Let $k$ be the kernel of $f$, and let $q$ be the cokernel of $f$. Since $fk=0$, the morphism $f$ factors through $p:A\to\operatorname{coker}(k)$ as $\bar f p$. Use $q\bar f p=qf=0$ and the fact that $p$ is epic to deduce $q\bar f=0$. Thus $\bar f$ factors uniquely through $\ker(q)\to B$, giving the morphism in condition 4.

**Example 13.5.** The category $\mathbf{Ab}$, the category of left modules over a ring $R$, denoted by $R\text{-}\mathbf{Mod}$, and categories of abelian-group-valued functors on small categories are abelian.

Suppose $gf=0$ holds for $A\xrightarrow{f}B\xrightarrow{g}C$. By Definition 13.4, $f$ factors through the cokernel $A\to\operatorname{coim}(f)$ and the isomorphism $\operatorname{coim}(f)\cong\operatorname{im}(f)$. Since a cokernel is epic, the image inclusion $\operatorname{im}(f)\to B$ composes with $g$ to zero and therefore factors through $\ker(g)\to B$. If this factorization $\operatorname{im}(f)\to\ker(g)$ is an isomorphism, the sequence is exact at $B$. A short exact sequence has zero objects at both ends and is exact at all three other terms.

**Proposition 13.6.** In an abelian category, the sequence

$$
0\to A\xrightarrow{f}B\xrightarrow{g}C\to0
$$

is short exact if and only if $f$ is a kernel of $g$ and $g$ is a cokernel of $f$.

**Proof.** Exactness at $B$ means that $\operatorname{im}(f)\to B$ and $\ker(g)\to B$ represent the same subobject. Exactness at the left gives $\ker(f)\cong0$, so $f$ is monic. Thus $A\to\operatorname{coim}(f)$ is an isomorphism, and $f$ is itself a kernel of $g$. Exactness at the right makes $\operatorname{im}(g)\to C$ an isomorphism, so $g$ is epic. Then $g$ is a cokernel of the kernel of $\ker(g)\to B$, and this kernel is $f$. Conversely, the kernel $f$ is monic and the cokernel $g$ is epic, giving exactness at the two ends. Since $f$ is monic, it represents its own image, and $f$ is a kernel of $g$, giving exactness in the middle. $\square$

**Definition 13.7.** For a morphism $f:A\to B$ in an abelian category, define

$$
\operatorname{coim}(f)=\operatorname{coker}(\ker f),
\qquad
\operatorname{im}(f)=\ker(\operatorname{coker}f).
$$

The axioms of an abelian category require the canonical map $\operatorname{coim}(f)\to\operatorname{im}(f)$ to be an isomorphism.

**Proposition 13.8.** In an abelian category, a morphism $f:A\to B$ factors as

$$
A\twoheadrightarrow\operatorname{im}(f)\hookrightarrow B,
$$

where the first arrow is epic and the second is monic.

**Proof.** By Definition 13.7 and the abelian category axioms,

$$
\operatorname{coim}(f)\cong\operatorname{im}(f).
$$

The quotient map $A\to\operatorname{coim}(f)=\operatorname{coker}(\ker f)$ is a cokernel and hence epic. The inclusion $\operatorname{im}(f)=\ker(\operatorname{coker}f)\to B$ is a kernel and hence monic. The canonical morphism makes $f$ the composite of these two morphisms. $\square$

**Definition 13.9.** An additive functor $F:\mathcal A\to\mathcal B$ between abelian categories is left exact if it preserves finite limits, right exact if it preserves finite colimits, and exact if it preserves both.

An additive functor preserves zero objects because $\operatorname{id}_0=0$. It also preserves binary biproducts, since the biproduct equations use only composition, zero morphisms, and addition. The equalizer of parallel arrows $u,v$ is the kernel of $u-v$ since $F(u-v)=F(u)-F(v)$. Theorem 3.8 therefore gives that an additive functor preserves finite limits exactly when it preserves kernels. Dually, it preserves finite colimits exactly when it preserves cokernels. A left exact sequence $0\to A\xrightarrow{f}B\xrightarrow{g}C$ is precisely one in which $f$ is a kernel of $g$. Right exact sequences are characterized using cokernels. Thus the two criteria can also be stated as preservation of left or right exact sequences, respectively.

## 13.3 Regular and Barr-Exact Categories

**Definition 13.10.** A regular epimorphism is a coequalizer of some parallel pair. A category with finite limits is regular if every morphism factors as a regular epimorphism followed by a monomorphism and regular epimorphisms are stable under pullback.

**Definition 13.11.** In a category with finite limits, an internal equivalence relation is a subobject $R\hookrightarrow X\times X$ satisfying internal reflexivity, symmetry, and transitivity. Write $r_1,r_2:R\rightrightarrows X$ for the two projections. The diagonal $X\to X\times X$ must factor through $R$, switching the coordinates must carry $R$ to itself, and the pullback $R\times_{r_2,X,r_1}R$ of composable pairs gives a map to $X\times X$ by its outer projections $(r_1p_1,r_2p_2)$ that must factor through $R$.

A regular category is Barr-exact if every internal equivalence relation is effective, meaning that compatibly with its two legs to $X$ it is isomorphic to the kernel pair of some morphism $f:X\to Y$, namely $X\times_Y X\rightrightarrows X$.

**Example 13.12.** The category $\mathbf{Set}$ is Barr-exact. A function factors through its image as a surjection followed by an inclusion. A surjection is the coequalizer of its kernel pair and stays surjective after pullback. An equivalence relation on a set is the kernel pair of the quotient map to its set of equivalence classes.

**Lemma 13.A.** If $p:X\to Y$ is a regular epimorphism with a kernel pair, then $p$ is the coequalizer of its kernel pair.

**Proof.** Choose a parallel pair coequalized by $p$, say $r,s$, such that $p$ is its coequalizer. Because $pr=ps$, the pair defines a morphism from the common domain into $X\times_YX$. Any morphism coequalizing the kernel pair projections coequalizes $r,s$ and therefore factors uniquely through $p$. $\square$

**Proposition 13.B.** Every abelian category is Barr-exact.

**Proof.** An abelian category has finite limits, and an epimorphism is the cokernel of its kernel and hence a regular epimorphism. Proposition 13.8 gives the required factorization. To check pullback stability, take an epimorphism $p:X\to Y$ and a morphism $g:Z\to Y$. The pullback $P$ is the kernel of $(p,-g):X\oplus Z\to Y$, which is epic because its restriction to $X$ is $p$. If $h:Z\to T$ kills $P\to Z$, then $h\operatorname{pr}_Z$ kills this kernel and factors through $(p,-g)$ as $u(p,-g)$. On $X$ we have $up=0$, so $u=0$, hence $h=0$. Applying this to differences of morphisms shows that $P\to Z$ is epic.

For an internal equivalence relation $R\hookrightarrow X\oplus X$, write $r_1,r_2$ for its projections and $d:X\to R$ for the diagonal section. Let $i:K\to R$ be the kernel of $r_2$. Since $r_2d=\operatorname{id}_X$, the morphism $\operatorname{id}_R-dr_2$ factors through $i$, giving, in the inverse of $[i,d]:K\oplus X\xrightarrow{\sim}R$, the component at $K$. Let $k=r_1i:K\hookrightarrow X$. It is monic since $(r_1,r_2)i=(k,0)$ is monic. Under the decomposition, the two legs of the relation together are $(u,x)\mapsto(k(u)+x,x)$. Take $q=\operatorname{coker}(k)$. Then $k$ is the kernel of $q$. For a test object $T$, a pair $a,b:T\to X$ satisfies $qa=qb$ if and only if $a-b$ factors uniquely through $k$. This gives exactly the unique morphism into $R\cong K\oplus X$, so $R\cong X\times_{\operatorname{coker}(k)}X$. $\square$

**Example 13.C (Equivalence relations on groups).** Group homomorphisms factor through their images. A surjection is a quotient by its kernel and remains surjective after pullback. The coequalizer of parallel group homomorphisms $f,g:H\rightrightarrows G$ is the quotient by the normal subgroup generated by $f(h)g(h)^{-1}$, so regular epimorphisms are precisely surjections. For an internal equivalence relation on a group $G$, given by $R\le G\times G$, set $N=\{g\in G\mid(g,1)\in R\}$. Conjugation by diagonal elements $(h,h)$ shows that $N$ is normal. Multiplying $(g,h)$ by $(h^{-1},h^{-1})$ gives $(gh^{-1},1)$, so $R$ is precisely the kernel pair of $G\to G/N$. Thus $\mathbf{Grp}$ is Barr-exact. The biproduct inclusions are determined by the projections and zero morphisms. For $C_2\times C_2$, these inclusions fail to form a coproduct cocone. Sending the two generators to two noncommuting transpositions in $S_3$ gives morphisms that cannot extend to the product. Hence $\mathbf{Grp}$ lacks this biproduct.

The adjective “regular” matters here. For example, in the category of monoids, $\mathbb N\hookrightarrow\mathbb Z$ is epic because any homomorphism out of the additive monoid $\mathbb Z$ is determined by the image of $1$. The inclusion is monic and could be a regular epimorphism only if it were an isomorphism. Indeed, a monomorphism can coequalize only equal parallel arrows, and the identity is a coequalizer of such a pair.

## 13.4 Grothendieck Categories

**Definition 13.13.** A Grothendieck category is an abelian category $\mathcal A$ satisfying the following conditions.

1. $\mathcal A$ has all small colimits.
2. Filtered colimits are exact, the axiom AB5.
3. $\mathcal A$ has a generator.

AB3 requires all small coproducts. In an abelian category, all small colimits then follow by taking coproducts over objects and arrows and a coequalizer. AB4 further requires small coproducts to preserve short exact sequences.

**Example 13.14.** Let $R$ be a $\mathcal U$-small unital ring and let $R\text{-}\mathbf{Mod}$ denote the category of unital left $R$-modules. It is a Grothendieck category, as the next proposition shows. Abelian group sheaves on a small site also form a Grothendieck category. See the [Stacks Project examples of Grothendieck abelian categories](https://stacks.math.columbia.edu/tag/079Q).

**Proposition 13.15.** For every $\mathcal U$-small unital ring $R$, the category $R\text{-}\mathbf{Mod}$ of unital left modules is Grothendieck.

**Proof.** The module category is abelian, with submodules as kernels and quotient modules as cokernels. It has all small direct sums and coequalizers. The coequalizer of parallel homomorphisms $f,g$ is $\operatorname{coker}(f-g)$. Coequalizing the two arrows from the sum indexed by arrows to the sum indexed by objects gives all small colimits.

For a filtered diagram, its underlying set colimit carries a module structure. To add two elements, move their representatives to a common stage and add there. Filteredness ensures that changing the representatives or common stage gives the same colimit element. Scalar multiplication is induced from the representatives, and the module axioms can be checked at common stages. The universal map from the set colimit preserves the operations because its restriction to each stage is the given module homomorphism. Thus this is a colimit of modules. Module kernels are inverse images of zero on the underlying sets, so Lemma 12.B implies that filtered colimits preserve kernels. Taking a colimit is itself a left adjoint (Example 6.7) and therefore also preserves cokernels. Proposition 13.6 now gives preservation of short exact sequences, which is AB5.

Finally, $R$ as a left $R$-module is a generator. If $f,g:M\rightrightarrows N$ are distinct, choose $m\in M$ with $f(m)\ne g(m)$. The assignment $R\to M,\ r\mapsto rm$ gives a morphism out of the generator that detects $f\ne g$. Thus $R\text{-}\mathbf{Mod}$ is a Grothendieck category. $\square$

**External Theorem 13.16 (Gabriel–Popescu).** Let $\mathcal A$ be a Grothendieck category, let $G$ be a generator, and let $R=\operatorname{End}_{\mathcal A}(G)$ with multiplication given by composition. The functor

$$
\mathcal A(G,-):\mathcal A\to\mathbf{Mod}\text{-}R
$$

is fully faithful and has an exact left adjoint. The right $R$-action is $u\cdot r=u\circ r$. Thus $\mathcal A$ is equivalent to an exact reflective localization of the category of right $R$-modules. This can also be expressed using left $R^{\operatorname{op}}$-modules. See [Stacks Project, Theorem 19.14.3](https://stacks.math.columbia.edu/tag/0F5R).

## 13.5 Criteria, Stability, and Boundary Examples

**Proposition 13.17.** In a category with a zero object and kernels, every kernel morphism is monic. Dually, in a category with a zero object and cokernels, every cokernel morphism is epic.

**Proof.** A kernel is an equalizer of $f$ and a zero morphism. Every equalizer is monic. If $e:E\to X$ is an equalizer and $eu=ev$, then $u$ and $v$ are maps from the same object into $E$ that agree after composition with $e$. By the uniqueness in the equalizer property, $u=v$. The case of cokernels is dual. $\square$

**Proposition 13.18.** In an abelian category, a morphism $f:A\to B$ is monic if and only if $\ker f\cong0$, and epic if and only if $\operatorname{coker}f\cong0$.

**Proof.** If $f$ is monic, then $0\to A$ equalizes $f$ and the zero morphism and has the universal property of a kernel. Thus $\ker f\cong0$. Conversely, suppose $\ker f=0$ and that $u,v:T\rightrightarrows A$ satisfy $fu=fv$. The Hom sets are abelian groups, so $f(u-v)=0$. The kernel property makes $u-v$ factor uniquely through $\ker f=0$, so $u-v=0$ and hence $u=v$. Thus $f$ is monic. The epimorphism criterion is dual. $\square$

**Proposition 13.19.** An exact functor $F:\mathcal A\to\mathcal B$ preserves images and coimages. For any $f:A\to B$, there are natural isomorphisms

$$
F(\operatorname{im}f)\cong\operatorname{im}(Ff),
\qquad
F(\operatorname{coim}f)\cong\operatorname{coim}(Ff).
$$

**Proof.** Exact functors preserve kernels and cokernels. Thus

$$
F(\operatorname{im}f)
=F(\ker(\operatorname{coker}f))
\cong
\ker(\operatorname{coker}(Ff))
=\operatorname{im}(Ff).
$$

For coimages the formula is

$$
\operatorname{coim}f=\operatorname{coker}(\ker f)
$$

by the same argument. $\square$

**Example 13.20 (An abelian category that fails to be Grothendieck).** The category $\mathbf{Ab}_{\mathrm{fin}}$ of finite abelian groups is abelian because finite direct sums, kernels, cokernels, images, and coimages stay within it. If countably many copies of $\mathbb Z/2$ had, in $\mathbf{Ab}_{\mathrm{fin}}$, a coproduct $Q$, taking target $\mathbb Z/2$ in the coproduct property would give

$$
\mathbf{Ab}_{\mathrm{fin}}(Q,\mathbb Z/2)
\cong
\prod_{n\in\mathbb N}\mathbf{Ab}_{\mathrm{fin}}(\mathbb Z/2,\mathbb Z/2).
$$

The left side is finite, while the right side is a countable product of two-element sets and is therefore infinite. Thus $\mathbf{Ab}_{\mathrm{fin}}$ lacks this small coproduct and fails Definition 13.13.

## 13.6 From Kernel Pairs to Effective Descent

Descending a morphism along a regular epimorphism requires a unique factorization through the coequalizer of the kernel pair, precisely Lemma 13.A. Descending objects also requires realizing the internal equivalence relations supplied by local isomorphisms, which uses Barr-exactness. For a regular category, one can first see how to adjoin these quotients. [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md) · [Chapter 45](45_exact_completions_relations_allegories_and_regular_logic.md)

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-13)

<div data-mb-exercise="ct-13-1">

**Exercise 13.1.** Prove that zero morphisms are unique in a category with a zero object.

</div>

<div data-mb-exercise="ct-13-2">

**Exercise 13.2.** In $\mathbf{Ab}$, give the kernel and cokernel of a group homomorphism $f:A\to B$.

</div>

<div data-mb-exercise="ct-13-3">

**Exercise 13.3.** Prove that a binary biproduct in an additive category is both a product and a coproduct.

</div>

<div data-mb-exercise="ct-13-4">

**Exercise 13.4.** Give an example of an additive category that fails to be abelian.

</div>

<div data-mb-exercise="ct-13-5">

**Exercise 13.5.** Suppose an abelian category satisfies AB5. Express the coproduct of a family of short exact sequences as a filtered colimit indexed by finite subsets and deduce AB4.

</div>

<div data-mb-exercise="ct-13-6">

**Exercise 13.6.** In $\mathbf{Ab}$, compute $\operatorname{coim}(f)$ and $\operatorname{im}(f)$ and explain why they are isomorphic.

</div>

<div data-mb-exercise="ct-13-7">

**Exercise 13.7.** Show that every kernel morphism is monic.

</div>

<div data-mb-exercise="ct-13-8">

**Exercise 13.8.** Explain why an exact functor preserves short exact sequences.

</div>

<div data-mb-exercise="ct-13-9">

**Exercise 13.9.** Prove that $R$, as a left $R$-module, is a generator of $R\text{-}\mathbf{Mod}$.

</div>

<div data-mb-exercise="ct-13-10">

**Exercise 13.10.** In the Gabriel–Popescu theorem, explain how localization presents a Grothendieck category in terms of a module category.

</div>

<div data-mb-exercise="ct-13-11">

**Exercise 13.11.** In the category of groups, take on $S_3$ the internal equivalence relation defined by $g\sim h$ if and only if $g,h$ have the same parity. Find $N$ of Example 13.C and the corresponding quotient group, count the elements of the kernel pair, and specify the universal property that makes the quotient map a regular epimorphism.

</div>

<div data-mb-exercise="ct-13-12">

**Exercise 13.12.** Verify the criteria of Proposition 13.18 in $\mathbf{Ab}$. A group homomorphism is monic exactly when its kernel is zero and epic exactly when its cokernel is zero.

</div>

<div data-mb-exercise="ct-13-13">

**Exercise 13.13.** Prove that exact functors preserve images.

</div>

<div data-mb-exercise="ct-13-14">

**Exercise 13.14.** Prove that the category of finite abelian groups lacks countable coproducts.

</div>
