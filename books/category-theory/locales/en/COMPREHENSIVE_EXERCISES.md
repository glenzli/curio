# Comprehensive Problems

Start with a short computation and then see whether you can state the relevant universal property or give a general argument. Each problem ends with a link to its numbered solution.

| After Reading | What You Can Check |
|---|---|
| Adjunctions and colimits in Chapter 4 | [Problem 2](#comprehensive-problem-2) asks you to write the unit and counit and compute a coequalizer. |
| Density in Chapter 5 | [Problem 3](#comprehensive-problem-3) asks you to recover a presheaf from its category of elements and count its endomorphisms. |
| Day convolution in Chapter 9 | In [Problem 5](#comprehensive-problem-5), compute the convolution in even and odd degrees before using co-Yoneda twice to simplify the general formula. |
| The higher-categorical strand in Chapters 17–19 | Find a limit cone in a nerve in [Problem 7](#comprehensive-problem-7), test an outer horn in [Problem 8](#comprehensive-problem-8), and classify sections in [Problem 9](#comprehensive-problem-9). |
| Stable categories in Chapter 20 | Find a fiber, a cofiber, and a connecting morphism in [Problem 10](#comprehensive-problem-10), then compute a differential from a filtration in [Problem 17](#comprehensive-problem-17). |
| Sheaves and descent in Chapters 14, 21, and 35 | Compare gluing for sets and spaces in [Problem 6](#comprehensive-problem-6) and recover the real form of a complex vector space in [Problem 30](#comprehensive-problem-30). |
| Topics from Chapters 49, 52, and 56 | Compare two pushouts in [Problem 44](#comprehensive-problem-44), count the fibers of the comparison map for an analytic functor in [Problem 47](#comprehensive-problem-47), and compute an idempotent splitting in [Problem 51](#comprehensive-problem-51). |

## Set I — Foundations of Ordinary Category Theory

### Comprehensive Problem 1

<div data-mb-exercise="ct-comprehensive-1">

Suppose $\mathcal C$ has a terminal object, binary products, and equalizers.

1. Construct a limit for any finite diagram $D:\mathcal J\to\mathcal C$.
2. Prove that the construction is natural in the diagram.
3. Use the construction to express the relationship between pullbacks and equalizers.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-1)

### Comprehensive Problem 2

<div data-mb-exercise="ct-comprehensive-2">

Let $A=\{0,1\}$ and consider $F=A\times-$ and $G=(-)^A$ on the category of sets. Refer to the [definition of an adjunction and the triangle identities in Chapter 4](04_adjoint_functors.md).

1. Write down $\mathbf{Set}(A\times X,Y)\cong\mathbf{Set}(X,Y^A)$ and check its naturality in $X,Y$.
2. Transpose the identity morphisms to obtain elementwise formulas for the unit and counit. Verify one triangle identity elementwise.
3. Suppose $f,g:\{*\}\rightrightarrows\{a,b\}$ select $a,b$, respectively. Compare taking the coequalizer and then applying $F$ with applying $F$ first and then taking the coequalizer. What does each calculation give?
4. Use the Hom-set bijection of an adjunction to prove that left adjoints preserve coequalizers. Then compute the action of $F$ on a terminal object and decide whether $F$ in this problem preserves terminal objects.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-2)

### Comprehensive Problem 3

<div data-mb-exercise="ct-comprehensive-3">

Take the presheaf $P$ from [Example 2.16](02_universal_properties_and_yoneda.md), with $P(0)=\{a,b\}$ and $P(1)=\{u,v\}$, whose restriction sends both $u,v$ to $a$.

1. Compute all natural transformations from $y0$ and $y1$ to $P$, and describe the function given by precomposition with $y0\to y1$.
2. Write down the nonidentity arrows in the category of elements, then recover the values and restriction function of $P$ at the two points using the density formula.
3. State the conditions on the two components of a natural endomorphism. Count the endomorphisms and automorphisms, and describe how they act on the density diagram.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-3)

## Set II — Structural Category Theory

### Comprehensive Problem 4

<div data-mb-exercise="ct-comprehensive-4">

Let $\mathcal V$ be a complete closed symmetric monoidal category, $\mathcal A$ a small $\mathcal V$-enriched category, and $\mathcal B$ a $\mathcal V$-enriched category.

1. For enriched functors $F,G:\mathcal A\to\mathcal B$, write down the end formula for the object of enriched natural transformations.
2. Prove the enriched Yoneda lemma.
3. Explain how the theorem recovers additive Yoneda when $\mathcal V=\mathbf{Ab}$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-4)

### Comprehensive Problem 5

<div data-mb-exercise="ct-comprehensive-5">

Regard the additive group $\mathbb Z/2$ as a discrete monoidal category and write its even and odd degrees as $0,1$. Take two graded sets $P,Q$ satisfying $|P_0|=2$, $|P_1|=1$, $|Q_0|=1$, and $|Q_1|=3$.

1. Expand the convolution coend and count the elements of $(P\star Q)_0$ and $(P\star Q)_1$.
2. Explain how left convolution with $y1$ changes the grading, and use the calculation to check $y1\star y1\cong y0$.
3. For an arbitrary small monoidal category, apply co-Yoneda twice to prove $y(a)\star y(b)\cong y(a\otimes b)$. Identify the simplification used in the discrete calculation.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-5)

### Comprehensive Problem 6

<div data-mb-exercise="ct-comprehensive-6">

Take the three-point space $X=\{u,w,v\}$ with open sets $\varnothing,W=\{w\},U=\{u,w\},V=\{v,w\},X$. Suppose a set-valued sheaf takes the value $\mathbb Z$ on both opens in $U,V$ and the value $\mathbb Z/2$ on $W$. Both restriction maps are reduction modulo $2$.

1. Write down the covering sieve generated by $\{U,V\}$. Use matching families to compute the sheaf sections over $X$ and their restriction to $U,V$.
2. Check why the other nonempty opens give no independent gluing conditions, and specify the value on the empty open.
3. Replace the local data by space-valued data $G(U)=G(V)=*$ and $G(W)=BC_2$, with both restrictions selecting a basepoint. Assume $G$ satisfies sheaf descent. Compute the homotopy type of $G(X)$ and compare it with the set obtained by first applying $\pi_0$ to the local values and then forming ordinary matching families.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-6)

## Set III — Higher Category Theory

### Comprehensive Problem 7

<div data-mb-exercise="ct-comprehensive-7">

Let $\mathcal C$ be the category of subsets of $\{a,b,c\}$ ordered by inclusion. Put $U=\{a,b\}$, $V=\{b,c\}$, and $T=\{a,b,c\}$. Interpret the same diagram using the nerve of [Chapter 17](17_simplicial_sets_and_quasicategories.md) and the cones of [Chapter 18](18_limits_adjunctions_in_infinity_categories.md).

1. Regard $\varnothing\to U\to T$ as an inner horn $\Lambda^2_1\to N(\mathcal C)$. Write down the long edge of a filler and explain why the nerve of an ordinary category has unique inner horn fillers.
2. Compute $hN(\mathcal C)$ and explain how this calculation recovers composition from a $2$-simplex.
3. For $D=(U\to T\leftarrow V)$, list the objects and nonidentity morphisms of the ordinary cone category. Find the terminal object of $N(\mathcal C)_{/N(D)}$ and write the resulting limit cone.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-7)

