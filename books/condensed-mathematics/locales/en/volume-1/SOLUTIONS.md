# Solutions to Volume I

By Glen Li and GPT 6.2 Sol

## How to use these solutions

Look up each solution by its chapter exercise number. The final sections give full derivations for checking your work. [Chapter exercises](#chapter-exercises) · [Appendix exercises](#appendix-exercises) · [Solutions for all volumes](../SOLUTIONS.md)

## Chapter exercises

### Preface

[Return to the exercises](00_preface_and_plan.md#exercises)

<div data-mb-solution="v1-0-1-answer" data-mb-for="v1-0-1">

**0.1.** Continuous maps $h:S\to D$ correspond to eventually constant sequences $(h(n))$. The value $h(\infty)$ must be the eventual constant. [Full solution](#compact-parameters-and-local-lifting)

</div>

<div data-mb-solution="v1-0-2-answer" data-mb-for="v1-0-2">

**0.2.** Along $g:S'\to S$, restriction sends $a$ to $a\circ g$. The identity leaves $a$ fixed. Restricting first along $g$ and then along $h:S''\to S'$ gives $(a\circ g)\circ h=a\circ(g\circ h)$.

</div>

<div data-mb-solution="v1-0-3-answer" data-mb-for="v1-0-3">

**0.3.** Lifts on a finite cover have only finitely many image values. Conversely, the finite discrete subspace $b(K)$ gives a global lift. [Full solution](#compact-parameters-and-local-lifting)

</div>

### Chapter 1

[Return to the exercises](01_sites_and_sheaves.md#exercises)

<div data-mb-solution="v1-1-1-answer" data-mb-for="v1-1-1">

**1.1.** Two global sections with equal restrictions both glue the same matching family and are equal by uniqueness. [Full solution](#1-the-sheaf-condition-and-separatedness)

</div>

<div data-mb-solution="v1-1-2-answer" data-mb-for="v1-1-2">

**1.2.** Write $p_1:U_i\times_U U_j\to U_i$ and $p_2:U_i\times_U U_j\to U_j$. The equalizer diagram is

$$
F(U)\longrightarrow\prod_{i=1}^3F(U_i)
\overset{\displaystyle r_1}{\underset{\displaystyle r_2}{\rightrightarrows}}
\prod_{1\le i,j\le 3}F(U_i\times_UU_j),\qquad
r_1((s_i))_{ij}=p_1^*s_i,\quad r_2((s_i))_{ij}=p_2^*s_j .
$$

Include the comparison between the two projections on the self-fiber product of each covering object.

</div>

<div data-mb-solution="v1-1-3-answer" data-mb-for="v1-1-3">

**1.3.** In the poset of open subsets of $U$, an open set maps to both $U_i$ and $U_j$ exactly when it is contained in $U_i\cap U_j$. This is the universal property of the fiber product.

</div>

<div data-mb-solution="v1-1-4-answer" data-mb-for="v1-1-4">

**1.4.** On a discrete two-point space let $F(W)$ consist of the constant functions from $W$ to $\{0,1\}$. Then $F(\varnothing)$ is a singleton. Two constant functions agreeing on a cover agree at each point. Choosing distinct values on the two singletons gives compatibility on the empty overlap, but no constant function on the whole space glues them.

</div>

<div data-mb-solution="v1-1-5-answer" data-mb-for="v1-1-5">

**1.5.** For the empty family both products are singletons and both parallel arrows are identities, so the equalizer is a singleton. Thus $F(\varnothing)\cong *$. For the single-member cover $\{\operatorname{id}_{\varnothing}\}$, the diagram is $F(\varnothing)\xrightarrow{\operatorname{id}}F(\varnothing)\rightrightarrows F(\varnothing)$. All three arrows are identities, so every value satisfies it. In particular it holds for the constant two-point presheaf of Boundary Case 1.6A.

</div>

### Chapter 2

[Return to the exercises](02_compact_hausdorff_and_profinite.md#exercises)

<div data-mb-solution="v1-2-1-answer" data-mb-for="v1-2-1">

**2.1.** From an open cover, take a finite subcover on each summand and combine the finitely many subcovers. Within a summand the Hausdorff property separates points, while distinct summands themselves give disjoint open neighborhoods.

</div>

<div data-mb-solution="v1-2-2-answer" data-mb-for="v1-2-2">

**2.2.** For $f:X\to Z$ and $g:Y\to Z$, the fiber product is the preimage of the closed diagonal $\Delta_Z$ under $(f,g):X\times Y\to Z\times Z$. The subspace topology gives the universal property of a topological fiber product.

</div>

<div data-mb-solution="v1-2-3-answer" data-mb-for="v1-2-3">

**2.3.** If $x\in S_i$ and $y\in S_j$ have the same image under $q$, then $(x,y)\in S_i\times_S S_j$. Compatibility at that point gives $f_i(x)=f_j(y)$, or $\tilde f(x)=\tilde f(y)$. The case $i=j$ handles two preimages from the same covering object.

</div>

<div data-mb-solution="v1-2-4-answer" data-mb-for="v1-2-4">

**2.4.** The cover by all singletons has no finite subcover. Hence an infinite discrete space fails compactness and cannot be profinite.

</div>

<div data-mb-solution="v1-2-5-answer" data-mb-for="v1-2-5">

**2.5.** Let $Q$ be the intersection of all clopen sets containing $x$. First verify connectedness directly. If $Q$ is the union of two disjoint nonempty closed pieces, compact Hausdorff normality gives disjoint open neighborhoods $V,W$ of the pieces. We may suppose $x\in V$. The compact set $X\setminus(V\cup W)$ can be covered by complements of clopen sets containing $x$. Take a finite subcover and complement its union to get a clopen set $D$ containing $Q$ and contained in $V\cup W$. The set $D\cap V$ is also clopen in $X$, contains $x$, and omits part of $Q$, a contradiction. Total disconnectedness forces the connected set $Q$ to be $\{x\}$. For any open neighborhood $U\ni x$, the same finite subcover argument on $X\setminus U$ gives a clopen neighborhood inside $U$. [Characterization of connected components](https://stacks.math.columbia.edu/tag/08ZN)

</div>

<div data-mb-solution="v1-2-6-answer" data-mb-for="v1-2-6">

**2.6.** The empty family covers only $\varnothing$, and $T\to\varnothing$ forces $T=\varnothing$, so its pullback is still the empty cover. If the outer cover is empty, the composite family is empty. If an inner cover is empty, its target $S_i$ is empty. That branch covers no points and can be omitted from the composite family. For the empty cover in Theorem 2.8 it suffices to check $h_K(\varnothing)=\operatorname{Hom}(\varnothing,K)$, which contains the unique empty function.

</div>

### Chapter 3

[Return to the exercises](03_condensed_sets.md#exercises)

<div data-mb-solution="v1-3-1-answer" data-mb-for="v1-3-1">

**3.1.** For $s\in S$, take $p\in q^{-1}(s)$ and set $\varphi(s)=g(p)$. Two points of a fiber form an element of $P\times_S P$, so compatibility along the projections makes the value independent of $p$. For open $V\subseteq T$, we have $q^{-1}(\varphi^{-1}(V))=g^{-1}(V)$, which is open. By Lemma 2.6, $q$ is a quotient map, so $\varphi^{-1}(V)$ is open. Surjectivity of $q$ gives uniqueness of $\varphi$ satisfying $g=\varphi\circ q$.

</div>

<div data-mb-solution="v1-3-2-answer" data-mb-for="v1-3-2">

**3.2.** Restriction gives continuous functions on the two parts. Conversely, join the two functions. The preimage of an open set is the union of the open preimages in the two parts and is open in $S$. The constructions are inverse.

</div>

<div data-mb-solution="v1-3-3-answer" data-mb-for="v1-3-3">

**3.3.** Yoneda sends a natural transformation $\underline K\to\underline L$ to the image of $\operatorname{id}_K$, a continuous map $g:K\to L$. Conversely, postcomposition with $g$ defines the transformation.

</div>

<div data-mb-solution="v1-3-4-answer" data-mb-for="v1-3-4">

**3.4.** Give the set of real numbers the usual and discrete topologies. On the parameter space $S$ of the preface the usual topology allows $a(n)=1/n$, $a(\infty)=0$. The discrete topology requires the sequence to be eventually equal to $a(\infty)$. An isomorphism between the condensed sets would give a bijection $u:\mathbb R\to\mathbb R$ at a point. Naturality would send $a$ to the pointwise composite $u\circ a$, which still has infinite image and cannot be continuous into the discrete real numbers.

</div>

<div data-mb-solution="v1-3-5-answer" data-mb-for="v1-3-5">

**3.5.** The ordinal $\lambda$ is a limit ordinal, so each basic neighborhood $(\beta,\lambda]$ contains a smaller ordinal. On the other hand, $\operatorname{cf}(\lambda)>\kappa$ gives an upper bound $\beta<\lambda$ for $f(S)\setminus\{\lambda\}$ for every test map $f:S\to[0,\lambda]$. Thus $f^{-1}(\{\lambda\})=f^{-1}((\beta,\lambda])$ is open.

</div>

### Chapter 4

[Return to the exercises](04_condensed_abelian_groups.md#exercises)

<div data-mb-solution="v1-4-1-answer" data-mb-for="v1-4-1">

**4.1.** Evaluate the multiplication, unit, and inverse of the abelian group object at $S$ to obtain $A(S)$. These operations are morphisms of condensed sets, so restriction along $g:S'\to S$ preserves them. The identity and composition laws are inherited from the underlying presheaf, which already satisfies the sheaf condition.

</div>

<div data-mb-solution="v1-4-2-answer" data-mb-for="v1-4-2">

**4.2.** The sum $f+g$ is the composite of $(f,g):S\to G\times G$ with continuous addition. Inversion is also induced by a continuous map. The group axioms hold pointwise because they hold in $G$. Precomposition preserves the pointwise operations.

</div>

<div data-mb-solution="v1-4-3-answer" data-mb-for="v1-4-3">

**4.3.** A matching family of kernel sections glues uniquely to $a$ in $A$. Its image $f(a)$ is zero on every member of the cover, so separatedness of $B$ gives $f(a)=0$. The gluing thus lies in the kernel.

</div>

<div data-mb-solution="v1-4-4-answer" data-mb-for="v1-4-4">

**4.4.** Choose continuous sections of the quotient map on two closed arcs. The integer-valued difference function of a global lift would be constant on a connected interval, but its endpoint values differ by $1$. [Full solution](#compact-parameters-and-local-lifting)

</div>

### Chapter 5

[Return to the exercises](05_comparison_of_test_sites.md#exercises)

<div data-mb-solution="v1-5-1-answer" data-mb-for="v1-5-1">

**5.1.** Denote the arrows $P\to K\leftarrow Q$ by $p,q$. Then $P\times_KQ$ is the inverse image of the Hausdorff diagonal $\Delta_K$ along $(p,q)$.

</div>

<div data-mb-solution="v1-5-2-answer" data-mb-for="v1-5-2">

**5.2.** For a compact Hausdorff test object $S$, Theorem 5.4 provides a profinite surjection $P\to S$. Lemma 5.5 puts $P\times_S P$ in the profinite site as well. Applying Theorem 5.2 to this cover yields

$$
\underline K(S)\cong
\operatorname{Eq}\bigl(F(P)\rightrightarrows F(P\times_S P)\bigr),
\qquad F=\underline K|_{\mathbf{ProFin}_\kappa}.
$$

The right-hand side uses only the restriction and its pullbacks along the projections. For $S'\to S$ choose a surjection $Q\to P\times_S S'$ with $Q$ profinite. Pull the matching section in $F(P)$ back along $Q\to P$. The projections from $Q\times_{S'}Q$ composed with $Q\to P$ give a map to $P\times_SP$. Pulling back the original matching equality along that map checks compatibility of the new section. Read the section using the equalizer for $Q\to S'$ to obtain the desired restriction.

</div>

<div data-mb-solution="v1-5-3-answer" data-mb-for="v1-5-3">

**5.3.** Equality of the restrictions along the two projections means precisely that the map is constant on the fibers of $q$. The quotient topology gives continuous descent. [Full solution](#matching-on-the-test-site)

</div>

<div data-mb-solution="v1-5-4-answer" data-mb-for="v1-5-4">

**5.4.** Given $\{U_i\to U\}$ and $T\to U$, pull back to $T\times_UU_i\to T$, then choose a $\mathcal D$-cover of each pullback object. The composites cover $T$. To compare two restrictions on $U_i\times_UU_j$, cover the overlap in $\mathcal D$ and use separatedness to test equality. This allows the overlap itself to lie outside $\mathcal D$.

</div>

### Chapter 6

[Return to the exercises](06_extremally_disconnected_spaces.md#exercises)

<div data-mb-solution="v1-6-1-answer" data-mb-for="v1-6-1">

**6.1.** Every open set in a discrete space is closed, so its closure is the original open set.

</div>

<div data-mb-solution="v1-6-2-answer" data-mb-for="v1-6-2">

**6.2.** Each $S_i$ is clopen in the finite disjoint union. By continuity, the sets $E_i=\sigma^{-1}(S_i)$ are clopen, disjoint, and cover $E$. On the $i$th part, $\sigma|_{E_i}$ gives a lift into $S_i$.

</div>

<div data-mb-solution="v1-6-3-answer" data-mb-for="v1-6-3">

**6.3.** Use the notation of Theorem 6.11. The identities $f(a_i)=b|_{S_i}$ and the product description on the disjoint union give $f(\tilde a)=q^*b$. Then $f_E(a)=f_E(\sigma^*\tilde a)=\sigma^*(f(\tilde a))=(q\sigma)^*b=b$.

</div>

<div data-mb-solution="v1-6-4-answer" data-mb-for="v1-6-4">

**6.4.** The identity projections give compatibility automatically on the self-overlaps. The mixed overlap is the point $\{\infty\}$, where the two sections must agree. [Full solution](#matching-on-the-test-site)

</div>

### Chapter 7

[Return to the exercises](07_free_objects_and_projectives.md#exercises)

<div data-mb-solution="v1-7-1-answer" data-mb-for="v1-7-1">

**7.1.** Restrict $\mathbb Z[X]\to A$ along the generator map $X\to U\mathbb Z[X]$ to get $X\to U(A)$. In the reverse direction extend the image of $x\in X(S)$ linearly to $\mathbb Z[X(S)]$. Naturality gives a presheaf morphism, which extends by the sheafification adjunction. Both composites are uniquely determined by the original values on the generators.

</div>

<div data-mb-solution="v1-7-2-answer" data-mb-for="v1-7-2">

**7.2.** The representing formula identifies Hom with $\operatorname{ev}_E$, which preserves epimorphisms. [Full solution](#3-free-objects-on-ed-spaces-are-projective)

</div>

<div data-mb-solution="v1-7-3-answer" data-mb-for="v1-7-3">

**7.3.** Let $q:E\to S$ be an extremally disconnected cover, and take $b\in A(S)$. Write $a=q^*b$ and use the direct summand indexed by $(E,a)$. The generator of $\mathbb Z[\underline E](E)$ given by $\operatorname{id}_E$ enters the direct sum through that summand, and $\Phi_E$ sends it to $a$. If $E$ is not the chosen representative, transfer $q$ and $a$ along an isomorphism first. Every $b$ therefore meets the local lifting criterion of Chapter 4.

</div>

<div data-mb-solution="v1-7-4-answer" data-mb-for="v1-7-4">

**7.4.** For an epimorphism $A\to B$, a map from a direct sum of projectives to $B$ is a family of maps from the individual summands. Lift each one, and assemble the lifts into a map to $A$ by the universal property of the direct sum.

</div>

<div data-mb-solution="v1-7-5-answer" data-mb-for="v1-7-5">

**7.5.** Fix $A\in\mathbf{CondAb}$. By the universal property of free objects on representables, $\phi:F(P)\to A$ corresponds to a pair $(b_{\rm e},b_{\rm o})\in A(S_{\rm e})\times A(S_{\rm o})$. The composite $\phi i$ has value $b_{\rm e}(\infty)-b_{\rm o}(\infty)$ on the point generator. Thus $\phi i=0$ if and only if the sections agree on the overlap, which by the sheaf condition is equivalent to a unique antecedent in $A(S)$. Use Proposition 7.3 again to turn that section of $A(S)$ into a map $F(S)\to A$. Every $\phi$ annihilating $i$ thus factors uniquely through $F(q)$, which is the cokernel property.

Choose $F(P)\to F(*)$ corresponding to the section constant at the point generator on the even branch and zero on the odd branch. It sends $\delta_{\rm e}-\delta_{\rm o}$ to the point generator and so is a left inverse of $i$. Thus $i$ is monic and $\ker F(q)\cong F(*)$. The section $s$ of Example 7.3A gives the splitting $F(P)\cong F(*)\oplus F(S)$.

</div>

### Chapter 8

[Return to the exercises](08_exactness_and_first_ext.md#exercises)

<div data-mb-solution="v1-8-1-answer" data-mb-for="v1-8-1">

**8.1.** The zero section and the given section restrict to the same matching family. By uniqueness of gluing they are equal.

</div>

<div data-mb-solution="v1-8-2-answer" data-mb-for="v1-8-2">

**8.2.** For extremally disconnected $E$, this free object is projective, admitting a resolution with just a degree-zero term. Applying Hom gives zero cohomology in positive degrees.

</div>

<div data-mb-solution="v1-8-3-answer" data-mb-for="v1-8-3">

**8.3.** The direct-sum universal property gives $\operatorname{Hom}(P,B)\cong\prod_\alpha\operatorname{Hom}(\mathbb Z[\underline{E_\alpha}],B)$. The representing formula of Chapter 7 identifies each factor with $B(E_\alpha)$. This identification holds for every $E_\alpha$, including ones that are not extremally disconnected.

</div>

<div data-mb-solution="v1-8-4-answer" data-mb-for="v1-8-4">

**8.4.** Take $B=\underline N$ in Proposition 8.6 to obtain ordinary $\operatorname{Ext}^n(M,N)$ since $\underline N(*)=N$. The map $\underline j(*)$ in Example 8.7 is already an isomorphism, so $Q(*)=0$ and ordinary Ext in degree $1$ is zero. The condensed sequence fails to split, so the connecting map takes $\operatorname{id}_Q$ to a nonzero class.

</div>

### Chapter 9

[Return to the exercises](09_tensor_products_and_condensed_rings.md#exercises)

<div data-mb-solution="v1-9-1-answer" data-mb-for="v1-9-1">

**9.1.** For $u:A\otimes B\to C$, the corresponding biadditive map takes $(a,b)$ to $u(a\otimes b)$. Postcomposing with $C\to D$ applies that morphism after the displayed formula. Precomposing with $A'\to A$ and $B'\to B$ uses the induced tensor morphism, which sends $a'\otimes b'$ to the pure tensor of their images. This gives the same precomposition formula. The universal property makes these maps uniquely determined by the formulas.

</div>

<div data-mb-solution="v1-9-2-answer" data-mb-for="v1-9-2">

**9.2.** Since $S$ is discrete, every function $S\to R$ is continuous. Addition, multiplication, and the unit are defined coordinatewise.

</div>

<div data-mb-solution="v1-9-3-answer" data-mb-for="v1-9-3">

**9.3.** Let $\mu:R\otimes R\to R$ be multiplication and $\eta:\underline{\mathbb Z}\to R$ the unit. Let $\alpha:(R\otimes R)\otimes R\to R\otimes(R\otimes R)$ be the associativity constraint and $\lambda_R,\rho_R$ the left and right unit constraints. The commuting diagrams are expressed by

$$
\mu\circ(\mu\otimes 1_R)=\mu\circ(1_R\otimes\mu)\circ\alpha,\qquad
\mu\circ(\eta\otimes 1_R)=\lambda_R,\qquad
\mu\circ(1_R\otimes\eta)=\rho_R .
$$

</div>

<div data-mb-solution="v1-9-4-answer" data-mb-for="v1-9-4">

**9.4.** Take the singleton indicators as a basis in both copies of $\mathbb Z^m$. The tensors $e_i\otimes e_j$ form a basis of the domain, and the restriction to the $k$th point is $\delta_{ik}\delta_{jk}$. Thus the map extracts the diagonal of an $m\times m$ integer matrix. The kernel is free of rank $m(m-1)$, generated by all off-diagonal positions. Separatedness fails for every $m\ge2$.

</div>

### Chapter 10

[Return to the exercises](10_condensed_modules.md#exercises)

<div data-mb-solution="v1-10-1-answer" data-mb-for="v1-10-1">

**10.1.** Let $m:R\otimes M\to M$ be the action and $\mu,\eta$ the multiplication and unit. Require the following on $(R\otimes R)\otimes M$ and $\underline{\mathbb Z}\otimes M$, respectively.

$$
m\circ(\mu\otimes 1_M)=m\circ(1_R\otimes m)\circ\alpha,\qquad
m\circ(\eta\otimes 1_M)=\lambda_M.
$$

</div>

<div data-mb-solution="v1-10-2-answer" data-mb-for="v1-10-2">

**10.2.** If $S$ is discrete, every function $S\to M$ is continuous. The action of $R^S$ is $(r_s)_s\cdot(m_s)_s=(r_s m_s)_s$.

</div>

<div data-mb-solution="v1-10-3-answer" data-mb-for="v1-10-3">

**10.3.** The Hom bijection sends $u:R[\underline S]\to M$ to its value on the generator corresponding to $\operatorname{id}_S$. Postcomposing with $M\to N$ and then evaluating gives the same value as evaluating in $M(S)$ and then applying $M(S)\to N(S)$.

</div>

<div data-mb-solution="v1-10-4-answer" data-mb-for="v1-10-4">

**10.4.** For $b\in M(S)$ choose an extremally disconnected cover $q:E\to S$. Use the free module in the direct sum indexed by $(E,q^*b)$. Under $\Phi$ its generator on $E$ maps to $q^*b$. The local lifting criterion for the underlying sheaves makes $\Phi$ epic.

</div>

<div data-mb-solution="v1-10-5-answer" data-mb-for="v1-10-5">

**10.5.** An $R$-linear map from $M\otimes_RN$ to a condensed $R$-module $P$ corresponds to an $R$-bilinear map $M\times N\to P$. In the coequalizer description, first view $M\otimes N\to P$ as a biadditive map. The condition $b(rm,n)=b(m,rn)$ makes it descend, and $b(rm,n)=r b(m,n)$ ensures $R$-linearity.

</div>

### Chapter 11

[Return to the exercises](11_derived_tensor_and_tor.md#exercises)

<div data-mb-solution="v1-11-1-answer" data-mb-for="v1-11-1">

**11.1.** The object $H_0(P_\bullet\otimes_R N)$ is the cokernel of $P_1\otimes_RN\to P_0\otimes_RN$. By right exactness this is $\operatorname{coker}(P_1\to P_0)\otimes_RN=M\otimes_RN$.

</div>

<div data-mb-solution="v1-11-2-answer" data-mb-for="v1-11-2">

**11.2.** The representing formula of Chapter 10 gives $\operatorname{Hom}_R(R[\underline E],-)\cong(-)(E)$, which is exact, so $R[\underline E]$ is projective. Use a projective resolution of length zero. The tensor complex is zero in positive homological degrees, so the corresponding Tor objects vanish.

</div>

<div data-mb-solution="v1-11-3-answer" data-mb-for="v1-11-3">

**11.3.** The six consecutive terms are

$$
\begin{aligned}
\operatorname{Tor}^R_1(M',N)&\to\operatorname{Tor}^R_1(M,N)
\to\operatorname{Tor}^R_1(M'',N)\\
&\xrightarrow{\partial}M'\otimes_RN\to M\otimes_RN\to M''\otimes_RN.
\end{aligned}
$$

The map $\partial$ comes from the sequence of complexes that remains split degreewise after tensoring. At an extremally disconnected $E$, lift a degree-$1$ cycle from the right-hand complex, differentiate it, and read the resulting degree-zero homology class in the left-hand complex. The direction is $\operatorname{Tor}_1^R(M'',N)\to M'\otimes_RN$. The last term is followed by $0$. [The long exact sequence in detail](#5-the-long-exact-tor-sequence)

</div>

<div data-mb-solution="v1-11-4-answer" data-mb-for="v1-11-4">

**11.4.** Choose the projective augmentations $\varepsilon':P'_0\to M'$ and $\varepsilon'':P''_0\to M''$. Use projectivity to lift $\varepsilon''$ along $M\to M''$ to $s:P''_0\to M$. The middle augmentation is $(u\varepsilon',s)$, with $u:M'\to M$. Apply the snake lemma to the two short exact rows. The two outside augmentations have zero cokernel, so the middle one is epic and the three kernels form a short exact sequence. Repeat on the successive kernels to obtain projective direct sums and chain maps in every degree. [Details of the construction](I_horseshoe_and_derived_functor_formalism.md#i2-the-horseshoe-lemma)

</div>

### Chapter 12

[Return to the exercises](12_solid_abelian_groups.md#exercises)

<div data-mb-solution="v1-12-1-answer" data-mb-for="v1-12-1">

**12.1.** The system of finite quotients of finite discrete $S$ includes $S$ itself, so $\mathbb Z^\square[S]\cong\mathbb Z[\underline S]$ and the Dirac map is the identity under this identification.

</div>

<div data-mb-solution="v1-12-2-answer" data-mb-for="v1-12-2">

**12.2.** The image of $S\to\mathbb Z$ is finite and its nonempty fibers form a finite clopen partition. The system in Section 12.1 includes the finite quotient defined by this partition. Sending each part to its integer gives the required factorization.

</div>

<div data-mb-solution="v1-12-3-answer" data-mb-for="v1-12-3">

**12.3.** Choose a basis with $C(S,\mathbb Z)\cong\bigoplus_I\mathbb Z$. The set of functions has cardinality at most $2^{\max(\aleph_0,|S|)}<\kappa$, so $|I|<\kappa$. For any profinite parameter $T$, the formula in Section 12.2 gives $\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))\cong\prod_I C(T,\mathbb Z)$. This is natural in $T$ and gives an isomorphism of condensed objects by site comparison.

</div>

<div data-mb-solution="v1-12-4-answer" data-mb-for="v1-12-4">

**12.4.** Solidity gives a unique extension $\tilde f:\mathbb Z^\square[S]\to A$ of the condensed morphism $f:\underline S\to U(A)$. The measure $\mu$ is a section of the domain at the point. Set $\int_S f\,d\mu=\tilde f_*(\mu)\in A(*)$. For the Dirac measure $\delta_s$ this is $f_*(s)$ because composing the extension with the Dirac map gives $f$. Additivity in $\mu$ follows since $\tilde f_*$ is a group homomorphism.

</div>

### Chapter 13

[Return to the exercises](13_solid_tensor_products.md#exercises)

<div data-mb-solution="v1-13-1-answer" data-mb-for="v1-13-1">

**13.1.** The object $P=\prod_{n\ge1}\underline{\mathbb Z}$ in Example 13.4A is solid. The solidification unit for $P\otimes P$ at a point gives only finite sums of rank-one matrices, whereas the solidification includes the infinite identity matrix. The unit would be an isomorphism if $P\otimes P$ were solid. Hence $P\otimes P$ is not solid.

</div>

<div data-mb-solution="v1-13-2-answer" data-mb-for="v1-13-2">

**13.2.** The free solid objects on finite discrete $S,T$ are direct sums of $|S|$ and $|T|$ copies of the unit, respectively. Distributing the tensor gives a sum of copies of the unit indexed by $(s,t)\in S\times T$. At a point, the formula sends $[s]\otimes[t]$ to $[(s,t)]$.

</div>

<div data-mb-solution="v1-13-3-answer" data-mb-for="v1-13-3">

**13.3.** Use the solid tensor, its unit, and the corresponding constraints in the three equalities of Exercise 9.3, and add $\mu\circ\tau=\mu$, where $\tau:R\otimes^\square R\to R\otimes^\square R$ swaps the factors. [Associativity and the unit laws](#chapter-9)

</div>

### Chapter 14

[Return to the exercises](14_analytic_rings.md#exercises)

<div data-mb-solution="v1-14-1-answer" data-mb-for="v1-14-1">

**14.1.** Restricting to the summands identifies $C(\coprod_i S_i,\mathbb Z)$ with the finite direct sum of the separate groups of functions. Hom into $C(T,\mathbb Z)$ for any profinite $T$ turns this sum into a product. By the evaluation formula following Proposition 12.3, extending measures on each summand to the full union and adding them is the inverse isomorphism. Finite products are also direct sums, and the empty family gives the zero function group and zero measure object.

</div>

<div data-mb-solution="v1-14-2-answer" data-mb-for="v1-14-2">

**14.2.** Both tests use precomposition with a Dirac map. Solidity uses $\mathbb Z[\underline S]\to\mathbb Z^\square[S]$. The analytic module test uses $A[\underline S]\to\mathcal M[S]$ in condensed $A$-modules. For $(\underline{\mathbb Z},\mathbb Z^\square[-])$, the conditions agree. Section 14.5 cites the structural theorem comparing the profinite and extremally disconnected test families.

</div>

<div data-mb-solution="v1-14-3-answer" data-mb-for="v1-14-3">

**14.3.** An element consists of weights $(a_s)_{s\in S_i}$ on each finite quotient $S_i$. For a clopen $V\subseteq S$, choose a quotient $S_i$ in which $V$ is the union of blocks and add their weights to obtain $\mu(V)$. Pushforward along a quotient sums over fibers, so passage to a common refinement gives the same value. Refining for two disjoint clopens yields $\mu(V\sqcup W)=\mu(V)+\mu(W)$. Conversely, the measure values of the blocks of each $S_i$ recover all the weights, and finite additivity gives compatibility across quotients.

</div>

<div data-mb-solution="v1-14-4-answer" data-mb-for="v1-14-4">

**14.4.** The analytic ring axiom additionally asks that complexes of direct sums of the chosen measure modules satisfy the derived internal Hom comparison. Classical bounded Radon measures give a theory of measures, but fixed $\mathcal M_1$ fails this axiom on account of the Ribe extension. For $0<p\le1$, Theorem 7.11 uses $\mathcal M_{<p}$ to obtain an analytic ring. [Scholze's Example 7.10 and Theorem 7.11](https://arxiv.org/html/2605.03658v1)

</div>

### Chapter 15

[Return to the exercises](15_globalization_and_duality.md#exercises)

<div data-mb-solution="v1-15-1-answer" data-mb-for="v1-15-1">

**15.1.** The normalization is $\lvert0\rvert=0$ and $\lvert1\rvert=1$, multiplicativity is $\lvert ab\rvert=\lvert a\rvert\lvert b\rvert$, and the triangle inequality is $\lvert a+b\rvert\le\max(\lvert a\rvert,\lvert b\rvert)$. The condition $|A^+|\le1$ requires every element of the bounded subring to have value at most $1$.

</div>

<div data-mb-solution="v1-15-2-answer" data-mb-for="v1-15-2">

**15.2.** The open $U(p/1)$ is the whole space and its Huber pair is still $(\mathbb Q,\mathbb Z)$. The open $U(1/p)$ contains only the points with $|p|=1$. [Full solution](#analytic-localization-and-affine-pushforward)

</div>

<div data-mb-solution="v1-15-3-answer" data-mb-for="v1-15-3">

**15.3.** The triangle is $j_!A\to A\to A_\infty\to j_!A[1]$. The cofiber of the injection $A\hookrightarrow A_\infty$ is concentrated in cohomological degree $0$, so $j_!A\simeq(A_\infty/A)[-1]$. Its only possibly nonzero cohomology is in degree $1$. [Full solution](#analytic-localization-and-affine-pushforward)

</div>

<div data-mb-solution="v1-15-4-answer" data-mb-for="v1-15-4">

**15.4.** Substitute $f_!\simeq f_*$ on the left of $\operatorname{Hom}(f_!N,M)\cong\operatorname{Hom}(N,f^!M)$, giving $\operatorname{Hom}(f_*N,M)\cong\operatorname{Hom}(N,f^!M)$.

</div>

## Appendix exercises

### Appendix B

[Return to Appendix B](B_site_comparison_theorem.md#exercises)

**B.1.** Let $a:D\to U$ and take two refinements $\{V_i\to D\}$ and $\{W_j\to D\}$ of the pulled-back cover. Take a $\mathcal D$-cover of each $V_i\times_DW_j$. On every resulting test object $T$ the composites to $D$ and then to $U$ agree. The arrows to the original covering objects therefore meet the matching test from B.2 and give equal restrictions. The gluings of the two families agree on this common refinement, so separatedness gives equality on $D$.

**B.2.** Take $\mathcal C=\operatorname{Open}(X)$ and let $\mathcal D$ consist of the opens in a basis. Every open set is covered by basis elements, so Appendix B applies. To reconstruct $F(U)$, give a section on each basis element $B\subset U$, requiring compatibility under inclusions of basis elements. Even if two basis elements have intersection outside the basis, compare on every basis element in the intersection. The resulting compatible families are exactly the sections of $F(U)$.

**B.3.** For $P\to K\leftarrow Q$ with $P,Q$ profinite and $K$ compact Hausdorff, the fiber product $P\times_KQ$ is the closed preimage of the diagonal in $P\times Q$, so it is profinite and the identity is already a profinite cover. If only one domain is profinite, the fiber product is still compact Hausdorff and Theorem 5.4 supplies a profinite cover.

### Appendix C

[Return to Appendix C](C_sheaves_of_abelian_groups.md#exercises)

**C.1.** For a small diagram $F_i$, put $F(U)=\varprojlim_i F_i(U)$. Matching families for a fixed cover are formed by products and equalizers, both limits and hence commuting with this limit. The sheaf conditions of the individual $F_i$ therefore give the sheaf condition for $F$.

**C.2.** Take $\underline{\pi}:\underline{\mathbb R}\to\underline{\mathbb R/\mathbb Z}$. The inclusions of two closed arcs admit continuous lifts, and pulling back the arc cover along any test map gives local lifts. The identity parameter on the target circle has no global lift: its lift on the interval $[0,1]$ would differ from $t$ by a constant integer, but the endpoints parametrize the same point of the circle. [The closed-arc calculation](#compact-parameters-and-local-lifting)

**C.3.** For $b\in B(E)$, use Proposition C.3 to choose lifts $a_i\in A(E_i)$ on a cover. The disjoint-union product condition assembles $\tilde a\in A(\coprod_i E_i)$. For the combined surjection $q:\coprod_i E_i\to E$, Proposition 6.7 gives a section $\sigma$. Equality on each part gives $f(\tilde a)=q^*b$. Thus $f(\sigma^*\tilde a)=\sigma^*q^*b=b$.

### Appendix E

[Return to Appendix E](E_sheaf_modules_and_internal_hom.md#exercises)

**E.1.** At each $U$, a bilinear map $M(U)\times N(U)\to P(U)$ factors uniquely through $M(U)\otimes_{R(U)}N(U)$. If the original maps respect restriction, then along $V\to U$ the two composites agree on pure tensors and hence on all linear combinations. Conversely, restrict a presheaf morphism along the map of pure tensors.

**E.2.** For any sheaf of modules $P$, a morphism from the presheaf tensor product to $P$ extends uniquely along the unit of sheafification. This is the module version of the adjunction from Appendix H. By E.1 the morphisms are exactly natural bilinear families, so the sheafification still represents the required universal property.

**E.3.** The action gives $R\otimes_R M\to M$, sending $r\otimes m$ to $rm$. The inverse is $m\mapsto1\otimes m$. One composite is the identity by the unit law. The other is the identity on pure tensors by the balancing relation $1\otimes rm=r\otimes m$, and remains the identity after sheafification.

**E.4.** Flatness makes $F\otimes_R-$ preserve the monomorphism at the left end. Right exactness from Proposition E.6 makes $F\otimes_R M''$ the cokernel of the preceding arrow. Together they give the short exact sequence after tensoring.

### Appendix F

[Return to Appendix F](F_nobeling_and_solid_calculations.md#exercises)

**F.1.** Choose $t_s$ in each fiber over $s\in S$. Take the complement $Q=\{g\in C(T,\mathbb Z):g(t_s)=0\text{ for every }s\}$. Every $g$ decomposes uniquely as $q^*f+(g-q^*f)$ with $f(s)=g(t_s)$. The second term lies in $Q$, whose basis is given by indicators of the points that were not chosen as $t_s$.

**F.2.** Use $\mathbb Z_p\cong\varprojlim_n\mathbb Z/p^n$. Pull functions back along the finite quotient tower modulo $p^n$. A continuous integer-valued function is constant near each point on a congruence class for some $p^n$. Take a finite subcover of such congruence classes and the largest $n$ among them to factor the function at that level. Thus $C(\mathbb Z_p,\mathbb Z)$ is the filtered union of the pullbacks. F.1 gives a free complement at each step, of rank $p^{n+1}-p^n$. Starting at $n=0$ with the constants, take the successive direct sums, which agree across levels. The union is free.

**F.3.** For each $x\in S_n$ choose $x0$ from its extensions $x0,x1$. The complement of F.1 is generated by the indicators $e_{x1}$. Pulling all functions back to $S_3$ gives

$$
C(S_3,\mathbb Z)\cong
C(S_1,\mathbb Z)\oplus
\bigoplus_{x\in S_1}\mathbb Z e_{x1}\oplus
\bigoplus_{y\in S_2}\mathbb Z e_{y1}.
$$

The three free groups have ranks $2,2,4$, respectively. Write the successive decompositions using evaluation at $y0$ and $x0$.

**F.4.** Let $S=*$ and choose either $\{1\}$ or $\{-1\}$ as the free basis of $C(*,\mathbb Z)$. The same Dirac measure corresponds to $f\mapsto f(*)$, with coordinates $1$ and $-1$ in the respective bases. The measure functional is the same.

### Appendix G

[Return to Appendix G](G_basic_ext_and_tor_calculations.md#exercises)

**G.1.** Degree-zero cohomology is $\ker(\operatorname{Hom}(P_0,A)\to\operatorname{Hom}(P_1,A))$. Since $M$ is the cokernel of $P_1\to P_0$, maps in the kernel factor uniquely through $M$. Thus it is $\operatorname{Hom}(M,A)$.

**G.2.** Identify the target morphism with a section of $B(E)$ using Proposition 7.3. Given the sheaf epimorphism $A\to B$, take local lifts on a cover, assemble a section over the coproduct of the covering objects, and pull back along a Gleason section. The representing formula for the free object then gives the desired linear lift. [Detailed projective lifting](#3-free-objects-on-ed-spaces-are-projective)

**G.3.** Precompose by $d:P_1\to P_0$ to obtain

$$
\operatorname{Ext}^1(M,A)=
\operatorname{coker}\!\left(
\operatorname{Hom}(P_0,A)\xrightarrow{d^*}\operatorname{Hom}(P_1,A)
\right).
$$

Degree $2$ of the resolution is zero, so every degree-$1$ cochain is a cocycle.

**G.4.** A projective resolution of length $n$ has terms only in degrees $0,\ldots,n$. Applying $\operatorname{Hom}(-,A)$ gives the same range, so cohomology vanishes for $i>n$.

### Appendix H

[Return to Appendix H](H_exact_sheafification_and_derived_tools.md#exercises)

**H.1.** The matching family on every cover glues uniquely to an element of $F(U)$. Gluing respects refinement, since restrictions on the refinement come from the same global section. This gives $F^+(U)\to F(U)$, inverse to representing a global section by the identity cover.

**H.2.** In the second plus construction the restrictions of $s$ and $0$ agree along some cover $\{U_i\to U\}$, meaning that the two agree in each $F^+(U_i)$. Unpack the first plus construction to get another cover $\{V_{ij}\to U_i\}_j$ for each $i$ on which the restrictions of $s$ agree with the original presheaf's zero section. Compose to get the desired cover $\{V_{ij}\to U\}_{i,j}$.

**H.3.** Sheafification adjunction and presheaf Yoneda give $\operatorname{Hom}(\mathbb Z[h_V],A)\cong A(V)$. For a nonzero sheaf morphism $f:A\to B$, choose $U$ and $a\in A(U)$ with $f_U(a)\ne0$. If $V$ is the skeletal representative, use the isomorphism $V\to U$ to pull $a$ back to $V$. The resulting element still has nonzero image, since restriction along an isomorphism is invertible. Thus the free sheaf on this representative detects $f$. Use the associated $\mathbb Z[h_V]\to A$ on the $V$-summand and zero on the others to get $G\to A$ with nonzero composite with $f$.

**H.4.** For an acyclic complex $A^\bullet$, total tensor satisfies $\operatorname{Tot}(P^\bullet[n]\otimes_R A^\bullet)\cong\operatorname{Tot}(P^\bullet\otimes_R A^\bullet)[n]$. By K-flatness and invariance of acyclicity under shifts, the right-hand side is acyclic. Hence $P^\bullet[n]$ is K-flat.

### Appendix I

[Return to Appendix I](I_horseshoe_and_derived_functor_formalism.md#exercises)

**I.1.** Let $u=g-g'$ be the difference of two lifting chain maps. In degree $0$, $u_0$ vanishes under $Q_0\to B$. Projectivity of $P_0$ lifts it along $Q_1\twoheadrightarrow\ker(Q_0\to B)$ to $h_0$ with $d_{Q,1}h_0=u_0$. In degree $1$,

$$
d_{Q,1}(u_1-h_0d_{P,1})
=u_0d_{P,1}-d_{Q,1}h_0d_{P,1}=0 .
$$

Lift along $Q_2\twoheadrightarrow\ker d_{Q,1}$ to $h_1$, obtaining $u_1=d_{Q,2}h_1+h_0d_{P,1}$.

**I.2.** Apply the snake lemma to the two short exact rows and three vertical augmentations of Theorem I.4. This gives $0\to K'\to K\to K''\to\operatorname{coker}\varepsilon'_0\to\operatorname{coker}\varepsilon_0\to\operatorname{coker}\varepsilon''_0\to0$. The outside augmentations $\varepsilon'_0$ and $\varepsilon''_0$ are epic, so their cokernels vanish. The left half gives the short exact sequence of kernels and the right half gives the vanishing of the middle augmentation's cokernel.

**I.3.** Since $P_0,P_1$ are projective, the two long exact sequences give

$$
\operatorname{Ext}^2(A,B)\cong
\operatorname{Ext}^1(K_1,B)\cong
\operatorname{coker}\bigl(\operatorname{Hom}(P_1,B)\to
\operatorname{Hom}(K_2,B)\bigr).
$$

The last arrow is precomposition along $K_2\hookrightarrow P_1$. If $P_1\to P_0$ is monic, then $K_2=0$, and this cokernel is zero.

**I.4.** In degree $n$, the short exact sequence is inclusion of $P'_n$ as the first summand and projection onto $P''_n$. The inclusion of the second summand sections the projection. Tensoring preserves those identities, so this degree still gives a split short exact sequence. Tensoring an arbitrary short exact sequence can fail. For instance, tensor $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$ with $\mathbb Z/2$. The map multiplying by $2$ becomes zero. Regard the sequence as one of complexes concentrated in degree zero.

## Compact parameters and local lifting

**0.1.** Continuity at each integer is automatic. The map $h:S\to D$ to a discrete set is continuous at $\infty$ exactly when $h^{-1}(\{h(\infty)\})$ contains a neighborhood of $\infty$. This means the sequence $(h(n))_{n\ge1}$ is eventually constant at $h(\infty)$.

**0.3.** Suppose there are lifts on a finite cover $K_i\to K$. Each $K_i$ has compact and hence finite image in the discrete real numbers. Joint surjectivity makes $b(K)$ the finite union of these finite images. Conversely, a finite subspace $b(K)\subset\mathbb R$ is discrete. Composing the continuous map $K\to b(K)$ with $b(K)\hookrightarrow\mathbb R_{\rm disc}$ gives a global lift.

**4.4.** Take the images of $[0,2/3]$ and $[1/3,1]$ in $\mathbb R/\mathbb Z$. These closed arcs cover the circle, and each interval maps homeomorphically onto its image, giving a continuous inverse there. For any section $b:K\to\mathbb R/\mathbb Z$, the preimages of the arcs give a finite jointly surjective cover by compact Hausdorff spaces. Composing with the inverse on each arc gives the local lifts. If the identity section admitted a global lift $h:\mathbb R/\mathbb Z\to\mathbb R$, the function $h([t])-t$ would be continuous and integer-valued on $[0,1]$, hence constant. Yet $[0]=[1]$, so the endpoint values differ by $1$, a contradiction.

## Matching on the test site

**5.3.** The condition is equivalent to $h\circ\operatorname{pr}_1=h\circ\operatorname{pr}_2$ on $P\times_{[0,1]}P$. Under this condition, taking the common value on a fiber gives a unique map of sets $\bar h:[0,1]\to T$. The binary-expansion surjection $q$ is from a compact space to a Hausdorff space and hence is a quotient map. Continuity of $\bar h\circ q=h$ gives continuity of $\bar h$. The converse follows by composing the maps.

**6.4.** Each branch has itself as its self-fiber product. The mixed fiber product is $\{\infty\}$. Thus $F(S)\cong F(S_{\rm e})\times_{F(\{\infty\})}F(S_{\rm o})$. The compatibility condition is that the two sections restrict to the same element on $\{\infty\}$.

## Analytic localization and affine pushforward

**15.2.** Since $p\in\mathbb Z$, all points satisfy $|p|\le1$, so $U(p/1)$ is the whole space. The denominator is $1$, so the coordinate ring is still $\mathbb Q$ and the bounded ring is $\mathbb Z[p]=\mathbb Z$. The open $U(1/p)$ imposes $|p|=1$ and enlarges the bounded ring to $\mathbb Z[1/p]$.

**15.3.** The fiber triangle is $j_!A\to A\to A_\infty\to j_!A[1]$. The map $A\to A_\infty$ is injective, and its cofiber is $A_\infty/A$ concentrated in degree zero. Hence $j_!A\simeq (A_\infty/A)[-1]$.

**15.4.** Using the comparison isomorphism, the adjunction becomes $\operatorname{Hom}(f_*N,M)\cong\operatorname{Hom}(N,f^!M)$.

## 1. The sheaf condition and separatedness

**Proposition.** A presheaf $F$ satisfying the sheaf condition is separated.

**Solution.** Let $\{U_i\to U\}$ be a cover and suppose $s,t\in F(U)$ satisfy

$$
s|_{U_i}=t|_{U_i}
$$

for every $i$. Then $(s|_{U_i})_i$ and $(t|_{U_i})_i$ are the same matching family. The sheaf condition gives a unique gluing of that family. Since both $s$ and $t$ glue it, they are equal.

## 2. Representable presheaves are sheaves

**Proposition.** On the compact Hausdorff site, the representable presheaf

$$
h_T(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,T)
$$

is a sheaf.

**Solution.** For a finite jointly surjective cover $\{S_i\to S\}$, let

$$
q:\coprod_iS_i\to S.
$$

Since $\coprod_iS_i$ is compact and $S$ Hausdorff, $q$ is a closed surjection and hence a quotient map. A compatible family $f_i:S_i\to T$ gives a continuous map

$$
f':\coprod_iS_i\to T.
$$

Compatibility says that $f'$ is constant along fibers of $q$. Thus there is a unique set map $f:S\to T$ with $fq=f'$. The quotient property makes $f$ continuous. Uniqueness follows from surjectivity of $q$.

## 3. Free objects on ED spaces are projective

**Proposition.** If $E$ is extremally disconnected, then $\mathbb Z[\underline E]$ is projective in $\mathbf{CondAb}$.

**Solution.** For a sheaf epimorphism $A\to B$ we must show that

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)
\to
\operatorname{Hom}(\mathbb Z[\underline E],B)
$$

is surjective. By the free-object universal property this amounts to surjectivity of

$$
A(E)\to B(E)
$$

Take $b\in B(E)$. By local lifting for sheaf epimorphisms, there is a cover $p:E'\to E$ such that $b|_{E'}$ lifts to $A(E')$. Gleason lifting gives a section $s:E\to E'$. Pulling the lift back along $s$ gives a lift in $A(E)$.

## 4. Independence of the resolution for Ext

**Proposition.** Ext groups are independent of the choice of projective resolution.

**Solution.** Let $P_\bullet\to M$ and $Q_\bullet\to M$ be projective resolutions. The comparison theorem gives chain maps

$$
P_\bullet\to Q_\bullet,\qquad Q_\bullet\to P_\bullet
$$

lifting $\operatorname{id}_M$. The composites are chain homotopic to the identity maps. Applying the Hom complexes with target $A$, the chain homotopy equivalence induces isomorphisms on cohomology. Hence

$$
H^n\operatorname{Hom}(P_\bullet,A)
\cong
H^n\operatorname{Hom}(Q_\bullet,A).
$$

## 5. The long exact Tor sequence

**Proposition.** The short exact sequence

$$
0\to N'\to N\to N''\to0
$$

induces a long exact Tor sequence.

**Solution.** Choose a K-flat or projective resolution $P_\bullet\to M$ with flat terms. Tensoring degreewise gives a short exact sequence

$$
0\to P_\bullet\otimes N'
\to P_\bullet\otimes N
\to P_\bullet\otimes N''
\to0,
$$

because each $P_i$ is flat. The short exact sequence of complexes gives the long exact sequence on homology, and the definition of Tor identifies its terms.
