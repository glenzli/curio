# Volume II. Solutions and Supplementary Notes for Instructors

By Glen Li and GPT 6.2 Sol

## How to Use These Solutions

The main-chapter exercises follow their chapter order and original numbering. The later sections develop important derivations and give solutions for the structure theorems and the proof appendices. [Solutions index for the entire book](../SOLUTIONS.md)

## Main-Chapter Exercises

### Prologue

[Return to the exercises](00_preface_and_scope.md#exercises)

<div data-mb-solution="v2-0-1-answer" data-mb-for="v2-0-1">

**0.1.** For each profinite test space $S$, precomposition with the Dirac map gives the arrow

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z^\square[S],M)
\longrightarrow
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],M)
\cong M(S)
$$

which must be an isomorphism. This criterion on the heart requires every section over $S$ to extend uniquely to the integer-valued measure object. [Volume I, Chapter 12](../volume-1/12_solid_abelian_groups.md)

</div>

<div data-mb-solution="v2-0-2-answer" data-mb-for="v2-0-2">

**0.2.** The group $\mathbb Z^\square[S]$ is the condensed dual of the free abelian group $C(S,\mathbb Z)$. A choice of basis $(b_i)_{i\in I}$ for $C(S,\mathbb Z)$ writes the dual elements in coordinates $(\varphi(b_i))_{i\in I}$. Replacing the basis vector $b_1$ by $-b_1$ reverses the sign of the first coordinate.

</div>

<div data-mb-solution="v2-0-3-answer" data-mb-for="v2-0-3">

**0.3.** The ordinary tensor product $M\otimes N$ represents bilinear maps in $\mathbf{CondAb}$. The solid tensor product on the heart is $(M\otimes N)^\square$. The derived solid tensor product first forms $M\otimes_{\mathbb Z}^{L}N$ in the ambient derived category and then applies $L^\square$. S26, Theorem 6.2, compares this derived tensor product with the total left derived functor of the tensor product on the heart.

</div>

### Chapter 1