### Comprehensive Problem 8

<div data-mb-exercise="ct-comprehensive-8">

Compare inner and outer horns using $N([1])$ and $N(BC_2)$. Here $BC_2$ is the one-object groupoid, with nonidentity morphism $s$.

1. Write down which two edges are prescribed by $\Lambda^2_0$. Choose vertices $(0,1,0)$ in $N([1])$, specify the two edges, and check the requirements for a filler.
2. In $N(BC_2)$, take an outer horn of the same type, with prescribed edges $s$ and the identity. Compute the third edge required for a filler.
3. In an arbitrary Kan complex, start with an edge and specify two outer horns that construct its left and right inverses in the homotopy category. Explain why the inverses agree.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-8)

### Comprehensive Problem 9

<div data-mb-exercise="ct-comprehensive-9">

Suppose $S=[1]$. Take $F:S^{op}\to\mathbf{Cat}$ and set $F(0)=[1]$ and $F(1)=*$, with the restriction functor sending its unique object to $1\in[1]$. Use the notation for the Grothendieck construction from [Chapter 19](19_cartesian_fibrations_and_straightening.md).

1. List the three objects, all nonidentity morphisms, and their projections in $\int_S F$. Identify the two morphisms over $0\to1$.
2. Apply the mapping-space criterion for Cartesian edges to each of the two morphisms. If one fails, identify a test object on which the comparison map fails.
3. List the objects and nonidentity morphisms of the ordinary section category, then compute the category of Cartesian sections.
4. Compute $\lim_{S^{op}}F$. Explain which kind of section category it describes and which calculation in right Kan extension along $S^{op}\to *$ gives this result.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-9)

### Comprehensive Problem 10

<div data-mb-exercise="ct-comprehensive-10">

