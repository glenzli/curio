# Solutions to the Comprehensive Problems

Find solutions by problem number. Each solution links back to its problem. [All comprehensive problems](COMPREHENSIVE_EXERCISES.md)

## Comprehensive Problem 1

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-1)

<div data-mb-solution="ct-comprehensive-1-answer" data-mb-for="ct-comprehensive-1">

1. For a finite diagram $D:\mathcal J\to\mathcal C$, put
   $$
   P=\prod_{j\in\operatorname{Ob}\mathcal J}D(j),\qquad
   Q=\prod_{\alpha:j\to k}D(k).
   $$
   The $\alpha:j\to k$-components of the two morphisms $s,t:P\rightrightarrows Q$ are $D(\alpha)p_j$ and $p_k$, respectively. Take their equalizer $E\to P$. Then $E$ is the limit.
2. If $\theta:D\Rightarrow D'$ is a natural transformation between diagrams, the product properties give maps $P\to P'$ and $Q\to Q'$ compatible with $s,t$. The equalizer property then gives $E\to E'$. This is functoriality of the limit in the diagram.
3. A pullback is the limit of $A\to C\leftarrow B$. In the preceding construction it is the equalizer of the two maps $f p_A,g p_B:A\times B\rightrightarrows C$ from $A\times B$.

</div>

## Comprehensive Problem 2

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-2)

<div data-mb-solution="ct-comprehensive-2-answer" data-mb-for="ct-comprehensive-2">

1. The transpose of a function $h:A\times X\to Y$ sends $x$ to $a\mapsto h(a,x)$. Pointwise evaluation of this family recovers $h$. Precomposing along $u:X'\to X$ replaces $x$ in the formula by $u(x')$. Postcomposing along $v:Y\to Y'$ postcomposes each function in the family with $v$. This gives naturality in both variables.
2. Transposing $\operatorname{id}_{A\times X}$ and $\operatorname{id}_{Y^A}$ gives $\eta_X(x)(a)=(a,x)$ and $\varepsilon_Y(a,\phi)=\phi(a)$. For example, $\varepsilon_{F X}\circ F(\eta_X)$ sends $(a,x)$ to $(a,\eta_X(x))$ and then evaluates to give $(a,x)$.
3. The original coequalizer identifies $a,b$, giving $\{*\}$. The product then gives the two elements $(0,*),(1,*)$. If we take the product first, the relation identifies only $(i,a)$ with $(i,b)$, giving one class for each $i=0,1$. Sending class $i$ to $(i,*)$ gives the canonical comparison bijection.
4. In general, suppose $q:B\to Q$ is a coequalizer of $u,v:C\rightrightarrows B$. For each $Y$, the adjunction gives $\mathcal D(FQ,Y)\cong\mathcal C(Q,GY)$, where the left and right adjoints take values in $\mathcal D,\mathcal C$, respectively. The right-hand side is the equalizer of $\mathcal C(B,GY)\rightrightarrows\mathcal C(C,GY)$ induced by precomposition with $u,v$. By naturality of the adjunction, this is exactly the equalizer required for $Fu,Fv$ in $\mathcal D$. Thus $Fq$ is a coequalizer. In this problem $F$ sends a singleton to a two-element set, so it fails to preserve the terminal object.

</div>

## Comprehensive Problem 3

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-3)

<div data-mb-solution="ct-comprehensive-3-answer" data-mb-for="ct-comprehensive-3">

1. By Yoneda, a map $y0\to P$ amounts to one of the choices $a,b$, and a map $y1\to P$ to one of $u,v$. Precomposing with $y0\to y1$ corresponds to $P(1)\to P(0)$, which sends both choices to $a$.
2. The nonidentity arrows in the category of elements are $(0,a)\to(1,u)$ and $(0,a)\to(1,v)$. The object $(0,b)$ forms a separate component. The colimit is $(y1\sqcup_{y0}y1)\sqcup y0$. At $1$ the two copies of $y1$ give one point each, and the two occurrences of $y0$ evaluate to the empty set. At $0$ the pushout glues together the restrictions of the two copies of $y1$ as the point $a$, and the coproduct contributes the additional point $b$.
3. Write $r:P(0)\to P(0)$ and $s:P(1)\to P(1)$ for the components. Naturality is the condition $r(a)=a$. There are two choices for $r(b)$ and four choices for $s$, an arbitrary function on a two-element set, giving eight natural endomorphisms. Invertibility forces $r$ to be the identity and allows the two permutations for $s$, giving two automorphisms. The indexing functor of the density diagram relabels objects by $r,s$, with arrows still projecting to their original base arrows. The two nonidentity arrows go to the arrows with their new targets under $s$. The presheaf endomorphism thereby induces an endomorphism of the colimit.

</div>

## Comprehensive Problem 4

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-4)

<div data-mb-solution="ct-comprehensive-4-answer" data-mb-for="ct-comprehensive-4">

1. The enriched natural transformation object is
   $$
   \operatorname{Nat}_{\mathcal V}(F,G)=\int_A\mathcal B(F A,G A).
   $$
   Expand it as the equalizer of $\prod_A\mathcal B(FA,GA)\rightrightarrows\prod_{A,B}[\mathcal A(A,B),\mathcal B(FA,GB)]$. The two arrows are given by compositions induced by the enriched Hom maps of $F$ and $G$, respectively. If $\mathcal B=\mathcal V$ with its self-enrichment, the factors on the left are $[FA,GA]$.
2. For the presheaf $F:\mathcal A^{op}\to\mathcal V$,
   $$
   \operatorname{Fun}_{\mathcal V}(\mathcal A^{op},\mathcal V)(\mathcal A(-,A),F)
   =
   \int_B[\mathcal A(B,A),F(B)].
   $$
   By the closed structure, a map from a test object $X\in\mathcal V$ to this end amounts to an enriched natural family $X\otimes\mathcal A(B,A)\to F(B)$. At $B=A$, evaluate at the unit $I\to\mathcal A(A,A)$ to obtain $X\to F(A)$. Conversely, use the action of $F$, namely $F(A)\otimes\mathcal A(B,A)\to F(B)$, to construct the family. The unit law gives one inverse identity and enriched naturality gives the other. Hence the end and $F(A)$ represent the same functor.
3. Taking $\mathcal V=\mathbf{Ab}$ gives
   $$
   \operatorname{Nat}_{add}(\mathcal A(-,A),F)\cong F(A),
   $$
   as an isomorphism of abelian groups.

</div>

## Comprehensive Problem 5

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-5)

<div data-mb-solution="ct-comprehensive-5-answer" data-mb-for="ct-comprehensive-5">

1. The indexing category is discrete, so the coend is a coproduct. The Hom set $\mathcal C(c,a+b)$ is a singleton if $a+b=c$ and empty otherwise. Thus
   $$
   \begin{aligned}
   (P\star Q)_0&=(P_0\times Q_0)\sqcup(P_1\times Q_1),\\
   (P\star Q)_1&=(P_0\times Q_1)\sqcup(P_1\times Q_0).
   \end{aligned}
   $$
   The numbers of elements are $2\cdot1+1\cdot3=5$ and $2\cdot3+1\cdot1=7$, respectively.
2. The presheaf $y1$ has one element in odd degree and is empty in even degree. Thus $(y1\star P)_0\cong P_1$ and $(y1\star P)_1\cong P_0$. Applying the same formula to $P=y1$ gives a singleton concentrated in even degree, namely $y0$.
3. In a general small monoidal category, apply co-Yoneda first in $u$ and then in $v$ to obtain
   $$
   \int^{u,v}\mathcal C(u,a)\times\mathcal C(v,b)\times\mathcal C(c,u\otimes v)
   \cong\mathcal C(c,a\otimes b)
   $$
   naturally in $c$. In the discrete case, the coend quotient imposes only the relations from identity morphisms, so one can count the summands directly.

</div>

## Comprehensive Problem 6

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-6)

<div data-mb-solution="ct-comprehensive-6-answer" data-mb-for="ct-comprehensive-6">

1. The covering sieve consists of the inclusions of $U,V,W,\varnothing$ into $X$. A matching family is a pair of integers $(m,n)$ on $U,V$ that agree modulo $2$. Thus $F(X)\cong\{(m,n)\in\mathbb Z^2\mid m\equiv n\pmod 2\}$, and the two restrictions are the projections.
2. A cover of $U$ must contain $U$ itself to cover $u$. The same argument uses $v$ for a cover of $V$. The one-point open $W$ also has only the maximal covering sieve. The empty cover requires $F(\varnothing)$ to be a singleton, so all compatibility conditions come from the overlap of the first part.
3. Take the space-valued limit over the same covering sieve. Compatibility into $G(\varnothing)=*$ is contractible, so the remaining data give the homotopy pullback $*\times^h_{BC_2}*\simeq\Omega BC_2$, a discrete two-point space. Each local value has just one connected component. Taking $\pi_0$ pointwise first gives a unique ordinary matching family and loses the distinction between the two compatibility paths.

</div>

## Comprehensive Problem 7

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-7)

<div data-mb-solution="ct-comprehensive-7-answer" data-mb-for="ct-comprehensive-7">

1. The two edges of the inner horn are $\varnothing\to U$ and $U\to T$. The long edge of the filler is the inclusion $\varnothing\to T$. In general, a simplex in an ordinary nerve is determined by its string of consecutive edges. An inner horn first determines that string, and then composition supplies the remaining edges and faces, giving a unique filler. [Appendix B](B_simplex_category_and_nerve_details.md)
2. Objects and edges in $N(\mathcal C)$ are exactly the objects and morphisms of the original category. The homotopy category takes edge homotopy classes, and between any fixed endpoints there is at most one edge, so this changes nothing. By the first part, composition specified by $2$-simplices is precisely transitivity of inclusion. Thus $hN(\mathcal C)\cong\mathcal C$.
3. A cone apex must be contained in both $U,V$, hence in $U\cap V=\{b\}$. The two apices are $\varnothing,\{b\}$, and $\varnothing\to\{b\}$ gives the only nonidentity cone morphism. By Proposition E.4, $N(\mathcal C)_{/N(D)}$ is the nerve of this cone category. The cone on $\{b\}$ is terminal, so the limit cone has legs the inclusions $\{b\}\hookrightarrow U,V$.

</div>

## Comprehensive Problem 8

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-8)

<div data-mb-solution="ct-comprehensive-8-answer" data-mb-for="ct-comprehensive-8">

