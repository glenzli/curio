# Chapter 27 — dg Categories, Stable Enhancements, and Derived Morita Theory

Chapter 26 uses $\mathbb Z/m$ to generate the objects that vanish after inverting $m$ and describes the quotient in terms of compact objects. Using dg modules, we examine how a small category supplies compact objects and when comparing these objects suffices to compare the entire derived module category. Fix a commutative ring $k$ and grade complexes cohomologically, so that the differential raises degree by one. Start with a one-object dg category and its representable module, then use a family of representables when there are several objects.

## 27.1 Enrichment in Chain Complexes and dg Categories

**Definition 27.1.** Let $\operatorname{Ch}(k)$ be the closed symmetric monoidal category of complexes of $k$-modules with the tensor product of complexes and internal Hom $\underline{\operatorname{Hom}}_k(-,-)$. A small dg category $\mathcal A$ is a $\operatorname{Ch}(k)$-enriched category. It consists of a set of objects $\operatorname{Ob}\mathcal A$, Hom complexes

$$
\mathcal A(x,y)\in\operatorname{Ch}(k)
$$

and morphisms of complexes

$$
\mathcal A(y,z)\otimes\mathcal A(x,y)\to\mathcal A(x,z),\qquad k\to\mathcal A(x,x)
$$

satisfying the enriched associative and unit laws.

**Definition 27.2.** A dg functor $F:\mathcal A\to\mathcal B$ is a $\operatorname{Ch}(k)$-enriched functor, given by a function $x\mapsto Fx$ on objects and morphisms of complexes

$$
\mathcal A(x,y)\to\mathcal B(Fx,Fy)
$$

compatible with composition and identities.

**Definition 27.3.** The homotopy category $H^0(\mathcal A)$ of a dg category $\mathcal A$ has the same objects, with

$$
H^0(\mathcal A)(x,y)=H^0(\mathcal A(x,y)).
$$

Composition is induced by composition of Hom complexes.

**Proposition 27.4.** $H^0(\mathcal A)$ is an ordinary category, and a dg functor $F:\mathcal A\to\mathcal B$ induces an ordinary functor $H^0(F):H^0(\mathcal A)\to H^0(\mathcal B)$.

**Proof.** The composition of Hom complexes is a chain map. It sends cycles to cycles and respects boundaries, so it induces composition on cohomology groups,

$$
H^0\mathcal A(y,z)\otimes H^0\mathcal A(x,y)\to H^0\mathcal A(x,z).
$$

The enriched associative and unit laws hold at the level of chain complexes and continue to hold after taking $H^0$. The chain maps between Hom complexes given by a dg functor respect composition and units. Applying $H^0$ therefore gives an ordinary functor. $\square$

**Definition 27.5.** A dg functor $F:\mathcal A\to\mathcal B$ is a quasi-equivalence if it satisfies the following conditions.

1. For all $x,y\in\mathcal A$, the chain map
   $$
   \mathcal A(x,y)\to\mathcal B(Fx,Fy)
   $$
   is a quasi-isomorphism.
2. $H^0(F)$ is essentially surjective.

**Proposition 27.6.** If $F$ is a quasi-equivalence, then $H^0(F)$ is an equivalence of categories.

**Proof.** The first condition makes each map of Hom sets

$$
H^0\mathcal A(x,y)\to H^0\mathcal B(Fx,Fy)
$$

an isomorphism, so $H^0(F)$ is fully faithful. Essential surjectivity is the second condition. Together these give an equivalence of categories. $\square$

**Proposition 27.34.** If the Hom complexes of a dg category $\mathcal A$ are all concentrated in degree $0$, then $H^0(\mathcal A)$ recovers the original $k$-linear category.

**Proof.** The degree-zero cohomology of a Hom complex is its degree-zero term, and composition in $H^0$ is the original $k$-bilinear composition. $\square$

## 27.2 dg Modules and Derived Categories

**Definition 27.7.** A right dg module over $\mathcal A$ is a dg functor

$$
M:\mathcal A^{op}\to\operatorname{Ch}(k).
$$

Right dg modules form a dg category $\operatorname{Mod}_{\mathcal A}$ whose Hom complexes are given by the end of enriched natural transformations.

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(M,N)
=\int_{a\in\mathcal A}\underline{\operatorname{Hom}}_k(M(a),N(a)).
$$

**Definition 27.8.** The dg Yoneda embedding is