In $D(\mathbb Z)$ with homological indexing, place $A=\mathbb Z/2,B=\mathbb Z/4$ in degree $0$. Let $i:A\to B$ send $1$ to $2$, and let $q:B\to A$ be reduction modulo $2$.

1. Write down the mapping cones of $i,q$ and identify their values in the derived category using natural projections or inclusions.
2. Compute the fibers of the two morphisms and compare them with the ordinary kernels and cokernels in the heart.
3. Write the cofiber triangle determined by $i$ and prove its connecting morphism is nonzero.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-10)

## Set IV — Scope of External Theorems

### Comprehensive Problem 11

<div data-mb-exercise="ct-comprehensive-11">

Choose an external theorem used in the book. Locate the corresponding entry in the [dependencies on external theorems](THEOREM_DEPENDENCIES.md), then return to where it is used in the text.

1. State the precise use of each theorem.
2. Identify the sections needed to read the statement and one later argument that uses the theorem.
3. Determine which conclusions in the text would need weakening if the theorem were unavailable.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-11)

### Comprehensive Problem 12

<div data-mb-exercise="ct-comprehensive-12">

Equip the nerve of the ordinary category of sets with its cartesian symmetric monoidal structure. Consider multiplication in the group $S_3$.

1. Use the recovery of ordinary algebra objects to explain how the multiplication in $S_3$ gives an $E_1$-algebra.
2. Take two small disks of equal size inside a two-dimensional disk. Give a path for their centers that exchanges the two labeled inputs, and explain what this path gives in a mapping space involving the underlying object of the algebra.
3. Use the discrete mapping spaces of the target to determine whether this $E_1$-structure extends to an $E_2$-structure. Specify what data the argument would still give if the target were an arbitrary symmetric monoidal $\infty$-category.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-12)

## Set V — Further Structures and Higher-Categorical Problems

### Comprehensive Problem 13

<div data-mb-exercise="ct-comprehensive-13">

Let $\mathcal C$ be a small category.

1. Prove that $\widehat{\mathcal C}$ is locally presentable.
2. Explain why the representable presheaves form a strong generating family.
3. Suppose $\mathcal E$ is locally presentable and $L:\widehat{\mathcal C}\to\mathcal E$ preserves all small colimits. Use the adjoint functor theorem for locally presentable categories to decide whether it has a right adjoint.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-13)

### Comprehensive Problem 14

<div data-mb-exercise="ct-comprehensive-14">

Let $R$ be a ring.

1. Prove that $R\text{-}\mathbf{Mod}$ is a Grothendieck category.
2. For a morphism $f:M\to N$, write down its image and coimage and prove they are isomorphic.
3. Explain how the Gabriel–Popescu theorem relates general Grothendieck categories to module categories.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-14)

### Comprehensive Problem 15

<div data-mb-exercise="ct-comprehensive-15">

Compare three formulations of an $\infty$-adjunction.

1. State the formulation in terms of natural equivalences of mapping spaces.
2. State the formulation in terms of left and right representability of a correspondence.
3. Write down the low-dimensional data in the walking-adjunction and scaled-nerve formulation.
4. Explain how ordinary adjunctions embed in each of the three formulations.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-15)

### Comprehensive Problem 16

<div data-mb-exercise="ct-comprehensive-16">

Suppose $p:X\to S$ is a Cartesian fibration corresponding to $F:S^{op}\to\mathcal{Cat}_\infty$.

1. Construct the restriction $\alpha^*:X_t\to X_s$ associated to an edge $\alpha:s\to t$.
2. Prove that composite edges give $(\beta\alpha)^*\simeq\alpha^*\beta^*$.
3. State the description of Cartesian sections as limits.
4. Explain how the theorem organizes sheaf or descent data.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-16)

### Comprehensive Problem 17

<div data-mb-exercise="ct-comprehensive-17">

Let $k$ be a field. The chain complex $K$ has basis vectors $a$ in degree $1$ and basis vector $b$ in degree $0$, with $d(a)=b$. Give it the subcomplex filtration $0=F_{-1}K\subset F_0K=kb\subset F_1K=K$.

1. Write down the nonzero terms of $\operatorname{gr}_0 K$ and $\operatorname{gr}_1 K$ in homological indexing $E^1_{p,q}=H_{p+q}(\operatorname{gr}_p K)$.
2. Use the long exact sequence of the subcomplex to compute $d^1$. Explain what information the differential records that is absent from the two graded pieces.
3. Use convergence for a finite filtration to find $H_*(K)$, then verify it directly from the chain complex.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-17)

### Comprehensive Problem 18

<div data-mb-exercise="ct-comprehensive-18">

Relate presentable $\infty$-categories, toposes, and higher algebra.