1. The horn $\Lambda_0^2$ omits face $0$, namely edge $12$, and supplies edges $01$ and $02$. On the specified vertices those edges are $0\to1$ and $\operatorname{id}_0$, respectively. A filler would supply $1\to0$, so the outer horn has no filler. The inner horn calculation of Problem 7 makes $N([1])$ a quasi-category, while this outer horn shows it fails the Kan condition.
2. In the one-object groupoid, take $01=s$ and $02=1$. The unknown edge $12=t$ must satisfy $ts=1$, so $t=s$. The multiplication triangle for these edges is the filler.
3. For $f:x\to y$ take vertices $(x,y,x)$ and set $01=f,02=\operatorname{id}_x$. Filling $\Lambda_0^2$ gives $g:y\to x$ with $[g][f]=1_x$. Then take $(y,x,y)$ and set $12=f,02=\operatorname{id}_y$. Filling $\Lambda_2^2$ gives $h:y\to x$ with $[f][h]=1_y$. Associativity gives $[g]=[g][f][h]=[h]$, so $[f]$ is invertible.

</div>

## Comprehensive Problem 9

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-9)

<div data-mb-solution="ct-comprehensive-9-answer" data-mb-for="ct-comprehensive-9">

1. Write $a=(0,0)$, $b=(0,1)$, and $c=(1,*)$. The nonidentity morphisms of the total category are $a\to b$, $b\to c$, and their composite $a\to c$, making the total category $[2]$. The arrow $a\to b$ covers $\operatorname{id}_0$ and the other two cover $\alpha:0\to1$.
2. Take the nerve of the total category, so its mapping spaces are discrete. For $b\to c$ and $z=a,b$, both $\operatorname{Map}(z,b)$ and the right-hand side $\operatorname{Map}(z,c)\times_{\operatorname{Map}_S(0,1)}\operatorname{Map}_S(0,0)$ of the comparison are singletons. For $z=c$, both sides are empty. Thus $b\to c$ is Cartesian. For $a\to c$ take $z=b$. The comparison then maps the empty space $\operatorname{Map}(b,a)$ to a point, since $b\to c$ cannot factor through $a$.
3. The sections $\sigma_a,\sigma_b$ take respective values $a,b$ over $0$ and common value $c$ over $1$. The maps $a\to b$ and $\operatorname{id}_c$ in the fibers give the unique nonidentity natural transformation $\sigma_a\to\sigma_b$, whose naturality equation is the composite in the triangle. The ordinary section category is isomorphic to $[1]$. The Cartesian section category is terminal, with $\sigma_b$ as its sole object.
4. The initial object of $S^{op}$ is $1$, so the limit is $F(1)=*$. The theorem on limits as sections in Chapter 19 identifies this with the category of Cartesian sections. For the pointwise right Kan extension along the unique functor $S^{op}\to *$, the comma category out of the target point is $S^{op}$ itself, so the value at the target point is the same limit.

</div>

## Comprehensive Problem 10

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-10)

<div data-mb-solution="ct-comprehensive-10-answer" data-mb-for="ct-comprehensive-10">

1. The cone of $i$ in degrees $1,0$ is $A\xrightarrow{i}B$. The map to $A$ in degree $0$ defined by $q$ gives a quasi-isomorphism $\operatorname{cofib}(i)\simeq A$. The cone of $q$ is $B\xrightarrow{q}A$, again in degrees $1,0$. Inclusion into it in degree $1$ by $i$ gives a quasi-isomorphism $A[1]\simeq\operatorname{cofib}(q)$.
2. From $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$ we get $\operatorname{fib}(i)\simeq A[-1]$ and $\operatorname{fib}(q)\simeq A$. The kernel in the heart is $H_0$ of the fiber and the cokernel is $H_0$ of the cofiber. Thus the kernel and cokernel of $i$ are $0,A$, respectively, and those of $q$ are $A,0$. The derived objects also retain nonzero homology in the degrees indicated by the shifts.
3. The cofiber triangle is $A\xrightarrow{i}B\xrightarrow{q}A\xrightarrow{\partial}A[1]$. If $\partial=0$, then the long exact sequence for maps out of $A$ gives $s:A\to B$ with $qs=\operatorname{id}_A$. Both objects are in the heart, so $s$ is an ordinary group homomorphism. But $s(1)$ has order at most $2$ and hence can only be $0$ or $2$ in $B$. Both are sent to $0$ by $q$, a contradiction.

</div>

## Comprehensive Problem 11

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-11)

<div data-mb-solution="ct-comprehensive-11-answer" data-mb-for="ct-comprehensive-11">

Use Theorem 19.7 for this example. [EXT-19](THEOREM_DEPENDENCIES.md)

1. For a small base category $S$, the theorem identifies contravariant diagrams of small categories with Cartesian fibrations over $S$ with small fibers. Natural transformations correspond to functors over the base preserving Cartesian edges.
2. Before the theorem, Section 19.1 gives the mapping-space criterion for Cartesian edges, and Section 19.3 illustrates how to read off transport between fibers using the ordinary Grothendieck construction. After the theorem, Section 19.5 identifies Cartesian sections with natural transformations from the constant terminal category to $F$, then uses an arbitrary constant test category to obtain the universal property of the limit.
3. Example 19.C and the finite construction of Problem 9 can be checked directly. Recovering the fibration from the contravariant diagram and conversely over a general base, as well as the formula for Cartesian sections deduced from that correspondence, requires this external result or an alternative proof.

</div>

## Comprehensive Problem 12

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-12)

<div data-mb-solution="ct-comprehensive-12-answer" data-mb-for="ct-comprehensive-12">

1. In the Cartesian monoidal category of sets, the multiplication and unit of the group $S_3$ make it a unital associative monoid object, hence an $E_1$-algebra by Proposition 22.Y.
2. In the unit disk, take little disks of radius $1/4$ whose centers move along $\pm\tfrac12(\cos\pi t,\sin\pi t)$ for $0\le t\le1$. The two little disks remain disjoint, and the final configuration is the initial one with the inputs swapped. The operation map of $E_2$ sends this path to a path from multiplication to multiplication with the inputs swapped.
3. In $N(\mathbf{Set})$, the space $\operatorname{Map}(S_3\times S_3,S_3)$ is discrete, so this path would force the two functions to agree. In $S_3$ one has $(12)(23)\ne(23)(12)$, so this $E_1$-structure admits no $E_2$-extension. For a general target the mapping spaces can contain nontrivial paths, giving a homotopy relating the multiplications. Higher simplices of the operation space govern its compatibility with other homotopies.

</div>

## Comprehensive Problem 13

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-13)

<div data-mb-solution="ct-comprehensive-13-answer" data-mb-for="ct-comprehensive-13">

1. Colimits of presheaves are computed pointwise. By presheaf density,
   $$
   P\cong\operatorname{colim}_{(C,x)\in\int P}yC.
   $$
   The representables satisfy
   $$
   \widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
   \cong
   \operatorname{colim}_j\widehat{\mathcal C}(yC,P_j),
   $$
   because the left side equals the pointwise value $(\operatorname{colim}_jP_j)(C)$. Finite colimits of representables give an essentially small collection of finitely presentable objects. Their finite presentability follows because finite limits of sets commute with filtered colimits. An arbitrary colimit in the density formula is a filtered colimit of partial colimits determined by finitely many objects and arrows of its diagram, as in Proposition 12.13. Thus every presheaf is a filtered colimit of this family, and the presheaf category has small colimits, so it is locally finitely presentable.
2. If a morphism $u:P\to Q$ induces bijections on maps out of all $yC$, then $u_C:P(C)\to Q(C)$ is a bijection for every $C$, so $u$ is an isomorphism. By Yoneda, mapping out of $yC$ is precisely evaluation at $C$.
3. By the first part and local presentability of $\mathcal E$, External Theorem 12.16 applies. The functor $L$ preserves all small colimits, so it has a right adjoint.

</div>

## Comprehensive Problem 14

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-14)

<div data-mb-solution="ct-comprehensive-14-answer" data-mb-for="ct-comprehensive-14">

1. The category $R\text{-}\mathbf{Mod}$ is abelian, and its small colimits are built from direct sums and coequalizers. Filtered colimits are created by the underlying sets and commute with finite limits. Hence they preserve kernels of module maps, and as colimits they preserve cokernels. Thus they preserve short exact sequences. The left regular module $R$ is a generator because an element $m\in M$ corresponds to a morphism $R\to M,\ 1\mapsto m$.
2. For $f:M\to N$,
   $$
   \operatorname{coim}(f)=M/\ker(f),\qquad
   \operatorname{im}(f)=f(M)\subseteq N.
   $$
   and the first isomorphism theorem gives $M/\ker(f)\cong f(M)$.
3. For a generator $G$ of the Grothendieck category $\mathcal A$, set $R=\operatorname{End}_{\mathcal A}(G)$. By External Theorem 13.16, $\mathcal A(G,-)$ gives a fully faithful embedding into right $R$-modules and has an exact left adjoint. Precomposition supplies the right action on the Hom sets.

</div>

## Comprehensive Problem 15

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-15)

<div data-mb-solution="ct-comprehensive-15-answer" data-mb-for="ct-comprehensive-15">

1. The mapping-space definition requires a natural equivalence for $x\in C,y\in D$,
   $$
   \operatorname{Map}_D(Fx,y)\simeq\operatorname{Map}_C(x,Gy).
   $$
2. The correspondence definition takes $H:C^{op}\times D\to\mathcal S$ and requires
   $$
   H(x,y)\simeq\operatorname{Map}_D(Fx,y)
   \simeq\operatorname{Map}_C(x,Gy).
   $$
3. The walking adjunction, expressed by a scaled nerve, gives two objects, two $1$-morphisms $F,G$, a unit $\eta:\operatorname{id}\to GF$, a counit $\varepsilon:FG\to\operatorname{id}$, and coherent $2$-dimensional data for the triangle identities.
4. An ordinary adjunction gives natural isomorphisms of Hom sets and a set-valued representation of the correspondence. Its unit and counit satisfy strict triangle identities, yielding a strict $2$-functor $\operatorname{Adj}\to\mathbf{Cat}$, which then embeds into $\mathcal{Cat}_\infty$.

</div>

## Comprehensive Problem 16

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-16)

<div data-mb-solution="ct-comprehensive-16-answer" data-mb-for="ct-comprehensive-16">

1. For $y\in X_t$, choose a Cartesian lift over $\alpha:s\to t$,
   $$
   \alpha^*y\to y.
   $$
   The contractible space of choices of Cartesian lifts determines a functor $\alpha^*:X_t\to X_s$.
