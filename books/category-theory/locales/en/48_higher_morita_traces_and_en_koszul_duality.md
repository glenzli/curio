# Chapter 48 — Higher Morita Theory, Traces, and $E_n$-Koszul Duality

Chapter 22 uses bimodules to prove that the matrix algebra $M_n(k)$ is Morita equivalent to $k$. We use this example to follow two constructions. Closing a bimodule around the circle gives Hochschild homology. If the algebra is augmented, the bar construction on its augmentation module yields data with comultiplication. Both use relative tensor products but have different coefficients and hypotheses. See the prerequisite computations in [Chapter 22](22_higher_algebra_and_infinity_operads.md) and [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md).

## 48.1 Higher Morita categories

**Definition 48.1.** In a symmetric monoidal $\infty$-category $C$, the $n$-fold Morita category has $E_n$-algebras as objects, bimodules with compatible $E_{n-1}$ structure as 1-morphisms, and iterated bimodules as higher morphisms. Write $\operatorname{Alg}_n(C)$ for the $(\infty,n)$-category retaining noninvertible morphisms through level $n$.

**External Theorem 48.2.** If $C$ is presentable and its tensor product preserves small colimits separately, relative tensor products of iterated bimodules give higher Morita composition and coherences. Haugseng's model is an $(\infty,n+1)$-category retaining general maps between bimodules at level $n+1$. Retaining equivalences only at that level gives $\operatorname{Alg}_n(C)$ as used here. [Haugseng, Theorem 1.1 and §5.3](https://msp.org/gt/2017/21-3/gt-v21-n3-p05-s.pdf)

**Proposition 48.3.** For $n=1$, the 1-morphisms of $\operatorname{Alg}_1(C)$ are $(A,B)$-bimodules in $C$, with relative tensor product as composition.

**Proof.** An $E_1$-algebra is associative. A Morita 1-morphism from $A$ to $B$ is an object $M$ with compatible left $A$ and right $B$ actions. For composable $M:{}_AM_B$ and $N:{}_BN_C$, balance the intermediate $B$ action to get the composite

$$
M\otimes_BN.
$$

If $C$ comes from an ordinary monoidal category, keeping arbitrary bimodule homomorphisms as 2-morphisms gives the ordinary Morita bicategory. Our $\operatorname{Alg}_1(C)$ keeps only bimodule isomorphisms at that level. $\square$

**Proposition 48.4.** Morita equivalence by invertible bimodules is an equivalence relation on algebra objects.

**Proof.** Reflexivity uses the identity $A$-$A$ bimodule $A$. Suppose $M:{}_AM_B$ has an inverse bimodule $N:{}_BN_A$ with

$$
M\otimes_BN\simeq A,\qquad N\otimes_AM\simeq B,
$$

The same data make $N$ a Morita inverse from $B$ to $A$, proving symmetry. If $A$ is equivalent to $B$ via $M$ and $B$ to $C$ via $P$, then $M\otimes_BP$ is a bimodule from $A$ to $C$. Its inverse is the composite of the inverse bimodules in reverse order. Associativity of the relative tensor product gives the two evaluation isomorphisms, proving transitivity. $\square$

## 48.2 Smoothness, properness, and dualizability

**Definition 48.5.** Let $k$ be a commutative ring and $C=\operatorname{Mod}_k$ the derived category of $k$-modules. An $E_1$-$k$-algebra $A$ is proper if its underlying $k$-module is perfect. If the diagonal bimodule $A$ is perfect over the derived enveloping algebra $A^e=A^{op}\otimes_k^{\mathbb L}A$, then $A$ is smooth.

**External Theorem 48.6.** Take the Morita $(\infty,2)$-category of small idempotent-complete $k$-linear stable $\infty$-categories. Its 1-morphisms from $\mathcal A$ to $\mathcal B$ are $k$-linear colimit-preserving functors $\operatorname{Ind}(\mathcal A)\to\operatorname{Ind}(\mathcal B)$ and its 2-morphisms are natural transformations. An object is fully dualizable exactly when it is smooth and proper. For $\operatorname{Perf}(A)$ these are the two perfectness conditions of Definition 48.5.