1. Prove that representable presheaves are compact in $\mathcal P(C)$.
2. Explain how accessible localization covers both sheafification and Bousfield localization.
3. Use the presentable adjoint functor theorem to decide whether a functor preserving small colimits is a left adjoint.
4. Explain why the tensor product on $\operatorname{Pr}^L$ provides the setting for higher algebra in Chapter 22.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-18)

### Comprehensive Problem 19

<div data-mb-exercise="ct-comprehensive-19">

Relate coends, profunctors, and Morita theory.

1. Define a profunctor and write the coend formula for composition.
2. Use co-Yoneda to prove the unit laws for identity profunctors.
3. Explain how a functor $F$ gives the adjoint profunctors $F_*\dashv F^*$.
4. Compare composition of profunctors with the relative tensor product of bimodules.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-19)

### Comprehensive Problem 20

<div data-mb-exercise="ct-comprehensive-20">

Relate enriched profunctors, equipments, and base change.

1. Define enriched profunctors and write the enriched coend formula for composition.
2. Explain how companions and conjoints turn vertical functors into horizontal profunctors.
3. Prove that a pullback square satisfies Beck–Chevalley in the slice categories of sets.
4. Explain the relationship among indexed categories, Cartesian fibrations, and equipments.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-20)

### Comprehensive Problem 21

<div data-mb-exercise="ct-comprehensive-21">

Relate compact generation, Brown representability, and Bousfield localization.

1. Define a compactly generated stable presentable $\infty$-category.
2. Explain how Brown representability gives the existence of adjoints.
3. For a Bousfield localization $L$, construct $A_X\to X\to LX$.
4. Explain how smashing localizations differ from general Bousfield localizations.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-21)

### Comprehensive Problem 22

<div data-mb-exercise="ct-comprehensive-22">

Relate dg categories, compact objects, and derived Morita theory.

1. Define a small dg category as an $\operatorname{Ch}(k)$-enriched category and construct $H^0(\mathcal A)$.
2. Prove that the representable dg module $h_a$ is compact in $D(\mathcal A)$.
3. Compare quasi-equivalences with Morita equivalences.
4. For an ordinary algebra $A$, give the derived trace formula for Hochschild chains and explain what Morita invariance means.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-22)

### Comprehensive Problem 23

<div data-mb-exercise="ct-comprehensive-23">

Relate the six operations, the Beck–Chevalley condition, and Verdier duality.

1. Give the basic data of a stable coefficient system and the six-functor formalism.
2. Construct the ordinary base change morphism $g^*f_*\to f'_*g'^*$ for a Cartesian square.
3. Prove that the projection formula is closed under composition of morphisms.
4. In the recollement associated with an open–closed decomposition, prove that $j^*$ and $i^*$ are jointly conservative.
5. For dualizable $K$, prove $\mathbb D_X(K)\simeq K^\vee\otimes\omega_X$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-23)

### Comprehensive Problem 24

<div data-mb-exercise="ct-comprehensive-24">

Relate relative categories, model categories, and models of higher categories.

1. Define a relative category and an $\infty$-categorical localization.
2. Prove uniqueness from the universal property of localization.
3. Define a Dwyer–Kan equivalence and prove that it induces an equivalence of homotopy categories.
4. For a model category $\mathcal M$, explain how to compute the mapping spaces of $\mathcal M_\infty$ using cofibrant-fibrant objects.
5. Compare the roles of the quasi-category, simplicial category, and complete Segal space models.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-24)

### Comprehensive Problem 25

<div data-mb-exercise="ct-comprehensive-25">

Relate dg quotients, localizing invariants, and noncommutative motives.

1. Define an exact sequence of small stable idempotent-complete $\infty$-categories.
2. Explain how the Drinfeld quotient makes the objects of the dg subcategory zero in $H^0$.
3. Prove that a localizing invariant is an additive invariant.
4. State the universal property of $\operatorname{Mot}_{\operatorname{loc}}$ and deduce that equivalent motives have equivalent values under every localizing invariant.
5. For an algebra $R$ over a commutative ground ring $k$, explain $K(M_n(R))\simeq K(R)$ and $HH_k(M_n(R))\simeq HH_k(R)$ by means of an $k$-linear Morita equivalence.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-25)

### Comprehensive Problem 26

<div data-mb-exercise="ct-comprehensive-26">

Relate perverse sheaves, recollement, Verdier duality, and the six operations.

1. In the setting of Chapter 31, with a finite complex stratification and field coefficients, write the support and cosupport conditions for the middle perversity.
2. Use recollement to prove that restriction to strata is jointly conservative for a finite stratification.
3. Explain how open–closed decomposition glues t-structures.
4. Define the intermediate extension $j_{!*}$ and prove that the intermediate extension of a simple perverse sheaf is simple.
5. Prove the compatibility of Verdier duality with intermediate extension.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-26)