2. For $z\in X_u$, the composite
   $$
   \alpha^*\beta^*z\to\beta^*z\to z
   $$
   covers $\beta\alpha$. Composites of Cartesian edges are Cartesian, so its comparison with $(\beta\alpha)^*z\to z$ is unique up to equivalence by the same universal property, giving a natural equivalence.
3. Under straightening, we have
   $$
   \operatorname{Sect}^{Cart}_S(X)\simeq\lim_{s\in S^{op}}F(s).
   $$
4. Descent data choose objects over local pieces and compatible equivalences on overlaps and higher intersections. A Cartesian fibration organizes the local categories into a family indexed by the base, and its Cartesian sections are precisely the homotopy coherent compatible choices.

</div>

## Comprehensive Problem 17

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-17)

<div data-mb-solution="ct-comprehensive-17-answer" data-mb-for="ct-comprehensive-17">

1. The graded piece $\operatorname{gr}_0K$ is $kb$ in degree $0$, and $\operatorname{gr}_1K$ is $k\bar a$ in degree $1$. The internal differentials of both pieces vanish, so the nonzero terms are $E^1_{0,0}=kb$ and $E^1_{1,0}=k\bar a$.
2. Lift the cycle $\bar a$ of the quotient complex to $a$ and take its boundary $b$ to obtain the value of the connecting map $H_1(K/F_0K)\to H_0(F_0K)$. In this two-column example it is $d^1:E^1_{1,0}\to E^1_{0,0}$, an isomorphism. The differential records that the boundary in $K$ goes from the first graded piece to the zeroth.
3. All terms of $E^2$ vanish. Convergence for a finite filtration implies that every associated graded piece of the induced filtration on $H_*(K)$ is zero, so $H_*(K)=0$. Direct calculation gives the same result because the only nonzero differential $ka\to kb$ carries one basis to the other.

</div>

## Comprehensive Problem 18

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-18)

<div data-mb-solution="ct-comprehensive-18-answer" data-mb-for="ct-comprehensive-18">

1. For a filtered diagram $F_i$,
   $$
   \operatorname{Map}_{\mathcal P(C)}(j(c),\operatorname{colim}_iF_i)
   \simeq
   (\operatorname{colim}_iF_i)(c)
   \simeq
   \operatorname{colim}_iF_i(c)
   \simeq
   \operatorname{colim}_i\operatorname{Map}_{\mathcal P(C)}(j(c),F_i).
   $$
   The first and third steps are $\infty$-Yoneda. The middle step computes the presheaf colimit pointwise.
2. Sheafification localizes presheaves to the local objects satisfying descent for covers. Bousfield localization gives local objects satisfying a mapping-space equivalence for a specified family $S$. Both are accessible localizations described by their local objects.
3. If $C,D$ are presentable, External Theorem 23.11 makes $F:C\to D$ a left adjoint if and only if it preserves all small colimits. Thus preservation of small colimits suffices for existence of the right adjoint.
4. The tensor product in $\operatorname{Pr}^L$ represents bifunctors preserving colimits separately by left adjoints in one variable. Presentable monoidal $\infty$-categories, their algebra objects, and module categories in higher algebra require tensor products compatible with colimits. The monoidal structure of $\operatorname{Pr}^L$ organizes this compatibility.

</div>

## Comprehensive Problem 19

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-19)

<div data-mb-solution="ct-comprehensive-19-answer" data-mb-for="ct-comprehensive-19">

1. A profunctor $P:\mathcal C\nrightarrow\mathcal D$ is a functor
   $$
   P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
   $$
   If $Q:\mathcal D\nrightarrow\mathcal E$, then
   $$
   (Q\circ P)(c,e)=\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
   $$
2. Evaluated at $(c,d)$, the right unit is
   $$
   \int^{d'}P(c,d')\times\mathcal D(d',d)\cong P(c,d),
   $$
   by co-Yoneda. The left unit follows the same way.
3. A functor $F:\mathcal C\to\mathcal D$ gives
   $$
   F_*(c,d)=\mathcal D(Fc,d),\qquad
   F^*(d,c)=\mathcal D(d,Fc).
   $$
   The unit comes from $\mathcal C(c,c')\to\mathcal D(Fc,Fc')$, and the counit from composition in $\mathcal D$.
4. The composition of profunctors identifies the contributions from the middle object $d$ via the coend relations. Bimodule composition $M\otimes_BN$ balances the left and right actions of the intermediate algebra $B$. These operations compose by balancing over the intermediate variable, in the homotopical or algebraic setting as appropriate.

</div>

## Comprehensive Problem 20

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-20)

<div data-mb-solution="ct-comprehensive-20-answer" data-mb-for="ct-comprehensive-20">

1. An enriched profunctor is an enriched functor
   $$
   M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
   $$
   If $N:\mathcal B\nrightarrow\mathcal C$, then
   $$
   (N\circ M)(a,c)=\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
   $$
2. An enriched functor $F:\mathcal A\to\mathcal B$ gives
   $$
   F_*(a,b)=\mathcal B(Fa,b),\qquad
   F^*(b,a)=\mathcal B(b,Fa).
   $$
   These represent the vertical morphism $F$ as horizontal generalized morphisms.
3. For the pullback square $X'\cong Y'\times_YX$ and the object $E\to X$, pushing forward then pulling back gives $Y'\times_YE$. Pulling back to $X'$ and then pushing forward gives $X'\times_XE$. The pullback isomorphism makes them naturally isomorphic.
4. An indexed category is a pseudofunctor $B^{op}\to\mathbf{Cat}$. The Grothendieck construction turns it into a fibration, and Cartesian fibrations give the $\infty$-categorical version. Alongside the fibers and reindexing functors, an equipment allows profunctors as horizontal morphisms and expresses base change through double cells.

</div>

## Comprehensive Problem 21

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-21)

<div data-mb-solution="ct-comprehensive-21-answer" data-mb-for="ct-comprehensive-21">

1. A stable presentable $\infty$-category $C$ is compactly generated if there is a small set $\mathcal G$ of compact objects for which $X=0$ if and only if all $\pi_0\operatorname{Map}(\Sigma^nG,X)$ vanish. Equivalently, the localizing subcategory generated by $\mathcal G$ is all of $C$.
2. Brown representability makes an appropriate cohomological functor representable. For a functor $F:C\to D$ and fixed $Y\in D$, if $X\mapsto\operatorname{Map}_D(FX,Y)$ satisfies the Brown conditions it is represented by an object $G(Y)$, giving the right adjoint $G$.
3. Take the localization unit $\eta_X:X\to LX$ and put $A_X=\operatorname{fib}(\eta_X)$. Since $LX\to L^2X$ is an equivalence, applying $L$ gives $LA_X=0$. Thus $A_X$ is acyclic and we have the cofiber sequence $A_X\to X\to LX$.
4. An ordinary Bousfield localization is an exact accessible localization. A smashing localization also requires an object $E$ with $LX\simeq E\otimes X$. This tensor description makes it preserve small colimits automatically and gives strong compatibility with the monoidal structure.

</div>

## Comprehensive Problem 22

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-22)

<div data-mb-solution="ct-comprehensive-22-answer" data-mb-for="ct-comprehensive-22">

1. A small dg category is a $\operatorname{Ch}(k)$-enriched category with a set of objects, Hom complexes $\mathcal A(x,y)$, composition by chain maps, and units. Define
   $$
   H^0(\mathcal A)(x,y)=H^0(\mathcal A(x,y)).
   $$
   Since composition is a chain map, it descends to degree $0$ cohomology and gives an ordinary category.
2. By dg Yoneda,
   $$
   \operatorname{Map}_{D(\mathcal A)}(h_a,M)\simeq M(a).
   $$
   For a filtered diagram $M_i$, colimits in the derived module category are computed pointwise, so
   $$
   \operatorname{Map}(h_a,\operatorname{colim}_iM_i)
   \simeq
   \operatorname{colim}_i\operatorname{Map}(h_a,M_i).
   $$
   Therefore $h_a$ is compact.
3. A quasi-equivalence gives quasi-isomorphisms of Hom complexes and essential surjectivity on $H^0$, a strong equivalence at the chain level. A Morita equivalence induces an equivalence $D(\mathcal B)\to D(\mathcal A)$. The first implies the second. Morita equivalence is coarser because it allows adjoining cones, suspensions, retracts, and perfect modules.
4. Regard $A$ as a one-object dg category. Then
   $$
   HH(A)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes A}A.
   $$
   Morita invariance says that an equivalence of the derived module categories of $A$ and $B$ yields equivalences of the corresponding Hochschild invariants. The module theory determines the invariants up to equivalence.

</div>

## Comprehensive Problem 23

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-23)

<div data-mb-solution="ct-comprehensive-23-answer" data-mb-for="ct-comprehensive-23">

1. A stable coefficient system is
   $$
   \mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}}).
   $$
   The additional six-functor data specify $f^*,f_*,f_!,f^!$, tensor product, internal Hom, base change, the projection formula, proper compatibility, recollement, and duality coherence.
2. For the square
   $$
   \begin{array}{c}
   X'\xrightarrow{g'}X\\
   \downarrow f'\quad\downarrow f\\
   Y'\xrightarrow{g}Y
   \end{array}
   $$
   the unit gives
   $$
   g^*f_*\to f'_*f'^*g^*f_*.
   $$
   Apply coherence $f'^*g^*\simeq g'^*f^*$ for the square and then the counit $f^*f_*\to\operatorname{id}$ to obtain
   $$
   g^*f_*\to f'_*g'^*.
   $$
3. If $f:X\to Y$ and $g:Y\to Z$ both satisfy the projection formula, then
   $$
   (gf)_!(A\otimes f^*g^*C)
   \simeq g_!f_!(A\otimes f^*g^*C)
   \simeq g_!(f_!A\otimes g^*C)
   \simeq g_!f_!A\otimes C
   \simeq (gf)_!A\otimes C.
   $$
4. If $j^*K=0$ and $i^*K=0$, the recollement cofiber sequence
   $$
   j_!j^*K\to K\to i_*i^*K
   $$
   vanishes at both ends, so $K=0$. Thus $j^*$ and $i^*$ are jointly conservative.
5. If $K$ is dualizable, then
   $$
   \underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM.
   $$
   Setting $M=\omega_X$ gives
   $$
   \mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)\simeq K^\vee\otimes_X\omega_X.
   $$

</div>

## Comprehensive Problem 24

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-24)

<div data-mb-solution="ct-comprehensive-24-answer" data-mb-for="ct-comprehensive-24">