If we retain only 1-morphisms preserving compact objects, they correspond to exact $k$-linear functors between the small categories. In the resulting symmetric monoidal $(\infty,1)$-category, smoothness and properness likewise characterize dualizability of objects. [Hoyois–Scherotzke–Sibilla, Proposition 4.23](https://kar.kent.ac.uk/60899/1/final-v3.pdf)

**Proposition 48.7.** Let $k$ be a field and $n\ge1$. The matrix algebra $M_n(k)$ and $k$ are Morita equivalent and consequently have the same Morita invariants.

**Proof.** The row bimodule $P=(k^n)^*$ and column bimodule $Q=k^n$ of Example 22.U give the two identifications

$$
P\otimes_{M_n(k)}Q\simeq k,\qquad
Q\otimes_kP\simeq M_n(k).
$$

Thus $P,Q$ are mutually inverse in the Morita category. For $n>1$, the algebras have vector-space dimensions $n^2$ and $1$. Proposition 48.10 applies the equivalence to Hochschild homology. $\square$

## 48.3 Traces and Hochschild homology

**Definition 48.8.** In the symmetric monoidal Morita category retaining maps of bimodules, the dual of an $E_1$-algebra $A$ is $A^{op}$. Evaluation and coevaluation use the regular bimodules with multiplication actions on both sides. The trace of the identity bimodule is the composite of coevaluation, symmetry of the dual factors, and evaluation. It takes values in the endomorphism category of the unit. Write

$$
\operatorname{Tr}(\operatorname{id}_A).
$$

**External Theorem 48.9.** In a symmetric monoidal stable presentable category whose tensor product preserves small colimits separately, every $E_1$-algebra $A$ has

$$
\operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A.
$$

Expanding Definition 48.8 by the regular bimodules with multiplication actions gives a relative tensor product over the enveloping algebra. In $k$-modules this is $A\otimes_{A^e}^{\mathbb L}A$. The circle carries the translation-invariant framing, and the second equivalence comes from the collar-gluing computation in Theorem 42.12.

**Proposition 48.10.** Morita equivalent algebras have equivalent Hochschild homology.

**Proof.** In the coefficient category of Theorem 48.9, let bimodules $P$ from $A$ to $B$ and $Q$ from $B$ to $A$ satisfy $P\otimes_BQ\simeq A$ and $Q\otimes_AP\simeq B$. For an $A$-$A$ bimodule $M$, denote Hochschild homology with coefficients in $M$ by $HH(A;M)$. It is the geometric realization of $M\otimes A^{\otimes m}$. Expanding $M=P\otimes_BQ$ by the two-sided bar construction gives a bisimplicial object

$$
P\otimes B^{\otimes n}\otimes Q\otimes A^{\otimes m}.
$$

The end faces in the $n$ direction use the right $B$ action on $P$ and the left $B$ action on $Q$. The end faces in the $m$ direction use the right $A$ action on $Q$ and the left $A$ action on $P$. Inner faces multiply adjacent factors and degeneracies insert units. Split the tensor factors into two blocks, cyclically permute them, and exchange the simplicial indices to get the bisimplicial object computing $HH(B;Q\otimes_AP)$. The permutation respects the indicated faces and degeneracies. Since tensor products preserve geometric realizations separately, either iterated realization is the colimit over the product of the two indices. Thus

$$
HH(A)\simeq HH(A;P\otimes_BQ)\simeq HH(B;Q\otimes_AP)\simeq HH(B).
$$

On the circle this computation only changes the seam used as the starting point. $\square$

## 48.4 Higher traces and factorization homology over circles

**Definition 48.11.** In the coefficient category of Theorem 48.9, take an $E_n$-algebra $A$. The object in $r$ circle directions is

$$
\int_{(S^1)^r\times\mathbb R^{n-r}}A,\qquad 0\le r\le n,
$$

using the product framing on the circles and Euclidean space.

**External Theorem 48.12.** In the setting of Definition 48.11, one can integrate along the circle directions one at a time. Let $N$ be a framed $(n-1)$-manifold. Pushforward along the product projection $p:S^1\times N\to N$ gives $\int_{S^1\times U}A$ on each open disk $U$ of $N$. Gluing disjoint disk unions retains the disk algebra structure in the remaining directions, and

$$
\int_N p_*A\simeq\int_{S^1\times N}A.
$$

Repeating this comparison for product-framed circles and Euclidean space computes Definition 48.11 by successive Hochschild traces. The input is the pushforward theorem for factorization homology along a product projection. To place these computations in a fully extended field theory, dualizability depends on the chosen target. [Ayala–Francis, *Factorization homology of topological manifolds*, Proposition 3.23](https://math.montana.edu/dayala/documents/FactAlpha.pdf)

**Proposition 48.13.** For $r=1,n=1$, the iterated trace recovers $HH(A)$.

**Proof.** In this case $(S^1)^r\times\mathbb R^{n-r}=S^1$. Definition 48.11 gives $\int_{S^1}A$, and Theorem 48.9 gives

$$
\int_{S^1}A\simeq HH(A).
$$

$\square$

## 48.5 Augmented algebras and Koszul duality

**Definition 48.14.** An augmented $E_n$-algebra is an $E_n$-algebra $A$ with an $E_n$-algebra morphism

$$
\epsilon:A\to\mathbb 1.
$$

Write $\operatorname{Bar}^n(A)$ for its bar construction.

**Definition 48.15.** The coalgebra form of the Koszul dual of an augmented $E_n$-algebra is its iterated bar construction $\operatorname{Bar}^n(A)$ with $E_n$-coalgebra structure. In $k$-modules, denote the corresponding algebraic linear dual by

$$
A^! = \underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k).
$$

For $n=1$, $\operatorname{Bar}(A)\simeq k\otimes_A^{\mathbb L}k$, so the tensor–Hom adjunction identifies the underlying object of $A^!$ with derived endomorphisms of the augmented left $A$-module $k$.

**External Theorem 48.16.** In the associative case, take augmented dg algebras and coaugmented conilpotent associative dg coalgebras over a field $k$. The chain-level cobar $\Omega$ and bar $B$ form an adjunction $\Omega\dashv B$. Its natural maps

$$
\Omega BA\longrightarrow A,\qquad D\longrightarrow B\Omega D
$$

are quasi-isomorphisms. Invert quasi-isomorphisms on algebras, and on coalgebras invert maps that become quasi-isomorphisms after $\Omega$. The two constructions then give mutually inverse equivalences. For the latter assertion, the triangle identities make $\Omega(D\to B\Omega D)$ inverse to the counit in the derived category. [Loday–Vallette, *Algebraic Operads*, Corollary 2.3.2 and §2.4.1](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-vallette.pdf)

General $n$-fold bar and cobar are higher constructions. A reconstruction theorem must specify its coefficient category and subcategories. The equivalence above uses cobar weak equivalences on coalgebras. To recover the coalgebra by taking the algebraic linear dual again from $A^!$, check linear biduality. [Lurie, *Higher Algebra*, §5.2.3](https://www.math.ias.edu/~lurie/papers/HA.pdf)

**Proposition 48.17.** In $k$-modules, if $A=k$ has the identity augmentation, then $A^!\simeq k$.

**Proof.** For the unit algebra, the simplicial diagram computing one bar construction is constant at $k$. Its realization is $k$, and iteration still gives $k$. Thus $A^!\simeq\underline{\operatorname{Hom}}_k(k,k)\simeq k$. $\square$

**Example 48.A (A square-zero augmentation ideal).** Over a field $k$, let $A=k[\varepsilon]/(\varepsilon^2)$ be concentrated in degree $0$, with augmentation sending $\varepsilon$ to $0$. In normalized chains of the two-sided bar construction, only the tensor $\bar A^{\otimes m}$ of the $m$ augmentation ideal factors remains, in homological degree $m$. The first and last faces use the augmentation, and inner faces multiply. Both operations give zero differentials on normalized chains, so $H_m(\operatorname{Bar}(A))\cong k$ for every $m\ge0$. Linear duality over a field is exact, so $H_{-m}(A^!)\cong k$ for every $m\ge0$. Thus even a finite-dimensional ordinary algebra can have a bar dual with nonzero homology in infinitely many degrees.

## 48.6 Koszul duality and factorization homology

**External Theorem 48.18.** For augmented $E_n$-algebras there is a Poincaré–Koszul duality map from factorization homology to factorization cohomology with its bar coalgebra. Here is a linear-dual version. Let $M$ be a compact framed smooth $n$-dimensional bordism with boundary $\partial_LM\sqcup\partial_RM$. If $A$ is a finitely presented augmented framed disk algebra over a field $k$, with connective augmentation ideal, there is a natural equivalence

$$
\left(\int_{M\setminus\partial_RM}A\right)^\vee
\simeq
\int_{M\setminus\partial_LM} A^!.
$$

The integrals use the corresponding zero-pointed boundary conditions, and $(-)^\vee$ is the $k$-linear dual. See [Ayala–Francis, *Poincaré/Koszul duality*, Theorem 0.0.3](https://arxiv.org/abs/1409.2478).

**Proposition 48.19.** Under the hypotheses of Theorem 48.18, suppose $I=\int_{M\setminus\partial_RM}A$ is a perfect $k$-module. Then $J=\int_{M\setminus\partial_LM}A^!$ is a perfect $k$-module as well, and its $i$th homology is dual to the $-i$th homology of $I$.

**Proof.** Theorem 48.18 gives $J\simeq I^\vee$. A perfect complex over a field is represented by a bounded complex of finite-dimensional vector spaces. Taking its termwise linear dual gives another such complex, reversing homological degrees. Since field-linear duality is exact, $H_i(J)\cong H_{-i}(I)^\vee$. Under these finiteness conditions, biduality $I\to J^\vee$ is also an equivalence. $\square$

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-48)

<div data-mb-exercise="ct-48-1">

**Exercise 48.1.** Define the objects and 1-morphisms of the $n$-fold Morita $(\infty,n)$-category.

</div>

<div data-mb-exercise="ct-48-2">

**Exercise 48.2.** Explain how bimodules compose for $n=1$. Over an ordinary monoidal category, which 2-morphisms recover the ordinary Morita bicategory?

</div>

<div data-mb-exercise="ct-48-3">

**Exercise 48.3.** Define proper and smooth $E_1$-algebras.

</div>

<div data-mb-exercise="ct-48-4">

**Exercise 48.4.** Explain how smoothness and properness relate to full dualizability.

</div>

<div data-mb-exercise="ct-48-5">

**Exercise 48.5.** Over a field $k$, use matrix units to prove that the matrix trace identifies $HH_0$ of the ordinary algebra $M_n(k)$ with $k$. If the characteristic of $k$ divides $n$, what is the class of the identity matrix in this quotient?

</div>

<div data-mb-exercise="ct-48-6">

**Exercise 48.6.** Define the Morita trace.

</div>

<div data-mb-exercise="ct-48-7">

**Exercise 48.7.** State the relation among the trace, $HH(A)$, and $\int_{S^1}A$.

</div>

<div data-mb-exercise="ct-48-8">

**Exercise 48.8.** Prove that Morita equivalent algebras have equivalent Hochschild homology.

</div>

<div data-mb-exercise="ct-48-9">

**Exercise 48.9.** Define the higher Hochschild object using factorization homology.

</div>

<div data-mb-exercise="ct-48-10">

**Exercise 48.10.** Explain how $r=1,n=1$ recovers ordinary $HH(A)$.

</div>

<div data-mb-exercise="ct-48-11">

**Exercise 48.11.** Define an augmented $E_n$-algebra.

</div>

<div data-mb-exercise="ct-48-12">

**Exercise 48.12.** Define the $E_n$-Koszul dual.

</div>

<div data-mb-exercise="ct-48-13">

**Exercise 48.13.** Prove $\mathbb 1^!\simeq\mathbb 1$.

</div>

<div data-mb-exercise="ct-48-14">

**Exercise 48.14.** In Example 48.A, replace the augmentation ideal by a two-dimensional square-zero ideal $V$ still concentrated in degree $0$. Compute the homology dimensions in each degree of $\operatorname{Bar}(k\oplus V)$ and $(k\oplus V)^!$.

</div>

<div data-mb-exercise="ct-48-15">

**Exercise 48.15.** Prove that Morita equivalence by invertible bimodules is reflexive, symmetric, and transitive.

</div>