### Comprehensive Problem 27

<div data-mb-exercise="ct-comprehensive-27">

Relate Bousfield localization, compact generation, and chromatic homotopy.

1. Define Bousfield classes and their partial order.
2. Prove that a wedge gives the join of Bousfield classes.
3. State the coefficient ring of Morava $K(n)$ and the chromatic type of a finite spectrum.
4. State the thick subcategory theorem and the historical telescope conjecture, and describe the status of the comparison at each height.
5. Use the chromatic fracture square to prove detection of zero objects in $L_nX$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-27)

### Comprehensive Problem 28

<div data-mb-exercise="ct-comprehensive-28">

Relate $D$-modules, perverse sheaves, and the six operations.

1. Explain the relationship between a left $D_X$-module and a flat connection.
2. Define the characteristic variety and the holonomicity condition.
3. Compute the de Rham complex of the trivial connection.
4. State the variance of both functors of the Riemann–Hilbert correspondence on the hearts. Put $g=f^{an}$. In the algebraic regular holonomic setting, identify the sheaf operations on $g$ corresponding to $f_+$ and $f_D^!$, respectively.
5. Explain how Kashiwara equivalence describes the closed-support part of a recollement.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-28)

### Comprehensive Problem 29

<div data-mb-exercise="ct-comprehensive-29">

Relate derived stacks, QCoh, the cotangent complex, and formal moduli.

1. Define derived affine schemes and derived stacks.
2. Prove the formula for mapping spaces between derived affines.
3. Define $\operatorname{QCoh}(X)$ and prove that when $X=\operatorname{Spec}A$ it recovers $\operatorname{Mod}_A$.
4. Use representability of derivations to prove the transitivity triangle for cotangent complexes, then compute $L_{k/k[x]}$ for $k\to k[x]\to k$ ($x\mapsto0$).
5. State the Lurie–Pridham formal moduli theorem and explain the relation between the tangent and cotangent complexes.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-29)

### Comprehensive Problem 30

<div data-mb-exercise="ct-comprehensive-30">

Consider descent for modules along $\mathbb R\to\mathbb C$. Let $M$ be a complex vector space.

1. Check that $z\otimes w\mapsto(zw,z\overline w)$ gives $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\times\mathbb C$. Use the two components to write the Čech descent data, and identify the cocycle condition on the triple tensor product with a conjugate-linear involution $\sigma$.
2. Let $M^\sigma$ be the fixed real subspace. Give the unique decomposition $m=x+iy$ of any $m\in M$, with $x,y\in M^\sigma$. Check that this construction also recovers morphisms.
3. In the adjunction between extension and restriction of scalars, identify which functor must be conservative and which form of Barr–Beck gives descent. For the flat map $\mathbb Z\to\mathbb Q$, exhibit a morphism for which conservativity fails.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-30)

### Comprehensive Problem 31

<div data-mb-exercise="ct-comprehensive-31">

Relate Tannaka duality, QCoh, and derived stacks.

1. Define a neutral Tannakian category and a fiber functor.
2. Give the coend formula for the matrix coefficient coalgebra and explain its meaning.
3. For a connective commutative ring spectrum $R,A$, prove the higher Tannaka formula in the affine case
   $$
   \operatorname{Map}_{\operatorname{CAlg}}(R,A)\simeq
   \operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq .
   $$
4. Explain how Tannaka reconstruction is compatible with QCoh descent.
5. Explain how the classical case recovers $G$ from $\operatorname{QCoh}(BG)$ equipped with a chosen fiber functor. Use $k=\mathbb F_2$ and $G=C_2$ to explain what finiteness condition is used in choosing representations.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-31)

### Comprehensive Problem 32

<div data-mb-exercise="ct-comprehensive-32">

Relate tensor triangular geometry, perfect complexes, and chromatic homotopy.

1. Define a tt-category, a thick tensor ideal, and a prime tensor ideal.
2. Define the Balmer spectrum and the support of an object, and prove the tensor product formula for support.
3. State Balmer's classification theorem.
4. Explain the relationship between $\operatorname{Spc}(\operatorname{Perf}(R))$ and $\operatorname{Spec}R$.
5. Explain how chromatic types of finite spectra give examples of tensor triangular geometry.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-32)

### Comprehensive Problem 33

<div data-mb-exercise="ct-comprehensive-33">

Relate $K$-theory, $THH$, $TC$, and the cyclotomic trace.