1. A relative category is a pair $(\mathcal C,W)$ in which $W$ is the wide subcategory of specified weak equivalences. An $\infty$-categorical localization is a functor
   $$
   N\mathcal C\to\mathcal C[W^{-1}]
   $$
   that sends $W$ to equivalences, such that for each $D$, functors from $\mathcal C[W^{-1}]$ to $D$ correspond up to equivalence to functors from $N\mathcal C$ to $D$ sending $W$ to equivalences.
2. If $L$ and $L'$ both satisfy this universal property, use each as target for the other to obtain $L\to L'$ and $L'\to L$. Each composite agrees with the identity after precomposition with the localization map from $N\mathcal C$. Full faithfulness makes the composites equivalent to identities. Hence $L\simeq L'$.
3. A Dwyer–Kan equivalence is a simplicial functor inducing weak equivalences of mapping simplicial sets and essentially surjective on homotopy categories. The weak equivalences on mapping spaces give isomorphisms of $\pi_0$ Hom sets, hence full faithfulness on homotopy categories. Essential surjectivity completes the equivalence of homotopy categories.
4. If $\mathcal M$ is a simplicial model category, $x$ is cofibrant, and $y$ is fibrant, then
   $$
   \operatorname{Map}_{\mathcal M_\infty}(x,y)\simeq\operatorname{Map}_{\mathcal M}(x,y).
   $$
   For general model categories use cofibrant-fibrant replacement and then compute with cosimplicial or simplicial resolutions, or with hammock localization.
5. Quasi-categories allow direct constructions inside $\infty$-categories. Simplicial categories make mapping spaces and enrichment explicit, while complete Segal spaces exhibit object and morphism spaces in separate degrees. The comparison theorems identify the homotopy theory presented by all three models.

</div>

## Comprehensive Problem 25

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-25)

<div data-mb-solution="ct-comprehensive-25-answer" data-mb-for="ct-comprehensive-25">

1. An exact sequence is $A\to B\to C$ with $A\to B$ fully faithful, the composite to $C$ zero, and
   $$
   \operatorname{Kar}(B/A)\simeq C.
   $$
2. In a homotopy flat dg model, the Drinfeld quotient adjoins to each $a\in\mathcal A$ a degree $-1$ element $\varepsilon_a$ satisfying
   $$
   d\varepsilon_a=\operatorname{id}_a.
   $$
   Thus $\operatorname{id}_a$ is zero in $H^0$. Over a general commutative base ring, one can first use the homotopy flat replacement of External Theorem 30.6.
3. A split-exact sequence is a special case of an exact sequence. A localizing invariant sends an exact sequence to a fiber sequence, and in the split case the fiber sequence splits as a direct sum. Hence a localizing invariant is additive.
4. The category $\operatorname{Mot}_{\operatorname{loc}}$ has $U_{\operatorname{loc}}$ such that left adjoints $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ correspond to localizing invariants valued in $\mathcal D$. If $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$, any $E=\overline E U_{\operatorname{loc}}$ gives $E(A)\simeq E(B)$.
5. The perfect module categories of $M_n(R)$ and $R$ have a $k$-linear equivalence, giving derived Morita equivalence. Nonconnective $K$-theory and Hochschild homology relative to $k$ therefore satisfy
   $$
   K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
   $$

</div>

## Comprehensive Problem 26

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-26)

<div data-mb-solution="ct-comprehensive-26-answer" data-mb-for="ct-comprehensive-26">

1. For a stratum $i_\alpha:S_\alpha\hookrightarrow X$,
   $$
   K\in{}^pD^{\le0}\iff H^i(i_\alpha^*K)=0\quad(i>-\dim_\mathbb C S_\alpha),
   $$
   $$
   K\in{}^pD^{\ge0}\iff H^i(i_\alpha^!K)=0\quad(i<-\dim_\mathbb C S_\alpha).
   $$
2. First test zero objects. Induct on the number of strata, choosing an open stratum $j:U\hookrightarrow X$ and its closed complement $i:Z\hookrightarrow X$. If every stratum restriction vanishes, then $j^*K=0$ and the inductive hypothesis gives $i^*K=0$. The sequence
   $$
   j_!j^*K\to K\to i_*i^*K
   $$
   implies $K=0$. Each restriction is exact, so detecting zero objects also detects equivalences by taking cofibers.
3. Under the open–closed decomposition, the glued t-structure is defined by
   $$
   K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z)
   $$
   and
   $$
   K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z)
   $$
   respectively.
4. The intermediate extension is
   $$
   j_{!*}P=\operatorname{im}({}^pH^0j_!P\to{}^pH^0Rj_*P).
   $$
   If $P$ is simple and $Q\subseteq j_{!*}P$ is nonzero, the characterization of the intermediate extension gives that $j^*Q$ is nonzero. Exactness of $j^*$ then gives $j^*Q=P$, and the quotient $j_{!*}P/Q$ is supported on the closed complement. The intermediate extension has no nonzero quotient with closed support, so $Q=j_{!*}P$.
5. For finite-dimensional constructible objects with field coefficients, Verdier duality exchanges $j_!$ and $Rj_*$ and gives an exact contravariant equivalence of the perverse heart. It dualizes the forward map after taking degree-zero perverse cohomology to ${}^pH^0j_!\mathbb D_UP\to{}^pH^0Rj_*\mathbb D_UP$. An exact contravariant equivalence preserves images, so
   $$
   \mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_UP).
   $$

</div>

## Comprehensive Problem 27

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-27)

<div data-mb-solution="ct-comprehensive-27-answer" data-mb-for="ct-comprehensive-27">

1. The Bousfield class is
   $$
   \langle E\rangle=\{X\mid E\wedge X=0\}.
   $$
   The order is defined by $\langle E\rangle\le\langle F\rangle$ if $F$-acyclicity implies $E$-acyclicity.
2. Since
   $$
   (\bigvee_iE_i)\wedge X\simeq\bigvee_i(E_i\wedge X),
   $$
   the left side vanishes exactly when every $E_i\wedge X$ vanishes. The acyclic spectra therefore form the intersection of the individual acyclic classes, which corresponds to the join of the Bousfield classes.
3. Fix a prime $p$. At height $0$ take $K(0)=H\mathbb Q$. For $n\ge1$,
   $$
   K(n)_*\cong\mathbb F_p[v_n^{\pm1}],\qquad |v_n|=2(p^n-1).
   $$
   The type of a finite $p$-local spectrum is the first height $n$ at which $K(n)_*F\ne0$.
4. The thick subcategory theorem says that the nonzero thick subcategories of finite $p$-local spectra consist of spectra of type at least $n$. The original telescope conjecture compares $L_{T(n)}$ and $L_{K(n)}$. The cumulative-height formulation uses $L_n^f\to L_n$. Both comparisons hold at heights $0,1$ and fail in general at every prime and every height $n\ge2$. [External Theorem 32.13](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md)
5. For $n\ge1$, the fracture square
   $$
   \begin{array}{c}
   L_nX\to L_{K(n)}X\\
   \downarrow\quad\downarrow\\
   L_{n-1}X\to L_{n-1}L_{K(n)}X
   \end{array}
   $$
   is a pullback. If $L_{n-1}X=0$ and $L_{K(n)}X=0$, the lower-right entry also vanishes, so $L_nX=0$. The converse uses $L_{n-1}L_n\simeq L_{n-1}$ and $L_{K(n)}L_n\simeq L_{K(n)}$, since $K(0),\ldots,K(n)$ jointly detect the equivalences of $L_n$, including the equivalences for the latter two localizations.

</div>

## Comprehensive Problem 28

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-28)

<div data-mb-solution="ct-comprehensive-28-answer" data-mb-for="ct-comprehensive-28">

1. A left $D_X$-module gives an action of $\mathcal T_X$ on $M$ satisfying the Leibniz rule, equivalently a connection. The Lie bracket relations in $D_X$ force zero curvature, so the connection is flat. Conversely, a flat connection extends to a $D_X$-action.
2. For a coherent $D_X$-module $M$, choose a good filtration. The characteristic variety $\operatorname{Char}(M)$ is the support of the associated graded module in $T^*X$. Bernstein's inequality gives $\dim\operatorname{Char}(M)\ge\dim X$. Equality means that $M$ is holonomic.
3. The de Rham complex of the trivial connection is
   $$
   \mathcal O_{X^{an}}\to\Omega_{X^{an}}^1\to\cdots\to\Omega_{X^{an}}^{\dim X}.
   $$
   computed here on the analytic space. The Poincaré lemma identifies it with the constant sheaf $\mathbb C_{X^{an}}$, normalized to $\mathbb C_{X^{an}}[\dim X]$.
4. For a smooth complex algebraic variety, the normalized $\operatorname{DR}$ gives a covariant equivalence from $D^b_{\operatorname{rh}}(D_X)$ to $D^b_c(X^{an},\mathbb C)$, with constructibility on the sheaf side relative to algebraic stratifications. On the hearts, $\operatorname{DR}$ gives an equivalence between regular holonomic modules and perverse sheaves, while $\operatorname{Sol}$ gives a contravariant equivalence. Theorem 33.12 identifies $f_+$ and $f_D^!$ with $Rg_*$ and $g^!$, respectively.
5. For a smooth closed embedding $i:Z\hookrightarrow X$, the bounded regular holonomic Kashiwara equivalence identifies the $D_Z$ side with the full subcategory on the $D_X$ side whose cohomology is supported on $Z$. The functor $\operatorname{DR}$ identifies $i_+$ with the direct image along the closed embedding on the sheaf side. This subcategory is therefore the closed-support part of the recollement.

</div>

## Comprehensive Problem 29

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-29)

<div data-mb-solution="ct-comprehensive-29-answer" data-mb-for="ct-comprehensive-29">

1. A derived affine scheme is $\operatorname{Spec}A$ where $A\in\operatorname{CAlg}^{cn}$. A derived stack is a prestack $F:\operatorname{dAff}^{op}\to\mathcal S$ satisfying hyperdescent for the given topology.
2. Since $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$,
   $$
   \operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
   \simeq
   \operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
   $$
3. Define
   $$
   \operatorname{QCoh}(X)=\lim_{(\operatorname{Spec}B\to X)\in(\operatorname{dAff}_{/X})^{op}}\operatorname{Mod}_B.
   $$
   The transition functors are pullbacks of modules. If $X=\operatorname{Spec}A$, the identity is terminal in $\operatorname{dAff}_{/X}$ and therefore initial in the indexing category of the limit. The limit is thus $\operatorname{Mod}_A$.