[Return to the exercises](01_solid_derived_categories.md#exercises)

<div data-mb-solution="v2-1-1-answer" data-mb-for="v2-1-1">

**1.1.** Apply $R\operatorname{Hom}(-,C)$, contravariant in its first variable, to $\mathbb Z[\underline S]\to\mathbb Z^\square[S]\to K_S$. The restriction arrow in Definition 1.1 has fiber $R\operatorname{Hom}(K_S,C)$. The restriction is thus an equivalence precisely when the fiber is zero.

</div>

<div data-mb-solution="v2-1-2-answer" data-mb-for="v2-1-2">

**1.2.** For finite discrete $S$, each point gives a clopen singleton. An integer-valued measure is determined by the weights of these singletons, and their Dirac measures form the standard basis. Thus $\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ is an isomorphism and $K_S\simeq0$. Both sides are zero for the empty set.

</div>

<div data-mb-solution="v2-1-3-answer" data-mb-for="v2-1-3">

**1.3.** For every $S$,
$R\operatorname{Hom}(K_S,C[n])\simeq R\operatorname{Hom}(K_S,C)[n]$.
If $C$ is solid, the right-hand side vanishes. Hence $C[n]$ is solid by Proposition 1.4.

</div>

<div data-mb-solution="v2-1-4-answer" data-mb-for="v2-1-4">

**1.4.** Regard $M$ as a complex in degree zero. For each solid complex $C$, precomposition with the unit $M[0]\to L^\square(M[0])$ gives
$\operatorname{Map}(L^\square(M[0]),C)\simeq\operatorname{Map}(M[0],C)$.
Thus every $M[0]\to C$ factors through the unit, with contractible space of factorizations. On the heart the corresponding unit is $M\to M^\square$. For each solid abelian group $N$, it gives
$\operatorname{Hom}(M^\square,N)\cong\operatorname{Hom}(M,N)$.

</div>

### Chapter 2

[Return to the exercises](02_solid_rings_and_modules.md#exercises)

<div data-mb-solution="v2-2-1-answer" data-mb-for="v2-2-1">

**2.1.** By 1.2, the measure objects of the two finite test spaces are finite free condensed groups on $S,T$. They are finite direct sums of the tensor unit $\underline{\mathbb Z}$. Their ordinary derived tensor product is therefore the sum of copies of the unit indexed by $S\times T$ in degree zero. That finite direct sum is already solid, so its solidification unit is an equivalence. On the standard bases the multiplication formula is
$[s]\otimes[t]\mapsto[(s,t)]$.

</div>

<div data-mb-solution="v2-2-2-answer" data-mb-for="v2-2-2">

**2.2.** Let $\mu:R\otimes^\square R\to R$ be multiplication and let $\alpha$ be the associativity constraint on
$(R\otimes^\square R)\otimes^\square R\to R\otimes^\square(R\otimes^\square R)$
The associativity diagram asks the two composites from the former object to $R$ to agree.

$$
\mu\circ(\mu\otimes^\square\operatorname{id})
=\mu\circ(\operatorname{id}\otimes^\square\mu)\circ\alpha .
$$

</div>

<div data-mb-solution="v2-2-3-answer" data-mb-for="v2-2-3">

**2.3.** Take $I=J=\mathbb N$. The coordinate map sends the finite sum of pure tensors $\sum_{k=1}^r a_k\otimes b_k$ to the matrix $\sum_{k=1}^r((a_k)_i(b_k)_j)_{i,j}$. Its columns lie in the subspace of $\mathbb Q^{\mathbb N}$ spanned by $a_1,\ldots,a_r$. The columns of the infinite identity matrix are linearly independent, so that matrix is not in the image. The calculation also tests the unit from the ordinary condensed tensor product to the solid tensor product. [Volume I, Example 13.4A](../volume-1/13_solid_tensor_products.md)

</div>

<div data-mb-solution="v2-2-4-answer" data-mb-for="v2-2-4">

**2.4.** Give $\mathbb Z$ the $p$-adic topology. A continuous ring map to a complete Hausdorff $p$-adic topological ring takes $p$-adic Cauchy sequences to Cauchy sequences. The difference of two sequences approximating the same element of $\mathbb Z_p$ tends to zero. Taking the limits of their images gives the unique continuous extension. Solidification has a separate universal property. Any morphism to a solid condensed abelian group factors uniquely through the unit $M\to M^\square$. In Example 2.8, $M=\underline{\mathbb Z}$ is already solid, while $p$-adic completion gives
$\underline{\mathbb Z_p}$.

</div>

### Chapter 3

[Return to the exercises](03_analytic_rings_formal_conditions.md#exercises)

<div data-mb-solution="v2-3-1-answer" data-mb-for="v2-3-1">

**3.1.** The empty product is terminal in the category of $A$-modules, hence is the zero module. Apply the finite-disjoint-union condition of Definition 3.1 to the empty family to get $\mathcal M[\varnothing]\cong0$.

</div>

<div data-mb-solution="v2-3-2-answer" data-mb-for="v2-3-2">

**3.2.** Apply $R\underline{\operatorname{Hom}}_A(-,C)$ to $A[\underline S]\to\mathcal M[S]\to K_S^{\mathcal M}$. In the derived category of condensed abelian groups, $R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)$ is the fiber of restriction. By stability the fiber vanishes precisely when restriction is an equivalence. The Hom here is internal derived Hom.

</div>

<div data-mb-solution="v2-3-3-answer" data-mb-for="v2-3-3">

**3.3.** A single $\mathcal M[T][0]$ is one kind of input to Definition 3.3. The full test also includes arbitrary set-indexed direct sums and complexes in nonnegative homological degrees with compatible differentials. The two derived Hom functors are exact in the second variable, so finite direct sums and finite cofibers can be handled successively. For infinite direct sums and unbounded complexes, one must also check that the comparison commutes with the pertinent limits or colimits. Testing individual terms does not establish that.

</div>

<div data-mb-solution="v2-3-4-answer" data-mb-for="v2-3-4">

**3.4.** S26, Theorem 5.8(i), says that solid objects are closed under direct sums, kernels, and cokernels in condensed abelian groups, and identifies solidification of $\mathbb Z[\underline S]$ with $\mathbb Z^\square[S]$. Thus the terms of the test complex in Definition 3.3 are solid, and so is its cohomology. Theorem 5.8(ii) identifies such complexes as objects of $D(\mathbf{Solid})$. Corollary 6.1(iv) in the same lectures then gives the internal derived Hom equivalence required by the axiom. [Scholze's lectures](https://arxiv.org/abs/2605.03658v1)

</div>

<div data-mb-solution="v2-3-5-answer" data-mb-for="v2-3-5">

**3.5.** Both $\mathcal M[S]$ and $\mathcal M[T]$ are projective generators in the heart. To left-derive the tensor product on the heart, use the two objects themselves as projective resolutions in degree zero. That calculation gives an object in degree zero. The stable tensor product of this pair is computed by §4.4 as $L_{(A,\mathcal M)}A[\underline{S\times T}]$. Comparing the two computations requires that the higher homology of this analyticization vanish. That is the condition in Warning 3.6.

</div>

### Chapter 4

[Return to the exercises](04_analyticization_and_bousfield_localization.md#exercises)

<div data-mb-solution="v2-4-1-answer" data-mb-for="v2-4-1">

**4.1.** Put $Q=\operatorname{cofib}(C\to LC)$. For a local object $N$, Universal Property 4.4 makes $R\operatorname{Hom}_A(LC,N)\to R\operatorname{Hom}_A(C,N)$ an equivalence. Its fiber gives $R\operatorname{Hom}_A(Q,N)\simeq0$.

</div>

<div data-mb-solution="v2-4-2-answer" data-mb-for="v2-4-2">

**4.2.** For $(A,\mathcal M)=(\underline{\mathbb Z},\mathbb Z^\square)$, the cofiber $K_S^{\mathcal M}$ is the following object from Chapter 1.
$\operatorname{cofib}(\mathbb Z[\underline S]\to\mathbb Z^\square[S])$.
For finite discrete $S$ it vanishes.

</div>

<div data-mb-solution="v2-4-3-answer" data-mb-for="v2-4-3">

**4.3.** Ordinary derived tensor can leave the local subcategory. Take distinct primes $p,\ell$ as in Example 2.10. On the point, $H^0$ of the ordinary tensor product contains the nonzero pure tensor $1\otimes1$, while its solidification is zero. If the ordinary derived tensor product were already local, the reflection would be an equivalence on it, contrary to the calculation on the point. For a general local equivalence $a:X\to X'$, put $K=\operatorname{cofib}(a)$. Then
$\operatorname{cofib}(a\otimes_A^L Y)\simeq K\otimes_A^L Y$.
The tensor-ideal property makes analyticization of the latter cofiber vanish. The argument allows replacement of representatives in both variables, so Formula 4.7 gives the compatible tensor product. [Details on the tensor ideal](#2-tensor-ideals-and-monoidal-descent)

</div>

<div data-mb-solution="v2-4-4-answer" data-mb-for="v2-4-4">

**4.4.** Both reflections are left adjoints. In the stable setting locality can be tested by a mapping spectrum or by the mapping spaces of all integer shifts. The reflection on the heart uses ordinary Hom and gives the universal property on objects in degree zero. For an analytic ring, Theorem 3.5(4) identifies the stable reflection as the total left derived functor of the reflection on the heart. Place $M$ in degree zero. One then recovers the reflection on the heart from $H^0(LM[0])$. This determines only degree-zero cohomology.

</div>

### Chapter 5

[Return to the exercises](05_liquid_vector_spaces.md#exercises)

<div data-mb-solution="v2-5-1-answer" data-mb-for="v2-5-1">

**5.1.** A finite $S$ is itself a finite quotient. Its balls are given by
$\{(a_s)_{s\in S}\mid\sum_{s\in S}|a_s|^q\le C\}$.
If $s\in S$, then $\delta_s$ has $q$-mass $1$ and lies in the ball of radius $C=1$.

</div>

<div data-mb-solution="v2-5-2-answer" data-mb-for="v2-5-2">

**5.2.** The free-object adjunction writes $V(S)$ as
$\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],V)$,
Precompose with the Dirac map to obtain the extension criterion of Definition 5.2. If $V$ is already a condensed real module, precomposition with $\underline{\mathbb R}[\underline S]\to\mathcal M_{<p}[S]$ in condensed real modules again identifies the target with $V(S)$. The two Hom groups are taken in condensed abelian groups and condensed real modules, respectively. Definition 5.2 allows $S$ to range over all profinite spaces. Theorem 5.3(2) gives the equivalence of the tests.

</div>

<div data-mb-solution="v2-5-3-answer" data-mb-for="v2-5-3">

**5.3.** Let $s$ be a continuous section of $q$. For a continuous parameter map $u:S\to E''$, the composite $s\circ u$ already gives a lift over all of $S$. The identity cover suffices. The section need not be linear.

</div>

<div data-mb-solution="v2-5-4-answer" data-mb-for="v2-5-4">

**5.4.** Put $Z^q=\ker d^q$ and $B^q=\operatorname{im}d^{q-1}$. Closed range makes $B^q$ a closed Fréchet subspace and $Z^q/B^q$ a Fréchet quotient. Apply the Fréchet open mapping theorem to $E^{q-1}\twoheadrightarrow B^q$ and $Z^q\twoheadrightarrow Z^q/B^q$ separately. Proposition 5.10 supplies profinite parameter lifts for both open surjections. Condensing the first and following it by $\underline{B^q}\hookrightarrow\underline{Z^q}$ gives the condensed image $\operatorname{im}\underline{d^{q-1}}=\underline{B^q}$. The condensed second surjection has kernel $\underline{B^q}$, so the cokernel is $\underline{Z^q/B^q}$.

</div>

<div data-mb-solution="v2-5-5-answer" data-mb-for="v2-5-5">

**5.5.** The target measure module on the point is $\underline{\mathbb R}$. S26, Corollary 6.1(iii), gives $L^\square(\underline{\mathbb R})\simeq0$, whereas $\underline{\mathbb R}\ne0$. As a condensed module over the integers it fails the source analytic-module condition, so the inclusion of base rings fails the criterion for a morphism of analytic rings.

</div>

<div data-mb-solution="v2-5-6-answer" data-mb-for="v2-5-6">

**5.6.** A parent cylinder of weight $m$ contributes after refinement
$(\theta m)^q+((1-\theta)m)^q=m^q(\theta^q+(1-\theta)^q)$.
The initial mass is $1$, so the $q$-mass at level $n$ is $(\theta^q+(1-\theta)^q)^n$. If $0<\theta<1$, then $0<q<1$ gives $\theta^q>\theta$ and $(1-\theta)^q>1-\theta$. Thus the $q$-mass grows by a factor greater than $1$ at each level. For $\theta=0$ or $1$, the $q$-mass at every level is $1$.

</div>

### Chapter 6

[Return to the exercises](06_discrete_huber_pairs_and_analytic_rings.md#exercises)

<div data-mb-solution="v2-6-1-answer" data-mb-for="v2-6-1">

**6.1.** With zero adjoined to the ordered value group, the conditions are $|ab|=|a||b|$ and $|a+b|\le\max(|a|,|b|)$, together with $|0|=0$ and $|1|=1$.

</div>

<div data-mb-solution="v2-6-2-answer" data-mb-for="v2-6-2">

**6.2.** The condition $|f(x)|\ne0$ makes its value invertible. The extended value of $a/f^k$ must be $|a(x)|\,|f(x)|^{-k}$, and the equivalence of fractions and multiplicativity make it well-defined. Taking $a=g$ and $k=1$ makes $|g(x)|\le|f(x)|$ equivalent to $|g(x)/f(x)|\le1$. The latter is the condition for $g/f$ to lie in the local bounded subring.

</div>

<div data-mb-solution="v2-6-3-answer" data-mb-for="v2-6-3">

**6.3.** The trivial valuation takes value $1$ on every nonzero integer. The normalized $p$-adic valuation satisfies $|p|_p=p^{-1}$, and the valuation supported at $(p)$ factors through $\mathbb Z\to\mathbb F_p$, so $|p|=0$. All three have values at most $1$ on integers. The usual Archimedean absolute value satisfies $|2|=2$, contrary both to boundedness on integers and to
$|1+1|\le\max(|1|,|1|)$.

</div>

<div data-mb-solution="v2-6-4-answer" data-mb-for="v2-6-4">

**6.4.** Both local units restrict to the unit on the intersection. Choose the identity identification there. By categorical descent in Theorem 6.5 and the two-open calculation of Appendix Y, the glued object is the global unit.

The two arrows of the sequence of abelian groups can be $n\mapsto(n,n)$ and $(x,y)\mapsto y-x$. If $x=y$, the reduced denominator of their common value must be both a power of $2$ and a power of $3$. It is therefore an integer. To write $n/(2^a3^b)$ as a difference of restrictions, choose integers $u,v$ satisfying $u2^a+v3^b=1$. Then

$$
\frac{n}{2^a3^b}=\frac{nu}{3^b}-\left(-\frac{nv}{2^a}\right).
$$

This proves surjectivity. Categorical descent also reconstructs the mapping spaces between objects.

</div>

### Chapter 7

[Return to the exercises](07_coherent_duality_and_f_shriek.md#exercises)

<div data-mb-solution="v2-7-1-answer" data-mb-for="v2-7-1">

**7.1.** In the setting of Chapter 7, properness makes the comparison open immersion $j$ an isomorphism by S26, Proposition 9.6. Then $j_!$ is the identity and $f_!$ reduces to the pushforward $f_*$. On the affine line ordinary affine pushforward for quasi-coherent sheaves gives $\mathbb Z[T]$ in degree zero. The compactly supported pushforward of Example 7.3 is computed by the two-term complex $\mathbb Z[T]\to\mathbb Z((T^{-1}))$ in degrees $0,1$. The map is injective, so the only nonzero cohomology is in degree $1$ and equals its condensed cokernel. [S26, Proposition 9.6](https://arxiv.org/html/2605.03658v1)

</div>

<div data-mb-solution="v2-7-2-answer" data-mb-for="v2-7-2">

**7.2.** The object $M$ is a module over the base $\mathbb Z^\square$. Derived base change along $\mathbb Z^\square\to A^\square$ makes $f^*M$ a $A^\square$-module, so it can form $\otimes_{A^\square}^L$ with $N$. After applying $f_!$, both sides lie in $D(\mathbb Z^\square)$.

</div>

<div data-mb-solution="v2-7-3-answer" data-mb-for="v2-7-3">

**7.3.** In the relative analytic chart $T$ can satisfy $|T|>1$. For example, take $T\mapsto\ell^{-1}\in\mathbb Q_\ell$. This gives a point outside the rational open $|T|\le1$. Example 7.3 uses the variable $T^{-1}$ at infinity. Evaluation on the point is exact, so the value of the quotient there can be computed in ordinary abelian groups. A Laurent series has finitely many terms in nonnegative powers of $T$. Subtracting that polynomial leaves a unique representative in $T^{-1}\mathbb Z[[T^{-1}]]$.

</div>

<div data-mb-solution="v2-7-4-answer" data-mb-for="v2-7-4">

**7.4.** Take a prime $p$. In degrees $-1,0$ place
$[\underline{\mathbb Z}\xrightarrow{p}\underline{\mathbb Z}]$,
This is a solid projective resolution of $\underline{\mathbb Z/p}$. The solid tensor product with $\underline{\mathbb Z/p}$ makes the differential given by multiplication by $p$ zero. The cohomology in each of degrees $-1$ and $0$ is $\underline{\mathbb Z/p}$. Tensoring only in the heart keeps the latter and omits the first Tor term.

</div>

### Chapter 8

[Return to the exercises](08_complex_geometry_language.md#exercises)

<div data-mb-solution="v2-8-1-answer" data-mb-for="v2-8-1">

**8.1.** Linear duality of complex vector spaces is exact, so $H^{-i}$ of the left-hand side is $H^i(X,\mathcal F)^\vee$. For the shift one has $H^{-i}(C[n])=H^{n-i}(C)$, and $R\Gamma(X,R\mathcal Hom_X(\mathcal F,\omega_X))$ computes global derived Hom. Taking degree $-i$ cohomology on the right therefore gives global
$\operatorname{Ext}_X^{n-i}(\mathcal F,\omega_X)$.

</div>

<div data-mb-solution="v2-8-2-answer" data-mb-for="v2-8-2">

**8.2.** Use the complex with one copy of $\mathbb C$ in every nonnegative cohomological degree and zero differential. Its cohomology is finite-dimensional in each degree and is nonzero in arbitrarily high degrees. A perfect complex over a field has a bounded representative of finite-dimensional vector spaces. This complex is not perfect.

</div>

<div data-mb-solution="v2-8-3-answer" data-mb-for="v2-8-3">

**8.3.** In a curve chart centered at $z$, the free resolution of the point-supported sheaf is
$0\to\mathcal O_X\xrightarrow{z}\mathcal O_X\to\mathbb C_x\to0$.
Apply $\mathcal Hom_X(-,\omega_X)$ to its first two terms. The arrows reverse and give $\omega_X\xrightarrow{z}\omega_X$ in degrees $0,1$. In the local ring at $x$, the element $z$ is a non-zero-divisor and $\omega_X$ is free of rank one. Thus multiplication by $z$ is injective and its cokernel $\omega_X/z\omega_X$ is one-dimensional there. At the other points of the chart $z$ is invertible and the cokernel vanishes. Only the point-supported cohomology sheaf in degree $1$ remains.

</div>

<div data-mb-solution="v2-8-4-answer" data-mb-for="v2-8-4">

**8.4.** CS26 GAGA begins with a proper finite-type $\mathbb C$-scheme and its analytification and compares their pseudocoherent complexes. Riemann–Roch in Hodge cohomology begins with a holomorphic map between compact complex manifolds and a perfect complex on the source. The GAGA comparison includes analytification. [CS26 lectures](https://arxiv.org/abs/2605.11731v1)

</div>

## Exercises from the Foundational Appendices

### Appendix B

**B.1.** The standard bases correspond bijectively by $[s]\otimes[t]\mapsto[(s,t)]$. When one of the sets is empty, the tensor product of the two free groups and the right-hand side are both zero.

**B.2.** For $I=J=\mathbb N$, consider the coordinate map
$(\prod_I\mathbb Z)\otimes(\prod_J\mathbb Z)\to\prod_{I\times J}\mathbb Z$.
An element is a finite sum of pure tensors, so all columns of the output matrix lie in a single finite-dimensional subspace of $\mathbb Q^{\mathbb N}$. The columns of the infinite identity matrix are linearly independent, so it is outside the image. [Chapter 2, Exercise 2.3](#chapter-2)

**B.3.** Let $L:D(A)\to D(A,\mathcal M)$ be analyticization. For commutative $A$, first forget $C,D\in D(A,\mathcal M)$ to $D(A)$. Form $C\otimes_A^LD$ there, then apply $L$ to return to the analytic category. For $M\in D(A)$, the object $LM$ is in the analytic category and the unit map $M\to LM$ is written in $D(A)$.

**B.4.** If $M\in D(\mathbb Z^\square)$ and $N\in D(A^\square)$, then $f^*M\otimes_{A^\square}^LN$ lies in $D(A^\square)$ and $f_!$ takes it back to $D(\mathbb Z^\square)$. Both tensor factors on the right of the projection formula already belong to that latter category.

### Appendix E

**E.1.** If the arrow $f$ is a retract of $g$, naturality makes $\operatorname{Map}(f,Z)$ a retract of $\operatorname{Map}(g,Z)$ for a local object $Z$. If the latter is an equivalence, compose its inverse with the retract inclusion and projection to give an inverse of the former.

**E.2.** In a stable category $\operatorname{cofib}(X\to Y)$ is $Y\sqcup_X 0$. The left adjoint $L$ preserves the zero object and this pushout, so
$L\operatorname{cofib}(X\to Y)\simeq\operatorname{cofib}(LX\to LY)$.

**E.3.** Use the inclusion to regard the solid ring $A$ and its modules $M,N$ as algebras and modules in the ambient category. The functor $L^\square$ is symmetric monoidal and preserves small colimits. Proposition E.9 takes the ambient two-sided bar diagram to the two-sided bar diagram over $L^\square A$. Geometric realization gives

$$
L^\square(M\otimes_A^L N)
\simeq L^\square M\otimes^{L,\square}_{L^\square A} L^\square N.
$$

The counit of reflection gives $L^\square A\simeq A$, $L^\square M\simeq M$, and $L^\square N\simeq N$. These equivalences preserve the algebra and module structures. Substitution gives the required formula.

**E.4.** Take $\mathbb Z/2$-graded objects built from complexes in $D(k)$ and add degrees under tensor products. Use the reflection $L(M_0,M_1)=(M_0,0)$ keeping only the even-degree terms. If $N=(0,k)$, then $LN=0$, whereas $N\otimes N=(k,0)$ remains nonzero after reflection. Thus the kernel is not closed under tensoring.

### Appendix F

**F.1.** The adjunction equivalence
$\operatorname{Map}_{\mathcal C}(f_!X,Y)\simeq\operatorname{Map}_{\mathcal D}(X,f^!Y)$
takes $\operatorname{id}_{f_!X}$ to the unit $X\to f^!f_!X$. For $X=f^!Y$, the preimage of $\operatorname{id}_{f^!Y}$ is the counit $f_!f^!Y\to Y$.

**F.2.** Fix a generator $N$. The $M$ for which the projection formula holds form a full subcategory. Both functors preserve small colimits, so taking colimits term by term preserves the equivalence. Exactness gives closure under shifts in both directions. By the generating hypothesis of F.7 this subcategory contains all of $\mathcal C$. Now fix arbitrary $M$ and apply the same argument in the second variable.

**F.3.** The five steps of the proof of F.9 use $f_!\dashv f^!$, the tensor–internal Hom adjunction in $\mathcal C$, the projection formula, $f_!\dashv f^!$, and the tensor–internal Hom adjunction in $\mathcal D$, in that order. The projection formula step uses
$M\otimes f_!N\simeq f_!(f^*M\otimes N)$.

**F.4.** In the range where proper comparison gives $f_!=Rf_*$, regard $f^!$ in F.9 as the right adjoint of $Rf_*$. The formula becomes
$f^!R\mathcal Hom_Y(M,Y')\simeq R\mathcal Hom_X(Lf^*M,f^!Y')$,
where $M,Y'$ is an object on the target space $Y$.

### Appendix G

**G.1.** In degree zero the object is $U_1\sqcup U_2$. Stability of finite coproducts under pullback makes degree one the coproduct of the four terms $U_i\times_XU_j$, where $(i,j)=(1,1),(1,2),(2,1),(2,2)$. If $U_i\to X$ are open immersions, each self-intersection is $U_i$. For general maps keep all four terms. The compatibility between finite coproducts and pullbacks is used here. In abelian groups take $X=0$ and $U_1=U_2=\mathbb Z$. Taking the coproduct and then the fiber product gives rank $4$, whereas the coproduct of the four pairwise fiber products has rank $8$.

**G.2.** Restrict the matching degree-zero section to a multiple fiber product along any one projection. Any two choices factor through the corresponding double intersection, so equality there makes their restrictions agree. Functoriality of restriction gives compatibility with all faces and degeneracies.

**G.3.** In a stable category $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$. If the cofiber is zero, mapping spectra yield a zero fiber for every test object, so $f$ induces equivalences of mapping spectra. Yoneda shows that $f$ is an equivalence.

**G.4.** The functor $\operatorname{Map}(T,-)$ preserves limits, so it applies directly to a totalization. Taking $F(U_X^n)$ in the first variable reverses the arrows. The degreewise projections now give a cocone under $\operatorname{Map}(F(U_X^n),T)\to\operatorname{Map}(F(X),T)$, and the limit argument of G.7 cannot prove an equivalence. The proof of Appendix F, F.9, applies $\operatorname{Map}_{\mathcal D}(N,-)$ to both sides of the internal Hom formula. Passing from $M\otimes f_!N$ to $f_!(f^*M\otimes N)$ uses the projection formula, then adjunction gives the dual formula. [Solutions to Appendix F](#appendix-f)

### Appendix H

**H.1.** Mapping out of a finite direct sum gives a finite product of mapping spaces. If each $K_i$ is compact, $\operatorname{Map}(K_i,-)$ preserves filtered colimits. Finite products in spaces commute with filtered colimits, so $\bigoplus_{i=1}^m K_i$ is compact.

**H.2.** If $X\to Y\to Z$ is a cofiber sequence and $X,Y\in\mathcal L$, exactness makes $\eta$ a map between cofiber sequences. The third vertical map is induced on cofibers by the first two vertical equivalences. Hence it is an equivalence, and $Z\in\mathcal L$.

**H.3.** The two functors compared by the projection formula are $(M,N)\mapsto f_!(f^*M\otimes N)$ and $(M,N)\mapsto M\otimes f_!N$. They are exact and preserve small colimits separately. If both sets of generators are compact, apply H.8. Fix a generator $N$ of the second family, use H.7 for all $M$, then fix arbitrary $M$ and use H.7 for all $N$. With only the stable colimit-generation hypothesis of F.7, use the closure argument of H.7 directly in each step. It still extends from the generating families to all objects. [Solutions to Appendix F](#appendix-f)

**H.4.** Let $k$ be a field and $A=k[\varepsilon]/(\varepsilon^2)$. The exact colimit-preserving base change $D(k)\to D(A)$, $V\mapsto A\otimes_k^L V$, takes $k$ to the compact generator $A$ of the target. But $H^q(A\otimes_k^L V)=A\otimes_k H^q(V)$ is always a free $A$-module. The object $k=A/(\varepsilon)$ in degree zero has nonzero cohomology killed by $\varepsilon$, so it is outside the essential image. This also shows failure of closure under cofibers in the target. On the image object $A$, the cofiber of multiplication by $\varepsilon$ has cohomology isomorphic to $k$ in degrees $-1,0$.

### Appendix I

**I.1.** For $S=\{a,b\}$ the finite-disjoint-union isomorphism gives
$\mathcal M[S]\cong\mathcal M[*]\oplus\mathcal M[*]$.
By naturality the two Dirac maps are the singleton Dirac map followed by, respectively, the first and second direct sum inclusions.

**I.2.** Take $A=\underline{\mathbb Z}$ and put $\mathcal M[S]=(\underline{\mathbb Z/p})[\underline S]$. The linear Dirac map is reduction modulo $p$. The ordinary set-generated localization of I.5 still produces a reflection. But on the point $\mathcal M[*]=\underline{\mathbb Z/p}$, the two-term resolution by multiplication by $p$ gives
$\operatorname{Ext}^1(\mathcal M[*],\mathcal M[*])\cong\mathbb Z/p$,
whereas $\operatorname{Ext}^1(A,\mathcal M[*])=0$. Thus $\mathcal M[*]$ fails even locality. I.6 identifies the projective generators only under the analytic axiom I.3.

**I.3.** Derived sections on a general test object $T$ satisfy

$$
R\Gamma(T,R\underline{\operatorname{Hom}}_A(M,C))
\simeq
R\operatorname{Hom}_A(\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}^L M,C).
$$

This follows because the free condensed group represents sections, followed by the closed tensor adjunction for internal Hom. Take $M$ to be $\mathcal M[S]$ and $A[\underline S]$ in turn. On $T$ the arrow of I.11 is

$$
R\operatorname{Hom}_A(\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}}^L\mathcal M[S],C)
\longrightarrow R\Gamma(S\times T,C).
$$

It is induced by the Dirac map tensored with $\mathbb Z[\underline T]$ in the first variable of derived Hom. The right side uses flatness of the free condensed modules and
$\mathbb Z[\underline T]\otimes_{\underline{\mathbb Z}} A[\underline S]\cong
A[\underline{S\times T}]$. On extremally disconnected $T$, the complex $R\Gamma(T,-)$ is computed by termwise evaluation. Taking only $T=*$ gives global derived Hom. All extremally disconnected test objects together detect internal equivalences. [Volume I, Appendix E, Proposition E.10](../volume-1/E_sheaf_modules_and_internal_hom.md)

**I.4.** Definition 7.4 corresponds to I.3, Proposition 7.5 to I.6, and Warning 7.6 to I.7. Rational-cover descent is I.8, with the full geometric reference in Input D.7.

### Appendix J

**J.1.** The map from the coproduct of the finite cover to the base is a continuous surjection from a compact space to a Hausdorff space, hence closed. Local functions agreeing on pairwise fiber products give a function on the underlying set. Its composite with the quotient map is continuous, so the quotient topology makes the glued function continuous.

**J.2.** Define $T_N$ to agree with $T$ on the first $N$ coordinates and to be zero elsewhere. This makes $T_N$ finite rank. The bound $\|T-T_N\|=1/(N+1)$ follows coordinatewise and is attained on the $N+1$th standard basis vector. A norm limit of finite-rank operators is compact.

**J.3.** The diagonal operator of Appendix J has image a proper dense subspace of $\ell^2$. Extend a Hamel basis of that subspace to one of the whole space. Declare the basis vectors orthogonal and use the Euclidean norm on finite-support vectors. In that norm the same subspace has a closed complement. This norm need not be complete. The same algebraic inclusion can be closed or nonclosed depending on the topology.

**J.4.** Give $\Gamma(X,\mathcal A^{0,q}(E))$ its smooth Fréchet topology. Forget to a real Fréchet space and apply 5.6 to get a $p$-liquid object. The continuous complex-linear map $\bar\partial$ condenses to a liquid morphism compatible with the complex structure given by multiplication by $i$. Tensor products and internal Hom with complex coefficients must be computed in the chosen complex coefficient category.

**J.5.** Fix $0<p\le1$. If each term is Fréchet, Corollary 5.6 gives $p$-liquid objects, and continuity and linearity of the differential give a complex. To compare cohomology in degree $q$, also check that $B^q=\operatorname{im}d^{q-1}$ is closed in $Z^q=\ker d^q$. Then $B^q$ and $Z^q/B^q$ are both Fréchet. Apply Corollary 5.11 to $E^{q-1}\twoheadrightarrow B^q$ and $Z^q\twoheadrightarrow Z^q/B^q$ to identify the condensed image and cokernel. [Chapter 5, Exercise 5.4](#chapter-5)

### Appendix K

**K.1.** If $X$ is local and $a:U\to V$ is a local equivalence, the tensor-ideal property makes $a\otimes Y$ a local equivalence. Thus
$\operatorname{Map}(V\otimes Y,X)\to\operatorname{Map}(U\otimes Y,X)$
is an equivalence. The closed adjunction rewrites its sides and gives locality of $\mathcal Hom(Y,X)$.

**K.2.** A complex $M$ lies in the kernel of rationalization exactly when every $H^i(M)$ is torsion. Rationalization is flat base change, so
$(M\otimes_{\mathbb Z}^L N)_\mathbb Q\simeq
M_\mathbb Q\otimes_\mathbb Q^L N_\mathbb Q$.
If $M_\mathbb Q=0$, the right-hand side is zero. This equivalence is also the unit-base case of K.10.

**K.3.** Use the reflection on $\mathbb Z/2$-graded objects of E.4. The map $0\to N$ is a local equivalence, but reflection of $0\to N\otimes N$ still gives $0\to(k,0)$. Thus the ordinary tensor product followed by $L$ depends on the chosen representatives. [Solutions to Appendix E](#appendix-e)

**K.4.** For finite profinite $S$, we have $K_S=0$. Thus K.11 for these $S$ tests only $0\otimes^L X=0$. The localizing subcategory generated by these cofibers is zero. But for $S_0=\mathbb N\cup\{\infty\}$, the infinite-support measure in Chapter 1, Example 1.11, gives a nonzero class in $K_{S_0}$. Finite tests therefore miss some of the generating cofibers. They do not imply K.11 by the generator test W.1. [Chapter 1, §1.7](#chapter-1)

### Appendix L

**L.1.** For each $s:A\to B$, testing $Z$ against all $s[n]$ amounts to vanishing of the mapping spectrum from $K_s=\operatorname{cofib}(s)$ to $Z$. The functor $\operatorname{map}(-,Z)$ sends small colimits to limits and cofiber sequences to fiber sequences, so vanishing extends to the whole kernel generated by $K_s$. The cofiber of every local equivalence is in the kernel. Taking fibers of mapping spectra gives the locality test of O.10. For $Z=\mathcal Hom(X,Y)$ the closed adjunction rewrites each test as applying $\operatorname{Map}(-,Y)$ to $s[n]\otimes X$. The tensor-ideal property keeps $s[n]\otimes X$ a local equivalence, so locality of $Y$ gives the result.

**L.2.** The adjunction gives
$R\operatorname{Hom}_\mathbb Q(M_\mathbb Q,N_\mathbb Q)
\simeq R\operatorname{Hom}_\mathbb Z(M,N_\mathbb Q)$,
The action on the second variable supplies an $\mathbb Q$-structure on the latter term. If $M$ is perfect, compute it using $M^\vee\otimes_{\mathbb Z}^L-$ to obtain
$R\operatorname{Hom}_\mathbb Z(M,N)\otimes_{\mathbb Z}^L\mathbb Q$.

**L.3.** In $D(\mathbb Z)$ take $M=\bigoplus_{n\ge1}\mathbb Z$. Taking Hom out of $N_j=\mathbb Z$ into the direct sum gives the degree-zero comparison
$\bigoplus_j\prod_n\mathbb Z\to\prod_n\bigoplus_j\mathbb Z$.
Taking the $n$th standard basis vector in each corresponding row on the right gives a matrix with infinitely many nonzero columns. It cannot lie on the left. Internal Hom fails to preserve this direct sum. For a dualizable object it is computed by tensoring and preserves small colimits.

**L.4.** Represent a perfect complex locally by a bounded complex of finite-rank bundles. Termwise duals with shifts reversed give a dual. Evaluation and coevaluation are locally the usual maps for finite free complexes and obey the triangle identities. These maps come from internal Hom and glue along local isomorphisms.

### Appendix M

**M.1.** Apply $R\operatorname{Hom}(K_S,-)$ to the cofiber sequence $C_1\to C_2\to C_3$ to get a cofiber sequence of derived Hom complexes. If the first two terms vanish, so does the third. Apply the argument to every $S$.

**M.2.** The universal property of mapping spaces gives
$\operatorname{Map}(\operatorname{colim}_i N_i,C)
\simeq\lim_i\operatorname{Map}(N_i,C)$.
Applying this equivalence to all shifts gives the mapping-spectrum equivalence and the $R\operatorname{Hom}$ formula in this appendix.

**M.3.** The tensor-ideal property requires the derived tensor product of an acyclic complex with any complex to remain acyclic. Right exactness of ordinary tensor controls only cokernels on the heart. It does not determine the localization of these derived objects. Appendix W gives the required computation on generators.

**M.4.** A measure on a finite discrete space is uniquely specified by the weights of its singletons. They are the standard basis of the Dirac object too, so the cofiber is zero. [Chapter 1, Exercise 1.2](#chapter-1)

### Appendix N

**N.1.** The local tensor products with the two parenthesizations are $L(L(X\otimes Y)\otimes Z)$ and $L(X\otimes L(Y\otimes Z))$. The tensor-ideal property makes the inner localization unit an equivalence after the outer $L$. Apply $L$ to the ambient associativity constraint. The pentagon descends with the constraint.

**N.2.** Give $M_1,M_2$ and an equivalence $\varphi:M_1|_{U_{12}}\simeq M_2|_{U_{12}}$ on the intersection. For these two open immersions, Proposition Y.1a expresses the whole Čech limit as $D(U_1)\times_{D(U_{12})}D(U_2)$. The pullback is taken in the category of $\infty$-categories.

**N.3.** In a general Čech diagram, degree one gives equivalences, and degree two gives homotopies between composites and the chosen equivalences. The homotopies themselves need coherences. The set-valued equalizer of Volume I checks equality, while truncation at the first two levels generally loses spectral or categorical information. [Volume IV counterexample to low-degree truncation](../volume-4/08_catalogue_and_open_problems.md)

**N.4.** Ordinary sheaf descent fixes a sheaf and recovers its value over an open from compatible sections on a cover. Descent for analytic module categories recovers the global category from local categories and the restrictions on intersections. It reconstructs objects and their mapping spaces. The restriction functors and compatibility of their compositions use rational base change. Preservation of analytic tensor products also follows from the symmetric monoidality of analytic base change. [Appendix Y, Theorem Y.6](Y_rational_descent_proof_modules.md)

### Appendix O

**O.1.** Write $\eta_X:X\to iLX$ and $\epsilon_Y:LiY\to Y$ for the unit and counit. Full faithfulness of $i$ makes $\epsilon_Y$ an equivalence. The two triangle identities $\epsilon_{LX}\circ L\eta_X\simeq\operatorname{id}_{LX}$ and
$i\epsilon_Y\circ\eta_{iY}\simeq\operatorname{id}_{iY}$
show that $L\eta_X$ and $\eta_{iY}$ are the inverses of the corresponding counits.

**O.2.** Applying $L$ termwise to a cofiber sequence gives a cofiber sequence. When any two terms vanish, the third vanishes as well. Thus any two of the three original objects being in $\ker L$ implies that the third is in the kernel.

**O.3.** If $f:X\to X'$ induces mapping-space equivalences for every local $Z$, adjunction shows that $Lf$ satisfies $\operatorname{Map}(LX',Z)\simeq\operatorname{Map}(LX,Z)$ in the local category, naturally for every $Z$. This form of the Yoneda test makes $Lf$ an equivalence.

**O.4.** If $N\in\ker L$ but $L(N\otimes X)\ne0$, then $0\to N$ is a local equivalence that fails to remain one after tensoring with $X$. The odd-graded objects of E.4 give this example. [Solutions to Appendix E](#appendix-e)

### Appendix P

**P.1.** Choose a complete translation-invariant metric $d$ on $E$ and write $F$ for the closed subspace. Define the quotient metric by $\bar d([x],[y])=\inf_{z\in F}d(x-y-z,0)$. Closedness makes it separate points. Its open balls are the quotient images of the original balls, so its topology is the quotient topology. From a Cauchy sequence in the quotient, take a subsequence with successive distances less than $2^{-j}$ and choose representatives successively with distances in $d$ less than $2^{-j}$. The representatives converge in $E$. The subsequence in the quotient, and therefore the original Cauchy sequence, converges to its image. The quotient topology is also locally convex, so the quotient is Fréchet.

**P.2.** If $u\in\ker d^q$, write $u=d^{q-1}a+h+(d^q)^*b$ by P.5. Pairing $d^qu=0$ with $b$ gives $\|(d^q)^*b\|^2=0$. The decomposition of the kernel thus consists only of boundaries and harmonics. The continuous projection onto harmonics has the boundaries as its kernel, so the boundaries are closed. Projection induces a homeomorphism of the quotient with finite-dimensional $\mathcal H^q$.

**P.3.** The diagonal operator of Example 5.13 has image containing every finitely supported vector, but omits $(1/n)_{n\ge1}$. The origin is therefore not closed in the quotient, and the topology is not Hausdorff. The condensed cokernel still detects the nonzero class of that sequence on the point.

**P.4.** Let $X$ be a compact Riemann surface and $E$ a holomorphic vector bundle. Write
$V^q=\Gamma(X,\mathcal A_X^{0,q}(E))$, $d^q=\bar\partial_q$.
Check the five points of §P.4.

1. Give $V^0,V^1$ the smooth Fréchet topology and place zero in the other degrees.
2. The map $d^q$ is continuous and complex-linear. Chapter 5, Corollary 5.6, gives termwise liquid objects, and multiplication by $i$ commutes with $d^q$.
3. Choose Hermitian metrics on $X$ and $E$. The elliptic Hodge theorem P.5 gives closed images, finite-dimensional $\mathcal H^q$, a continuous Green operator $G_q$, and harmonic projection $\pi_q$.
4. For $b\in B^q$, one has $\pi_qb=0$ and $\Delta_qG_qb=b$. Expand $\Delta_q$ as $d^{q-1}(d^{q-1})^*+(d^q)^*d^q$. Its two terms lie in different summands of the decomposition of P.5. Because $b\in B^q$, the first term equals $b$. Thus $(d^{q-1})^*G_q|_{B^q}$ is a continuous section of the first surjection. Proposition P.6 identifies $Z^q/B^q$ with $\mathcal H^q$, and choosing the harmonic representative is a continuous section of the second.
5. By P.9, the cohomology is $\underline{\mathcal H^q}$. It is a finite-dimensional real liquid object, hence perfect by P.10, with the complex structure given by multiplication by $i$.

## 1. The Local-Object Criterion

**Proposition.** For a reflective localization $L:\mathcal C\to\mathcal C_{\mathrm{loc}}$, a map $f:X\to Y$ is a local equivalence precisely when $Lf$ is an equivalence.

**Details.** If $Lf$ is an equivalence, adjunction gives, for any local object $Z$,

$$
\operatorname{Map}(Y,Z)\simeq\operatorname{Map}(LY,Z)
$$

and

$$
\operatorname{Map}(X,Z)\simeq\operatorname{Map}(LX,Z).
$$

Thus $f$ induces a mapping-space equivalence for every local object. Conversely, take $Z=LX,LY$. The Yoneda test makes $Lf$ an equivalence in the local subcategory.

## 2. Tensor Ideals and Monoidal Descent

**Proposition.** If $\ker L$ is a tensor ideal, the local category inherits the tensor product

$$
X\otimes_LY=L(X\otimes Y).
$$

**Details.** Check independence of representatives. If $X\to X'$ is a local equivalence, its cofiber satisfies $N\in\ker L$. Tensoring by $Y$ gives cofiber $N\otimes Y$, still in $\ker L$ by the tensor-ideal property. Consequently

$$
X\otimes Y\to X'\otimes Y
$$

remains a local equivalence. The same holds in the second variable. The associativity and symmetry constraints descend from the ambient ones by $L$.

## 3. Solid and Ordinary Tensor Products

**Question.** Why cannot one compute the solid tensor product by applying ordinary tensor at each test object?

**Answer.** Ordinary tensor product does not preserve infinite products. For example,

$$
(\prod_{n\ge1}\mathbb Z)\otimes\mathbb Q
\to
\prod_{n\ge1}\mathbb Q
$$

is not surjective. The sequence $(1,1/2,1/3,\ldots)$ cannot come from the left, because elements from the left have a uniform denominator. Solid objects are used to handle profinite measure objects and infinite-product behavior.

## 4. The Cofiber Criterion for an Analytic Ring

**Proposition.** The object $C$ is $(A,\mathcal M)$-analytic precisely when, for every test object $S$,

$$
R\operatorname{Hom}_A(K_S^\mathcal M,C)\simeq0.
$$

**Details.** The object $K_S^\mathcal M$ is the cofiber of the Dirac map

$$
A[\underline S]\to\mathcal M[S]
$$

Local objects are right orthogonal to the cofibers killed by the localization. Writing this orthogonality in derived Hom gives the displayed test.

## 5. Liquid Objects and Closed Range in Fréchet Complexes

**Proposition.** If a Fréchet complex has closed image in degree $q$, its topological cohomology is Hausdorff Fréchet.

**Details.** The space $\ker d^q$ is a closed subspace of the Fréchet space $E^q$. If $\operatorname{im}d^{q-1}$ is closed in $\ker d^q$, then the quotient

$$
\ker d^q/\operatorname{im}d^{q-1}
$$

is by a closed subspace and is Hausdorff and complete. A nonclosed image gives a non-Hausdorff quotient topology, which is unsuitable as the cohomology space in classical Fredholm or Hodge theory.

## 6. Exercises on Solid Structure

**Q.1.** Show that the class of objects in Q.3 is closed under small colimits.

**Answer.** Fix a solid object $M$. If each $N_\alpha$ satisfies $R\operatorname{Hom}(N_\alpha,M)\simeq0$, then

$$
R\operatorname{Hom}(\operatorname*{colim}_\alpha N_\alpha,M)
\simeq
\operatorname*{lim}_\alpha R\operatorname{Hom}(N_\alpha,M)
\simeq0.
$$

so the class is closed under small colimits.

**Q.2.** Write $L=L^\square$, suppressing the inclusion of local objects. For local $X,Y,Z$, localize after tensoring the unit $X\otimes Y\to L(X\otimes Y)$ with $Z$ to obtain $L((X\otimes Y)\otimes Z)\to L(L(X\otimes Y)\otimes Z)$. This is an equivalence by Q.9. Treat the right parenthesization in the same way. The associativity constraint is the composite

$$
L(L(X\otimes Y)\otimes Z)
\xleftarrow{\ \sim\ }L((X\otimes Y)\otimes Z)
\xrightarrow{\ L(\alpha)\ }L(X\otimes(Y\otimes Z))
\xrightarrow{\ \sim\ }L(X\otimes L(Y\otimes Z)).
$$

where $\alpha$ is the associativity constraint in the ambient category and the left arrow is inverted in the composite. Naturality of the unit identifies both paths of the pentagon with the corresponding ambient paths after applying $L$.

**Q.3.** Compute the cofiber in Q.9.

**Answer.** If $f:M\to M'$ is a local equivalence, then $C=\operatorname{cofib}(f)\in\mathcal N_\square$. Tensoring by $N$ gives the cofiber sequence

$$
M\otimes N\to M'\otimes N\to C\otimes N.
$$

The tensor-ideal condition gives $C\otimes N\in\mathcal N_\square$. It vanishes under localization, so the first arrow becomes an equivalence.

**Q.4.** For finite discrete $S,T$ the measure objects are finite free condensed abelian groups in degree zero. Send the basis element $[s]\otimes[t]$ of the ordinary tensor product to $[(s,t)]$ to obtain a finite free condensed group. It is already solid, so the solidification unit is an equivalence. The comparison Q.6 recovers this bijection of bases.

## 7. Exercises on Analytic Structure

**R.1.** Fix $S$ and let $F_S=R\operatorname{Hom}_A(K_S^{\mathcal M},-)$. This is exact and preserves small limits in the second variable. Hence shifts and the appropriate fibers and cofibers of zero objects are zero. If $F_S$ sends each object of a diagram to zero, it also sends their small limit to zero. If $C$ is a retract of $C'$, then $F_S(C)$ is a retract of $F_S(C')$, so $F_S(C')\simeq0$ implies $F_S(C)\simeq0$. Apply the argument to every $S$ to obtain R.3.

**R.2.** Write $L=L_{(A,\mathcal M)}$ and let $i$ denote the inclusion. The units $A\to iLA$ and $X\to iLX$ are local equivalences. The tensor-ideal property of R.5 makes their relative tensor product an equivalence after applying $L$. Thus the left unit constraint is the composite

$$
LA\otimes_A^{L,\mathcal M}LX
=
L(iLA\otimes_A^LiLX)
\xleftarrow{\ \sim\ }
L(A\otimes_A^L X)
\xrightarrow{\ \sim\ }
LX.
$$

with the left arrow inverted. The final arrow is the original left unit constraint after applying $L$. The right unit is obtained similarly from $X\otimes_A^LA\simeq X$.

**R.3.** For a two-open rational cover $X=U\cup V$ the descent datum consists of objects $M_U,M_V$ and an equivalence on the overlap $U\cap V$

$$
M_U|_{U\cap V}\simeq M_V|_{U\cap V},
$$

This supplies the gluing data indexed by finite intersections. The full Čech nerve and the finite intersection diagram have equivalent limits by Proposition Y.1a.

**R.4.** Let $P$ be the finite poset of nonempty subsets of the cover index set, and write $M_I=M|_{U_I}$. Reindex the Čech limit by Y.1a. The local restrictions preserve filtered colimits as left adjoints, each $M_I$ is compact, and the nerve of $P$ has only finitely many nondegenerate simplices. For a filtered diagram $(N_j)$,

$$
\begin{aligned}
\operatorname{Map}(M,\operatorname*{colim}_j N_j)
&\simeq \lim_{I\in P}\operatorname{Map}(M_I,\operatorname*{colim}_j N_j|_{U_I})\\
&\simeq \lim_{I\in P}\operatorname*{colim}_j\operatorname{Map}(M_I,N_j|_{U_I})\\
&\simeq \operatorname*{colim}_j\lim_{I\in P}\operatorname{Map}(M_I,N_j|_{U_I})\\
&\simeq \operatorname*{colim}_j\operatorname{Map}(M,N_j).
\end{aligned}
$$

The penultimate step uses commutation of filtered colimits with finite limits in spaces.

## 8. Exercises on Liquid Structure

**S.1.** Choose the linear homeomorphism $V\cong\mathbb R^n$. Condensation preserves finite products, so $\underline V\cong\underline{\mathbb R}^{\oplus n}$. At the point, Theorem 5.3(4) gives the compact projective object
$P=\mathcal M_{<p}[*]\cong\underline{\mathbb R}$.
Projectivity gives $H^qR\operatorname{Hom}(P,C)\cong\operatorname{Hom}(P,H^q(C))$. The same part of 5.3 makes $\operatorname{Hom}(P,-)$ commute with filtered colimits, which are exact in this abelian category. Thus $P$ is compact in the derived category. The object $P$ is the liquid tensor unit. A finite direct sum has the sum of the termwise duals as dual, and a finite sum of units is perfect.

**S.2.** The topological short exact sequences used in Proposition P.9 are

$$
0\to\operatorname{im}d^{q-1}\to\ker d^q\to H^q_{\mathrm{top}}(E^\bullet)\to0.
$$

Closed range makes the targets of $E^{q-1}\twoheadrightarrow\operatorname{im}d^{q-1}$ and $\ker d^q\twoheadrightarrow H^q_{\mathrm{top}}(E^\bullet)$ Fréchet. Corollary 5.11 gives the condensed epimorphisms identifying the condensed image and cokernel, hence the cohomology comparison.

**S.3.** The operator $T:\ell^2\to\ell^2$ of Example J.4 has nonclosed image. In its two-term complex, the topological cohomology of the latter term is a non-Hausdorff quotient. The closed-range hypothesis of S.8 thus fails.

**S.4.** If each of the two surjections has a continuous section, compose each parameter family with the corresponding section to lift it on the original profinite test object.

## 9. Exercises on the Common Framework

**T.1.** Item 4 of T.3 uses R.9. The analytic tensor product is ordinary tensor product followed by analyticization, so the monoidal property of analyticization comes from the tensor-ideal property of the analytic kernel.

**T.2.** Closed range makes both the boundary subspace and the topological cohomology Fréchet. The open mapping theorem and Proposition 5.10 then give profinite lifting for the two surjections. They respectively identify image and cokernel after condensation.

**T.3.** Take the formula in Volume III, Definition 3.9.

$$
R\Gamma_{\mathrm{Dol},p}(X,E)=
\underline{\Gamma(X,\mathcal A_X^{0,\bullet}(E))}.
$$

For a compact complex manifold $X$ and a holomorphic vector bundle $E$, item 6 of T.3 gives the category $D(\mathbf{Liquid}_p)$ for termwise condensation and the complex structure by multiplication by $i$. After the Hodge–Fredholm input gives closed image, item 7 identifies the cohomology on the left with condensation of classical topological cohomology. Item 8 gives perfectness in each degree when the harmonic representatives form a finite-dimensional space. [Volume III, Chapter 3, Definition 3.9](../volume-3/03_dolbeault_complexes_and_liquid_modules.md)

**T.4.** Later definitions and proofs use all three structures. For example, Volume III, Definition 3.9, defines the global Dolbeault model by liquid realization and compares cohomology using two Fréchet surjections. Volume IV, Chapter 4, computes measure tensor products in the solid derived category, and Chapter 5 distinguishes ordinary from analytic base change for measures with denominators. These definitions and operations use the objects, tensor products, and exactness of T.3. [Volume III, Chapter 3](../volume-3/03_dolbeault_complexes_and_liquid_modules.md) · [Volume IV, Chapter 4](../volume-4/04_solid_tensor_examples.md) · [Volume IV, Chapter 5](../volume-4/05_analytic_ring_examples.md)

## 10. Exercises on Existence of the Solid Reflection

**V.1.** Local objects are closed under retracts.

**Answer.** If $X$ is a retract of $Y$, there are maps $i:X\to Y$ and $r:Y\to X$ with $r i=\operatorname{id}_X$. For each $K_f$,

$$
R\operatorname{Hom}(K_f,X)
$$

is a retract of $R\operatorname{Hom}(K_f,Y)$. When the latter vanishes, its retract also vanishes. Thus $X$ is local.

**V.2.** In a stable category, $f$ becomes an equivalence after localization if and only if $\operatorname{cofib}(f)$ becomes zero.

**Answer.** Apply the exact functor

$$
X\to Y\to \operatorname{cofib}(f)
$$

$L$ to this cofiber sequence. In a stable category, $Lf$ is an equivalence exactly when its cofiber vanishes. This cofiber is $L(\operatorname{cofib}(f))$.

**V.3.** Why one needs a small skeleton of profinite spaces.

**Answer.** Input Theorem K.2 requires a set of maps to invert. Fix the test universe and choose a small skeleton to obtain a set of Dirac-to-measure maps. Taking all their integer shifts still gives a set.

**V.4.** Why V.9 does not imply the solid tensor product.

**Answer.** V.9 gives a reflective localization with an exact left adjoint. To use

$$
L^\square(M\otimes^LN)
$$

as a tensor product in the local category needs a tensor-ideal kernel. Otherwise replacement of $M$ by an equivalent representative in the local category can fail to remain a local equivalence after tensoring by $N$.

## 11. Exercises on the Tensor-Ideal Property of the Solid Kernel

**W.1.** Prove that $\mathcal A_X$ is closed under cofibers.

**Answer.** If $M'\to M\to M''$ is a cofiber sequence with $M'\otimes X$ and $M\otimes X$ in $\mathcal N$, then

$$
M'\otimes X\to M\otimes X\to M''\otimes X
$$

is again a cofiber sequence. The localizing subcategory $\mathcal N$ is closed under cofibers, so $M''\otimes X\in\mathcal N$.

**W.2.** Let $A$ be a condensed abelian group. Restrict an internal bilinear map $\mathbb Z[\underline S]\times\mathbb Z[\underline T]\to A$ to the free generators of both arguments to get a morphism of condensed sets $\underline S\times\underline T\to A$. Conversely, extend bilinearly on each test object to the free abelian presheaves. Then sheafification gives the bilinear map on the condensed groups. The constructions are inverse. Since $\underline S\times\underline T=\underline{S\times T}$, the same functor is represented by $\mathbb Z[\underline{S\times T}]$, giving the tensor isomorphism.

**W.3.** A choice of Nöbeling basis writes $\mathbb Z^\square[S]$ as a product of copies of the integer unit. Even if the second factor is free as in W.4, ordinary tensor product cannot be moved inside an infinite product. For instance, in ordinary abelian groups put $B=\bigoplus_{n\ge1}\mathbb Z e_n$. Then the map

$$
(\prod_{i\ge1}\mathbb Z)\otimes B
\cong\bigoplus_{n\ge1}\prod_{i\ge1}\mathbb Z
\longrightarrow
\prod_{i\ge1} B
$$

has image consisting of elements for which all rows together use only finitely many $e_n$. The element with row $i$ equal to $e_i$ is on the right and outside the image. This obstructs a coordinatewise computation of $\mathbb Z^\square[S]\otimes^L\mathbb Z[\underline T]$. The comparison of measure objects in W.4 must be established after $L^\square$, compatibly with Dirac maps.

**W.4.** W.3 gives the generators $\mathbb Z[\underline T]$, W.4 gives the measure comparison, and V.6 and V.11 give $\ker L^\square=\mathcal N_\square$. Localize the defining cofiber sequence of $K_S\otimes^L\mathbb Z[\underline T]$. The product formula for free objects identifies the first term, and W.4 identifies the second. Compatibility with Dirac maps in W.4 makes the arrow between the localized terms the identity of $\mathbb Z^\square[S\times T]$, so the cofiber is zero. W.2 extends the second variable to all $X$, and W.1 extends the first to all $N\in\mathcal N_\square$. This is Q.5. [Appendix V](V_solidification_reflection_proof.md)

## 12. Exercises on Analytic Localization

**X.1.** Prove X.2.

**Answer.** Use the cofiber sequence

$$
A[\underline S]\to\mathcal M[S]\to K_S^{\mathcal M}
$$

and take global derived Hom $R\operatorname{Hom}_A(-,C)$ to obtain a fiber sequence in $D(\mathbf{Ab})$. The map

$$
R\operatorname{Hom}_A(\mathcal M[S],C)
\to R\operatorname{Hom}_A(A[\underline S],C)
$$

is an equivalence precisely when its fiber $R\operatorname{Hom}_A(K_S^{\mathcal M},C)$ vanishes. This equivalence can be tested on the mapping spaces of all shifts. Definition V.1 imposes this for $\Sigma_{\mathcal M}$.

**X.2.** Independence of representatives for analytic tensor products.

**Answer.** An analytic local equivalence $M\to M'$ has cofiber $N$ in the kernel. If the kernel is a tensor ideal, then $N\otimes_A^LX$ lies in the kernel as well, so

$$
M\otimes_A^LX\to M'\otimes_A^LX
$$

becomes an equivalence after localization. The second variable is treated in the same way.

**X.3.** Take the condensed ring $A=\underline{\mathbb Z}$ and put $\mathcal M[S]=\mathbb Z^\square[S]$. For each test object $S$, the $A[\underline S]\to\mathcal M[S]$ is the Dirac map for solidification, so

$$
K_S^{\mathcal M}
=\operatorname{cofib}(\mathbb Z[\underline S]\xrightarrow{\delta_S}\mathbb Z^\square[S])
=K_S.
$$

**X.4.** Pre-analytic data give Dirac maps and the reflective local category they define. Rational descent also requires rational opens, the analytic ring on each open, and restriction functors. One then verifies that the localizations on intersections are composed in either order and that the restrictions jointly detect zero objects. These properties allow the finite-limit gluing of Y.4. The pre-analytic data alone do not supply them. [Geometric input Y.5](Y_rational_descent_proof_modules.md)

## 13. Exercises on Rational Descent

**Y.1.** Descent data for a two-open cover.

**Answer.** For $X=U\cup V$, the datum consists of $M_U\in D(U)$ and $M_V\in D(V)$ and an equivalence on the intersection

$$
\varphi:M_U|_{U\cap V}\simeq M_V|_{U\cap V}.
$$

Proposition Y.1a identifies these data with full Čech descent data.

**Y.2.** For any $\infty$-category $\mathcal C$, the mapping space $\operatorname{Map}_{\mathcal C}(M,N)$ is the fiber at $(M,N)$ of the source and target map after taking the maximal subgroupoid of the arrow category. The arrow-category construction $\operatorname{Fun}(\Delta^1,-)$ and maximal subgroupoids preserve limits, and taking the fiber is a limit. Hence

$$
\operatorname{Map}_{\operatorname{Tot}\mathcal C^\bullet}(M,N)
\simeq
\operatorname{Tot}\operatorname{Map}_{\mathcal C^\bullet}(M^\bullet,N^\bullet).
$$

The hypothesis of Y.2 gives this equivalence of mapping spaces for every pair of global objects under restriction. Thus restriction is fully faithful.

**Y.3.** Use the fully faithful forgetful functors to view $M_U,M_V,M_{U\cap V}$ in $D(X)$. The overlap equivalence identifies both $L_{U\cap V}M_U,L_{U\cap V}M_V$ with $M_{U\cap V}$, and the localization units give two maps to $M_{U\cap V}$. Form the global pullback
$P=M_U\times_{M_{U\cap V}}M_V$.

The functor $L_U$ is exact and preserves the pullback. It fixes $M_U$ and $M_{U\cap V}$, and takes $M_V\to M_{U\cap V}$ to an equivalence, giving $L_UP\simeq M_U$. Similarly $L_VP\simeq M_V$, recovering the specified equivalence on the overlap. Starting with the restrictions of global $M$ and forming $P$, the comparison $M\to P$ becomes an equivalence after both $L_U,L_V$. Both localizations of its cofiber are therefore zero. Joint detection is used at this point to infer that the cofiber vanishes, so $M\simeq P$.

**Y.4.** Ordinary descent for a set-valued sheaf recovers the sections of that sheaf from compatible local sections with equality on overlaps. Descent for analytic module categories on a rational cover recovers $D(X)$ as the limit of the intersection diagram. Objects are families of local objects with coherent equivalences, and mapping spaces are limits of the local mapping spaces. This uses compatibility on intersections and joint detection of zero objects. Preservation of the analytic tensor product by restriction is a separate conclusion of Y.6, by symmetric monoidality of analytic base change.

## 14. Exercises on Realizing Liquid Objects

**Z.1.** The comparison of Volume I, Chapter 5, lets us test an epimorphism of condensed sheaves on $\mathbf{ProFin}_\kappa$. On this site, lifting after a cover is the criterion for a sheaf epimorphism. Expressing the source and target sections as continuous parameter families gives exactly Z.5. For sheaves of abelian groups the same local criterion says that the condensed cokernel vanishes.

**Z.2.** Take a dense sequence $(u_n)_{n\ge1}$ on the unit sphere of real $\ell^2$. Define $Q:\ell^1\to\ell^2$ by $Q(a)=\sum_n a_nu_n$. Its operator norm is at most $1$. For a nonzero residual $r$, choose $u_n$ within $1/2$ of $r/\|r\|$ and subtract $\|r\|u_n$ from $r$. Each step at least halves the norm of the residual. Add all coefficients chosen at the same index. The sum of the absolute values of all coefficients is bounded by twice the original norm. This gives a preimage in $\ell^1$, so $Q$ is surjective. The Bartle–Graves theorem gives a continuous section of $Q$. If it also had a continuous linear section $s$, the standard unit vectors $e_n$ in $\ell^2$ would be weakly null, so $s(e_n)$ would be weakly null. By the Schur property of $\ell^1$, $s(e_n)$ would converge to zero in norm, contradicting $Q(s(e_n))=e_n$. The continuous section suffices to compose with each parameter family over $S\to\ell^2$, so the first statement of Corollary Z.7 applies. [Proof of the Bartle–Graves theorem](https://www.mat.univie.ac.at/~michor/apbookh-ams.pdf#page=601) · [Schur property, Example 3.1.5](https://www.maths.ox.ac.uk/system/files/attachments/B4.2LectureNotes.pdf#page=31)

**Z.3.** The first surjection $E^{q-1}\twoheadrightarrow B^q$ makes the condensed image exactly $\underline{B^q}$. Condensation of the second surjection $Z^q\twoheadrightarrow H^q_{\mathrm{top}}$ is an epimorphism with kernel $\underline{B^q}$, so its target is the cokernel forming cohomology. Condensation preserves the kernel needed for $Z^q=\ker d^q$. [Chapter 5, Exercise 5.4](#chapter-5)

**Z.4.** A continuous right inverse of the first surjection is
$(d^{q-1})^*G_q|_{B^q}:B^q\to E^{q-1}$.
The Hodge decomposition gives $d^{q-1}(d^{q-1})^*G_qb=b$, as computed in P.4. The continuous right inverse of the second surjection sends $[z]\in H^q_{\mathrm{top}}$ to its harmonic representative $\pi_q z\in Z^q$. It is well-defined because $\pi_q$ vanishes on $B^q$ and $z-\pi_qz$ is a boundary. Composing any continuous parameter family with the appropriate right inverse gives both lifts on the original profinite test object. [Solutions to Appendix P](#appendix-p)

## 15. Exercises on the Core Theorems of Scholze and Clausen–Scholze

**AA.1.** Why is the tensor-ideal property of the solid kernel needed for the solid tensor product?

**Answer.** The solid tensor product is defined by

$$
M\otimes^{L,\square}N=L^\square(M\otimes^LN).
$$

For any $K\in\ker L^\square$ the map $0\to K$ is a local equivalence. If the formula depends only on the solidifications of the inputs, replacing $0$ by $K$ must still give
$L^\square(K\otimes^LN)\simeq L^\square(0\otimes^LN)=0$.
Thus the tensor product of each kernel object with any $N$ is in the kernel, which is the tensor-ideal condition.

**AA.2.** Ordinary sheaf descent recovers global sections of a fixed sheaf from local sections that agree on overlaps. The categorical descent of AA.8 recovers the whole of $D(A,\mathcal M)$ from the analytic module categories on the rational opens and intersections and their restrictions. It glues objects and computes mapping spaces. Proposition Y.1a allows one to replace the full Čech diagram by the finite diagram of intersections. Compatibility of tensor products with restriction also uses symmetric monoidality of analytic base change. [Appendix Y](Y_rational_descent_proof_modules.md)

**AA.3.** Why does liquidity of $\underline E$ fail to make the condensation of every continuous surjection $E\to F$ an epimorphism?

**Answer.** Condensation gives the sheaf

$$
S\mapsto\operatorname{Cont}(S,E),
$$

of continuous families. Let $E$ be real $\ell^2$ with its norm topology, $F$ the same space with its weak topology, and $q:E\to F$ the continuous linear bijection given by the identity. The space $E$ is Banach and its condensation is $p$-liquid. On the sequence test space $S=\mathbb N\cup\{\infty\}$ take $u(n)=e_n$ and $u(\infty)=0$. The standard basis vectors converge weakly to zero, so $u:S\to F$ is continuous.

If lifts existed after a finite jointly surjective cover, injectivity of $q$ would make them agree on intersections. They would glue to a continuous lift of $S\to E$. The only possible lift is the same sequence of standard vectors, which fails to converge to zero in norm. The local lifting criterion therefore shows that $\underline q$ is not an epimorphism. The sufficient condition for a Fréchet surjection is Corollary 5.11.

**AA.4.** Use the smooth case of AA.14. Let $X$ be a compact complex manifold of dimension $n$, put $f:X\to *$, and take a holomorphic vector bundle $E$ with liquid realization $F$.

1. The classical inputs are the Dolbeault and Hodge–Fredholm theorems. They compute $H^i(X,E)$ from a bounded complex of smooth forms and give closed images and finite-dimensional harmonic representatives.
2. The condensed and analytic inputs are the comparison of coherent realization with the classical derived operations and External Input 8.1. The latter gives $f_!\simeq f_*$, the projection formula, and
   $f^!\mathbf1_*\simeq\omega_X[n]$.
3. The proof in the book obtains the trace from the counit of $f_!\dashv f^!$. For an arbitrary object $P$ on the point, move $P\otimes f_*F$ inside $f_!$ by the projection formula. Then use $f_!\dashv f^!$, the closed tensor adjunction, and $f^*\dashv f_*$. Yoneda identifies the internal dual of $f_*F$ with
   $f_*R\underline{\operatorname{Hom}}(F,\omega_X[n])$.
Return to classical $D(\mathbb C)$ by the coherent comparison and take degree $-i$ cohomology to get
   $H^i(X,E)^\vee\cong H^{n-i}(X,E^\vee\otimes\omega_X)$.
This equivalence is induced by evaluation and trace. Finite-dimensionality makes the pairing perfect.

[Chapter 8 of this volume](08_complex_geometry_language.md) · [Volume III, Chapter 5](../volume-3/05_serre_duality.md)