1. Explain the definition of $THH$ as a spectrum-valued trace.
2. Describe the circle action and cyclotomic structure on $THH$.
3. Give the integral fiber formula for $TC$. For a bounded-below underlying spectrum, give the comparison after $p$-completion.
4. State the cyclotomic trace and the Dundas–Goodwillie–McCarthy theorem.
5. Explain why trace methods give a theory of natural transformations in the setting of noncommutative motives.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-33)

### Comprehensive Problem 34

<div data-mb-exercise="ct-comprehensive-34">

Relate Goodwillie calculus, stabilization, and operads.

1. Define an $n$-excisive functor and its Goodwillie approximation $P_nF$.
2. Define $D_nF$ and an $n$-homogeneous functor.
3. Use the reduced $1$-excisive condition to prove $\operatorname{cr}_2F=0$.
4. For reduced finitary functors from pointed spaces, give the formula for the homogeneous layer when the target is spectra and when it is pointed spaces.
5. State the chain rule and explain why it produces an operad structure.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-34)

### Comprehensive Problem 35

<div data-mb-exercise="ct-comprehensive-35">

Relate motivic homotopy, $\mathbb A^1$-localization, and the six operations. Take the base scheme $S$ to be Noetherian of finite dimension.

1. Define motivic spaces $\mathbf H(S)$ starting from $\operatorname{Sm}_S$.
2. Prove that $\mathbf H(S)$ is presentable and characterize the local objects.
3. Define the Tate sphere and $\mathbf{SH}(S)$.
4. State the motivic localization triangle and homotopy purity.
5. Explain how compact generators detect objects and morphisms. Explain why conservativity of a realization functor is an additional hypothesis.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-35)

### Comprehensive Problem 36

<div data-mb-exercise="ct-comprehensive-36">

Relate categorical logic, dependent types, and univalence.

1. Define the subobject fibration and explain substitution of predicates.
2. Construct $\exists_f\dashv f^*$ in a regular category.
3. Prove $\Sigma_f\dashv f^*$ and explain the type-theoretic meaning of $\Pi_f$.
4. Explain contexts, types, and terms using a comprehension category.
5. Write the canonical map that univalence requires to be an equivalence. Explain how an equivalence of types then supplies a term of an identity type in the universe.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-36)

### Comprehensive Problem 37

<div data-mb-exercise="ct-comprehensive-37">

Relate $E_n$-algebras, factorization homology, and Hochschild homology.

1. Define $\operatorname{Disk}_n$ and an $E_n$-algebra.
2. Write the left Kan extension formula for factorization homology.
3. Prove $\int_{\mathbb R^n}A\simeq A$ and the formula for disjoint unions.
4. State excision for factorization homology and explain how it is used in computations.
5. Use the cyclic bar object to compute the set-valued and space-valued circle homologies of a discrete group $C_3$. Then use nonabelian Poincaré duality to explain why $\operatorname{Map}(S^1,BC_3)$ occurs.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-37)

### Comprehensive Problem 38

<div data-mb-exercise="ct-comprehensive-38">

Relate condensed sets, solid modules, and derived categories.

1. Define the site $\operatorname{ProFin}$ and a condensed set.
2. Prove that discrete sets embed fully faithfully into condensed sets.
3. Explain the consequences of condensed abelian groups forming a Grothendieck abelian category.
4. Define solidification, the solid tensor product, and solid modules.
5. State the stable localization in 43.16 and explain how to detect its essential image by homology.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-38)

### Comprehensive Problem 39

<div data-mb-exercise="ct-comprehensive-39">

Relate syntactic categories, classifying toposes, and triposes.

1. Define the syntactic category of a finite-limit theory and state its universal property.
2. Define the classifying topos of a geometric theory.
3. Prove uniqueness of the classifying topos up to equivalence.
4. Define the generic model and explain how any model is obtained by pulling it back.
5. Define a tripos and a generic predicate, and explain the role of the tripos-to-topos construction.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-39)

### Comprehensive Problem 40

<div data-mb-exercise="ct-comprehensive-40">

Relate the calculus of relations, regular logic, and exact completion.

1. Define relations and their composition in a regular category.
2. Prove that in sets this recovers ordinary composition of relations.
3. Prove that graph relations of morphisms satisfy $\Gamma_g\circ\Gamma_f=\Gamma_{gf}$.
4. Compare the inputs and universal properties of $\mathrm{ex/reg}$ and $\mathrm{ex/lex}$. Prove that the $\mathrm{ex/reg}$-completion of an already Barr-exact category is equivalent to that category.
5. Explain how an allegory abstracts the relational calculus of regular logic.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-40)

### Comprehensive Problem 41