4. For $A\to B\to C$ and a $C$-module $M$, derivations give a fiber sequence
   $$
   \operatorname{Der}_B(C,M)\to\operatorname{Der}_A(C,M)\to\operatorname{Der}_A(B,M).
   $$
   Representability and Yoneda give the cofiber sequence
   $$
   C\otimes_BL_{B/A}\to L_{C/A}\to L_{C/B}.
   $$
   For $k\to k[x]\to k$, the first term is $k\,dx$ and the middle term $L_{k/k}$ vanishes, so $L_{k/k[x]}\simeq k[1]$.
5. In characteristic zero, the category of formal moduli problems of Definition 34.16 is equivalent to the localization of dg Lie $k$-algebras at quasi-isomorphisms, allowing unbounded complexes. The underlying complex of the corresponding dg Lie algebra is $T_F[-1]$. For a derived stack over $k$, relative first-order deformations of $x$ are represented by $\operatorname{Map}_k(x^*L_{X/k},M)$. If $x^*L_{X/k}$ is perfect, its dual $T_xX$ satisfies $\operatorname{Map}_k(x^*L_{X/k},M)\simeq\Omega^\infty(T_xX\otimes_k M)$.

</div>

## Comprehensive Problem 30

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-30)

<div data-mb-solution="ct-comprehensive-30-answer" data-mb-for="ct-comprehensive-30">

1. The given map is a complex algebra homomorphism, with the source regarded as a complex algebra via the first factor. The basis $1\otimes1,1\otimes i$ maps to the linearly independent vectors $(1,1),(i,-i)$, so the map is an isomorphism. On the component indexed by $g\in\{1,\text{conjugation}\}$, the two pullbacks are along $z\mapsto z$ and $z\mapsto g(z)$. A linear isomorphism between the pullbacks is therefore equivalent to a $g$-semilinear map $\sigma_g$ on $M$. Index the components of the triple tensor product by $(g,h)$, using $z\otimes w\otimes v\mapsto z g(w)(gh)(v)$ on that component. The three double overlaps read as $g,h,gh$, so the cocycle condition is $\sigma_{gh}=\sigma_g\sigma_h$. It makes $\sigma_1=\operatorname{id}$ and gives $\sigma_{\text{conjugation}}$ as a conjugate-linear involution.
2. Take $x=(m+\sigma m)/2$ and $y=(m-\sigma m)/(2i)$. Semilinearity and $\sigma^2=\operatorname{id}$ give $\sigma x=x$, $\sigma y=y$, and $m=x+iy$. Applying $\sigma$ to such a decomposition gives $\sigma m=x-iy$, proving that the two terms are unique. This makes $\mathbb C\otimes_{\mathbb R}M^\sigma\to M$ an isomorphism. A complex-linear map compatible with $\sigma$ restricts to a real-linear map of fixed subspaces. Conversely, the unique decomposition extends a real-linear map to one that commutes with the two involutions.
3. Extension of scalars $F=\mathbb C\otimes_{\mathbb R}-$ is left adjoint to restriction of scalars $U$. Descent uses comonadicity. Check that $F$ is conservative and preserves the relevant limits. The comparison functor takes values in coalgebras for $FU$. After forgetting the complex structure, $F$ sends a real vector space to the direct sum of two copies, which is also their product. This reflects isomorphisms and preserves limits, and limits of complex vector spaces are created by the underlying real vector spaces. Thus the ordinary dual Beck theorem applies. The flat extension $\mathbb Q\otimes_{\mathbb Z}-$ sends $0\to\mathbb Z/2$ to the isomorphism $0\to0$ and therefore fails to be conservative.

</div>

## Comprehensive Problem 31

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-31)

<div data-mb-solution="ct-comprehensive-31-answer" data-mb-for="ct-comprehensive-31">

1. A neutral Tannakian category is an essentially small rigid $k$-linear abelian symmetric monoidal category $\mathcal C$ satisfying $\operatorname{End}(\mathbb 1)=k$ and equipped with a faithful exact $k$-linear symmetric monoidal fiber functor $\omega:\mathcal C\to\operatorname{Vect}_k^{fd}$.
2. The matrix coefficient coalgebra is
   $$
   \int^{X\in\mathcal C}\omega(X)^\vee\otimes\omega(X).
   $$
   It combines the matrix coefficients of all objects via the naturality relations and recovers the coordinate Hopf algebra.
3. A symmetric monoidal functor preserving small colimits sends the unit $R$ to the unit $A$ and gives a map $R\to A$ of commutative ring spectra on their endomorphism spectra. Conversely, extend scalars along this map. Free $R$-modules and their bar resolutions generate all $R$-modules. The identification on the unit extends by colimits to every module and is compatible with the tensor product. The constructions are therefore inverse on mapping spaces, using the maximal $\infty$-groupoid on the functor side. See Proposition 36.9.
4. Take a faithfully flat cover $A\to B$ of the test affine and put $B^n=B^{\otimes_A(n+1)}$. On the side of points, the stack condition gives $X(A)\simeq\lim_{[n]\in\Delta}X(B^n)$. On the side of tensor functors, fix the source $\operatorname{QCoh}(X)$, apply $\operatorname{Mod}_A\simeq\lim_{[n]\in\Delta}\operatorname{Mod}_{B^n}$ for descent of the target, and take the maximal $\infty$-groupoid. For the subspace of functors specified in Theorem 36.10, one must also check preservation of connective objects and of pseudocoherent objects.
5. Use the fiber functor at the basepoint to detect whether cohomology is concentrated in degree zero. Take the standard heart of $\operatorname{QCoh}(BG)$ and then its dualizable objects to recover the category of finite-dimensional representations with its fiber functor. Classical Tannaka duality reconstructs $G$. In the case $k=\mathbb F_2,G=C_2$, the tensor unit $k$ is dualizable. The infinite periodic resolution of this $k[C_2]$-module has differential multiplication by $g-1$, and $\operatorname{Ext}^n(k,k)$ is nonzero in every degree, so this unit is not compact. The construction uses the dualizable objects in the heart.

</div>

## Comprehensive Problem 32

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-32)

<div data-mb-solution="ct-comprehensive-32-answer" data-mb-for="ct-comprehensive-32">

1. A tt-category is a small idempotent-complete triangulated category with an exact symmetric monoidal structure. A thick tensor ideal is a thick subcategory closed under direct summands, triangles, and tensoring by arbitrary objects. A prime tensor ideal satisfies that $x\otimes y\in\mathfrak p$ implies $x\in\mathfrak p$ or $y\in\mathfrak p$.
2. The spectrum $\operatorname{Spc}(T)$ is the set of prime thick tensor ideals, and
   $$
   \operatorname{supp}(x)=\{\mathfrak p\mid x\notin\mathfrak p\}.
   $$
   By primeness, $x\otimes y\notin\mathfrak p$ holds if and only if $x,y\notin\mathfrak p$. Thus
   $$
   \operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
   $$
3. The Balmer classification assigns to a radical thick tensor ideal $I$ the Thomason subset $\bigcup_{x\in I}\operatorname{supp}(x)$. Conversely, take all objects whose supports are contained in the given subset.
4. For a commutative ring $R$,
   $$
   \operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
   $$
   The support of a perfect complex corresponds to primes at which its localization is nonzero.
5. The prime thick tensor ideals of finite $p$-local spectra are $\mathcal C_{p,n}=\{X\mid K(n-1)_*X=0\}$ for $1\le n<\infty$, and the zero ideal $\mathcal C_{p,\infty}$. The ideal $\mathcal C_{p,n}$ corresponds to chromatic type at least $n$, so the ideals form a decreasing chain in $n$.

</div>

## Comprehensive Problem 33

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-33)

<div data-mb-solution="ct-comprehensive-33-answer" data-mb-for="ct-comprehensive-33">

1. For a small stable idempotent-complete $\infty$-category $C$, the spectrum $THH(C)$ is its Hochschild trace, namely the trace of the identity bimodule in the Morita $(\infty,2)$-category.
2. The cyclic bar construction gives the $\mathbb T=S^1$-action. The cyclotomic structure further gives a $\mathbb T$-equivariant Frobenius map $X\to X^{tC_p}$ for every prime $p$, with the residual $\mathbb T/C_p$-action on the target identified via $[z]\mapsto z^p$.
3. The integral formula takes a product over all primes.
   $$
   TC(X)\simeq\operatorname{fib}\left(X^{h\mathbb T}
   \xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
   \prod_p(X^{tC_p})^{h(\mathbb T/C_p)}\right).
   $$
   If the underlying spectrum is bounded below, then $TC(X)^\wedge_p$ is the fiber of the difference of the two comparisons from $TC^-(X)^\wedge_p$ to $TP(X)^\wedge_p$.
4. The cyclotomic trace is the natural transformation $K(C)\to TC(C)$. For a map of connective $E_1$-ring spectra inducing a surjection on $\pi_0$ with nilpotent kernel, the Dundas–Goodwillie–McCarthy theorem gives an integral equivalence between relative connective $K$-theory and relative $TC$.
5. Nonconnective $K$-theory and $THH$ satisfy the axioms for localizing invariants in this book and factor through the corresponding noncommutative motives. The invariant $TC$ is Morita invariant and preserves exact sequences. Preservation of filtered colimits can fail. The cyclotomic trace is natural from algebraic $K$-theory to $TC$, and composing it with $TC\to THH$ gives the Dennis trace.

</div>

## Comprehensive Problem 34

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-34)

<div data-mb-solution="ct-comprehensive-34-answer" data-mb-for="ct-comprehensive-34">

1. A functor $F:C\to D$ is $n$-excisive if it sends strongly homotopy cocartesian $(n+1)$-cubes to homotopy Cartesian $(n+1)$-cubes. The functor $P_nF$ is the universal approximation from $F$ to an $n$-excisive functor.
2. The layer is $D_nF=\operatorname{fib}(P_nF\to P_{n-1}F)$. A functor $H$ is $n$-homogeneous if $H$ is $n$-excisive and $P_{n-1}H\simeq0$.
3. Take the homotopy pushout square given by the two wedge projections,
   $$
   \begin{array}{ccc}
   X\vee Y &\longrightarrow& X\\
   \downarrow &&\downarrow\\
   Y &\longrightarrow& 0 .
   \end{array}
   $$
   The mapping spaces into any pointed test object satisfy the pushout property, as in Solution 39.9. The functor $F$ sends the square to a pullback and $F(0)\simeq0$, so the comparison $F(X\vee Y)\to F(X)\times F(Y)$ is an equivalence and its fiber $\operatorname{cr}_2F(X,Y)$ is zero.
