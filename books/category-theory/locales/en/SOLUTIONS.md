# Solutions to the Category Theory Exercises

This manual gives reference solutions to all exercises in the current edition of `books/category-theory/`. The solutions check definitions, state universal properties, and specify the variables of naturality. For exercises that require substantial external theory, they state the standard results and identify the sources to consult.

## Preface

[Back to the chapter exercises](00_preface_and_scope.md#exercises)

<div data-mb-solution="ct-0-1-answer" data-mb-for="ct-0-1">

**Solution 0.1.** Every set can be the object set of a discrete category. If these discrete categories formed a set, their object sets would form a set containing every set, contradicting the axiom of separation. After fixing $\mathcal U\in\mathcal V$, one can use codes for categories in $\mathcal U$ to construct the $\mathcal V$-small category $\mathbf{Cat}_{\mathcal U}$. See Proposition A.5.

</div>

<div data-mb-solution="ct-0-2-answer" data-mb-for="ct-0-2">

**Solution 0.2.** take two sets $A,B$ as input, take set $P$ and projections $p_A:P\to A$, $p_B:P\to B$ as output. The candidate universal property is that for each test set $X$, there exists a bijection
$$
\mathbf{Set}_{\mathcal U}(X,P)\longrightarrow
\mathbf{Set}_{\mathcal U}(X,A)\times\mathbf{Set}_{\mathcal U}(X,B),
\qquad f\longmapsto(p_Af,p_Bf).
$$
Given $X'\to X$, both sides are pre-composed along this map, so naturality occurs on the contravariant variable $X$.

</div>

<div data-mb-solution="ct-0-3-answer" data-mb-for="ct-0-3">

**Solution 0.3.** A category isomorphism requires the composition of two functors to be strictly equal to the identity functor. An equivalence of categories requires these two compositions to be naturally isomorphic to the identity functor. Take the category $\mathcal D$, which has objects $a,b$; between any pair of ordered objects there is exactly one morphism, so the composition is determined by uniqueness. The unique functor $\mathcal D\to *$ is fully faithful and essentially surjective, hence an equivalence. An isomorphism of categories yields a bijection of object sets; there is no such bijection between two distinct objects and a single object.

</div>

<div data-mb-solution="ct-0-4-answer" data-mb-for="ct-0-4">

**Solution 0.4.** If $1$ and $1'$ are both terminal, then there are unique morphisms $1\to1'$ and $1'\to1$. Both composites are endomorphisms of the respective terminal objects, and by uniqueness they equal their identity morphisms. In the $\mathcal D$ of the previous problem, $a$ and $b$ are both terminal objects.

</div>

<div data-mb-solution="ct-0-5-answer" data-mb-for="ct-0-5">

**Solution 0.5.** Let $F:\mathcal C\to\mathcal D$ be fully faithful and essentially surjective. When constructing a quasi-inverse, for each $D\in\mathcal D$ select an object $G(D)$ and an isomorphism $\varepsilon_D:F(GD)\cong D$. If another choice yields $G'$ and $\varepsilon'$, full faithfulness gives a unique isomorphism $\theta_D:GD\to G'D$ satisfying $\varepsilon'_D F(\theta_D)=\varepsilon_D$. By the naturality of $\varepsilon,\varepsilon'$, the two composites in the naturality square agree after applying $F$, and thus faithfulness yields the naturality of $\theta$.

</div>

## Chapter 1

[Back to the chapter exercises](01_categories_functors_natural_transformations.md#exercises)

<div data-mb-solution="ct-1-1-answer" data-mb-for="ct-1-1">

**Solution 1.1.** If one adopts rings with identity and ring homomorphisms that preserve the identity, then the identity function preserves addition, multiplication, and the unit; the composition of two such homomorphisms still preserves these structures. The associativity of function composition and the existence of an identity function yield the category axioms.

</div>

<div data-mb-solution="ct-1-2-answer" data-mb-for="ct-1-2">

**Solution 1.2.** Composition of morphisms in a one-object category is monoid multiplication. Morphism $m$ is an isomorphism if and only if there exists $n$ such that $nm=e=mn$, namely $m$ is an invertible element in the monoid.

</div>

<div data-mb-solution="ct-1-3-answer" data-mb-for="ct-1-3">

**Solution 1.3.** In a thin category, $x\cong y$ implies $x\le y$ and $y\le x$; the antisymmetry of the partial order yields $x=y$. Conversely, when $x=y$ holds, the identity morphism gives an isomorphism.

</div>

<div data-mb-solution="ct-1-4-answer" data-mb-for="ct-1-4">

**Solution 1.4.** For $f:X\to Y$ Definition $\mathcal C(A,f)(u)=fu$. The identity property comes from $\operatorname{id}_X u=u$; the composition property comes from $(gf)u=g(fu)$.

</div>

<div data-mb-solution="ct-1-5-answer" data-mb-for="ct-1-5">

**Solution 1.5.** The identity natural transformation is $(\operatorname{id}_F)_X=\operatorname{id}_{F X}$. The associativity of vertical composition reduces pointwise to the associativity of morphism composition in $\mathcal D$.

</div>

<div data-mb-solution="ct-1-6-answer" data-mb-for="ct-1-6">

**Solution 1.6.** The inclusion functor $\mathbf{Ab}\hookrightarrow\mathbf{Grp}$ is fully faithful but not essentially surjective, because non-abelian groups are not isomorphic to abelian groups.

</div>

<div data-mb-solution="ct-1-7-answer" data-mb-for="ct-1-7">

**Solution 1.7.** For any $X,Y$, the Hom mapping
$$
\mathcal C(X,Y)\to\mathcal E(GFX,GFY)
$$
is a composition of two bijections, hence a bijection.

</div>

<div data-mb-solution="ct-1-8-answer" data-mb-for="ct-1-8">

**Solution 1.8.** Let $\mathcal C$ be a connected groupoid with two isomorphic objects $a,b$ and such that every Hom-set is a singleton; let $\mathcal D=*$. The unique functor $\mathcal C\to\mathcal D$ is fully faithful and essentially surjective, hence an equivalence; but since the number of objects differs, it cannot be a strict isomorphism.

</div>

<div data-mb-solution="ct-1-9-answer" data-mb-for="ct-1-9">

**Solution 1.9.** If $\mathcal S,\mathcal T$ are skeletons of $\mathcal C$, then the inclusion functors $\mathcal S\hookrightarrow\mathcal C$ and $\mathcal T\hookrightarrow\mathcal C$ are equivalences. For each $S\in\mathcal S$, there is an isomorphic object $T\in\mathcal T$. The skeleton condition makes the object $T$ unique. Choosing these isomorphisms and identifying via the Hom-sets of the full subcategory yields an equivalence $\mathcal S\simeq\mathcal T$.

</div>

<div data-mb-solution="ct-1-10-answer" data-mb-for="ct-1-10">

**Solution 1.10.** If $F$ is fully faithful and $F(f)$ has an inverse $u$, then by fullness choose $g$ such that $F(g)=u$. Then
$$
F(gf)=uF(f)=\operatorname{id},\qquad F(fg)=F(f)u=\operatorname{id}.
$$
By faithfulness we obtain $gf=\operatorname{id}$ and $fg=\operatorname{id}$, so $f$ is an isomorphism.

</div>

<div data-mb-solution="ct-1-11-answer" data-mb-for="ct-1-11">

**Solution 1.11.** The unique functor $BG\to *$ is essentially surjective for non-trivial groups $G$ but not faithful, because the Hom-mapping $G\to\{*\}$ is not injective.

</div>

<div data-mb-solution="ct-1-12-answer" data-mb-for="ct-1-12">

**Solution 1.12.** The unique functor $BG\to *$ is essentially surjective and full because $G\to\{*\}$ is a surjection. Faithfulness fails when $G$ is non-trivial, because that Hom-mapping is not injective. Thus it is not a category equivalence.

</div>

## Chapter 2

[Back to the chapter exercises](02_universal_properties_and_yoneda.md#exercises)

<div data-mb-solution="ct-2-1-answer" data-mb-for="ct-2-1">

**Solution 2.1.** In $\mathcal C^{\operatorname{op}}$, the initial object becomes the terminal object. By the uniqueness of the terminal object, the initial object is unique up to a unique isomorphism.

</div>

<div data-mb-solution="ct-2-2-answer" data-mb-for="ct-2-2">

**Solution 2.2.** In $\mathbf{Set}_{\mathcal U}$, $A\times B$ carries projections $p_A,p_B$; for any $X$ there is a natural bijection
$$
\mathbf{Set}(X,A\times B)\cong\mathbf{Set}(X,A)\times\mathbf{Set}(X,B).
$$
It represents the functor $X\mapsto\mathbf{Set}(X,A)\times\mathbf{Set}(X,B)$.

</div>

<div data-mb-solution="ct-2-3-answer" data-mb-for="ct-2-3">

**Solution 2.3.** Let the monoid of morphisms in the one-object category be $M$, and write $mn=m\circ n$. A presheaf $P$ takes its value on this object as a set $X$. Define $x\cdot m=P(m)(x)$; then $(x\cdot m)\cdot n=P(n)P(m)(x)=P(mn)(x)$, and $x\cdot1=x$, so we obtain a right $M$-action. Conversely, using the right action defines $P(m)$; these two equations are precisely the axioms of contravariant functors. The unique component of a natural transformation is exactly the function preserving the right action.

</div>

<div data-mb-solution="ct-2-4-answer" data-mb-for="ct-2-4">

**Solution 2.4.** For $a\in F(A)$ Definition $\alpha^a_X(f:A\to X)=F(f)(a)$. Naturality is by $F(gf)=F(g)F(f)$. Any natural transformation is uniquely determined by $\alpha_A(\operatorname{id}_A)$.

</div>

<div data-mb-solution="ct-2-5-answer" data-mb-for="ct-2-5">

**Solution 2.5.** If $y(f):yA\to yB$ is an isomorphism, then its inverse is some $y(g)$, because $y$ is fully faithful. Thus $y(gf)=\operatorname{id}_{yA}$ and $y(fg)=\operatorname{id}_{yB}$; faithfulness gives $gf=\operatorname{id}_A$ and $fg=\operatorname{id}_B$.

</div>

<div data-mb-solution="ct-2-6-answer" data-mb-for="ct-2-6">

**Solution 2.6.** Let given representations $\theta_A:\mathcal C(A,-)\cong F$ and $\theta_B:\mathcal C(B,-)\cong F$. Denote the universal element by $u_A=\theta_A(\operatorname{id}_A)$, $u_B=\theta_B(\operatorname{id}_B)$. By the universality of $u_A$, there is a unique $f:A\to B$ such that $F(f)u_A=u_B$. Similarly, there is a unique $g:B\to A$ such that $F(g)u_B=u_A$. Thus $gf$ and $\operatorname{id}_A$ both send $u_A$ to $u_A$; by uniqueness they are equal. Similarly $fg=\operatorname{id}_B$. This is the unique isomorphism compatible with the given representations.

</div>

<div data-mb-solution="ct-2-7-answer" data-mb-for="ct-2-7">

**Solution 2.7.** The identity functor is represented by the singleton set $1$, because
$$
\mathbf{Set}(1,X)\cong X
$$
It holds naturally. The universal element is the unique element of $1$ that lies in $\operatorname{id}_{\mathbf{Set}}(1)=1$.

</div>

<div data-mb-solution="ct-2-8-answer" data-mb-for="ct-2-8">

**Solution 2.8.** If the constant two-element-set-valued functor is represented by $A$, then
$$
\mathbf{Set}(A,\varnothing)\cong 2.
$$
The left-hand side is empty unless $A=\varnothing$. If $A=\varnothing$, it is a singleton. Neither case yields a two-element set. Hence it is not representable.

</div>

<div data-mb-solution="ct-2-9-answer" data-mb-for="ct-2-9">

**Solution 2.9.** A natural transformation $\alpha:P\Rightarrow Q$ restricts on each $X$ to two disjoint branches, yielding natural transformations $\alpha^A:yA\Rightarrow Q$ and $\alpha^B:yB\Rightarrow Q$. Conversely, a pair of such natural transformations defines uniquely on the two branches a single $\alpha_X:P(X)\to Q(X)$; naturality on the two branches gives naturality for $\alpha$. Thus
$$
\operatorname{Nat}(P,Q)
\cong\operatorname{Nat}(yA,Q)\times\operatorname{Nat}(yB,Q)
\cong Q(A)\times Q(B).
$$

</div>

<div data-mb-solution="ct-2-10-answer" data-mb-for="ct-2-10">

**Solution 2.10.** The dual functor type is
$$
(-)^*:(\mathbf{Vect}^{\mathrm{fd}}_k)^{\operatorname{op}}
\to\mathbf{Vect}^{\mathrm{fd}}_k,
$$
Both $\operatorname{id}$ and $(-)^{**}$ are functors $\mathbf{Vect}^{\mathrm{fd}}_k\to\mathbf{Vect}^{\mathrm{fd}}_k$. Thus the source category of $\operatorname{id}\Rightarrow(-)^*$ does not match, so it cannot be written as a natural transformation. The evaluation map $\iota_V(v)(\lambda)=\lambda(v)$ satisfies $f^{**}\iota_V=\iota_Wf$, hence yields $\operatorname{id}\Rightarrow(-)^{**}$; in the finite-dimensional case it is invertible componentwise.

</div>

## Chapter 3

[Back to the chapter exercises](03_limits_and_colimits.md#exercises)

<div data-mb-solution="ct-3-1-answer" data-mb-for="ct-3-1">

**Solution 3.1.** The diagram is $A\xrightarrow{f}C\xleftarrow{g}B$. The pullback $P$ comes with $p_A:P\to A,p_B:P\to B$ satisfying $fp_A=gp_B$. Any compatible pair from $X$ factors uniquely through $P$.

</div>

<div data-mb-solution="ct-3-2-answer" data-mb-for="ct-3-2">

**Solution 3.2.** The set $P=\{(a,b)\mid f(a)=g(b)\}$ carries projections. A compatible pair of maps $x\mapsto a_x,b_x$ uniquely determines $x\mapsto(a_x,b_x)$.

</div>

<div data-mb-solution="ct-3-3-answer" data-mb-for="ct-3-3">

**Solution 3.3.** The coequalizer is $q:B\to Q$, satisfying $qf=qg$; for any $h:B\to X$ if $hf=hg$, there exists a unique $\bar h:Q\to X$ such that $\bar hq=h$.

</div>

<div data-mb-solution="ct-3-4-answer" data-mb-for="ct-3-4">

**Solution 3.4.** for the small diagram $D:\mathcal J\to\mathcal C$, let
$$
P=\prod_jD(j),\qquad Q=\prod_{\alpha:j\to k}D(k).
$$
The two arrows $P\rightrightarrows Q$ are given by $D(\alpha)p_j$ and $p_k$. Their equalizer is the limit.

</div>

<div data-mb-solution="ct-3-5-answer" data-mb-for="ct-3-5">

**Solution 3.5.** Limits are taken pointwise by Proposition 3.12 in Chapter 3; colimits are taken pointwise similarly, since the naturality of natural transformations to pointwise colimits is verified object-wise, and the target category $\mathbf{Set}$ admits pointwise colimits.

</div>

<div data-mb-solution="ct-3-6-answer" data-mb-for="ct-3-6">

**Solution 3.6.** If $Q=\operatorname{colim}D$, the structure mapping is $\iota_j:Dj\to Q$, then
$$
\mathcal C(Q,X)\to\lim_{j\in\mathcal J^{op}}\mathcal C(Dj,X)
$$
sends $h:Q\to X$ to the family $h\iota_j$, which is compatible by the cocone identities. Conversely, a compatible family $h_j:Dj\to X$ is a cocone to $X$ and gives a unique $h:Q\to X$ by the colimit property. These assignments commute with postcomposition, giving naturality in $X$.

</div>

<div data-mb-solution="ct-3-7-answer" data-mb-for="ct-3-7">

**Solution 3.7.** If $L\dashv U$, the unit $\eta_j:j\to ULj$ gives the object $(Lj,\eta_j)$ of $j/U$. Any $(i,\alpha:j\to Ui)$ corresponds to a unique $\bar\alpha:Lj\to i$ satisfying $U\bar\alpha\,\eta_j=\alpha$, hence $(Lj,\eta_j)$ is the initial object.

</div>

<div data-mb-solution="ct-3-8-answer" data-mb-for="ct-3-8">

**Solution 3.8.** For partial order inclusion $A\hookrightarrow P$, $p/U$ is the partial order composed of all $a\in A$ and $p\le a$. The inclusion is therefore cofinal if and only if each set
$$
A_{\ge p}=\{a\in A\mid p\le a\}
$$
is nonempty and its undirected comparability graph is connected. If these $A_{\ge p}$ are also filtered, then connectedness holds automatically.

</div>

<div data-mb-solution="ct-3-9-answer" data-mb-for="ct-3-9">

**Solution 3.9.** Let $t$ be the terminal object. $D(t)$ carries a cocone $D(j)\xrightarrow{D(!)}D(t)$. For any cocone $\lambda_j:Dj\to X$, $\lambda_t:D(t)\to X$ uniquely determines all components because $\lambda_j=\lambda_tD(j\to t)$. Thus $D(t)$ is the colimit.

</div>

<div data-mb-solution="ct-3-10-answer" data-mb-for="ct-3-10">

**Solution 3.10.** Surjection: For any representative $(p,x)$, take $a\in A$ and $p\le a$, then $(p,x)$ is equivalent to $(a,D(p\le a)x)$. Injection: If elements of $a,b\in A$ are equal in $\operatorname{colim}_P D$, filteredness gives $p\ge a,b$ such that they are equal in $D(p)$; further take $c\in A$ and $p\le c$, then they are already equal in $\operatorname{colim}_A D$.

</div>

<div data-mb-solution="ct-3-11-answer" data-mb-for="ct-3-11">

**Solution 3.11.** Let $R=\{(f(a),g(a))\mid a\in A\}$. The intersection of equivalence relations containing $R$ is still an equivalence relation containing $R$, so there exists a minimal equivalence relation $\sim$. The quotient map $q:B\to B/{\sim}$ satisfies $qf=qg$. If $r:B\to Q$ satisfies $rf=rg$, then the kernel relation
$$
b\equiv b'\quad\Longleftrightarrow\quad r(b)=r(b')
$$
Is an equivalence relation containing $R$, hence $\sim$ is contained in $\equiv$, so $r$ uniquely factors through $q$.

</div>

<div data-mb-solution="ct-3-12-answer" data-mb-for="ct-3-12">

**Solution 3.12.** For a small diagram $D:\mathcal J\to\mathbf{Ring}$, identify its given underlying set limit with the set of compatible families $L$ via the canonical isomorphism. Define addition, negation, multiplication, $0$, and $1$ coordinatewise. The structure maps preserve these operations, so the operations restrict to compatible families and the ring axioms hold coordinatewise. The projections preserve the operations and jointly distinguish elements, so these are the unique operations making all projections ring homomorphisms. The underlying function of any ring cone factors uniquely through $L$. Its composite with every projection preserves the ring operations, so the factorization also preserves them and gives the lifted limit cone. The empty diagram has the one-element zero ring as its limit, under the convention that unital rings may satisfy $1=0$.

</div>

<div data-mb-solution="ct-3-13-answer" data-mb-for="ct-3-13">

**Solution 3.13.** The category of non-empty sets has a terminal object $1$, finite products are given by the usual Cartesian product, and the empty product is $1$. Consider the two functions $*$ mapping to $0$ and $1$ respectively, denoted as $\{*\}\rightrightarrows\{0,1\}$. For any non-empty set $E$ mapping to $\{*\}$, the composition with these two functions yields constant values $0,1$; thus, no cone exists for the equalization of these two morphisms.

</div>

## Chapter 4

[Back to the chapter exercises](04_adjoint_functors.md#exercises)

<div data-mb-solution="ct-4-1-answer" data-mb-for="ct-4-1">

**Solution 4.1.** Given a set map $S\to U(A)$, it extends uniquely by the universal property of free abelian groups to a group homomorphism $\mathbb Z[S]\to A$. The natural bijection is
$$
\mathbf{Ab}(\mathbb Z[S],A)\cong\mathbf{Set}(S,U A).
$$

</div>

<div data-mb-solution="ct-4-2-answer" data-mb-for="ct-4-2">

**Solution 4.2.** The right adjoint is $(-)^A$. The bijection
$$
\mathbf{Set}(A\times X,Y)\cong\mathbf{Set}(X,Y^A)
$$
Given by currying, $f(a,x)$ corresponds to $x\mapsto(a\mapsto f(a,x))$.

</div>

<div data-mb-solution="ct-4-3-answer" data-mb-for="ct-4-3">

**Solution 4.3.** If $G$ is a right adjoint and $1_{\mathcal D}$ is the terminal object, then
$$
\mathcal C(X,G1)\cong\mathcal D(FX,1)
$$
It is a singleton set, so $G1$ is terminal.

</div>

<div data-mb-solution="ct-4-4-answer" data-mb-for="ct-4-4">

**Solution 4.4.** For any $X,Y\in\mathcal C$, compose the Hom map $\mathcal C(X,Y)\to\mathcal D(FX,FY)$ induced by $F$ with the adjunction bijection. The transpose formula of Theorem 4.4 and the naturality of $\eta$ yield $f\mapsto GF(f)\eta_X=\eta_Yf$. Thus, $F$ is fully faithful if and only if $\mathcal C(X,\eta_Y)$ is a bijection for all $X,Y$. Fixing $Y$, by the Yoneda lemma, the latter is equivalent to $\eta_Y$ being an isomorphism. Conversely, one can directly map $h:FX\to FY$ to $\eta_Y^{-1}G(h)\eta_X$, which is the inverse of the Hom map.

</div>

<div data-mb-solution="ct-4-5-answer" data-mb-for="ct-4-5">

**Solution 4.5.** For a diagram $D$, its limit $L$ and any $X$:
$$
\mathcal C(X,G L)\cong\mathcal D(FX,L)
\cong\lim_j\mathcal D(FX,Dj)
\cong\lim_j\mathcal C(X,G Dj).
$$
By representability, $G L$ is the limit of $GD$.

</div>

<div data-mb-solution="ct-4-6-answer" data-mb-for="ct-4-6">

**Solution 4.6.** Fix $X,Y\in\mathcal D$. Compose the Hom map of $G$, given by $f\mapsto G(f)$, with the inverse adjunction bijection to obtain $\mathcal D(X,Y)\to\mathcal D(FGX,Y)$. By Theorem 4.4 and the naturality of the counit, it sends $f$ to $\varepsilon_YFG(f)=f\varepsilon_X$. Thus $G$ is fully faithful if and only if precomposition along each $\varepsilon_X$ yields a bijection for all $Y$, and covariant Yoneda reduction shows this is equivalent to each $\varepsilon_X$ being invertible.

</div>

<div data-mb-solution="ct-4-7-answer" data-mb-for="ct-4-7">

**Solution 4.7.** If the ambient colimit $C$ lies in $\mathcal A$, then for any $A\in\mathcal A$,
$$
\mathcal A(C,A)\cong\mathcal C(IC,IA)
\cong\lim_j\mathcal C(IDj,IA)
\cong\lim_j\mathcal A(Dj,A).
$$
So $C$ satisfies the representability of the colimit in $\mathcal A$.

</div>

<div data-mb-solution="ct-4-8-answer" data-mb-for="ct-4-8">

**Solution 4.8.** Let $k(x)=2$, $k(y)=3$. The inverse transpose $\varepsilon_M\circ F(k)$ applies $k$ letter by letter and takes the sum in $M$. The empty word is sent to $0$, and the word $[y,x,y]$ is sent to $3+2+3=8$. The distinct words $[2,3]$ and $[5]$ in $FUM$ both map to $5$ under the counit, so the counit component $\varepsilon_M$ fails to be an isomorphism. By Proposition 4.9, $U$ is not fully faithful.

</div>

<div data-mb-solution="ct-4-9-answer" data-mb-for="ct-4-9">

**Solution 4.9.** $G_{\operatorname{ab}}=G/[G,G]$. Any group homomorphism $G\to A$ to an abelian group $A$ kills the commutator subgroup $[G,G]$, so it uniquely factors as a group homomorphism $G_{\operatorname{ab}}\to A$. This gives
$$
\mathbf{Ab}(G_{\operatorname{ab}},A)\cong\mathbf{Grp}(G,IA),
$$
So $\mathbf{Ab}$ is a reflective subcategory of $\mathbf{Grp}$.

</div>

<div data-mb-solution="ct-4-10-answer" data-mb-for="ct-4-10">

**Solution 4.10.** A subcategory is coreflective if the inclusion $I:\mathcal A\hookrightarrow\mathcal C$ has a right adjoint $R$. If $C=\lim ID$ exists in the ambient category, then
$$
\mathcal A(A,RC)\cong\mathcal C(IA,C)
\cong\lim_j\mathcal C(IA,IDj)
\cong\lim_j\mathcal A(A,Dj),
$$
Thus $RC$ is a limit in $\mathcal A$.

</div>

<div data-mb-solution="ct-4-11-answer" data-mb-for="ct-4-11">

**Solution 4.11.** In a poset category, Hom sets have at most one element. The adjunction bijection
$$
Q(fp,q)\cong P(p,gq)
$$
Equivalent to left non-empty if and only if right non-empty, i.e., $f(p)\le q$ if and only if $p\le g(q)$.

</div>

<div data-mb-solution="ct-4-12-answer" data-mb-for="ct-4-12">

**Solution 4.12.** If $\mathcal C$ has a terminal object $1$, the unique functor $!:\mathcal C\to *$'s right adjoint sends $*$ to $1$ because
$$
*(!X,*)\cong\{*\}\cong\mathcal C(X,1).
$$
If $\mathcal C$ has an initial object $0$, similarly mapping $*$ to $0$ gives a left adjoint, because
$$
\mathcal C(0,X)\cong\{*\}\cong *(*,!X).
$$

</div>

<div data-mb-solution="ct-4-13-answer" data-mb-for="ct-4-13">

**Solution 4.13.** In a Cartesian closed category, the exponential object $Y^A$ satisfies a natural isomorphism by definition
$$
\mathcal C(A\times X,Y)\cong\mathcal C(X,Y^A).
$$
This is precisely the Hom bijection for the functor $A\times -$ being left adjoint to $(-)^A$.

</div>

<div data-mb-solution="ct-4-14-answer" data-mb-for="ct-4-14">

**Solution 4.14.** The forgetful functor $U:\mathbf{Grp}\to\mathbf{Set}$ is right adjoint but does not preserve coproducts; the coproduct of two trivial groups in $\mathbf{Grp}$ remains a trivial group with its underlying set being a singleton, whereas the coproduct of two singletons in $\mathbf{Set}$ has two elements. Thus $U$ does not preserve this coproduct.

</div>

## Chapter 5

[Back to the chapter exercises](05_representables_density_generators.md#exercises)

<div data-mb-solution="ct-5-1-answer" data-mb-for="ct-5-1">

**Solution 5.1.** The projection functor $\int_{\mathcal C}P\to\mathcal C$ maps $(C,x)$ to $C$, mapping morphisms $f:(C,x)\to(D,y)$ to $f:C\to D$.

</div>

<div data-mb-solution="ct-5-2-answer" data-mb-for="ct-5-2">

**Solution 5.2.** $yA(C)=\mathcal C(C,A)$, hence the element category object is $(C,u:C\to A)$, with morphisms being $C\to D$ making triangles commute; this is precisely the slice category $\mathcal C/A$.

</div>

<div data-mb-solution="ct-5-3-answer" data-mb-for="ct-5-3">

**Solution 5.3.** Non-identity arrows are exactly $(0,a)\to(1,u)$ and $(0,b)\to(1,v)$. Two branches respectively have $(1,u)$ and $(1,v)$ as terminal objects, so the colimit of the density diagram is $y(1)\amalg y(1)$. Two copies produce $u,v$ at object $1$ and produce $a,b$ at object $0$. Restricting copy-by-copy yields $u\mapsto a$ and $v\mapsto b$.

</div>

<div data-mb-solution="ct-5-4-answer" data-mb-for="ct-5-4">

**Solution 5.4.** If $f,g:X\rightrightarrows Y$ is different, take $x\in X$ such that $f(x)\ne g(x)$. The singleton set $1\to X$ selects $x$, thus $f\circ x\ne g\circ x$.

</div>

<div data-mb-solution="ct-5-5-answer" data-mb-for="ct-5-5">

**Solution 5.5.** Group homomorphisms $\mathbb Z\to G$ are equivalent to choosing an element of $G$. If $f,g:G\rightrightarrows H$ is different, take $x$ such that $f(x)\ne g(x)$, corresponding to $\mathbb Z\to G$ detecting that they are different.

</div>

<div data-mb-solution="ct-5-6-answer" data-mb-for="ct-5-6">

**Solution 5.6.** A family of single objects $\{G\}$ generates means any distinct $f,g:X\rightrightarrows Y$ can be distinguished by some $u:G\to X$, namely $\mathcal C(G,f)\ne\mathcal C(G,g)$. This is precisely the Hom functor $\mathcal C(G,-)$ mapping to an injection on the Hom set, which is faithful.

</div>

<div data-mb-solution="ct-5-7-answer" data-mb-for="ct-5-7">

**Solution 5.7.** $\mathbf{Ab}(\mathbb Z,A)\cong A$, so $\mathbb Z$ detects distinct group homomorphisms and thus is a generator. If $e:B\to C$ is surjective and $f:\mathbb Z\to C$ is given, choose a lift $b\in B$ of $f(1)=c$. The assignment $1\mapsto b$ determines a unique homomorphism $\tilde f:\mathbb Z\to B$ with $e\tilde f=f$. Thus $\mathbb Z$ is projective.

</div>

<div data-mb-solution="ct-5-8-answer" data-mb-for="ct-5-8">

**Solution 5.8.** When $\mathcal C=*$, presheaves are sets $S$, the element category is a discrete set $S$, each element corresponding to a representable presheaf which is a singleton. The density formula becomes
$$
S\cong\coprod_{s\in S}1.
$$

</div>

## Chapter 6

[Back to the chapter exercises](06_kan_extensions.md#exercises)

<div data-mb-solution="ct-6-1-answer" data-mb-for="ct-6-1">

**Solution 6.1.** If $u:(c,\alpha)\to(c',\alpha')$ and $v:(c',\alpha')\to(c'',\alpha'')$, then $\alpha''K(vu)=\alpha'K(u)=\alpha$. Identity morphisms satisfy $\alpha K(\operatorname{id})=\alpha$.

</div>

<div data-mb-solution="ct-6-2-answer" data-mb-for="ct-6-2">

**Solution 6.2.** $\operatorname{Lan}_iF(c)$ is the colimit of the values $F(a)$ indexed by $a\in\mathcal A$ equipped with arrows $a\to c$. This freely extends $F$ from the subcategory using all arrows into $c$.

</div>

<div data-mb-solution="ct-6-3-answer" data-mb-for="ct-6-3">

**Solution 6.3.** For the identity functor $K=\operatorname{id}$, the comma category $\operatorname{id}/c$ has a terminal object $(c,\operatorname{id})$; hence the left Kan extension is pointwise $F(c)$; the right Kan extension similarly.

</div>

<div data-mb-solution="ct-6-4-answer" data-mb-for="ct-6-4">

**Solution 6.4.** $\sigma$ is identity at $0$, sends all $u,v$ to $u$ at $1$. Both $Q(s)\sigma_1$ and $\sigma_0P(s)$ send $u,v$ to $a$, so $\sigma$ is natural. The two branches of $y/Q$ are $(0,a)\to(1,u)$ and $(0,b)\to(1,v)$. Evaluating branchwise at the terminal object yields $L(Q)=\{r_u,t_u,r_v,t_v\}$. On $L(P)=\{[r],t_u,t_v,p_b,q_b\}$, $L(\sigma)$ sends $[r]$ to $r_u$, sends all $t_u,t_v$ to $t_u$, and sends all $p_b,q_b$ to $r_v$. The last two elements are first sent to a copy of $(0,b)$, then identified with $r_v$ via $F(s)$ in that branch.

</div>

<div data-mb-solution="ct-6-5-answer" data-mb-for="ct-6-5">

**Solution 6.5.** $y/P\to y/P$ composes each $y(c)\to P$ with $\sigma$ afterwards. Thus it fixes $(0,a),(0,b)$, swaps $(1,u),(1,v)$, and also swaps the two non-identity arrows starting from $(0,a)$. The class $[c,z,h]$ in the pointwise colimit is sent to $[c,\sigma_c(z),h]$. Under the density isomorphism in Example 6.15, this fixes $a,b$ at $0$ and swaps $u,v$ at $1$.

</div>

<div data-mb-solution="ct-6-6-answer" data-mb-for="ct-6-6">

**Solution 6.6.** For identity $v=\operatorname{id}_d$, $R(v)$ and $\operatorname{id}_{R(d)}$ are equal to the same projection under all projections. For $d\xrightarrow{v}d'\xrightarrow{w}d''$, both $R(w)R(v)$ and $R(wv)$ are equal to $p_{(c,\beta wv)}$ under any projection $p_{(c,\beta:d''\to Kc)}$, hence they are equal.

</div>

<div data-mb-solution="ct-6-7-answer" data-mb-for="ct-6-7">

**Solution 6.7.** If $(c',\beta:Kc\to Kc')$ is an object of $Kc/K$, full faithfulness gives a unique $u:c\to c'$ such that $K(u)=\beta$. This is precisely the unique morphism from $(c,\operatorname{id})$ to $(c',\beta)$; hence $(c,\operatorname{id})$ is an initial object.

</div>

<div data-mb-solution="ct-6-8-answer" data-mb-for="ct-6-8">

**Solution 6.8.** If $H:\mathcal E\to\mathcal E'$ preserves all limits of shape $d/K$, then
$$
H((\operatorname{Ran}_K F)(d))
\cong H\left(\lim_{d/K}F\right)
\cong \lim_{d/K}HF
\cong(\operatorname{Ran}_K HF)(d),
$$
and these isomorphisms are natural for $d$.

</div>

<div data-mb-solution="ct-6-9-answer" data-mb-for="ct-6-9">

**Solution 6.9.** When $K:\mathcal C\to *$, the comma categories $*/K$ and $K/*$ are both isomorphic to $\mathcal C$. Hence
$$
\operatorname{Lan}_KF(*)\cong\operatorname{colim}_{\mathcal C}F,\qquad
\operatorname{Ran}_KF(*)\cong\lim_{\mathcal C}F.
$$

</div>

<div data-mb-solution="ct-6-10-answer" data-mb-for="ct-6-10">

**Solution 6.10.** Given a cocone over the shrinking diagram $\mu_i:F\pi V(i)\to X$. For $b\in K/d$, choose $\beta:b\to V(i)$, let $\lambda_b=\mu_iF(\pi(\beta))$. If $u:i\to i'$ gives $V(u)\beta=\beta'$, the cocone equality $\mu_{i'}F(\pi V(u))=\mu_i$ shows that these two choices give the same $\lambda_b$. Cofinality ensures $b/V$ is nonempty and connected by finite zigzags, so this is independent of choice. If $v:b'\to b$, one can use $\beta v$ at $b'$ to obtain $\lambda_{b'}=\lambda_bF(\pi(v))$. Restricting to $V(i)$ using $\beta=\operatorname{id}_{V(i)}$ recovers $\mu_i$. If there was already a cocone over $K/d$, the compatibility along $\beta$ ensures that restriction followed by extension recovers the original cocone. The two operations commute with post-composition $X\to X'$, giving a natural bijection between the sets of cocones.

</div>

<div data-mb-solution="ct-6-11-answer" data-mb-for="ct-6-11">

**Solution 6.11.** If $K\dashv R$, the counit $\varepsilon_d:KRd\to d$ gives an object in $K/d$. Any adjoint transpose of $(c,\alpha:Kc\to d)$ is uniquely $\bar\alpha:c\to Rd$, satisfying $\varepsilon_dK\bar\alpha=\alpha$, which is precisely the unique morphism $(c,\alpha)\to(Rd,\varepsilon_d)$.

</div>

<div data-mb-solution="ct-6-12-answer" data-mb-for="ct-6-12">

**Solution 6.12.** For $i:\{0,1\}\hookrightarrow[1]$, there are two objects $(0,\operatorname{id}:0\to0)$ and $(1,0\to1)$ in $0/i$, and since $\{0,1\}$ is a discrete category, there are no non-identity morphisms between them. Therefore
$$
(\operatorname{Ran}_iF)(0)\cong A\times B.
$$
$1/i$ has only $(1,\operatorname{id})$, because there is no $1\to0$, so
$$
(\operatorname{Ran}_iF)(1)\cong B.
$$
The arrow $A\times B\to B$ given by the right Kan extension is the second projection.

</div>

<div data-mb-solution="ct-6-13-answer" data-mb-for="ct-6-13">

**Solution 6.13.** Take $K:\varnothing\to *$ and the empty diagram $F:\varnothing\to\mathcal E$. The right Kan extension at $*$ should be $\lim_\varnothing F$, namely the terminal object. If $\mathcal E$ has no terminal object, then this right Kan extension does not exist.

</div>

## Chapter 7

[Back to the chapter exercises](07_monads_and_algebras.md#exercises)

<div data-mb-solution="ct-7-1-answer" data-mb-for="ct-7-1">

**Solution 7.1.** The unit views the word $w$ as a "word of words" of length one; multiplication concatenates; left and right units state that nesting single layers of parentheses does not change the word, and associativity states that the order of removing parentheses does not affect the final word.

</div>

<div data-mb-solution="ct-7-2-answer" data-mb-for="ct-7-2">

**Solution 7.2.** Let $T(A)=U\mathbb Z[A]$, where $[x]\in T(A)$ denotes generators, and multiplication $\mu$ expands integer linear combinations. Given an algebra $a:T(A)\to A$, the unit law gives $a([x])=x$. Applying the multiplicative law to the outer combination in $T^2(A)$ yields
$$
a\left(\sum_i n_i[a(w_i)]\right)=a\left(\sum_i n_iw_i\right)\qquad(w_i\in T(A),\ n_i\in\mathbb Z).
$$
Define $0_A=a(0)$, $x+y=a([x]+[y])$, and $-x=a(-[x])$. Taking two inner linear combinations $w,w'$, the equation gives $a(w)+a(w')=a(w+w')$; taking coefficient $-1$ yields $-a(w)=a(-w)$. Since $a$ is surjective, the addition laws of $T(A)$ descend to $A$. Thus $a$ is linear evaluation extended from identity assignment $x\mapsto x$. Conversely, any linear evaluation on an abelian group satisfies the unit law on generators and the above expansion equality, so it gives an algebra. Algebra homomorphisms preserve zero, sum, and inverse; conversely, group homomorphisms preserve all integer-coefficient evaluations, hence the two constructions are mutually inverse on objects and morphisms.

</div>

<div data-mb-solution="ct-7-3-answer" data-mb-for="ct-7-3">

**Solution 7.3.** $\eta_X(x)=\{x\}$. Multiplication $\mu_X:\mathcal P\mathcal P(X)\to\mathcal P(X)$ is union: $\mathcal A\mapsto\bigcup_{A\in\mathcal A}A$.

</div>

<div data-mb-solution="ct-7-4-answer" data-mb-for="ct-7-4">

**Solution 7.4.** First compose $f,g$, at $x$ splice $[a,b],[],[a,b]$ into $[a,b,a,b]$. Then replace and splice using $h$ to obtain $[c,d,c,c,d,c]$. First compose $g,h$, at $u$ splice $[c]$ with $[d,c]$ into $[c,d,c]$, at $v$ obtain empty list. Finally along $f(x)$ splice $[c,d,c],[],[c,d,c]$ to obtain the same list.

</div>

<div data-mb-solution="ct-7-5-answer" data-mb-for="ct-7-5">

**Solution 7.5.** The comonad is $(G,\epsilon,\delta)$, where $\epsilon:G\to\operatorname{id}$, $\delta:G\to G^2$, satisfying counitality and coassociativity. The coalgebra is $a:A\to G A$, satisfying $\epsilon_Aa=\operatorname{id}$ and $\delta_Aa=G(a)a$.

</div>

<div data-mb-solution="ct-7-6-answer" data-mb-for="ct-7-6">

**Solution 7.6.** $J(\operatorname{id}_X)=\eta_X$, namely Kleisli identity. If $X\xrightarrow{f}Y\xrightarrow{g}Z$, then
$$
Jg\circ_K Jf
=\mu_ZT(\eta_Zg)\eta_Yf
=\mu_ZT\eta_Z\,Tg\,\eta_Yf
=\eta_Zgf
=J(gf),
$$
Here use naturality of $\eta$ and unit law.

</div>

<div data-mb-solution="ct-7-7-answer" data-mb-for="ct-7-7">

**Solution 7.7.** The counit at object $Y$ is Kleisli morphism $TY\to Y$, namely $\operatorname{id}_{TY}:TY\to TY$ in $\mathcal C$. At $Y=JX=X$, right adjoint $G_T$ sends it to
$$
T^2X\xrightarrow{T\operatorname{id}}T^2X\xrightarrow{\mu_X}TX,
$$
Namely monad multiplication $\mu_X$.

</div>

<div data-mb-solution="ct-7-8-answer" data-mb-for="ct-7-8">

**Solution 7.8.** Given $k:X\to A$, extension must satisfy $h\eta_X=k$. Candidate is $h=aTk$. It is algebra homomorphism and satisfies $h\eta_X=k$. If $h$ is arbitrary algebra homomorphism, then
$$
h=h\mu_XT\eta_X=aTh\,T\eta_X=aT(h\eta_X)=aTk,
$$
Hence unique.

</div>

<div data-mb-solution="ct-7-9-answer" data-mb-for="ct-7-9">

**Solution 7.9.** Free algebra of list monad $F^TX$ is set of finite words on $X$, algebraic structure is splicing. Eilenberg-Moore algebra is monoid. Kleisli morphism $X\to Y$ is function $X\to T(Y)$, namely assign to each $x$ a finite word in $Y$.

</div>

<div data-mb-solution="ct-7-10-answer" data-mb-for="ct-7-10">

**Solution 7.10.** Functor sends $f:X\to TY$ to $\mu_YTf:TX\to TY$. For $g:Y\to TZ$,
$$
\mu_ZT(\mu_ZTg f)
=\mu_ZT\mu_ZT^2gTf
=\mu_Z\mu_{TZ}T^2gTf
=\mu_ZTg\,\mu_YTf,
$$
Here use associativity and naturality of $\mu$. Right side is indeed composition of two algebra homomorphisms.

</div>

<div data-mb-solution="ct-7-11-answer" data-mb-for="ct-7-11">

**Solution 7.11.** Identity monad's Kleisli Hom is
$$
\mathcal C_{\operatorname{id}}(X,Y)=\mathcal C(X,Y),
$$
Composition and identity are original composition and identity. Eilenberg-Moore algebra is $(A,a:A\to A)$, unit law forces $a=\operatorname{id}_A$, algebra homomorphism condition automates to ordinary morphism condition.

</div>

<div data-mb-solution="ct-7-12-answer" data-mb-for="ct-7-12">

**Solution 7.12.** For reflection $L:\mathcal C\rightleftarrows\mathcal A:I$, induced monad is $T=IL$. Unit is reflection unit $\eta_X:X\to ILX$. Multiplication is
$$
T^2=ILIL\xrightarrow{I\varepsilon L}IL=T,
$$
Here $\varepsilon:LI\to\operatorname{id}_{\mathcal A}$ is counit.

</div>

<div data-mb-solution="ct-7-13-answer" data-mb-for="ct-7-13">

**Solution 7.13.** Abelianization reflection monad sends group $G$ to
$$
G_{\operatorname{ab}}=G/[G,G],
$$
Viewed again as group. Unit is quotient map $G\to G/[G,G]$. Since abelian group abelianizes again unchanged, multiplication $(G_{\operatorname{ab}})_{\operatorname{ab}}\to G_{\operatorname{ab}}$ is isomorphism.

</div>

<div data-mb-solution="ct-7-14-answer" data-mb-for="ct-7-14">

**Solution 7.14.** Any monad $T$ is induced by Kleisli adjunction $J\dashv G_T$, also induced by Eilenberg-Moore adjunction $F^T\dashv U^T$. Their intermediate category usually different: former's objects same as $\mathcal C$, morphisms are $X\to TY$; latter's objects all $T$-algebras. Thus "monad produced by adjunction" does not uniquely determine unique adjunction.

</div>

## Chapter 8

[Back to the chapter exercises](08_monoidal_categories.md#exercises)

<div data-mb-solution="ct-8-1-answer" data-mb-for="ct-8-1">

**Solution 8.1.** $(\mathbf{Set},\sqcup,\varnothing)$ is monoidal category, associativity and unit given by coproduct of sets isomorphism. It is not Cartesian monoidal structure because unit should be terminal object rather than initial object.

</div>

<div data-mb-solution="ct-8-2-answer" data-mb-for="ct-8-2">

**Solution 8.2.** Let unique object be $*$, morphism composition written as $ab$, identity written as $1$. By functoriality of tensor,
$$
(a\otimes1)(1\otimes b)=a\otimes b=(1\otimes b)(a\otimes1).
$$
Right unit constraint naturality gives $a\otimes1=\rho^{-1}a\rho$, left unit constraint gives $1\otimes b=\lambda^{-1}b\lambda$. Two conjugate maps are bijections, so any two morphisms can be respectively written in these two forms; from above equation they commute. Since composition commutes, both conjugates are identity, hence $a\otimes b=ab$. Conversely, given commutative monoid, use its multiplication to simultaneously define composition and tensor of single-object category. Commutativity law ensures tensor preserves composition, associativity and unit law allow all constraints take identity.

</div>

<div data-mb-solution="ct-8-3-answer" data-mb-for="ct-8-3">

**Solution 8.3.** If $A$ has multiplication $m$ and unit $u$, then multiplication of $FA$ is
$$
FA\otimes FA\xrightarrow{\phi}F(A\otimes A)\xrightarrow{F m}FA
$$
Unit is $\mathbb1\to F\mathbb1\xrightarrow{F u}FA$. Coherence diagram given by monoidal coherence of $F$ and algebraic axioms of $A$.

</div>

<div data-mb-solution="ct-8-4-answer" data-mb-for="ct-8-4">

**Solution 8.4.** Coalgebra object is $C$ plus morphisms $\Delta:C\to C\otimes C$ and $\epsilon:C\to\mathbb1$, satisfying coassociativity and counitality.

</div>

<div data-mb-solution="ct-8-5-answer" data-mb-for="ct-8-5">

**Solution 8.5.** First hexagon starts at $X\otimes(Y\otimes Z)$, ends at $(Y\otimes Z)\otimes X$. It requires
$$
\beta_{X,Y\otimes Z}
=\alpha_{Y,Z,X}^{-1}(\operatorname{id}_Y\otimes\beta_{X,Z})\alpha_{Y,X,Z}(\beta_{X,Y}\otimes\operatorname{id}_Z)\alpha_{X,Y,Z}^{-1}.
$$
Second starts at $(X\otimes Y)\otimes Z$, ends at $Z\otimes(X\otimes Y)$. It requires
$$
\beta_{X\otimes Y,Z}
=\alpha_{Z,X,Y}(\beta_{X,Z}\otimes\operatorname{id}_Y)\alpha_{X,Z,Y}^{-1}(\operatorname{id}_X\otimes\beta_{Y,Z})\alpha_{X,Y,Z}.
$$
Symmetry additionally requires $\beta_{Y,X}\beta_{X,Y}=\operatorname{id}_{X\otimes Y}$.

</div>

<div data-mb-solution="ct-8-6-answer" data-mb-for="ct-8-6">

**Solution 8.6.** Functor composition gives strict monoidal category. Coalgebra object is self-functor $G$ plus natural transformation
$$
\delta:G\Rightarrow G^2,\qquad \epsilon:G\Rightarrow\operatorname{id}_{\mathcal C}
$$
satisfying coassociativity and counitality. This is precisely definition of comonad.

</div>

<div data-mb-solution="ct-8-7-answer" data-mb-for="ct-8-7">

**Solution 8.7.** Given $(A,m: A\times A\to A,u:1\to A)$, let $e=u(*)$, binary operation is $a\cdot b=m(a,b)$. Algebraic object associativity and unit law expand element-wise to
$$
(a\cdot b)\cdot c=a\cdot(b\cdot c),\qquad e\cdot a=a=a\cdot e.
$$
The reverse construction directly yields the multiplication and unit maps; morphisms preserving the algebraic structure are precisely monoid homomorphisms.

</div>

<div data-mb-solution="ct-8-8-answer" data-mb-for="ct-8-8">

**Solution 8.8.** The unit map $\varnothing\to A$ is unique. The left unit law requires $m:A\sqcup A\to A$ to be the identity on the right copy, the right unit law requires it to be the identity on the left copy, therefore $m$ must be the folding map $\nabla=[\operatorname{id},\operatorname{id}]$. This multiplication composed with the coproduct exchange isomorphism remains $\nabla$, hence it is a commutative algebraic object.

</div>

<div data-mb-solution="ct-8-9-answer" data-mb-for="ct-8-9">

**Solution 8.9.** The associativity on the left is
$$
(FA\otimes FA)\otimes FA\to F(A\otimes A)\otimes FA\to F((A\otimes A)\otimes A)\to F(A\otimes A)\to FA.
$$
On the right is
$$
(FA\otimes FA)\otimes FA\to FA\otimes(FA\otimes FA)\to FA\otimes F(A\otimes A)\to F(A\otimes(A\otimes A))\to F(A\otimes A)\to FA.
$$
The coherence diagram of the lax monoidal functor identifies the first half, $A$'s associativity identifies the second half, therefore the two sides are equal.

</div>

<div data-mb-solution="ct-8-10-answer" data-mb-for="ct-8-10">

**Solution 8.10.** Let $K_2$ be the functor constant at a two-element set, $S(X)=X\times X$. If the composite monoidal structure has braiding, then there is a natural isomorphism $K_2S\cong SK_2$. But $K_2S$ is the functor constant at a two-element set, while $SK_2$ is constant at a four-element set. The two sets have different cardinalities, a contradiction.

</div>

## Chapter 9

[Back to the chapter exercises](09_closed_categories_and_day_convolution.md#exercises)

<div data-mb-solution="ct-9-1-answer" data-mb-for="ct-9-1">

**Solution 9.1.** Evaluate the map $\operatorname{ev}:Z^X\times X\to Z$ as $(f,x)\mapsto f(x)$. Given $g:Y\times X\to Z$, its curry yields $\bar g(y)(x)=g(y,x)$, direct substitution gives $\operatorname{ev}(\bar g(y),x)=g(y,x)$.

</div>

<div data-mb-solution="ct-9-2-answer" data-mb-for="ct-9-2">

**Solution 9.2.** A closed monoidal category gives adjunctions
$$
-\otimes X\dashv [X,-].
$$
Any left adjoint preserves all existing colimits. The initial object is the colimit of the empty diagram, so
$$
0\otimes X\simeq (-\otimes X)(0)
\simeq \operatorname{colim}_{\varnothing}(-\otimes X)
$$
remains the initial object. Equivalently, for any $Y$,
$$
\mathcal C(0\otimes X,Y)\cong\mathcal C(0,[X,Y])
$$
is a singleton set, therefore $0\otimes X$ satisfies the universal property of the initial object.

</div>

<div data-mb-solution="ct-9-3-answer" data-mb-for="ct-9-3">

**Solution 9.3.** If $X$ is finite-dimensional, the linear mapping space $\operatorname{Hom}_k(X,Z)$ is naturally isomorphic to $X^*\otimes Z$; the isomorphism depends on finite-dimensionality.

</div>

<div data-mb-solution="ct-9-4-answer" data-mb-for="ct-9-4">

**Solution 9.4.** By Day's formula:
$$
(ya\star yb)(c)=\int^{u,v}\mathcal C(u,a)\times\mathcal C(v,b)\times\mathcal C(c,u\otimes v)
\cong\mathcal C(c,a\otimes b)
$$
Two applications of co-Yoneda give an isomorphism.

</div>

<div data-mb-solution="ct-9-5-answer" data-mb-for="ct-9-5">

**Solution 9.5.** $\Pi_0=\varnothing$ and $\Pi_1=*$, therefore the degree-wise formula for the coend retains only the first factor coming from odd degrees. Thus $(\Pi\star P)_0\cong P_1$, $(\Pi\star P)_1\cong P_0$. Taking $P=\Pi$ gives $\Pi\star\Pi\cong y0$. The unit of convolution is $y0$, its even degree has one element, while the even degree of $\Pi$ is empty.

</div>

<div data-mb-solution="ct-9-6-answer" data-mb-for="ct-9-6">

**Solution 9.6.** For morphisms $h:Z\to Z'$, compare
$$
[\mathbb1,Z]\to[\mathbb1,Z']\qquad\text{and}\qquad Z\to Z'
$$
The Hom map represented on any $Y$. Both correspond to composition
$$
\mathcal C(Y\otimes\mathbb1,Z)\xrightarrow{h\circ-}\mathcal C(Y\otimes\mathbb1,Z'),
$$
Hence the isomorphism in Proposition 9.11 is natural in $Z$.

</div>

<div data-mb-solution="ct-9-7-answer" data-mb-for="ct-9-7">

**Solution 9.7.** In a Cartesian closed category, $[X,Z]=Z^X$ and $\otimes=\times$. Proposition 9.12 gives
$$
Z^{X\times Y}\cong (Z^Y)^X.
$$
This is precisely the exponential law; its Hom-set proof is
$$
\mathcal C(T,Z^{X\times Y})\cong\mathcal C(T\times X\times Y,Z)
\cong\mathcal C(T,(Z^Y)^X).
$$

</div>

<div data-mb-solution="ct-9-8-answer" data-mb-for="ct-9-8">

**Solution 9.8.** If $-\sqcup X$ has a right adjoint, then it is left adjoint, therefore it preserves initial objects. But the initial object $\varnothing$ is sent to $X$. When $X\ne\varnothing$, $X$ is not an initial object, contradiction.

</div>

<div data-mb-solution="ct-9-9-answer" data-mb-for="ct-9-9">

**Solution 9.9.** At object $c$,
$$
(P\star y\mathbb1)(c)=\int^{a,b}P(a)\times\mathcal C(b,\mathbb1)\times\mathcal C(c,a\otimes b).
$$
First apply co-Yoneda to $b$, get
$$
\int^a P(a)\times\mathcal C(c,a\otimes\mathbb1).
$$
Reduce via the right unit constraint to $\int^aP(a)\times\mathcal C(c,a)$, then apply co-Yoneda to get $P(c)$.

</div>

<div data-mb-solution="ct-9-10-answer" data-mb-for="ct-9-10">

**Solution 9.10.** In a posetal category, finite products are meets $\wedge$. Cartesian closed requires that for each $x$, the functor $(-)\wedge x$ has a right adjoint $(-)^x$, namely
$$
y\wedge x\le z\Longleftrightarrow y\le z^x.
$$
This is precisely the definition of right adjoint in the sense of partial order. Conversely, if these right adjoints exist, then the exponential object is given by $z^x$, hence the category is Cartesian closed.

</div>

## Chapter 10

[Back to the chapter exercises](10_enriched_categories.md#exercises)

<div data-mb-solution="ct-10-1-answer" data-mb-for="ct-10-1">

**Solution 10.1.** The composition in an $\mathbf{Ab}$-enriched category is a homomorphism of abelian groups
$$
\mathcal A(B,C)\otimes\mathcal A(A,B)\to\mathcal A(A,C),
$$
Equivalent to bilinear maps $\mathcal A(B,C)\times\mathcal A(A,B)\to\mathcal A(A,C)$.

</div>

<div data-mb-solution="ct-10-2-answer" data-mb-for="ct-10-2">

**Solution 10.2.** Let $\mathbf{2}$ be a monoidal poset $0<1$ and tensor $\wedge$, unit $1$. Given the preorder set $(P,\le)$, construct an $\mathbf{2}$-enriched category: objects are $P$, and place
$$
\mathcal P(x,y)=
\begin{cases}
1,&x\le y,\\
0,&x\nleq y.
\end{cases}
$$
The unit axiom requires $1\le\mathcal P(x,x)$, equivalent to $x\le x$. The composition axiom requires
$$
\mathcal P(y,z)\wedge\mathcal P(x,y)\le\mathcal P(x,z),
$$
This is precisely deducing $x\le z$ from $x\le y$ and $y\le z$. Conversely, any $\mathbf{2}$-enriched category defines a relation $x\le y$ if and only if $\mathcal P(x,y)=1$, and the unit and composition axioms give reflexivity and transitivity; if further taking the quotient by the bidirectional reachability relation, then one obtains a poset.

</div>

<div data-mb-solution="ct-10-3-answer" data-mb-for="ct-10-3">

**Solution 10.3.** The data of an $\mathbf{Cat}$-enriched category are: objects; for each pair of objects $A,B$, give the Hom category $\mathcal K(A,B)$; composition functor
$$
\mathcal K(B,C)\times\mathcal K(A,B)\to\mathcal K(A,C);
$$
and the unit functor $1\to\mathcal K(A,A)$. The objects of each Hom-category are the $1$-morphisms of the strict 2-category, and its morphisms are the $2$-morphisms. Associativity and the unit laws of enrichment hold as strict equalities, giving a strict 2-category. Conversely, the Hom-categories and horizontal composition in a strict 2-category give a category enriched in $\mathbf{Cat}$.

</div>

<div data-mb-solution="ct-10-4-answer" data-mb-for="ct-10-4">

**Solution 10.4.** For the constant singleton weight, a natural transformation chooses one $A\to D(j)$ from each singleton, and naturality is precisely the cone compatibility condition. The right-hand side of Definition 10.11 is therefore the set of cones with vertex $A$. For $\mathcal J=*$ and a two-element set as weight, the right-hand side is $\mathbf{Set}(\{0,1\},\mathcal A(A,B))\cong\mathcal A(A,B)^2$. This bijection is natural in $A$. The universal property of a binary product represents it by $B\times B$, so $\{W,D\}\cong B\times B$.

</div>

<div data-mb-solution="ct-10-5-answer" data-mb-for="ct-10-5">

**Solution 10.5.** The new action still adds $1$ to the degree. Applying $t$ twice returns both the degree and the label to their original values, so $t^2=e$ holds. This gives the associativity and unit laws. An enriched natural component of degree $d$ must satisfy $f(mn)=f(m)\cdot n$, in particular $f(t)=f(e)\cdot t$. Conversely, take $f(e)\in R_d$ and use $f(m)=f(e)\cdot m$ to define it. The allowed pairs of images are
$$
\begin{array}{c|c}
0&(r_0,s_1),\ (s_0,r_1)\\
1&(r_1,s_0),\ (s_1,r_0).
\end{array}
$$

</div>

<div data-mb-solution="ct-10-6-answer" data-mb-for="ct-10-6">

**Solution 10.6.** If $\mathcal A$ is preadditive and $F:\mathcal A^{\operatorname{op}}\to\mathbf{Ab}$ is an additive functor, then
$$
\operatorname{Nat}_{\mathbf{Ab}}(\mathcal A(-,A),F)\cong F(A)
$$
is an isomorphism of abelian groups. A natural transformation is determined by the image of $\operatorname{id}_A$, and any $x\in F(A)$ defines $\alpha_B(f:B\to A)=F(f)(x)$.

</div>

<div data-mb-solution="ct-10-7-answer" data-mb-for="ct-10-7">

**Solution 10.7.** The proof needs to pass back and forth between a morphism $X\to[\mathcal A(B,A),F(B)]$ and a morphism of the evaluation form $X\otimes\mathcal A(B,A)\to F(B)$. This uses the adjunction between internal Hom and tensor product, which is the closed structure.

</div>

<div data-mb-solution="ct-10-8-answer" data-mb-for="ct-10-8">

**Solution 10.8.** If the enriched category has only one object $*$, its sole Hom object $M=\mathcal A(*,*)$ has composition $M\otimes M\to M$ and unit $\mathbb1\to M$. The enriched-category axioms are exactly associativity and the unit laws. Conversely, any algebra object $M$ gives a one-object enriched category.

</div>

<div data-mb-solution="ct-10-9-answer" data-mb-for="ct-10-9">

**Solution 10.9.** For $A,B$, enriched Yoneda gives an isomorphism from the Hom object from $yA$ to $yB$ to $\mathcal A(A,B)$ by taking the component at $A$ and evaluating along $j_A:\mathbb1\to\mathcal A(A,A)$. The Yoneda Hom morphism of Definition 10.9 is given by enriched composition. Evaluating its component along $j_A$ gives $\mathcal A(A,B)\otimes\mathbb1\xrightarrow{\operatorname{id}\otimes j_A}\mathcal A(A,B)\otimes\mathcal A(A,A)\to \mathcal A(A,B)$, the right unit constraint. Thus the composite of the Yoneda Hom morphism with this enriched Yoneda isomorphism is the identity, and the Hom morphism is an isomorphism.

</div>

<div data-mb-solution="ct-10-10-answer" data-mb-for="ct-10-10">

**Solution 10.10.** In $([0,\infty],\ge,+,0)$ the composition morphism
$$
d(y,z)+d(x,y)\to d(x,z)
$$
exists exactly when $d(y,z)+d(x,y)\ge d(x,z)$, the triangle inequality. The unit morphism $0\to d(x,x)$ exists exactly when $0\ge d(x,x)$, that is, $d(x,x)=0$. The Hom morphism of an enriched functor exists exactly when $d_Y(Fx,Fx')\le d_X(x,x')$.

</div>

<div data-mb-solution="ct-10-11-answer" data-mb-for="ct-10-11">

**Solution 10.11.** The definition of a weighted limit gives
$$
\mathcal A(B,\{W,D\})
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J,\mathcal V)(W,\mathcal A(B,A)).
$$
When $\mathcal J$ is the one-object unit enriched category, the right-hand side is $[W,\mathcal A(B,A)]$. This is the universal property of the cotensor $A^W$, so $\{W,D\}\cong A^W$.

</div>

<div data-mb-solution="ct-10-12-answer" data-mb-for="ct-10-12">

**Solution 10.12.** The Hom object of the enriched functor category is generally
$$
\int_A \mathcal B(FA,GA)
$$
or the corresponding internal Hom end in the closed case. The equalizer formula for an end requires a product over all objects. If $\mathcal V$ lacks the required infinite products, the end may fail to be represented by an object, and the enriched functor category's Hom object may not exist.

</div>

## Chapter 11

[Back to the chapter exercises](11_ends_and_coends.md#exercises)

<div data-mb-solution="ct-11-1-answer" data-mb-for="ct-11-1">

**Solution 11.1.** In the coequalizer for the coend, the source coproduct has, for each morphism $f:C\to C'$, one copy of $H(C',C)$. The first arrow uses contravariance in the first variable,
$$
H(C',C)\xrightarrow{H(f,C)}H(C,C),
$$
and lands in the $C$ summand of the target coproduct. The second uses covariance in the second variable,
$$
H(C',C)\xrightarrow{H(C',f)}H(C',C'),
$$
and lands in the $C'$ summand. The coequalizer condition requires the maps $q_C:H(C,C)\to E$ to satisfy for each $f$
$$
q_C H(f,C)=q_{C'}H(C',f).
$$

</div>

<div data-mb-solution="ct-11-2-answer" data-mb-for="ct-11-2">

**Solution 11.2.** If $\mathcal C$ is discrete, every morphism is an identity. All the equalizer conditions for the end come from identities, for which the two arrows agree. Thus
$$
\int_C H(C,C)\cong\prod_C H(C,C).
$$
Dually, the coend is a coequalizer. The two arrows induced by the identities are equal, so the quotient identifies each element only with itself. Thus
$$
\int^C H(C,C)\cong\coprod_C H(C,C).
$$

</div>

<div data-mb-solution="ct-11-3-answer" data-mb-for="ct-11-3">

**Solution 11.3.** Let $\alpha:F\Rightarrow G$ and $\beta:G\Rightarrow H$. The description by an end gives families $\alpha_C:FC\to GC$ and $\beta_C:GC\to HC$ satisfying
$$
Gf\,\alpha_C=\alpha_D\,Ff,\qquad
Hf\,\beta_C=\beta_D\,Gf
$$
for every $f:C\to D$. Define the pointwise composite by $(\beta\alpha)_C=\beta_C\alpha_C$. The naturality check is
$$
Hf(\beta_C\alpha_C)=(Hf\beta_C)\alpha_C
=(\beta_DGf)\alpha_C
=\beta_D(Gf\alpha_C)
=\beta_D(\alpha_DFf)
=(\beta_D\alpha_D)Ff.
$$
so pointwise composition still satisfies the equalizer condition for the end.

</div>

<div data-mb-solution="ct-11-4-answer" data-mb-for="ct-11-4">

**Solution 11.4.** In co-Yoneda, $[C,x,f]$ maps to $P(f)(x)$. The inverse sends $a$ to $[A,a,\operatorname{id}]$. Both representatives in the relation $(C,P(u)y,f)\sim(D,y,uf)$ map to $P(f)P(u)y=P(uf)y$, so the map on classes is well defined.

</div>

<div data-mb-solution="ct-11-5-answer" data-mb-for="ct-11-5">

**Solution 11.5.** At any test object $A\in\mathcal C$, the pointwise colimit over the category of elements is represented by triples $(C,x,v:A\to C)$ where $x\in P(C)$. For $u:C\to D$ and $z\in P(D)$, the generating identification is
$$
(C,P(u)z,v)\sim(D,z,uv).
$$
Since $u$ is precisely a morphism from $(C,P(u)z)$ to $(D,z)$ in the category of elements, these are all the generating relations of the colimit. Proposition 11.8 gives the same representatives and relations for the coend in Theorem 11.7. This identifies both sides pointwise. On both sides, restriction along $A'\to A$ precomposes $v$. Finally, co-Yoneda gives the isomorphism $[C,x,v]\mapsto P(v)(x)$ from this presheaf to $P$.

</div>

<div data-mb-solution="ct-11-6-answer" data-mb-for="ct-11-6">

**Solution 11.6.** A dinatural family into a set $E$, given by $q_C:H(C,C)\to E$, is equivalent to a map from the coproduct $\coprod_C H(C,C)$ to $E$ satisfying, for each $f:C\to C'$ and $x\in H(C',C)$,
$$
q_C(H(f,C)x)=q_{C'}(H(C',f)x).
$$
This says exactly that the map is constant on the equivalence classes of Proposition 11.8. Thus it factors uniquely through the quotient set, giving the initiality that defines the coend.

</div>

<div data-mb-solution="ct-11-7-answer" data-mb-for="ct-11-7">

**Solution 11.7.** Because $\mathcal C$ is discrete, the end is
$$
\prod_{C\in\mathcal C}\{0,1\},
$$
and the coend is
$$
\coprod_{C\in\mathcal C}\{0,1\}.
$$
To see that neither exists in $\mathbf{FinSet}$, let $I=\operatorname{Ob}(\mathcal C)$. If a finite set $E$ realized the end, testing on $1$ would give
$$
\mathbf{FinSet}(1,E)\cong \prod_{i\in I}\mathbf{FinSet}(1,\{0,1\}),
$$
The left side is finite and the right has $2^{|I|}$ elements. If a finite set $Q$ realized the coend, testing on $2=\{0,1\}$ would give
$$
\mathbf{FinSet}(Q,2)\cong \prod_{i\in I}\mathbf{FinSet}(\{0,1\},2),
$$
The left side is finite and the right has $4^{|I|}$ elements. Both are contradictions.

</div>

<div data-mb-solution="ct-11-8-answer" data-mb-for="ct-11-8">

**Solution 11.8.** By Proposition 11.6,
$$
\int_C\mathbf{Set}(\mathcal C(C,A),P(C))
\cong
\operatorname{Nat}(\mathcal C(-,A),P).
$$
and the contravariant Yoneda lemma identifies the right-hand side with $P(A)$ by a natural isomorphism.

</div>

<div data-mb-solution="ct-11-9-answer" data-mb-for="ct-11-9">

**Solution 11.9.** The map $\Phi$ sends a representative $(C,f:C\to A,x\in F(C))$ to $F(f)(x)$. The inverse sends $a\in F(A)$ to the representative
$$
[A,\operatorname{id}_A,a].
$$
By the coend relation, every representative $[C,f,x]$ equals $[A,\operatorname{id}_A,F(f)(x)]$, so the two constructions are inverse.

</div>

<div data-mb-solution="ct-11-10-answer" data-mb-for="ct-11-10">

**Solution 11.10.** Every morphism of the one-object category is an element $m\in M$. A copy of $H(*,*)$ in the source of the coequalizer can be denoted by $S$. The first map acts in the first variable, giving $x\mapsto x\cdot m$, and the second acts in the second variable, giving $x\mapsto m\cdot x$. Thus the coend relation is $x\cdot m\sim m\cdot x$.

</div>

<div data-mb-solution="ct-11-11-answer" data-mb-for="ct-11-11">

**Solution 11.11.** For finite discrete indexing categories, there are no relations from nonidentity arrows. Thus
$$
\int^{c\in C}\int^{d\in D}H(c,d,c,d)
\cong
\coprod_{c\in C}\coprod_{d\in D}H(c,d,c,d).
$$
Reindexing the finite disjoint unions gives
$$
\coprod_{(c,d)\in C\times D}H(c,d,c,d)
\cong
\int^{(c,d)}H(c,d,c,d).
$$

</div>

## Chapter 12

[Back to the chapter exercises](12_presentable_and_accessible_categories.md#exercises)

<div data-mb-solution="ct-12-1-answer" data-mb-for="ct-12-1">

**Solution 12.1.** To show that a finite set $A$ is $\omega$-compact, show that
$$
\mathbf{Set}(A,\operatorname{colim}_jX_j)\to
\operatorname{colim}_j\mathbf{Set}(A,X_j)
$$
is a bijection. Given $f:A\to\operatorname{colim}X_j$, finiteness of $A$ means that all the values $f(a)$ can be represented by elements from finitely many stages $X_{j_a}$. Filteredness gives a common stage $k$ receiving maps from all of them. Then $f$ is represented by some $A\to X_k$, proving surjectivity. If two representatives $A\to X_i,X_j$ agree in the colimit, then for each $a\in A$ their values agree at a later stage. Filteredness puts the finitely many equalities at one common later stage, proving injectivity.

</div>

<div data-mb-solution="ct-12-2-answer" data-mb-for="ct-12-2">

**Solution 12.2.** For an infinite set $A$, the identity $A\to\operatorname{colim}_{B\subset A,\ B finite}B=A$ factors through none of the finite stages. Thus $A$ fails to be $\omega$-compact.

</div>

<div data-mb-solution="ct-12-3-answer" data-mb-for="ct-12-3">

**Solution 12.3.** For a presheaf $P:\mathcal C^{op}\to\mathbf{Set}$, the category of elements $\int P$ has objects $(C,x\in P(C))$. There is a canonical diagram
$$
\int P\to\widehat{\mathcal C},\qquad (C,x)\mapsto yC.
$$
whose map from the colimit to $P$ is induced by the Yoneda morphism for each element $x\in P(C)$, namely $yC\to P$. For any presheaf $Q$,
$$
\widehat{\mathcal C}(P,Q)\cong
\lim_{(C,x)\in\int P}\widehat{\mathcal C}(yC,Q)
\cong
\lim_{(C,x)\in\int P}Q(C),
$$
which is exactly the set of compatible assignments of images to all elements $x$ in $Q$. Thus this colimit satisfies the universal property representing $P$.

</div>

<div data-mb-solution="ct-12-4-answer" data-mb-for="ct-12-4">

**Solution 12.4.** Let $G=\operatorname{colim}_j G_j$ be a filtered colimit. Define multiplication on the underlying set colimit by moving two representatives to a common stage and multiplying there. The inverse and identity also come from representatives. If the representatives or the common stage change, the finitely many relevant equalities hold at a common later stage, proving that the operations are well defined and satisfy the group axioms. The function induced on the set colimit by a compatible family of group homomorphisms preserves the operations. Thus this is the colimit in groups. Now $\mathbf{Grp}(C_n,G)$ corresponds to choosing an element satisfying $g^n=1$ in $g\in G$. Choose for $g$ a representative $g_j$. The relation $g_j^n=1$ holds at some later stage, so every homomorphism comes from a stage. If two homomorphisms agree in $G$, their values on the generator agree at some common later stage, where their representatives therefore agree. Thus the comparison of Hom sets is bijective.

</div>

<div data-mb-solution="ct-12-5-answer" data-mb-for="ct-12-5">

**Solution 12.5.** A generating family $\mathcal G$ detects equality of morphisms. If $f,g:X\rightrightarrows Y$ agree on all $\mathcal C(G,-)$, then $f=g$. A strong generator also detects isomorphisms. Compact generation requires two further conditions. The objects in $\mathcal G$ are compact, meaning $\mathcal C(G,-)$ preserves the relevant filtered colimits, and every object is generated from these compact objects by filtered colimits. Generation is a detection property. Compact generation also determines how objects are constructed and how the Hom functors interact with filtered colimits.

</div>

<div data-mb-solution="ct-12-6-answer" data-mb-for="ct-12-6">

**Solution 12.6.** By Yoneda,
$$
\widehat{\mathcal C}(yC,P)\cong P(C).
$$
and filtered colimits are computed pointwise. Thus
$$
\widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
\cong(\operatorname{colim}_jP_j)(C)
\cong\operatorname{colim}_jP_j(C)
\cong\operatorname{colim}_j\widehat{\mathcal C}(yC,P_j).
$$

</div>

<div data-mb-solution="ct-12-7-answer" data-mb-for="ct-12-7">

**Solution 12.7.** The density theorem for presheaves gives
$$
P\cong\operatorname{colim}_{(C,x)\in\int P}yC.
$$
Thus every presheaf is a small colimit of representables. If two morphisms agree on all representables, the colimit expression forces them to agree everywhere.

</div>

<div data-mb-solution="ct-12-8-answer" data-mb-for="ct-12-8">

**Solution 12.8.** A strong generator detects equality of parallel morphisms and recognizes isomorphisms. A morphism $f$ is an isomorphism exactly when every $\mathcal C(G,f)$ is bijective. This reduces isomorphism questions in a large category to questions about functions tested on a small family of objects.

</div>

<div data-mb-solution="ct-12-9-answer" data-mb-for="ct-12-9">

**Solution 12.9.** A functor preserving all small colimits preserves small $\omega$-filtered colimits, so it satisfies Definition 12.11. By External Theorem 12.16, a functor between locally presentable categories has a right adjoint exactly when it preserves all small colimits. It has a left adjoint exactly when it preserves all small limits and is accessible.

</div>

<div data-mb-solution="ct-12-10-answer" data-mb-for="ct-12-10">

**Solution 12.10.** A finite family of finite subsets $T_1,\dots,T_n\subset S$ has the finite union $T_1\cup\cdots\cup T_n$ as an upper bound. The empty family has the empty set as an upper bound. A poset category has at most one arrow between two objects, so the condition on parallel arrows is automatic. Thus $\operatorname{Fin}(S)$ is filtered.

</div>

<div data-mb-solution="ct-12-11-answer" data-mb-for="ct-12-11">

**Solution 12.11.** Write $X\cong\operatorname{colim}_iA_i$. Since $F,G$ preserve the filtered colimit,
$$
FX\cong\operatorname{colim}_iFA_i,\qquad GX\cong\operatorname{colim}_iGA_i.
$$
Naturality gives a transformation of diagrams $(FA_i)\to(GA_i)$, and its colimit map is precisely $\eta_X$. If each $\eta_{A_i}$ is an isomorphism, the colimit of this diagram isomorphism is an isomorphism.

</div>

<div data-mb-solution="ct-12-12-answer" data-mb-for="ct-12-12">

**Solution 12.12.** A countably infinite set $A$ in $\mathbf{Set}$ fails to be $\omega$-compact because it is infinite. Since $|A|<\omega_1$, it is $\omega_1$-compact by Example 12.5.

</div>

## Chapter 13

[Back to the chapter exercises](13_exact_abelian_grothendieck_categories.md#exercises)

<div data-mb-solution="ct-13-1-answer" data-mb-for="ct-13-1">

**Solution 13.1.** The zero morphism $X\to Y$ is the composite $X\to0\to Y$. Terminality of $0$ makes $X\to0$ unique. Initiality of $0$ makes $0\to Y$ unique. Thus the composite is unique.

</div>

<div data-mb-solution="ct-13-2-answer" data-mb-for="ct-13-2">

**Solution 13.2.** In $\mathbf{Ab}$, the kernel is the subgroup
$$
\ker f=\{a\in A\mid f(a)=0\}
$$
with inclusion $\ker f\hookrightarrow A$. If $u:X\to A$ satisfies $fu=0$, the image of $u$ lies in this subgroup, and the morphism factors uniquely through $\ker f$. This is the kernel property. The cokernel is the quotient group
$$
\operatorname{coker}f=B/\operatorname{im}f
$$
with quotient map $B\to B/\operatorname{im}f$. For any $v:B\to Y$ satisfying $vf=0$, the map $v$ is zero on $\operatorname{im}f$ and thus factors uniquely through the quotient group.

</div>

<div data-mb-solution="ct-13-3-answer" data-mb-for="ct-13-3">

**Solution 13.3.** A biproduct has maps $i_A,i_B,p_A,p_B$ satisfying $p_Ai_A=1$, $p_Bi_B=1$, and $i_Ap_A+i_Bp_B=1$. These equations give the universal properties of the product and the coproduct.

</div>

<div data-mb-solution="ct-13-4-answer" data-mb-for="ct-13-4">

**Solution 13.4.** Take $R=k[\epsilon]/(\epsilon^2)$ and consider the category of finitely generated free left $R$-modules and linear maps. It has a zero module, finite direct sums, abelian Hom groups, and bilinear composition, so it is additive. Suppose multiplication by $\epsilon$, the endomorphism $R\to R$, had a kernel $i:P\to R$ in this category. Test the kernel property with the free module $R$ and use the image of $1$ to identify $\operatorname{Hom}_R(R,-)$. This makes $i$ a bijection from $P$ to $(\epsilon)$. Thus $P\cong(\epsilon)$. Yet $(\epsilon)\ne0$ is annihilated by $\epsilon$, whereas a nonzero free module has a basis element that stays nonzero after multiplication by $\epsilon$. This contradiction shows that the additive category fails to be abelian.

</div>

<div data-mb-solution="ct-13-5-answer" data-mb-for="ct-13-5">

**Solution 13.5.** Let the short exact sequences be indexed by a small set $I$. For each finite subset $J\subseteq I$, take the direct sum of those sequences. Finite direct sums are both finite products and finite coproducts, so their kernels and cokernels are computed componentwise and the finite sums are still short exact. The poset $\operatorname{Fin}(I)$ ordered by inclusion is filtered. Giving compatible maps out of the finite direct sums is equivalent to giving a map from each summand. Thus the filtered colimit of each term is the full coproduct over $I$. By AB5 this colimit preserves short exactness, giving AB4.

</div>

<div data-mb-solution="ct-13-6-answer" data-mb-for="ct-13-6">

**Solution 13.6.** In $\mathbf{Ab}$,
$$
\operatorname{coim}(f)=A/\ker(f),\qquad
\operatorname{im}(f)=f(A)\subseteq B.
$$
The first isomorphism theorem gives $A/\ker(f)\cong f(A)$, the canonical isomorphism from coimage to image.

</div>

<div data-mb-solution="ct-13-7-answer" data-mb-for="ct-13-7">

**Solution 13.7.** If $k:K\to A$ is a kernel of $f:A\to B$ and $ku=kv$, then $k(u-v)=0$. A kernel is an equalizer and hence monic. Equivalently, uniqueness in the equalizer property gives $u=v$ directly.

</div>

<div data-mb-solution="ct-13-8-answer" data-mb-for="ct-13-8">

**Solution 13.8.** Kernels and cokernels characterize short exact sequences. An exact functor preserves them and preserves the zero object given by the empty biproduct. Thus it sends $0\to A\to B\to C\to0$ to a sequence exact at the middle term with a monomorphism on the left and an epimorphism on the right, hence a short exact sequence.

</div>

<div data-mb-solution="ct-13-9-answer" data-mb-for="ct-13-9">

**Solution 13.9.** If $f,g:M\rightrightarrows N$ are different, choose $m\in M$ with $f(m)\ne g(m)$. The morphism $R\to M$ is determined by $1\mapsto m$. Precomposing $f$ and $g$ with this morphism gives different results. Thus $R$ detects equality of parallel morphisms.

</div>

<div data-mb-solution="ct-13-10-answer" data-mb-for="ct-13-10">

**Solution 13.10.** Let $R=\operatorname{End}_{\mathcal A}(G)$, with multiplication given by composition. The group $\mathcal A(G,X)$ is a right module via precomposition by $h\cdot r=h\circ r$ with coefficients in $R$. Gabriel–Popescu gives a fully faithful right adjoint $\mathcal A(G,-):\mathcal A\to\mathbf{Mod}\text{-}R$ with an exact left adjoint. This makes $\mathcal A$ an exact reflective localization of the category of right $R$-modules. Right $R$-modules can equivalently be written as left $R^{\operatorname{op}}$-modules.

</div>

<div data-mb-solution="ct-13-11-answer" data-mb-for="ct-13-11">

**Solution 13.11.** The subgroup $N$ equivalent to the identity permutation is the group of even permutations $A_3$. The quotient map is the sign homomorphism $S_3\to C_2$. There are three permutations of each parity, so the kernel pair has $3^2+3^2=18$ elements. A group homomorphism coequalizing the two kernel-pair projections is constant on each coset and therefore factors uniquely through $S_3/A_3$. This is exactly the coequalizer property.

</div>

<div data-mb-solution="ct-13-12-answer" data-mb-for="ct-13-12">

**Solution 13.12.** A group homomorphism $f:A\to B$ is injective exactly when $\ker f=0$. It is surjective exactly when $B/\operatorname{im}f=0$, which is precisely $\operatorname{coker}f=0$. This is the concrete form of Proposition 13.18 in $\mathbf{Ab}$.

</div>

<div data-mb-solution="ct-13-13-answer" data-mb-for="ct-13-13">

**Solution 13.13.** Exact functors preserve kernels and cokernels, so
$$
F(\operatorname{im}f)
=F(\ker(\operatorname{coker}f))
\cong
\ker(\operatorname{coker}(Ff))
=\operatorname{im}(Ff).
$$

</div>

<div data-mb-solution="ct-13-14-answer" data-mb-for="ct-13-14">

**Solution 13.14.** If the countable coproduct $P=\coprod_{n\in\mathbb N}\mathbb Z/2$ existed among finite abelian groups, the test object $\mathbb Z/2$ would also belong to the category, giving
$$
\operatorname{Hom}(P,\mathbb Z/2)
\cong \prod_{n\in\mathbb N}\operatorname{Hom}(\mathbb Z/2,\mathbb Z/2).
$$
The left side is finite and the right side is the product of infinitely many two-element sets, a contradiction.

</div>

## Chapter 14

[Back to the chapter exercises](14_sites_sheaves_and_topoi.md#exercises)

<div data-mb-solution="ct-14-1-answer" data-mb-for="ct-14-1">

**Solution 14.1.** The generated sieve consists of the open subsets for which there exists $i$ with $V\subseteq U_i$, denoted by $V\subseteq U$. Since the generating operation precomposes arrows, $V\hookrightarrow U$ must factor in its entirety through some $U_i\hookrightarrow U$.

</div>

<div data-mb-solution="ct-14-2-answer" data-mb-for="ct-14-2">

**Solution 14.2.** In $X$, the only open subset that can cover $x$ is $X$. Thus every covering sieve contains $\operatorname{id}_X$ and is maximal. On $\{y\}$, only the maximal sieve covers $y$. A matching family on a maximal sieve is determined by a section on the open set itself. For the empty open set, compute with the empty sieve, which has one matching family. Thus $P_A^+$ has, on $\varnothing,\{y\},X$, the respective values $*,A,A$, with identity restriction between nonempty open sets. Another application of plus uses the same sieves for the same open sets, so the unit $P_A^+\to P_A^{++}$ is bijective on each open set.

</div>

<div data-mb-solution="ct-14-3-answer" data-mb-for="ct-14-3">

**Solution 14.3.** Subcanonicity means that every $yU$ is a sheaf. Thus the Yoneda embedding $\mathcal C\to\widehat{\mathcal C}$ has image in $\operatorname{Sh}(\mathcal C,J)$.

</div>

<div data-mb-solution="ct-14-4-answer" data-mb-for="ct-14-4">

**Solution 14.4.** By Proposition 3.12, form the limit of the diagram of sheaves pointwise in presheaves. For each covering sieve $S$, the Hom functor $\operatorname{Nat}(S,-)$ and the evaluation functor $F\mapsto F(U)$ both preserve limits. Thus the limit of the gluing bijections for the sheaves is a bijection, and the resulting presheaf is a sheaf. Since the inclusion is fully faithful, the same cone has the universal property in sheaves. This is the argument of Proposition 14.15. Theorem 14.9 concerns the left adjoint $a$ that turns any presheaf into a sheaf, and shows that it also preserves finite limits.

</div>

<div data-mb-solution="ct-14-5-answer" data-mb-for="ct-14-5">

**Solution 14.5.** Finite limits and small coproducts are computed pointwise in presheaves. Coproduct inclusions in sets are injective and different summands have empty intersection. Pulling back along a function takes the inverse image of each summand, so coproducts in presheaves are disjoint and stable under pullback. An internal equivalence relation is an equivalence relation at each object, and restrictions preserve these relations, giving restriction maps on the quotient sets. Taking the quotient pointwise, its kernel pair is the original equivalence relation by the pointwise limit formula of Chapter 3. Pulling back a quotient set along any function gives the quotient by the corresponding pulled-back relation, so the quotient of presheaves is stable under pullback. By Proposition 5.8, epimorphisms are surjective at each object and each component is the coequalizer of its kernel pair. Coequalizers are also pointwise, so the original epimorphism is the coequalizer of its kernel pair. Finally, all $yC$ form a small generating family by Proposition 5.6.

</div>

<div data-mb-solution="ct-14-6-answer" data-mb-for="ct-14-6">

**Solution 14.6.** For a covering sieve $S$, separatedness of a presheaf $F$ requires
$$
F(U)\to\operatorname{Nat}(S,F)
$$
to be injective. Two global sections with the same restrictions to the cover must coincide, which gives uniqueness of gluing. The sheaf condition requires the same map to be bijective. In addition to injectivity, it requires that every matching family come from a global section, giving existence of gluing. Thus separatedness is the uniqueness part of the sheaf condition.

</div>

<div data-mb-solution="ct-14-7-answer" data-mb-for="ct-14-7">

**Solution 14.7.** An element of $F^+(U)$ can be represented by a pair $(S,\alpha)$ where $S$ is a sieve covering $U$ and $\alpha:S\to F$ is a natural transformation. Regard $S$ as cover data consisting of the local objects $V\to U$. Then $\alpha$ gives each $V\to U$ a section $\alpha_V\in F(V)$ compatible with morphisms of $S$. This is exactly a matching family. The representatives $(S,\alpha)$ and $(T,\beta)$ are equivalent if there is a common covering refinement $R\subseteq S\cap T$ with $\alpha|_R=\beta|_R$. Thus $F^+$ is the quotient of matching families by agreement on common refinements.

</div>

<div data-mb-solution="ct-14-8-answer" data-mb-for="ct-14-8">

**Solution 14.8.** For any covering sieve $S$, the sheaf condition requires the restriction map
$$
F(U)\to\operatorname{Nat}(S,F)
$$
to be bijective. Separatedness requires this same map to be injective. A bijection is injective, so every sheaf is separated. In terms of sections, two global sections with the same local restrictions are two gluings of the same matching family. Uniqueness of gluing forces them to agree.

</div>

<div data-mb-solution="ct-14-9-answer" data-mb-for="ct-14-9">

**Solution 14.9.** In a geometric morphism $f:\mathcal E\to\mathcal F$, the functor $f^*:\mathcal F\to\mathcal E$ is left adjoint to $f_*:\mathcal E\to\mathcal F$. Left exactness of $f^*$ makes inverse image preserve finite limits and hence geometric structure such as finite logical operations, intersections, and terminal objects.

</div>

<div data-mb-solution="ct-14-10-answer" data-mb-for="ct-14-10">

**Solution 14.10.** For the trivial topology, the maximal sieve is the only covering sieve on each object. Thus
$$
F^+(U)=\operatorname{Nat}(yU,F)\cong F(U)
$$
by the Yoneda lemma, so the plus construction leaves the presheaf unchanged.

</div>

<div data-mb-solution="ct-14-11-answer" data-mb-for="ct-14-11">

**Solution 14.11.** If $F,G$ are sheaves, form their product $(F\times G)(U)=F(U)\times G(U)$ in presheaves. For every covering sieve $S$,
$$
\operatorname{Nat}(S,F\times G)\cong\operatorname{Nat}(S,F)\times\operatorname{Nat}(S,G)
\cong F(U)\times G(U).
$$
Thus $F\times G$ is a sheaf and gives the binary product in the sheaf category.

</div>

<div data-mb-solution="ct-14-12-answer" data-mb-for="ct-14-12">

**Solution 14.12.** If $F$ is a sheaf, then $F$ already belongs to the reflective subcategory. By Proposition 14.16, for any sheaf $G$,
$$
\operatorname{Sh}(aF,G)\cong\widehat{\mathcal C}(F,iG)\cong\operatorname{Sh}(F,G).
$$
By the Yoneda lemma, $aF\cong F$ and the unit $F\to iaF$ is an isomorphism.

</div>

<div data-mb-solution="ct-14-13-answer" data-mb-for="ct-14-13">

**Solution 14.13.** If $f^*,g^*$ both preserve finite limits, their composite $f^*g^*$ does too. A finite limit is preserved first by $g^*$ and then by $f^*$. The inverse image of the composite is still a left adjoint, with right adjoint the composite of the corresponding direct images in reverse order.

</div>

## Chapter 15

[Back to the chapter exercises](15_two_categories_and_bicategories.md#exercises)

<div data-mb-solution="ct-15-1-answer" data-mb-for="ct-15-1">

**Solution 15.1.** For $\alpha:F\Rightarrow G$ and $\beta:H\Rightarrow K$, the component of the horizontal composite at $A$ is
$$
(\beta*\alpha)_A=\beta_{G A}\circ H(\alpha_A)=K(\alpha_A)\circ\beta_{F A}.
$$

</div>

<div data-mb-solution="ct-15-2-answer" data-mb-for="ct-15-2">

**Solution 15.2.** Let $\alpha:F\Rightarrow G$, $\alpha':G\Rightarrow H$, $\beta:K\Rightarrow L$, and $\beta':L\Rightarrow M$. The interchange law compares
$$
(\beta'\beta)*(\alpha'\alpha)
$$
with
$$
(\beta'*\alpha')(\beta*\alpha).
$$
Expanding at $A$, the left side follows the outside of the full rectangle, composing vertically and then horizontally. The right side splits the rectangle into two small squares and then composes vertically. Naturality makes the intermediate square commute, and associativity of ordinary composition lets us drop parentheses. Thus the two composite paths agree.

</div>

<div data-mb-solution="ct-15-3-answer" data-mb-for="ct-15-3">

**Solution 15.3.** Take bimodules as the horizontal morphisms between rings $R,S,T$. If $M$ is an $(R,S)$-bimodule and $N$ is an $(S,T)$-bimodule, compose by relative tensor product
$$
M\otimes_SN.
$$
For three bimodules $M,N,P$, the objects $(M\otimes_SN)\otimes_TP$ and $M\otimes_S(N\otimes_TP)$ are canonically isomorphic by the universal property of relative tensor products and can be different as literal objects. The specified associativity isomorphism and the left and right unit constraints for identity bimodules give a bicategory. A strict 2-category would require strict associativity and unit laws.

</div>

<div data-mb-solution="ct-15-4-answer" data-mb-for="ct-15-4">

**Solution 15.4.** A strict 2-functor $F$ satisfies
$$
F(gf)=F(g)F(f),\qquad F(1_x)=1_{Fx}
$$
as strict equalities and strictly preserves both horizontal and vertical composition of $2$-morphisms. A pseudofunctor supplies specified invertible $2$-cells
$$
F(g)F(f)\Rightarrow F(gf),\qquad 1_{Fx}\Rightarrow F(1_x),
$$
in place of strict equalities. The pentagon and triangle coherence conditions ensure that comparing triple composites or composites involving a unit is independent of the reparenthesization path.

</div>

<div data-mb-solution="ct-15-5-answer" data-mb-for="ct-15-5">

**Solution 15.5.** Bicategory coherence controls the choices of parentheses introduced by weak associativity and weak units. It says that canonical comparison diagrams built from associativity and unit constraints commute, and that every bicategory admits a stricter model up to an appropriate biequivalence. This generalizes Mac Lane's monoidal coherence theorem. A monoidal category is a one-object bicategory, so its associativity coherence is the one-object case of bicategory coherence.

</div>

<div data-mb-solution="ct-15-6-answer" data-mb-for="ct-15-6">

**Solution 15.6.** Suppose $\mathcal K$ has one object $*$. The Hom category $\mathcal K(*,*)$ has $1$-morphisms as objects and $2$-morphisms as arrows. Horizontal composition gives the functor
$$
\mathcal K(*,*)\times\mathcal K(*,*)\to\mathcal K(*,*),
$$
and the identity $1$-morphism gives the monoidal unit. The strict $2$-category axioms make the tensor associative and unital on the nose. Thus the result is a strict monoidal category.

</div>

<div data-mb-solution="ct-15-7-answer" data-mb-for="ct-15-7">

**Solution 15.7.** An ordinary equivalence of categories gives a functor $F:\mathcal C\to\mathcal D$, a quasi-inverse $G:\mathcal D\to\mathcal C$, and natural isomorphisms $GF\cong\operatorname{id}_{\mathcal C}$ and $FG\cong\operatorname{id}_{\mathcal D}$. In $\mathbf{Cat}$, the natural isomorphisms are invertible $2$-morphisms, so $F$ is an equivalence in the sense of $2$-categories.

</div>

<div data-mb-solution="ct-15-8-answer" data-mb-for="ct-15-8">

**Solution 15.8.** If $M$ is an $(S,R)$-bimodule, $N$ is an $(T,S)$-bimodule, and $P$ is an $(U,T)$-bimodule, the associativity isomorphism is
$$
(P\otimes_TN)\otimes_SM\cong P\otimes_T(N\otimes_SM),
$$
Its direction depends on the convention for writing composition of bimodules. It follows from the universal property of the tensor product and the balancing relations.

</div>

<div data-mb-solution="ct-15-9-answer" data-mb-for="ct-15-9">

**Solution 15.9.** Let $f:A\to B$, $g:B\to C$, and $h:C\to D$ with composition read from right to left. The composition constraint $m_{g,f}:Fg\,Ff\Rightarrow F(gf)$ of a pseudofunctor must satisfy

$$
F(a_{h,g,f})\,m_{hg,f}\,(m_{h,g}Ff)
=
m_{h,gf}\,(Fh\,m_{g,f})\,a_{Fh,Fg,Ff}.
$$

Both sides go from $(Fh\,Fg)Ff$ to $F(h(gf))$. The left side first combines $Fh,Fg$ in the target, then applies the image of the source associator. The right side first uses the target associator, then combines $Fg,Ff$. The pentagon for the bicategory itself compares the two paths that reparenthesize four composable $1$-morphisms.

</div>

## Chapter 16

[Back to the chapter exercises](16_model_categories_and_homotopy_categories.md#exercises)

<div data-mb-solution="ct-16-1-answer" data-mb-for="ct-16-1">

**Solution 16.1.** The model category axioms require $2$-out-of-$3$ for the weak equivalences. For composable morphisms
$$
X\xrightarrow{f}Y\xrightarrow{g}Z,
$$
if two of $f,g,gf$ are weak equivalences, then the third is also one. This makes composition compatible with formally inverting weak equivalences. For instance, if $f$ and $gf$ are already invertible, then $g=(gf)f^{-1}$ is invertible in the localization.

</div>

<div data-mb-solution="ct-16-2-answer" data-mb-for="ct-16-2">

**Solution 16.2.** A trivial fibration lies in the intersection
$$
\operatorname{Fib}\cap W
$$
and hence is both a fibration and a weak equivalence. A trivial cofibration lies in
$$
\operatorname{Cof}\cap W
$$
and hence is both a cofibration and a weak equivalence. “Trivial” here means the morphism is an equivalence in the homotopical sense. The lifting and factorization axioms use these two intersections.

</div>

<div data-mb-solution="ct-16-3-answer" data-mb-for="ct-16-3">

**Solution 16.3.** A quasi-isomorphism of chain complexes is a chain map inducing isomorphisms on all homology objects. The derived category treats quasi-isomorphisms as equivalences and therefore inverts them. After inversion, quasi-isomorphic complexes represent the same derived object. The different models arising from short exact sequences and resolutions, including projective and injective resolutions, thereby become equivalent.

</div>

<div data-mb-solution="ct-16-4-answer" data-mb-for="ct-16-4">

**Solution 16.4.** Mapping objects of a model category or an $\infty$-category are typically spaces or simplicial sets. The Hom sets in the homotopy category are the sets of connected components of those mapping spaces:
$$
\operatorname{Ho}(\mathcal M)(X,Y)\simeq \pi_0\operatorname{Map}(QX,RY).
$$
Thus the homotopy category records morphisms up to homotopy. Paths between paths, higher homotopy groups, and higher coherence for composition are part of the data of the mapping spaces. Two different homotopy theories can have equivalent homotopy categories and different mapping spaces.

</div>

<div data-mb-solution="ct-16-5-answer" data-mb-for="ct-16-5">

**Solution 16.5.** A Kan fibration is a map of simplicial sets $p:X\to Y$ with a lifting property. For every horn inclusion with $0\le i\le n$ of the form $\Lambda_i^n\hookrightarrow\Delta^n$, each commutative lifting square has a filler. A quasi-category is a simplicial set $C$ with fillers for inner horns, so the requirement applies to horns with $0<i<n$ of the form $\Lambda_i^n\to C$. Outer horns concern invertibility or solvability of equations. A quasi-category admits noninvertible $1$-morphisms because it only requires inner horn fillers. A Kan complex fills all horns and models an $\infty$-groupoid.

</div>

<div data-mb-solution="ct-16-6-answer" data-mb-for="ct-16-6">

**Solution 16.6.** If the weak equivalences are exactly the isomorphisms, every map to be inverted is already invertible. Thus the identity functor $\mathcal C\to\mathcal C$ has the universal property of the localization.

</div>

<div data-mb-solution="ct-16-7-answer" data-mb-for="ct-16-7">

**Solution 16.7.** In the discrete model structure, trivial fibrations and trivial cofibrations are isomorphisms. If $i$ in the square is an isomorphism, take as diagonal the top map composed with $i^{-1}$. If $p$ is an isomorphism, use $p^{-1}$ composed with the bottom map. The equations follow from the original commutative square and the inverse identities.

</div>

<div data-mb-solution="ct-16-8-answer" data-mb-for="ct-16-8">

**Solution 16.8.** If $X$ is cofibrant, then $\varnothing\to X$ is a cofibration. A left Quillen functor preserves the initial object and cofibrations, so $F\varnothing\to FX$ is a cofibration. Since $F\varnothing\cong\varnothing$, the object $FX$ is cofibrant.

</div>

<div data-mb-solution="ct-16-9-answer" data-mb-for="ct-16-9">

**Solution 16.9.** A relative category specifies which morphisms are weak equivalences. Choosing a cofibrant replacement as a factorization of the map from the initial object requires cofibrations, fibrations, and the lifting and factorization axioms of a model category. The factorization gives a cofibrant object with a trivial fibration to the object being replaced.

</div>

<div data-mb-solution="ct-16-10-answer" data-mb-for="ct-16-10">

**Solution 16.10.** Equivalence of homotopy categories compares the $1$-categories obtained by inverting weak equivalences. A Quillen equivalence additionally respects the model structures and induces an equivalence of the underlying homotopy theories, or $\infty$-categories, preserving information about mapping spaces and derived functors.

</div>

## Chapter 17

[Back to the chapter exercises](17_simplicial_sets_and_quasicategories.md#exercises)

<div data-mb-solution="ct-17-1-answer" data-mb-for="ct-17-1">

**Solution 17.1.** There are six order-preserving maps $[1]\to[2]$, namely $(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)$. The nondegenerate edges correspond to $(0,1),(0,2),(1,2)$. All the other edges are degenerate.

</div>

<div data-mb-solution="ct-17-2-answer" data-mb-for="ct-17-2">

**Solution 17.2.** The map $\delta^i$ is the strictly increasing function omitting $i$, so it preserves order. The map $\sigma^i$ identifies only $i,i+1$ and otherwise keeps the order, so it also preserves order.

</div>

<div data-mb-solution="ct-17-3-answer" data-mb-for="ct-17-3">

**Solution 17.3.** Yoneda gives
$$
\mathbf{sSet}(\Delta^n,X)=\operatorname{Nat}(\Delta(-,[n]),X)\cong X([n])=X_n
$$
naturally in $X$ and $[n]$.

</div>

<div data-mb-solution="ct-17-4-answer" data-mb-for="ct-17-4">

**Solution 17.4.** The horn $\Lambda_1^2$ has three vertices $0,1,2$. Its nondegenerate edges are $0\to1$ and $1\to2$. It omits the edge corresponding to face $0\to2$ that would be their composite, so it represents a pair of composable edges.

</div>

<div data-mb-solution="ct-17-5-answer" data-mb-for="ct-17-5">

**Solution 17.5.** An element $N(\mathcal C)_3$ is a functor $[3]\to\mathcal C$, given by objects $X_0,\dots,X_3$ and compatible morphisms $X_i\to X_j$. The long edges $X_0\to X_2$, $X_1\to X_3$, and $X_0\to X_3$ are determined by compositions of the adjacent edges.

</div>

<div data-mb-solution="ct-17-6-answer" data-mb-for="ct-17-6">

**Solution 17.6.** Inner horns encode existence of composites. Outer horns encode invertibility or solvability of equations. Kan complexes fill all horns and model $\infty$-groupoids. Quasi-categories fill inner horns and can have noninvertible arrows.

</div>

<div data-mb-solution="ct-17-7-answer" data-mb-for="ct-17-7">

**Solution 17.7.** If $N(\mathcal C)$ is a Kan complex, Proposition 17.18 makes every edge an isomorphism in the homotopy category. But $hN(\mathcal C)\cong\mathcal C$, so every morphism in $\mathcal C$ is invertible. A noninvertible morphism in $\mathcal C$ would contradict this.

</div>

<div data-mb-solution="ct-17-8-answer" data-mb-for="ct-17-8">

**Solution 17.8.** The Kan–Quillen model structure has Kan complexes as fibrant objects. Its weak equivalences are detected by weak homotopy equivalences of geometric realizations, and it presents the $\infty$-category of spaces. In the Joyal model structure the fibrant objects are quasi-categories and the weak equivalences are categorical equivalences. It presents the category of $\infty$-categories. For example, $N([1])=\Delta^1\to\Delta^0$ is a Kan–Quillen weak equivalence because both realizations are contractible. For the Joyal structure, the induced map of homotopy categories is $[1]\to *$. The morphism $1\to0$ is missing from the source, so the functor fails to be fully faithful and the map fails to be a categorical equivalence.

</div>

<div data-mb-solution="ct-17-9-answer" data-mb-for="ct-17-9">

**Solution 17.9.** An $\infty$-groupoid has invertible arrows and invertible higher homotopies. Proposition 17.18 shows that for a Kan complex regarded as a quasi-category, every $1$-morphism is invertible in the homotopy category, in accord with the $\infty$-groupoid interpretation.

</div>

<div data-mb-solution="ct-17-10-answer" data-mb-for="ct-17-10">

**Solution 17.10.** For every $m$,
$$
N([n])_m=\operatorname{Fun}([m],[n])=\Delta([m],[n])=(\Delta^n)_m.
$$
and the action of morphisms of $\Delta$ on both sides is precomposition. Thus the degreewise bijections form an isomorphism of simplicial sets.

</div>

<div data-mb-solution="ct-17-11-answer" data-mb-for="ct-17-11">

**Solution 17.11.** The horn $\Lambda_2^3$ omits face number $2$, opposite vertex $2$, namely $(0,1,3)$. Once $X_0\to X_1\to X_2\to X_3$ are given, all long edges are determined by composition, giving $X_0\to X_2$, $X_1\to X_3$, and $X_0\to X_3$. The triangle relation in the missing face $(0,1,3)$ requires $X_0\to X_3$ to equal $(X_1\to X_3)(X_0\to X_1)$, which follows from associativity.

</div>

<div data-mb-solution="ct-17-12-answer" data-mb-for="ct-17-12">

**Solution 17.12.** The $0$-simplices supply the object function and the $1$-simplices the morphism function. Preservation of $d_1,d_0$ fixes sources and targets, the degeneracy $s_0$ gives identities, and the long edges of $2$-simplices give composition. Once the nerve map is given in degrees $0$ and $1$ and respects these structures, each higher simplex is uniquely determined by its string of composable arrows.

</div>

<div data-mb-solution="ct-17-13-answer" data-mb-for="ct-17-13">

**Solution 17.13.** Filling outer horns expresses taking inverses or solving equations. If $\mathcal C$ is a groupoid, one constructs the missing outer edge using inverses and composites of the given edges. The composition and inverse laws give all the two-dimensional compatibility relations. Higher horn fillers are uniquely determined by the strings of adjacent edges and their composites.

</div>

<div data-mb-solution="ct-17-14-answer" data-mb-for="ct-17-14">

**Solution 17.14.** We have $\Delta^0=N(*)$, where $*$ is a groupoid, so by Proposition 17.22 its nerve is a Kan complex. We also have $\Delta^1=N([1])$, and in $[1]$ the arrow $0\to1$ is noninvertible. This category fails to be a groupoid, so $\Delta^1$ fails to be a Kan complex.

</div>

## Chapter 18

[Back to the chapter exercises](18_limits_adjunctions_in_infinity_categories.md#exercises)

<div data-mb-solution="ct-18-1-answer" data-mb-for="ct-18-1">

**Solution 18.1.** The category $hC$ retains only $\pi_0\operatorname{Map}_C(x,y)$. Higher homotopy groups of mapping spaces, paths between paths, and coherent composition are additional data.

</div>

<div data-mb-solution="ct-18-2-answer" data-mb-for="ct-18-2">

**Solution 18.2.** The vertices and edges of $N(\mathcal C)$ are the objects and morphisms of $\mathcal C$. If a $2$-simplex has vertices $x,x,y$ and satisfies $01=\operatorname{id}_x$, its long edge equals the composite of the short edges $12\circ\operatorname{id}_x=12$. Thus the generating homotopies identify no distinct morphisms. For composable edges $f,g$, the inner horn filler is given by the unique functor $[2]\to\mathcal C$, with long edge $g\circ f$. Identity morphisms are given by degenerate edges. Thus $hN(\mathcal C)\cong\mathcal C$, naturally in ordinary functors.

</div>

<div data-mb-solution="ct-18-3-answer" data-mb-for="ct-18-3">

**Solution 18.3.** An object $t$ is terminal if and only if for all $x$ the mapping space $\operatorname{Map}_C(x,t)$ is contractible.

</div>

<div data-mb-solution="ct-18-4-answer" data-mb-for="ct-18-4">

**Solution 18.4.** If $R=\lim p$ and $G$ is a right adjoint, then for every $x$ we have
$$
\operatorname{Map}_C(x,GR)\simeq\operatorname{Map}_D(Fx,R)
\simeq\lim_k\operatorname{Map}_D(Fx,p(k))
\simeq\lim_k\operatorname{Map}_C(x,Gp(k)).
$$
Thus $GR$ is the limit of $Gp$.

</div>

<div data-mb-solution="ct-18-5-answer" data-mb-for="ct-18-5">

**Solution 18.5.** In *Higher Topos Theory*, adjunctions can be defined using correspondences or adjunction data. Definition 18.13 is a compressed formulation. The formulation in terms of units and counits requires the unit, the counit, and the full higher coherence data for the triangles.

</div>

<div data-mb-solution="ct-18-6-answer" data-mb-for="ct-18-6">

**Solution 18.6.** In $\Delta^m\star\Delta^n\cong\Delta^{m+n+1}$, take $m=0,n=1$ to obtain $\Delta^0\star\Delta^1\cong\Delta^2$. In the vertex order, the new cone vertex precedes the two vertices of $\Delta^1$.

</div>

<div data-mb-solution="ct-18-7-answer" data-mb-for="ct-18-7">

**Solution 18.7.** By the universal property of the slice, an object of $C_{/x}$ is a map $\Delta^0\star\Delta^0\to C$ whose restriction to the right-hand vertex is $x$. Since $\Delta^0\star\Delta^0\cong\Delta^1$, these objects are exactly the edges with target $x$, written $y\to x$.

</div>

<div data-mb-solution="ct-18-8-answer" data-mb-for="ct-18-8">

**Solution 18.8.** An object $s$ is initial exactly when for every $x$ the mapping space $\operatorname{Map}_C(s,x)$ is contractible. The proof dualizes the terminal-object argument using the dual cocone and slice definitions.

</div>

<div data-mb-solution="ct-18-9-answer" data-mb-for="ct-18-9">

**Solution 18.9.** The two cones are $(X,u:X\to A,v:X\to B)$ and $(X',u':X'\to A,v':X'\to B)$. A $1$-simplex corresponds to a morphism $h:X\to X'$ satisfying $u'h=u$ and $v'h=v$. These equations automatically respect compatibility for $A\to C\leftarrow B$.

</div>

<div data-mb-solution="ct-18-10-answer" data-mb-for="ct-18-10">

**Solution 18.10.** Dually, initiality requires that for every $x$, the space $\operatorname{Map}_{N(\mathcal C)}(s,x)$ be contractible. This mapping space is equivalent to the discrete set $\mathcal C(s,x)$. Thus it is contractible exactly when $\mathcal C(s,x)$ is a singleton, which means that $s$ is an ordinary initial object.

</div>

<div data-mb-solution="ct-18-11-answer" data-mb-for="ct-18-11">

**Solution 18.11.** A $0$-simplex is an edge $x\to y$. A $1$-simplex is a triangle with ordered vertices $x,x,y$. Its $01$ edge degenerates to $\operatorname{id}_x$, and the $02$ and $12$ edges are the $x\to y$ being compared. This gives a right homotopy.

</div>

<div data-mb-solution="ct-18-12-answer" data-mb-for="ct-18-12">

**Solution 18.12.** An $n$-simplex of the left mapping space is a functor $[n+1]\to\mathcal A$ with first vertex $x$, and with the face spanned by $1,\dots,n+1$ constant at $y$. Such a functor is uniquely determined by the image of edge $0\to1$, namely $f:x\to y$, and every $f$ gives such a simplex. Face and degeneracy operators preserve $f$. Thus the resulting simplicial set is discrete with set of points $\mathcal A(x,y)$.

</div>

<div data-mb-solution="ct-18-13-answer" data-mb-for="ct-18-13">

**Solution 18.13.** For ordinary categories a correspondence is a bifunctor
$$
H:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
$$
Left representability means there exists $F:\mathcal C\to\mathcal D$ such that, for all $x,y$, there is a natural isomorphism $H(x,y)\cong\mathcal D(Fx,y)$.

</div>

<div data-mb-solution="ct-18-14-answer" data-mb-for="ct-18-14">

**Solution 18.14.** If the same $H$ is also right representable, so that $H(x,y)\cong\mathcal C(x,Gy)$, composing the two natural isomorphisms gives
$$
\mathcal D(Fx,y)\cong H(x,y)\cong\mathcal C(x,Gy),
$$
This is exactly the natural isomorphism of Hom functors defining the adjunction $F\dashv G$ in Chapter 4.

</div>

<div data-mb-solution="ct-18-15-answer" data-mb-for="ct-18-15">

**Solution 18.15.** A cocartesian edge pushes an object of the source fiber along a base edge $0\to1$ into the target fiber, giving $C=M_0\to M_1=D$. A cartesian edge ends at an object in the target fiber and pulls it back along $0\to1$ into the source fiber, giving $D=M_1\to M_0=C$.

</div>

<div data-mb-solution="ct-18-16-answer" data-mb-for="ct-18-16">

**Solution 18.16.** The cocartesian edge $x\to Fx$ and the cartesian edge ending at $Fx$, namely $GFx\to Fx$, cover the same base edge. The cartesian property gives a contractible space of factorizations with compatible homotopies. The arrow in the fiber $x\to GFx$ in such a factorization gives the unit $\eta_x$.

</div>

<div data-mb-solution="ct-18-17-answer" data-mb-for="ct-18-17">

**Solution 18.17.** The first triangle identity $(\varepsilon f)\circ(f\eta)=\operatorname{id}_f$ acts on the left adjoint $f$. The second $(g\varepsilon)\circ(\eta g)=\operatorname{id}_g$ acts on the right adjoint $g$.

</div>

<div data-mb-solution="ct-18-18-answer" data-mb-for="ct-18-18">

**Solution 18.18.** In the homotopy category, homotopic maps become equal, so the triangle identities are strict equations. The original $\infty$-category retains the homotopies and their higher coherences, data omitted by $hC$.

</div>

<div data-mb-solution="ct-18-19-answer" data-mb-for="ct-18-19">

**Solution 18.19.** A marked simplicial set marks $1$-simplices, often to record equivalence edges or cartesian edges. A scaled simplicial set marks $2$-simplices, often to record which $2$-morphisms are thin or encode coherence equations.

</div>

<div data-mb-solution="ct-18-20-answer" data-mb-for="ct-18-20">

**Solution 18.20.** A strict $2$-functor sends $+$ to $\mathcal C$ and $-$ to $\mathcal D$. It sends $f:+\to-$ to $F:\mathcal C\to\mathcal D$ and $g:-\to+$ to $G:\mathcal D\to\mathcal C$.

</div>

<div data-mb-solution="ct-18-21-answer" data-mb-for="ct-18-21">

**Solution 18.21.** The data $F,G,\eta,\varepsilon$ alone are insufficient for an adjunction. The composites
$$
F\xrightarrow{F\eta}FGF\xrightarrow{\varepsilon F}F
$$
and
$$
G\xrightarrow{\eta G}GFG\xrightarrow{G\varepsilon}G
$$
must be identities. In the higher-categorical formulation these equations become specified coherent $2$-dimensional data.

</div>

<div data-mb-solution="ct-18-22-answer" data-mb-for="ct-18-22">

**Solution 18.22.** The correspondence definition emphasizes the equivalence given by representability of Hom sets or mapping spaces. The walking adjunction emphasizes the algebraic structure generated by the unit, counit, and triangle coherence. The definitions are equivalent and highlight different aspects of adjunctions.

</div>

<div data-mb-solution="ct-18-23-answer" data-mb-for="ct-18-23">

**Solution 18.23.** If $f:x\to y$ is an isomorphism in the ordinary category $\mathcal C$, take its inverse $g:y\to x$. In $hN(\mathcal C)\cong\mathcal C$ we have $[g][f]=[\operatorname{id}_x]$ and $[f][g]=[\operatorname{id}_y]$. Hence $f$ is an isomorphism in $hN(\mathcal C)$, so by definition it is an equivalence edge in $N(\mathcal C)$.

</div>

<div data-mb-solution="ct-18-24-answer" data-mb-for="ct-18-24">

**Solution 18.24.** The Hom sets of the homotopy category are the edges modulo the homotopy relation generated by $2$-simplices. The connected components of the mapping space $\operatorname{Map}_C(x,y)$ are precisely these homotopy classes. Thus
$$
hC(x,y)\cong\pi_0\operatorname{Map}_C(x,y).
$$
Higher homotopy groups and higher paths remain data of the mapping space.

</div>

<div data-mb-solution="ct-18-25-answer" data-mb-for="ct-18-25">

**Solution 18.25.** If $C$ is a Kan complex, each edge has left and right inverses supplied by outer horn fillers and is therefore invertible in $hC$. Viewed as an $\infty$-category, all its $1$-morphisms are equivalences, so it has no noninvertible $1$-morphisms.

</div>

## Chapter 19

[Back to the chapter exercises](19_cartesian_fibrations_and_straightening.md#exercises)

<div data-mb-solution="ct-19-1-answer" data-mb-for="ct-19-1">

**Solution 19.1.** In an ordinary fibration, an arrow over $\alpha:b\to p(e)$, denoted by $\tilde\alpha:e'\to e$, is cartesian if every $g:x\to e$ and factorization $p(g)=\alpha\beta$ give a unique lift $x\to e'$.

</div>

<div data-mb-solution="ct-19-2-answer" data-mb-for="ct-19-2">

**Solution 19.2.** A cocartesian lift along $\alpha:s\to t$ pushes an object of the fiber $X_s$ forward to $X_t$, giving covariant transport.

</div>

<div data-mb-solution="ct-19-3-answer" data-mb-for="ct-19-3">

**Solution 19.3.** For a pseudofunctor $F:B^{op}\to\mathbf{Cat}$, the objects of the Grothendieck construction are $(b,x\in F(b))$. A morphism $(b,x)\to(c,y)$ consists of $\alpha:b\to c$ and $x\to F(\alpha)(y)$.

</div>

<div data-mb-solution="ct-19-4-answer" data-mb-for="ct-19-4">

**Solution 19.4.** Chapter 6 takes a colimit over the ordinary comma category $K/d$. Theorem 19.10 takes a colimit over the higher-categorical slice $C\times_DD_{/d}$, with diagram given by composing its projection to $C$ with the functor being extended.

</div>

<div data-mb-solution="ct-19-5-answer" data-mb-for="ct-19-5">

**Solution 19.5.** The horn definition in *Higher Topos Theory* uses lifting for marked or inner fibrations to express the universal property of cartesian edges. The mapping-space definition is an equivalent homotopy-invariant formulation.

</div>

<div data-mb-solution="ct-19-6-answer" data-mb-for="ct-19-6">

**Solution 19.6.** The marking $C^\natural$ marks all equivalence edges. The marking $C^\sharp$ marks all edges. The marking $C^\flat$ marks only degenerate edges. The usual inclusions are $C^\flat\subseteq C^\natural\subseteq C^\sharp$.

</div>

<div data-mb-solution="ct-19-7-answer" data-mb-for="ct-19-7">

**Solution 19.7.** For a cartesian fibration, the edges implementing pullback transport matter in addition to the total and base spaces. Marked simplicial sets record these cartesian edges as part of the structure.

</div>

<div data-mb-solution="ct-19-8-answer" data-mb-for="ct-19-8">

**Solution 19.8.** An ordinary cartesian arrow gives a unique lift of a specified factorization of any arrow in the base. A homotopy pullback of mapping spaces replaces uniqueness by contractibility of the space of lifts, the homotopy-invariant form of unique factorization.

</div>

<div data-mb-solution="ct-19-9-answer" data-mb-for="ct-19-9">

**Solution 19.9.** For $(\alpha,\varphi):(b,x)\to(c,y)$, right multiplication by $(\operatorname{id}_b,\operatorname{id}_x)$ gives
$$
(\alpha\operatorname{id}_b,\ F(\operatorname{id}_b)(\varphi)\operatorname{id}_x)=(\alpha,\varphi).
$$
Similarly, left multiplication by $(\operatorname{id}_c,\operatorname{id}_y)$ gives $(\alpha,\operatorname{id}_{F(\alpha)y}\varphi)=(\alpha,\varphi)$.

</div>

<div data-mb-solution="ct-19-10-answer" data-mb-for="ct-19-10">

**Solution 19.10.** The objects are $(0,a)$ and $(1,b)$, where $a\in\mathcal A,b\in\mathcal B$. The fibers are $\mathcal A$ and $\mathcal B$, respectively. Morphisms between fibers go only from $(0,a)$ to $(1,b)$ and consist of $\alpha:0\to1$ and a morphism $a\to u(b)$. There are no morphisms between fibers from $1$ to $0$.

</div>

<div data-mb-solution="ct-19-11-answer" data-mb-for="ct-19-11">

**Solution 19.11.** Suppose a morphism between fibers $(0,a)\to(1,b)$ is given by a morphism in $\mathcal A$, namely $\phi:a\to u(b)$. If it covers $0\to1$, factor it through the cartesian lift
$$
(0,u b)\to(1,b)
$$
The only possible factor in the fiber $0$ is the morphism $(0,a)\to(0,u b)$, namely $\phi:a\to u(b)$. The composition formula recovers the original morphism. Uniqueness follows since $\phi$ is determined by that morphism.

</div>

<div data-mb-solution="ct-19-12-answer" data-mb-for="ct-19-12">

**Solution 19.12.** Suppose $e:x\to y$ and $e':x'\to y$ are cartesian lifts of the same $\alpha:s\to t$. Apply Definition 19.1 to $e$ with $e'$ to be factored and $\operatorname{id}_s$ as the factor in the base. This gives a morphism $u:x'\to x$ in the fiber and a compatible triangle $eu\simeq e'$, with contractible space of choices. Interchanging $e,e'$ gives $v:x\to x'$ with $e'v\simeq e$. Then $uv$ and $\operatorname{id}_x$ both factor $e$ through itself over the same base edge, so they are homotopic. Similarly, $vu\simeq\operatorname{id}_{x'}$. Thus the two source objects are equivalent in $X_s$.

</div>

<div data-mb-solution="ct-19-13-answer" data-mb-for="ct-19-13">

**Solution 19.13.** Let $e:x\to y$ cover $\alpha$ and $f:y\to z$ cover $\beta$, both cartesian. If the factorization in the base of any arrow $w\to z$ passes through $\beta\alpha$, first use cartesianness of $f$ to factor uniquely into $y$, then use cartesianness of $e$ to factor uniquely into $x$. Combining the two unique factorizations gives cartesianness of $fe$.

</div>

<div data-mb-solution="ct-19-14-answer" data-mb-for="ct-19-14">

**Solution 19.14.** For $x\in\mathcal C_2$, the equation $u_{02}=u_{01}u_{12}$ says that restricting $x$ directly from fiber $2$ into fiber $0$ agrees with restricting first into fiber $1$ and then into fiber $0$:
$$
u_{02}(x)=u_{01}(u_{12}(x)).
$$

</div>

<div data-mb-solution="ct-19-15-answer" data-mb-for="ct-19-15">

**Solution 19.15.** When $S=[1]$ and the restriction functor is $u:\mathcal B\to\mathcal A$, a cartesian section consists of $a\in\mathcal A$, $b\in\mathcal B$, and an equivalence $a\to u(b)$. In the ordinary model this arrow is an isomorphism. Given $b$, one can take $a=u(b)$ and the identity arrow as a standard choice.

</div>

<div data-mb-solution="ct-19-16-answer" data-mb-for="ct-19-16">

**Solution 19.16.** Descent data chooses data at the local objects and supplies compatible equivalences on overlaps and higher overlaps. Once the local categories are assembled into a cartesian fibration over the covering simplicial set, cartesian sections give exactly these homotopy-coherent compatible choices. Theorem 19.H identifies them with the limit of the corresponding diagram.

</div>

<div data-mb-solution="ct-19-17-answer" data-mb-for="ct-19-17">

**Solution 19.17.** Given a morphism in $F(b)$, denoted by $\varphi:x\to y$, take in the Grothendieck construction the morphism
$$
(\operatorname{id}_b,\varphi):(b,x)\to(b,y).
$$
It covers, in $B$, the arrow $\operatorname{id}_b$. Since $F(\operatorname{id}_b)=\operatorname{id}_{F(b)}$, this is exactly the morphism data of Definition 19.A.

</div>

<div data-mb-solution="ct-19-18-answer" data-mb-for="ct-19-18">

**Solution 19.18.** The object map is $(b,a)\mapsto(b,a)\in B\times\mathcal A$. A morphism $(\alpha:b\to c,\varphi:a\to a')$ corresponds to $(\alpha,\varphi):(b,a)\to(c,a')$ in the Grothendieck construction of the constant functor, because the restriction functors are identities. The composition formula reduces to $(\beta,\psi)(\alpha,\varphi)=(\beta\alpha,\psi\varphi)$, which agrees with composition in the product category.

</div>

<div data-mb-solution="ct-19-19-answer" data-mb-for="ct-19-19">

**Solution 19.19.** When $S=\Delta^0$, straightening gives the diagram constant at the total fiber $X$. A cartesian section chooses an object of $X$, and morphisms between sections are morphisms of $X$. Thus $\operatorname{Sect}^{Cart}_{\Delta^0}(X)\simeq X$, agreeing with Theorem 19.H for a limit indexed by a point.

</div>

## Chapter 20

[Back to the chapter exercises](20_stable_infinity_categories_and_spectra.md#exercises)

<div data-mb-solution="ct-20-1-answer" data-mb-for="ct-20-1">

**Solution 20.1.** If $0$ is a zero object, the maps $X\to0$ and $0\to Y$ are unique, so the composite $X\to0\to Y$ gives the unique zero morphism.

</div>

<div data-mb-solution="ct-20-2-answer" data-mb-for="ct-20-2">

**Solution 20.2.** The mapping cone of a chain map $f:A\to B$ is $\operatorname{Cone}(f)^n=B^n\oplus A^{n+1}$, with differential $d(b,a)=(d_Bb+f(a),-d_Aa)$. It represents the cofiber in the derived $\infty$-category.

</div>

<div data-mb-solution="ct-20-3-answer" data-mb-for="ct-20-3">

**Solution 20.3.** In cohomological degrees $-1,0$, the two-term complex $\mathbb Z/4\xrightarrow{2}\mathbb Z/4$ is the cone of $f$. We have $H^{-1}=\ker(2)=\{0,2\}\cong\mathbb Z/2$ and $H^0=\operatorname{coker}(2)\cong\mathbb Z/2$. All other cohomology vanishes. By $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$, the kernel in the heart is $H^0(\operatorname{fib}(f))=H^{-1}(\operatorname{cofib}(f))$ and the cokernel is $H^0(\operatorname{cofib}(f))$.

</div>

<div data-mb-solution="ct-20-4-answer" data-mb-for="ct-20-4">

**Solution 20.4.** A sequential spectrum is a sequence of pointed spaces $E_n$ with structure maps $\Sigma E_n\to E_{n+1}$. An $\Omega$-spectrum requires the adjoint maps $E_n\to\Omega E_{n+1}$ to be weak equivalences.

</div>

<div data-mb-solution="ct-20-5-answer" data-mb-for="ct-20-5">

**Solution 20.5.** The heart is abelian because stability supplies fibers, cofibers, and exact triangles, and the t-structure supplies truncations and orthogonality of the two halves. These allow one to define kernels and cokernels and verify the abelian category axioms.

</div>

<div data-mb-solution="ct-20-6-answer" data-mb-for="ct-20-6">

**Solution 20.6.** The object $\Sigma X$ is the pushout of $0\leftarrow X\to0$. Stability makes this pushout square a pullback, so $X$ is the pullback of $0\to\Sigma X\leftarrow0$, namely $\Omega\Sigma X\simeq X$.

</div>

<div data-mb-solution="ct-20-7-answer" data-mb-for="ct-20-7">

**Solution 20.7.** We have $\Sigma X=\operatorname{cofib}(X\to0)$. An exact functor preserves the zero object and cofibers, so
$$
F(\Sigma X)\simeq F\operatorname{cofib}(X\to0)\simeq\operatorname{cofib}(FX\to0)=\Sigma F(X).
$$

</div>

<div data-mb-solution="ct-20-8-answer" data-mb-for="ct-20-8">

**Solution 20.8.** The structure map is $\sigma_n:\Sigma E_n\to E_{n+1}$. Under $\Sigma\dashv\Omega$ it corresponds to the adjoint map
$$
\tilde\sigma_n:E_n\to\Omega E_{n+1}.
$$
The $\Omega$-spectrum condition requires every $\tilde\sigma_n$ to be an equivalence.

</div>

<div data-mb-solution="ct-20-9-answer" data-mb-for="ct-20-9">

**Solution 20.9.** Take the standard identifications $\Sigma S^n\simeq S^{n+1}$ as structure maps. When $n=0$, the space $S^0$ has two connected components, while $\pi_0(\Omega S^1)=\pi_1(S^1)\cong\mathbb Z$. The adjoint map $S^0\to\Omega S^1$ cannot be bijective on components, so the sphere prespectrum requires spectrification to become an $\Omega$-spectrum.

</div>

<div data-mb-solution="ct-20-10-answer" data-mb-for="ct-20-10">

**Solution 20.10.** For each integer $n$, the suspension on $hC$ gives $\pi_n\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\cong hC(\Sigma^nX,Y)$. Enrichment in spectra also supplies the spectra carrying these groups and coherent composition between them, including higher homotopy data.

</div>

<div data-mb-solution="ct-20-11-answer" data-mb-for="ct-20-11">

**Solution 20.11.** An exact functor is compatible with suspension and therefore gives
$$
hC(\Sigma^nX,Y)\to hD(F\Sigma^nX,FY)\cong hD(\Sigma^nFX,FY).
$$
This is the induced map on homotopy groups of the mapping spectra.

</div>

<div data-mb-solution="ct-20-12-answer" data-mb-for="ct-20-12">

**Solution 20.12.** The category $\mathbf{Sp}$ is a monoidal $\infty$-category with smash product. An $E_1$-algebra is an object with homotopy-coherently associative and unital multiplication. Thus a ring spectrum is an algebra in $\mathbf{Sp}$ over $E_1$.

</div>

<div data-mb-solution="ct-20-13-answer" data-mb-for="ct-20-13">

**Solution 20.13.** By definition, $H^0(Y)=\tau_{\le0}\tau_{\ge0}Y$. First truncate to $C_{\ge0}$ and then to $C_{\le0}$. The resulting object belongs to both $C_{\ge0}$ and $C_{\le0}$ and hence lies in the heart.

</div>

<div data-mb-solution="ct-20-14-answer" data-mb-for="ct-20-14">

**Solution 20.14.** The cokernel object $Q$ must satisfy the following property. For every object $T$ of the heart, maps from $Q$ to $T$ correspond to maps from $B$ to $T$ for which the composite $A\to B\to T$ is zero. The cofiber $\operatorname{cofib}(f)$ represents the object obtained by killing $A$ in the stable category. Taking $H^0$ returns it to the heart and gives the cokernel there.

</div>

<div data-mb-solution="ct-20-15-answer" data-mb-for="ct-20-15">

**Solution 20.15.** The two-step filtration is $0=F_{-1}X\to F_0X\to F_1X=X$. Thus
$$
\operatorname{gr}_0X=\operatorname{cofib}(0\to F_0X)\simeq F_0X,
$$
$$
\operatorname{gr}_1X=\operatorname{cofib}(F_0X\to X).
$$

</div>

<div data-mb-solution="ct-20-16-answer" data-mb-for="ct-20-16">

**Solution 20.16.** The exact couple is exact at $E$, so $kj=0$. For $d=jk:E\to E$, composition in this order gives $d^2=(jk)(jk)=j(kj)k=0$. Thus $\operatorname{im}d\subseteq\ker d$ and we may form the quotient $\ker d/\operatorname{im}d$ in the heart.

</div>

<div data-mb-solution="ct-20-17-answer" data-mb-for="ct-20-17">

**Solution 20.17.** Suppose the filtration is finite, for example $F_pX=0$ for $p<a$ and $F_pX=X$ for $p>b$. Then $\operatorname{gr}_pX=0$ is zero except at finitely many $p$. For fixed total degree $n=p+q$, only those finitely many $p$ can contribute to $E_1^{p,q}$.

</div>

<div data-mb-solution="ct-20-18-answer" data-mb-for="ct-20-18">

**Solution 20.18.** The $E_\infty$ page describes the associated graded of a filtration on the target $H^*(X)$, with successive quotients $F_p/F_{p-1}$. Recovering the object from these quotients requires extension data. Different extensions can have the same associated graded.

</div>

<div data-mb-solution="ct-20-19-answer" data-mb-for="ct-20-19">

**Solution 20.19.** If $A,B$ has biproducts, then
$$
f+g=
A\xrightarrow{\Delta}A\oplus A\xrightarrow{f\oplus g}B\oplus B\xrightarrow{\nabla}B.
$$
where $\Delta$ is the diagonal and $\nabla$ is the codiagonal.

</div>

<div data-mb-solution="ct-20-20-answer" data-mb-for="ct-20-20">

**Solution 20.20.** If $fu=fv$, then $f(u-v)=0$. By the kernel property, $u-v$ factors uniquely through $\ker(f)$. If $\ker(f)=0$, then $u-v=0$ and hence $u=v$. Thus $f$ is monic.

</div>

<div data-mb-solution="ct-20-21-answer" data-mb-for="ct-20-21">

**Solution 20.21.** A short exact sequence gives the triangle $A\to B\to C\to\Sigma A$, with long exact sequence
$$
\cdots\to H^n(A)\to H^n(B)\to H^n(C)\xrightarrow{\partial}
H^{n+1}(A)\to H^{n+1}(B)\to\cdots.
$$
If $A,B,C$ themselves lie in the heart, the terms can be nonzero only near $n=0$, and this recovers exactness of the ordinary short exact sequence.

</div>

<div data-mb-solution="ct-20-22-answer" data-mb-for="ct-20-22">

**Solution 20.22.** The three-step filtration is $0=F_{-1}X\to F_0X\to F_1X\to F_2X=X$. Thus
$$
\operatorname{gr}_0X\simeq F_0X,\qquad
\operatorname{gr}_1X=\operatorname{cofib}(F_0X\to F_1X),
$$
$$
\operatorname{gr}_2X=\operatorname{cofib}(F_1X\to X).
$$

</div>

<div data-mb-solution="ct-20-23-answer" data-mb-for="ct-20-23">

**Solution 20.23.** A finite filtration allows only finitely many filtration degrees in each total degree. In deriving the exact couple, differentials cannot continue to enter or leave a fixed entry from arbitrarily distant degrees. Thus there are no $\lim^1$ or infinite extension obstructions arising from infinite chains.

</div>

<div data-mb-solution="ct-20-24-answer" data-mb-for="ct-20-24">

**Solution 20.24.** In the standard t-structure, the heart consists of complexes with cohomology concentrated in degree $0$ and is equivalent to the original abelian category. The ordinary cohomology object $H^n(X)$ is regarded as concentrated in degree $0$ and hence belongs to the heart.

</div>

<div data-mb-solution="ct-20-25-answer" data-mb-for="ct-20-25">

**Solution 20.25.** An exhaustive filtration recovers the original object by combining its stages. This means $\operatorname{colim}_pF_pX\to X$ is an equivalence, so the filtration covers the whole object.

</div>

<div data-mb-solution="ct-20-26-answer" data-mb-for="ct-20-26">

**Solution 20.26.** Separatedness requires $\lim_{p\to-\infty}F_pX\simeq0$. Completeness requires $X\to\lim_{p\to-\infty}\operatorname{cofib}(F_pX\to X)$ to be an equivalence. If the relevant limits exist, taking a limit of the fiber sequences at each stage of the filtration in a stable category still gives a fiber sequence, so the conditions are equivalent here.

</div>

<div data-mb-solution="ct-20-27-answer" data-mb-for="ct-20-27">

**Solution 20.27.** Left completeness requires the comparison functor
$$
C\longrightarrow\lim_{n\ge0} C_{\le n},\qquad X\longmapsto(\tau_{\le n}X)_{n\ge0}
$$
to be an equivalence, with transition functors $\tau_{\le n}:C_{\le n+1}\to C_{\le n}$. Every object is then recovered from the limit of its truncation tower, and every compatible tower is realized by the truncations of some object.

</div>

<div data-mb-solution="ct-20-28-answer" data-mb-for="ct-20-28">

**Solution 20.28.** A finite filtration has finitely many graded pieces, so there are no infinite descending or ascending chains or completion obstructions of the form $\lim^1$. The spectral sequence stabilizes after finitely many steps in each total degree.

</div>

<div data-mb-solution="ct-20-29-answer" data-mb-for="ct-20-29">

**Solution 20.29.** With the cohomological grading and truncation conventions of Definition 20.H, consecutive stages in the Postnikov tower satisfy
$$
\operatorname{fib}(\tau_{\le n}X\to\tau_{\le n-1}X)
\simeq \Sigma^n H^{-n}(X).
$$
The fiber belongs to the single truncation degree $n$. Desuspending it $n$ times gives $H^{-n}(X)$ in the heart.

</div>

<div data-mb-solution="ct-20-30-answer" data-mb-for="ct-20-30">

**Solution 20.30.** Fix total degree $n$. Differentials into and out of this degree connect terms of total degree $n-1,n,n+1$. In these three degrees the initial page is nonzero in finitely many filtration positions, and nonzero entries on later pages remain in those positions. The differential $d_r$ shifts filtration degree by $-r$. Once $r$ exceeds the largest possible distance between these positions, no source and target of a differential can both be nonzero. Thus the entries of total degree $n$ stabilize.

</div>

<div data-mb-solution="ct-20-31-answer" data-mb-for="ct-20-31">

**Solution 20.31.** In a stable $\infty$-category, a morphism $f:X\to Y$ gives a fiber-cofiber sequence
$$
\operatorname{fib}(f)\to X\to Y\to\operatorname{cofib}(f).
$$
Stability extends the sequence to
$$
\Omega\operatorname{cofib}(f)\to X\to Y\to\operatorname{cofib}(f).
$$
The first two terms give precisely the fiber sequence for $f$. Thus
$$
\operatorname{fib}(f)\simeq\Omega\operatorname{cofib}(f).
$$

</div>

<div data-mb-solution="ct-20-32-answer" data-mb-for="ct-20-32">

**Solution 20.32.** If $F$ preserves the zero object and finite colimits, it preserves suspension:
$$
F\Sigma X\simeq F\operatorname{cofib}(X\to0)\simeq\operatorname{cofib}(FX\to0)=\Sigma FX.
$$
In a stable category $\Omega$ is inverse to $\Sigma$. Applying the formula above to $X=\Sigma\Omega X$ gives $\Sigma F\Omega X\simeq FX$. Then apply $\Omega$ to obtain $F\Omega X\simeq\Omega FX$.

</div>

<div data-mb-solution="ct-20-33-answer" data-mb-for="ct-20-33">

**Solution 20.33.** A triangulated functor preserves suspension and triangles and therefore induces a homomorphism on each $hC(\Sigma^nX,Y)$. A functor enriched in spectra also requires these homomorphisms to come from maps of mapping spectra compatible with the higher composition data.

</div>

## Chapter 21

[Back to the chapter exercises](21_higher_topos_theory.md#exercises)

<div data-mb-solution="ct-21-1-answer" data-mb-for="ct-21-1">

**Solution 21.1.** Descent for set-valued sheaves is an equalizer condition. For sheaves valued in spaces it is a homotopy limit condition that includes higher coherent homotopies.

</div>

<div data-mb-solution="ct-21-2-answer" data-mb-for="ct-21-2">

**Solution 21.2.** On the trivial site $*$, the category of $\infty$-sheaves is $\operatorname{Fun}(*,\mathcal S)\simeq\mathcal S$.

</div>

<div data-mb-solution="ct-21-3-answer" data-mb-for="ct-21-3">

**Solution 21.3.** The fibers are $\{a,b\}$ and $\{c\}$. Level $n$ is $\{a,b\}^{n+1}\sqcup\{(c,\ldots,c)\}$, so the first three levels have $3,5,9$ elements, respectively. Removing $c$ leaves only $\{a,b\}^{n+1}$. This is the nerve of the groupoid with a unique morphism between every ordered pair of objects, and its realization is one contractible component. The augmentation sends it to $0$ and misses the target component $1$.

</div>

<div data-mb-solution="ct-21-4-answer" data-mb-for="ct-21-4">

**Solution 21.4.** A left exact localization is a reflection $L:\mathcal P\to\mathcal X$ that preserves finite limits. Sheafification should preserve finite limits so that finite limits in a sheaf topos are compatible with local gluing.

</div>

<div data-mb-solution="ct-21-5-answer" data-mb-for="ct-21-5">

**Solution 21.5.** Ordinary Giraud uses conditions such as universal colimits and effective equivalence relations in the ordinary setting. The higher Giraud theorem requires effective groupoid objects in place of equivalence relations and promotes the conditions on sets to homotopy-coherent conditions.

</div>

<div data-mb-solution="ct-21-6-answer" data-mb-for="ct-21-6">

**Solution 21.6.** A discrete space-valued $\infty$-sheaf satisfies a homotopy limit condition for the Čech nerve of a covering family. Applying $\pi_0$ to the discrete objects reduces the homotopy limit condition to the ordinary equalizer condition, giving an ordinary sheaf.

</div>

<div data-mb-solution="ct-21-7-answer" data-mb-for="ct-21-7">

**Solution 21.7.** If a space $X$ is $0$-truncated, then its positive-degree homotopy groups vanish at every basepoint and its path spaces are discrete up to equivalence. Hence $X$ is equivalent to the discrete space $\pi_0X$. Discrete spaces are sets.

</div>

<div data-mb-solution="ct-21-8-answer" data-mb-for="ct-21-8">

**Solution 21.8.** The Čech nerve of the cover $U_0\to U$ satisfies $U_n=U_0^{\times_U(n+1)}$ and is the relative coskeleton of its degree-zero level. Its degree-zero matching map is the given cover and the positive-degree matching maps are isomorphisms or equivalences, so it satisfies the hypercover condition.

</div>

<div data-mb-solution="ct-21-9-answer" data-mb-for="ct-21-9">

**Solution 21.9.** Čech descent tests simplicial objects formed by repeated overlaps of one covering family. Hyperdescent also permits new covers of the matching object in each degree and so tests higher gluing data and their coherent homotopies. This is a stronger requirement.

</div>

<div data-mb-solution="ct-21-10-answer" data-mb-for="ct-21-10">

**Solution 21.10.** For $f:U\to X$, the Čech nerve is
$$
U,\quad U\times_XU,\quad U\times_XU\times_XU,\quad\ldots.
$$
Its geometric realization glues elements of $U$ lying over the same point of $X$, together with all the higher coherence data. If $f$ is an effective epimorphism, the resulting gluing is precisely $X$.

</div>

<div data-mb-solution="ct-21-11-answer" data-mb-for="ct-21-11">

**Solution 21.11.** In $\mathbf{Set}$, the geometric realization of the Čech nerve of $U\to X$ is the quotient identifying two elements with the same image. This quotient is $X$ exactly when $U\to X$ is surjective.

</div>

<div data-mb-solution="ct-21-12-answer" data-mb-for="ct-21-12">

**Solution 21.12.** A groupoid object is the homotopy-coherent version of internal objects, arrows, composition, identities, and inverses. It describes equivalences between objects and their higher coherent homotopies, providing an internal homotopy equivalence relation.

</div>

<div data-mb-solution="ct-21-13-answer" data-mb-for="ct-21-13">

**Solution 21.13.** In $\mathcal S$, every set viewed as a discrete space is $0$-truncated. The nerve of an ordinary groupoid, or $BG$, is $1$-truncated. Its $\pi_1$ may be nontrivial, but homotopy groups above degree $1$ vanish.

</div>

<div data-mb-solution="ct-21-14-answer" data-mb-for="ct-21-14">

**Solution 21.14.** The Postnikov tower truncates an object successively to its $0$-type, $1$-type, $2$-type, and so on. This breaks the information in a higher sheaf into homotopy layers that can be studied separately and is a basis for hypercompletion and homotopical sheaf cohomology.

</div>

<div data-mb-solution="ct-21-15-answer" data-mb-for="ct-21-15">

**Solution 21.15.** Hyperdescent requires the comparison map for sections along every hypercover to be an equivalence. Hypercompletion reflects an $\infty$-topos to the objects local with respect to all infinitely connected maps. For a presentation by a small site, the hypercomplete sheaves are precisely the sheaves satisfying hyperdescent, by the hypercover criterion in Chapter 21. Recovery of an object as the limit of its Postnikov tower is a separate convergence condition.

</div>

<div data-mb-solution="ct-21-16-answer" data-mb-for="ct-21-16">

**Solution 21.16.** A geometric morphism $f:\mathcal X\to\mathcal Y$ gives
$$
f^*:\mathcal Y\rightleftarrows\mathcal X:f_*,
$$
where $f^*$ is a left adjoint preserving finite limits and $f_*$ is a right adjoint.

</div>

<div data-mb-solution="ct-21-17-answer" data-mb-for="ct-21-17">

**Solution 21.17.** The stalk at a point $x$, denoted by $F_x$, sends a sheaf $F$ to the colimit of its local sections near $x$. This functor from $\operatorname{Sh}_\infty(X)$ to $\mathcal S$ preserves finite limits and is the inverse image of the geometric morphism $\mathcal S\to\operatorname{Sh}_\infty(X)$.

</div>

<div data-mb-solution="ct-21-18-answer" data-mb-for="ct-21-18">

**Solution 21.18.** In both cases there is an adjunction $f^*\dashv f_*$ and the inverse image $f^*$ must preserve finite limits. In an $\infty$-topos these categories, functors, and limits are taken in the sense of $\infty$-categories and retain higher homotopy coherence.

</div>

<div data-mb-solution="ct-21-19-answer" data-mb-for="ct-21-19">

**Solution 21.19.** If $F,G$ are $\infty$-sheaves, define
$$
(F\times G)(U)=F(U)\times G(U).
$$
For a covering Čech nerve $U_\bullet$, since $F$ and $G$ both satisfy descent,
$$
F(U)\times G(U)\simeq
\left(\lim_\Delta F(U_\bullet)\right)\times
\left(\lim_\Delta G(U_\bullet)\right)
\simeq
\lim_\Delta(F(U_\bullet)\times G(U_\bullet)).
$$
Thus the pointwise product is a sheaf and has the universal property of the product.

</div>

<div data-mb-solution="ct-21-20-answer" data-mb-for="ct-21-20">

**Solution 21.20.** Proposition 21.P needs to rewrite
$$
\lim_\alpha\lim_\Delta F_\alpha(U_\bullet)
$$
as
$$
\lim_\Delta\lim_\alpha F_\alpha(U_\bullet).
$$
This is precisely Fubini interchange for limits. It transfers the descent condition for each $F_\alpha$ to the pointwise limit.

</div>

<div data-mb-solution="ct-21-21-answer" data-mb-for="ct-21-21">

**Solution 21.21.** If $F$ is objectwise discrete, the corresponding presheaf of sets makes
$$
F(U)\to\prod_iF(U_i)\rightrightarrows\prod_{i,j}F(U_i\times_UU_j)
$$
an equalizer. The first map restricts to the cover, and the parallel arrows come from the two restrictions to each double overlap.

</div>

## Chapter 22

[Back to the chapter exercises](22_higher_algebra_and_infinity_operads.md#exercises)

<div data-mb-solution="ct-22-1-answer" data-mb-for="ct-22-1">

**Solution 22.1.** An associative algebra object in an ordinary monoidal category has a multiplication, a unit, and the corresponding commutative diagrams. Definition 22.9 gives $\mathcal O$ specified operations in every arity with coherent composition by a functor preserving inert edges. Taking $\mathcal O=E_1$ and using the nerve of an ordinary monoidal category as target gives the ordinary associative algebra object of Proposition 22.Y.

</div>

<div data-mb-solution="ct-22-2-answer" data-mb-for="ct-22-2">

**Solution 22.2.** Let $\mu$ be the chosen binary operation. The space of binary operations of $E_\infty$ is contractible. A path connecting the chosen operation to its transposition gives a homotopy between $\mu$ and
$$
A\otimes A\xrightarrow{\tau}A\otimes A\xrightarrow{\mu}A
$$
The spaces of operations in other arities control higher compatibility with composition. If the target is the nerve of an ordinary category, the mapping spaces in question are discrete, so $\mu=\mu\tau$.

</div>

<div data-mb-solution="ct-22-3-answer" data-mb-for="ct-22-3">

**Solution 22.3.** The objects of $\mathbf{Fin}_*$ are finite pointed sets $\langle n\rangle=\{*,1,\dots,n\}$. An inert morphism is a map with exactly one preimage for each nonbasepoint of the target.

</div>

<div data-mb-solution="ct-22-4-answer" data-mb-for="ct-22-4">

**Solution 22.4.** A ring spectrum is, in the monoidal $\infty$-category of spectra, an $E_1$-algebra. The multiplication $A\wedge A\to A$ and unit $\mathbb S\to A$ satisfy homotopy-coherent associativity and unitality.

</div>

<div data-mb-solution="ct-22-5-answer" data-mb-for="ct-22-5">

**Solution 22.5.** The free algebra construction uses this condition to commute tensor products with the colimits assembling the operations. Preservation of sifted colimits by the forgetful functor uses both separate preservation of colimits by tensor and finality of the diagonal of a sifted index category. Thus all inputs can use the same colimit index. For the relative tensor product and its associativity equivalence, the condition lets us realize one side of a bar construction before taking tensors with other factors.

</div>

<div data-mb-solution="ct-22-6-answer" data-mb-for="ct-22-6">

**Solution 22.6.** The set of nonbasepoints that are not sent to $*$ is $T=\{1,3\}$. Define $\rho:\langle3\rangle\to\langle2\rangle$ by $1\mapsto1,3\mapsto2,2\mapsto*,*\mapsto*$. This is inert. Define $\alpha:\langle2\rangle\to\langle2\rangle$ by $1\mapsto1,2\mapsto1,*\mapsto*$. This is active and $f=\alpha\rho$.

</div>

<div data-mb-solution="ct-22-7-answer" data-mb-for="ct-22-7">

**Solution 22.7.** An inert morphism requires a unique preimage for each nonbasepoint of the target. Thus it selects inputs from the source and projects to those slots. An active morphism sends every nonbasepoint to a nonbasepoint, retaining all the inputs and combining them into the target outputs, as in an operation with several inputs.

</div>

<div data-mb-solution="ct-22-8-answer" data-mb-for="ct-22-8">

**Solution 22.8.** The map $\rho_2:\langle3\rangle\to\langle1\rangle$ satisfies $\rho_2(2)=1$ and sends both $*,1,3$ to $*$. The sole nonbasepoint $1$ of the target has preimage exactly $\{2\}$, so $\rho_2$ is inert.

</div>

<div data-mb-solution="ct-22-9-answer" data-mb-for="ct-22-9">

**Solution 22.9.** The Segal condition says that the functor induced by inert projections
$$
\mathcal O^\otimes_{\langle n\rangle}\to\prod_{i=1}^n\mathcal O^\otimes_{\langle1\rangle}
$$
is an equivalence. Thus giving an object over $\langle n\rangle$ is equivalent to giving its projection at each input slot, a list of $n$ colors.

</div>

<div data-mb-solution="ct-22-10-answer" data-mb-for="ct-22-10">

**Solution 22.10.** If $C$ is an ordinary monoidal category of sets or abelian groups, a left $A$-module action is a map $A\otimes M\to M$. For an ordinary ring, the action on the underlying sets is written $A\times M\to M$, with associativity $(ab)m=a(bm)$ and unit law $1m=m$.

</div>

<div data-mb-solution="ct-22-11-answer" data-mb-for="ct-22-11">

**Solution 22.11.** By definition,
$$
\operatorname{Bar}_0(M,A,N)=M\otimes N,
$$
$$
\operatorname{Bar}_1(M,A,N)=M\otimes A\otimes N,
$$
$$
\operatorname{Bar}_2(M,A,N)=M\otimes A\otimes A\otimes N.
$$
The face maps use the right action, multiplication, and the left action. Degeneracies insert the unit.

</div>

<div data-mb-solution="ct-22-12-answer" data-mb-for="ct-22-12">

**Solution 22.12.** Dropping the singleton factors, degree $1$ is $A\times A$ and degree $0$ is $A$. The two face maps send $(m,a)$ to $ma$ and $m$, respectively. In sets the geometric realization is the coequalizer of these face maps. In the colimit every higher simplex coincides with the image of any of its vertices, and the edges generate the equivalence relation on vertices. Taking $m=1,a=s$ gives $1\sim s$, so $M\otimes_A N$ is a singleton.

</div>

<div data-mb-solution="ct-22-13-answer" data-mb-for="ct-22-13">

**Solution 22.13.** If $M$ is an $(A,B)$-bimodule and $N$ is an $(B,C)$-bimodule, composition balances the right and left actions of the middle algebra $B$. The relative tensor product $M\otimes_BN$ identifies $mb\otimes n$ with $m\otimes bn$ in a homotopy-coherent way, giving an $(A,C)$-bimodule.

</div>

<div data-mb-solution="ct-22-14-answer" data-mb-for="ct-22-14">

**Solution 22.14.** In ordinary algebra, $Z(A)=\{a\in A\mid ax=xa\ \forall x\in A\}$. This can also be described using bimodule endomorphisms of $A$ as an $(A,A)$-bimodule. Definition 22.I lifts this endomorphism description to $\infty$-categories.

</div>

<div data-mb-solution="ct-22-15-answer" data-mb-for="ct-22-15">

**Solution 22.15.** Theorem 42.12 computes the value on the circle as $A\otimes_{A\otimes A^{op}}A$. The same derived trace is the geometric realization of the cyclic bar construction. Its term in degree $n$ is $A^{\otimes(n+1)}$. The face maps multiply adjacent factors, including the last and first factors cyclically, and degeneracies insert the unit. After cutting the circle, the two overlaps supply the left and right actions, the two factors in $A\otimes A^{op}$ in the relative tensor product.

</div>

<div data-mb-solution="ct-22-16-answer" data-mb-for="ct-22-16">

**Solution 22.16.** In the Morita $\infty$-category, the two composites of $M:{}_A\to{}_B$ and $N:{}_B\to{}_A$ are $M\otimes_BN$ and $N\otimes_AM$, respectively. Equivalence to the identity bimodules $A$ and $B$ says precisely that $M$ and $N$ are inverse 1-morphisms.

</div>

<div data-mb-solution="ct-22-17-answer" data-mb-for="ct-22-17">

**Solution 22.17.** A dualizable object has a dual and evaluation and coevaluation maps. Full dualizability also requires these evaluation and coevaluation maps to have left and right adjoints, with the adjointability condition repeated at all higher levels. This is a stronger finiteness condition.

</div>

<div data-mb-solution="ct-22-18-answer" data-mb-for="ct-22-18">

**Solution 22.18.** The cobordism hypothesis identifies the $\infty$-groupoid of framed fully extended TFTs with the $\infty$-groupoid of fully dualizable objects in the target. The equivalence evaluates the theory at a point. The value on a point together with its fully dualizable structure determines the extension of the field theory.

</div>

<div data-mb-solution="ct-22-19-answer" data-mb-for="ct-22-19">

**Solution 22.19.** The identity bimodule ${}_AA_A$ has underlying object $A$. Its left and right actions are both given by multiplication $A\otimes A\to A$, acting on the left or the right. Associativity makes the actions compatible, and the unit laws give the module unit axioms.

</div>

<div data-mb-solution="ct-22-20-answer" data-mb-for="ct-22-20">

**Solution 22.20.** The map $A\otimes_AM\to M$ is $a\otimes m\mapsto am$. Its inverse is $m\mapsto1\otimes m$. The balancing relation gives $a\otimes m=1\otimes am$, so both composites are identities.

</div>

<div data-mb-solution="ct-22-21-answer" data-mb-for="ct-22-21">

**Solution 22.21.** For a right $A$-module $P$,
$$
(P\otimes_AM)\otimes_BN
\cong P\otimes_A(M\otimes_BN)
\cong P\otimes_AA
\cong P.
$$
and similarly for a right $B$-module $Q$,
$$
(Q\otimes_BN)\otimes_AM\cong Q.
$$

</div>

<div data-mb-solution="ct-22-22-answer" data-mb-for="ct-22-22">

**Solution 22.22.** Take the standard basis $e_i$ and dual basis $e^j$. The map
$$
k^n\otimes(k^n)^*\to M_n(k)
$$
sends $e_i\otimes e^j$ to the matrix unit $E_{ij}$, whose sole nonzero entry is at position $(i,j)$ with value $1$.

</div>

<div data-mb-solution="ct-22-23-answer" data-mb-for="ct-22-23">

**Solution 22.23.** Properness requires Hom objects to be perfect or of the specified finite type over the base ring. This controls the size of morphism complexes between any two objects and is one of the finiteness conditions used in Morita theory to guarantee the existence and adjointability of evaluation and coevaluation.

</div>

<div data-mb-solution="ct-22-24-answer" data-mb-for="ct-22-24">

**Solution 22.24.** A nondegenerate pairing gives $A\cong A^*$, so a bilinear form corresponds uniquely to a linear map to the dual. Require
$$
\langle ab,c\rangle=\langle a\otimes b,\Delta(c)\rangle
$$
for all $a,b,c$. Nondegeneracy uniquely determines $\Delta(c)$.

</div>

<div data-mb-solution="ct-22-25-answer" data-mb-for="ct-22-25">

**Solution 22.25.** The cylinder is the identity bordism of the circle. Algebraically it can be factored as a unit followed by multiplication or a comultiplication followed by the counit. The unit and counit axioms of the Frobenius algebra make the resulting linear map $\operatorname{id}_A$.

</div>

<div data-mb-solution="ct-22-26-answer" data-mb-for="ct-22-26">

**Solution 22.26.** An ordinary two-dimensional TFT assigns values to closed one-manifolds, with the circle as the basic object and a Frobenius algebra as its value. A fully extended TFT also assigns values to points, intervals, and bordisms with corners. The cobordism hypothesis says that the data in all dimensions are controlled by the fully dualizable object assigned to the point.

</div>

<div data-mb-solution="ct-22-27-answer" data-mb-for="ct-22-27">

**Solution 22.27.** An algebra object $A$ in an ordinary monoidal category has multiplication $\mu:A\otimes A\to A$ and unit $\eta:\mathbb 1\to A$. The associativity diagram requires
$$
\mu(\mu\otimes1)=\mu(1\otimes\mu):A\otimes A\otimes A\to A,
$$
and the unit laws require
$$
\mu(\eta\otimes1)=\operatorname{id}_A=\mu(1\otimes\eta)
$$
after identification by the unit constraints.

</div>

<div data-mb-solution="ct-22-28-answer" data-mb-for="ct-22-28">

**Solution 22.28.** Homotopy-coherent associativity is expressed by comparison paths and higher simplices. When the mapping spaces are discrete, two parallel morphisms admit a homotopy exactly when they are equal, and there is no further higher homotopy data. Thus the coherence conditions become strictly commutative ordinary diagrams.

</div>

<div data-mb-solution="ct-22-29-answer" data-mb-for="ct-22-29">

**Solution 22.29.** A strong monoidal functor comes with structure equivalences
$$
F(A)\otimes F(A)\simeq F(A\otimes A),\qquad \mathbb 1_D\simeq F(\mathbb 1_C).
$$
Thus the multiplication of $FA$ is
$$
FA\otimes FA\simeq F(A\otimes A)\xrightarrow{F\mu}FA,
$$
and its unit is
$$
\mathbb 1_D\simeq F\mathbb 1_C\xrightarrow{F\eta}FA.
$$
Coherence of the monoidal functor carries the associativity and unit laws of $A$ over to $FA$.

</div>

## Chapter 23

[Back to the chapter exercises](23_presentable_infinity_categories_and_localizations.md#exercises)

<div data-mb-solution="ct-23-1-answer" data-mb-for="ct-23-1">

**Solution 23.1.** By $\infty$-Yoneda,
$$
\operatorname{Map}_{\mathcal P(C)}(j(x),j(y))\simeq j(y)(x)=\operatorname{Map}_C(x,y).
$$
This equivalence is natural in $x,y$, so $j$ is fully faithful.

</div>

<div data-mb-solution="ct-23-2-answer" data-mb-for="ct-23-2">

**Solution 23.2.** A terminal object $1_{\mathcal P(C)}$ requires, for every $F$, a contractible mapping space $\operatorname{Map}(F,1)$. Taking $1_{\mathcal S}$ pointwise gives the presheaf $c\mapsto1_{\mathcal S}$. The pointwise contractibility of transformations into it makes it terminal.

</div>

<div data-mb-solution="ct-23-3-answer" data-mb-for="ct-23-3">

**Solution 23.3.** For a filtered diagram $F_i$, use Yoneda and pointwise colimits:
$$
\operatorname{Map}(j(c),\operatorname{colim}_iF_i)
\simeq
(\operatorname{colim}_iF_i)(c)
\simeq
\operatorname{colim}_iF_i(c)
\simeq
\operatorname{colim}_i\operatorname{Map}(j(c),F_i).
$$

</div>

<div data-mb-solution="ct-23-4-answer" data-mb-for="ct-23-4">

**Solution 23.4.** Chapter 12 defines compact objects by preservation of filtered colimits on Hom sets. Definition 23.4 replaces those sets with mapping spaces and requires $\operatorname{Map}_C(x,-)$ to preserve filtered colimits.

</div>

<div data-mb-solution="ct-23-5-answer" data-mb-for="ct-23-5">

**Solution 23.5.** The category $\operatorname{Ind}_\kappa(C)$ is the smallest full subcategory of $\mathcal P(C)$ containing all representables $j(c)$ and closed under $\kappa$-filtered colimits, as a full $\infty$-subcategory.

</div>

<div data-mb-solution="ct-23-6-answer" data-mb-for="ct-23-6">

**Solution 23.6.** We have $\mathcal S\simeq\mathcal P(*)$, where $*$ is the terminal small $\infty$-category. Presheaf $\infty$-categories are presentable, so $\mathcal S$ is presentable.

</div>

<div data-mb-solution="ct-23-7-answer" data-mb-for="ct-23-7">

**Solution 23.7.** If $C,D$ are presentable and $F:C\to D$ preserves all small colimits, the adjoint functor theorem for presentable $\infty$-categories makes $F$ a left adjoint, so it has a right adjoint.

</div>

<div data-mb-solution="ct-23-8-answer" data-mb-for="ct-23-8">

**Solution 23.8.** If $X$ is local, then $\eta_X:X\to LX$ is an equivalence. For $LX$, the localization axiom identifies $\eta_{LX}:LX\to L^2X$ with $L\eta_X$ by an equivalence. As $L\eta_X$ is an equivalence, $LX$ is local.

</div>

<div data-mb-solution="ct-23-9-answer" data-mb-for="ct-23-9">

**Solution 23.9.** An object $Z$ is $S$-local if for each $f:A\to B$ in $S$, the map
$$
\operatorname{Map}(B,Z)\to\operatorname{Map}(A,Z)
$$
is an equivalence. Thus $Z$ sees the source and target of $f$ as equivalent under this comparison. Thus $f$ becomes an equivalence when mapping into $Z$.

</div>

<div data-mb-solution="ct-23-10-answer" data-mb-for="ct-23-10">

**Solution 23.10.** Sheafification sends any presheaf $F$ to a sheaf $aF$, and for every sheaf $G$ we have
$$
\operatorname{Map}(aF,G)\simeq\operatorname{Map}(F,G).
$$
The local objects are the sheaves and local equivalences are detected by descent for covers. Thus this is a geometric example of Bousfield localization.

</div>

<div data-mb-solution="ct-23-11-answer" data-mb-for="ct-23-11">

**Solution 23.11.** An $\infty$-topos can be defined as a left exact accessible localization of a presheaf $\infty$-category. Left exact localization is the mechanism for constructing higher sheaf categories from presheaf categories.

</div>

<div data-mb-solution="ct-23-12-answer" data-mb-for="ct-23-12">

**Solution 23.12.** In a stable $\infty$-category, pushout and pullback squares coincide. Fibers can be expressed using cofibers and loops, and looping is inverse to suspension. Thus preservation of finite colimits and of the zero object controls preservation of finite limits.

</div>

<div data-mb-solution="ct-23-13-answer" data-mb-for="ct-23-13">

**Solution 23.13.** The objects of $\operatorname{Pr}^L$ are presentable $\infty$-categories, and its morphisms are functors preserving small colimits, equivalently left adjoints. The category $\operatorname{Pr}^R$ has the same objects and has right adjoints as its morphisms.

</div>

<div data-mb-solution="ct-23-14-answer" data-mb-for="ct-23-14">

**Solution 23.14.** The equivalence $(\operatorname{Pr}^L)^{op}\simeq\operatorname{Pr}^R$ sends a left adjoint $F:C\to D$ to its right adjoint $G:D\to C$, reversing the direction to obtain a morphism in $\operatorname{Pr}^R$. This construction is reversible in a homotopy-coherent sense.

</div>

<div data-mb-solution="ct-23-15-answer" data-mb-for="ct-23-15">

**Solution 23.15.** The tensor product $C\otimes D$ is characterized by the universal property
$$
\operatorname{Fun}^L(C\otimes D,E)
\simeq
\operatorname{Fun}^{L,L}(C\times D,E),
$$
where the right-hand side consists of functors of two variables that preserve colimits separately.

</div>

<div data-mb-solution="ct-23-16-answer" data-mb-for="ct-23-16">

**Solution 23.16.** If tensor preserves colimits separately, one can construct free algebras, modules, and geometric realizations of bar constructions in the presentable setting, with relative tensor products compatible with colimits. This is the basic existence hypothesis for module $\infty$-categories and relative tensor products in Chapter 22.

</div>

<div data-mb-solution="ct-23-17-answer" data-mb-for="ct-23-17">

**Solution 23.17.** By definition, a $L$-equivalence is a morphism whose image $Lf$ is an equivalence. If $f:X\to Y$ is already an equivalence, take an inverse $g:Y\to X$ and homotopies $gf\simeq\operatorname{id}_X$ and $fg\simeq\operatorname{id}_Y$. The functor $L$ preserves composition, units, and equivalences, so $Lg$ is inverse to $Lf$, with
$$
Lg\,Lf\simeq L(gf)\simeq\operatorname{id}_{LX},\qquad
Lf\,Lg\simeq L(fg)\simeq\operatorname{id}_{LY}.
$$
Thus $Lf$ is an equivalence, which makes $f$ an $L$-equivalence.

</div>

<div data-mb-solution="ct-23-18-answer" data-mb-for="ct-23-18">

**Solution 23.18.** For the localization generated by $S$, the local objects are exactly the $S$-local objects. Proposition 23.27 shows that $f:X\to Y$ is sent to an equivalence by $L$ exactly when for every $S$-local object $Z$ the map
$$
\operatorname{Map}(Y,Z)\to\operatorname{Map}(X,Z)
$$
is an equivalence. Thus the local objects jointly detect local equivalences.

</div>

<div data-mb-solution="ct-23-19-answer" data-mb-for="ct-23-19">

**Solution 23.19.** If $A,B$ is local, then for every $X$,
$$
\operatorname{Map}(X,A\times B)\simeq\operatorname{Map}(X,A)\times\operatorname{Map}(X,B).
$$
Replace $X$ by $LX$ and use locality of $A,B$ to obtain
$$
\operatorname{Map}(X,A\times B)\simeq\operatorname{Map}(LX,A\times B),
$$
Thus $A\times B$ is local.

</div>

## Chapter 24

[Back to the chapter exercises](24_profunctors_cauchy_completion_and_correspondences.md#exercises)

<div data-mb-solution="ct-24-1-answer" data-mb-for="ct-24-1">

**Solution 24.1.** For $F:\mathcal C\to\mathcal D$,
$$
F_*(c,d)=\mathcal D(Fc,d),\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

</div>

<div data-mb-solution="ct-24-2-answer" data-mb-for="ct-24-2">

**Solution 24.2.** If $P:\mathcal C\nrightarrow\mathcal D$ and $Q:\mathcal D\nrightarrow\mathcal E$, then
$$
(Q\circ P)(c,e)=\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
$$

</div>

<div data-mb-solution="ct-24-3-answer" data-mb-for="ct-24-3">

**Solution 24.3.** Evaluating at $(c,d)$ gives
$$
(\operatorname{id}_{\mathcal D}\circ P)(c,d)
=
\int^{d'}P(c,d')\times\mathcal D(d',d)
\cong P(c,d)
$$
by co-Yoneda.

</div>

<div data-mb-solution="ct-24-4-answer" data-mb-for="ct-24-4">

**Solution 24.4.** The counit
$$
\int^{c}\mathcal D(d,Fc)\times\mathcal D(Fc,d')\to\mathcal D(d,d')
$$
sends a pair of morphisms $d\to Fc$ and $Fc\to d'$ to their composite in $\mathcal D$.

</div>

<div data-mb-solution="ct-24-5-answer" data-mb-for="ct-24-5">

**Solution 24.5.** Take $d=\{0,2\}$ and let $j:d\hookrightarrow c$ be the inclusion. Let $p:c\to d$ be the map obtained from $e$ by corestricting to $d$. Then $jp=e$ and $pj=\operatorname{id}_d$. Given $f$ satisfying $fe=f$, take $f\circ j:d\to Y$. In the other direction, send $g:d\to Y$ to $g\circ p$, which satisfies $(gp)e=gp$. The two formulas are inverse and compatible with postcomposition along $Y\to Y'$.

</div>

<div data-mb-solution="ct-24-6-answer" data-mb-for="ct-24-6">

**Solution 24.6.** If $u:(X,e)\to(Y,f)$ and $v:(Y,f)\to(Z,g)$, then
$$
vu=gvu=vfu=vue,
$$
so the composite satisfies the Karoubi morphism condition.

</div>

<div data-mb-solution="ct-24-7-answer" data-mb-for="ct-24-7">

**Solution 24.7.** If $\mathcal C$ is already idempotent complete, for each $(X,e)$ the idempotent $e$ splits in $\mathcal C$ with an object $Y$. Thus $(X,e)$ is isomorphic to $(Y,\operatorname{id}_Y)$ in the image of the embedding. Hence $\mathcal C\to\operatorname{Kar}(\mathcal C)$ is essentially surjective and fully faithful.

</div>

<div data-mb-solution="ct-24-8-answer" data-mb-for="ct-24-8">

**Solution 24.8.** An ordinary colimit is the weighted colimit with constant singleton weight $1:\mathcal J^{op}\to\mathbf{Set}$:
$$
\operatorname{colim}_{j}D(j)\cong\int^{j}1\times D(j).
$$

</div>

<div data-mb-solution="ct-24-9-answer" data-mb-for="ct-24-9">

**Solution 24.9.** An ordinary profunctor takes values in sets and records a set of generalized morphisms. An $\infty$-correspondence takes values in spaces, giving spaces of generalized morphisms with their higher homotopy.

</div>

<div data-mb-solution="ct-24-10-answer" data-mb-for="ct-24-10">

**Solution 24.10.** Composition of profunctors uses a coend to balance over the middle category. In Morita theory, bimodule composition uses the relative tensor product $M\otimes_BN$ to balance the actions of the middle algebra $B$. This is the higher-algebra version of the former construction in a linear, derived, or spectrum-valued setting.

</div>

<div data-mb-solution="ct-24-11-answer" data-mb-for="ct-24-11">

**Solution 24.11.** If $P(c,d)\cong\mathcal D(Fc,d)$ and $P(c,d)\cong\mathcal C(c,Gd)$, combine them to obtain the natural isomorphism
$$
\mathcal D(Fc,d)\cong\mathcal C(c,Gd).
$$
This is the Hom-set definition of the adjunction $F\dashv G$.

</div>

<div data-mb-solution="ct-24-12-answer" data-mb-for="ct-24-12">

**Solution 24.12.** A discrete category has no nonidentity morphisms, so the balancing relation of the coend makes no additional identifications. Thus
$$
(Q\circ P)(c,e)=\coprod_d P(c,d)\times Q(d,e).
$$
If each set has at most one element, this set is nonempty exactly when there exists $d$ with $cPd$ and $dQe$. This is relational composition.

</div>

<div data-mb-solution="ct-24-13-answer" data-mb-for="ct-24-13">

**Solution 24.13.** The unit of the profunctor adjunction at $(c,c')$ is
$$
\mathcal C(c,c')\to\mathcal D(Fc,Fc').
$$
It is an isomorphism if and only if all these Hom maps are bijections, which says that $F$ is fully faithful.

</div>

## Chapter 25

[Return to the exercises](25_enriched_profunctors_equipments_and_base_change.md#exercises)

<div data-mb-solution="ct-25-1-answer" data-mb-for="ct-25-1">

**Solution 25.1.** A $\mathcal V$-profunctor $M:\mathcal A\nrightarrow\mathcal B$ is an enriched functor
$$
M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
$$

</div>

<div data-mb-solution="ct-25-2-answer" data-mb-for="ct-25-2">

**Solution 25.2.** When $\mathcal V=\mathbf{Ab}$, the categories $\mathcal A,\mathcal B$ are preadditive. A profunctor assigns an abelian group $M(a,b)$ to each pair of objects, with bilinear left and right actions of morphisms.

</div>

<div data-mb-solution="ct-25-3-answer" data-mb-for="ct-25-3">

**Solution 25.3.** Given $M:\mathcal A\nrightarrow\mathcal B$ and $N:\mathcal B\nrightarrow\mathcal C$, their composite is
$$
(N\circ M)(a,c)=\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
$$

</div>

<div data-mb-solution="ct-25-4-answer" data-mb-for="ct-25-4">

**Solution 25.4.** The right unit is given by
$$
\int^{b'}M(a,b')\otimes\mathcal B(b',b)\cong M(a,b),
$$
This is enriched co-Yoneda.

</div>

<div data-mb-solution="ct-25-5-answer" data-mb-for="ct-25-5">

**Solution 25.5.** In an equipment, the companion of a vertical morphism $f:A\to B$ is the horizontal morphism $f_*:A\nrightarrow B$ in the same direction. Its conjoint is the horizontal morphism $f^*:B\nrightarrow A$ in the opposite direction. The unit and counit cells satisfy the triangle identities.

</div>

<div data-mb-solution="ct-25-6-answer" data-mb-for="ct-25-6">

**Solution 25.6.** For an enriched functor $F:\mathcal A\to\mathcal B$,
$$
F_*(a,b)=\mathcal B(Fa,b),\qquad
F^*(b,a)=\mathcal B(b,Fa).
$$

</div>

<div data-mb-solution="ct-25-7-answer" data-mb-for="ct-25-7">

**Solution 25.7.** In $\mathbf{Prof}$, horizontal morphisms are bifunctors. A double cell with vertical functors is precisely a natural transformation $M(a,b)\to N(fa,gb)$ compatible with the given boundary.

</div>

<div data-mb-solution="ct-25-8-answer" data-mb-for="ct-25-8">

**Solution 25.8.** The Beck–Chevalley condition states that pushing forward or forming a dependent sum before pulling back gives a result isomorphic to pulling back before pushing forward or forming the dependent sum. It expresses compatibility with base change.

</div>

<div data-mb-solution="ct-25-9-answer" data-mb-for="ct-25-9">

**Solution 25.9.** For $p:E\to X$, pulling back then taking the dependent sum gives $X'\times_XE$, and taking the sum then pulling back gives $Y'\times_YE$. Compose the unit $e\mapsto(p(e),e)$, the pullback identification $g'^*f^*\cong f'^*g^*$, and the counit to get $((y',x),e)\mapsto(y',e)$. In the source $x=p(e)$, and in the target $g(y')=fp(e)$. Restoring $p(e)$ gives the natural inverse.

</div>

<div data-mb-solution="ct-25-10-answer" data-mb-for="ct-25-10">

**Solution 25.10.** For a pseudofunctor $\mathcal F:B^{op}\to\mathbf{Cat}$, the Grothendieck construction has objects $(b,x)$ with $x\in\mathcal F(b)$. A morphism $(b,x)\to(c,y)$ consists of $\alpha:b\to c$ and $x\to\alpha^*y$.

</div>

<div data-mb-solution="ct-25-11-answer" data-mb-for="ct-25-11">

**Solution 25.11.** Given a fibration $p:E\to B$ and an arrow $\alpha:b\to c$, choose a Cartesian lift $\alpha^*y\to y$ for $y\in E_c$. Such choices give the reindexing functor $\alpha^*:E_c\to E_b$ on objects and morphisms.

</div>

<div data-mb-solution="ct-25-12-answer" data-mb-for="ct-25-12">

**Solution 25.12.** An indexed category is an ordinary pseudofunctor $B^{op}\to\mathbf{Cat}$. A Cartesian fibration is the $\infty$-categorical version, encoding $S^{op}\to\mathcal{Cat}_\infty$. Straightening and the Grothendieck construction give the respective correspondences.

</div>

<div data-mb-solution="ct-25-13-answer" data-mb-for="ct-25-13">

**Solution 25.13.** A bicategory has objects, 1-morphisms, and 2-morphisms. An equipment also distinguishes vertical and horizontal morphisms and requires companions and conjoints for vertical morphisms, so it can express base-change squares.

</div>

<div data-mb-solution="ct-25-14-answer" data-mb-for="ct-25-14">

**Solution 25.14.** Morita theory has structure-preserving maps between algebras and bimodules as generalized maps. Composition of bimodules uses the relative tensor product. An equipment or $(\infty,2)$-equipment records both directions as well as double cells and Beck–Chevalley coherence.

</div>

<div data-mb-solution="ct-25-15-answer" data-mb-for="ct-25-15">

**Solution 25.15.** Given $L\dashv R$ and $L'\dashv R'$, the right mate of a natural transformation $\alpha:LA\to BL'$ is the composite
$$
A R'\xrightarrow{\eta}R L A R'\xrightarrow{R\alpha R'}R B L'R'\xrightarrow{R B\varepsilon'}R B.
$$
Here $\eta$ is the unit of $L\dashv R$ and $\varepsilon'$ the counit of $L'\dashv R'$.

</div>

<div data-mb-solution="ct-25-16-answer" data-mb-for="ct-25-16">

**Solution 25.16.** At $(a,b)$, applying co-Yoneda twice reduces $v^*G_*u_*$ to $\mathcal B'(Gu(a),v(b))$. Hence the component of the double cell is
$$
\mathcal B(Fa,b)\longrightarrow\mathcal B'(Gu(a),v(b)),\qquad s\longmapsto v(s)\circ\alpha_a.
$$
In a strictly commuting square, $\alpha_a$ is the identity. To take the two-sided mate, first compose on the right with $u^*$ and then apply $u_*u^*\to\operatorname{id}_{\mathcal A'}$. At $(a',b)$ it is
$$
\int^{a\in\mathcal A}\mathcal A'(a',u(a))\times\mathcal B(Fa,b)
\longrightarrow \mathcal B'(Ga',v(b)),\qquad
[r,s]\longmapsto v(s)\circ\alpha_a\circ G(r).
$$
The morphism $G(r)$ goes from $Ga'$ to $Gu(a)$, the middle morphism $\alpha_a$ continues to $vF(a)$, and the last morphism goes to $v(b)$. Naturality of $\alpha$ ensures that this formula respects the coend's balancing relations. Take $\mathcal A=\mathcal B=\mathcal B'=\mathbf1$ and let $\mathcal A'=\{a_0,a_1\}$ be discrete, with $u(*)=a_0$. The double cell has just one component, a map between singletons. The two-sided mate at $(a_1,*)$ is a map from the empty set to a singleton because $\mathcal A'(a_1,a_0)=\varnothing$.

</div>

<div data-mb-solution="ct-25-17-answer" data-mb-for="ct-25-17">

**Solution 25.17.** The Beck–Chevalley comparison identifies the two composites of reindexing and pushforward along a square. For two adjacent squares, the outer comparison is obtained by composing the two smaller comparisons after whiskering. Hence if both are isomorphisms, so is the outer one. Thus exact squares are closed under pasting.

</div>

## Chapter 26

[Return to the exercises](26_compact_generation_brown_representability_and_bousfield_localization.md#exercises)

<div data-mb-solution="ct-26-1-answer" data-mb-for="ct-26-1">

**Solution 26.1.** In an $\infty$-category $C$ with filtered colimits, $K$ is compact if $\operatorname{Map}_C(K,-)$ preserves filtered colimits. In the stable case, one can equivalently use the mapping-spectrum functor.

</div>

<div data-mb-solution="ct-26-2-answer" data-mb-for="ct-26-2">

**Solution 26.2.** A spectrum $X$ is zero if all groups $\pi_nX\cong\pi_0\operatorname{Map}_{\mathbf{Sp}}(\Sigma^n\mathbb S,X)$ vanish, in which case $X\simeq0$. Thus $\mathbb S$ and its suspensions detect zero objects and generate $\mathbf{Sp}$.

</div>

<div data-mb-solution="ct-26-3-answer" data-mb-for="ct-26-3">

**Solution 26.3.** In $D(R)$,
$$
\operatorname{Map}_{D(R)}(R,\Sigma^nX)
$$
computes the $n$th homology or cohomology object of $X$. If all these objects vanish, the complex is zero. Hence $R$ generates $D(R)$.

</div>

<div data-mb-solution="ct-26-4-answer" data-mb-for="ct-26-4">

**Solution 26.4.** For a stable category $C$, a localizing subcategory $L\subseteq C$ is a stable full subcategory closed under all small coproducts that exist in $C$. Stability means it contains a zero object and is closed under finite limits, finite colimits, fibers, cofibers, suspensions, and loops. Thus for a cofiber sequence $X\to Y\to Z$ with $X,Y\in L$, also $Z\in L$. Requiring the coproduct $\coprod_iX_i$ of any small family $\{X_i\}\subseteq L$ to remain in $L$ gives the closure properties of a localization kernel.

</div>

<div data-mb-solution="ct-26-5-answer" data-mb-for="ct-26-5">

**Solution 26.5.** The Verdier quotient $q:C\to C/L$ sends the objects of $L$ to zero, and every exact functor $C\to D$ sending $L$ to zero factors uniquely through $C/L$ in the sense of the localization property.

</div>

<div data-mb-solution="ct-26-6-answer" data-mb-for="ct-26-6">

**Solution 26.6.** A Verdier quotient of triangulated categories records the homotopy category and its triangles. The quotient of stable $\infty$-categories retains mapping spaces and spectra and induces the triangulated Verdier quotient on homotopy categories.

</div>

<div data-mb-solution="ct-26-7-answer" data-mb-for="ct-26-7">

**Solution 26.7.** By Theorem 26.10, if $C$ is a compactly generated stable presentable $\infty$-category and $H:C^{op}\to\mathbf{Sp}$ sends cofiber sequences to fiber sequences and small coproducts to products, then there exists $X\in C$ with $H\simeq\operatorname{Map}^{\operatorname{Sp}}_C(-,X)$.

</div>

<div data-mb-solution="ct-26-8-answer" data-mb-for="ct-26-8">

**Solution 26.8.** An exact functor of stable presentable categories that preserves small coproducts preserves all small colimits, since small coproducts and finite colimits generate them. The adjoint functor theorem for presentable categories then gives a right adjoint.

</div>

<div data-mb-solution="ct-26-9-answer" data-mb-for="ct-26-9">

**Solution 26.9.** An object $X$ is $L$-acyclic if $LX\simeq0$. An object $Y$ is $L$-local if the unit $Y\to LY$ is an equivalence.

</div>

<div data-mb-solution="ct-26-10-answer" data-mb-for="ct-26-10">

**Solution 26.10.** Write $q:C\to C_L$ for the left adjoint to the inclusion of the local category. If each $X_i$ is acyclic, then
$$
q(\coprod_iX_i)\simeq\coprod_i^{C_L}q(X_i)\simeq0.
$$
Here $q$ preserves small coproducts and the coproduct on the right is taken in the local category. Hence $\coprod_iX_i$ in the original category is acyclic.

</div>

<div data-mb-solution="ct-26-11-answer" data-mb-for="ct-26-11">

**Solution 26.11.** Put $A_X=\operatorname{fib}(X\to LX)$. In a stable category a fiber sequence is also a cofiber sequence, giving $A_X\to X\to LX$. After applying $L$ the map $LX\to L^2X$ is an equivalence, so $LA_X=0$.

</div>

<div data-mb-solution="ct-26-12-answer" data-mb-for="ct-26-12">

**Solution 26.12.** A smashing localization is a Bousfield localization of the form $LX\simeq E\otimes X$. For spectra write $LX\simeq E\wedge X$.

</div>

<div data-mb-solution="ct-26-13-answer" data-mb-for="ct-26-13">

**Solution 26.13.** If $L\simeq E\otimes-$, then for every diagram $X_i$,
$$
L(\operatorname{colim}_iX_i)\simeq
E\otimes\operatorname{colim}_iX_i.
$$
In a closed monoidal stable presentable category, $E\otimes-$ is left adjoint to the internal Hom $[E,-]$, so it preserves all small colimits. Thus
$$
E\otimes\operatorname{colim}_iX_i
\simeq\operatorname{colim}_i(E\otimes X_i)
\simeq\operatorname{colim}_iLX_i.
$$
In particular, smashing localizations preserve small coproducts.

</div>

<div data-mb-solution="ct-26-14-answer" data-mb-for="ct-26-14">

**Solution 26.14.** The two axes of $R$ meet at the origin. The virtual rank of a perfect complex is locally constant and therefore has the same value on both axes. After inverting $s=x+y$, we have $e=x/s$ with $e^2=e$, taking value $1$ on the branch $y=0$ and $0$ on the branch $x=0$. The projective module $eR[1/s]$ is thus a compact direct summand of $qR$ with virtual rank pair $(1,0)$. The localization of every original perfect object still has equal virtual ranks on the two branches, so this summand has no representative in the small quotient. The idempotent completion in Theorem 26.20 adds the splitting of $e$.

</div>

<div data-mb-solution="ct-26-15-answer" data-mb-for="ct-26-15">

**Solution 26.15.** Suppose $\operatorname{cofib}(f)$ is $L$-acyclic. To the cofiber sequence
$$
X\to Y\to\operatorname{cofib}(f)
$$
apply $L$ to obtain
$$
LX\to LY\to0.
$$
In a stable category, vanishing of the cofiber is equivalent to the first map being an equivalence. Hence $Lf$ is an equivalence.

</div>

<div data-mb-solution="ct-26-16-answer" data-mb-for="ct-26-16">

**Solution 26.16.** The third term of $A_X\to X\to LX$ is the value of the localization functor $L$. Idempotence of localization makes $LX\to L^2X$ an equivalence. Thus $LX$ is local by definition.

</div>

<div data-mb-solution="ct-26-17-answer" data-mb-for="ct-26-17">

**Solution 26.17.** Rationalization is $L(X)=H\mathbb Q\wedge X$. Thus $X$ is $L$-acyclic if and only if
$$
H\mathbb Q\wedge X\simeq0.
$$
A morphism $f$ is a rational equivalence if and only if $H\mathbb Q\wedge\operatorname{cofib}(f)\simeq0$.

</div>

## Chapter 27

[Return to the exercises](27_dg_categories_enhancements_and_derived_morita_theory.md#exercises)

<div data-mb-solution="ct-27-1-answer" data-mb-for="ct-27-1">

**Solution 27.1.** A small dg category is a $\operatorname{Ch}(k)$-enriched category. It has a set of objects, Hom complexes $\mathcal A(x,y)$, composition by chain maps
$$
\mathcal A(y,z)\otimes\mathcal A(x,y)\to\mathcal A(x,z)
$$
and units $k\to\mathcal A(x,x)$ satisfying associativity and the unit laws.

</div>

<div data-mb-solution="ct-27-2-answer" data-mb-for="ct-27-2">

**Solution 27.2.** Composition of Hom complexes is a chain map, so composites of cycles are cycles and composing a boundary with a cycle gives a boundary. Composition thus descends to $H^0$. Applying $H^0$ to the chain-level associative and unit laws gives the ordinary category axioms.

</div>

<div data-mb-solution="ct-27-3-answer" data-mb-for="ct-27-3">

**Solution 27.3.** A dg functor consists of a function on objects and chain maps $\mathcal A(x,y)\to\mathcal B(Fx,Fy)$ on Hom complexes compatible with units and composition. A quasi-equivalence requires the Hom chain maps to be quasi-isomorphisms and $H^0(F)$ to be essentially surjective.

</div>

<div data-mb-solution="ct-27-4-answer" data-mb-for="ct-27-4">

**Solution 27.4.** Quasi-isomorphisms on Hom complexes induce isomorphisms of Hom sets on $H^0$, so $H^0(F)$ is fully faithful. Essential surjectivity is the second condition for a quasi-equivalence, so $H^0(F)$ is an equivalence of categories.

</div>

<div data-mb-solution="ct-27-5-answer" data-mb-for="ct-27-5">

**Solution 27.5.** A right dg module is a dg functor $M:\mathcal A^{op}\to\operatorname{Ch}(k)$. The representable module is
$$
h_a=\mathcal A(-,a).
$$

</div>

<div data-mb-solution="ct-27-6-answer" data-mb-for="ct-27-6">

**Solution 27.6.** For a test complex $Q$, a chain map from $Q$ to $\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,M)$ corresponds to an enriched natural family $Q\otimes h_a(b)\to M(b)$. At $b=a$, restrict along the unit $k\to\mathcal A(a,a)$ to get $Q\to M(a)$. Conversely, the right module action gives
$$
Q\otimes\mathcal A(b,a)\longrightarrow M(a)\otimes\mathcal A(b,a)\longrightarrow M(b)
$$
and recovers the family of morphisms. The unit law and enriched naturality make the operations inverse, giving the isomorphism of complexes $\underline{\operatorname{Hom}}(h_a,M)\cong M(a)$.

</div>

<div data-mb-solution="ct-27-7-answer" data-mb-for="ct-27-7">

**Solution 27.7.** In the derived category, dg Yoneda gives
$$
\operatorname{Map}_{D(\mathcal A)}(h_a,M)\simeq\operatorname{Map}_{D(k)}(k,M(a)).
$$
Derived colimits of modules are computed pointwise, and $k$ is compact in $D(k)$. Applying these observations to a filtered diagram shows that $\operatorname{Map}_{D(\mathcal A)}(h_a,-)$ preserves its colimit. Thus $h_a$ is compact.

</div>

<div data-mb-solution="ct-27-8-answer" data-mb-for="ct-27-8">

**Solution 27.8.** Perfect modules form the smallest stable idempotent-complete full subcategory of $D(\mathcal A)$ generated by the representables $h_a$. Equivalently, they are the compact objects constructed by finite cones, suspensions, finite direct sums, and retracts.

</div>

<div data-mb-solution="ct-27-9-answer" data-mb-for="ct-27-9">

**Solution 27.9.** A dg category is pretriangulated if its representable modules are closed under finite stable operations in $D(\mathcal A)$. As a result, $H^0(\mathcal A)$ inherits a triangulated structure from the derived category of dg modules.

</div>

<div data-mb-solution="ct-27-10-answer" data-mb-for="ct-27-10">

**Solution 27.10.** A dg enhancement of a triangulated category specifies $H^0(\mathcal A)\simeq T$. For a stable $\infty$-category it specifies $N_{\operatorname{dg}}(\mathcal A)\simeq C$. The latter retains the higher data of mapping spaces or spectra along with $H^0$.

</div>

<div data-mb-solution="ct-27-11-answer" data-mb-for="ct-27-11">

**Solution 27.11.** A dg functor $F:\mathcal A\to\mathcal B$ is a Morita equivalence if the restriction functor
$$
F^*:D(\mathcal B)\to D(\mathcal A)
$$
is an equivalence of stable $\infty$-categories.

</div>

<div data-mb-solution="ct-27-12-answer" data-mb-for="ct-27-12">

**Solution 27.12.** Let $F$ be a quasi-equivalence. Derived extension $F_!$ sends $h_a$ to $h_{Fa}$, while $F^*$ restricts objectwise. On $h_a$ the unit comes from the quasi-isomorphisms on Hom complexes induced by $F$, so it is an equivalence. Both $F_!$ and $F^*$ preserve colimits and the representables generate the derived module category, so the unit is an equivalence everywhere. Essential surjectivity of $H^0(F)$ means that testing equivalences at all $Fa$ suffices to test them at all objects of $\mathcal B$. Thus $F^*$ is conservative. By the triangle identities the counit becomes an equivalence after $F^*$, so the counit is also an equivalence.

</div>

<div data-mb-solution="ct-27-13-answer" data-mb-for="ct-27-13">

**Solution 27.13.** An $\mathcal A$–$\mathcal B$ dg bimodule is a dg functor
$$
M:\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k).
$$
It can also be viewed as a chain-complex-valued profunctor from $\mathcal A$ to $\mathcal B$.

</div>

<div data-mb-solution="ct-27-14-answer" data-mb-for="ct-27-14">

**Solution 27.14.** The identity bimodule is $\mathcal A(-,-)$. For a right module $M$, evaluate at $a$ with the left module $\mathcal A(a,-)$ to compute
$$
M\otimes_{\mathcal A}^{\mathbb L}\mathcal A(a,-)\simeq M(a).
$$
This is derived enriched co-Yoneda. The left module version uses the right representable module $\mathcal A(-,a)$.

</div>

<div data-mb-solution="ct-27-15-answer" data-mb-for="ct-27-15">

**Solution 27.15.** The equivalence $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$ identifies the compact objects of the large derived module category with the objects generated from representables under finite stable operations and retracts. The small category of perfect modules therefore controls $D(\mathcal A)$ in Morita theory.

</div>

<div data-mb-solution="ct-27-16-answer" data-mb-for="ct-27-16">

**Solution 27.16.** Regard the $k$-algebra $A$ as a one-object dg category with identity bimodule $A$. Over a general commutative base ring $k$, use the derived enveloping algebra to obtain
$$
HH(A/k)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes_k^{\mathbb L}A}A.
$$
If $A$ is flat over $k$, use $A^{op}\otimes_k A$ as the enveloping algebra itself.

</div>

<div data-mb-solution="ct-27-17-answer" data-mb-for="ct-27-17">

**Solution 27.17.** Take $M=h_b$ in dg Yoneda to obtain the following isomorphism of complexes.
$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b)\cong h_b(a)=\mathcal A(a,b).
$$
The isomorphism is natural in $a,b$ and compatible with composition, proving full faithfulness of dg Yoneda on Hom complexes.

</div>

<div data-mb-solution="ct-27-18-answer" data-mb-for="ct-27-18">

**Solution 27.18.** The only Hom complex $A=\mathcal A(*,*)$ of a one-object dg category has multiplication $A\otimes A\to A$ from composition and unit $k\to A$, satisfying the dg algebra axioms. Conversely, a dg algebra $A$ defines a one-object dg category with Hom complex $A$ and composition given by multiplication.

</div>

<div data-mb-solution="ct-27-19-answer" data-mb-for="ct-27-19">

**Solution 27.19.** If the Hom complexes are concentrated in degree $0$, the maps on Homs of a dg functor are degree $0$ homomorphisms of $k$-modules preserving composition and units. Thus the dg functor is precisely a $k$-linear functor between ordinary $k$-linear categories.

</div>

## Chapter 28

[Return to the exercises](28_six_functor_formalism_base_change_and_projection_formula.md#exercises)

<div data-mb-solution="ct-28-1-answer" data-mb-for="ct-28-1">

**Solution 28.1.** A stable coefficient system is a contravariant functor on a base $\mathcal B$ with finite pullbacks,
$$
\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}}).
$$
sending $X$ to a stable closed monoidal presentable $\infty$-category $\mathcal D(X)$ and $f:X\to Y$ to the pullback functor $f^*:\mathcal D(Y)\to\mathcal D(X)$.

</div>

<div data-mb-solution="ct-28-2-answer" data-mb-for="ct-28-2">

**Solution 28.2.** The adjoint functor theorem for presentable $\infty$-categories says that a small-colimit-preserving functor between presentable $\infty$-categories is a left adjoint. Thus $f^*$ has a right adjoint $f_*$ when it preserves small colimits.

</div>

<div data-mb-solution="ct-28-3-answer" data-mb-for="ct-28-3">

**Solution 28.3.** The six operations are
$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes_X-,\quad \underline{\operatorname{Hom}}_X(-,-).
$$

</div>

<div data-mb-solution="ct-28-4-answer" data-mb-for="ct-28-4">

**Solution 28.4.** A strong symmetric monoidal functor includes structural equivalences
$$
f^*\mathbb 1_Y\simeq\mathbb 1_X,\qquad
f^*(A\otimes_YB)\simeq f^*A\otimes_Xf^*B,
$$
satisfying unit, associativity, and symmetry coherence.

</div>

<div data-mb-solution="ct-28-5-answer" data-mb-for="ct-28-5">

**Solution 28.5.** For a Cartesian square, first use the unit
$$
g^*f_*\to f'_*f'^*g^*f_*,
$$
Then apply $f'^*g^*\simeq g'^*f^*$ and the counit $f^*f_*\to\operatorname{id}$ to obtain
$$
g^*f_*\to f'_*g'^*.
$$

</div>

<div data-mb-solution="ct-28-6-answer" data-mb-for="ct-28-6">

**Solution 28.6.** The right adjoint of $g^*f_!$ is $f^!g_*$ and that of $f'_!g'^*$ is $g'_*f'^!$. Taking the right mate of the given exceptional comparison gives
$$
g'_*f'^!\longrightarrow f^!g_*.
$$
The direction reverses because for test objects $A,B$, the comparison first induces a precomposition map from $\operatorname{Map}(f'_!g'^*A,B)$ to $\operatorname{Map}(g^*f_!A,B)$. Then transpose along the two adjunctions.

</div>

<div data-mb-solution="ct-28-7-answer" data-mb-for="ct-28-7">

**Solution 28.7.** The projection formula is the natural equivalence
$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB.
$$
For the ordinary pushforward version, replace $f_!$ by $f_*$.

</div>

<div data-mb-solution="ct-28-8-answer" data-mb-for="ct-28-8">

**Solution 28.8.** The $\mathcal D(Y)$-linearity condition says that $f_!$ is compatible with the $\mathcal D(Y)$-action, yielding
$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB.
$$
This is the projection formula.

</div>

<div data-mb-solution="ct-28-9-answer" data-mb-for="ct-28-9">

**Solution 28.9.** For $f:X\to Y$ and $g:Y\to Z$,
$$
(gf)_!(A\otimes f^*g^*C)
\simeq g_!f_!(A\otimes f^*g^*C)
\simeq g_!(f_!A\otimes g^*C)
\simeq g_!f_!A\otimes C.
$$
The final term is $(gf)_!A\otimes C$.

</div>

<div data-mb-solution="ct-28-10-answer" data-mb-for="ct-28-10">

**Solution 28.10.** When both $f,f'$ are proper, identify the pushforwards via $f_!\simeq f_*$ and $f'_!\simeq f'_*$. If these identifications carry the exceptional comparison
$$
g^*f_!\longrightarrow f'_!g'^*
$$
to the ordinary comparison
$$
g^*f_*\longrightarrow f'_*g'^*,
$$
then invertibility of the former implies invertibility of the latter.

</div>

<div data-mb-solution="ct-28-11-answer" data-mb-for="ct-28-11">

**Solution 28.11.** For $j:U\hookrightarrow X$ and the closed complement $i:Z\hookrightarrow X$, recollement gives
$$
j_!j^*K\to K\to i_*i^*K
$$
and
$$
i_*i^!K\to K\to j_*j^*K.
$$

</div>

<div data-mb-solution="ct-28-12-answer" data-mb-for="ct-28-12">

**Solution 28.12.** If $j^*K=0$ and $i^*K=0$, the first recollement cofiber sequence vanishes at both ends,
$$
0\to K\to0.
$$
Stability implies $K=0$. Thus $j^*$ and $i^*$ are jointly conservative.

</div>

<div data-mb-solution="ct-28-13-answer" data-mb-for="ct-28-13">

**Solution 28.13.** For $p_X:X\to *$, the dualizing object is
$$
\omega_X=p_X^!\mathbb 1_*.
$$
The Verdier duality functor is
$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X).
$$

</div>

<div data-mb-solution="ct-28-14-answer" data-mb-for="ct-28-14">

**Solution 28.14.** If $K$ is dualizable, then the internal Hom satisfies
$$
\underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM.
$$
Set $M=\omega_X$ to obtain
$$
\mathbb D_X(K)\simeq K^\vee\otimes_X\omega_X.
$$

</div>

<div data-mb-solution="ct-28-15-answer" data-mb-for="ct-28-15">

**Solution 28.15.** The ordinary right-pushforward comparison $g^*f_*\to f'_*g'^*$ is the right mate of the square comparing compositions of pullbacks. For every $B\in\mathcal D(Y')$, apply $\operatorname{Map}_{Y'}(B,-)$ and use $f'^*\dashv f'_*$, giving the test map
$$
\operatorname{Map}_{Y'}(B,g^*f_*A)\longrightarrow\operatorname{Map}_{X'}(f'^*B,g'^*A).
$$
It sends $u$ to $f'^*u$ followed by the composition coherence and $g'^*\varepsilon_A$. If the map is an equivalence for every $B$, the ordinary comparison is invertible at $A$. The exceptional pushforward comparison $g^*f_!\to f'_!g'^*$ comes from the particular six-functor formalism.

</div>

<div data-mb-solution="ct-28-16-answer" data-mb-for="ct-28-16">

**Solution 28.16.** For an identity morphism, both $\operatorname{id}^*$ and $\operatorname{id}_!$ are identity functors. The projection formula becomes
$$
A\otimes_X\operatorname{id}^*B=A\otimes_XB\simeq A\otimes_XB=\operatorname{id}_!A\otimes_XB,
$$
so it is the identity isomorphism.

</div>

<div data-mb-solution="ct-28-17-answer" data-mb-for="ct-28-17">

**Solution 28.17.** If $f,g$ are proper, then $f_!\simeq f_*$ and $g_!\simeq g_*$. Composition coherence gives
$$
(gf)_!\simeq g_!f_!,\qquad (gf)_*\simeq g_*f_*.
$$
Substituting proper compatibility yields $(gf)_!\simeq(gf)_*$.

</div>

<div data-mb-solution="ct-28-18-answer" data-mb-for="ct-28-18">

**Solution 28.18.** Recollement gives the cofiber sequence
$$
j_!j^*K\to K\to i_*i^*K.
$$
If $j^*K=0$, its first term vanishes, so it becomes
$$
0\to K\to i_*i^*K.
$$
Stability implies $K\simeq i_*i^*K$.

</div>

## Chapter 29

[Return to the exercises](29_relative_categories_simplicial_localization_and_model_comparisons.md#exercises)

<div data-mb-solution="ct-29-1-answer" data-mb-for="ct-29-1">

**Solution 29.1.** A relative category is a pair $(\mathcal C,W)$ with $\mathcal C$ an ordinary category and $W$ a wide subcategory containing all objects and identities. Its specified weak equivalences are the morphisms of $W$.

</div>

<div data-mb-solution="ct-29-2-answer" data-mb-for="ct-29-2">

**Solution 29.2.** An $\infty$-categorical localization is a functor $N\mathcal C\to\mathcal C[W^{-1}]$ sending $W$ to equivalences. For every $\infty$-category $D$, the functors from $\mathcal C[W^{-1}]$ to $D$ correspond up to equivalence to the functors from $N\mathcal C$ to $D$ sending $W$ to equivalences.

</div>

<div data-mb-solution="ct-29-3-answer" data-mb-for="ct-29-3">

**Solution 29.3.** Write $\ell:N\mathcal C\to L$ and $\ell':N\mathcal C\to L'$ for the localization functors. The universal property gives $u:L\to L'$ and $v:L'\to L$ with $u\ell\simeq\ell'$ and $v\ell'\simeq\ell$. Thus $vu\ell\simeq\ell$ and $uv\ell'\simeq\ell'$. Precomposition with $\ell,\ell'$ is fully faithful in each case, so $vu\simeq\operatorname{id}_L$ and $uv\simeq\operatorname{id}_{L'}$.

</div>

<div data-mb-solution="ct-29-4-answer" data-mb-for="ct-29-4">

**Solution 29.4.** The weak equivalences $W$ are saturated if $f\in W$ precisely when $f$ becomes an isomorphism in the ordinary localization $\mathcal C[W^{-1}]_{\operatorname{ord}}$. Equivalently, $W$ already contains all morphisms forced to be equivalences by localization.

</div>

<div data-mb-solution="ct-29-5-answer" data-mb-for="ct-29-5">

**Solution 29.5.** A simplicial category is a $\mathbf{sSet}$-enriched category, with a set of objects, Hom simplicial sets $\operatorname{Map}_{\mathcal A}(x,y)$, and simplicial composition maps satisfying the enriched category axioms.

</div>

<div data-mb-solution="ct-29-6-answer" data-mb-for="ct-29-6">

**Solution 29.6.** A simplicial functor $F:\mathcal A\to\mathcal B$ is a Dwyer–Kan equivalence if each map of mapping simplicial sets is a weak homotopy equivalence and $\pi_0F:\pi_0\mathcal A\to\pi_0\mathcal B$ is essentially surjective.

</div>

<div data-mb-solution="ct-29-7-answer" data-mb-for="ct-29-7">

**Solution 29.7.** The weak equivalences on mapping simplicial sets give isomorphisms of Hom sets after applying $\pi_0$, so $\pi_0F$ is fully faithful. With essential surjectivity, $\pi_0F$ is an equivalence of categories.

</div>

<div data-mb-solution="ct-29-8-answer" data-mb-for="ct-29-8">

**Solution 29.8.** The underlying $\infty$-category of a model category $\mathcal M$ is the $\infty$-localization of the relative category $(\mathcal M,W_\mathcal M)$,
$$
\mathcal M_\infty=\mathcal M[W_\mathcal M^{-1}].
$$

</div>

<div data-mb-solution="ct-29-9-answer" data-mb-for="ct-29-9">

**Solution 29.9.** The homotopy category records Hom sets at the $\pi_0$ level. Equivalence of $\infty$-categories also compares the higher mapping spaces. A Quillen equivalence compares these spaces through derived mapping spaces on cofibrant and fibrant replacements or through hammock localization.

</div>

<div data-mb-solution="ct-29-10-answer" data-mb-for="ct-29-10">

**Solution 29.10.** Coherent nerve
$$
N_{\operatorname{hc}}:\mathbf{sCat}\to\mathbf{sSet}
$$
It sends simplicial categories to quasi-categories and retains homotopy coherent composition when the Hom simplicial sets are Kan complexes.

</div>

<div data-mb-solution="ct-29-11-answer" data-mb-for="ct-29-11">

**Solution 29.11.** Let $\pi_0\mathcal A$ be the ordinary category obtained by viewing each discrete Hom simplicial set as a set. A simplicially enriched functor into $\mathcal A$ is uniquely determined by an ordinary functor from the $\pi_0$-category of its source to $\pi_0\mathcal A$. In $\mathfrak C[\Delta^n]$ for $i\le j$, the mapping simplicial set is the nerve of the poset of subsets containing the endpoints $i,j$. This poset has least element $\{i,j\}$, so its set of connected components is a singleton. For $i>j$ the mapping simplicial set is empty. Thus $\pi_0\mathfrak C[\Delta^n]=[n]$. An $n$-simplex of the homotopy coherent nerve is exactly an ordinary functor $[n]\to\pi_0\mathcal A$, with faces and degeneracies given by precomposition.

</div>

<div data-mb-solution="ct-29-12-answer" data-mb-for="ct-29-12">

**Solution 29.12.** The simplicial space $X:\Delta^{op}\to\mathcal S$ satisfies the Segal condition if for $n\ge2$,
$$
X_n\simeq X_1\times_{X_0}\cdots\times_{X_0}X_1.
$$
This expresses each $n$-simplex in terms of $n$ composable $1$-morphisms.

</div>

<div data-mb-solution="ct-29-13-answer" data-mb-for="ct-29-13">

**Solution 29.13.** A complete Segal space is a simplicial space satisfying the Segal condition and for which the degeneracy map $X_0\to X_{\operatorname{eq}}$ is an equivalence. Here $X_{\operatorname{eq}}$ is the space of $1$-morphisms invertible in the homotopy category.

</div>

<div data-mb-solution="ct-29-14-answer" data-mb-for="ct-29-14">

**Solution 29.14.** The Rezk nerve sends a relative category to the complete Segal space model, giving a presentation of the full homotopy theory from data specifying weak equivalences.

</div>

<div data-mb-solution="ct-29-15-answer" data-mb-for="ct-29-15">

**Solution 29.15.** If a construction is characterized by the universal property of localization, the object obtained in any model satisfies that same property. Uniqueness of the localization makes the results equivalent.

</div>

<div data-mb-solution="ct-29-16-answer" data-mb-for="ct-29-16">

**Solution 29.16.** If $F:(\mathcal C,W)\to(\mathcal D,V)$ sends $W$ into $V$, then the composite
$$
N\mathcal C\to N\mathcal D\to\mathcal D[V^{-1}]
$$
sends $W$ to equivalences. By the universal property of $\mathcal C[W^{-1}]$ it factors essentially uniquely as
$$
\mathcal C[W^{-1}]\to\mathcal D[V^{-1}].
$$
If two factorizations agree up to equivalence after precomposition to $N\mathcal C$, full faithfulness in the universal property identifies them over that composite. The space of choices is therefore contractible.

</div>

<div data-mb-solution="ct-29-17-answer" data-mb-for="ct-29-17">

**Solution 29.17.** If $W$ consists of all isomorphisms, then every functor $N\mathcal C\to D$ automatically sends $W$ to equivalences. Thus the localization property gives
$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\simeq\operatorname{Fun}(N\mathcal C,D)
$$
for every $D$. By the Yoneda criterion, $\mathcal C[W^{-1}]\simeq N\mathcal C$.

</div>

<div data-mb-solution="ct-29-18-answer" data-mb-for="ct-29-18">

**Solution 29.18.** For a composite $\mathcal A\xrightarrow F\mathcal B\xrightarrow G\mathcal C$, equivalences on homotopy categories satisfy $2$-out-of-$3$. The mapping-space condition also satisfies $2$-out-of-$3$.
To deduce $G$ from $F$ and $GF$, use essential surjectivity of $\pi_0F$ to replace $b,b'\in\mathcal B$ by objects equivalent to some $Fx,Fx'$.
For Kan mapping spaces, precomposition and postcomposition with equivalences induce weak equivalences of mapping spaces. This reduces testing $G$ on $\operatorname{Map}_{\mathcal B}(b,b')$ to testing it on pairs of objects in the image.
Hence Dwyer–Kan equivalences satisfy $2$-out-of-$3$.

</div>

## Chapter 30

[Return to the exercises](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md#exercises)

<div data-mb-solution="ct-30-1-answer" data-mb-for="ct-30-1">

**Solution 30.1.** An exact sequence is a sequence of exact functors $A\to B\to C$ in which $A\to B$ is fully faithful, the composite $A\to C$ is zero, and $\operatorname{Kar}(B/A)\to C$ is an equivalence.

</div>

<div data-mb-solution="ct-30-2-answer" data-mb-for="ct-30-2">

**Solution 30.2.** For an idempotent-complete stable full subcategory $A$ of a small idempotent-complete stable category $B$, the quotient $B\to B/A$ sends $A$ to zero. After idempotent completion, the sequence $A\to B\to\operatorname{Kar}(B/A)$ satisfies the three conditions of Definition 30.1.

</div>

<div data-mb-solution="ct-30-3-answer" data-mb-for="ct-30-3">

**Solution 30.3.** A stable category is flasque if it has an exact endofunctor $T:C\to C$ with $\operatorname{id}_C\oplus T\simeq T$.

</div>

<div data-mb-solution="ct-30-4-answer" data-mb-for="ct-30-4">

**Solution 30.4.** Applying an additive invariant to the natural equivalence $\operatorname{id}_C\oplus T\simeq T$ gives
$$
\operatorname{id}_{E(C)}+E(T)=E(T)
$$
as an equality of endomorphisms of $E(C)$. The Hom groups of a stable category are additive on passage to the homotopy category. Cancel $E(T)$ to get $\operatorname{id}_{E(C)}=0$, so $E(C)\simeq0$.

</div>

<div data-mb-solution="ct-30-5-answer" data-mb-for="ct-30-5">

**Solution 30.5.** The universal property of the quotient is expressed in the localization of small $k$-linear dg categories at quasi-equivalences. Precomposition with $q:\mathcal B\to\mathcal B/\mathcal A$ identifies the derived mapping space from the quotient to $\mathcal D$ with the components of the mapping space from $\mathcal B$ to $\mathcal D$ sending each object of $\mathcal A$ to a contractible object, meaning its identity is zero in $H^0(\mathcal D)$.

</div>

<div data-mb-solution="ct-30-6-answer" data-mb-for="ct-30-6">

**Solution 30.6.** In the homotopy flat model of External Theorem 30.6, adjoin for each $a\in\mathcal A$ a degree $-1$ element $\varepsilon_a$ with $d\varepsilon_a=\operatorname{id}_a$. Hence the identity of $a$ is zero in $H^0$. The morphism complexes with source $a$ or target $a$ are contracted by composition with $\varepsilon_a$.

</div>

<div data-mb-solution="ct-30-7-answer" data-mb-for="ct-30-7">

**Solution 30.7.** An additive invariant preserves filtered colimits and sends split-exact sequences to direct sum decompositions. It is a functor of the form
$$
E:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\mathcal D.
$$

</div>

<div data-mb-solution="ct-30-8-answer" data-mb-for="ct-30-8">

**Solution 30.8.** A localizing invariant is a functor preserving filtered colimits and sending exact sequences
$$
A\to B\to C
$$
to fiber sequences $E(A)\to E(B)\to E(C)$.

</div>

<div data-mb-solution="ct-30-9-answer" data-mb-for="ct-30-9">

**Solution 30.9.** A split-exact sequence is a special case of an exact sequence. A localizing invariant sends it to a fiber sequence, which splits because the original sequence splits. This gives a direct sum decomposition, so the invariant is additive.

</div>

<div data-mb-solution="ct-30-10-answer" data-mb-for="ct-30-10">

**Solution 30.10.** For an exact sequence $A\to B\to C$, nonconnective algebraic $K$-theory gives a fiber sequence of spectra
$$
K(A)\to K(B)\to K(C).
$$

</div>

<div data-mb-solution="ct-30-11-answer" data-mb-for="ct-30-11">

**Solution 30.11.** The category $\operatorname{Mot}_{\operatorname{add}}$ has a functor $U_{\operatorname{add}}$ such that left adjoints $\operatorname{Mot}_{\operatorname{add}}\to\mathcal D$ correspond to additive invariants valued in $\mathcal D$.

</div>

<div data-mb-solution="ct-30-12-answer" data-mb-for="ct-30-12">

**Solution 30.12.** The category $\operatorname{Mot}_{\operatorname{loc}}$ has a functor $U_{\operatorname{loc}}$ such that left adjoints $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ correspond to localizing invariants valued in $\mathcal D$.

</div>

<div data-mb-solution="ct-30-13-answer" data-mb-for="ct-30-13">

**Solution 30.13.** Any localizing invariant $E$ factors as $\overline E\circ U_{\operatorname{loc}}$. If $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$, applying $\overline E$ gives $E(A)\simeq E(B)$.

</div>

<div data-mb-solution="ct-30-14-answer" data-mb-for="ct-30-14">

**Solution 30.14.** For an algebra $A$ over a commutative base ring $k$, take the enveloping algebra $A^e=A^{op}\otimes_k^{\mathbb L}A$. The derived trace of the diagonal $A$-bimodule gives
$$
HH_k(A)\simeq A\otimes_{A^e}^{\mathbb L}A .
$$
For a small $k$-linear dg category, replace the enveloping algebra by the enveloping dg category formed with a derived tensor product and use the diagonal bimodule.

</div>

<div data-mb-solution="ct-30-15-answer" data-mb-for="ct-30-15">

**Solution 30.15.** Row and column bimodules give a $k$-linear Morita equivalence, so the perfect module categories are equivalent. Nonconnective $K$-theory and Hochschild homology relative to $k$ respectively give
$$
K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
$$

</div>

<div data-mb-solution="ct-30-16-answer" data-mb-for="ct-30-16">

**Solution 30.16.** A localizing invariant sends an exact sequence $A\to B\to C$ to the fiber sequence
$$
E(A)\to E(B)\to E(C).
$$
If $E(A)=0$, then $E(B)\to E(C)$ has zero fiber and is therefore an equivalence.

</div>

<div data-mb-solution="ct-30-17-answer" data-mb-for="ct-30-17">

**Solution 30.17.** The sequence $A\to A\oplus B\to B$ is split-exact. An additive invariant sends it to a direct sum decomposition by definition, hence
$$
E(A\oplus B)\simeq E(A)\oplus E(B).
$$

</div>

<div data-mb-solution="ct-30-18-answer" data-mb-for="ct-30-18">

**Solution 30.18.** A derived Morita equivalence gives
$$
\operatorname{Perf}(\mathcal A)\simeq\operatorname{Perf}(\mathcal B)
$$
as an equivalence of small idempotent-complete stable $\infty$-categories. An additive or localizing invariant is a functor on these categories and therefore sends equivalent objects to equivalent objects.

</div>

## Chapter 31

[Return to the exercises](31_perverse_sheaves_recollement_and_t_structures.md#exercises)

<div data-mb-solution="ct-31-1-answer" data-mb-for="ct-31-1">

**Solution 31.1.** Fix the finite complex stratification of the chapter. The full subcategory $D^b_c(X,\Lambda)$ of $D^b(X,\Lambda)$ consists of objects whose cohomology sheaves are locally constant with finite-dimensional stalks on every stratum.

</div>

<div data-mb-solution="ct-31-2-answer" data-mb-for="ct-31-2">

**Solution 31.2.** Induct on the number of strata of the finite stratification. Choose an open stratum $j:U\hookrightarrow X$ and its closed complement $i:Z\hookrightarrow X$. If every stratum restriction vanishes, then $j^*K=0$ and $i^*K=0$. The recollement sequence $j_!j^*K\to K\to i_*i^*K$ gives $K=0$.

</div>

<div data-mb-solution="ct-31-3-answer" data-mb-for="ct-31-3">

**Solution 31.3.** The standard t-structure is
$$
D^{\le0}=\{K\mid H^i(K)=0,\ i>0\},\qquad
D^{\ge0}=\{K\mid H^i(K)=0,\ i<0\}.
$$

</div>

<div data-mb-solution="ct-31-4-answer" data-mb-for="ct-31-4">

**Solution 31.4.** The middle perverse t-structure is given by the conditions
$$
H^i(i_\alpha^*K)=0\quad(i>-\dim_\mathbb C S_\alpha),
$$
and
$$
H^i(i_\alpha^!K)=0\quad(i<-\dim_\mathbb C S_\alpha).
$$

</div>

<div data-mb-solution="ct-31-5-answer" data-mb-for="ct-31-5">

**Solution 31.5.** The unique stratum of a one-point space has dimension $0$ and $i^*=i^!=\operatorname{id}$. The perverse conditions allow nonzero cohomology only in degree $0$, so the heart is the category of finite-dimensional $\Lambda$-modules.

</div>

<div data-mb-solution="ct-31-6-answer" data-mb-for="ct-31-6">

**Solution 31.6.** Gluing t-structures under recollement means
$$
K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z),
$$
and
$$
K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z).
$$

</div>

<div data-mb-solution="ct-31-7-answer" data-mb-for="ct-31-7">

**Solution 31.7.** The object $K$ is perverse exactly when $j^*K$ is perverse, $i^*K\in{}^pD^{\le0}(Z)$, and $i^!K\in{}^pD^{\ge0}(Z)$.

</div>

<div data-mb-solution="ct-31-8-answer" data-mb-for="ct-31-8">

**Solution 31.8.** Taking the image in the perverse heart gives $j_{!*}P=\operatorname{im}({}^pH^0j_!P\to{}^pH^0Rj_*P)$. The punctured ball is homotopy equivalent to $S^{2d-1}$, so at the closed point $i^*Rj_*\Lambda_U[d]$ has cohomology only in degrees $-d$ and $d-1$, equal to $\Lambda$ in each degree. For $d\ge2$, we have $d-1>0$. The support condition on the closed stratum fails, so $Rj_*\Lambda_U[d]$ is outside the perverse heart.

</div>

<div data-mb-solution="ct-31-9-answer" data-mb-for="ct-31-9">

**Solution 31.9.** Suppose $Q\subseteq j_{!*}P$ is nonzero. By the characterization of intermediate extension, $Q$ cannot be supported on the closed complement, so $j^*Q\ne0$. Exactness of $j^*$ and simplicity of $P$ imply $j^*Q\cong P$. Thus the quotient $j_{!*}P/Q$ is supported on the closed complement and vanishes by the same characterization.

</div>

<div data-mb-solution="ct-31-10-answer" data-mb-for="ct-31-10">

**Solution 31.10.** Verdier duality exchanges the two halves of the perverse t-structure,
$$
\mathbb D({}^pD^{\le0})={}^pD^{\ge0},\qquad
\mathbb D({}^pD^{\ge0})={}^pD^{\le0}.
$$
giving $\operatorname{Perv}(X)^{op}\simeq\operatorname{Perv}(X)$.

</div>

<div data-mb-solution="ct-31-11-answer" data-mb-for="ct-31-11">

**Solution 31.11.** Verdier duality exchanges $j_!$ and $j_*$ and is a contravariant equivalence of the perverse heart with itself. It therefore sends the image
$$
\operatorname{im}({}^pj_!P\to{}^pj_*P)
$$
to
$$
\operatorname{im}({}^pj_!\mathbb D_UP\to{}^pj_*\mathbb D_UP),
$$
which is $j_{!*}(\mathbb D_UP)$.

</div>

<div data-mb-solution="ct-31-12-answer" data-mb-for="ct-31-12">

**Solution 31.12.** In the complex algebraic or analytic setting of this chapter, $R\psi_f$ uses the universal cover of the punctured base disk to take the limit near the special fiber. Deck transformations give its monodromy. The object $R\phi_f(K)$ is the cofiber of the specialization map $i^*K\to R\psi_f(j^*K)$ and measures its failure to be an equivalence. With the unshifted definitions, the perverse t-exact functors are $R\psi_f[-1]$ and $R\phi_f[-1]$.

</div>

<div data-mb-solution="ct-31-13-answer" data-mb-for="ct-31-13">

**Solution 31.13.** For $H\in\operatorname{Perv}(Z)$, recollement gives $j^*i_*H=0$ and $i^*i_*H=i^!i_*H=H$, so the gluing conditions make $i_*H$ perverse. If $K\in\operatorname{Perv}(X)$ and $j^*K=0$, the triangle
$$
j_!j^*K\to K\to i_*i^*K
$$
gives $K\simeq i_*i^*K$. Then $i^!K\simeq i^*K$ and the gluing conditions imply $i^*K\in\operatorname{Perv}(Z)$. Thus the perverse sheaves with closed support are exactly $i_*\operatorname{Perv}(Z)$.

</div>

## Chapter 32

[Return to the exercises](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md#exercises)

<div data-mb-solution="ct-32-1-answer" data-mb-for="ct-32-1">

**Solution 32.1.** The Bousfield class of a spectrum $E$ is
$$
\langle E\rangle=\{X\in\mathbf{Sp}\mid E\wedge X\simeq0\}.
$$
It records the spectra undetected by $E$.

</div>

<div data-mb-solution="ct-32-2-answer" data-mb-for="ct-32-2">

**Solution 32.2.** If $E\simeq F\wedge G$ and $F\wedge X\simeq0$, then
$$
E\wedge X\simeq F\wedge G\wedge X\simeq0.
$$
Thus every $F$-acyclic spectrum is $E$-acyclic, so $\langle E\rangle\le\langle F\rangle$.

</div>

<div data-mb-solution="ct-32-3-answer" data-mb-for="ct-32-3">

**Solution 32.3.** Since
$$
(\bigvee_iE_i)\wedge X\simeq\bigvee_i(E_i\wedge X),
$$
the left side vanishes exactly when each $E_i\wedge X$ vanishes. The acyclics of the wedge are the intersection of the individual acyclic classes, giving the join of the Bousfield classes.

</div>

<div data-mb-solution="ct-32-4-answer" data-mb-for="ct-32-4">

**Solution 32.4.** Fix a prime $p$. For $n\ge 1$,
$$
K(n)_*\cong\mathbb F_p[v_n^{\pm1}],\qquad |v_n|=2(p^n-1).
$$
At height $0$ take $K(0)=H\mathbb Q$, whose coefficients are $\mathbb Q$ in degree zero and zero otherwise.

</div>

<div data-mb-solution="ct-32-5-answer" data-mb-for="ct-32-5">

**Solution 32.5.** A finite $p$-local spectrum $F$ has chromatic type $n$ if $K(m)_*F=0$ for $m<n$ and $K(n)_*F\ne0$.

</div>

<div data-mb-solution="ct-32-6-answer" data-mb-for="ct-32-6">

**Solution 32.6.** The thick subcategory theorem classifies the thick subcategories of finite $p$-local spectra by chromatic type, giving a chain ordered by type.

</div>

<div data-mb-solution="ct-32-7-answer" data-mb-for="ct-32-7">

**Solution 32.7.** A $v_n$-self map is a map $\Sigma^dF\to F$ inducing an isomorphism on $K(n)_*$ and acting nilpotently at the other heights. Its telescope is the colimit of the iterated self map.

</div>

<div data-mb-solution="ct-32-8-answer" data-mb-for="ct-32-8">

**Solution 32.8.** Fix a prime $p$ and height $n$. At a single height, the telescope conjecture asserts that the comparison $L_{T(n)}X\to L_{K(n)}X$ is an equivalence for every $p$-local spectrum $X$. At cumulative height, the comparison is $L_n^fX\to L_nX$, where $L_n^f$ is localization at $\bigvee_{i=0}^nT(i)$ and $L_n=L_{E(n)}$ is localization at $\bigvee_{i=0}^n K(i)$. The comparisons hold at heights $0$ and $1$. There are counterexamples at every prime and every height $n\ge 2$, as in External Theorem 32.13.

</div>

<div data-mb-solution="ct-32-9-answer" data-mb-for="ct-32-9">

**Solution 32.9.** The finite localization description detects $L_n^f$-acyclic spectra by
$$
(T(0)\vee\cdots\vee T(n))\wedge X\simeq0
$$
meaning that each $T(i)\wedge X$ vanishes. If the cumulative-height comparison is an equivalence, this also detects vanishing for $L_n$. At every height, the $L_n$-acyclic spectra are detected by vanishing of each $K(i)\wedge X$.

</div>

<div data-mb-solution="ct-32-10-answer" data-mb-for="ct-32-10">

**Solution 32.10.** The chromatic fracture square has the form
$$
\begin{array}{c}
L_nX\to L_{K(n)}X\\
\downarrow\quad\downarrow\\
L_{n-1}X\to L_{n-1}L_{K(n)}X.
\end{array}
$$
It is a homotopy pullback square.

</div>

<div data-mb-solution="ct-32-11-answer" data-mb-for="ct-32-11">

**Solution 32.11.** If $L_{n-1}X\simeq0$ and $L_{K(n)}X\simeq0$, the lower-right corner is also zero, and the fracture square gives $L_nX\simeq0\times_00\simeq0$. Conversely, apply $L_{n-1}$ and $L_{K(n)}$ to $L_nX\simeq0$. Both send $X\to L_nX$ to equivalences, since $E(n)$-acyclicity implies acyclicity for both localizations. Hence $L_{n-1}X\simeq0$ and $L_{K(n)}X\simeq0$.

</div>

<div data-mb-solution="ct-32-12-answer" data-mb-for="ct-32-12">

**Solution 32.12.** Chromatic localization is a Bousfield localization with kernel the $E$-acyclics for $E=K(n)$, $E(n)$, $T(n)$, or their wedge sums.

</div>

<div data-mb-solution="ct-32-13-answer" data-mb-for="ct-32-13">

**Solution 32.13.** If the acyclics of a smashing localization are generated by compact objects, a Neeman–Thomason theorem describes the compact objects in the quotient,
$$
(\mathbf{Sp}_{(p)}/A)^\omega\simeq\operatorname{Kar}(\mathbf{Sp}_{(p)}^\omega/A^\omega).
$$
For $A=\ker L_n$, the term $A^\omega$ can be identified with $A\cap\mathbf{Sp}_{(p)}^\omega$. This finite part generates the localizing subcategory $\ker L_n^f$. Thus $\ker L_n$ is generated by compact objects exactly when $L_n^f\to L_n$ is an equivalence. The two localizations have the same acyclic finite spectra. Their difference at heights $n\ge2$ is in what they send to zero in the larger category.

</div>

<div data-mb-solution="ct-32-14-answer" data-mb-for="ct-32-14">

**Solution 32.14.** A morphism $f:X\to Y$ is an $E$-equivalence if
$$
E\wedge\operatorname{cofib}(f)\simeq0.
$$
If $\langle E\rangle=\langle F\rangle$, then $\operatorname{cofib}(f)$ is $E$-acyclic exactly when it is $F$-acyclic, giving the same classes of local equivalences.

</div>

<div data-mb-solution="ct-32-15-answer" data-mb-for="ct-32-15">

**Solution 32.15.** If $\langle E\rangle\le\langle F\rangle$ and $f$ is an $F$-equivalence, then $\operatorname{cofib}(f)$ is $F$-acyclic. The order implies it is also $E$-acyclic, so $f$ is an $E$-equivalence.

</div>

## Chapter 33

[Return to the exercises](33_d_modules_riemann_hilbert_and_de_rham_functors.md#exercises)

<div data-mb-solution="ct-33-1-answer" data-mb-for="ct-33-1">

**Solution 33.1.** For a smooth $X$, the sheaf of rings $D_X$ is generated in $\mathcal{E}nd_{\mathbb C}(\mathcal O_X)$ by multiplication by $\mathcal O_X$ and differentiation by $\mathcal T_X$. It is filtered by differential order. The two relations relevant to connections are $\xi f-f\xi=\xi(f)$ and $\xi\eta-\eta\xi=[\xi,\eta]$.

</div>

<div data-mb-solution="ct-33-2-answer" data-mb-for="ct-33-2">

**Solution 33.2.** A left $D_X$-module gives an action of vector fields on $M$ satisfying the Leibniz rule, equivalently a connection. The Lie bracket relations in $D_X$ correspond to zero curvature, or flatness. Conversely, a flat connection extends to a $D_X$-action.

</div>

<div data-mb-solution="ct-33-3-answer" data-mb-for="ct-33-3">

**Solution 33.3.** For a coherent $D_X$-module $M$, choose a good filtration. The associated graded is a module over $\operatorname{gr}D_X\simeq\operatorname{Sym}\mathcal T_X$. Its support in $T^*X$ is $\operatorname{Char}(M)$.

</div>

<div data-mb-solution="ct-33-4-answer" data-mb-for="ct-33-4">

**Solution 33.4.** Bernstein's inequality says that a nonzero coherent $D_X$-module satisfies $\dim\operatorname{Char}(M)\ge\dim X$. Equality means that $M$ is holonomic.

</div>

<div data-mb-solution="ct-33-5-answer" data-mb-for="ct-33-5">

**Solution 33.5.** On a point, $D_X=\mathbb C$, so regular holonomic $D_X$-modules are finite-dimensional complex vector spaces.

</div>

<div data-mb-solution="ct-33-6-answer" data-mb-for="ct-33-6">

**Solution 33.6.** For a left $D_X$-module $M$, the normalized analytic de Rham complex is
$$
\operatorname{DR}_X(M)=
[M^{an}\to\Omega_{X^{an}}^1\otimes M^{an}\to\cdots\to
\Omega_{X^{an}}^{\dim X}\otimes M^{an}][\dim X],
$$
Take the tensor products over $\mathcal O_{X^{an}}$. If $X$ is a complex manifold, use the analytic data directly.

</div>

<div data-mb-solution="ct-33-7-answer" data-mb-for="ct-33-7">

**Solution 33.7.** The trivial connection gives the usual analytic de Rham complex. The Poincaré lemma identifies it up to quasi-isomorphism with $\mathbb C_X$, hence under the convention of the chapter,
$$
\operatorname{DR}_X(\mathcal O_X)\simeq\mathbb C_X[\dim X].
$$

</div>

<div data-mb-solution="ct-33-8-answer" data-mb-for="ct-33-8">

**Solution 33.8.** For a smooth complex algebraic variety, $\operatorname{DR}$ gives a covariant equivalence from bounded complexes of regular holonomic $D$-modules to bounded complexes on the analytification constructible for an algebraic stratification. The functor $\operatorname{Sol}$ gives a contravariant equivalence. With the shift convention of the chapter, these give an equivalence and a contravariant equivalence, respectively, between the standard and perverse hearts. The analytic horizontal sections of the connection $d-dx$ are generated by $e^x$, so its analytic de Rham complex is also $\mathbb C[1]$. At infinity $t=1/x$, the connection form is $dt/t^2$. The logarithmic differential of a meromorphic change of basis has at most a simple pole and cannot remove the double pole. The algebraic connection therefore fails the regularity hypothesis of the theorem.

</div>

<div data-mb-solution="ct-33-9-answer" data-mb-for="ct-33-9">

**Solution 33.9.** The shift in the de Rham or solution functor sends the standard heart of regular holonomic $D_X$-modules into the heart of the perverse t-structure. The resulting correspondence on hearts identifies the regular holonomic modules with $\operatorname{Perv}(X)$.

</div>

<div data-mb-solution="ct-33-10-answer" data-mb-for="ct-33-10">

**Solution 33.10.** Put $g=f^{an}$. With the regular holonomic hypotheses and $\operatorname{DR}$ normalization of the chapter, $f_+$ corresponds to $Rg_*$, $f_{D,!}$ to $Rg_!$, $f_D^!$ to $g^!$, and $f_D^*$ to $g^{-1}$. If $f$ is proper, then $Rg_!\simeq Rg_*$ and correspondingly $f_{D,!}\simeq f_+$.

</div>

<div data-mb-solution="ct-33-11-answer" data-mb-for="ct-33-11">

**Solution 33.11.** A closed embedding $i:Z\hookrightarrow X$ of smooth complex algebraic varieties induces by $i_+$ an exact equivalence from $D_Z$-modules with quasi-coherent underlying modules to $D_X$-modules with quasi-coherent underlying modules supported on $Z$. The equivalence restricts to coherent modules. For complex manifolds, use the coherent version. In the bounded regular holonomic category, the target is the full subcategory whose cohomology modules are supported on $Z$.

</div>

<div data-mb-solution="ct-33-12-answer" data-mb-for="ct-33-12">

**Solution 33.12.** The closed part of a recollement consists of the objects supported on the closed subspace. Kashiwara equivalence identifies this closed part in $D$-module theory with $D_Z$-modules on $Z$.

</div>

<div data-mb-solution="ct-33-13-answer" data-mb-for="ct-33-13">

**Solution 33.13.** Let $\Phi:\mathcal C\simeq\mathcal D$ and define
$$
\mathcal C_{\le0}=\Phi^{-1}(\mathcal D_{\le0}),\qquad
\mathcal C_{\ge0}=\Phi^{-1}(\mathcal D_{\ge0})
$$
Closure under shifts, orthogonality, and truncation triangles are transported from $\mathcal D$ using $\Phi$ and its quasi-inverse. This gives a t-structure. The heart is the intersection of its halves, so $\Phi$ restricts to an equivalence of hearts.

</div>

<div data-mb-solution="ct-33-14-answer" data-mb-for="ct-33-14">

**Solution 33.14.** If $F\dashv G$, conjugation by the equivalences $\Phi_X,\Phi_Y$ gives $\widetilde F=\Phi_YF\Phi_X^{-1}$ and $\widetilde G=\Phi_XG\Phi_Y^{-1}$. Then
$$
\operatorname{Map}(\widetilde F A,B)
\simeq
\operatorname{Map}(F\Phi_X^{-1}A,\Phi_Y^{-1}B)
\simeq
\operatorname{Map}(\Phi_X^{-1}A,G\Phi_Y^{-1}B)
\simeq
\operatorname{Map}(A,\widetilde G B).
$$
so $\widetilde F\dashv\widetilde G$. Theorem 33.12 first compares the actual geometric functors and then uses this transport to compare their adjunctions.

</div>

## Chapter 34

[Return to the exercises](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md#exercises)

<div data-mb-solution="ct-34-1-answer" data-mb-for="ct-34-1">

**Solution 34.1.** Three common models are simplicial commutative rings, commutative dg algebras with nonpositive cohomological grading over a characteristic-zero field, and connective $E_\infty$-rings. The first two give equivalent models of derived commutative algebra over a characteristic-zero field. Connective $E_\infty$-rings give the spectral model, which over a characteristic-zero field can also be compared with commutative dg algebras.

</div>

<div data-mb-solution="ct-34-2-answer" data-mb-for="ct-34-2">

**Solution 34.2.** A derived affine scheme is $\operatorname{Spec}A$ where $A$ is a connective $E_\infty$-ring. We use $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$.

</div>

<div data-mb-solution="ct-34-3-answer" data-mb-for="ct-34-3">

**Solution 34.3.** An ordinary ring $R$ gives a discrete $E_\infty$-ring $HR$. Mapping spaces between discrete objects are the ordinary sets of ring homomorphisms, so ordinary affine schemes embed fully faithfully among derived affine schemes.

</div>

<div data-mb-solution="ct-34-4-answer" data-mb-for="ct-34-4">

**Solution 34.4.** A prestack is a functor $F:\operatorname{dAff}^{op}\to\mathcal S$. It is a derived stack if it satisfies hyperdescent for covers in the given topology.

</div>

<div data-mb-solution="ct-34-5-answer" data-mb-for="ct-34-5">

**Solution 34.5.** Since $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$,
$$
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
$$

</div>

<div data-mb-solution="ct-34-6-answer" data-mb-for="ct-34-6">

**Solution 34.6.** For $\operatorname{Spec}A$,
$$
\operatorname{QCoh}(\operatorname{Spec}A)=\operatorname{Mod}_A.
$$

</div>

<div data-mb-solution="ct-34-7-answer" data-mb-for="ct-34-7">

**Solution 34.7.** By definition,
$$
\operatorname{QCoh}(X)=\lim_{(\operatorname{Spec}A\to X)\in(\operatorname{dAff}_{/X})^{op}}\operatorname{Mod}_A.
$$
The transition functor along $\operatorname{Spec}B\to\operatorname{Spec}A$ is pullback $-\otimes_AB$.

</div>

<div data-mb-solution="ct-34-8-answer" data-mb-for="ct-34-8">

**Solution 34.8.** If $X=\operatorname{Spec}A$, the identity is terminal in $\operatorname{dAff}_{/X}$, hence initial in the limit indexing category $(\operatorname{dAff}_{/X})^{op}$. The limit is therefore $\operatorname{Mod}_A$.

</div>

<div data-mb-solution="ct-34-9-answer" data-mb-for="ct-34-9">

**Solution 34.9.** The cotangent complex $L_A$ represents derivations,
$$
\operatorname{Map}_{\operatorname{Mod}_A}(L_A,M)\simeq\operatorname{Der}(A,M).
$$
The relative cotangent complex $L_{B/A}$ represents $A$-linear derivations.

</div>

<div data-mb-solution="ct-34-10-answer" data-mb-for="ct-34-10">

**Solution 34.10.** A $B$-linear derivation is a $A$-linear derivation together with a specified homotopy from its restriction to $B$ to the zero derivation. Taking the fiber over the zero derivation gives
$$
\operatorname{Der}_B(C,M)\to\operatorname{Der}_A(C,M)\to\operatorname{Der}_A(B,M).
$$
Represent each term by a cotangent complex, use the extension-of-scalars adjunction for the last term, and apply the cofiber property and Yoneda to obtain
$$
C\otimes_BL_{B/A}\to L_{C/A}\to L_{C/B}.
$$
For $k\to k[x]\to k$, we have $L_{k[x]/k}\simeq k[x]\,dx$ and $L_{k/k}=0$. The transitivity triangle is $k\,dx\to0\to L_{k/k[x]}$, yielding $L_{k/k[x]}\simeq k[1]$.

</div>

<div data-mb-solution="ct-34-11-answer" data-mb-for="ct-34-11">

**Solution 34.11.** The test algebras are augmented connective $E_\infty$-$k$-algebras over a characteristic-zero field $k$. Their $\pi_0$ is local Artinian with residue field $k$, and their homotopy groups have finite-dimensional direct sum. A formal moduli problem is $F:\operatorname{Art}_k\to\mathcal S$ satisfying $F(k)\simeq *$ and sending the homotopy pullback $A'\times_A B$ to a homotopy pullback of spaces whenever both arrows to $A$ are surjective on $\pi_0$.

</div>

<div data-mb-solution="ct-34-12-answer" data-mb-for="ct-34-12">

**Solution 34.12.** Over a characteristic-zero field $k$, the $\infty$-category of formal moduli problems of Definition 34.16 is equivalent to the localization of dg Lie $k$-algebras at quasi-isomorphisms, allowing unbounded complexes. The corresponding dg Lie algebra has underlying complex $T_F[-1]$.

</div>

<div data-mb-solution="ct-34-13-answer" data-mb-for="ct-34-13">

**Solution 34.13.** For a derived stack over $k$, the space of lifts of $x$ along $k\oplus M\to k$ is the fiber of $X(k\oplus M)\to X(k)$ at $x$, given by $\operatorname{Map}_k(x^*L_{X/k},M)$. If $x^*L_{X/k}$ is perfect, its dual $T_xX$ satisfies $\operatorname{Map}_k(x^*L_{X/k},M)\simeq\Omega^\infty(T_xX\otimes_k M)$.

</div>

<div data-mb-solution="ct-34-14-answer" data-mb-for="ct-34-14">

**Solution 34.14.** The category $\operatorname{QCoh}$ records tensor products and pullbacks of quasi-coherent complexes on affines. For finite-type derived schemes as in the chapter, $\operatorname{IndCoh}$ is the Ind-completion of the category of bounded coherent complexes. It retains these complexes as compact objects and naturally accommodates exceptional pullbacks and singular support. On a smooth scheme, coherent complexes are perfect and the completion is equivalent to $\operatorname{QCoh}$.

</div>

<div data-mb-solution="ct-34-15-answer" data-mb-for="ct-34-15">

**Solution 34.15.** For any test object $\operatorname{Spec}T$,
$$
\operatorname{Map}(\operatorname{Spec}T,\operatorname{Spec}(A\otimes_BC))
\simeq
\operatorname{Map}_{\operatorname{CAlg}}(A\otimes_BC,T).
$$
By the pushout property, the right-hand side is
$$
\operatorname{Map}(A,T)\times_{\operatorname{Map}(B,T)}\operatorname{Map}(C,T),
$$
This is precisely the mapping space into $\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C$, so Yoneda gives the result.

</div>

<div data-mb-solution="ct-34-16-answer" data-mb-for="ct-34-16">

**Solution 34.16.** Representability gives
$$
\operatorname{Der}_A(B,M)\simeq\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M).
$$
If $L_{B/A}=0$, all the mapping spaces are contractible. Conversely, if the right-hand side is contractible for every $M$, then $L_{B/A}$ and zero represent the same functor. By Yoneda, $L_{B/A}\simeq0$.

</div>

<div data-mb-solution="ct-34-17-answer" data-mb-for="ct-34-17">

**Solution 34.17.** Let $f:X\to Y$ be a morphism over $k$, with $y=f(x)$. Composing a lift of $x$ to a square-zero extension with $f$ gives a lift of $y$. Representability by relative cotangent complexes identifies this operation with $y^*L_{Y/k}\to x^*L_{X/k}$. When both complexes are perfect, dualizing over $k$ gives the tangent map $T_xX\to T_yY$.

</div>

## Chapter 35

[Return to the exercises](35_barr_beck_lurie_monadicity_and_descent.md#exercises)

<div data-mb-solution="ct-35-1-answer" data-mb-for="ct-35-1">

**Solution 35.1.** A monad consists of a functor $T:C\to C$, a unit $\eta:\operatorname{id}\to T$, and multiplication $\mu:T^2\to T$ satisfying the homotopy coherent associative and unit laws.

</div>

<div data-mb-solution="ct-35-2-answer" data-mb-for="ct-35-2">

**Solution 35.2.** The adjunction $F:C\rightleftarrows D:G$ gives the monad $GF$. Its unit is the adjunction unit, and its multiplication is $GFGF\xrightarrow{G\varepsilon F}GF$.

</div>

<div data-mb-solution="ct-35-3-answer" data-mb-for="ct-35-3">

**Solution 35.3.** The comparison functor $K:D\to\operatorname{Alg}_{GF}(C)$ sends $Y$ to $GY$ with $GF$-action $GFGY\xrightarrow{G\varepsilon_Y}GY$.

</div>

<div data-mb-solution="ct-35-4-answer" data-mb-for="ct-35-4">

**Solution 35.4.** A split augmented simplicial object has an extra degeneracy or contracting homotopy that contracts the object onto its augmentation target homotopy coherently.

</div>

<div data-mb-solution="ct-35-5-answer" data-mb-for="ct-35-5">

**Solution 35.5.** By External Theorem 35.7, the target $X_{-1}$ of a split augmentation is the colimit of the underlying simplicial object and every functor preserves that colimit. Thus $|X_\bullet|\simeq X_{-1}$.

</div>

<div data-mb-solution="ct-35-6-answer" data-mb-for="ct-35-6">

**Solution 35.6.** For $F:C\rightleftarrows D:G$, the comparison functor $D\to\operatorname{Alg}_{GF}(C)$ is an equivalence if and only if the right adjoint $G$ is conservative, $D$ admits geometric realizations of all $G$-split simplicial objects, and $G$ preserves these realizations.

</div>

<div data-mb-solution="ct-35-7-answer" data-mb-for="ct-35-7">

**Solution 35.7.** If $D\simeq\operatorname{Alg}_T(C)$, the forgetful functor reflects equivalences, since an algebra morphism is an equivalence precisely when its underlying morphism in $C$ is one.

</div>

<div data-mb-solution="ct-35-8-answer" data-mb-for="ct-35-8">

**Solution 35.8.** The monad from the free–forgetful adjunction $A\otimes-:\mathbf{Sp}\rightleftarrows\operatorname{Mod}_A:U$ is $A\otimes-$, with algebras precisely the $A$-modules.

</div>

<div data-mb-solution="ct-35-9-answer" data-mb-for="ct-35-9">

**Solution 35.9.** A functor $F:C\to D$ is comonadic if $C\to\operatorname{Coalg}_{FG}(D)$ is an equivalence, where $FG$ is the comonad of the adjunction.

</div>

<div data-mb-solution="ct-35-10-answer" data-mb-for="ct-35-10">

**Solution 35.10.** The Čech nerve $U_\bullet$ is the augmented simplicial object of iterated fiber products $U\times_X\cdots\times_XU$. Descent data consist of objects over $U_\bullet$ with all higher cocycle compatibilities.

</div>

<div data-mb-solution="ct-35-11-answer" data-mb-for="ct-35-11">

**Solution 35.11.** Take the two projections $p_1,p_2:U\times_XU\to U$. The Beck–Chevalley condition of Proposition 35.14 gives $f^*f_*\simeq p_{2,*}p_1^*$, so the adjunct of $M\to f^*f_*M$ is $p_2^*M\to p_1^*M$. When the corresponding right adjoint Beck–Chevalley equivalences hold for the whole augmented diagram, comonadicity of $f^*$ supplies conservativity and the split totalization conditions, yielding $\mathcal D(X)\simeq\operatorname{Tot}\mathcal D(U_\bullet)$.

</div>

<div data-mb-solution="ct-35-12-answer" data-mb-for="ct-35-12">

**Solution 35.12.** A module over $k\times k$ is a pair of vector spaces $(M_0,M_1)$. On the $(i,j)$-component of the double tensor product, descent requires an isomorphism $g_{ij}:M_i\to M_j$, and on the triple tensor product it requires $g_{j\ell}g_{ij}=g_{i\ell}$. Hence $g_{ii}=\operatorname{id}$ and $g_{10}=g_{01}^{-1}$, so $M_0$ can serve as the descended module. Morphisms satisfy $v_1g_{01}=g'_{01}v_0$. Thus $v_0$ is arbitrary and uniquely determines $v_1=g'_{01}v_0g_{01}^{-1}$. This recovers the morphisms as well as the objects.

</div>

<div data-mb-solution="ct-35-13-answer" data-mb-for="ct-35-13">

**Solution 35.13.** The comparison functor sends $Y\in D$ to $GY$ with $GF$-algebra structure from $GFGY\xrightarrow{G\varepsilon_Y}GY$. The forgetful functor retains the underlying object $GY$, giving $U\circ K\simeq G$.

</div>

<div data-mb-solution="ct-35-14-answer" data-mb-for="ct-35-14">

**Solution 35.14.** If $E:D'\simeq D$ and $G:D\to C$ is monadic, then $G\circ E$ has left adjoint $E^{-1}F$, giving a monad equivalent to $GF$. The comparison functor $D'\to\operatorname{Alg}_{GF}(C)$ is $E$ followed by $D\simeq\operatorname{Alg}_{GF}(C)$ and is therefore an equivalence.

</div>

<div data-mb-solution="ct-35-15-answer" data-mb-for="ct-35-15">

**Solution 35.15.** The Čech nerve of the identity cover is the constant simplicial object $X_\bullet=X$. Applying the coefficient system gives the constant cosimplicial object $\mathcal D(X)$. Its totalization is its constant value, so the descent equivalence is the identity.

</div>

## Chapter 36

[Return to the exercises](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md#exercises)

<div data-mb-solution="ct-36-1-answer" data-mb-for="ct-36-1">

**Solution 36.1.** A neutral Tannakian category is a rigid $k$-linear abelian symmetric monoidal category $\mathcal C$ with a faithful exact $k$-linear symmetric monoidal fiber functor $\omega:\mathcal C\to\operatorname{Vect}_k^{fd}$.

</div>

<div data-mb-solution="ct-36-2-answer" data-mb-for="ct-36-2">

**Solution 36.2.** The tensor automorphism group functor is
$$
\operatorname{Aut}^{\otimes}(\omega)(R)=\operatorname{Aut}^{\otimes}(\omega_R),
$$
where $\omega_R$ is the scalar extension of the fiber functor.

</div>

<div data-mb-solution="ct-36-3-answer" data-mb-for="ct-36-3">

**Solution 36.3.** Classical Tannaka duality says that $G=\operatorname{Aut}^{\otimes}(\omega)$ is an affine group scheme and that
$$
\mathcal C\simeq\operatorname{Rep}_k^{fd}(G)
$$
as symmetric monoidal categories.

</div>

<div data-mb-solution="ct-36-4-answer" data-mb-for="ct-36-4">

**Solution 36.4.** Take the following coend in $\operatorname{Vect}_k$.
$$
H_\omega=\int^{X\in\mathcal C}\omega(X)^\vee\otimes_k\omega(X).
$$
For $f:X\to Y$, the relation is $[\lambda,\omega(f)x]_Y=[\lambda\circ\omega(f),x]_X$. Comultiplication sends $[\lambda,x]_X$ to $\sum_i[\lambda,x_i]_X\otimes[x_i^\vee,x]_X$ and the counit is $\lambda(x)$, where $(x_i)$ and $(x_i^\vee)$ are dual bases. If $\mathcal C$ is the category of finite-dimensional representations of $G$, matrix coefficients give $H_\omega\cong k[G]$.

</div>

<div data-mb-solution="ct-36-5-answer" data-mb-for="ct-36-5">

**Solution 36.5.** Let $u$ be a tensor natural transformation of the fiber functor with $u_{\mathbb 1}=1$. Naturality at evaluation gives $\operatorname{ev}(u_{X^\vee}\otimes u_X)=\operatorname{ev}$ and naturality at coevaluation gives $(u_X\otimes u_{X^\vee})\operatorname{coev}=\operatorname{coev}$. With the triangle identities, these equations make the transpose of $u_{X^\vee}$ a left and a right inverse of $u_X$, respectively.

For $\mathbb G_m$, write the coaction as $\rho(v)=\sum_n v_n\otimes t^n$. Coassociativity and the counit give $\rho(v_n)=v_n\otimes t^n$ and $v=\sum_n v_n$. Suppose $u$ multiplies the one-dimensional representation of weight $n$ by $r_n\in R^\times$. For each vector of weight $n$, consider the map from that one-dimensional representation. Naturality forces $u$ to multiply the whole weight $n$ component by $r_n$. The tensor law requires $r_{m+n}=r_mr_n$ and $r_0=1$, so $r_n=r_1^n$. Any $r_1\in R^\times$ defines such a tensor automorphism. Composition corresponds to multiplication, so the automorphism group is $R^\times$.

</div>

<div data-mb-solution="ct-36-6-answer" data-mb-for="ct-36-6">

**Solution 36.6.** The natural map is
$$
X(A)\longrightarrow
\operatorname{Fun}^{L,\otimes}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq,\qquad x\longmapsto x^*.
$$
The right side is the maximal subgroupoid of small-colimit-preserving symmetric monoidal functors, retaining tensor natural equivalences and higher homotopies. Theorem 36.10 identifies the essential image using preservation of connective and pseudocoherent objects.

</div>

<div data-mb-solution="ct-36-7-answer" data-mb-for="ct-36-7">

**Solution 36.7.** A strong symmetric monoidal functor $\operatorname{Mod}_R\to\operatorname{Mod}_A$ preserving small colimits identifies the units and induces an $E_\infty$-ring map $R\to A$ on their endomorphism spectra. Conversely, such a ring map gives $-\otimes_R A$. The symmetric monoidal universal property of module categories of spectra shows that the two constructions are inverse on mapping spaces, namely
$$
\operatorname{Map}_{\operatorname{CAlg}}(R,A)\simeq
\operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq.
$$

</div>

<div data-mb-solution="ct-36-8-answer" data-mb-for="ct-36-8">

**Solution 36.8.** Suppose $A\to B$ is faithfully flat and put $B^n=B^{\otimes_A(n+1)}$. The equivalence $\operatorname{Mod}_A\simeq\lim_{[n]\in\Delta}\operatorname{Mod}_{B^n}$ gives descent of the target module categories. Consequently, colimit-preserving tensor functors out of the fixed source $\operatorname{QCoh}(X)$ glue across the base-changed targets $\operatorname{Mod}_{B^n}$. For a Tannaka comparison, also check descent in the specified subspace of tensor functors. On the point side, the stack condition for $X$ gives gluing over the same cover.

</div>

<div data-mb-solution="ct-36-9-answer" data-mb-for="ct-36-9">

**Solution 36.9.** The groupoid $BG(A)$ consists of fpqc locally trivial right $G$-torsors over $\operatorname{Spec}A$, regarded as a space in the corresponding spectral setting. The trivial right torsor gives the basepoint.

</div>

<div data-mb-solution="ct-36-10-answer" data-mb-for="ct-36-10">

**Solution 36.10.** For a flat affine group scheme $G$, the basepoint $\operatorname{Spec}k\to BG$ is an fpqc cover, with $n$th Čech level $G^n$. Totalizing quasi-coherent complexes gives complexes of $k$-modules with coherent $k[G]$-coaction, denoted $\operatorname{Rep}(G)$. Classical finite-dimensional representations are the dualizable objects of the standard heart.

For $k=\mathbb F_2$ and $G=C_2$, the category of coherent actions is $D(k[C_2])$. Put $\epsilon=g-1$, so $k[C_2]=k[\epsilon]/(\epsilon^2)$. Use the free module $k[C_2]$ in each degree with multiplication by $\epsilon$ as differential to resolve the trivial module $k$. This is exact in the appropriate degrees because the kernel and image of multiplication by $\epsilon$ are both $(\epsilon)$. Applying $\operatorname{Hom}_{k[C_2]}(-,k)$ gives all zero differentials, so $\operatorname{Ext}^n(k,k)\cong k$ for each $n\ge0$. If $k$ were compact, it would be a retract of a bounded complex of finitely generated projectives, and sufficiently high Ext groups would vanish. Thus the trivial representation is not compact. It is the tensor unit, so it is dualizable.

</div>

<div data-mb-solution="ct-36-11-answer" data-mb-for="ct-36-11">

**Solution 36.11.** For a classical affine group scheme, forgetting the coaction along the basepoint is conservative and $t$-exact and detects complexes concentrated in degree zero. Hence a tensor equivalence compatible with pullback along the basepoint identifies the standard hearts. Restricting to dualizable objects recovers the finite-dimensional representation category and its fiber functor. Classical Tannaka reconstruction in 36.3 gives $G\simeq\operatorname{Aut}^{\otimes}(\omega)$. If the spectral classifying stack also satisfies 36.10, take the loop space of that equivalence at the trivial torsor directly, as in Proposition 36.19.

</div>

<div data-mb-solution="ct-36-12-answer" data-mb-for="ct-36-12">

**Solution 36.12.** Suppose $\Phi:\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)$ and its inverse preserve connective and pseudocoherent objects. For each connective ring spectrum $A$, precomposition with $\Phi$ gives an equivalence
$$
\operatorname{Fun}^{L,\otimes}_{cn,pc}(\operatorname{QCoh}(Y),\operatorname{Mod}_A)^\simeq
\simeq
\operatorname{Fun}^{L,\otimes}_{cn,pc}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$
Under the geometric hypotheses of Theorem 36.10, the two sides are $Y(A)$ and $X(A)$, respectively. The resulting equivalence is natural in $A$, so Yoneda gives $X\simeq Y$.

</div>

<div data-mb-solution="ct-36-13-answer" data-mb-for="ct-36-13">

**Solution 36.13.** For a point $x:\operatorname{Spec}A\to X$, the composite
$$
\operatorname{QCoh}(Y)\xrightarrow{f^*}\operatorname{QCoh}(X)\xrightarrow{x^*}\operatorname{Mod}_A
$$
is pullback along $f\circ x$. Higher Tannaka theory recovers every $A$-point from these tensor functors, so $f^*$ determines $f$.

</div>

## Chapter 37

[Return to the exercises](37_tensor_triangular_geometry_balmer_spectra_and_support.md#exercises)

<div data-mb-solution="ct-37-1-answer" data-mb-for="ct-37-1">

**Solution 37.1.** A tt-category is an essentially small idempotent-complete triangulated category with an exact symmetric monoidal structure $\otimes$ whose tensor product preserves triangles in each variable.

</div>

<div data-mb-solution="ct-37-2-answer" data-mb-for="ct-37-2">

**Solution 37.2.** A thick tensor ideal is a thick subcategory $I\subseteq T$ such that if $x\in I$ and $t\in T$, then $x\otimes t\in I$.

</div>

<div data-mb-solution="ct-37-3-answer" data-mb-for="ct-37-3">

**Solution 37.3.** Intersect all thick tensor ideals containing the given family. The intersection is closed under triangles, direct summands, and tensoring, hence is the smallest thick tensor ideal containing the family.

</div>

<div data-mb-solution="ct-37-4-answer" data-mb-for="ct-37-4">

**Solution 37.4.** A proper thick tensor ideal $\mathfrak p$ is prime if $x\otimes y\in\mathfrak p$ implies $x\in\mathfrak p$ or $y\in\mathfrak p$.

</div>

<div data-mb-solution="ct-37-5-answer" data-mb-for="ct-37-5">

**Solution 37.5.** The set $\operatorname{Spc}(T)$ consists of prime thick tensor ideals. The support of an object $x$ is
$$
\operatorname{supp}(x)=\{\mathfrak p\mid x\notin\mathfrak p\}.
$$

</div>

<div data-mb-solution="ct-37-6-answer" data-mb-for="ct-37-6">

**Solution 37.6.** For a prime $\mathfrak p$, $x\otimes y\notin\mathfrak p$ exactly when $x\notin\mathfrak p$ and $y\notin\mathfrak p$. Hence
$$
\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
$$

</div>

<div data-mb-solution="ct-37-7-answer" data-mb-for="ct-37-7">

**Solution 37.7.** A Thomason subset is a union of complements of quasi-compact open subsets. For spectral spaces that are Noetherian, this agrees with the familiar specialization-closed condition.

</div>

<div data-mb-solution="ct-37-8-answer" data-mb-for="ct-37-8">

**Solution 37.8.** Balmer's classification identifies radical thick tensor ideals of a tt-category with Thomason subsets of $\operatorname{Spc}(T)$. It sends $I$ to $\bigcup_{x\in I}\operatorname{supp}(x)$, with inverse given by taking all objects supported on the given Thomason subset.

</div>

<div data-mb-solution="ct-37-9-answer" data-mb-for="ct-37-9">

**Solution 37.9.** For a commutative ring $R$,
$$
\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
$$
The support of a perfect complex corresponds to the prime ideals at which its localization is nonzero.

</div>

<div data-mb-solution="ct-37-10-answer" data-mb-for="ct-37-10">

**Solution 37.10.** If $P_\mathfrak p\simeq0$ for all primes, exactness of localization implies that each cohomology module is zero at every prime. If one of these modules contains a nonzero element, the element remains nonzero at a prime containing its annihilator, a contradiction. Thus all cohomology modules vanish and $P\simeq0$.

</div>

<div data-mb-solution="ct-37-11-answer" data-mb-for="ct-37-11">

**Solution 37.11.** Thick tensor ideals of finite $p$-local spectra are classified by chromatic type. The Balmer primes correspond to height strata detected by the different Morava theories $K(n)$.

</div>

<div data-mb-solution="ct-37-12-answer" data-mb-for="ct-37-12">

**Solution 37.12.** If $I$ is a tensor ideal, the morphisms inverted in the quotient remain inverted after tensoring with any object. The tensor product therefore descends to $T/I$ by the universal property of the Verdier quotient.

</div>

<div data-mb-solution="ct-37-13-answer" data-mb-for="ct-37-13">

**Solution 37.13.** If a prime $\mathfrak p$ lies outside $\operatorname{supp}(x)\cup\operatorname{supp}(z)$, then $x,z\in\mathfrak p$. Since $\mathfrak p$ is triangulated, two terms of the triangle lying in $\mathfrak p$ imply that the third term $y$ lies in $\mathfrak p$. Thus $\mathfrak p\notin\operatorname{supp}(y)$.

</div>

<div data-mb-solution="ct-37-14-answer" data-mb-for="ct-37-14">

**Solution 37.14.** The tensor support formula gives
$$
\operatorname{supp}(x^{\otimes n})
=\operatorname{supp}(x)\cap\cdots\cap\operatorname{supp}(x)
=\operatorname{supp}(x).
$$

</div>

<div data-mb-solution="ct-37-15-answer" data-mb-for="ct-37-15">

**Solution 37.15.** Let $\mathfrak q\in\operatorname{Spc}(T')$. The inverse image $F^{-1}(\mathfrak q)$ is closed under triangles, direct summands, and tensoring with any object. The condition $F(\mathbb1)\simeq\mathbb1'$ excludes the unit from the inverse image, so it is proper. If a tensor product lies in the inverse image, tensor compatibility and primeness of $\mathfrak q$ force at least one factor to lie there. The preimage of the basic open $U_T(x)=\operatorname{supp}_T(x)^c$ is $U_{T'}(F(x))$, giving continuity. The zero functor sends the unit to zero, making the inverse image of the zero prime the entire category. It fails the properness condition.

</div>

## Chapter 38

[Return to the exercises](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md#exercises)

<div data-mb-solution="ct-38-1-answer" data-mb-for="ct-38-1">

**Solution 38.1.** For a small stable idempotent-complete $\infty$-category $C$, the spectrum $THH(C)$ is the Hochschild trace, namely the trace of the identity bimodule in the Morita $(\infty,2)$-category.

</div>

<div data-mb-solution="ct-38-2-answer" data-mb-for="ct-38-2">

**Solution 38.2.** For an $E_1$-ring $R$, the cyclic bar construction is $[n]\mapsto R^{\otimes(n+1)}$, with geometric realization $THH(R)$.

</div>

<div data-mb-solution="ct-38-3-answer" data-mb-for="ct-38-3">

**Solution 38.3.** A Morita equivalence identifies bimodule theories and their identity bimodules. It therefore identifies their traces, so $THH$ is Morita invariant.

</div>

<div data-mb-solution="ct-38-4-answer" data-mb-for="ct-38-4">

**Solution 38.4.** The cyclic bar construction has cyclic symmetries, whose operators assemble into an $S^1$-action. This makes $THH$ naturally a spectrum with a circle action.

</div>

<div data-mb-solution="ct-38-5-answer" data-mb-for="ct-38-5">

**Solution 38.5.** For each prime $p$ the Frobenius has direction $\varphi_p:X\to X^{tC_p}$. Its target is the cofiber of the finite-group norm $\operatorname{Nm}:X_{hC_p}\to X^{hC_p}$ and carries a residual $\mathbb T/C_p$-action. Pull back that action along the inverse $\mathbb T\xrightarrow{\sim}\mathbb T/C_p$ of $[z]\mapsto z^p$. The map $\varphi_p$ is equivariant for the resulting circle action.

</div>

<div data-mb-solution="ct-38-6-answer" data-mb-for="ct-38-6">

**Solution 38.6.** Along with its circle action, $THH(C)$ has natural Frobenius maps into Tate constructions, giving a cyclotomic spectrum.

</div>

<div data-mb-solution="ct-38-7-answer" data-mb-for="ct-38-7">

**Solution 38.7.** The integral formula is
$$
TC(X)\simeq\operatorname{fib}\left(
X^{h\mathbb T}\xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
\prod_{p\text{ prime}}(X^{tC_p})^{h(\mathbb T/C_p)}
\right).
$$
The comparison $\operatorname{can}_p$ is induced by $X^{h\mathbb T}\simeq (X^{hC_p})^{h(\mathbb T/C_p)}$ and $X^{hC_p}\to X^{tC_p}$. If the underlying spectrum is bounded below, then $TC(X)^\wedge_p$ is the fiber of the difference of the two comparison maps $TC^-(X)^\wedge_p\to TP(X)^\wedge_p$.

</div>

<div data-mb-solution="ct-38-8-answer" data-mb-for="ct-38-8">

**Solution 38.8.** The construction $TC$ is a functor on cyclotomic spectra. If $X\simeq Y$ is a cyclotomic equivalence, applying $TC$ gives $TC(X)\simeq TC(Y)$.

</div>

<div data-mb-solution="ct-38-9-answer" data-mb-for="ct-38-9">

**Solution 38.9.** The cyclotomic trace is the natural transformation
$$
\operatorname{tr}_{cycl}:K(C)\to TC(C).
$$

</div>

<div data-mb-solution="ct-38-10-answer" data-mb-for="ct-38-10">

**Solution 38.10.** The Dennis trace $K(C)\to THH(C)$ is the composite of the cyclotomic trace $K(C)\to TC(C)$ with $TC(C)\to THH(C)^{h\mathbb T}\to THH(C)$.

</div>

<div data-mb-solution="ct-38-11-answer" data-mb-for="ct-38-11">

**Solution 38.11.** For a map $A\to B$ of connective $E_1$-ring spectra such that $\pi_0A\to\pi_0B$ is surjective with nilpotent kernel, the cyclotomic trace gives an integral equivalence between relative connective $K$-theory and relative $TC$,
$$
\operatorname{fib}(K(A)\to K(B))\simeq\operatorname{fib}(TC(A)\to TC(B)).
$$
This remains an equivalence after completion at each prime.

</div>

<div data-mb-solution="ct-38-12-answer" data-mb-for="ct-38-12">

**Solution 38.12.** The cyclotomic trace relates $K$-theory to $TC$ constructed from cyclotomic $THH$. The circle action, Tate construction, and Frobenius give a way to compute $TC$. Under the hypotheses of Theorem 38.15, relative $TC$ computes relative connective $K$-theory.

</div>

<div data-mb-solution="ct-38-13-answer" data-mb-for="ct-38-13">

**Solution 38.13.** For an exact functor $C\to D$,
$$
K(C,D)=\operatorname{fib}(K(C)\to K(D)),\qquad
TC(C,D)=\operatorname{fib}(TC(C)\to TC(D)).
$$

</div>

<div data-mb-solution="ct-38-14-answer" data-mb-for="ct-38-14">

**Solution 38.14.** The natural transformation $K\to TC$ gives a commutative square
$$
\begin{array}{c}
K(C)\to K(D)\\
\downarrow\quad\downarrow\\
TC(C)\to TC(D).
\end{array}
$$
In a stable category a commutative square induces a morphism of fibers, giving $K(C,D)\to TC(C,D)$.

</div>

<div data-mb-solution="ct-38-15-answer" data-mb-for="ct-38-15">

**Solution 38.15.** The functor $THH$ is localizing, so an exact sequence $A\to B\to C$ gives a fiber sequence
$$
THH(A)\to THH(B)\to THH(C).
$$
If $THH(A)=0$, then $THH(B)\to THH(C)$ has zero fiber and is an equivalence.

</div>

## Chapter 39

[Return to the exercises](39_goodwillie_calculus_excisive_functors_and_derivatives.md#exercises)

<div data-mb-solution="ct-39-1-answer" data-mb-for="ct-39-1">

**Solution 39.1.** A reduced functor satisfies $F(0)\simeq0$.

</div>

<div data-mb-solution="ct-39-2-answer" data-mb-for="ct-39-2">

**Solution 39.2.** A $1$-excisive functor sends homotopy pushout squares to homotopy pullback squares.

</div>

<div data-mb-solution="ct-39-3-answer" data-mb-for="ct-39-3">

**Solution 39.3.** The $1$-excision condition sends pushout squares to pullback squares. The functor $F$ preserves pushouts, and in its stable target pushout squares are also pullback squares, so the condition holds.

</div>

<div data-mb-solution="ct-39-4-answer" data-mb-for="ct-39-4">

**Solution 39.4.** The functor $F$ is $n$-excisive if it sends strongly homotopy cocartesian $(n+1)$-cubes to homotopy Cartesian $(n+1)$-cubes.

</div>

<div data-mb-solution="ct-39-5-answer" data-mb-for="ct-39-5">

**Solution 39.5.** The approximation $P_nF$ is universal among maps from $F$ to $n$-excisive functors. Any map $F\to G$ with $G$ an $n$-excisive functor factors essentially uniquely through $P_nF$.

</div>

<div data-mb-solution="ct-39-6-answer" data-mb-for="ct-39-6">

**Solution 39.6.** The Goodwillie tower is $\cdots\to P_nF\to P_{n-1}F\to\cdots$. Its $n$th layer is
$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F).
$$

</div>

<div data-mb-solution="ct-39-7-answer" data-mb-for="ct-39-7">

**Solution 39.7.** An $n$-homogeneous functor is $n$-excisive and satisfies $P_{n-1}F\simeq0$.

</div>

<div data-mb-solution="ct-39-8-answer" data-mb-for="ct-39-8">

**Solution 39.8.** For reduced $F$,
$$
\operatorname{cr}_2F(X,Y)=\operatorname{fib}(F(X\vee Y)\to F(X)\times F(Y)).
$$

</div>

<div data-mb-solution="ct-39-9-answer" data-mb-for="ct-39-9">

**Solution 39.9.** In pointed spaces, consider the square given by the two wedge projections.
$$
\begin{array}{ccc}
X\vee Y &\longrightarrow& X\\
\downarrow && \downarrow\\
Y &\longrightarrow& 0 .
\end{array}
$$
The top arrow collapses $Y$ to the basepoint, and the left arrow collapses $X$ to the basepoint. Their homotopy pushout is $0$. For any pointed test space, the homotopy pullback of the two mapping spaces over the maps out of $X\vee Y$ is a product of homotopy pullbacks of the identity and basepoint maps on the respective mapping spaces, so is contractible. Applying the $1$-excisive functor $F$ and using $F(0)\simeq 0$ gives the equivalence $F(X\vee Y)\to F(X)\times F(Y)$. The second cross-effect is the fiber of this comparison and therefore vanishes.

</div>

<div data-mb-solution="ct-39-10-answer" data-mb-for="ct-39-10">

**Solution 39.10.** The functor $\operatorname{cr}_nF$ is the total fiber of the cube formed from the wedges over all subsets of the variables. Permutations of variables permute the cube, giving a natural $\Sigma_n$-action.

</div>

<div data-mb-solution="ct-39-11-answer" data-mb-for="ct-39-11">

**Solution 39.11.** For a reduced functor from pointed spaces to spectra preserving filtered colimits,
$$
D_nF(X)\simeq\bigl(\partial_nF\wedge(\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
$$
If the target is pointed spaces, apply $\Omega^\infty$ to the right-hand side. The symmetric group acts simultaneously on the derivative and the smash factors.

</div>

<div data-mb-solution="ct-39-12-answer" data-mb-for="ct-39-12">

**Solution 39.12.** Let $G:\mathcal B\to\mathcal C$ and $F:\mathcal C\to\mathcal D$ be reduced, with the outer functor $F$ preserving filtered colimits, and let all three categories be pointed spaces or spectra. The chain rule is
$$
\partial_*(F\circ G)\simeq B(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G).
$$
The relative bar construction uses the right module structure on the outer derivative and the left module structure on the inner derivative. For spectra as the intermediate category, the operad of derivatives of the identity is the unit for the composition product. The right side becomes the ordinary composition product $\partial_*F\circ\partial_*G$.

</div>

<div data-mb-solution="ct-39-13-answer" data-mb-for="ct-39-13">

**Solution 39.13.** The tower converges at $X$ if
$$
F(X)\to\lim_nP_nF(X)
$$
is an equivalence.

</div>

## Chapter 40

[Return to the exercises](40_motivic_homotopy_a1_localization_and_six_operations.md#exercises)

<div data-mb-solution="ct-40-1-answer" data-mb-for="ct-40-1">

**Solution 40.1.** Fix a quasi-compact, quasi-separated base scheme $S$. The category $\operatorname{Sm}_S$ consists of smooth finitely presented schemes over $S$, and the space-valued presheaf category is
$$
\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S).
$$

</div>

<div data-mb-solution="ct-40-2-answer" data-mb-for="ct-40-2">

**Solution 40.2.** Nisnevich sheaves of spaces are space-valued sheaves on $\operatorname{Sm}_S$ satisfying descent for Nisnevich covers.

</div>

<div data-mb-solution="ct-40-3-answer" data-mb-for="ct-40-3">

**Solution 40.3.** The category of motivic spaces $\mathbf H(S)$ is the accessible localization of Nisnevich sheaves of spaces at all projections $X\times\mathbb A^1\to X$.

</div>

<div data-mb-solution="ct-40-4-answer" data-mb-for="ct-40-4">

**Solution 40.4.** The presheaf category is presentable and Nisnevich sheafification is an accessible localization. The further accessible $\mathbb A^1$-localization remains presentable. Thus $\mathbf H(S)$ is presentable.

</div>

<div data-mb-solution="ct-40-5-answer" data-mb-for="ct-40-5">

**Solution 40.5.** A presheaf $F$ is $\mathbb A^1$-invariant if for all $X$,
$$
F(X)\simeq F(X\times\mathbb A^1).
$$

</div>

<div data-mb-solution="ct-40-6-answer" data-mb-for="ct-40-6">

**Solution 40.6.** Local objects carry $X\times\mathbb A^1\to X$ to equivalences on mapping spaces. By Yoneda the condition is $F(X)\simeq F(X\times\mathbb A^1)$.

</div>

<div data-mb-solution="ct-40-7-answer" data-mb-for="ct-40-7">

**Solution 40.7.** In pointed motivic spaces, $T=\operatorname{cofib}((\mathbb A^1_S\setminus0)_+\to(\mathbb A^1_S)_+)$, where $(-)_+$ adjoins a disjoint basepoint. The affine line is contractible after $\mathbb A^1$-localization, so the cofiber is the unreduced suspension of $\mathbb G_m$. Collapse the path between its vertices through the unit point to get $T\simeq S^1\wedge(\mathbb G_m,1)$.

</div>

<div data-mb-solution="ct-40-8-answer" data-mb-for="ct-40-8">

**Solution 40.8.** The stable motivic homotopy category is
$$
\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S)).
$$

</div>

<div data-mb-solution="ct-40-9-answer" data-mb-for="ct-40-9">

**Solution 40.9.** Extend the homotopy type of $X\mapsto X(\mathbb C)$ by colimits along Yoneda. Nisnevich covers on complex points admit local sections, so this extension respects descent. An $\mathbb A^1$-projection realizes to a projection with a contractible factor, so the functor factors through motivic localization. Taking complex points preserves finite products, hence pointed realization preserves the smash product and takes $T$ to $S^2$. Composing with the suspension-spectrum functor makes this image tensor-invertible. The universal property of stabilization gives $\mathbf{SH}(\mathbb C)\to\mathbf{Sp}$.

</div>

<div data-mb-solution="ct-40-10-answer" data-mb-for="ct-40-10">

**Solution 40.10.** Over Noetherian finite-dimensional base schemes, an arbitrary morphism $f$ has $f^*\dashv f_*$, and a separated finite-type morphism $f$ additionally has $f_!\dashv f^!$. With tensor product and internal Hom, the six operations satisfy open–closed localization, pullback base change for $f_!$, and the projection formula. For proper $f$, one has $f_!\simeq f_*$, giving proper base change. A smooth separated finite-type morphism $f$ satisfies $f^!\simeq\Sigma^{T_f}f^*$.

</div>

<div data-mb-solution="ct-40-11-answer" data-mb-for="ct-40-11">

**Solution 40.11.** For the open–closed decomposition $j:U\hookrightarrow X$ and $i:Z\hookrightarrow X$,
$$
j_!j^*E\to E\to i_*i^*E
$$
is the motivic localization triangle.

</div>

<div data-mb-solution="ct-40-12-answer" data-mb-for="ct-40-12">

**Solution 40.12.** Over a Noetherian base $S$ of finite Krull dimension, for a closed embedding $Z\hookrightarrow X$ of smooth $S$-schemes, deformation to the normal bundle gives $X/(X\setminus Z)\simeq\operatorname{Th}(N_{Z/X})$.

Set $U=\mathbb A^1_S\setminus0$. The open subsets $U\times_S\mathbb A^1_S$ and $\mathbb A^1_S\times_SU$ cover $\mathbb A^2_S\setminus0$ and intersect in $U\times_SU$. Their union is the pushout over the intersection in Nisnevich sheaves. Pointed smash products preserve colimits separately, so taking cofibers by collapsing $U$ successively in the two directions gives
$$
\mathbb A^2_S/(\mathbb A^2_S\setminus0)\simeq
\bigl(\mathbb A^1_S/U\bigr)\wedge\bigl(\mathbb A^1_S/U\bigr)=T\wedge T.
$$
Complex Betti realization sends $T$ to $S^2$ and hence sends this quotient to $S^4$.

</div>

<div data-mb-solution="ct-40-13-answer" data-mb-for="ct-40-13">

**Solution 40.13.** The total space of the zero vector bundle is $X$ and its complement is empty, so
$$
\operatorname{Th}(0_X)=X/\varnothing\simeq X_+.
$$

</div>

<div data-mb-solution="ct-40-14-answer" data-mb-for="ct-40-14">

**Solution 40.14.** If $\mathcal G$ is a collection of compact generators, then $X=0$ if and only if
$$
\operatorname{Map}(\Sigma^mG,X)\simeq *
$$
holds for all $G\in\mathcal G$ and $m\in\mathbb Z$. The objects orthogonal to $X$ form a localizing subcategory. If it contains all generators it contains the entire category, so $X$ is orthogonal to itself and its identity is zero. Apply the same test to the fiber of a morphism to decide whether it is an equivalence. A realization functor requires a separate conservativity argument beyond compact generation.

</div>

## Chapter 41

[Return to the exercises](41_categorical_logic_dependent_type_theory_and_univalence.md#exercises)

<div data-mb-solution="ct-41-1-answer" data-mb-for="ct-41-1">

**Solution 41.1.** The poset $\operatorname{Sub}_{\mathcal C}(X)$ consists of isomorphism classes of monomorphisms $U\hookrightarrow X$, ordered by factorization.

</div>

<div data-mb-solution="ct-41-2-answer" data-mb-for="ct-41-2">

**Solution 41.2.** A morphism $f:X\to Y$ pulls the subobject $V\hookrightarrow Y$ back to $f^*V\hookrightarrow X$. Pullback along an identity is the identity, and pullback along a composite agrees with iterated pullback by the pullback pasting property. This defines a contravariant functor.

</div>

<div data-mb-solution="ct-41-3-answer" data-mb-for="ct-41-3">

**Solution 41.3.** A regular category has finite limits and image factorizations of all morphisms, with regular epimorphisms stable under pullback.

</div>

<div data-mb-solution="ct-41-4-answer" data-mb-for="ct-41-4">

**Solution 41.4.** For the projection $\pi$, write $S_x$ for the section of the subobject in the fiber at $x$. Here $S_0=\{a,b\}$ and $S_1=\{b\}$, so $\exists_\pi(S)=\{0,1\}$ because both fibers are nonempty. Also $\forall_\pi(S)=\{0\}$ because the subobject contains the entire original fiber only at $0$. The dependent sum $\Sigma_\pi(S)$ retains the witnesses in the fibers, giving $2,1$ elements at $0,1$, respectively.

</div>

<div data-mb-solution="ct-41-5-answer" data-mb-for="ct-41-5">

**Solution 41.5.** A Cartesian closed category has finite products, and every functor $-\times A$ has a right adjoint $(-)^A$.

</div>

<div data-mb-solution="ct-41-6-answer" data-mb-for="ct-41-6">

**Solution 41.6.** Heyting implication $P\Rightarrow Q$ satisfies the following adjunction condition.
$$
R\le(P\Rightarrow Q)\Longleftrightarrow R\wedge P\le Q
$$
This condition characterizes it uniquely.

</div>

<div data-mb-solution="ct-41-7-answer" data-mb-for="ct-41-7">

**Solution 41.7.** A locally Cartesian closed category has finite limits and every slice $\mathcal C/X$ is Cartesian closed.

</div>

<div data-mb-solution="ct-41-8-answer" data-mb-for="ct-41-8">

**Solution 41.8.** The dependent sum is $\Sigma_f(U\to X)=U\to X\xrightarrow fY$. A slice morphism $\Sigma_fU\to V$ corresponds to $U\to X\times_YV$, giving $\Sigma_f\dashv f^*$.

</div>

<div data-mb-solution="ct-41-9-answer" data-mb-for="ct-41-9">

**Solution 41.9.** The functor $\Pi_f$ is right adjoint to $f^*$. In type theory it sends a family on $X$ depending along $f$ to a dependent function type on $Y$.

</div>

<div data-mb-solution="ct-41-10-answer" data-mb-for="ct-41-10">

**Solution 41.10.** A comprehension category is a fibration $p:\mathcal T\to\mathcal C$ with a comprehension functor into the arrow category, interpreting contexts, types, and context extension.

</div>

<div data-mb-solution="ct-41-11-answer" data-mb-for="ct-41-11">

**Solution 41.11.** A type $A$ in context $\Gamma$ gives a projection $\Gamma.A\to\Gamma$. A term chooses an element at each context element, giving a section $\Gamma\to\Gamma.A$.

</div>

<div data-mb-solution="ct-41-12-answer" data-mb-for="ct-41-12">

**Solution 41.12.** In groupoid semantics for types, identity evidence between $x$ and $y$ is an invertible arrow from $x$ to $y$. The path object is the arrow groupoid with a map to the pair of endpoints. Its morphisms are commutative squares with both vertical edges invertible. Identity arrows give a functor from the groupoid to its arrow groupoid whose composite with the endpoint map is the diagonal.

</div>

<div data-mb-solution="ct-41-13-answer" data-mb-for="ct-41-13">

**Solution 41.13.** A univalent universe is a fibration classifying the specified small types. For any two types in the same context, transport along universe paths gives a canonical map $\operatorname{idtoequiv}:\operatorname{Id}_{\mathcal U}(A,B)\to\operatorname{Equiv}(A,B)$, and univalence requires it to be an equivalence.

</div>

<div data-mb-solution="ct-41-14-answer" data-mb-for="ct-41-14">

**Solution 41.14.** Inverse image $f^*$ of a geometric morphism preserves finite limits and small colimits, hence the pullbacks and finite intersections interpreting atomic equality and conjunction. It preserves monomorphisms and regular epimorphisms, the latter being coequalizers of their kernel pairs. Therefore it preserves image factorizations. Existential quantification takes images along projections, and disjunction takes the image of the coproduct of subobjects in the original object. Induction on the construction of formulas makes geometric interpretation compatible with $f^*$ and preserves the resulting inclusions of sequents.

</div>

## Chapter 42

[Back to the chapter exercises](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md#exercises)

<div data-mb-solution="ct-42-1-answer" data-mb-for="ct-42-1">

**Solution 42.1.** The objects of $\operatorname{Disk}_n$ are finite disjoint unions of standard framed copies of $\mathbb R^n$. Morphisms consist of smooth open embeddings and homotopies identifying the framings. The tensor product is disjoint union.

</div>

<div data-mb-solution="ct-42-2-answer" data-mb-for="ct-42-2">

**Solution 42.2.** An $E_n$-algebra is a symmetric monoidal functor $A:\operatorname{Disk}_n\to C$.

</div>

<div data-mb-solution="ct-42-3-answer" data-mb-for="ct-42-3">

**Solution 42.3.** Since $A$ is symmetric monoidal,
$$
A\left(\bigsqcup_I\mathbb R^n\right)\simeq\bigotimes_I A(\mathbb R^n).
$$

</div>

<div data-mb-solution="ct-42-4-answer" data-mb-for="ct-42-4">

**Solution 42.4.** Factorization homology is defined by
$$
\int_MA=(\operatorname{Lan}_{\operatorname{Disk}_n\hookrightarrow\operatorname{Mfld}_n}A)(M)
\simeq\operatorname*{colim}_{\operatorname{Disk}_{n/M}}A(U).
$$

</div>

<div data-mb-solution="ct-42-5-answer" data-mb-for="ct-42-5">

**Solution 42.5.** The identity $\operatorname{id}_{\mathbb R^n}$ is terminal in $\operatorname{Disk}_{n/\mathbb R^n}$, so the colimit is $A(\mathbb R^n)$.

</div>

<div data-mb-solution="ct-42-6-answer" data-mb-for="ct-42-6">

**Solution 42.6.** Each connected disk embedded in $M\sqcup N$ lies entirely on one side. Morphisms and compatibility homotopies in the slice also split into data on the two sides. Thus $\operatorname{Disk}_{n/(M\sqcup N)}\simeq\operatorname{Disk}_{n/M}\times\operatorname{Disk}_{n/N}$. The associated coefficient object is $A(U_M)\otimes A(U_N)$. Since the tensor product preserves colimits separately in each variable, taking the two colimits in succession gives $\int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA$.

</div>

<div data-mb-solution="ct-42-7-answer" data-mb-for="ct-42-7">

**Solution 42.7.** If $M=M_-\cup_{N\times\mathbb R}M_+$, then
$$
\int_MA\simeq
\left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
\left(\int_{M_+}A\right).
$$

</div>

<div data-mb-solution="ct-42-8-answer" data-mb-for="ct-42-8">

**Solution 42.8.** Replace each known disk block by its coefficient object and each disjoint union by a tensor product. At each step of the given finite collar decomposition, identify the associative algebra of the overlapping collar and its actions on the two sides. Replace the two blocks by the corresponding relative tensor product and repeat in the order prescribed by the decomposition to obtain the factorization homology of the whole manifold.

</div>

<div data-mb-solution="ct-42-9-answer" data-mb-for="ct-42-9">

**Solution 42.9.** For an $E_1$-algebra in a coefficient category satisfying Definition 42.5, $\int_{S^1}A\simeq A\otimes_{A\otimes A^{op}}A\simeq HH(A)$. The conjugation action of $C_2$ is trivial, so the conjugation action groupoid has two objects, each with automorphism group $C_2$, and no arrows between them. The space-valued homology is $BC_2\sqcup BC_2$ and the set-valued homology is the two-element set of conjugacy classes.

</div>

<div data-mb-solution="ct-42-10-answer" data-mb-for="ct-42-10">

**Solution 42.10.** Rotation of $S^1$ acts on $\operatorname{Disk}_{1/S^1}$ and hence on the colimit $\int_{S^1}A$. The equivalence $\int_{S^1}A\simeq HH(A)$ then gives a circle action on $HH(A)$.

</div>

<div data-mb-solution="ct-42-11-answer" data-mb-for="ct-42-11">

**Solution 42.11.** An $E_n$-space $A$ is grouplike if $\pi_0(A)$ is a group under the induced multiplication.

</div>

<div data-mb-solution="ct-42-12-answer" data-mb-for="ct-42-12">

**Solution 42.12.** Nonabelian Poincaré duality states that for a grouplike $E_n$-space $A$,
$$
\int_MA\simeq\operatorname{Map}_c(M,B^nA).
$$

</div>

<div data-mb-solution="ct-42-13-answer" data-mb-for="ct-42-13">

**Solution 42.13.** For $M=\mathbb R^n$, the right-hand side is $\operatorname{Map}_*(S^n,B^nA)\simeq\Omega^nB^nA\simeq A$, in agreement with $\int_{\mathbb R^n}A\simeq A$.

</div>

<div data-mb-solution="ct-42-14-answer" data-mb-for="ct-42-14">

**Solution 42.14.** Disjoint multiplication is the structure map from $\bigotimes_i F(U_i)$ to $F(V)$ for an open set $V$ containing all the $U_i$. A Weiss cover contains every finite subset of points in some member of the cover. Descent requires the colimit over the inclusion diagram of finite intersections to recover $F(V)$. Multiplicativity requires the structure map to be an equivalence when $V=\bigsqcup_iU_i$. Theorem 42.19 concerns $\mathbb R^n$ with its standard framing. The target is presentable and its tensor product preserves small colimits separately in each variable. The model uses unital, multiplicative, locally constant factorization algebras. The value on a disk and the coherent operations induced by disk embeddings give an $E_n$-algebra.

</div>

## Chapter 43

[Back to the chapter exercises](43_condensed_sets_solid_modules_and_analytic_categories.md#exercises)

<div data-mb-solution="ct-43-1-answer" data-mb-for="ct-43-1">

**Solution 43.1.** A covering family in $\operatorname{ProFin}$ is a finite family $\{S_i\to S\}$ for which $\coprod_iS_i\to S$ is surjective.

</div>

<div data-mb-solution="ct-43-2-answer" data-mb-for="ct-43-2">

**Solution 43.2.** A condensed set is a sheaf of sets on $\operatorname{ProFin}$. A condensed abelian group is a sheaf of abelian groups.

</div>

<div data-mb-solution="ct-43-3-answer" data-mb-for="ct-43-3">

**Solution 43.3.** For a set $A$, put $\underline A(S)=\operatorname{Map}_{cts}(S,A_{disc})$. Continuous maps into a discrete target glue along surjective covers of profinite sets, so this is a sheaf.

</div>

<div data-mb-solution="ct-43-4-answer" data-mb-for="ct-43-4">

**Solution 43.4.** A natural transformation $\underline A\to\underline B$ is determined by its function $A\to B$ at the point $*$. Conversely, any such function induces a natural transformation by composition, which proves full faithfulness.

</div>

<div data-mb-solution="ct-43-5-answer" data-mb-for="ct-43-5">

**Solution 43.5.** The condensation of a topological space $T$ is $\underline T(S)=\operatorname{Map}_{cts}(S,T)$.

</div>

<div data-mb-solution="ct-43-6-answer" data-mb-for="ct-43-6">

**Solution 43.6.** When $T$ is discrete, $\operatorname{Map}_{cts}(S,T)$ is exactly the formula for the discrete-set embedding.

</div>

<div data-mb-solution="ct-43-7-answer" data-mb-for="ct-43-7">

**Solution 43.7.** The free condensed abelian group $\mathbb Z[X]$ is obtained by applying the left adjoint of the forgetful functor $\operatorname{Cond}(\mathbf{Ab})\to\operatorname{Cond}(\mathbf{Set})$ to $X$.

</div>

<div data-mb-solution="ct-43-8-answer" data-mb-for="ct-43-8">

**Solution 43.8.** The category has small colimits and a generator, and its filtered colimits are exact. This supports the usual abelian and derived homological algebra.

</div>

<div data-mb-solution="ct-43-9-answer" data-mb-for="ct-43-9">

**Solution 43.9.** Solidification is left adjoint to $\operatorname{Solid}\hookrightarrow\operatorname{Cond}(\mathbf{Ab})$. A solid object is local with respect to each map $\mathbb Z[S]\to\mathbb Z[S]^{\mathrm{solid}}$, where $\mathbb Z[S]^{\mathrm{solid}}$ is the inverse limit of the free objects on the finite quotients of $S$.

For the convergent sequence, write $S_m=\{0,1,1/2,\ldots,1/m\}$ and send the new point at each stage to $0$. Use $[0]$ and $e_n=[1/n]-[0]$ for $1\le n\le m$ as a basis of the free abelian group at stage $m$. The transition map fixes $[0]$ and the first $m$ elements $e_n$ and sends $e_{m+1}$ to zero. Limits of sheaves are computed objectwise. A compatible family consists of a total mass and an arbitrary sequence of masses at the isolated points, so $\mathbb Z[S]^{\mathrm{solid}}(\ast)\cong \mathbb Z\times\prod_{n\ge1}\mathbb Z$.

</div>

<div data-mb-solution="ct-43-10-answer" data-mb-for="ct-43-10">

**Solution 43.10.** The solid tensor product is defined by
$$
M\otimes^{\mathrm{solid}} N=(M\otimes N)^{\mathrm{solid}}.
$$

</div>

<div data-mb-solution="ct-43-11-answer" data-mb-for="ct-43-11">

**Solution 43.11.** The object $M\otimes^{\mathrm{solid}} N$ is obtained by solidification and therefore belongs to the essential image of the solid objects.

</div>

<div data-mb-solution="ct-43-12-answer" data-mb-for="ct-43-12">

**Solution 43.12.** For a solid commutative algebra $A$, a solid $A$-module is an $A$-module in $\operatorname{Solid}$.

</div>

<div data-mb-solution="ct-43-13-answer" data-mb-for="ct-43-13">

**Solution 43.13.** Theorem 43.16 gives the stable reflective adjunction $L_{\mathrm{solid}}\dashv i$. For a solid object $M$ we have
$$
\operatorname{Map}(L_{\mathrm{solid}}(\operatorname{colim}_j C_j),M)\simeq
\lim_j\operatorname{Map}(L_{\mathrm{solid}}C_j,M),
$$
Apply the reflective adjunction, then the universal property of the colimit, and finally the adjunction at each term. The result is the universal property of $\operatorname{colim}_j L_{\mathrm{solid}}C_j$.

</div>

<div data-mb-solution="ct-43-14-answer" data-mb-for="ct-43-14">

**Solution 43.14.** Both condensed objects take the underlying set of $S$ as their value on $*$, and the given map is the identity there. The map $\operatorname{id}_S$ is an element of $\underline S(S)$. Any preimage would have to be the identity as a set map from $S$ to $S_{\mathrm d}$. But the inverse image of the open subset $\{0\}$ of the discrete codomain is not open in $S$. Thus the map is not surjective at $S$. Evaluating at a point misses the constraint that $1/n\to0$ imposes on continuous maps.

</div>

## Chapter 44

[Back to the chapter exercises](44_syntactic_categories_classifying_toposes_and_tripos.md#exercises)

<div data-mb-solution="ct-44-1-answer" data-mb-for="ct-44-1">

**Solution 44.1.** The objects of the finite-limit syntactic category are formulas in context $\{\vec x\mid\varphi\}$. Its morphisms are functional relations whose existence and uniqueness are provable, modulo equivalence provable in the theory.

</div>

<div data-mb-solution="ct-44-2-answer" data-mb-for="ct-44-2">

**Solution 44.2.** In the empty finite-product theory, an object records only a finite variable context $n$. A substitution from $n$ to $m$ amounts to a function $m\to n$. The resulting category is the opposite of a skeleton of the category of finite sets.

</div>

<div data-mb-solution="ct-44-3-answer" data-mb-for="ct-44-3">

**Solution 44.3.** Regular logic allows finite conjunction and existential quantification. Provable implication is interpreted as the subobject order.

</div>

<div data-mb-solution="ct-44-4-answer" data-mb-for="ct-44-4">

**Solution 44.4.** A coherent category is a regular category whose subobject lattices have finite joins preserved by pullback.

</div>

<div data-mb-solution="ct-44-5-answer" data-mb-for="ct-44-5">

**Solution 44.5.** Disjunction is interpreted by the join of subobjects, so $P\vee Q=\{a,b,c\}$. This omits $d$, so the two subobjects do not cover $X$. Pulling back along $\{b,d\}\hookrightarrow X$ makes both subobjects $\{b\}$. Taking the join first and then pulling back also gives $\{b\}$, which verifies that reindexing commutes with disjunction in this example.

</div>

<div data-mb-solution="ct-44-6-answer" data-mb-for="ct-44-6">

**Solution 44.6.** The classifying topos $\mathcal E_T$ satisfies
$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F)
$$
naturally in the Grothendieck topos $\mathcal F$.

</div>

<div data-mb-solution="ct-44-7-answer" data-mb-for="ct-44-7">

**Solution 44.7.** Suppose $\mathcal E,\mathcal E'$ both classify the same theory. Write $\Phi_\mathcal F:\operatorname{Geom}(\mathcal F,\mathcal E)\simeq\operatorname{Geom}(\mathcal F,\mathcal E')$ for the comparison equivalence and $\Psi_\mathcal F$ for its quasi-inverse. Put $f=\Phi_\mathcal E(\operatorname{id}_\mathcal E)$ and $g=\Psi_{\mathcal E'}(\operatorname{id}_{\mathcal E'})$. Naturality along $g$ gives $\Phi_{\mathcal E'}(g)\cong fg$, and the quasi-inverse property identifies the left-hand side with $\operatorname{id}_{\mathcal E'}$. Applying $\Psi$ along $f$ gives $gf\cong\operatorname{id}_{\mathcal E}$. The two toposes are therefore equivalent.

</div>

<div data-mb-solution="ct-44-8-answer" data-mb-for="ct-44-8">

**Solution 44.8.** The generic model is the $T$-model in the classifying topos that corresponds to the identity geometric morphism.

</div>

<div data-mb-solution="ct-44-9-answer" data-mb-for="ct-44-9">

**Solution 44.9.** A model $M$ in $\mathcal F$ corresponds to a geometric morphism $f:\mathcal F\to\mathcal E_T$, with $M\simeq f^*U_T$.

</div>

<div data-mb-solution="ct-44-10-answer" data-mb-for="ct-44-10">

**Solution 44.10.** We take $P:\mathcal C^{op}\to\mathbf{Heyt}$ on a category $\mathcal C$ with finite limits. Reindexing along $f$ has quantifier adjoints $\exists_f\dashv f^*\dashv\forall_f$, which satisfy Beck–Chevalley for pullback squares. For each $X$ there is a weak power object $P_X$ with a predicate $\varepsilon_X\in P(X\times P_X)$. Each $\varphi\in P(X\times A)$ is obtained by pulling it back along some $\operatorname{id}_X\times\chi$. See Definition 44.13.

</div>

<div data-mb-solution="ct-44-11-answer" data-mb-for="ct-44-11">

**Solution 44.11.** A generic predicate is an element $\mathsf{tr}\in P(\Omega)$ on some object $\Omega$. For each $\varphi\in P(X)$ there is an $f:X\to\Omega$ such that $f^*(\mathsf{tr})=\varphi$. In the subobject tripos, $\mathsf{tr}$ is represented by the truth arrow $1\hookrightarrow\Omega$.

</div>

<div data-mb-solution="ct-44-12-answer" data-mb-for="ct-44-12">

**Solution 44.12.** For an elementary topos $\mathcal E$, put $P(X)=\operatorname{Sub}_{\mathcal E}(X)$. If $\Omega$ is the subobject classifier, take $\Omega^X$ as the weak power object. Its membership predicate is the pullback of the truth monomorphism along evaluation. The functor $\exists_f$ is given by taking images, and $\forall_f$ by restricting $\Pi_f$ on slices to subobjects. Both satisfy Beck–Chevalley for pullbacks. See Proposition 44.15.

</div>

<div data-mb-solution="ct-44-13-answer" data-mb-for="ct-44-13">

**Solution 44.13.** The tripos-to-topos construction produces an elementary topos from a tripos. Partial equivalence relations represent its objects, and functional relations represent its morphisms.

</div>

<div data-mb-solution="ct-44-14-answer" data-mb-for="ct-44-14">

**Solution 44.14.** Given a partial equivalence relation $R$ on $X$, first form its support $\{x\in X\mid R(x,x)\}$. Symmetry and transitivity ensure that $R$ relates only elements in the support, and that its restriction is an equivalence relation. Form the effective quotient of that relation in the topos. Functional relations induce exactly the morphisms between these quotients, and every object of the original category can be represented by its equality relation. This recovers the original topos.

</div>

<div data-mb-solution="ct-44-15-answer" data-mb-for="ct-44-15">

**Solution 44.15.** Each model $M$ is obtained from a geometric morphism $f:\mathcal F\to\mathcal E_T$ with $M\simeq f^*U_T$. Its inverse image $f^*$ preserves finite limits and colimits, and thus preserves the interpretation of geometric formulas. A geometric sequent that holds in the generic model therefore holds after pulling back to $M$.

</div>

## Chapter 45

[Back to the chapter exercises](45_exact_completions_relations_allegories_and_regular_logic.md#exercises)

<div data-mb-solution="ct-45-1-answer" data-mb-for="ct-45-1">

**Solution 45.1.** A relation $R:X\nrightarrow Y$ is a subobject $R\hookrightarrow X\times Y$.

</div>

<div data-mb-solution="ct-45-2-answer" data-mb-for="ct-45-2">

**Solution 45.2.** The composite is
$$
S\circ R=\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr)\hookrightarrow X\times Z.
$$

</div>

<div data-mb-solution="ct-45-3-answer" data-mb-for="ct-45-3">

**Solution 45.3.** In sets, the resulting subset consists of the pairs $(x,z)$ for which there is a $y$ with $(x,y)\in R$ and $(y,z)\in S$. This is ordinary composition of relations.

</div>

<div data-mb-solution="ct-45-4-answer" data-mb-for="ct-45-4">

**Solution 45.4.** The graph relation of $f:X\to Y$ is the image of $(\operatorname{id}_X,f):X\to X\times Y$.

</div>

<div data-mb-solution="ct-45-5-answer" data-mb-for="ct-45-5">

**Solution 45.5.** The relation $\Gamma_g\circ\Gamma_f$ asserts that there is a $y=f(x)$ with $z=g(y)$, or equivalently that $z=gf(x)$. It is therefore $\Gamma_{gf}$.

</div>

<div data-mb-solution="ct-45-6-answer" data-mb-for="ct-45-6">

**Solution 45.6.** A regular completion consists of a regular category $\mathcal C_{\mathrm{reg}}$ and a finite-limit-preserving functor $\mathcal C\to\mathcal C_{\mathrm{reg}}$ such that
$$
\operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal R)\simeq\operatorname{Lex}(\mathcal C,\mathcal R).
$$

</div>

<div data-mb-solution="ct-45-7-answer" data-mb-for="ct-45-7">

**Solution 45.7.** An exact category is a regular category in which every internal equivalence relation is the kernel pair of some morphism.

</div>

<div data-mb-solution="ct-45-8-answer" data-mb-for="ct-45-8">

**Solution 45.8.** If $\mathcal C$ is regular, the unit $j:\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$ of $\mathrm{ex/reg}$ is a regular functor and precomposition induces $\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)\simeq\operatorname{Reg}(\mathcal C,\mathcal E)$. When $\mathcal C$ is regarded as a category with finite limits, the unit $i:\mathcal C\to\mathcal C_{\mathrm{ex/lex}}$ of $\mathrm{ex/lex}$ preserves finite limits and precomposition induces $\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)\simeq\operatorname{Lex}(\mathcal C,\mathcal E)$. In both formulas $\mathcal E$ is Barr-exact and the functors in $\operatorname{Ex}$ are regular functors between exact categories.

</div>

<div data-mb-solution="ct-45-9-answer" data-mb-for="ct-45-9">

**Solution 45.9.** For a Barr-exact category $\mathcal C$ we have $\operatorname{Ex}(\mathcal C,\mathcal E)=\operatorname{Reg}(\mathcal C,\mathcal E)$. Thus $\operatorname{id}_{\mathcal C}$ already has the universal property of $\mathrm{ex/reg}$. Uniqueness of the representing object gives $\mathcal C_{\mathrm{ex/reg}}\simeq\mathcal C$.

</div>

<div data-mb-solution="ct-45-10-answer" data-mb-for="ct-45-10">

**Solution 45.10.** An internal equivalence relation $R\rightrightarrows X$ is effective if it is the kernel pair of some $q:X\to Q$.

</div>

<div data-mb-solution="ct-45-11-answer" data-mb-for="ct-45-11">

**Solution 45.11.** Suppose the internal equivalence relation $R$ is the kernel pair of $q:X\to Q$. Factor $q$ as a regular epimorphism $e$ followed by a monomorphism $m$. The kernel pair of $e$ is still $R$. A regular epimorphism is the coequalizer of its kernel pair, since any pair of arrows of which $e$ is a coequalizer factors through $R$. A pullback of $e$ is again a regular epimorphism, and its kernel pair is the corresponding pulled-back relation. The pulled-back arrow therefore still gives the quotient of the relation.

</div>

<div data-mb-solution="ct-45-12-answer" data-mb-for="ct-45-12">

**Solution 45.12.** An allegory is a locally posetal 2-category with a relation-reversing involution and axioms governing meets and the calculus of relations.

</div>

<div data-mb-solution="ct-45-13-answer" data-mb-for="ct-45-13">

**Solution 45.13.** For $R\hookrightarrow X\times Y$, obtain $R^\circ\hookrightarrow Y\times X$ via the product symmetry $X\times Y\cong Y\times X$.

</div>

<div data-mb-solution="ct-45-14-answer" data-mb-for="ct-45-14">

**Solution 45.14.** Intersecting the pullbacks interprets $R(x,y)\wedge S(y,z)$, and taking the image along $X\times Y\times Z\to X\times Z$ interprets $\exists y$. This gives the composite relation.

</div>

<div data-mb-solution="ct-45-15-answer" data-mb-for="ct-45-15">

**Solution 45.15.** The left unit law is
$$
\exists x'\,(x=x'\wedge R(x',y))\Longleftrightarrow R(x,y),
$$
The right unit law is analogous. Categorically, the equality relation given by the diagonal leaves the original relation unchanged after pullback, and taking the image along the projection recovers $R$.

</div>

<div data-mb-solution="ct-45-16-answer" data-mb-for="ct-45-16">

**Solution 45.16.** Suppressing the free variables $x,w$, the two parenthesizations give
$$
\exists y\bigl(R(x,y)\wedge\exists z(S(y,z)\wedge T(z,w))\bigr),
\qquad
\exists z\bigl((\exists y(R(x,y)\wedge S(y,z)))\wedge T(z,w)\bigr).
$$
The variable $z$ does not occur free in $R$, and $y$ does not occur free in $T$. Use Frobenius reciprocity to move the conjunct independent of each quantified variable inside its quantifier. Then compose the existential quantifiers for the projections. Both expressions are equivalent to $\exists(y,z)(R(x,y)\wedge S(y,z)\wedge T(z,w))$.

</div>

## Chapter 46

[Back to the chapter exercises](46_cohesive_toposes_modalities_and_differential_cohesion.md#exercises)

<div data-mb-solution="ct-46-1-answer" data-mb-for="ct-46-1">

**Solution 46.1.** The standard chain of adjunctions is
$$
\Pi\dashv\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}.
$$

</div>

<div data-mb-solution="ct-46-2-answer" data-mb-for="ct-46-2">

**Solution 46.2.** The functor $\Pi$ takes the shape, $\operatorname{Disc}$ gives a discrete object, $\Gamma$ takes global sections, and $\operatorname{Codisc}$ gives a codiscrete object.

</div>

<div data-mb-solution="ct-46-3-answer" data-mb-for="ct-46-3">

**Solution 46.3.** For any $S,T$ in the source of the left adjoint of $L\dashv R$, use the adjunction to rewrite $\operatorname{Map}(S,T)\to\operatorname{Map}(LS,LT)$ as postcomposition with the unit $\eta_T:T\to RLT$. If the unit is an equivalence, this is an equivalence for every $S$, so $L$ is fully faithful. Conversely, if $L$ is fully faithful, these maps are equivalences for every $S$. Yoneda then shows that $\eta_T$ is an equivalence.

</div>

<div data-mb-solution="ct-46-4-answer" data-mb-for="ct-46-4">

**Solution 46.4.** The modalities are $\int=\operatorname{Disc}\Pi$, $\flat=\operatorname{Disc}\Gamma$, and $\sharp=\operatorname{Codisc}\Gamma$.

</div>

<div data-mb-solution="ct-46-5-answer" data-mb-for="ct-46-5">

**Solution 46.5.** If $\Gamma\operatorname{Disc}\simeq\operatorname{id}$, then
$$
\flat\flat=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma\simeq\operatorname{Disc}\Gamma=\flat.
$$
This equivalence comes from $\operatorname{Disc}\dashv\Gamma$. The corresponding comultiplication is invertible, so $\flat$ is an idempotent comonad.

</div>

<div data-mb-solution="ct-46-6-answer" data-mb-for="ct-46-6">

**Solution 46.6.** A left exact modality is a reflective localization that preserves finite limits, or equivalently a left exact idempotent monad.

</div>

<div data-mb-solution="ct-46-7-answer" data-mb-for="ct-46-7">

**Solution 46.7.** Pullbacks are finite limits. A left exact localization preserves finite limits by definition and hence preserves pullbacks.

</div>

<div data-mb-solution="ct-46-8-answer" data-mb-for="ct-46-8">

**Solution 46.8.** For two sections $x,y$ of a type $A\to\Gamma$, the identity type is the pullback $\Gamma\times_{A\times_\Gamma A}A$ of the relative diagonal along $(x,y)$. Left exactness lets $L$ carry it to the analogous pullback for $Lx,Ly$ over $L\Gamma$. To interpret it over $\Gamma$, pull back once more along $\Gamma\to L\Gamma$.

</div>

<div data-mb-solution="ct-46-9-answer" data-mb-for="ct-46-9">

**Solution 46.9.** A modality on types has a unit and is idempotent and compatible with substitution. In this chapter's semantics, for $A\to\Gamma$ take $\bigcirc_\Gamma A=\Gamma\times_{L\Gamma}LA$. Substitution along $\Delta\to\Gamma$ gives $\Delta\times_{L\Gamma}LA$ by successive pullback. The same result follows by substituting in $A$ first and then applying the modality. On applying the modality a second time, $L(\bigcirc_\Gamma A)\simeq LA$, so the result is equivalent to applying it once.

</div>

<div data-mb-solution="ct-46-10-answer" data-mb-for="ct-46-10">

**Solution 46.10.** Take $S$ in degree zero and $S^2$ in degree one. The face map $d_0$ drops the first coordinate, $d_1$ drops the second, and $s_0$ is the diagonal. The counit $\Gamma\operatorname{Codisc}(S)\to S$ of the right adjoint $\operatorname{Codisc}$ is the identity in degree zero, so $\operatorname{Codisc}$ is fully faithful.

</div>

<div data-mb-solution="ct-46-11-answer" data-mb-for="ct-46-11">

**Solution 46.11.** For a space-valued prestack $X$, put $X_{\mathrm{dR}}(R)=X(jR_{\mathrm{red}})$, where $R_{\mathrm{red}}=\pi_0R/\sqrt0$ and $j$ regards an ordinary reduced ring as a discrete spectral ring. Covariance of the prestack along $R\to jR_{\mathrm{red}}$ gives the unit.

</div>

<div data-mb-solution="ct-46-12-answer" data-mb-for="ct-46-12">

**Solution 46.12.** The locality condition is that $X(R)\to X(jR_{\mathrm{red}})$ be an equivalence for each test ring $R$. The map is already the component of the unit at $R$, so the objectwise check gives $X\simeq X_{\mathrm{dR}}$.

</div>

<div data-mb-solution="ct-46-13-answer" data-mb-for="ct-46-13">

**Solution 46.13.** Given a coefficient object $A$ with a specified $n$-fold delooping $B^nA$, the cohomology set is $H^n(X;A)=\pi_0\operatorname{Map}_{\mathcal H}(X,B^nA)$. For example, for a discrete abelian group $A$ in spaces, take $B^nA=K(A,n)$.

</div>

<div data-mb-solution="ct-46-14-answer" data-mb-for="ct-46-14">

**Solution 46.14.** By $\Pi\dashv\operatorname{Disc}$,
$$
\operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
\simeq
\operatorname{Map}_{\mathcal S}(\Pi X,B^nA),
$$
Taking $\pi_0$ gives cohomology of the shape.

</div>

<div data-mb-solution="ct-46-15-answer" data-mb-for="ct-46-15">

**Solution 46.15.** If $D:K\to\mathcal H$ is a finite diagram and each $D(k)$ is local, left exactness gives
$$
L(\lim_KD)\simeq\lim_KLD\simeq\lim_KD.
$$
The localization unit for $\lim_KD$ is therefore an equivalence, so local objects are closed under finite limits.

</div>

## Chapter 47

[Back to the chapter exercises](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md#exercises)

<div data-mb-solution="ct-47-1-answer" data-mb-for="ct-47-1">

**Solution 47.1.** A stratified space is a topological space $X$ with a continuous map $X\to P$. Equip the poset $P$ with the Alexandrov topology of upward-closed sets. Its fibers $X_p$ are the strata.

</div>

<div data-mb-solution="ct-47-2-answer" data-mb-for="ct-47-2">

**Solution 47.2.** Each $x\in X_p$ must have a stratified open neighborhood $V\times C(L)$, where $V$ is a local factor along the stratum, the cone point has label $p$, and the remaining strata come from the $P_{>p}$-stratified link $L$. A neighborhood of the apex of the open cone contains some $\{*\}\cup (L\times(0,\epsilon))$. Away from the apex, use the product topology.

</div>

<div data-mb-solution="ct-47-3-answer" data-mb-for="ct-47-3">

**Solution 47.3.** An exit path is a path $\gamma$ whose stratum label can only increase in the partial order as time increases.

</div>

<div data-mb-solution="ct-47-4-answer" data-mb-for="ct-47-4">

**Solution 47.4.** Label each point of the topological simplex by $p_i$, where $p_0\le\cdots\le p_n$ and $i$ is the largest index of a nonzero barycentric coordinate. An $n$-simplex of $\operatorname{Exit}(X)$ is a continuous map $|\Delta^n|\to X$ that preserves these labels. Standard affine maps induce the faces and degeneracies. Its vertices are the points of $X$. A $1$-simplex crossing strata already lies in the higher stratum at every positive parameter value.

</div>

<div data-mb-solution="ct-47-5-answer" data-mb-for="ct-47-5">

**Solution 47.5.** With a single stratum, the exit condition is automatic. The exit simplicial set is the singular complex, which is the fundamental $\infty$-groupoid.

</div>

<div data-mb-solution="ct-47-6-answer" data-mb-for="ct-47-6">

**Solution 47.6.** If the closed stratum $Z$ lies below the open stratum $U$, the monotonicity condition allows a path to start in $Z$ and then enter $U$. Whether it connects two specified points also depends on the space. Entering $Z$ from $U$ would decrease the stratum label and violate the exit condition.

</div>

<div data-mb-solution="ct-47-7-answer" data-mb-for="ct-47-7">

**Solution 47.7.** A constructible sheaf restricts to a locally constant sheaf on each stratum.

</div>

<div data-mb-solution="ct-47-8-answer" data-mb-for="ct-47-8">

**Solution 47.8.** Suppose $X$ is conically stratified and its strata are locally weakly contractible. Choose a presentable coefficient category $C$ for which hyperrestrictions to the strata are jointly conservative, for example $C=\mathcal S$. Then
$$
\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq\operatorname{Fun}(\operatorname{Exit}(X),C).
$$
The left-hand side consists of hyperconstructible hypersheaves. When the corresponding sheaf categories are all hypercomplete, one can use ordinary constructible sheaves directly.

</div>

<div data-mb-solution="ct-47-9-answer" data-mb-for="ct-47-9">

**Solution 47.9.** With one stratum, $\operatorname{Exit}(X)\simeq\Pi_\infty(X)$, and hyperconstructibility is local constancy for hypersheaves. The classification is therefore $\operatorname{Fun}(\Pi_\infty(X),\mathcal S)$. Under the hypercompleteness conditions of 47.11, the left-hand side can equally be taken to be the ordinary locally constant sheaves.

</div>

<div data-mb-solution="ct-47-10-answer" data-mb-for="ct-47-10">

**Solution 47.10.** The data of the open-closed decomposition are $(F_U,F_Z,F_Z\to i^*j_*F_U)$. For a punctured disk, $i^*j_*F_U$ gives the derived sections on a small punctured disk. This punctured disk retracts onto a circle, so the sections are the homotopy equalizer of $\operatorname{id}_M$ and $T$. In a stable category this is $\operatorname{fib}(T-\operatorname{id}_M)$. If the stalk at the closed point is $N$, the costalk there is the fiber of the gluing map $N\to\operatorname{fib}(T-\operatorname{id}_M)$.

</div>

<div data-mb-solution="ct-47-11-answer" data-mb-for="ct-47-11">

**Solution 47.11.** In the complex algebraic or complex analytic stratified setting of Chapter 31, with field coefficients, a perverse sheaf is an object of the corresponding bounded constructible derived category that satisfies the support and cosupport conditions determined by complex dimension. These objects form the perverse heart.

</div>

<div data-mb-solution="ct-47-12-answer" data-mb-for="ct-47-12">

**Solution 47.12.** Write $F_Z=i^*F$. The support condition on the closed stratum is $H^a(F_Z)=0$ for every $a>-\dim_{\mathbb C}Z$. With stable coefficients, $i^!F$ is the fiber of $F_Z\to i^*j_*F_U$. The cosupport condition requires $H^a$ of this fiber to vanish for every $a<-\dim_{\mathbb C}Z$. The restriction $F_U$ must also satisfy the perverse conditions on the open stratum.

</div>

<div data-mb-solution="ct-47-13-answer" data-mb-for="ct-47-13">

**Solution 47.13.** Fix a class of basics $\mathcal B$ with tangential structure for conically smooth stratified spaces. In a presentable symmetric monoidal target whose tensor product preserves small colimits separately in each variable, left Kan extend an algebra along the inclusion of $\operatorname{Disk}(\mathcal B)$ into $\mathcal B$-manifolds. The resulting homology satisfies tensor excision for stratified collars.

</div>

<div data-mb-solution="ct-47-14-answer" data-mb-for="ct-47-14">

**Solution 47.14.** Retain only smooth $n$-dimensional basics and use the framing of Chapter 42. The local models and their embeddings form the ordinary category $\operatorname{Disk}_n$. Left Kan extension along this inclusion is ordinary framed factorization homology.

</div>

<div data-mb-solution="ct-47-15-answer" data-mb-for="ct-47-15">

**Solution 47.15.** An exit simplex with image in a single stratum $X_p$ has constant label $p$, so the exit condition is automatic. Conversely, any singular simplex of $X_p$ gives a simplex of $X$ satisfying the exit condition. The simplices agree, giving the singular complex of $X_p$.

</div>

## Chapter 48

[Back to the chapter exercises](48_higher_morita_traces_and_en_koszul_duality.md#exercises)

<div data-mb-solution="ct-48-1-answer" data-mb-for="ct-48-1">

**Solution 48.1.** The objects are $E_n$-algebras and the 1-morphisms are objects with compatible $E_{n-1}$-structure in the appropriate category of bimodules. Higher morphisms are defined by iterating bimodules. The model of Theorem 48.2 also retains bimodule maps at level $n+1$. The category $\operatorname{Alg}_n(C)$ in this chapter keeps equivalences at that level.

</div>

<div data-mb-solution="ct-48-2-answer" data-mb-for="ct-48-2">

**Solution 48.2.** The composite of a bimodule from $A$ to $B$ with one from $B$ to $D$ is $M\otimes_BN$. In an ordinary monoidal category, retaining all bimodule maps as 2-morphisms gives the ordinary Morita bicategory. Retaining only bimodule isomorphisms at level $2$ gives the $n=1$ case of Definition 48.1.

</div>

<div data-mb-solution="ct-48-3-answer" data-mb-for="ct-48-3">

**Solution 48.3.** Properness means that the underlying $k$-module is perfect. Smoothness means that the diagonal bimodule $A$ is perfect over $A^{op}\otimes_k^{\mathbb L}A$.

</div>

<div data-mb-solution="ct-48-4-answer" data-mb-for="ct-48-4">

**Solution 48.4.** In Theorem 48.6, the 1-morphisms are colimit-preserving $k$-linear functors between $\operatorname{Ind}$-completions. Full dualizability is equivalent to being both smooth and proper. In the symmetric monoidal $(\infty,1)$-category of small categories and exact functors, the same condition characterizes dualizability of objects.

</div>

<div data-mb-solution="ct-48-5-answer" data-mb-for="ct-48-5">

**Solution 48.5.** The differential of the Hochschild chain complex from degree $1$ to degree $0$ sends $a\otimes b$ to $ab-ba$, so $HH_0(M_n(k))$ is the matrix space modulo the subspace spanned by commutators. Every commutator has trace zero. Conversely, for $i\ne j$ we have $E_{ij}=[E_{ii},E_{ij}]$ and $E_{ii}-E_{jj}=[E_{ij},E_{ji}]$. These matrices span the subspace of trace zero. The trace takes the value $1$ on $E_{11}$, so it induces an isomorphism from the quotient to $k$. The class of the identity matrix maps to $n\cdot1$ and vanishes when the characteristic divides $n$.

</div>

<div data-mb-solution="ct-48-6-answer" data-mb-for="ct-48-6">

**Solution 48.6.** Take $A^{op}$ as the dual and use the regular bimodule for coevaluation and evaluation. Compose coevaluation, the swap of the dual factors, and evaluation to obtain the trace, which lies in the category of endomorphisms of the tensor unit.

</div>

<div data-mb-solution="ct-48-7-answer" data-mb-for="ct-48-7">

**Solution 48.7.** Under the coefficient hypotheses of Theorem 48.9, for an $E_1$-algebra $A$ the translation-invariant framing of the circle gives
$$
\operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A .
$$

</div>

<div data-mb-solution="ct-48-8-answer" data-mb-for="ct-48-8">

**Solution 48.8.** Choose Morita bimodules $P,Q$ with $P\otimes_BQ\simeq A$ and $Q\otimes_AP\simeq B$. Expand the relative tensor product using its bar construction, then apply the simplicial Hochschild bar construction with coefficients. The terms with two indices are $P\otimes B^{\otimes n}\otimes Q\otimes A^{\otimes m}$. Cycling the two blocks past each other makes this the bisimplicial object computing $HH(B;Q\otimes_AP)$. The outer faces still come from the same four left and right actions. Since the tensor product preserves geometric realizations separately in each variable, we may interchange the two realizations to obtain $HH(A)\simeq HH(B)$.

</div>

<div data-mb-solution="ct-48-9-answer" data-mb-for="ct-48-9">

**Solution 48.9.** Taking the trace over one circle at a time yields, in the product framing,
$$
\int_{(S^1)^r\times\mathbb R^{n-r}}A .
$$
Pushforward along the product projections compares the result of successively integrating over circles with integration over the whole product manifold.

</div>

<div data-mb-solution="ct-48-10-answer" data-mb-for="ct-48-10">

**Solution 48.10.** When $r=1,n=1$, the space is $S^1$, giving $\int_{S^1}A\simeq HH(A)$.

</div>

<div data-mb-solution="ct-48-11-answer" data-mb-for="ct-48-11">

**Solution 48.11.** An augmented $E_n$-algebra is an $E_n$-algebra $A$ equipped with a morphism $\epsilon:A\to\mathbb 1$.

</div>

<div data-mb-solution="ct-48-12-answer" data-mb-for="ct-48-12">

**Solution 48.12.** The coalgebra-valued dual is $\operatorname{Bar}^n(A)$. In $k$-modules, its algebra-valued linear dual is $A^!=\underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k)$. When $n=1$, we have $\operatorname{Bar}(A)\simeq k\otimes_A^{\mathbb L}k$, so the underlying object of its linear dual can be written as $\underline{\operatorname{End}}_A(k)$ by the tensor–Hom adjunction.

</div>

<div data-mb-solution="ct-48-13-answer" data-mb-for="ct-48-13">

**Solution 48.13.** Take $A=k$ with the identity augmentation. The bar construction has the unit $k$ in each simplicial degree, with structure maps given by the unit identifications, so its realization is again $k$. Iteration gives $\operatorname{Bar}^n(k)\simeq k$, and linear duality yields $k^!\simeq k$.

</div>

<div data-mb-solution="ct-48-14-answer" data-mb-for="ct-48-14">

**Solution 48.14.** The normalized term indexed by $m$ is $V^{\otimes m}$ in homological degree $m$. On the augmentation ideal the first and last faces vanish, and multiplication in the interior faces also vanishes. Thus for $m\ge0$, $H_m(\operatorname{Bar}(k\oplus V))$ has dimension $2^m$, and the homology vanishes in all other degrees. Taking the $k$-linear dual, $H_{-m}((k\oplus V)^!)$ has dimension $2^m$, and the homology vanishes in all other degrees.

</div>

<div data-mb-solution="ct-48-15-answer" data-mb-for="ct-48-15">

**Solution 48.15.** The identity bimodule $A:{}_AA_A$ gives reflexivity. If $M:{}_AM_B$ and $N:{}_BN_A$ are inverse to each other, reversing the roles of the bimodules gives symmetry. If $A\sim B$ and $B\sim C$ are witnessed by invertible bimodules, their relative tensor product gives $A\sim C$. Associativity ensures that composing with the composite inverse gives the identity bimodules.

</div>

## Chapter 49

[Back to the chapter exercises](49_derivators_homotopy_kan_extensions_and_stable_derivators.md#exercises)

<div data-mb-solution="ct-49-1-answer" data-mb-for="ct-49-1">

**Solution 49.1.** A prederivator is a strict 2-functor $\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}$.

</div>

<div data-mb-solution="ct-49-2-answer" data-mb-for="ct-49-2">

**Solution 49.2.** For $I\xrightarrow uJ\xrightarrow vK$, 2-functorial contravariance gives
$$
(vu)^*=\mathbb D(vu)=\mathbb D(u)\mathbb D(v)=u^*v^*.
$$

</div>

<div data-mb-solution="ct-49-3-answer" data-mb-for="ct-49-3">

**Solution 49.3.** A derivator sends small coproducts to products, point evaluations are jointly conservative, each $u^*$ has both adjoints $u_!\dashv u^*\dashv u_*$, and the Kan extensions satisfy the homotopy pointwise formulas.

</div>

<div data-mb-solution="ct-49-4-answer" data-mb-for="ct-49-4">

**Solution 49.4.** The functor $u_!$ is homotopy left Kan extension, and $u_*$ is homotopy right Kan extension.

</div>

<div data-mb-solution="ct-49-5-answer" data-mb-for="ct-49-5">

**Solution 49.5.** Restriction $u^*$ along the unique functor $u:I\to *$ gives the constant diagram. Its left and right adjoints compute the homotopy colimit and the homotopy limit, respectively. The double mapping cylinder of the maps from a discrete three-point set to two copies of the point has three edges between two vertices. Contract one edge as a spanning tree to obtain the homotopy pushout $S^1\vee S^1$. In $h\mathcal S$, classes of maps from the two points to any $Y$ are compatible precisely when the points select the same component. The ordinary pushout is therefore a point.

</div>

<div data-mb-solution="ct-49-6-answer" data-mb-for="ct-49-6">

**Solution 49.6.** The pointwise formula for left Kan extension is
$$
j^*u_!X\simeq\operatorname{hocolim}_{(u/j)}X|_{(u/j)}.
$$

</div>

<div data-mb-solution="ct-49-7-answer" data-mb-for="ct-49-7">

**Solution 49.7.** If $u$ has a quasi-inverse $v$, then $u^*v^*\cong(uv)^*\cong\operatorname{id}$ and $v^*u^*\cong(vu)^*\cong\operatorname{id}$.

</div>

<div data-mb-solution="ct-49-8-answer" data-mb-for="ct-49-8">

**Solution 49.8.** A stable derivator is a pointed derivator in which cocartesian squares and cartesian squares coincide.

</div>

<div data-mb-solution="ct-49-9-answer" data-mb-for="ct-49-9">

**Solution 49.9.** By definition, stability means that homotopy pushout squares are also homotopy pullback squares and vice versa.

</div>

<div data-mb-solution="ct-49-10-answer" data-mb-for="ct-49-10">

**Solution 49.10.** If $\mathbb D$ is stable and strong, then $\mathbb D(*)$ has a canonical triangulation given by homotopy cofibers. Strongness requires the underlying-arrow functor $\mathbb D(I\times[1])\to\operatorname{Fun}([1],\mathbb D(I))$ to be full and essentially surjective. An underlying morphism can therefore be represented by a coherent arrow, which can then be completed to a homotopy pushout square that computes its cofiber.

</div>

<div data-mb-solution="ct-49-11-answer" data-mb-for="ct-49-11">

**Solution 49.11.** For an $\infty$-category $C$, define
$$
\mathbb D_C(I)=h\operatorname{Fun}(N(I),C).
$$

</div>

<div data-mb-solution="ct-49-12-answer" data-mb-for="ct-49-12">

**Solution 49.12.** We have $N(*)=\Delta^0$ and $\operatorname{Fun}(\Delta^0,C)\simeq C$, so $\mathbb D_C(*)\simeq hC$.

</div>

<div data-mb-solution="ct-49-13-answer" data-mb-for="ct-49-13">

**Solution 49.13.** The derivator axiom sends coproducts of diagram categories to products of categories. The empty diagram category is the empty coproduct, so its image is the empty product, the terminal category. The binary coproduct $I\amalg J$ goes to a binary product, giving $\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J)$.

</div>

## Chapter 50

[Back to the chapter exercises](50_stacks_gerbes_and_nonabelian_cohomology.md#exercises)

<div data-mb-solution="ct-50-1-answer" data-mb-for="ct-50-1">

**Solution 50.1.** A groupoid-valued prestack is a pseudofunctor $F:\mathcal C^{op}\to\mathbf{Grpd}$.

</div>

<div data-mb-solution="ct-50-2-answer" data-mb-for="ct-50-2">

**Solution 50.2.** The stack condition requires $F(U)\to\operatorname{Desc}(F,U_\bullet)$ to be an equivalence of groupoids for every cover $U_\bullet\to U$.

</div>

<div data-mb-solution="ct-50-3-answer" data-mb-for="ct-50-3">

**Solution 50.3.** A set can be viewed as a discrete groupoid. The unique gluing condition for a sheaf is exactly the descent equivalence for discrete groupoids.

</div>

<div data-mb-solution="ct-50-4-answer" data-mb-for="ct-50-4">

**Solution 50.4.** Descent data consist of local objects $x_i$ and isomorphisms $\phi_{ij}:x_i|_{U_{ij}}\to x_j|_{U_{ij}}$ on double overlaps with $\phi_{jk}\phi_{ij}=\phi_{ik}$ on triple overlaps. A morphism to $(y_i,\psi_{ij})$ consists of isomorphisms $\alpha_i:x_i\to y_i$ satisfying $\psi_{ij}\alpha_i=\alpha_j\phi_{ij}$ on double overlaps.

</div>

<div data-mb-solution="ct-50-5-answer" data-mb-for="ct-50-5">

**Solution 50.5.** Essential surjectivity of the comparison functor gives a global glued object together with an isomorphism between its restrictions and the specified descent data. Full faithfulness ensures that two such glued objects have exactly one isomorphism compatible with their specified identifications.

</div>

<div data-mb-solution="ct-50-6-answer" data-mb-for="ct-50-6">

**Solution 50.6.** A $G$-torsor is a sheaf with a right $G$-action that is locally isomorphic to the regular action of $G$.

</div>

<div data-mb-solution="ct-50-7-answer" data-mb-for="ct-50-7">

**Solution 50.7.** The groupoid $BG(U)$ consists of $G|_U$-torsors on $U$.

</div>

<div data-mb-solution="ct-50-8-answer" data-mb-for="ct-50-8">

**Solution 50.8.** The set $H^1(U,G)$ is the pointed set $\pi_0BG(U)$ of isomorphism classes of $G$-torsors, based at the trivial torsor.

</div>

<div data-mb-solution="ct-50-9-answer" data-mb-for="ct-50-9">

**Solution 50.9.** A torsor for the trivial group is the one-point sheaf both locally and globally, so each $BG(U)$ is the terminal groupoid.

</div>

<div data-mb-solution="ct-50-10-answer" data-mb-for="ct-50-10">

**Solution 50.10.** A gerbe is a groupoid-valued stack with objects locally on every $V$, in which any two objects of $\mathcal G(V)$ are locally isomorphic. For a sheaf $A$ of abelian groups, an $A$-band also gives identifications $\underline{\operatorname{Aut}}(x)\cong A|_V$ compatible with restrictions, under which the conjugation induced by an object isomorphism is the identity on $A|_V$.

</div>

<div data-mb-solution="ct-50-11-answer" data-mb-for="ct-50-11">

**Solution 50.11.** Fix a sheaf $A$ of abelian groups. The cohomology group $H^2(U,A)$ on the slice site classifies band-preserving equivalence classes of $A$-banded gerbes. The zero class is represented by $BA|_U$ and consists exactly of the gerbes with a global object. Given a global object $x$, the functor $\underline{\operatorname{Iso}}(x,-)$ gives an equivalence with the stack of $A$-torsors.

</div>

<div data-mb-solution="ct-50-12-answer" data-mb-for="ct-50-12">

**Solution 50.12.** Let $\phi_i$ be local trivializations of a right $G$-torsor. The transition $\phi_i\phi_j^{-1}$ is left multiplication by $g_{ij}$, so composition on triple overlaps gives $g_{ij}g_{jk}=g_{ik}$. Postcomposing the $i$th trivialization with left multiplication by $h_i$ changes the transition to $h_i g_{ij}h_j^{-1}$.

For the two connected open arcs on the circle, the transition is determined by its values $(a,b)\in(\mathbb Z/2)^2$ on the two overlap components. Changing trivializations adds $h_U-h_V$ to both $a,b$. Thus $b-a$ is a complete invariant and there are two isomorphism classes. A global section would be represented on the two arcs by constants $s_U,s_V$ satisfying $s_U-s_V=a=b$. Hence only the trivial class has a global section, and $(a,b)=(0,1)$ has none.

</div>

<div data-mb-solution="ct-50-13-answer" data-mb-for="ct-50-13">

**Solution 50.13.** A higher stack is a space-valued or $\infty$-groupoid-valued sheaf satisfying hyperdescent.

</div>

<div data-mb-solution="ct-50-14-answer" data-mb-for="ct-50-14">

**Solution 50.14.** Taking the nerve of a groupoid gives a $1$-truncated space. The corresponding mapping space comes from functors and natural isomorphisms. Taking nerves objectwise identifies the groupoid limit for descent with the Čech limit in spaces. In the other direction, fundamental groupoids recover the local objects, transitions, and compatibility. Finitely truncated space-valued sheaves are hypercomplete, so this gives an equivalence of groupoid-valued stacks with the $1$-truncated part of hypercomplete space-valued sheaves.

</div>

<div data-mb-solution="ct-50-15-answer" data-mb-for="ct-50-15">

**Solution 50.15.** The stack condition gives full faithfulness of $F(U)\to\operatorname{Desc}(F,U_\bullet)$. A compatible family of local isomorphisms is exactly a morphism between the two descent data in the descent groupoid, so it arises from a unique global isomorphism. The isomorphism presheaf is therefore a sheaf.

</div>

## Chapter 51

[Back to the chapter exercises](51_categorical_galois_theory_descent_and_effective_descent.md#exercises)

<div data-mb-solution="ct-51-1-answer" data-mb-for="ct-51-1">

**Solution 51.1.** A descent datum consists of $X\to E$ with an isomorphism $\pi_1^*X\simeq\pi_2^*X$ satisfying the cocycle condition on the triple fiber product.

</div>

<div data-mb-solution="ct-51-2-answer" data-mb-for="ct-51-2">

**Solution 51.2.** The objects of the descent category are objects equipped with descent data. Its morphisms are maps compatible with these data.

</div>

<div data-mb-solution="ct-51-3-answer" data-mb-for="ct-51-3">

**Solution 51.3.** The functor $\operatorname{cmp}_p$ sends $Y\to B$ to $p^*Y=E\times_BY$ with its canonical descent datum. Pullback along either projection of $E\times_BE$ gives $E\times_BE\times_BY$. The two identifications give the transition isomorphism, and compatibility on the triple intersection and the diagonal follows from the universal property of pullbacks.

</div>

<div data-mb-solution="ct-51-4-answer" data-mb-for="ct-51-4">

**Solution 51.4.** The morphism $p$ is of effective descent if the comparison functor $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$ is an equivalence.

</div>

<div data-mb-solution="ct-51-5-answer" data-mb-for="ct-51-5">

**Solution 51.5.** If $p$ is an isomorphism, then $E\times_BE\cong E$, and the diagonal condition forces the transition isomorphism to be the identity. Thus both $\operatorname{Desc}(p)\to\mathcal C_{/E}$ and the pullback functor $p^*$ are equivalences. The comparison functor $\operatorname{cmp}_p$ is therefore an equivalence.

</div>

<div data-mb-solution="ct-51-6-answer" data-mb-for="ct-51-6">

**Solution 51.6.** A Grothendieck topos is Barr-exact, and every epimorphism is regular. By Theorem 51.6, the descent comparison $\operatorname{cmp}_p$ for an epimorphism $p$ is an equivalence. Coequalizing the kernel pair makes compatible morphisms descend uniquely. Exactness also realizes the relation specified by the transition maps as the kernel pair of its quotient. Conversely, if the comparison is an equivalence, $p^*$ is conservative. Factor $p$ as an epimorphism followed by a monomorphism $m$. Since $p^*m$ is an isomorphism, $m$ is an isomorphism as well, so $p$ is an epimorphism.

</div>

<div data-mb-solution="ct-51-7-answer" data-mb-for="ct-51-7">

**Solution 51.7.** The monad $T=p^*\Sigma_p$ of the adjunction $\Sigma_p\dashv p^*$ sends $q:X\to E$ to $E\times_BX\to E$. In generalized elements, an action $a:TX\to X$ satisfies $a(q(x),x)=x$ and $a(e'',a(e',x))=a(e'',x)$. The transition $\theta_{e,e'}$ is given by $a(e',-)$ and its reverse by $a(e,-)$. The unit and multiplication laws make the transitions inverse to each other and ensure compatibility on triples. Conversely, define $a$ using the transitions. Both equations then hold. Under this identification the monadic comparison functor becomes $\operatorname{cmp}_p$, so the right adjoint $p^*$ is monadic exactly when $p$ is a morphism of effective descent.

</div>

<div data-mb-solution="ct-51-8-answer" data-mb-for="ct-51-8">

**Solution 51.8.** A Galois structure consists of an adjunction $I:\mathcal C\rightleftarrows\mathcal X:H$, its unit and counit, and classes of extensions $\mathcal E,\mathcal F$. Both classes contain isomorphisms, are stable under the required pullbacks, and are closed under composition. Also, $I(\mathcal E)\subseteq\mathcal F$ and $H(\mathcal F)\subseteq\mathcal E$. Admissibility requires the right adjoint $H^B$ on each slice of extensions to be fully faithful.

</div>

<div data-mb-solution="ct-51-9-answer" data-mb-for="ct-51-9">

**Solution 51.9.** A trivial covering is an extension whose naturality square for the unit is a pullback. A covering is an extension whose pullback along some monadic extension $q:B'\to B$ is trivial. Here monadicity pertains to the functor $\mathcal C^{\mathcal E}_{/B}\to\mathcal C^{\mathcal E}_{/B'}$ between slices of the specified extension class.

</div>

<div data-mb-solution="ct-51-10-answer" data-mb-for="ct-51-10">

**Solution 51.10.** In an admissible Galois structure, write a trivial covering over $B$ as $B\times_{HIB}HQ\to B$, where $Q\to IB$ belongs to $\mathcal F$. Pull back along $h:B'\to B$. Since $H$ preserves pullbacks and the unit is natural, the pullback can be written as
$$
B'\times_{HIB'}H(IB'\times_{IB}Q)\longrightarrow B'.
$$
Since $\mathcal F$ is stable under pullback, $IB'\times_{IB}Q\to IB'$ is still an extension. The displayed map therefore belongs to the essential image of the right adjoint $H^{B'}$. The right adjoint is fully faithful by admissibility, so the unit is an isomorphism on its essential image. The pullback is therefore still a trivial covering.

</div>

<div data-mb-solution="ct-51-11-answer" data-mb-for="ct-51-11">

**Solution 51.11.** A normal extension $p$ is a monadic extension for which $p^*p$ is a trivial covering. Equivalently, it is a monadic extension split by itself.

</div>

<div data-mb-solution="ct-51-12-answer" data-mb-for="ct-51-12">

**Solution 51.12.** For a normal extension, apply $I$ to the kernel-pair groupoid $E\times_BE\rightrightarrows E$. Both projections are trivial coverings, and the reflection preserves the pullbacks needed to define composition. The reflected diagram therefore has composition as an internal groupoid.

</div>

<div data-mb-solution="ct-51-13-answer" data-mb-for="ct-51-13">

**Solution 51.13.** In an admissible Galois structure, coverings split by a monadic extension $p:E\to B$ are classified by internal discrete fibrations over the Galois pregroupoid $\operatorname{Gal}_\Gamma(p)$ whose components belong to $\mathcal F$. Monadicity first ensures that objects and morphisms can be recovered from descent data in the slice of extensions. When $p$ is normal, reflection also preserves the pullback of composable pairs in the kernel pair. In this case an internal groupoid and its actions give the classification.

</div>

<div data-mb-solution="ct-51-14-answer" data-mb-for="ct-51-14">

**Solution 51.14.** For a finite Galois extension $L/K$, we have
$$
L\otimes_K L\xrightarrow{\sim}\prod_{\sigma\in G}L,\qquad
a\otimes b\longmapsto (a\sigma(b))_\sigma.
$$
In the $\sigma$ component the two structure maps are the identity and $\sigma$. Composing the inverse descent isomorphism with $v\mapsto 1\otimes v$ gives the $\sigma$-semilinear map $\rho_\sigma$. The component $a\otimes b\otimes c\mapsto a\sigma(b)\sigma\tau(c)$ of the triple tensor product expresses the transition law as $\rho_\sigma\rho_\tau=\rho_{\sigma\tau}$. This identifies compatible morphisms as well.

For $\mathbb C/\mathbb R$, suppose the conjugation element corresponds to a semilinear involution $c$. Given $v\in V$, put $u=(v+c(v))/2$ and $w=(v-c(v))/(2i)$. By $c^2=1$ and semilinearity, both $u,w$ belong to the fixed-point subspace $V^c$, and $v=u+iw$. If $u+iw=0$, apply $c$ to get $u-iw=0$, so $u=w=0$. Thus $\mathbb C\otimes_{\mathbb R}V^c\to V$ is an isomorphism, compatible with conjugation.

</div>

<div data-mb-solution="ct-51-15-answer" data-mb-for="ct-51-15">

**Solution 51.15.** The pullback equivalence $\mathcal C_{/E}\simeq\mathcal C_{/E'}$ induced by the isomorphism $e:E'\simeq E$ transports the double and triple overlaps and their descent conditions to the corresponding data for $pe$. Under the resulting equivalence $\operatorname{Desc}(p)\simeq\operatorname{Desc}(pe)$, the comparison functors $\operatorname{cmp}_p$ and $\operatorname{cmp}_{pe}$ correspond. Therefore one is an equivalence if and only if the other is.

</div>

## Chapter 52

[Back to the chapter exercises](52_polynomial_functors_species_analytic_functors_and_w_types.md#exercises)

<div data-mb-solution="ct-52-1-answer" data-mb-for="ct-52-1">

**Solution 52.1.** The diagram $I\xleftarrow{s}E\xrightarrow pB\xrightarrow tJ$ defines $P=\Sigma_t\Pi_ps^*:\mathcal C_{/I}\to\mathcal C_{/J}$.

</div>

<div data-mb-solution="ct-52-2-answer" data-mb-for="ct-52-2">

**Solution 52.2.** When $I=J=1$, the functor $\Pi_p$ gives $X^{E_b}$ at each $b$, and $\Sigma_t$ takes the sum over $b\in B$. Thus $P(X)=\sum_{b\in B}X^{E_b}$.

</div>

<div data-mb-solution="ct-52-3-answer" data-mb-for="ct-52-3">

**Solution 52.3.** A container consists of a set $B$ of shapes and a positions map $E\to B$. Its extension is $X\mapsto\sum_{b\in B}X^{E_b}$.

</div>

<div data-mb-solution="ct-52-4-answer" data-mb-for="ct-52-4">

**Solution 52.4.** A container $E\to B$ gives the one-variable polynomial $1\leftarrow E\to B\to1$ with extension $\sum_{b\in B}X^{E_b}$. Suppose $\eta$ is a natural transformation from this extension to the one given by $E'\to B'$. Take $X=E_b$ and apply $\eta_{E_b}$ to $(b,\operatorname{id}_{E_b})$ to obtain a shape $g(b)$ and a map of positions $h_b:E'_{g(b)}\to E_b$. For any labeling $x:E_b\to X$, naturality along $x$ gives $\eta_X(b,x)=(g(b),x\circ h_b)$. Conversely, given these shape and position maps, the formula is natural under postcomposition of the labels and thus defines a natural transformation.

</div>

<div data-mb-solution="ct-52-5-answer" data-mb-for="ct-52-5">

**Solution 52.5.** A species is a functor $F:\mathbf{FinBij}\to\mathbf{Set}$.

</div>

<div data-mb-solution="ct-52-6-answer" data-mb-for="ct-52-6">

**Solution 52.6.** The analytic functor is
$$
\widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
$$

</div>

<div data-mb-solution="ct-52-7-answer" data-mb-for="ct-52-7">

**Solution 52.7.** If $F[n]=1$, then $\widehat F(X)=\sum_nX^n/\Sigma_n$, the functor of finite multisets.

</div>

<div data-mb-solution="ct-52-8-answer" data-mb-for="ct-52-8">

**Solution 52.8.** The group $\Sigma_n$ simultaneously permutes the numbering of the structure and the positions of the labels. Passing to the quotient forgets the particular numbering.

</div>

<div data-mb-solution="ct-52-9-answer" data-mb-for="ct-52-9">

**Solution 52.9.** The W-type is the initial algebra for $P$. Put $X_0=\varnothing$ and $X_{n+1}=1\sqcup X_n^3$. The first sizes are $0,1,2,9$. Interpret the element of the first summand as a leaf and the triple product as an ordered triple of subtrees. This gives finite ordered ternary trees of height less than $n$. The colimit of the chain contains all such finite trees. Given $\beta:1\sqcup B^3\to B$, send the leaf to the value of $\beta$ on the nullary summand and send each ternary node to the result of applying $\beta$ to the images of its three subtrees. The recursion on height constructs an algebra homomorphism. At each step the homomorphism condition forces its value.

</div>

<div data-mb-solution="ct-52-10-answer" data-mb-for="ct-52-10">

**Solution 52.10.** An algebra for $1+X$ consists of an object $A$ with a zero point $z$ and a successor $s$. The universal property of the natural numbers object gives a unique morphism to each such object that preserves zero and successor. This is initiality in the category of those algebras. In sets, the corresponding function is $n\mapsto s^n(z)$.

</div>

<div data-mb-solution="ct-52-11-answer" data-mb-for="ct-52-11">

**Solution 52.11.** A polynomial monad is a polynomial functor with a unit $\eta:\operatorname{id}\to P$ and multiplication $\mu:P^2\to P$ satisfying the monad laws. Both maps are cartesian natural transformations compatible with the polynomial strength. Their naturality squares are pullbacks.

</div>

<div data-mb-solution="ct-52-12-answer" data-mb-for="ct-52-12">

**Solution 52.12.** The unit of the list functor makes a singleton list, and multiplication flattens a list of lists. Flattening either a singleton list containing the original list or the list of its singleton entries gives the original list. These are the two unit laws. Associativity of concatenation gives the multiplication law.

</div>

<div data-mb-solution="ct-52-13-answer" data-mb-for="ct-52-13">

**Solution 52.13.** For a pullback $X\times_ZY$, shape by shape we have
$$
(X\times_ZY)^{E_b}\cong X^{E_b}\times_{Z^{E_b}}Y^{E_b}.
$$
The two elements of a pair in $P(X)\times_{P(Z)}P(Y)$ must have the same shape $b$, so this fiber product is the disjoint union of the above pullbacks, which is $P(X\times_ZY)$.

For $D=\{0,1\}$, the map $Q(D\times D)\to Q(D)\times Q(D)$ sends an unordered pair of coordinate pairs to the two projected multisets. If either multiset has a repeated element, the matching is unique. If both are $[0,1]$, exactly two matchings are possible, $\{(0,0),(1,1)\}$ and $\{(0,1),(1,0)\}$. Thus one of the nine target points has two preimages and the other eight have one each.

</div>

## Chapter 53

[Back to the chapter exercises](53_infinity_cosmoi_model_independent_infinity_category_theory.md#exercises)

<div data-mb-solution="ct-53-1-answer" data-mb-for="ct-53-1">

**Solution 53.1.** It is a simplicially enriched category with quasi-categories as mapping objects, equipped with a class of isofibrations satisfying closure and representability axioms. Definition 53.1 specifies the enriched limits, cotensors, Leibniz cotensors, and lifting conditions on mapping objects.

</div>

<div data-mb-solution="ct-53-2-answer" data-mb-for="ct-53-2">

**Solution 53.2.** Examples include quasi-categories, complete Segal spaces, and naturally marked quasi-categories, with all equivalence edges marked. For the quasi-category model, the enriched mapping object is the entire $\operatorname{Fun}(A,B)$, including noninvertible natural transformations. The specified isofibrations are inner fibrations with equivalence lifting. In each of the other two models, use the simplicial enrichment and the designated isofibrations of that model to verify Definition 53.1.

</div>

<div data-mb-solution="ct-53-3-answer" data-mb-for="ct-53-3">

**Solution 53.3.** The homotopy 2-category $\mathcal K_2$ has the same objects as $\mathcal K$ and hom-categories $h\operatorname{map}_{\mathcal K}(A,B)$.

</div>

<div data-mb-solution="ct-53-4-answer" data-mb-for="ct-53-4">

**Solution 53.4.** The homotopy category of a quasi-category has 0-simplices as objects and 1-simplices modulo homotopy through 2-simplices as morphisms. Inner horn fillers give composition, and the quotient is an ordinary category.

</div>

<div data-mb-solution="ct-53-5-answer" data-mb-for="ct-53-5">

**Solution 53.5.** A morphism is an equivalence if it is an equivalence in the homotopy 2-category $\mathcal K_2$.

</div>

<div data-mb-solution="ct-53-6-answer" data-mb-for="ct-53-6">

**Solution 53.6.** Isofibrations are the fibration-like maps designated by the axioms of an $\infty$-cosmos. They support lifting of equivalences and are stable under pullback.

</div>

<div data-mb-solution="ct-53-7-answer" data-mb-for="ct-53-7">

**Solution 53.7.** Stability of isofibrations under pullback is one of the $\infty$-cosmos axioms.

</div>

<div data-mb-solution="ct-53-8-answer" data-mb-for="ct-53-8">

**Solution 53.8.** An adjunction in an $\infty$-cosmos is an adjunction in $\mathcal K_2$, with a unit and counit satisfying the triangle identities.

</div>

<div data-mb-solution="ct-53-9-answer" data-mb-for="ct-53-9">

**Solution 53.9.** If $f\dashv u$ and $c$ represents the colimit of $D$, then
$$
\mathcal K_2(fc,y)\cong\mathcal K_2(c,uy)\cong\lim\mathcal K_2(D-,uy)\cong\lim\mathcal K_2(fD-,y).
$$

</div>

<div data-mb-solution="ct-53-10-answer" data-mb-for="ct-53-10">

**Solution 53.10.** Under the variance convention of Chapter 53, a generalized morphism $A\nrightarrow B$ gives an isofibration $M\to A\times B$. It admits cartesian lifts over $A$ in $\mathcal K/B$ and cocartesian lifts over $B$ in $\mathcal K/A$, and $M$ is groupoidal in $\mathcal K/(A\times B)$. Thus transport is contravariant in $A$ and covariant in $B$.

</div>

<div data-mb-solution="ct-53-11-answer" data-mb-for="ct-53-11">

**Solution 53.11.** Apply the Leibniz cotensor of the terminal map $B\to1$ with $\partial\Delta^1\hookrightarrow\Delta^1$ to get the endpoint isofibration $B^{\Delta^1}\to B\times B$. Pulling back along $f\times\operatorname{id}_B:A\times B\to B\times B$ gives the comma object $f\downarrow B$ representing $f$. The arrow object represents the identity functor, and its two kinds of module lifts and its groupoidality are preserved by this base change. In the quasi-category model, the fiber over $(a,b)$ is the mapping space from $fa$ to $b$, namely $\operatorname{Map}_B(fa,b)$.

</div>

<div data-mb-solution="ct-53-12-answer" data-mb-for="ct-53-12">

**Solution 53.12.** An $\infty$-cosmos captures structure common to different models of an $\infty$-category. This lets theorems about adjunctions, limits, and Kan extensions transfer across models.

</div>

<div data-mb-solution="ct-53-13-answer" data-mb-for="ct-53-13">

**Solution 53.13.** By definition, an equivalence is a morphism that becomes an equivalence in the homotopy 2-category. In a 2-category, an equivalence has a quasi-inverse and a unit and counit. Quasi-inverses compose in reverse order, and for a composable pair and its composite, if any two are equivalences then the third is obtained by composing with a quasi-inverse. This gives the $2$-out-of-$3$ property.

</div>

## Chapter 54

[Back to the chapter exercises](54_orthogonality_factorization_systems_and_weak_factorization.md#exercises)

<div data-mb-solution="ct-54-1-answer" data-mb-for="ct-54-1">

**Solution 54.1.** The notation $f\perp g$ means that every commutative square with $f$ on the left and $g$ on the right has a unique diagonal filler.

</div>

<div data-mb-solution="ct-54-2-answer" data-mb-for="ct-54-2">

**Solution 54.2.** If $\mathcal S\subseteq\mathcal T$, a morphism left orthogonal to every morphism in $\mathcal T$ is left orthogonal to every morphism in $\mathcal S$. Thus ${}^\perp\mathcal T\subseteq{}^\perp\mathcal S$. The same argument applies to right orthogonality.

</div>

<div data-mb-solution="ct-54-3-answer" data-mb-for="ct-54-3">

**Solution 54.3.** An orthogonal factorization system is a pair of classes of morphisms $(\mathcal E,\mathcal M)$ such that every morphism factors as $me$ with $\mathcal E={}^\perp\mathcal M$ and $\mathcal M=\mathcal E^\perp$.

</div>

<div data-mb-solution="ct-54-4-answer" data-mb-for="ct-54-4">

**Solution 54.4.** Given two factorizations $me=m'e'$, the orthogonality relations $e\perp m'$ and $e'\perp m$ give the two comparison morphisms. Uniqueness of the fillers makes their composites identities.

</div>

<div data-mb-solution="ct-54-5-answer" data-mb-for="ct-54-5">

**Solution 54.5.** Each function $f:X\to Y$ factors as a surjection $e:X\to\operatorname{im}f$ onto its image followed by the image inclusion $m:\operatorname{im}f\to Y$. Consider a commutative square with a surjection $e':A\to B$ on the left and an injection $m':U\to V$ on the right, with upper edge $a$ and lower edge $b$. For $t\in B$ let the filler $h(t)$ be the value of $a$ on the nonempty fiber $(e')^{-1}(t)$. Commutativity puts the image of this fiber in $(m')^{-1}(b(t))$, and injectivity ensures that this value is unique. This gives the unique filler satisfying $he'=a$ and $m'h=b$.

To see that the two classes are each other's orthogonals, suppose $f=me$ is left orthogonal to every injection. Lift $f$ against the image inclusion $m$ in the square with upper edge $e$ and lower edge $\operatorname{id}_Y$. This produces a right inverse to $m$, so $m$ is invertible and $f$ is surjective. If $f$ is right orthogonal to every surjection, lift the surjection onto the image $e$ against $f$ in the square with upper edge $\operatorname{id}_X$ and lower edge $m$. This produces a left inverse to $e$, so $e$ is invertible and $f$ is injective.

</div>

<div data-mb-solution="ct-54-6-answer" data-mb-for="ct-54-6">

**Solution 54.6.** An object $X$ is $\mathcal S$-local if for every $s:A\to B$ in the class the map $\mathcal C(B,X)\to\mathcal C(A,X)$ is bijective.

</div>

<div data-mb-solution="ct-54-7-answer" data-mb-for="ct-54-7">

**Solution 54.7.** A filler for $s\perp(X\to1)$ is precisely an extension of a given $A\to X$ to a map $B\to X$. The existence and uniqueness of such an extension is equivalent to bijectivity of the hom-set map above.

</div>

<div data-mb-solution="ct-54-8-answer" data-mb-for="ct-54-8">

**Solution 54.8.** A weak factorization system is a pair $(\mathcal L,\mathcal R)$ such that every morphism factors as $rl$, with $\mathcal L$ and $\mathcal R$ determined by the mutual lifting properties. The lifts need not be unique.

</div>

<div data-mb-solution="ct-54-9-answer" data-mb-for="ct-54-9">

**Solution 54.9.** The orthogonal factorization system already gives the required factorizations. Suppose $f=m e$ has the left lifting property with respect to every morphism in the right class. Lift $f$ against $m$ to obtain $s$ satisfying $s f=e$ and $m s=\operatorname{id}$. Then $sm$ and the identity are fillers of the same square for $e\perp m$, so $sm=\operatorname{id}$. Thus $m$ is invertible and $f$ belongs to the left class. The dual argument identifies the right class. Orthogonality already gives the required existence of lifts between the two classes.

</div>

<div data-mb-solution="ct-54-10-answer" data-mb-for="ct-54-10">

**Solution 54.10.** Suppose $f:A\to B$ is a retract of $g:C\to D$ in the arrow category, with retraction data $i_A,i_B,r_A,r_B$ satisfying $r_Ai_A=\operatorname{id}_A$ and $r_Bi_B=\operatorname{id}_B$. Assume $g\in\mathcal L$. Given any square against $p:X\to Y$ with left edge $f$ and top and bottom edges $a:A\to X$ and $b:B\to Y$, replace these edges by $ar_A$ and $br_B$ to get a square with left edge $g$, using $r_Bg=fr_A$. If $p\in\mathcal R$, the new square has a filler $h:D\to X$. Fill the original square with $hi_B$, since $hi_Bf=hgi_A=ar_Ai_A=a$ and $p h i_B=b r_B i_B=b$. Thus $f\in\mathcal L$. The dual argument shows that $\mathcal R$ is closed under retracts.

</div>

<div data-mb-solution="ct-54-11-answer" data-mb-for="ct-54-11">

**Solution 54.11.** Isomorphisms are orthogonal to every morphism, so they belong to both classes. If $e_1,e_2\in\mathcal E$, a lifting problem against any $m\in\mathcal M$ has a unique filler obtained in two steps using $e_1\perp m$ and then $e_2\perp m$. Thus $e_2e_1\in\mathcal E$. Closure of $\mathcal M$ under composition is dual.

</div>

## Chapter 55

[Back to the chapter exercises](55_sketches_doctrines_and_categorical_theories.md#exercises)

<div data-mb-solution="ct-55-1-answer" data-mb-for="ct-55-1">

**Solution 55.1.** A sketch is a small category equipped with a family of specified cones and specified cocones.

</div>

<div data-mb-solution="ct-55-2-answer" data-mb-for="ct-55-2">

**Solution 55.2.** A model of the sketch in $\mathcal C$ is a functor $\mathcal S\to\mathcal C$ that takes the specified cones to limit cones and the specified cocones to colimit cocones.

</div>

<div data-mb-solution="ct-55-3-answer" data-mb-for="ct-55-3">

**Solution 55.3.** The empty sketch imposes no additional conditions. Its models are all functors $\mathcal S\to\mathcal C$, and its morphisms are natural transformations.

</div>

<div data-mb-solution="ct-55-4-answer" data-mb-for="ct-55-4">

**Solution 55.4.** A finite-product theory is a small category with finite products. Its models are the functors that preserve finite products.

</div>

<div data-mb-solution="ct-55-5-answer" data-mb-for="ct-55-5">

**Solution 55.5.** A group object consists of $m:G\times G\to G$, $e:1\to G$, and $i:G\to G$, together with the diagrams expressing the group axioms. These use only finite products.

</div>

<div data-mb-solution="ct-55-6-answer" data-mb-for="ct-55-6">

**Solution 55.6.** A doctrine specifies a kind of structure and the functors preserving it. Examples are the doctrines of finite products, finite limits, regular categories, coherent categories, and geometric logic.

</div>

<div data-mb-solution="ct-55-7-answer" data-mb-for="ct-55-7">

**Solution 55.7.** Functors preserving the structure of a stronger doctrine automatically preserve the structure of a weaker doctrine. Thus the inclusion of model classes goes in the opposite direction.

</div>

<div data-mb-solution="ct-55-8-answer" data-mb-for="ct-55-8">

**Solution 55.8.** An essentially algebraic theory allows partial operations with domains specified by finite-limit conditions. Equivalently, it can be presented by a finite-limit sketch.

</div>

<div data-mb-solution="ct-55-9-answer" data-mb-for="ct-55-9">

**Solution 55.9.** Composition in a small category is defined only on $M\times_OM$. This domain is a pullback, so composition is essentially algebraic.

</div>

<div data-mb-solution="ct-55-10-answer" data-mb-for="ct-55-10">

**Solution 55.10.** Use sorts $O,M$, source and target $s,t$, identities $e$, the pullback $M\times_OM$, and composition $c$. Add the associativity and unit diagrams to obtain the finite-limit sketch for small categories.

</div>

<div data-mb-solution="ct-55-11-answer" data-mb-for="ct-55-11">

**Solution 55.11.** Theorem 55.12 takes a small limit-only sketch and requires the indexing category of each specified cone to have strictly fewer morphisms than an infinite regular cardinal $\kappa$. If the target $\mathcal C$ is locally $\kappa$-presentable, then the model category is locally $\kappa$-presentable, and inclusion into the functor category preserves $\kappa$-filtered colimits. For a set-valued finite-limit sketch, take $\kappa=\omega$. The chapter presents sets with two specified distinct points by a finite mixed sketch. Its model category lacks the relevant coequalizer, which shows that existence of colimits needs to be checked separately for mixed sketches.

</div>

<div data-mb-solution="ct-55-12-answer" data-mb-for="ct-55-12">

**Solution 55.12.** The models are functors that satisfy the conditions on specified cones and cocones. Morphisms of models are ordinary natural transformations, so the model category is a full subcategory of the functor category.

</div>

<div data-mb-solution="ct-55-13-answer" data-mb-for="ct-55-13">

**Solution 55.13.** If $M:\mathcal S\to\mathcal C$ sends the specified cones to limit cones and $F:\mathcal C\to\mathcal D$ preserves these limits, then $FM$ also sends the specified cones to limit cones. The same applies to specified cocones. Postcomposition takes natural transformations to natural transformations, giving a functor between the model categories.

</div>

## Chapter 56

[Back to the chapter exercises](56_idempotents_karoubi_envelopes_and_absolute_colimits.md#exercises)

<div data-mb-solution="ct-56-1-answer" data-mb-for="ct-56-1">

**Solution 56.1.** An idempotent is an endomorphism $e:X\to X$ satisfying $e^2=e$.

</div>

<div data-mb-solution="ct-56-2-answer" data-mb-for="ct-56-2">

**Solution 56.2.** An idempotent $e$ splits if there are maps $r:X\to Y$ and $s:Y\to X$ with $rs=\operatorname{id}_Y$ and $sr=e$.

</div>

<div data-mb-solution="ct-56-3-answer" data-mb-for="ct-56-3">

**Solution 56.3.** The two splittings $e=sr=s'r'$ give $u=r's$ and $v=rs'$. Calculation gives $vu=\operatorname{id}$ and $uv=\operatorname{id}$.

</div>

<div data-mb-solution="ct-56-4-answer" data-mb-for="ct-56-4">

**Solution 56.4.** The objects of $\operatorname{Kar}(\mathcal C)$ are pairs $(X,e)$, where $e$ is idempotent. A morphism $f:(X,e)\to(Y,d)$ satisfies $f=dfe$.

</div>

<div data-mb-solution="ct-56-5-answer" data-mb-for="ct-56-5">

**Solution 56.5.** If $p$ is an idempotent on $(X,e)$, then $(X,p)$ is an object, and the two maps $p:(X,e)\to(X,p)$ and $p:(X,p)\to(X,e)$ give a splitting.

</div>

<div data-mb-solution="ct-56-6-answer" data-mb-for="ct-56-6">

**Solution 56.6.** The morphism condition from $(X,\operatorname{id})$ to $(Y,\operatorname{id})$ is automatic, so the hom-set is $\mathcal C(X,Y)$.

</div>

<div data-mb-solution="ct-56-7-answer" data-mb-for="ct-56-7">

**Solution 56.7.** A category is idempotent-complete if every idempotent splits.

</div>

<div data-mb-solution="ct-56-8-answer" data-mb-for="ct-56-8">

**Solution 56.8.** The embedding is fully faithful. For any $(X,e)$, the endomorphism $e$ splits in $\mathcal C$, so $(X,e)$ is isomorphic to some $(Y,\operatorname{id})$. Hence the embedding is essentially surjective.

</div>

<div data-mb-solution="ct-56-9-answer" data-mb-for="ct-56-9">

**Solution 56.9.** An absolute colimit is a colimit preserved by every functor.

</div>

<div data-mb-solution="ct-56-10-answer" data-mb-for="ct-56-10">

**Solution 56.10.** Suppose $qf=qg$, $qs=\operatorname{id}$, $ft=\operatorname{id}$, and $gt=sq$. Any map $h$ coequalizing $f,g$ satisfies $h=hft=hgt=hsq$. If $kq=h$, then $k=kqs=hs$, so the factorization is unique. Every functor preserves the four identities, so the image diagram still gives a coequalizer.

In the one-object category of the monoid $\{1,e\}$, the only candidate coequalizing $\operatorname{id}_X,e$ is $e$. But $1\circ e=e\circ e$, so the factorization is no longer unique. In the Karoubi envelope take $q=e:X\to(X,e)$, $s=e:(X,e)\to X$, and $t=\operatorname{id}_X$. Then $qs=e=\operatorname{id}_{(X,e)}$ and $et=sq=e$. The other two splitting equations hold directly, so this is an absolute coequalizer.

</div>

<div data-mb-solution="ct-56-11-answer" data-mb-for="ct-56-11">

**Solution 56.11.** An ordinary category is Cauchy complete if and only if every idempotent splits. For the general characterization by absolute weights in enriched categories, see External Theorem 56.12.

</div>

<div data-mb-solution="ct-56-12-answer" data-mb-for="ct-56-12">

**Solution 56.12.** If $\mathcal D$ is idempotent-complete, restriction along $\mathcal C\to\operatorname{Kar}(\mathcal C)$ gives an equivalence of functor categories
$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\simeq \operatorname{Fun}(\mathcal C,\mathcal D).
$$
Construct an extension by choosing splittings of idempotents in $\mathcal D$. Between any two extensions there is exactly one natural isomorphism compatible with their identifications with the original functor. See Proposition 56.13.

</div>

<div data-mb-solution="ct-56-13-answer" data-mb-for="ct-56-13">

**Solution 56.13.** The category $\operatorname{Kar}(\mathcal C)$ is already idempotent-complete. The inclusion of an idempotent-complete category into its Karoubi envelope is an equivalence, so
$$
\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C).
$$

</div>

## Appendix A

[Back to the chapter exercises](A_universes_and_size.md#exercises)

<div data-mb-solution="ct-a-1-answer" data-mb-for="ct-a-1">

**Solution A.1.** We can take the object set of $\mathbf{Set}_{\mathcal U}$ to be
$\mathcal U$. If this set were $\mathcal U$-small, there would be an
$x\in\mathcal U$ in bijection with $\mathcal U$. Since
$\mathcal P(x)\in\mathcal U$ and $\mathcal U$ is transitive, this gives an injection
$\mathcal P(x)\hookrightarrow\mathcal U\cong x$, contradicting Cantor's theorem.

</div>

<div data-mb-solution="ct-a-2-answer" data-mb-for="ct-a-2">

**Solution A.2.** If $\mathcal C,\mathcal D$ are $\mathcal U$-small, then a functor is encoded by two functions
$\operatorname{Ob}(\mathcal C)\to\operatorname{Ob}(\mathcal D)$
and
$\operatorname{Mor}(\mathcal C)\to\operatorname{Mor}(\mathcal D)$
subject to equations for sources, targets, identities, and composition. Both function sets are
$\mathcal U$-small, so the subset of pairs satisfying the equations is also $\mathcal U$-small.

</div>

<div data-mb-solution="ct-a-3-answer" data-mb-for="ct-a-3">

**Solution A.3.** Choice is used to choose, simultaneously for every $D\in\mathcal D$, an object
$G(D)\in\mathcal C$ and an isomorphism $F(GD)\cong D$. By default,
$\operatorname{Ob}(\mathcal D)$ is a $\mathcal V$-small set, so the choice is over a
$\mathcal V$-small family. Full faithfulness uniquely determines the subsequent action on morphisms without another choice. If the objects formed a proper class beyond the fixed universe, the argument would require global choice, which this book does not assume.

</div>

## Appendix B

[Return to the exercises](B_simplex_category_and_nerve_details.md#exercises)

<div data-mb-solution="ct-b-1-answer" data-mb-for="ct-b-1">

**Solution B.1.** Take $\alpha(0)=0,\alpha(1)=2,\alpha(2)=2$ as an example. Its image is $\{0,2\}$. First take the surjection $[2]\to[1]$ given by $0\mapsto0,1,2\mapsto1$, then the injection $[1]\to[4]$ given by $0\mapsto0,1\mapsto2$.

</div>

<div data-mb-solution="ct-b-2-answer" data-mb-for="ct-b-2">

**Solution B.2.** For $k\in[n-2]$, both sides send $k$ to the $k$th element of $[n]$ after removing $i$ and $j$. They agree pointwise.

</div>

<div data-mb-solution="ct-b-3-answer" data-mb-for="ct-b-3">

**Solution B.3.** The horn $\Lambda_1^3$ is the union of the two-dimensional faces of $\Delta^3$ except face 1. Face $i$ omits vertex $i$. Hence the missing face is $(0,2,3)$ and the other three are $(1,2,3)$, $(0,1,3)$, and $(0,1,2)$.

</div>

## Appendix C

[Back to the chapter exercises](C_universal_property_templates.md#exercises)

<div data-mb-solution="ct-c-1-answer" data-mb-for="ct-c-1">

**Solution C.1.** Suppose $(P,p_A,p_B)$ and $(Q,q_A,q_B)$ are both products of
$A,B$. The universal property of $Q$ gives a unique
$u:P\to Q$ satisfying $q_Au=p_A,q_Bu=p_B$. The universal property of $P$ gives a unique
$v:Q\to P$ satisfying $p_Av=q_A,p_Bv=q_B$. Thus $vu$ and
$\operatorname{id}_P$ agree after postcomposition with $p_A,p_B$, so $vu=\operatorname{id}_P$.
Similarly, $uv=\operatorname{id}_Q$. Any $P\to Q$ preserving both projections equals
$u$ by the universal property of $Q$. The uniqueness is therefore uniqueness among isomorphisms preserving the projections.

</div>

<div data-mb-solution="ct-c-2-answer" data-mb-for="ct-c-2">

**Solution C.2.** The free group $F(S)$ represents the functor
$G\mapsto\mathbf{Set}_{\mathcal U}(S,U G)$. The representing map
$$
\mathbf{Grp}(F(S),G)\to\mathbf{Set}_{\mathcal U}(S,UG)
$$
restricts a group homomorphism to the generators $S$. Its inverse extends a set function uniquely to a group homomorphism. For
$h:G\to H$, restricting $h\bar f$ gives $Uh\circ f$, proving naturality of the bijection in $G$.

</div>

<div data-mb-solution="ct-c-3-answer" data-mb-for="ct-c-3">

**Solution C.3.** Currying gives the bijection
$$
\mathbf{Set}_{\mathcal U}(X\times A,Y)
\cong\mathbf{Set}_{\mathcal U}(X,Y^A).
$$
It sends $f$ to $\widehat f(x)(a)=f(x,a)$, and the inverse sends $g$ to
$\check g(x,a)=g(x)(a)$. The formulas are inverse pointwise. If $u:X'\to X$, then
$\widehat{f(u\times\operatorname{id}_A)}=\widehat f\,u$. If
$v:Y\to Y'$, then $\widehat{vf}=v^A\widehat f$, so the bijection is natural in both variables.
The unit is the transpose given by $x\mapsto(a\mapsto(x,a))$, and the counit is the evaluation map
$Y^A\times A\to Y$.

</div>

## Appendix E

[Return to the exercises](E_higher_categorical_technical_models.md#exercises)

<div data-mb-solution="ct-e-1-answer" data-mb-for="ct-e-1">

**Solution E.1.** An element of $(\Delta^0\star\Delta^0)_n$ specifies an initial segment of $[n]$ and its complementary final segment. Either may be empty. Send the first to $0$ and the second to $1$ to get an order-preserving map $[n]\to[1]$. Both descriptions restrict along order-preserving maps by pulling back the two segments, so the bijections give an isomorphism of simplicial sets.

</div>

<div data-mb-solution="ct-e-2-answer" data-mb-for="ct-e-2">

**Solution E.2.** An object of $C_{/x}$ is a map $\Delta^0\star\Delta^0\cong\Delta^1\to C$ sending the right-hand vertex to $x$. Thus the objects are the edges $y\to x$ of $C$ with target $x$.

</div>

<div data-mb-solution="ct-e-3-answer" data-mb-for="ct-e-3">

**Solution E.3.** A Kan complex has fillers for all horns $\Lambda_i^n\to\Delta^n$, hence the required inner horn fillers of a quasi-category.

</div>

<div data-mb-solution="ct-e-4-answer" data-mb-for="ct-e-4">

**Solution E.4.** The marking $C^\natural$ marks all equivalence edges, $C^\sharp$ marks all $1$-simplices, and $C^\flat$ marks only degenerate edges. They satisfy $C^\flat\subseteq C^\natural\subseteq C^\sharp$.

</div>

<div data-mb-solution="ct-e-5-answer" data-mb-for="ct-e-5">

**Solution E.5.** Let $p:E\to B$ be an ordinary functor with prescribed last edge $e:x\to y$. The horn $\Lambda_2^2$ upstairs also supplies $g:z\to y$, and the base triangle specifies $\beta:p(z)\to p(x)$ satisfying $p(e)\beta=p(g)$. A filler amounts to an edge $h:z\to x$ with $p(h)=\beta$ and $eh=g$. If $e$ is an ordinary $p$-Cartesian morphism, its universal property yields a unique $h$. The composition equation determines the triangle in the nerve.

</div>

<div data-mb-solution="ct-e-6-answer" data-mb-for="ct-e-6">

**Solution E.6.** A marked simplicial set marks edges, namely $1$-simplices. A scaled simplicial set marks $2$-simplices. The first records equivalence or Cartesian edges, while the second records invertibility and coherence at the level of $2$-morphisms.

</div>

<div data-mb-solution="ct-e-7-answer" data-mb-for="ct-e-7">

**Solution E.7.** The data are three objects, three $1$-morphisms $f_{01},f_{12},f_{02}$, and a comparison $2$-morphism $f_{02}\Rightarrow f_{12}f_{01}$. The thin marking means that the comparison $2$-morphism is invertible.

</div>

<div data-mb-solution="ct-e-8-answer" data-mb-for="ct-e-8">

**Solution E.8.** An ordinary directed graph can record the two arrows $f$ and $g$. An adjunction also needs a unit $\eta:\operatorname{id}\Rightarrow gf$, a counit $\varepsilon:fg\Rightarrow\operatorname{id}$, and the triangle identities, which involve $2$-morphisms and their relations. Thus $2$-dimensional data are required.

</div>