<div data-mb-exercise="ct-comprehensive-41">

Relate cohesive toposes, modalities, and cohomology.

1. Give the string of adjoints of a cohesive $\infty$-topos.
2. Define the three modalities $\int,\flat,\sharp$.
3. Prove that $\flat$ are idempotent when $\operatorname{Disc}$ are fully faithful.
4. For two sections of the same type over a context $\Gamma$, give the identity type using the relative diagonal. Explain why a left exact modality preserves this pullback.
5. Use $\Pi\dashv\operatorname{Disc}$ to derive the cohomology formula on shape. In the simplicial-space model, let $X$ be the simplicial space obtained by taking the nerve of $BC_2$ discretely in each degree. Compute the first cohomology set with constant classifying object $\operatorname{Disc}K(\mathbb Z,1)$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-41)

### Comprehensive Problem 42

<div data-mb-exercise="ct-comprehensive-42">

Relate exit-path categories, constructible sheaves, and stratified factorization homology.

1. Define a conically stratified space and an exit path.
2. Define $\operatorname{Exit}(X)$ and prove that the one-stratum case recovers the fundamental $\infty$-groupoid.
3. State the exit-path classification of hyperconstructible hypersheaves, and specify when ordinary constructible sheaves can be used directly.
4. Write down the open–closed gluing data. Suppose a local system on the punctured disk is given by a complex $M$ with monodromy $T$. Compute the gluing target and the costalk at the closed point.
5. Explain how stratified factorization homology generalizes ordinary factorization homology.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-42)

### Comprehensive Problem 43

<div data-mb-exercise="ct-comprehensive-43">

Relate higher Morita theory, traces, and $E_n$-Koszul duality. For $k$-linear computations, take $k$ to be a field.

1. Define the objects and 1-morphisms of $\operatorname{Alg}_n(C)$.
2. Explain how bimodules compose when $n=1$ and which bimodule maps must be kept to recover the ordinary Morita bicategory.
3. Use the Morita equivalence in Example 22.U to compute $HH_0(M_n(k))$, then verify the result directly using the matrix trace and the quotient by commutators. If the characteristic of $k$ divides $n$, identify the image of the identity matrix in the quotient.
4. State the relation between the Morita trace, $HH(A)$, and $\int_{S^1}A$.
5. Define the $E_n$-Koszul dual and compute $\mathbb 1^!$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-43)

### Comprehensive Problem 44

<div data-mb-exercise="ct-comprehensive-44">

Use homological indexing in the derived $\infty$-category $D(\mathbb Z)$. Let $A$ be $\mathbb Z$ concentrated in degree $0$, and take the diagram $0\leftarrow A\to0$. Follow [Chapter 49](49_derivators_homotopy_kan_extensions_and_stable_derivators.md) in distinguishing coherent and underlying diagrams.

1. Define a prederivator and a derivator.
2. Explain the restriction functor $u^*$ and the homotopy Kan extensions $u_!,u_*$.
3. Compute the homotopy pushout by taking homotopy left Kan extension along the indexing category $I\to *$. What result do you get if you instead take the ordinary pushout of the underlying diagram in $hD(\mathbb Z)$?
4. Use stability to decide whether the homotopy pushout square is also a homotopy pullback. Check by taking the homotopy pullback of the two copies of $0$ over the homotopy pushout.
5. From the $\infty$-category $C$ construct $\mathbb D_C$ and prove $\mathbb D_C(*)\simeq hC$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-44)

### Comprehensive Problem 45

<div data-mb-exercise="ct-comprehensive-45">

Relate stacks, torsors, gerbes, and nonabelian cohomology.

1. Define a groupoid-valued prestack and a stack.
2. Write down the descent data and explain what effective gluing means in the stack condition.
3. Define an $G$-torsor and the classifying stack $BG$.
4. Explain the relations between $H^1(U,G)$ and torsors and between $H^2(U,A)$ and banded gerbes. For a banded gerbe, state when its cohomology class is zero.
5. Explain how 1-stacks embed into higher stacks.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-45)

### Comprehensive Problem 46

<div data-mb-exercise="ct-comprehensive-46">

Relate effective descent, Barr–Beck, and categorical Galois theory.

1. Define the descent category of $p:E\to B$.
2. Define an effective descent morphism.
3. Write down the monad in the criterion for effective descent and explain how its algebras encode descent data. Which morphisms in a Barr-exact category are effective descent morphisms?
4. Define coverings, trivial coverings, and normal extensions.
5. Explain the relationship between descent data and Galois group actions for a finite Galois extension.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-46)

### Comprehensive Problem 47

<div data-mb-exercise="ct-comprehensive-47">