4. For a reduced finitary functor from pointed spaces to spectra,
   $$
   D_nF(X)\simeq\bigl(\partial_nF\wedge(\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
   $$
   If the target is pointed spaces, also apply $\Omega^\infty$ to the right-hand side.
5. For reduced $F,G$, if the outer functor $F$ preserves filtered colimits, the derivatives of the composite are $B(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G)$ with $\mathcal C$ the intermediate category. The coherent composition of derivatives gives the derivatives of the identity an operad structure, and makes the two derivatives modules over it. When the intermediate category is spectra, this operad is the unit for the composition product, so the formula simplifies to the ordinary composition product.

</div>

## Comprehensive Problem 35

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-35)

<div data-mb-solution="ct-comprehensive-35-answer" data-mb-for="ct-comprehensive-35">

1. Start with $\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S)$, apply Nisnevich sheafification, then localize at all $X\times\mathbb A^1\to X$ to obtain $\mathbf H(S)$.
2. The presheaf category is presentable. Nisnevich sheafification and $\mathbb A^1$-localization are accessible localizations, so $\mathbf H(S)$ is presentable. The local objects are exactly the Nisnevich sheaves satisfying $F(X)\simeq F(X\times\mathbb A^1)$.
3. The Tate sphere is $T=\mathbb A^1/(\mathbb A^1\setminus0)\simeq S^1\wedge\mathbb G_m$. The stable motivic homotopy category is $\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S))$.
4. For the open–closed decomposition $j:U\hookrightarrow X$ and $i:Z\hookrightarrow X$, the localization triangle is
   $$
   j_!j^*E\to E\to i_*i^*E.
   $$
   When $Z$ and $X$ are smooth over the base and $Z\hookrightarrow X$ is a closed embedding, homotopy purity gives
   $$
   X/(X\setminus Z)\simeq\operatorname{Th}(N_{Z/X}).
   $$
5. If $\mathbf{SH}(S)$ is compactly generated by suspension spectra of smooth schemes and Tate twists, an object $X$ is zero if all mapping spaces from the generators and their shifts into $X$ vanish. An equivalence is detected by the vanishing of its fiber. Conservativity of a particular realization functor additionally requires a proof that its kernel vanishes. Compact generation alone gives no such conclusion.

</div>

## Comprehensive Problem 36

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-36)

<div data-mb-solution="ct-comprehensive-36-answer" data-mb-for="ct-comprehensive-36">

1. The subobject fibration is
   $$
   \operatorname{Sub}_{\mathcal C}:\mathcal C^{op}\to\mathbf{Pos},
   $$
   It sends $X$ to $\operatorname{Sub}(X)$ and $f:X\to Y$ to pullback $f^*$, explaining reindexing of predicates by substitution.
2. For $U\hookrightarrow X$, let $\exists_f(U)$ be the image of $U\to X\xrightarrow{f}Y$. Then $\exists_f(U)\le V$ if and only if $U\le f^*V$. Thus $\exists_f\dashv f^*$.
3. The functor is $\Sigma_f(U\to X)=U\to X\xrightarrow{f}Y$, and the pullback property in the slice gives $\Sigma_f\dashv f^*$. If the base is locally Cartesian closed, $\Pi_f$ is right adjoint to $f^*$ and interprets dependent function types.
4. In a comprehension category, $\Gamma$ is a context, the objects of the fiber $\mathcal T_\Gamma$ are types in $\Gamma$, $\Gamma.A\to\Gamma$ is context extension, and a term is a section.
5. Transport of types along paths gives the canonical map $\operatorname{idtoequiv}_{A,B}:\operatorname{Id}_{\mathcal U}(A,B)\to\operatorname{Equiv}(A,B)$. Univalence says this map is an equivalence. Applying its inverse to a given type equivalence gives a path in the universe along which one can perform dependent transport.

</div>

## Comprehensive Problem 37

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-37)

<div data-mb-solution="ct-comprehensive-37-answer" data-mb-for="ct-comprehensive-37">

1. The objects of $\operatorname{Disk}_n$ are finite disjoint unions of standard framed copies of $\mathbb R^n$. The morphisms are smooth open embeddings equipped with homotopies compatible with the framings. An $E_n$-algebra is a symmetric monoidal functor $\operatorname{Disk}_n\to C$.
2. Factorization homology is
   $$
   \int_MA\simeq\operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_{n/M}}A(U).
   $$
3. The object $\operatorname{id}_{\mathbb R^n}$ is terminal in the overcategory, so $\int_{\mathbb R^n}A\simeq A$. Symmetric monoidality gives
   $$
   \int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA.
   $$
4. If $M=M_-\cup_{N\times\mathbb R}M_+$, then
   $$
   \int_MA\simeq
   \left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
   \left(\int_{M_+}A\right).
   $$
   This makes the decomposition of the manifold a relative tensor product calculation.
5. The cyclic bar construction is the nerve of the conjugation action groupoid, as in Example 42.A. The conjugation action of $C_3$ is trivial, so set-valued circle homology has three points and space-valued circle homology is the disjoint union of three copies of $BC_3$. For nonabelian Poincaré duality, $C_3$ is a grouplike $E_1$-space and $S^1$ is compact, so the compact-support condition holds automatically. This yields $\operatorname{Map}(S^1,BC_3)$.

</div>

## Comprehensive Problem 38

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-38)

<div data-mb-solution="ct-comprehensive-38-answer" data-mb-for="ct-comprehensive-38">

1. The objects of $\operatorname{ProFin}$ are profinite sets, and its covers are finite jointly surjective families. A condensed set is a set-valued sheaf on this site.
2. A discrete set $A$ gives $\underline A(S)=\operatorname{Map}_{cts}(S,A_{disc})$. A natural transformation $\underline A\to\underline B$ is uniquely determined by its function $A\to B$ on the point $*$, so the embedding is fully faithful.
3. The Grothendieck abelian structure gives generators and exact filtered colimits. On the condensed site of this chapter, the free objects associated to extremally disconnected compact spaces also form a family of compact projective generators. These test objects can be used to compute values and derived functors.
4. Solidification is the reflective symmetric monoidal localization $(-)^{\mathrm{solid}}$. The solid tensor product is $M\otimes^{\mathrm{solid}} N=(M\otimes N)^{\mathrm{solid}}$. A solid $A$-module is an $A$-module in the category of solid objects.
5. The category $D_{\mathrm{solid}}(\mathbb Z)$ is an accessible symmetric monoidal reflective localization of $D(\operatorname{Cond}(\mathbf{Ab}))$. A complex is in its essential image if and only if all its homology groups are solid. The tensor structure comes from stable presentable symmetric monoidal localization, so the relative tensor product separately preserves small colimits.

</div>

## Comprehensive Problem 39

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-39)

<div data-mb-solution="ct-comprehensive-39-answer" data-mb-for="ct-comprehensive-39">

1. The objects of $\mathcal C_T^{\operatorname{syn}}$ are contexts $\{\vec x\mid\varphi\}$ specified by Cartesian formulas. Its morphisms are Cartesian relations provably total and single-valued in $T$, modulo provable equivalence. The universal property is
   $$
   \operatorname{Lex}(\mathcal C_T^{\operatorname{syn}},\mathcal E)\simeq\operatorname{Mod}_T(\mathcal E)
   $$
   naturally in the finite-limit category $\mathcal E$.
2. A classifying topos $\mathcal E_T$ represents the 2-functor of models,
   $$
   \operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F).
   $$
3. The comparison equivalence $\Phi_\mathcal F$ sends geometric morphisms into $\mathcal E_T$ to geometric morphisms into $\mathcal E_T'$. Write $\Psi_\mathcal F$ for its quasi-inverse. Apply the comparisons to the identities of the two classifying topoi to obtain $f=\Phi_{\mathcal E_T}(\operatorname{id})$ and $g=\Psi_{\mathcal E'_T}(\operatorname{id})$. Compatibility with precomposition gives $fg\cong\Phi_{\mathcal E'_T}(g)\cong\operatorname{id}$ and $gf\cong\Psi_{\mathcal E_T}(f)\cong\operatorname{id}$, hence the equivalence.
4. The universal model $U_T$ is the model corresponding to the identity geometric morphism. An arbitrary model $M\in\operatorname{Mod}_T(\mathcal F)$ corresponds to $f:\mathcal F\to\mathcal E_T$ and satisfies $M\simeq f^*U_T$.
5. Over a finite-limit base, the Heyting fibers of a tripos have quantifier adjoints satisfying Beck–Chevalley for pullbacks. For each $X$ there is a weak power object $P_X$. Pulling its universal membership predicate back along $\operatorname{id}_X\times\chi$ gives every predicate on $X\times A$. The classifying map $\chi:A\to P_X$ need only exist. The generic predicate is the case $X=1$. The tripos-to-topos construction gives an elementary topos using partial equivalence relations and functional relations.

</div>

## Comprehensive Problem 40

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-40)

<div data-mb-solution="ct-comprehensive-40-answer" data-mb-for="ct-comprehensive-40">

1. A relation $R:X\nrightarrow Y$ is a subobject $R\hookrightarrow X\times Y$. Composition is
   $$
   S\circ R=\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr).
   $$
2. In $\mathbf{Set}$, the formula selects all $(x,z)$ for which there exists $y$ satisfying $xRy$ and $ySz$, which is ordinary relational composition.
3. The graph $\Gamma_f$ is given by $y=f(x)$, and $\Gamma_g$ by $z=g(y)$. Composition uses the unique choice $y=f(x)$, so the condition is equivalent to $z=gf(x)$, giving $\Gamma_{gf}$.
4. For a Barr-exact target $\mathcal E$ and a regular source $\mathcal C$, precomposition along the regular unit gives $\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)\simeq\operatorname{Reg}(\mathcal C,\mathcal E)$. For a finite-limit source, precomposition along the finite-limit-preserving unit gives $\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)\simeq\operatorname{Lex}(\mathcal C,\mathcal E)$. If $\mathcal C$ is already Barr-exact, the identity satisfies the first universal property, so uniqueness gives $\mathcal C_{\mathrm{ex/reg}}\simeq\mathcal C$.
5. An allegory treats objects as types and 1-morphisms as relations. Its axioms for converse, intersection, and composition abstract conjunction, existential quantification, and reversal of relations in regular logic.

</div>

## Comprehensive Problem 41

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-41)

<div data-mb-solution="ct-comprehensive-41-answer" data-mb-for="ct-comprehensive-41">

