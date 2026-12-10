# Volume III: Solutions and Supplementary Proofs

By Glen Li and GPT 6.2 Sol

## How to Use These Solutions

This file gives answers to the main chapter exercises and expands several of the central proofs. The [collected solutions](../SOLUTIONS.md) cover the appendix exercises across all four volumes.

## Chapter Exercises

The first number in each exercise label is the chapter number.

### Prologue

[Back to the exercises](00_preface_and_goals.md#exercises)

<div data-mb-solution="v3-0-1-answer" data-mb-for="v3-0-1">

- **0.1.** For $d=-2$, the images of the two summands span the powers $z^k$ with $k\ge0$ or $k\le-2$. The Laurent monomials are linearly independent, so $z^{-1}$ is outside the image. Its class is a basis of $\operatorname{coker}\delta=H^1$.

</div>

<div data-mb-solution="v3-0-2-answer" data-mb-for="v3-0-2">

- **0.2.** Take $[z^{-1}],[z^{-2}],\ldots,[z^{-d-1}]$ as the basis of the second group. With $dz$ as the canonical bundle frame, $\operatorname{Res}(z^az^{-b-1}\,dz)=\delta_{ab}$.

</div>

<div data-mb-solution="v3-0-3-answer" data-mb-for="v3-0-3">

- **0.3.** Take $V=\mathbb C^{\mathbb N}$ with the topology of coordinatewise convergence. The maximum seminorms on finite sets of coordinates make this a complete metrizable locally convex space. The map in $V\xrightarrow{\operatorname{id}}V$ has zero kernel and cokernel. Replacing the differential by zero makes both cohomology groups equal to $V$. The dimensions of the terms therefore do not determine finiteness of cohomology.

</div>

### Chapter 1

[Back to the exercises](01_complex_analytic_spaces_condensed_language.md#exercises)

<div data-mb-solution="v3-1-1-answer" data-mb-for="v3-1-1">

- **1.1.** Every prime ideal contains the nilpotents, hence contains $\bar z$. The quotient by $\bar z$ is the field $\mathbb C$, so $(\bar z)$ is the unique prime ideal. The point set is the same as that of the reduced point, while $\bar z\ne0$ and $\bar z^2=0$.

</div>

<div data-mb-solution="v3-1-2-answer" data-mb-for="v3-1-2">

- **1.2.** Every map from a discrete space is continuous, so the continuous maps are exactly all $S$-indexed families of functions. Both sides multiply holomorphic functions at the same index.

</div>

<div data-mb-solution="v3-1-3-answer" data-mb-for="v3-1-3">

- **1.3.** Choose $r_m\ge r$. The supremum norm after restriction to $\{|z|\le r\}$ is bounded by $p_m$, so the restriction map is continuous. Composing with $\Phi$ expresses the desired set as a continuous image of the compact space $S$.

</div>

### Chapter 2

[Back to the exercises](02_coherent_sheaves_and_derived_categories.md#exercises)

<div data-mb-solution="v3-2-1-answer" data-mb-for="v3-2-1">

- **2.1.** Place $\mathcal O_\Delta\xrightarrow{z-a}\mathcal O_\Delta$ in degrees $-1,0$. Multiplication is invertible away from $a$, and at $a$ it is injective with cokernel the residue field $\mathbb C$. Internal Hom gives multiplication by $-(z-a)$ in degrees $0,1$, with zero kernel and cokernel $\mathbb C_a$. Only $\mathcal Ext^1=\mathbb C_a$ is nonzero.

</div>

<div data-mb-solution="v3-2-2-answer" data-mb-for="v3-2-2">

- **2.2.** The natural map sends $\lambda\otimes g$ to $e\mapsto\lambda(e)g$. In a local frame $e_i$ for $E$, its inverse sends a map $h$ to $\sum_i e_i^\vee\otimes h(e_i)$. The formulas are inverse. Tensor and internal Hom are locally finite direct sum functors in this frame and hence exact. Applying the isomorphism term by term also computes both derived functors.

</div>

<div data-mb-solution="v3-2-3-answer" data-mb-for="v3-2-3">

- **2.3.** A stalk is a filtered colimit over open neighborhoods, which preserves kernels and cokernels. A sheaf with all stalks zero is zero. Exactness can therefore be checked on stalks. If the differential is zero, its kernel on each stalk is all of $\mathcal O_{\Delta,x}$, so the left arrow loses injectivity.

</div>

### Chapter 3

[Back to the exercises](03_dolbeault_complexes_and_liquid_modules.md#exercises)

<div data-mb-solution="v3-3-1-answer" data-mb-for="v3-3-1">

- **3.1.** Expanding gives $\sum_{j,k}\partial_{\bar z_k}\partial_{\bar z_j}f\,d\bar z_k\wedge d\bar z_j$. The diagonal wedge products vanish. Interchanging $j,k$ preserves the mixed partial derivative and reverses the wedge sign, so the other terms cancel in pairs.

</div>

<div data-mb-solution="v3-3-2-answer" data-mb-for="v3-3-2">

- **3.2.** Fix $U_i\cap U_j$ and for each $l$ first restrict to $U_l\cap U_i\cap U_j$. Applying $K$ then $\delta$ gives $\sum_l\theta_l(c_{lj}-c_{li})$. Applying $\delta$ then $K$ gives $\sum_l\theta_l(c_{ij}-c_{lj}+c_{li})$. After $\theta_l$ is applied, each summand extends to the double intersection because $\theta_l$ vanishes locally outside $U_l$. Cancelling terms leaves $\sum_l\theta_l(c_{ij})=c_{ij}$.

</div>

<div data-mb-solution="v3-3-3-answer" data-mb-for="v3-3-3">

- **3.3.** Choose $\chi$ equal to one on a neighborhood of $D'$ with compact support in $D$. Applying the integral formula to $\chi f$ gives $\partial_{\bar z}T(\chi f)=\chi f$, which equals $f$ on $D'$. For example, $(1-|\zeta|^2)^{-2}$ on the unit disk is not integrable near the boundary, and for fixed $z$ we have $|\zeta-z|<2$. The integrand from direct substitution need not be absolutely integrable on an annulus near the boundary.

</div>

### Chapter 4

[Back to the exercises](04_finiteness_of_coherent_cohomology.md#exercises)

<div data-mb-solution="v3-4-1-answer" data-mb-for="v3-4-1">

- **4.1.** If $\bar\partial_qy=0$, then $\langle y,\bar\partial_q^*b\rangle=\langle\bar\partial_qy,b\rangle=0$. Closed range ensures the Hodge decomposition uses actual images. Intersect the decomposition with $\ker\bar\partial_q$ to retain the boundary and harmonic summands. For a smooth closed form, a smooth preimage of $y-P_qy$ is $\bar\partial_{q-1}^*G_qy$.

</div>

<div data-mb-solution="v3-4-2-answer" data-mb-for="v3-4-2">

- **4.2.** The sequence $0\to E^{-1}\to E^0\to\mathcal F\to0$ gives

  $$
  \begin{aligned}
  0&\to H^0(E^{-1})\to H^0(E^0)\to H^0(\mathcal F)\to H^1(E^{-1})\to\cdots,\\
  \cdots&\to H^q(E^{-1})\xrightarrow{u_q}H^q(E^0)\to H^q(\mathcal F)
  \to H^{q+1}(E^{-1})\xrightarrow{u_{q+1}} H^{q+1}(E^0)\to\cdots .
  \end{aligned}
  $$

  By exactness, $0\to\operatorname{coker}u_q\to H^q(\mathcal F)\to\ker u_{q+1}\to0$ is short exact. The dimension of $H^q(\mathcal F)$ is thus the sum of the dimensions of those two finite-dimensional spaces.

</div>

<div data-mb-solution="v3-4-3-answer" data-mb-for="v3-4-3">

- **4.3.** The class is $[z^{-1}]+\tfrac12[z^{-2}]$. Set $f_0(z)=-e^z-1$ and $f_\infty(w)=(e^w-1-w-w^2/2)/w^3$. The numerator starts in Taylor degree three, so the function extends across $w=0$ to an entire function. Substitute $z^{-3}f_\infty(1/z)=e^{1/z}-1-z^{-1}-z^{-2}/2$ and subtract $f_0$ to obtain $g-\delta(f_0,f_\infty)=z^{-1}+z^{-2}/2$.

</div>

<div data-mb-solution="v3-4-4-answer" data-mb-for="v3-4-4">

- **4.4.** Let $\widetilde\rho_0$ be the new cutoff. Their difference $\widetilde\rho_0-\rho_0$ vanishes near both $0,\infty$, so $u=(\widetilde\rho_0-\rho_0)c_k$ extends by zero to a global smooth section. The differences of the new and old local preimages on both charts are the restrictions of $u$. Hence $\widetilde\alpha_k-\alpha_k=\bar\partial u$.

</div>

### Chapter 5

[Back to the exercises](05_serre_duality.md#exercises)

<div data-mb-solution="v3-5-1-answer" data-mb-for="v3-5-1">

- **5.1.** The form $\alpha$ has type $(0,i)$ and total degree $i$, so $\bar\partial(\alpha\wedge\beta)=\bar\partial\alpha\wedge\beta+(-1)^i\alpha\wedge\bar\partial\beta$. For $\beta$ of type $(n,n-i-1)$, $\partial(\alpha\wedge\beta)=0$. Stokes' theorem makes the sum of the two integrals vanish. Rearranging gives $\langle\bar\partial\alpha,\beta\rangle=(-1)^{i+1}\langle\alpha,\bar\partial\beta\rangle$.

</div>

<div data-mb-solution="v3-5-2-answer" data-mb-for="v3-5-2">

- **5.2.** Use the ordered bases $(1,z,z^2)$ and $([z^{-1}],[z^{-2}],[z^{-3}])$. The $(a,b)$ entry is the residue of $z^{a-b-1}\,dz$, giving the matrix $I_3$.

</div>

<div data-mb-solution="v3-5-3-answer" data-mb-for="v3-5-3">

- **5.3.** First move $f_*$ from the target to the source as $f^*$. Next express internal Hom over $X$ by maps from $f^*A\otimes F$. Third, move $f^!$ to the source as $f_!$. Fourth, use the projection formula to rewrite $f_!(f^*A\otimes F)$ as $A\otimes f_!F$. Fifth, apply the tensor–Hom adjunction on $Y$. The equivalences are natural in the test object $A$, so Yoneda gives the equivalence of the internal Hom objects.

</div>

### Chapter 6

[Back to the exercises](06_gaga.md#exercises)

<div data-mb-solution="v3-6-1-answer" data-mb-for="v3-6-1">

- **6.1.** The Taylor series of $\sin z$ has infinitely many nonzero terms, so the function is outside the image of $\mathbb C[z]\to\mathcal O(\mathbb C)$. The comparison of global sections already fails to be surjective.

</div>

<div data-mb-solution="v3-6-2-answer" data-mb-for="v3-6-2">

- **6.2.** For a complex $C$ in degrees $0,1,2$, let $\sigma_{\ge1}C$ be the subcomplex starting at $C^1$. Its quotient is $C^0$ in degree zero. Keeping only the last term of $\sigma_{\ge1}C$ gives a subcomplex $C^2[-2]$ with quotient $C^1[-1]$. These two short exact sequences give the triangles $\sigma_{\ge1}C\to C\to C^0\to(\sigma_{\ge1}C)[1]$ and $C^2[-2]\to\sigma_{\ge1}C\to C^1[-1]\to C^2[-1]$. The second triangle and comparison for the two single sheaves first give the comparison for $\sigma_{\ge1}C$. The first triangle then gives the comparison for $C$.

</div>

<div data-mb-solution="v3-6-3-answer" data-mb-for="v3-6-3">

- **6.3.** Expand the entire function as $f_0(z)=\sum_{k\ge0}a_kz^k$. Then $f_\infty(w)=\sum_{k\ge0}a_kw^{2-k}$, so holomorphicity at $0$ forces $a_k=0$ for all $k>2$. Every polynomial of degree at most two gives a holomorphic $f_\infty$.

</div>

### Chapter 7

[Back to the exercises](07_hirzebruch_riemann_roch.md#exercises)

<div data-mb-solution="v3-7-1-answer" data-mb-for="v3-7-1">

- **7.1.** Dual line bundles have Chern roots opposite to the original roots, so the splitting principle gives $\operatorname{ch}(E^\vee)=\sum_i e^{-x_i}$. Through degree four the expansion is $\operatorname{rk} E-c_1(E)+(c_1(E)^2-2c_2(E))/2$, since $\sum_i x_i^2=(\sum_i x_i)^2-2\sum_{i<j}x_ix_j$ gives the contribution from the quadratic term.

</div>

<div data-mb-solution="v3-7-2-answer" data-mb-for="v3-7-2">

- **7.2.** Apply the Whitney formula to the Euler sequence. The total Chern class of $\mathcal O$ is $1$ and that of the middle term is $(1+H)^2$, so $c_1(T_{\mathbb P^1})=2H$. Cancel the common factor $x$ in $x/(1-e^{-x})$ to get $(1-x/2+\cdots)^{-1}$. Truncating at $x^2=0$ gives $1+x/2$. Substitute $x=c_1(T_{\mathbb P^1})$ to get $1+H$.

</div>

<div data-mb-solution="v3-7-3-answer" data-mb-for="v3-7-3">

- **7.3.** For $r=\dim\operatorname{im}d$, the cohomology dimensions are $a-r$ and $b-r$. The alternating sum is $a-b$, the difference between the traces of the identity in degrees zero and one.

</div>

### Chapter 8

[Back to the exercises](08_six_functors_and_outlook.md#exercises)

<div data-mb-solution="v3-8-1-answer" data-mb-for="v3-8-1">

- **8.1.** On a neighborhood of $x\ne0$, $j$ is an isomorphism. Both stalks are $\mathbb C$ and the comparison is the identity. At $0$ the extension-by-zero stalk is zero. The ordinary pushforward stalk is $\mathbb C$, from constant sections on a connected small punctured disk. The comparison is the unique map $0\to\mathbb C$.

</div>

<div data-mb-solution="v3-8-2-answer" data-mb-for="v3-8-2">

- **8.2.** The adjunctions give $\operatorname{Map}(g_! f_! A,B)\simeq\operatorname{Map}(f_!A,g^!B)\simeq\operatorname{Map}(A,f^!g^!B)$ in succession. Substitute the given $(g\circ f)_!\simeq g_! f_!$ on the left, then use the adjunction for $(g\circ f)_!$ to get $\operatorname{Map}(A,(g\circ f)^!B)\simeq\operatorname{Map}(A,f^!g^!B)$. All steps commute with precomposition in $A$ and postcomposition in $B$, so Yoneda gives a natural equivalence in $B$.

</div>

<div data-mb-solution="v3-8-3-answer" data-mb-for="v3-8-3">

- **8.3.** Since $f$ is proper, $g^*f_*\simeq g^*f_!$. Compactly supported base change gives $g^*f_!\simeq f'_!g'^*$. The pullback $f'$ is still proper, so applying $f'_!\simeq f'_*$ now gives $g^*f_*\simeq f'_*g'^*$.

</div>

## 1. The Čech Computation for $\mathcal O(d)$ on $\mathbb P^1$

Take the cover $U_0=\{X_0\ne0\}$, $U_\infty=\{X_1\ne0\}$ and set $z=X_1/X_0$. The overlap is $\mathbb C^\times$. The transition function of $\mathcal O(d)$ is $z^d$.

The Čech complex is

$$
\mathbb C[z]\oplus z^d\mathbb C[z^{-1}]
\to
\mathbb C[z,z^{-1}].
$$

For $d\ge0$, the cokernel is zero and the kernel consists of polynomials of degree $\le d$, so

$$
h^0=d+1,\qquad h^1=0.
$$

For $d=-1$ both vanish. For $d\le-2$ the kernel is zero and the cokernel has representatives

$$
z^{-1},z^{-2},\ldots,z^{d+1}
$$

with dimension $-d-1$.

## 2. Propagating Finiteness through a Finite Resolution

Suppose $\mathcal F$ has a finite locally free resolution

$$
0\to E^{-m}\to\cdots\to E^0\to\mathcal F\to0.
$$

If every $H^q(X,E^i)$ is finite-dimensional, so is the cohomology of $\mathcal F$.

**Details.** Use the hypercohomology spectral sequence

$$
E_1^{p,q}=H^q(X,E^p)
\Rightarrow
\mathbb H^{p+q}(X,E^\bullet).
$$

Every $E_1^{p,q}$ is finite-dimensional and $p$ is bounded. Each subsequent page consists of subquotients of finite-dimensional spaces. Convergence gives a finite filtration with finite-dimensional graded pieces, so the abutment is finite-dimensional. Since $E^\bullet\to\mathcal F$ is a quasi-isomorphism, $\mathbb H^n(X,E^\bullet)\cong H^n(X,\mathcal F)$.

## 3. The Derived Form of Serre Duality

Assuming

$$
R\Gamma(X,F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(F,\omega_X^\bullet)),
$$

taking cohomology gives

$$
H^i(X,F)^\vee
\cong
H^{-i}(X,R\mathcal Hom(F,\omega_X^\bullet)).
$$

Finiteness ensures compatibility of the cohomology of the derived dual with ordinary duality. For a vector bundle in the smooth case $\omega_X^\bullet=\omega_X[n]$ and

$$
R\mathcal Hom(E,\omega_X[n])\simeq E^\vee\otimes\omega_X[n],
$$

so we obtain the classical formula

$$
H^i(X,E)^\vee\cong H^{n-i}(X,E^\vee\otimes\omega_X).
$$

## 4. From GAGA to the Derived Equivalence

If

$$
\operatorname{Coh}(Y)\simeq\operatorname{Coh}(Y^{an})
$$

is an exact equivalence, applying it termwise gives the functor on bounded complexes

$$
C^b(\operatorname{Coh}(Y))
\to
C^b(\operatorname{Coh}(Y^{an})).
$$

Exactness preserves acyclic complexes and therefore preserves quasi-isomorphisms. The functor descends to

$$
D^b(\operatorname{Coh}(Y))
\simeq
D^b(\operatorname{Coh}(Y^{an})).
$$

The quasi-inverse is obtained by applying the quasi-inverse of the original abelian equivalence termwise. For the subcategories with bounded coherent cohomology, also use the Ext comparison and finite truncation argument of Corollary 6.7.

## 5. The Finiteness Hypotheses for HRR

The left-hand side of HRR is

$$
\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E).
$$

This requires the following.

1. The groups $H^i(X,E)$ are finite-dimensional.
2. Only finitely many are nonzero.

Coherent cohomology finiteness on compact complex manifolds gives the first condition, and bounded cohomological dimension gives the second. These make the left side a well-defined integer.

## 6. The Clausen–Scholze Theorem Atlas

**AR.1.** AR.3 is a common prerequisite for AR.4 and AR.6.

**Solution.** Exactness of linear duality gives the degreewise cohomology formula for the derived dual. AR.3 makes the pairing one between finite-dimensional vector spaces, so the duality isomorphism yields the perfect pairing of AR.4. In AR.6, AR.3 makes each cohomology dimension a finite integer. Bounded coherent cohomology then gives a finite alternating sum for the Euler characteristic.

**AR.2.** Properness is essential to GAGA.

**Solution.** The algebraic global functions on $\mathbb A^1_\mathbb C$ are $\mathbb C[z]$, whereas its analytification $\mathbb C$ has the entire function $e^z$. Multiplying by $e^z$ is an endomorphism of the analytic structure sheaf with no algebraic preimage. This gives failure of both the $H^0$ comparison and fullness of analytification for coherent sheaves.

**AR.3.** The three steps of the liquid Dolbeault theorem.

**Solution.** The classical Dolbeault resolution computes $H^\bullet(X,E)$, and Hodge–Fredholm gives closed range and finite-dimensional harmonic representatives. The Fréchet criterion of CS26 makes the condensation of each term $p$-liquid. Finally, writing $Z^q,B^q$ for closed forms and boundaries, Fréchet parameter lifting applies to the map from degree $q-1$ of the complex onto $B^q$ and to $Z^q\twoheadrightarrow H^q_{\mathrm{top}}$. These two local lifting steps give the image and quotient in the condensed complex as $\underline{B^q}$ and $\underline{H^q_{\mathrm{top}}}$, respectively, completing the classical cohomology comparison.

**AR.4.** Categories and preservation in the six-functor formalism.

**Solution.** For a map of Hausdorff complex analytic spaces, CS26 Theorem 12.15 constructs $f_!:C_X\to C_Y$, where $C_X,C_Y$ are the derived liquid quasi-coherent categories. If an object's support is proper over $Y$, its $f_!$ agrees with $f_*$. For proper $f$ this gives the comparison on the whole category. Restriction to pseudo-coherent objects further requires $f_!D_{\mathrm{pc}}(X)\subseteq D_{\mathrm{pc}}(Y)$. For proper maps without boundary, Theorem 12.18 supplies this preservation for $f_*$.
[CS26, Theorems 12.15 and 12.18](https://arxiv.org/html/2605.11731v1)