Compare $P(X)=1\sqcup X^2$ and $Q(X)=1\sqcup(X^2/\Sigma_2)$. Take $U=\{0,1\}$ and $V=\{a,b,c\}$ with their unique maps to the singleton $1$. Use the shapes and labelings of [Chapter 52](52_polynomial_functors_species_analytic_functors_and_w_types.md).

1. Recall the polynomial functor associated to $I\leftarrow E\to B\to J$. Set $I=J=1$ and describe the shapes of $P$ and the input positions of each shape.
2. Write the coordinate formula for $P(U\times V)\to P(U)\times_{P(1)}P(V)$ and count the elements in the two sets.
3. Give a species whose analytic functor is $Q$, and describe the action of the symmetry group of the binary shape on its labels.
4. Compute the source and target cardinalities of $Q(U\times V)\to Q(U)\times_{Q(1)}Q(V)$ and identify the target point with two preimages.
5. Prove that the natural numbers object is the W-type for the functor $X\mapsto1+X$.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-47)

### Comprehensive Problem 48

<div data-mb-exercise="ct-comprehensive-48">

Relate $\infty$-cosmoi, homotopy 2-categories, and model-independent higher category theory.

1. Define an $\infty$-cosmos.
2. Define the homotopy 2-category $\mathcal K_2$.
3. Define equivalences, isofibrations, and adjunctions in an $\infty$-cosmos.
4. Prove that left adjoints preserve representable colimits.
5. Explain why $\infty$-cosmoi support model-independent higher category theory.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-48)

### Comprehensive Problem 49

<div data-mb-exercise="ct-comprehensive-49">

Relate orthogonality, factorization systems, and local objects.

1. Define $f\perp g$ and ${}^\perp\mathcal S,\mathcal S^\perp$.
2. Define an orthogonal factorization system and prove that factorizations are unique up to unique isomorphism.
3. Prove that surjections and injections form an orthogonal factorization system in $\mathbf{Set}$.
4. Characterize $\mathcal S$-local objects by orthogonality.
5. Define a weak factorization system and explain its relationship to an orthogonal factorization system.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-49)

### Comprehensive Problem 50

<div data-mb-exercise="ct-comprehensive-50">

Relate sketches, doctrines, and algebraic theories.

1. Define a sketch and its models.
2. Describe the category of models of an empty sketch.
3. Define a finite-product theory and explain the finite-product theory of group objects.
4. Define a doctrine and explain how its strength affects the conditions on models.
5. Explain why small categories can be presented by a finite-limit sketch. Use the presentability theorem to decide whether the category of small categories is locally finitely presentable.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-50)

### Comprehensive Problem 51

<div data-mb-exercise="ct-comprehensive-51">

Set $X=\{0,1\}$. Let $\mathcal C$ be the full subcategory of $\mathbf{Set}$ on the object $X$, and let $e:X\to X$ be the constant function with value $0$. Use [Chapter 56](56_idempotents_karoubi_envelopes_and_absolute_colimits.md) to compute $\operatorname{Kar}(\mathcal C)$.

1. List every idempotent in $\mathcal C$. Determine whether $e$ splits in $\mathcal C$, then give its splitting in $\mathbf{Set}$.
2. Prove that the splitting object is unique up to a unique isomorphism compatible with the splitting data.
3. Send each object $(X,d)$ of $\operatorname{Kar}(\mathcal C)$ to the image set $\operatorname{im}(d)$. Prove that restricting morphisms to these images defines a fully faithful functor and list the isomorphism classes of objects.
4. Prove that $\operatorname{Kar}(\mathcal C)$ is idempotent-complete.
5. Determine whether $\operatorname{id}_X,e$ has a coequalizer in $\mathcal C$. Give all the split coequalizer data in $\operatorname{Kar}(\mathcal C)$ and explain absoluteness.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-51)

### Comprehensive Problem 52

<div data-mb-exercise="ct-comprehensive-52">

Relate cofinality, reflective subcategories, Kan extensions, and monadic adjunctions.

1. Define a cofinal functor and prove that a functor with a left adjoint is cofinal.
2. Use cofinality to explain how a smaller comma category can compute a pointwise left Kan extension.
3. Define a reflective subcategory and prove that its colimits can be obtained by reflecting colimits of the ambient category.
4. Construct the Kleisli adjunction from a monad and show that it recovers the original monad.
5. Construct the Eilenberg–Moore free–forgetful adjunction from a monad and prove that the Kleisli category embeds fully faithfully into the Eilenberg–Moore category.

</div>

[View the solution](COMPREHENSIVE_SOLUTIONS.md#comprehensive-problem-52)