1. The cohesive string of adjunctions is
   $$
   \Pi\dashv\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}.
   $$
2. The three modalities are
   $$
   \int=\operatorname{Disc}\Pi,\qquad
   \flat=\operatorname{Disc}\Gamma,\qquad
   \sharp=\operatorname{Codisc}\Gamma.
   $$
3. If $\operatorname{Disc}$ is fully faithful, then $\Gamma\operatorname{Disc}\simeq\operatorname{id}$, so
   $$
   \flat^2=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma\simeq\operatorname{Disc}\Gamma=\flat.
   $$
4. For two sections $x,y$ of $A\to\Gamma$, the identity type is $\Gamma\times_{A\times_\Gamma A} A$, the pullback of the relative diagonal along $(x,y)$. Since $L$ preserves the pullbacks computing the relative product and identity type, the resulting object is the identity type of $Lx,Ly$ over $L\Gamma$. To retain the original context, pull back further along $\Gamma\to L\Gamma$.
5. For a constant classifying object,
   $$
   \operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
   \simeq
   \operatorname{Map}_{\mathcal S}(\Pi X,B^nA).
   $$
   Applying $\pi_0$ gives cohomology of the shape. Here $\Pi X\simeq BC_2$ and $K(\mathbb Z,1)$ is the classifying space of the one-object groupoid $B\mathbb Z$. The components of the mapping space are conjugacy classes of homomorphisms $C_2\to\mathbb Z$. Every finite-order element maps to $0$, so the cohomology set is a singleton.

</div>

## Comprehensive Problem 42

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-42)

<div data-mb-solution="ct-comprehensive-42-answer" data-mb-for="ct-comprehensive-42">

1. Near a point of stratum $p$, a conically stratified space has a stratified open neighborhood $V\times C(L)$. The factor $V$ lies along the stratum, the cone point has label $p$, and the remainder is stratified by $P_{>p}$. Along an exit path the stratum labels are nondecreasing in time.
2. To form $\operatorname{Exit}(X)$, stratify the simplex by the largest index with nonzero barycentric coordinate and take continuous maps $|\Delta^n|\to X$ respecting the labels along a nondecreasing chain of strata. For a single stratum this condition is automatic, giving the singular simplicial set that presents the fundamental $\infty$-groupoid.
3. For a conically stratified space with locally weakly contractible strata, choose presentable coefficients $C$ and require the hyperrestrictions to strata to be jointly conservative on $C$-valued hypersheaves. One example is $C=\mathcal S$. Theorem 47.11 gives
   $$
   \operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq\operatorname{Fun}(\operatorname{Exit}(X),C).
   $$
   If the relevant global and stratum sheaf categories are hypercomplete, one may use ordinary constructible sheaves on the left.
4. The gluing data are $F_U$, $F_Z$, and $F_Z\to i^*j_*F_U$. The punctured disk retracts onto the circle, so the gluing target at the closed point is the homotopy fixed point object $\operatorname{fib}(T-\operatorname{id}_M)$ for the action of $T$ on $M$. For closed-point stalk $N$, the costalk is the fiber of $N\to\operatorname{fib}(T-\operatorname{id}_M)$.
5. In the conically smooth setting, take the left Kan extension along the inclusion of the disk category of stratified basics. Restricting to smooth $n$-dimensional basics with the tangential structure for ordinary framed homology recovers the inclusion of $\operatorname{Disk}_n$, and the left Kan extension is ordinary factorization homology.

</div>

## Comprehensive Problem 43

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-43)

<div data-mb-solution="ct-comprehensive-43-answer" data-mb-for="ct-comprehensive-43">

1. Objects of $\operatorname{Alg}_n(C)$ are $E_n$-algebras, 1-morphisms are $E_{n-1}$-bimodules, and higher morphisms are given recursively by lower-level bimodules.
2. For $n=1$, the objects are associative algebras, 1-morphisms are bimodules, and composition is relative tensor product $M\otimes_BN$. For ordinary algebras, retaining all bimodule maps as 2-morphisms gives the ordinary Morita bicategory.
3. The algebras $M_n(k)$ and $k$ are Morita equivalent, so $HH_0(M_n(k))\cong HH_0(k)=k$. The off-diagonal matrix units $E_{ij}=[E_{ii},E_{ij}]$ and diagonal differences $E_{ii}-E_{jj}=[E_{ij},E_{ji}]$ span the trace-zero subspace. The trace vanishes on commutators and takes value $1$ on $E_{11}$, so it induces an isomorphism from the commutator quotient to $k$. The identity matrix maps to $n\cdot1$, which vanishes in characteristics dividing $n$.
4. Under the coefficient hypotheses of Theorem 48.9, for an $E_1$-algebra $A$ one has
   $$
   \operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A.
   $$
5. The coalgebra form of the dual is $\operatorname{Bar}^n(A)$. In $k$-modules, the algebra form is $\underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k)$. Each bar level of the unit $k$ is equivalent to $k$, and taking the linear dual still gives $k$.

</div>

## Comprehensive Problem 44

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-44)

<div data-mb-solution="ct-comprehensive-44-answer" data-mb-for="ct-comprehensive-44">

1. A prederivator is a strict 2-functor $\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}$, where $\operatorname{op}$ reverses the direction of functors. A derivator also takes disjoint unions of indexing categories to products, has jointly conservative evaluations at points, and has left and right adjoints to restriction satisfying the pointwise formulas.
2. For $u:I\to J$, the restriction functor is $u^*:\mathbb D(J)\to\mathbb D(I)$. Its left and right adjoints
   $$
   u_!\dashv u^*\dashv u_*
   $$
   are homotopy left and right Kan extensions, respectively.
3. Restricting along the unique functor $I\to *$ gives constant diagrams, so the left adjoint computes colimits of coherent diagrams. Here the homotopy pushout is $\operatorname{cofib}(A\to0)\simeq A[1]$, with $\mathbb Z$ in homological degree $1$. For a pushout directly in $hD(\mathbb Z)$, both legs go to zero objects. For any $Z$, the unique maps from the two copies of $0$ to $Z$ are automatically compatible. Thus the ordinary pushout is $0$.
4. In a stable category a homotopy pushout is also a homotopy pullback. Directly, $0\times^h_{A[1]}0\simeq\operatorname{fib}(0\to A[1])\simeq A$ recovers the apex of the original diagram.
5. Define $\mathbb D_C(I)=h\operatorname{Fun}(N(I),C)$. Since $N(*)=\Delta^0$ and $\operatorname{Fun}(\Delta^0,C)\simeq C$, we obtain $\mathbb D_C(*)\simeq hC$.

</div>

## Comprehensive Problem 45

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-45)

<div data-mb-solution="ct-comprehensive-45-answer" data-mb-for="ct-comprehensive-45">

1. A groupoid-valued prestack is a pseudofunctor $F:\mathcal C^{op}\to\mathbf{Grpd}$. A stack requires $F(U)\to\operatorname{Desc}(F,U_\bullet)$ to be an equivalence for every cover.
2. Descent data consist of local objects $x_i$, isomorphisms $\phi_{ij}$ on overlaps, and compatibility on triple intersections. The stack condition gives a global object with isomorphisms identifying its restrictions with the specified data. Once these identifications are fixed, any two global realizations have a unique isomorphism compatible with them.
3. A $G$-torsor is a sheaf locally isomorphic to the regular action of $G$. The groupoid $BG(U)$ consists of $G$-torsors on $U$.
4. The pointed set $H^1(U,G)$ consists of isomorphism classes of $G$-torsors, with the trivial torsor as basepoint. For a sheaf $A$ of abelian groups, $H^2(U,A)$ classifies $A$-gerbes with fixed band. The zero class corresponds to a neutral gerbe, that is, one with a global object on $U$. Choosing such an object identifies the gerbe with the stack of torsors for its automorphism group $A$.
5. The nerve of a groupoid is a 1-truncated space. Natural transformations in the 2-category of groupoids are invertible. Taking the nerve pointwise sends a pseudofunctor and its compatibility isomorphisms to a space-valued diagram. The descent equivalences for covers carry over in the same way, so groupoid-valued stacks correspond to 1-truncated objects among space-valued stacks. See Theorem 50.15.

</div>

## Comprehensive Problem 46

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-46)

<div data-mb-solution="ct-comprehensive-46-answer" data-mb-for="ct-comprehensive-46">

1. An object of $\operatorname{Desc}(p)$ consists of $X\to E$ together with $\pi_1^*X\simeq\pi_2^*X$ satisfying the cocycle condition.
2. A morphism $p$ is an effective descent morphism if the comparison functor $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$ equipping pullbacks with canonical descent data is an equivalence. The pullback functor $p^*$ itself takes values in $\mathcal C_{/E}$.
3. The adjunction $\Sigma_p\dashv p^*$ gives the monad $T=p^*\Sigma_p$. A $T$-action transports a fiber object between the two ends of the kernel pair. The unit law gives the identity on the diagonal, and the multiplication law gives the composition condition on the triple fiber product. Exchanging the two ends gives inverse transport. Thus the algebra category is the category of descent data. Monadicity of $p^*$ therefore gives precisely
   $$
   \mathcal C_{/B}\simeq\operatorname{Alg}_T(\mathcal C_{/E})\simeq\operatorname{Desc}(p),
   $$
   which is effective descent. In a Barr-exact category, the effective descent morphisms are precisely the regular epimorphisms. See Theorem 51.6.
4. A trivial covering is an extension whose unit naturality square is a pullback. An extension is a covering if some monadic extension pulls it back to a trivial covering. Monadicity is tested in the slices formed from the specified class of extensions. A normal extension is a monadic extension that splits itself.
5. For a finite Galois extension $L/K$, we have $L\otimes_KL\cong\prod_{\sigma\in G}L$. The descent isomorphism amounts to a semilinear automorphism for each $\sigma$, and the cocycle condition gives the group action law.

</div>

## Comprehensive Problem 47

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-47)

<div data-mb-solution="ct-comprehensive-47-answer" data-mb-for="ct-comprehensive-47">

1. In a locally Cartesian closed category, the string $I\xleftarrow{s}E\xrightarrow{p}B\xrightarrow{t}J$ defines
   $$
   P=\Sigma_t\Pi_ps^*:\mathcal C_{/I}\to\mathcal C_{/J}.
   $$
   In sets, take $I=J=1$. The positions for the two shapes are the empty set and an ordered two-point set. The functor $\Pi_p$ collects the labelings for each shape, and $\Sigma_t$ forms their disjoint union, giving $1\sqcup X^2$.