$$
h:\mathcal A\to\operatorname{Mod}_{\mathcal A},\qquad a\mapsto h_a=\mathcal A(-,a).
$$

**Proposition 27.9 (dg Yoneda).** For any $a\in\mathcal A$ and right dg module $M$ there is a natural isomorphism of complexes

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,M)\cong M(a).
$$

**Proof.** For any test complex $K$, a morphism of complexes from $K$ to the end on the left is a family of maps $K\otimes\mathcal A(x,a)\to M(x)$ compatible with the right module action. At $x=a$, precompose with the unit $K\cong K\otimes k\to K\otimes\mathcal A(a,a)$ to obtain $K\to M(a)$. Conversely, use $K\otimes\mathcal A(x,a)\to M(a)\otimes\mathcal A(x,a)\to M(x)$ objectwise to construct a compatible family. The module unit and associativity laws make the two operations inverse. The correspondence is natural in every $K$, so Yoneda in $\operatorname{Ch}(k)$ gives the isomorphism. $\square$

**Proposition 27.32.** The dg Yoneda embedding

$$
h:\mathcal A\to\operatorname{Mod}_{\mathcal A}
$$

is fully faithful on Hom complexes, giving a natural isomorphism of complexes

$$
\mathcal A(a,b)\cong
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b).
$$

**Proof.** Taking $M=h_b$ in Proposition 27.9 gives

$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b)
\simeq h_b(a)=\mathcal A(a,b).
$$

This isomorphism is given by the module action and unit, is natural in $a,b$, and is compatible with composition. $\square$

**Example 27.33 (One-object dg categories).** A one-object dg category amounts to a dg algebra. The Hom complex of the sole object $*$,

$$
A=\mathcal A(*,*)
$$

has multiplication $A\otimes A\to A$ given by composition and unit $k\to A$. Conversely, a dg algebra $A$ gives a one-object dg category. Its right dg modules are exactly the right dg $A$-modules.

**External Theorem 27.10.** The underlying ordinary category of $\operatorname{Mod}_{\mathcal A}$ has a projective model structure. Its weak equivalences are the objectwise quasi-isomorphisms, and its fibrations are the objectwise degreewise surjections. Localization gives a stable presentable $\infty$-category

$$
D(\mathcal A).
$$

called the derived $\infty$-category of modules over $\mathcal A$.

## 27.3 Perfect Modules and Compact Objects

**Definition 27.11.** The perfect $\mathcal A$-modules form the smallest stable idempotent-complete full subcategory of $D(\mathcal A)$,

$$
\operatorname{Perf}(\mathcal A)\subseteq D(\mathcal A)
$$

containing all representable modules $h_a$.

**Proposition 27.12.** Every representable module $h_a$ is compact in $D(\mathcal A)$.

**Proof.** The left adjoint of evaluation $M\mapsto M(a)$ sends $K\in\operatorname{Ch}(k)$ to $K\otimes h_a$. In the projective model structure, fibrations and weak equivalences are detected objectwise, so evaluation is right Quillen. The left derived functor sends $k$ to $h_a$. The derived adjunction gives

$$
\operatorname{Map}_{D(\mathcal A)}(h_a,M)
\simeq \operatorname{Map}_{D(k)}(k,M(a)).
$$

Derived evaluation preserves finite limits as a right adjoint and is therefore exact. It also preserves small coproducts, computed by taking a cofibrant replacement in the projective model structure and then taking direct sums objectwise, since direct sums preserve quasi-isomorphisms of complexes. The stable colimit criterion makes it preserve small colimits. By Example 26.3, the object $k$ is compact in $D(k)$, so the right-hand side preserves filtered colimits and $h_a$ is compact. $\square$ [Keller, On differential graded categories, §3.2–3.4](https://arxiv.org/abs/math/0601185)

**External Theorem 27.13.** If $\mathcal A$ is small, then $D(\mathcal A)$ is compactly generated by the representable modules $\{h_a\}_{a\in\mathcal A}$, and

$$
D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A).
$$