2. The nullary shape maps to the pair of two nullary shapes. For the binary shape, the comparison sends $((u,v),(u',v'))$ to $((u,u'),(v,v'))$. The target fiber product requires the two labelings to have the same shape, so the map is a bijection for each shape. Both sides have $1+4\cdot9=37$ elements.
3. Define a species $F:\mathbf{FinBij}\to\mathbf{Set}$ taking a singleton at cardinalities $0,2$ and the empty set elsewhere. Its analytic functor is
   $$
   \widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
   $$
   The transposition for the binary shape exchanges the two input positions simultaneously, so its orbits are multisets of size two. Thus $\widehat F=Q$.
4. The source has $1+\binom{7}{2}=22$ elements. The binary part of the target consists of pairs of multisets, giving $3\cdot6$ possibilities, or $19$ including the nullary shape. If one side has a repeated label there is a unique pairing. If the labels on each side are distinct there are two pairings. For example $[0,1]$ and $[a,b]$ have preimages $\{(0,a),(1,b)\}$ and $\{(0,b),(1,a)\}$. There are exactly three such target points, corresponding to the choices of two distinct labels from $V$.
5. An algebra for the functor $X\mapsto1+X$ consists of a set $A$, a point $a\in A$, and a successor function $s:A\to A$. A morphism $\mathbb N\to A$ preserving these structures must send $n$ to $s^n(a)$, and this formula indeed gives an algebra morphism. Existence and uniqueness show that $\mathbb N$ is the initial algebra.

</div>

## Comprehensive Problem 48

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-48)

<div data-mb-solution="ct-comprehensive-48-answer" data-mb-for="ct-comprehensive-48">

1. An $\infty$-cosmos is a simplicially enriched category equipped with mapping quasi-categories, equivalences, isofibrations, cotensors, and the required pullbacks.
2. The homotopy 2-category $\mathcal K_2$ has the objects of $\mathcal K$ and Hom categories
   $$
   \mathcal K_2(A,B)=h\operatorname{map}_{\mathcal K}(A,B).
   $$
3. An equivalence is a morphism that is an equivalence in $\mathcal K_2$. Isofibrations are the class specified by the axioms. An adjunction is an adjunction in $\mathcal K_2$.
4. If $f\dashv u$ and $c$ represents the colimit of $D$, then
   $$
   \mathcal K_2(fc,y)\cong\mathcal K_2(c,uy)\cong\lim\mathcal K_2(D-,uy)\cong\lim\mathcal K_2(fD-,y).
   $$
   Hence $fc$ represents the colimit of $fD$.
5. Adjunctions, limits, Kan extensions, and modules are expressed through the structure of an $\infty$-cosmos. Their theorems can therefore be transported between equivalent models, giving model independence.

</div>

## Comprehensive Problem 49

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-49)

<div data-mb-solution="ct-comprehensive-49-answer" data-mb-for="ct-comprehensive-49">

1. The notation $f\perp g$ means every commutative square with left edge $f$ and right edge $g$ has a unique diagonal filler. The class ${}^\perp\mathcal S$ consists of morphisms left orthogonal to $\mathcal S$, and $\mathcal S^\perp$ of morphisms right orthogonal to $\mathcal S$.
2. An orthogonal factorization system $(\mathcal E,\mathcal M)$ requires a factorization $me$ of every morphism and $\mathcal E={}^\perp\mathcal M$ and $\mathcal M=\mathcal E^\perp$. For two factorizations $me=m'e'$, the relations $e\perp m'$ and $e'\perp m$ give inverse comparisons. The uniqueness of the fillers makes the comparisons unique.
3. Every function factors as a surjection onto its image followed by the inclusion into its codomain. In a square with a surjection and an injection, choose a preimage under the surjection to define the filler. Injectivity gives well-definedness, and surjectivity then gives uniqueness.
4. An object $X$ is $\mathcal S$-local exactly when for each $s:A\to B$ the map $\mathcal C(B,X)\to\mathcal C(A,X)$ is a bijection. This is equivalent to $s\perp(X\to1)$.
5. A weak factorization system also requires each class to be characterized by the existence of lifts against the other. For an orthogonal factorization system, take $f=m e$ with the left lifting property. Lifting gives $s$ satisfying $sf=e$ and $ms=\operatorname{id}$. Uniqueness of the filler for $e\perp m$ forces $sm=\operatorname{id}$, so $f$ is in the left class. A dual argument gives the right class, with the original factorizations still available.

</div>

## Comprehensive Problem 50

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-50)

<div data-mb-solution="ct-comprehensive-50-answer" data-mb-for="ct-comprehensive-50">

1. A sketch is a small category with specified cones and cocones. A model is a functor sending the specified cones to limit cones and the specified cocones to colimit cocones.
2. With no cones or cocones specified, the model condition is vacuous and the category of models is $\operatorname{Fun}(\mathcal S,\mathcal C)$.
3. A finite-product theory is a small category with finite products, and a model preserves these products. A group object is specified by $m,e,i$ and the commuting diagrams for the group axioms, all expressible using finite products.
4. A doctrine specifies the theories and their structure-preserving functors. Requiring model functors of a given underlying theory to preserve additional specified structure adds conditions on the models.
5. A small category has objects, morphisms, source and target maps, identities, and composition. The domain of composition is the pullback $M\times_OM$, and associativity and the unit laws are equations on finite-limit diagrams. Thus a finite-limit sketch presents these data. Its $\mathbf{Set}_{\mathcal U}$-models and natural transformations are the $\mathcal U$-small categories and functors, and their category is locally finitely presentable by Theorem 55.12.

</div>

## Comprehensive Problem 51

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-51)

<div data-mb-solution="ct-comprehensive-51-answer" data-mb-for="ct-comprehensive-51">

1. The identity and both constant functions are idempotent. The permutation exchanging $0,1$ squares to the identity, so the three listed functions are all the idempotents. If the splitting object were still $X$, then $rs=\operatorname{id}_X$ would make $r,s$ inverse bijections, forcing $sr$ to be the identity. In $\mathbf{Set}$, take $Y=\{0\}$ with $r$ the unique map to $Y$ and $s$ the inclusion.
2. If $e=sr=s'r'$ with $rs=\operatorname{id}_Y$ and $r's'=\operatorname{id}_{Y'}$, define $u=r's$ and $v=rs'$. Substituting the splitting identities gives $vu=\operatorname{id}_Y$, $uv=\operatorname{id}_{Y'}$, $ur=r'$, and $s'u=s$. Finally, any $u$ satisfying $ur=r'$ must equal $urs=r's$, so the compatible isomorphism is unique.
3. A morphism $f:(X,d)\to(X,d')$ satisfies $f=d'fd$, so its image lies in $\operatorname{im}(d')$ and its restriction to $\operatorname{im}(d)$ determines it. Given any function between the images, use $d$ to project to the source image, apply the function, and include back into $X$. This gives the unique $f$. Restriction preserves identities and composition and is therefore fully faithful. The objects fall into two classes. The two constant idempotents give isomorphic singletons, and the identity idempotent gives the two-element set.
4. If $p$ is an idempotent on $(X,d)$, then $p^2=p$ and $dp=pd=p$. Use the same underlying function $p$ for the morphism into $(X,p)$ and the morphism back. One composite is the identity $p$ of that object, and the other is the idempotent to be split on $(X,d)$.
5. In $\mathcal C$, a candidate coequalizer of $\operatorname{id}_X,e$ must be constant. For any such $q$, two functions agreeing on $q(X)$ and differing at the other point give the same constant function after composition with $q$. This constant function coequalizes the original two arrows but factors in two ways. In $\operatorname{Kar}(\mathcal C)$ take $q=e:(X,\operatorname{id})\to(X,e)$, $s=e:(X,e)\to(X,\operatorname{id})$, and $t=\operatorname{id}_X$. The splitting identities are $q\operatorname{id}_X=qe$, $qs=\operatorname{id}_{(X,e)}$, $\operatorname{id}_Xt=\operatorname{id}_X$, and $et=sq$. Every functor preserves these identities, so this coequalizer is absolute.

</div>

## Comprehensive Problem 52

[Return to the problem](COMPREHENSIVE_EXERCISES.md#comprehensive-problem-52)

<div data-mb-solution="ct-comprehensive-52-answer" data-mb-for="ct-comprehensive-52">

1. The functor $U:\mathcal I\to\mathcal J$ is cofinal if each $j/U$ is nonempty and connected. If $L\dashv U$, the unit $\eta_j:j\to ULj$ gives an initial object in $j/U$. Thus $j/U$ is nonempty and connected, so $U$ is cofinal.
2. The pointwise formula gives
   $$
   (\operatorname{Lan}_KF)(d)\cong\operatorname{colim}_{K/d}F\pi.
   $$
   If $V_d:\mathcal I_d\to K/d$ is cofinal, the cofinality theorem in Chapter 3 gives
   $$
   \operatorname{colim}_{K/d}F\pi\cong\operatorname{colim}_{\mathcal I_d}F\pi V_d.
   $$
3. A reflective subcategory is a full subcategory $I:\mathcal A\hookrightarrow\mathcal C$ with $L\dashv I$. If $C=\operatorname{colim}ID$, then
   $$
   \mathcal A(LC,A)\cong\mathcal C(C,IA)
   \cong\lim_j\mathcal C(IDj,IA)
   \cong\lim_j\mathcal A(Dj,A),
   $$
   Thus $LC$ is the colimit in $\mathcal A$.
4. The Kleisli category $\mathcal C_T$ has Hom sets $\mathcal C(X,TY)$. The functor $J:\mathcal C\to\mathcal C_T$ is given by the unit, with $G_T(Y)=TY$ and $G_T(f)=\mu_YTf$ for the right adjoint. The natural equality
   $$
   \mathcal C_T(JX,Y)=\mathcal C(X,TY)=\mathcal C(X,G_TY)
   $$
   gives $J\dashv G_T$, with induced monad $G_TJ=T$ and multiplication $\mu$.
5. The free algebra is $F^TX=(TX,\mu_X)$ and the forgetful functor is $U^T$. The adjunction bijection
   $$
   \mathcal C^T(F^TX,(A,a))\cong\mathcal C(X,A)
   $$
   sends an algebra morphism $h$ to $h\eta_X$. Its inverse sends $k$ to $aTk$. By this bijection,
   $$
   \mathcal C^T(F^TX,F^TY)\cong\mathcal C(X,TY)=\mathcal C_T(X,Y),
   $$
   so $\mathcal C_T\to\mathcal C^T$ is fully faithful and takes values in the free algebras.

</div>