Derived evaluation tests generation directly. If for every $a$ and every integer $n$ the groups of morphisms from $\Sigma^n h_a$ to $M$ are zero, the mapping-space formula in Proposition 27.12 gives $H^{-n}(M(a))=0$. Thus $M$ is objectwise acyclic and hence zero. The compact objects are the retracts of the finite stable closure of the generators, by Proposition 27.27. [Keller, On differential graded categories, §3.4](https://arxiv.org/abs/math/0601185)

**Example 27.18.** For an ordinary $k$-algebra $R$ viewed as a one-object dg category, $D(R)$ is the usual derived $\infty$-category of right $R$-modules. When $R$ is commutative, $\operatorname{Perf}(R)$ consists of the objects represented by bounded complexes of finitely generated projective modules. The object $\mathbb Z/m$ of Chapter 20 has a finite free resolution of length $1$ and is therefore perfect. [Stacks Project, Perfect complexes](https://stacks.math.columbia.edu/tag/0656)

A finitely generated module may lack a finite projective resolution. For a field $k$, take $R=k[\epsilon]/(\epsilon^2)$ and put the cyclic module $k=R/(\epsilon)$ in degree $0$. The kernel and image of multiplication by $\epsilon$ are both the ideal $(\epsilon)$, giving a free resolution

$$
\cdots\xrightarrow{\epsilon}R\xrightarrow{\epsilon}R
\xrightarrow{\epsilon}R\longrightarrow k\longrightarrow0.
$$

Applying $\operatorname{Hom}_R(-,k)$ gives $k$ in each term and zero differentials, so $\operatorname{Ext}_R^n(k,k)\cong k$ for every $n\ge0$. If $k$ were represented by a bounded complex of finitely generated projectives, using that complex to compute $\operatorname{RHom}_R(k,k)$ would give a bounded complex, a contradiction. This singly generated module is therefore neither perfect nor compact in $D(R)$.

## 27.4 Pretriangulated dg Categories and Stable Enhancements

**Definition 27.14.** A dg category $\mathcal A$ is pretriangulated if the essential image of the representables in $D(\mathcal A)$ contains a zero object and is closed under suspension, desuspension, and cofibers. Equivalently, Yoneda identifies $H^0(\mathcal A)$ with a full triangulated subcategory of $hD(\mathcal A)$. Closure of the essential image of the representables under retracts as well gives $\operatorname{Perf}(\mathcal A)$.

**External Theorem 27.15.** If $\mathcal A$ is pretriangulated, its dg nerve $N_{\operatorname{dg}}(\mathcal A)$ is a stable $\infty$-category, and

$$
hN_{\operatorname{dg}}(\mathcal A)\simeq H^0(\mathcal A)
$$

as triangulated categories. If the essential image of the representables is also closed under retracts, the stable $\infty$-category is idempotent complete. Here dg Yoneda identifies $N_{\operatorname{dg}}(\mathcal A)$ with the full subcategory of representable modules in $D(\mathcal A)$, and stability follows from Definition 27.14. [Lurie, HA, Remark 1.3.1.11 and Proposition 1.3.1.17](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=83)

**Definition 27.16.** Let $T$ be a triangulated category. A dg enhancement is a pretriangulated dg category $\mathcal A$ together with a triangulated equivalence

$$
H^0(\mathcal A)\simeq T.
$$

Let $C$ be a stable $\infty$-category. A dg enhancement is a dg category $\mathcal A$ together with an equivalence of stable $\infty$-categories

$$
N_{\operatorname{dg}}(\mathcal A)\simeq C.
$$

**Proposition 27.17.** An enhancement by a pretriangulated dg category specifies chain-level composition and the resulting higher coherence in its dg nerve. The triangulated category already determines the cohomology groups of the Hom complexes in every degree.

**Proof.** Yoneda identifies $\mathcal A(x,y)$ with the derived Hom complex of two representable modules. By Definition 27.14 the module $h_y[n]$ has a representable model, giving

$$
H^n\mathcal A(x,y)\cong H^0(\mathcal A)(x,\Sigma^n y).
$$

After applying $H^0$, composition is given by the cohomology classes of degree-zero closed morphisms in the complexes. The dg nerve describes its higher simplices using the elements of the Hom complexes together with their differentials and compositions. It therefore also specifies higher composition data for these morphism groups. $\square$ [Lurie, HA, Construction 1.3.1.6 and Remark 1.3.1.11](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=81)

## 27.5 Algebraic Models of Compactly Generated Stable Categories

**Definition 27.25.** A stable presentable $\infty$-category $C$ is $k$-linear if it is a $D(k)$-module object whose tensor action

$$
D(k)\otimes C\to C
$$

separately preserves small colimits.

**External Theorem 27.26.** For a small $k$-linear dg category $\mathcal A$, the category $D(\mathcal A)$ is a compactly generated $k$-linear stable presentable $\infty$-category whose compact objects form $\operatorname{Perf}(\mathcal A)$. Conversely, if the subcategory $C^\omega$ of compact objects of a compactly generated $k$-linear stable presentable $\infty$-category $C$ admits a $k$-linear dg enhancement $\mathcal A$, then

$$
C\simeq D(\mathcal A).
$$

The enhancement in the converse must be compatible with the action of $\operatorname{Perf}(k)$ on $C^\omega$. This action comes from the $D(k)$-action. The perfect $k$-modules are generated by the unit $k$ under finite stable operations and retracts, so their action carries compact objects to compact objects. The enhancement gives $\operatorname{Perf}(\mathcal A)\simeq C^\omega$, and Ind-completion gives the stated equivalence.

**Proposition 27.27.** Let $C$ be a compactly generated stable presentable $\infty$-category. Then $C^\omega$ is an essentially small stable idempotent-complete subcategory, and $C\simeq\operatorname{Ind}(C^\omega)$. The smallest thick subcategory of $C$ containing any collection of compact generators is $C^\omega$.

**Proof.** Choose a small family of compact generators and write $A$ for the thick subcategory it generates. Finite operations and retracts give an essentially small subcategory and preserve compactness, so $A\subseteq C^\omega$. The inclusion extends to a small-colimit-preserving exact functor

$$
\operatorname{Ind}(A)\longrightarrow C.
$$

On both sides, the mapping space from $\operatorname*{colim}_i A_i$ to $\operatorname*{colim}_j B_j$ is computed by $\lim_i\operatorname*{colim}_j\operatorname{Map}(A_i,B_j)$, where $A_i,B_j\in A$ and both colimits are filtered. Compactness of each $A_i$ gives this computation and proves full faithfulness. The essential image is closed under colimits and contains the chosen generators, so it is all of $C$. For any compact object $X$ of $C$, express it as a filtered colimit of objects of $A$. Then $\operatorname{id}_X$ factors through one of the terms, so $X$ is a retract of that term and belongs to $A$. $\square$ [Lurie, HA, Proposition 1.1.3.6 and §1.4.4](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Remark 27.28.** For example, Theorem 26.20 computes the compact objects of $D(\mathbb Z[1/m])$. They form $\operatorname{Perf}(\mathbb Z[1/m])$, and taking the Ind-completion recovers its entire derived category. If an exact functor induces an equivalence on compact objects and preserves small colimits, Proposition 27.27 extends the equivalence to the corresponding compactly generated categories.

## 27.6 Morita Equivalence

**Definition 27.19.** A dg functor $F:\mathcal A\to\mathcal B$ induces a restriction functor

$$
F^*:D(\mathcal B)\to D(\mathcal A).
$$

If $F^*$ is an equivalence of stable $\infty$-categories, then $F$ is a Morita equivalence.

One can instead test whether the left adjoint $F_!$ induces an equivalence on perfect modules. Extension of scalars sends $h_a$ to $h_{Fa}$, and exactness and preservation of retracts show that it sends perfect modules to perfect modules. Proposition 27.27 then extends the equivalence on perfect modules to the entire derived category of modules.

**Proposition 27.20.** Every quasi-equivalence is a Morita equivalence.

**Proof.** Restriction $F^*$ has a left adjoint $F_!$, derived extension of scalars. The mapping-space formula of Proposition 27.12 gives $F_!h_a\simeq h_{Fa}$. Since $F$ gives quasi-isomorphisms on Hom complexes, the unit $h_a\to F^*h_{Fa}$ is an objectwise quasi-isomorphism. Both $F_!$ and $F^*$ are exact and preserve small coproducts, with restriction evaluated objectwise. Thus the objects where the unit is an equivalence form a localizing subcategory containing every $h_a$. By External Theorem 27.13, it is all of $D(\mathcal A)$.

Moreover, $H^0(F)$ is essentially surjective. If $F^*M\simeq0$, then $M(Fa)\simeq0$ holds for each $a$, and hence for every object of $\mathcal B$, because the module functor sends isomorphisms in $H^0(\mathcal B)$ to equivalences in $D(k)$. Hence $F^*$ reflects zero objects and is conservative by Proposition 26.4. The triangle identities show that the counit becomes an equivalence under $F^*$, so the counit itself is an equivalence. Thus $F^*$ is the desired equivalence. $\square$

**Example 27.21.** Let $k$ be a field and let $\mathcal B$ be the full subcategory of vector spaces on $k,k^2$, viewed as a dg category with Hom complexes concentrated in degree zero. Let $\mathcal A\subset\mathcal B$ contain only the object $k$. The unit for extension and restriction of scalars is an equivalence on $h_k$ since the inclusion is fully faithful on Hom complexes. The unit argument of Proposition 27.20 extends the equivalence to all of $D(\mathcal A)$. Also, $h_{k^2}\cong h_k\oplus h_k$, so restriction still reflects zero objects and is conservative by exactness. The same counit argument gives the Morita equivalence. The objects $k^2$ and $k$ are nonisomorphic in $H^0(\mathcal B)$, so the inclusion fails to be a quasi-equivalence.

## 27.7 Bimodules and Derived Morita Theory

**Definition 27.22.** An $\mathcal A$–$\mathcal B$ dg bimodule is a dg functor

$$
M:\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k).
$$

If $N$ is a $\mathcal B$–$\mathcal C$ dg bimodule, their derived composite is

$$
M\otimes^{\mathbb L}_{\mathcal B}N.
$$

computed by cofibrant replacement or by a two-sided bar construction on suitably replaced objects.

$$
\operatorname{Bar}_\bullet(M,\mathcal B,N).
$$

The definition of bimodule uses the ordinary enriched tensor product in the chosen model. To compute up to quasi-isomorphism over an arbitrary commutative base ring $k$, use a homotopy flat model for the tensor product over the base. For example, first take replacements whose morphism complexes are homotopy flat over $k$. This accounts for the derived enveloping category $\mathcal B^{op}\otimes_k^{\mathbb L}\mathcal A$ in Theorem 27.24 and Chapter 30.

**Proposition 27.23.** The identity $\mathcal A$–$\mathcal A$ bimodule is the Hom bimodule

$$
\mathcal A(-,-):\mathcal A^{op}\otimes\mathcal A\to\operatorname{Ch}(k).
$$

It satisfies the unit laws for derived tensor composition.

**Proof.** Fixing $a$, the identity bimodule in that variable is the left module $\mathcal A(a,-)$. The enriched co-Yoneda isomorphism for its balanced tensor product with a right module $M$ is

$$
M\otimes_{\mathcal A}\mathcal A(a,-)
\cong \int^{x\in\mathcal A}M(x)\otimes\mathcal A(a,x)
\cong M(a).
$$

Evaluation preserves objectwise quasi-isomorphisms, so computing the derived tensor product by projective replacement still yields $M(a)$. Fix the other variable and apply the dual co-Yoneda formula to a left module to obtain the other unit law. $\square$

**External Theorem 27.24 (Derived Morita theorem).** Let $\mathcal A,\mathcal B$ be small dg categories. A kernel

$$
P:\mathcal B^{op}\otimes_k^{\mathbb L}\mathcal A\longrightarrow\operatorname{Ch}(k)
$$

gives a functor $F_P:D(\mathcal A)\to D(\mathcal B)$ whose value at $b\in\mathcal B$ is $(F_P M)(b)=M\otimes_{\mathcal A}^{\mathbb L}P(b,-)$. Enriched co-Yoneda gives $F_P(h_a)\simeq P(-,a)$. Thus the description of maps in the two localizations can be read on the generators.

After localization at Morita equivalences, the mapping space from $\mathcal A$ to $\mathcal B$ is given by kernels for which every $P(-,a)$ is perfect, together with equivalences of those kernels. After localization at quasi-equivalences, instead require each $P(-,a)$ to be quasi-isomorphic to a representable module. The two conditions agree when the target is replaced by its dg category of perfect modules. Composition is given by the derived relative tensor product. [Toën, The homotopy theory of dg-categories and derived Morita theory, Theorem 4.2 and §7](https://arxiv.org/abs/math/0408337) [Cisinski–Tabuada, Symmetric monoidal structure on non-commutative motives, §2](https://arxiv.org/abs/1001.0228)

## 27.8 Hochschild Invariants and Morita Invariance

**Definition 27.29.** The Hochschild chains of a dg category $\mathcal A$ can be written as the trace of the identity bimodule.

$$
HH(\mathcal A)=\mathcal A\otimes^{\mathbb L}_{\mathcal A^{op}\otimes^{\mathbb L}_k\mathcal A}\mathcal A.
$$

The two copies of $\mathcal A$ are, respectively, the diagonal bimodule and the opposite bimodule given by exchanging the variables. If all Hom complexes of the model are $K$-flat over $k$, use the cyclic bar construction, given by

$$
\bigoplus_{a_0,\dots,a_n}
\mathcal A(a_n,a_0)\otimes\mathcal A(a_{n-1},a_n)\otimes\cdots\otimes\mathcal A(a_0,a_1)
$$

assembled into a simplicial chain complex.

**External Theorem 27.30.** Suitable dg or spectral versions of Hochschild homology, cyclic homology, and topological Hochschild homology are Morita invariant. A Morita equivalence $\mathcal A\to\mathcal B$ induces equivalences of the corresponding invariants.

**Proposition 27.31.** For an ordinary $k$-algebra $A$ flat over $k$, viewed as a one-object dg category, Definition 27.29 recovers the usual Hochschild chain complex

$$
HH(A)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes A}A.
$$

**Proof.** Flatness makes $A^{op}\otimes_k A$ a model of the derived enveloping algebra. Its diagonal module is $A$ with its left and right multiplication. Level $n$ of the cyclic bar construction is $A^{\otimes_k(n+1)}$, and the faces use multiplication, including cyclic multiplication of the last and first factors. Its realization is therefore the usual Hochschild chain complex. For a nonflat algebra use the derived enveloping algebra of Definition 27.29. $\square$

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-27)

<div data-mb-exercise="ct-27-1">

**Exercise 27.1.** Define a small dg category.

</div>

<div data-mb-exercise="ct-27-2">

**Exercise 27.2.** Prove that composition in $H^0(\mathcal A)$ is well defined.

</div>

<div data-mb-exercise="ct-27-3">

**Exercise 27.3.** Define dg functors and quasi-equivalences.

</div>

<div data-mb-exercise="ct-27-4">

**Exercise 27.4.** Prove that a quasi-equivalence induces an equivalence of homotopy categories.

</div>

<div data-mb-exercise="ct-27-5">

**Exercise 27.5.** Define right dg modules and representables $h_a$.

</div>

<div data-mb-exercise="ct-27-6">

**Exercise 27.6.** Use enriched Yoneda to prove $\underline{\operatorname{Hom}}(h_a,M)\simeq M(a)$.

</div>

<div data-mb-exercise="ct-27-7">

**Exercise 27.7.** Explain why the representable modules are compact in $D(\mathcal A)$.

</div>

<div data-mb-exercise="ct-27-8">

**Exercise 27.8.** Define a perfect module.

</div>

<div data-mb-exercise="ct-27-9">

**Exercise 27.9.** Define a pretriangulated dg category.

</div>

<div data-mb-exercise="ct-27-10">

**Exercise 27.10.** Compare a dg enhancement of a triangulated category with a dg enhancement of a stable $\infty$-category.

</div>

<div data-mb-exercise="ct-27-11">

**Exercise 27.11.** Define a Morita equivalence.

</div>

<div data-mb-exercise="ct-27-12">

**Exercise 27.12.** Prove that a quasi-equivalence is a Morita equivalence.

</div>

<div data-mb-exercise="ct-27-13">

**Exercise 27.13.** Define an $\mathcal A$–$\mathcal B$ dg bimodule.

</div>

<div data-mb-exercise="ct-27-14">

**Exercise 27.14.** Use enriched co-Yoneda to explain the unit laws of the identity bimodule.

</div>

<div data-mb-exercise="ct-27-15">

**Exercise 27.15.** Explain the meaning of $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$.

</div>

<div data-mb-exercise="ct-27-16">

**Exercise 27.16.** For an ordinary algebra $A$, write the derived tensor product formula for Hochschild chains.

</div>

<div data-mb-exercise="ct-27-17">

**Exercise 27.17.** Use dg Yoneda to prove that $h:\mathcal A\to\operatorname{Mod}_{\mathcal A}$ is fully faithful on Hom complexes.

</div>

<div data-mb-exercise="ct-27-18">

**Exercise 27.18.** Show that one-object dg categories amount to dg algebras.

</div>

<div data-mb-exercise="ct-27-19">

**Exercise 27.19.** Explain why dg functors between categories with Hom complexes concentrated in degree $0$ are ordinary $k$-linear functors.

</div>
