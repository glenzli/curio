# Solutions to Lectures on Condensed Mathematics

By Glen Li and GPT 6.2 Sol

The chapter exercises are answered in each volume's solutions, in chapter order. Find appendix exercises by letter and exercise number. Longer solutions appear in the relevant volume.

## Volume I

[Solutions to chapter exercises](volume-1/SOLUTIONS.md#chapter-exercises)

### Appendices A–G

- A.1: For two $\kappa$-small sets $X,Y$, let $\mu=\max(|X|,|Y|,\aleph_0)<\kappa$.
  There are at most $2^\mu<\kappa$ functions between them. On the other hand, every cardinal $\lambda<\kappa$ has a representative in the skeleton, and there are exactly $\lambda$ morphisms from the point to that representative. The total morphism set has cardinality at least $\kappa$.
- A.2: The direct sum is indexed by $I=\coprod_E A(E)$, where $E$ runs over a skeleton of extremally disconnected test spaces.
  By Proposition A.4 the object set of the skeleton belongs to $\mathcal U$. Each $A(E)$ belongs to $\mathcal U$ by definition. Closure of the universe under such indexed unions makes $I$ $\mathcal U$-small.
- A.3: Write $D=|X|$. By the strong limit property, $|\mathcal P(D)|=2^{|D|}<\kappa$. Ultrafilters are subsets of
  $\mathcal P(D)$, so applying the strong limit property again yields $|\beta D|\le 2^{2^{|D|}}<\kappa$.
- A.4: The product is indexed by a discrete category, whose morphisms are precisely its identities. If
  $\kappa=\beth_\omega$, a countable product already has $\aleph_0=\operatorname{cf}(\kappa)$ indexing morphisms, exceeding the strict bound of A.5. In Counterexample A.6, the extended sections locally factor through objects of cardinality $<\kappa$, so they cannot give $\operatorname{id}_T$ on the countable product $T$.

For sites and evaluation, see [Appendix B](volume-1/SOLUTIONS.md#appendix-b) and [Appendix C](volume-1/SOLUTIONS.md#appendix-c) in the Volume I solutions.

- D.1: For open $A$, write $r(A)=\operatorname{int}\overline A$.
  The inclusions $A\subseteq r(A)\subseteq\overline A$ give $\overline{r(A)}=\overline A$, so $r(A)$ is regular open. The intersection of two regular opens is regular, since $r(U\cap V)\subseteq r(U)\cap r(V)=U\cap V$ and the reverse inclusion follows from openness of the intersection. The set $r(U\cup V)$ is the smallest regular open containing $U,V$. Thus intersection and regularized union are the meet and join. For distributivity, every point of $U\cap r(V\cup W)$ has arbitrarily small neighborhoods in $U$ meeting $V\cup W$. The whole open set therefore lies in $r((U\cap V)\cup(U\cap W))$. The least upper bound property gives the reverse inclusion. Finally, $X\setminus\overline U$ is regular open, since its closure is $X\setminus U$. Its intersection with $U$ is empty and their union is dense, so their join is $X$.
- D.2: The map $s\mapsto\{A\subseteq S:s\in A\}$ is a homeomorphism. An ultrafilter must choose exactly one singleton
  $\{s\}$ in the finite partition into singletons, which determines it by that formula. The basic open $\widehat{\{s\}}$ is the corresponding singleton, so the bijection is a homeomorphism.
- D.3: Write the Cantor set as $\{0,1\}^{\mathbb N}$. Finite prefixes give finite discrete quotients,
  so the space is profinite. Let $U$ be the union of cylinders with prefix $0^{2k}1$, where $k\ge0$. Every prefix neighborhood of the all-zero point contains such cylinders, and it also contains cylinders with an odd number of zeros before the first $1$. The latter are open and disjoint from $U$, hence disjoint from $\overline U$. The all-zero point belongs to $\overline U$ and has no neighborhood contained in $\overline U$.
- D.4: Regard the retract $Y$ as a subspace of $X$ and write $r:X\to Y$ for the retraction.
  For open $U\subseteq Y$, we have $\overline U^{\,Y}=Y\cap\overline{r^{-1}(U)}^{\,X}$. The forward inclusion follows from $U\subseteq r^{-1}(U)$. For the reverse, if $y\notin\overline U^{\,Y}$, take a neighborhood of $y$ in $Y$ disjoint from $U$ and pull it back along $r$. Because $r^{-1}(U)$ is open and $X$ is extremally disconnected, the right side is open in $Y$.

For modules, integer-valued measures, and basic homological algebra, see Volume I [Appendix E](volume-1/SOLUTIONS.md#appendix-e), [Appendix F](volume-1/SOLUTIONS.md#appendix-f), and [Appendix G](volume-1/SOLUTIONS.md#appendix-g).

### Appendices H–L

For sheafification and the horseshoe lemma, see the solutions to Volume I [Appendix H](volume-1/SOLUTIONS.md#appendix-h) and [Appendix I](volume-1/SOLUTIONS.md#appendix-i).

- J.1: Since $\neg V=\operatorname{int}(X\setminus V)$, we have $\overline{\neg V}\subset X\setminus V$. The reverse inclusion follows because $X\setminus V$ is regular closed, equal to $\overline{\operatorname{int}(X\setminus V)}$.
- J.2: A compact Hausdorff space is normal. For $x\in O$, first choose open $O_1$ with $x\in O_1\subset\overline{O_1}\subset O$, then choose $W$ with $x\in W\subset\overline W\subset O_1$. This gives $\overline{\operatorname{int}\overline W}\subset\overline{O_1}\subset O$.
- J.3: Every subset of finite discrete $X$ is regular open. Thus $\operatorname{RO}(X)=\mathcal P(X)$ and $E_X=\operatorname{Stone}(\mathcal P(X))\cong X$, with $p$ the identity homeomorphism.
- J.4: Closures of subsets of a disjoint union are computed separately on the components. Thus the disjoint union of two extremally disconnected spaces is again extremally disconnected. Either component
  is a proper closed subset and already surjects onto $X$ along $p$, so the disjoint union of two copies of the cover is reducible.
- K.1: Separatedness means sections with the same restrictions on a cover are equal. A single covering map $p:E\to X$ is a covering family.
- K.2: A finite disjoint union of compact spaces is compact. Distinct components are separated by disjoint clopen sets, and two points in the same component are separated by its Hausdorff topology.
- K.3: For $a\in A(X)$, the restriction to the extremally disconnected cover $E\to X$ of Proposition A.3 is zero.
  Lemma K.4 of Appendix K gives $a=0$. Hence $A=0$ and every map $A\to B$ is zero.
- K.4: Let $0\to A\to B\to C\to0$ be a short exact sequence of sheaves. Apply Theorem K.12 to
  $0\to A\to B$, $A\to B\to C$, and $B\to C\to0$. After evaluation at $E$, these are exact at $A(E)$, $B(E)$, and $C(E)$, respectively. The zero sheaf has value zero at $E$, so the resulting sequence of abelian groups is short exact.
- L.1: If there were a continuous lift $f:S^1\to\mathbb R$, then
  $t\mapsto f(\exp(2\pi it))$ would be a real lift of $t\mapsto g(\exp(2\pi it))$ on $[0,1]$. Two lifts differ by a continuous integer-valued function, hence a constant. Their endpoint differences all equal the winding number $m$. The two endpoints of this lift agree, giving $m=0$ in contradiction to the hypothesis.
- L.2: On the two-point discrete space $X$, set $F(X)=\{0,1\}$ and give every proper open the singleton value with unique restrictions.
  If the cover includes $X$, a matching family has a common value on every such member, and this gives a gluing. If all members are proper opens, there is a unique matching family and either global value glues it. In particular, the cover by two singletons has two gluings.
- L.3: Take open intervals of the real line, allowing unbounded endpoints, and the empty set as a basis. The intersection of two basis opens is again in the basis.
  For a cover $B=\bigcup_iB_i$ by basis opens, matching means $s_i|_{B_i\cap B_j}=s_j|_{B_i\cap B_j}$. Unique gluing for these covers gives a sheaf on the basis. The comparison theorem of Volume I reconstructs a sheaf on the whole space. On any open $O$, a section of the reconstructed sheaf is a family $s_B\in F(B)$ over basis opens $B$ contained in $O$, compatible under inclusions. [Site comparison in Volume I, Appendix B](volume-1/B_site_comparison_theorem.md#b6-restriction-and-extension-are-inverse)
- L.4: With $\mathbb Z[1/p]$, the denominators of the coordinates in the image are powers of $p$ bounded by a single power. The sequence $(1,p^{-1},p^{-2},\ldots)$ is outside the image, which is therefore proper.

### Appendix M

- M.1: Since $\mathbb Z[\underline{\{0,1\}}]\cong\mathbb Z[\underline *]\oplus\mathbb Z[\underline *]$, Hom gives $A(*)\times A(*)$.
- M.2: Apply $\operatorname{Hom}(-,A)$ to the resolution in M.4 with $n=2$. Both terms identify with $A(*)$ by evaluation on
  $1\in\mathbb Z_{\operatorname{cond}}(*)$. Precomposition by multiplication by $2$ corresponds to multiplication by $2$ on $A(*)$. The degree-$1$ cohomology is the cokernel $A(*)/2A(*)$.
- M.3: If $N$ has no $n$-torsion then $\ker(n:N\to N)=0$, so $\operatorname{Tor}_1(\mathbb Z_{\operatorname{cond}}/n,N)=0$.
- M.4: Write $L$ for derived solidification. Example M.8 first gives the ordinary derived cofiber
  $\operatorname{cofib}(n:N\to N)$. Since $L$ preserves cofibers, the solid tensor product gives $\operatorname{cofib}(n:LN\to LN)$, with the cofiber taken in the solid category. If $N$ is already solid, both copies of $N$ and their ordinary derived cofiber belong to the stable solid subcategory. In that case, the kernel and cokernel of Example M.8 apply directly. [Local object criterion in Volume II, Section 1.3](volume-2/01_solid_derived_categories.md#13-the-localization-perspective)

### Appendix N

- N.1: A finite Boolean algebra is the power set algebra of a finite set. Its ultrafilters are principal, so its Stone space is finite discrete.
- N.2: The points of $\operatorname{Stone}(\mathcal P(S))$ are ultrafilters on $S$. The basic clopens are
  $\widehat A=\{\mathfrak u:A\in\mathfrak u\}$. Principal ultrafilters embed $S$ as a discrete subspace. Every nonempty $\widehat A$ contains a principal ultrafilter from $A$, so the image is dense. For any continuous $g:S\to K$ with $S$ discrete and $K$ compact Hausdorff, send $\mathfrak u$ to the unique limit in $K$ of its pushforward by $g$. The neighborhood argument for ultrafilter limits in Volume I, Proposition A.3 shows continuity, and density gives uniqueness. This is the universal property of the Stone–Čech compactification. If $S$ is infinite, extend the cofinite filter to an ultrafilter. The extension contains no singleton, so the image is proper.
- N.3: If $f$ is injective, $b\ne0$ implies $f(b)\ne0$. Thus any nonempty basic open $U_b$ has
  nonempty preimage $U_{f(b)}$, giving density of the image. If $f(b)=f(c)$ with $b\ne c$, take $a=(b\wedge\neg c)\vee(c\wedge\neg b)$. Then $a\ne0$ but $f(a)=0$. The nonempty $U_a$ has empty preimage, so the image is not dense.
- N.4: For every finite clopen partition $\mathcal P$ of $Y$, the fibers of
  $X\xrightarrow f Y\to Y_{\mathcal P}$ give a finite clopen partition $\mathcal Q$ of $X$ after omitting empty fibers. This induces $X_{\mathcal Q}\to Y_{\mathcal P}$. The source partition depends on the chosen target quotient. If two source partitions represent the same map, their induced maps agree after passage to a common refinement. Conversely, precompose the compatible finite quotient data to get a family of continuous maps $X\to Y_{\mathcal P}$. Proposition N.13 identifies $Y$ as the inverse limit of the finite quotients, so the maps assemble uniquely to a continuous map $X\to Y$.

### Appendix O

- O.1: By definition, $\bigvee_iU_i=\operatorname{int}\overline{\bigcup_iU_i}$ contains each $U_i$. If $V$ is regular open and contains every $U_i$, inclusion of closures gives $\operatorname{int}\overline{\bigcup_iU_i}\subset V$.
- O.2. In an extremally disconnected space, a regular open set $U$ has clopen closure $\overline U$ and satisfies $U=\operatorname{int}\overline U=\overline U$. Thus the regular open sets are exactly the clopen sets. Completeness of the regular open algebra gives completeness of the clopen algebra.
- O.3. If $q:Y\to X$ is surjective, take a point in the symmetric difference of two distinct clopen sets. A preimage of that point
  distinguishes their pullbacks. If $q$ fails to be surjective, its image is closed by compactness and misses a nonempty basic clopen set.
  That set and the empty set both have empty pullback, so the inverse-image homomorphism is not injective.
- O.4. Let $s\in B(E)$. The epimorphism of sheaves $A\to B$ gives a finite cover $\{Y_i\to E\}$ and
  lifts $a_i\in A(Y_i)$ on its members. A sheaf takes finite disjoint unions to products, so the $a_i$ glue in $A(Y)$ to an element $a$
  for $Y=\coprod_iY_i$. Write $q:Y\to E$ and take a Gleason section $\sigma:E\to Y$.
  The image of $a$ is $q^*s$, so the image of $\sigma^*a$ is $s$.

### Appendix P

- P.1. A continuous $f:S\to\mathbb Z$ has finite image. Its fibers $f^{-1}(n)$ are clopen, and the finite clopen partition is realized by a single finite discrete quotient. Thus $f$ factors through that quotient.
- P.2. If the fibers of $S_{n+1}\to S_n$ have sizes $m_x$, then the rank of $Q_n$ is $|S_{n+1}|-|S_n|=\sum_x(m_x-1)$.
- P.3. A finite linear relation involves only finitely many basis elements. They all belong to some earlier $F_\alpha$, where they are already linearly independent. Thus all coefficients vanish.
- P.4. Nöbeling's theorem gives $C(S,\mathbb Z)\cong\bigoplus_I\mathbb Z$. For each profinite
  test object $T$, Proposition F.6 identifies measure sections with
  $\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))$. Evaluating on the basis gives
  $\prod_I C(T,\mathbb Z)$, compatibly with restriction in $T$. Thus one obtains the isomorphism of condensed groups
  $\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$.
  The solid structure theorem further shows that these measure objects, indexed by extremally disconnected $S$, are compact projective generators.

## Volume II

[Solutions to the main-chapter exercises](volume-2/SOLUTIONS.md#main-chapter-exercises)

### Appendix B

[Volume II, solutions to Appendix B](volume-2/SOLUTIONS.md#appendix-b)

### Appendix E

[Volume II, solutions to Appendix E](volume-2/SOLUTIONS.md#appendix-e)

### Appendix F

[Volume II, solutions to Appendix F](volume-2/SOLUTIONS.md#appendix-f)

### Appendix G

[Volume II, solutions to Appendix G](volume-2/SOLUTIONS.md#appendix-g)

### Appendix H

[Volume II, solutions to Appendix H](volume-2/SOLUTIONS.md#appendix-h)

### Appendix I

[Volume II, solutions to Appendix I](volume-2/SOLUTIONS.md#appendix-i)

### Appendix J

[Volume II, solutions to Appendix J](volume-2/SOLUTIONS.md#appendix-j)

### Appendix K

[Volume II, solutions to Appendix K](volume-2/SOLUTIONS.md#appendix-k)

### Appendix L

[Volume II, solutions to Appendix L](volume-2/SOLUTIONS.md#appendix-l)

### Appendix M

[Volume II, solutions to Appendix M](volume-2/SOLUTIONS.md#appendix-m)

### Appendix N

[Volume II, solutions to Appendix N](volume-2/SOLUTIONS.md#appendix-n)

### Appendix O

[Volume II, solutions to Appendix O](volume-2/SOLUTIONS.md#appendix-o)

### Appendix P

[Volume II, solutions to Appendix P](volume-2/SOLUTIONS.md#appendix-p)

### Appendices Q–AA

[Volume II, solutions on the structure theorems, proof appendices, and guide to the core theorems](volume-2/SOLUTIONS.md#6-exercises-on-solid-structure)

## Volume III

[Solutions to the main-chapter exercises](volume-3/SOLUTIONS.md#chapter-exercises)

### Appendix C

- C.1. On a fixed multiple intersection, delete index $a$ and then the original index $b$ ($a<b$). The sign is $(-1)^{a+b-1}$. Deleting them in the opposite order gives $(-1)^{a+b}$. Both terms restrict the same section and therefore cancel, so $d^2=0$.
- C.2. Suppose every nonempty finite intersection $U_I$ of the cover is Stein. The sheaf $\mathcal F|_{U_I}$ is still coherent, so Cartan's Theorem B gives $H^q(U_I,\mathcal F|_{U_I})=0$ for $q>0$. This is precisely Definition C.5. Proposition C.8 shows how to obtain such a cover.
- C.3. Apply two-out-of-three to $0\to\mathcal O_U\xrightarrow{\mathrm{id}}\mathcal O_U\to0\to0$ to obtain $P(0)$.
  Then for $r\ge1$ use the split short exact sequence $0\to\mathcal O_U^{r-1}\to\mathcal O_U^r\to\mathcal O_U\to0$ and induction to get $P(\mathcal O_U^r)$.
  The first two terms of the given short exact sequence satisfy $P$, so another application of two-out-of-three gives $P(\mathcal F)$.

### Appendix D

- D.1. On $\mathbb C$ one has $\bar\partial f=(\partial f/\partial\bar z)d\bar z$. Applying the differential again gives zero since $d\bar z\wedge d\bar z=0$.
- D.2. On a compact Riemann surface, $H^0(X,\mathcal O_X)^\vee\cong H^1(X,K_X)$ and $H^1(X,\mathcal O_X)^\vee\cong H^0(X,K_X)$.
- D.3. In the convention of Chapter 5, put the holomorphic top-degree form on the right. Locally write $\alpha=a\otimes e$ and $\beta=b\otimes e^\vee\otimes\theta$,
  where $a,b$ have antiholomorphic degrees $i,n-i-1$ and $\theta$ is holomorphic. The Leibniz rule gives
  $\bar\partial(a\wedge b\wedge\theta)=\bar\partial a\wedge b\wedge\theta+(-1)^ia\wedge\bar\partial b\wedge\theta$. For a vector bundle, sum over components.
  The left-hand side is the exterior derivative of an $(n,n-1)$-form because its $\partial$ term vanishes by type. Its integral is zero by Stokes' theorem. Moving one term to the other side gives the sign $(-1)^{i+1}$ in the proposition.

### Appendix E

- E.1. Use $z=X_1/X_0$, $w=1/z$, and $e_\infty=z^de_0$. A global section is a pair of sections satisfying $f_0(z)=z^df_\infty(1/z)$.
  The left side has only nonnegative powers, and the right side has only powers at most $d$. For $d\ge0$, a basis in the frame over $U_0$ is $1,z,\ldots,z^d$, corresponding over $U_\infty$ to $w^d,w^{d-1},\ldots,1$. For $d<0$ there are no common powers and the only section is zero.
- E.2. Since $\omega_{\mathbb P^1}=\mathcal O(-2)$, Serre duality gives
  $H^1(\mathbb P^1,\mathcal O(d))^\vee\cong H^0(\mathbb P^1,\mathcal O(-d-2))$.
  By E.1 the dimension is $\max(-d-1,0)$.
- E.3. Put $H=c_1(\mathcal O(1))$. Since $H^2=0$ and $c_1(T)=2H$,
  $\operatorname{ch}(\mathcal O(d))\operatorname{td}(T)=(1+dH)(1+H)=1+(d+1)H$.
  The identity $\int_{\mathbb P^1}H=1$ gives the top-degree integral $d+1$.

### Appendix H

- H.1. On $U_0$ trivialize by $X_0^d$, and on $U_\infty$ by $X_1^d$. On the intersection $X_1^d=z^dX_0^d$, so the transition function is $z^d$.
- H.2. Write the bases in the frame on $U_0$. For $d=1$, a basis of $H^0$ is $1,z$, and $H^1=0$.
  For $d=0$, a basis of $H^0$ is $1$, and $H^1=0$. For $d=-1$, both groups vanish.
  For $d=-2$ and $d=-3$, we have $H^0=0$. The respective bases of $H^1$ are $[z^{-1}]$ and $[z^{-2}],[z^{-1}]$.
- H.3. For $d\ge0$ we have $\chi=d+1$. For $d=-1$ we have $\chi=0$. For $d\le-2$ we have $\chi=0-(-d-1)=d+1$.
- H.4. Use the ordered bases $( [z^{-2}],[z^{-1}] )$ and $(1,z)$. With the normalization in Appendix H, the pairing takes the term $z^k\cdot z^j\,dz$ and extracts its coefficient of $z^{-1}dz$.
  Only when $k+j=-1$ is this coefficient $1$ rather than zero. Thus the matrix in these bases is $\begin{pmatrix}0&1\\1&0\end{pmatrix}$.

### Appendix I

- I.1. The total degree is still $p+q$. For the original convention $D=\delta+(-1)^p d$, the mixed terms have coefficients $(-1)^{p+1}$ and $(-1)^p$, respectively.
  For the new convention $D'=d+(-1)^q\delta$, the mixed terms have coefficients $(-1)^{q+1}$ and $(-1)^q$. In both cases $d\delta=\delta d$ makes the mixed terms cancel.
  In bidegree $(p,q)$, set $T=(-1)^{pq}\operatorname{id}$. Direct substitution gives $TD=D'T$.
- I.2. Exactness at the left end of the augmented complex and in degree $0$ is the unique gluing property of the sheaf. Well-order the cover indices and proceed by induction on $q\ge1$.
  Assume $\delta a=0$ for a $q$-cochain $a$, and construct a $(q-1)$-cochain $b$ along the well-order so that $\delta b=a$.
  Suppose the construction has been made for indices less than $\alpha$. Set $W=U_\alpha\cap\bigcup_{i<\alpha}U_i$, covered by the open sets $U_i\cap U_\alpha$.
  On this cover set $r_{i_0\ldots i_{q-1}}=a_{i_0\ldots i_{q-1}\alpha}-(-1)^q b_{i_0\ldots i_{q-1}}|$, where the last term is restricted to the intersection with $U_\alpha$.
  Since $\delta a=0$ and $\delta b=a$ on the earlier indices, $\delta r=0$.
  If $q=1$, glue $r$ to a section on $W$ and use flasqueness to extend it to $U_\alpha$ as $b_\alpha$.
  If $q>1$, the restriction $\mathcal F|_W$ is still flasque. By induction take $\delta s=r$ and put $b_{i_0\ldots i_{q-2}\alpha}=s_{i_0\ldots i_{q-2}}$.
  In both cases, the new components containing $\alpha$ satisfy $\delta b=a$. At a limit stage combine the components already constructed, since each tuple of indices is finite. Thus every cocycle in positive degree for the cover is a coboundary.
- I.3. Take the analytic cover by $U_0,U_\infty\simeq\mathbb C$, with intersection $\mathbb C^\times$. These open sets and their intersection are Stein, so $\mathcal O(d)$ has no higher cohomology on them.
  By Theorem I.5, cohomology is computed by the two-term Čech complex, whose differential in the $U_0$ frame is $(f_0,f_\infty)\mapsto z^df_\infty(1/z)-f_0(z)$.
  The kernel is spanned by the powers with $0\le k\le d$, and the cokernel by the Laurent terms with $d<k<0$. On the algebraic side, acyclicity for affines gives the same kernel and cokernel.
- I.4. A finite cover gives a Čech complex of finite length. Its terms can still be infinite-dimensional. For example, $1,z,z^2,\ldots$ are linearly independent on a disk.
  Cartan's Theorem B ensures that the complex computes cohomology. The dimensions of the quotients of kernels by images require a further argument. For general coherent sheaves one can use Grauert's theorem. When there is a finite global vector-bundle resolution, one can also deduce finiteness from Hodge finiteness and the long exact sequences.

### Appendix J

- J.1. For $\varphi\in(C^\vee)^k$, applying the differential twice gives $(-1)^{k+1}(-1)^{k+2}\varphi\circ d_C^2=0$.
  The shift in the target determines the sign. We have $\Phi(x)\in (D^\vee)^{i-n}$, so the differential on $(D^\vee[-n])^i$ gives
  $d(\Phi(x))(y)=(-1)^n(-1)^{i-n+1}\Phi(x)(d_Dy)=(-1)^{i+1}\langle x,d_Dy\rangle$
  for $y\in D^{n-i-1}$. Thus $\Phi(d_Cx)=d\Phi(x)$ is exactly the compatibility relation in J.1.
- J.2. All cohomology is concentrated in degree $0$. The map $\Phi$ is the linear map $C^0\to(D^0)^\vee$ given by $x\mapsto(y\mapsto\langle x,y\rangle)$.
  Being a quasi-isomorphism is equivalent to this map being an isomorphism, which is precisely perfectness of the pairing of finite-dimensional spaces.
- J.3. On a Riemann surface this gives $H^0(X,L)^\vee\cong H^1(X,L^{-1}\otimes\omega_X)$ and $H^1(X,L)^\vee\cong H^0(X,L^{-1}\otimes\omega_X)$.
- J.4. The projection formula identifies $f_!(f^*A\otimes F)$ with $A\otimes f_!F$, rewriting $\operatorname{Map}_{\mathcal C}(f_!(f^*A\otimes F),B)$ as $\operatorname{Map}_{\mathcal C}(A\otimes f_!F,B)$.

### Appendix K

- K.1. If $G$ is a quasi-inverse to an equivalence, then $G$ preserves zero objects, kernels, and cokernels, since their universal properties are preserved by equivalences.
  Kernels and cokernels characterize short exact sequences, so $G$ is exact. The same argument applies to Q.2.
- K.2. Take the long exact cohomology sequence $H^q(A)\to H^q(B)\to H^q(C)\to H^{q+1}(A)$. The dimension of each term is the sum of the dimensions of the incoming and outgoing images. Thus the alternating sum for the finite exact sequence is zero.
  In this sequence the relative signs of $H^q(A),H^q(B),H^q(C)$ are $(-1)^q,-(-1)^q,(-1)^q$, respectively. Hence $\chi(A)-\chi(B)+\chi(C)=0$.
- K.3. For $d=-2,-1,0,1$ in that order, Appendix H gives $(h^0,h^1)$ equal to $(0,1),(0,0),(1,0),(2,0)$, respectively.
  The corresponding differences are $-1,0,1,2$. In K.9, expand $(1+dH)(1+H)$ and take the coefficient of $H$ to get the same values.
- K.4. Proposition K.8 extends RR to the $K$-group provided it already holds on generators and is additive. The Chern character, Todd class, trace compatibility, and RR on generators are separate inputs to that argument.

### Appendix L

- L.1. On the domain of $\Delta_q$, take $x$. Then the equation $\Delta_qx=0$ implies $0=\|d_qx\|^2+\|d_{q-1}^\ast x\|^2$. Both terms must vanish.
  Conversely, if $x\in\ker d_q\cap\ker d_{q-1}^\ast$, both images are zero vectors in the domains of the next operators. Thus $x$ lies in the domains of both composites and substitution gives $\Delta_qx=0$.
- L.2. If $x\in\ker d_q$ and $b\in\operatorname{Dom}(d_q^\ast)$, then $\langle x,d_q^\ast b\rangle=\langle d_qx,b\rangle=0$.
  In the orthogonal decomposition of L.3, the component of $x$ in $\operatorname{im}d_q^\ast$ therefore vanishes. Conversely, $\operatorname{im}d_{q-1}$ and $\mathcal H^q$ both lie in $\ker d_q$, so
  $\ker d_q=\operatorname{im}d_{q-1}\oplus\mathcal H^q$.
- L.3. By L.8, the cohomology of the vector bundles $E_i$ on a compact complex manifold is finite-dimensional. The short exact sequence gives the exact segment
  $H^q(E_1)\xrightarrow{a}H^q(E_0)\to H^q(\mathcal F)\to H^{q+1}(E_1)\xrightarrow{b}H^{q+1}(E_0)$.
  Therefore $0\to\operatorname{coker}a\to H^q(\mathcal F)\to\ker b\to0$ is exact and its two outer terms are finite-dimensional, giving the result.
- L.4. On $\mathbb R$ take the first-order elliptic operator $T=d/dx:H^1(\mathbb R)\to L^2(\mathbb R)$.
  Its kernel is zero, since a function with zero derivative is constant and the only constant in $L^2(\mathbb R)$ is zero. For nonzero $\phi\in C_c^\infty(\mathbb R)$, put $f_R(x)=R^{-1/2}\phi(x/R)$.
  Changing variables gives $\|f_R\|_{L^2}=\|\phi\|_{L^2}$ but $\|Tf_R\|_{L^2}=R^{-1}\|\phi'\|_{L^2}\to0$.
  If the image of $T$ were closed, the bounded inverse theorem would give a continuous inverse to $T:H^1\to\operatorname{im}T$. Then $\|f_R\|_{H^1}\le C\|Tf_R\|_{L^2}$, contrary to the previous equalities.

### Appendix M

- M.1. Write $h^n(\mathcal G)=\dim H^n(X,\mathcal G)$. If $\mathcal F,\mathcal F''$ are known to have finite-dimensional cohomology, use the exact segment
  $H^{n-1}(\mathcal F'')\to H^n(\mathcal F')\to H^n(\mathcal F)$. The outgoing map from the middle term has kernel a quotient of the left term and image a subspace of the right term. Thus $h^n(\mathcal F')\le h^{n-1}(\mathcal F'')+h^n(\mathcal F)$.
  If $\mathcal F',\mathcal F$ are known to have finite-dimensional cohomology, apply the same kernel-image argument to $H^n(\mathcal F)\to H^n(\mathcal F'')\to H^{n+1}(\mathcal F')$ to get $h^n(\mathcal F'')\le h^n(\mathcal F)+h^{n+1}(\mathcal F')$. Take the negative degrees to be zero.
- M.2. Choose an infinite-dimensional vector space $V$ and put $C^0=C^1=V$ and $d^0=\operatorname{id}_V$, with all other terms zero.
  Both nonzero terms are infinite-dimensional, but $\ker d^0=0$ and $H^1=V/d^0(V)=0$.
- M.3. The functions $1,z,z^2,\ldots$ lie in $\mathcal O(\Delta)$ and are linearly independent. Hence $\mathcal O(\Delta)$ is infinite-dimensional.
- M.4. Use $F^pH^2/F^{p+1}H^2\simeq E_\infty^{p,2-p}$. In the given rectangle the only positions on the total-degree-two diagonal are $(1,1)$ and $(2,0)$, so there are at most two nonzero graded pieces.
  At $(1,1)$ there is no possible incoming or outgoing higher differential, so $E_\infty^{1,1}=E_2^{1,1}$.
  At $(2,0)$ the only possible higher differential comes from $(0,1)$ and is $d_2$. Thus $E_\infty^{2,0}=\operatorname{coker}(d_2:E_2^{0,1}\to E_2^{2,0})$.

### Appendix N

- N.1. Define $\psi(t)=e^{-1/t}$ for $t>0$ and set it to zero for $t\le0$. All its derivatives extend continuously by zero at $t=0$.
  Take $\phi_1(x)=\psi(\tfrac12-x)$ and $\phi_2(x)=\psi(x+\tfrac12)$. Their closed supports lie in $(-\infty,\tfrac12]$ and $[-\tfrac12,\infty)$, respectively, each within the designated open set.
  At each point at least one function is positive, so $\rho_i=\phi_i/(\phi_1+\phi_2)$ gives the required partition of unity.
- N.2. Restrict each component involving $l$ to $U_l\cap U_i\cap U_j$. Apply $\theta_l$ and extend by zero to $U_i\cap U_j$ as in N.4.
  For a $1$-cochain $c$, expansion gives $(\delta Kc)_{ij}=\sum_l\theta_l(c_{lj}-c_{li})$ and $(K\delta c)_{ij}=\sum_l\theta_l(c_{ij}-c_{lj}+c_{li})$. Their sum is $\sum_l\theta_l(c_{ij})=c_{ij}$.
- N.3. For the same locally finite cover, choose a family of endomorphisms witnessing fineness for each summand and combine them
  componentwise. A finite union of closed supports is closed and still lies inside the corresponding member of the cover. If $j$ and $p$ are the inclusion and projection of a direct summand, use $p\theta_i j$ for its endomorphisms. This preserves the support and sum conditions.
- N.4. Let $d:\Gamma(\mathcal G^0)\to\Gamma(\mathcal G^1)$ be the differential on sections. The complex of Theorem N.8 has terms only in degrees $0,1$, giving
  $0\to H^0(X,\mathcal F)\to\Gamma(\mathcal G^0)\xrightarrow{d}\Gamma(\mathcal G^1)\to H^1(X,\mathcal F)\to0$,
  and $H^q(X,\mathcal F)=0$ for every $q\ge2$.

### Appendix O

- O.1. On local sections use the natural map $\lambda\otimes g\mapsto(e\mapsto\lambda(e)g)$.
  In a local basis of $E$ both sides identify with $\mathcal G^{\oplus r}$. The basis and dual basis identify the map with the componentwise identity. Hence it is an isomorphism of sheaves.
- O.2: For $u:E^{-1}\to E^0$, the dual complex has $\mathcal Hom(E^0,\omega_X)$ and $\mathcal Hom(E^{-1},\omega_X)$ in degrees $0,1$, respectively.
  The differential goes from degree $0$ to degree $1$. With J.2's convention, $d(\varphi)=(-1)^{0+1}\varphi\circ u=-\varphi\circ u$.
- O.3: The cochain shift convention gives $H^i(C^\vee[-n])=H^{i-n}(C^\vee)$. Exactness of linear duality identifies this with $H^{n-i}(C)^\vee$.
  For $C=R\Gamma(X,R\mathcal Hom_X(\mathcal F,\omega_X))$, this is $\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)^\vee$.
- O.4: In the six-operation setting of Appendix J, J.8 over a point reads
  $f_*R\mathcal Hom(F,f^!\mathbf 1)\simeq R\operatorname{Hom}(f_!F,\mathbf 1)$. The functor $f_!$ acts on the object being dualized because it is left adjoint to $f^!$. The internal Hom side uses the ordinary pushforward $f_*$. For example, with $f:\mathbb R\to *$, the constant sheaf has ordinary degree-zero sections $\mathbb C$ and compactly supported degree-zero sections $0$, since a nonzero constant section is supported on the whole real line.

### Appendix P

- P.1: If $c_1(L)=x$ and $c_1(M)=y$, then $c_1(L\otimes M)=x+y$, so $\operatorname{ch}(L\otimes M)=e^{x+y}=e^xe^y$.
- P.2: On the splitting space, if $E,F$ have Chern roots $x_i,y_j$, respectively, the roots of the direct sum are the union of the two systems.
  Thus $\operatorname{td}(E\oplus F)=\prod_i(x_i/(1-e^{-x_i}))\prod_j(y_j/(1-e^{-y_j}))$, the product of the two Todd classes. The splitting principle makes pullback injective on cohomology, so the identity holds on the original space.
- P.3: Since $X$ has complex dimension $1$, the top-degree part of the product is $c_1(L)+\tfrac12c_1(T_X)$.
  The first Chern class of the complex tangent line equals the Euler class of the underlying oriented real tangent bundle. Hence $\int_Xc_1(T_X)=\chi_{\mathrm{top}}(X)=2-2g$. Integrating the first term gives $\deg L$, so the result is $\deg L+1-g$.
- P.4: Appendix P assumes Chern classes, the splitting principle, and the HRR input theorem. It proves the formal algebra and low-dimensional calculations on the two sides once these inputs are accepted.

### Appendix Q

- Q.1: The formula $\sin z=(e^{iz}-e^{-iz})/(2i)$ shows that the function is entire. It vanishes at every $k\pi$ for $k\in\mathbb Z$ but takes value $1$ at $\pi/2$. Hence it is not a polynomial.
- Q.2: An equivalence comes with a quasi-inverse $G$. Equivalences preserve the kernels, cokernels, and zero objects characterized by universal properties. Thus $G$ preserves short exact sequences and is exact. See K.1.
- Q.3: Let $F^kC=C^{\ge k}$ keep the terms in degrees $\ge k$ and their existing differentials.
  The short exact sequence is $0\to F^{k+1}C\to F^kC\to C^k[-k]\to0$. The associated triangle presents $F^kC$ as the cone of $C^k[-k-1]\to F^{k+1}C$. Start with the zero complex above the highest nonzero degree and descend finitely many times to the lowest degree to get $C$.
- Q.4: Q.5 gives degreewise isomorphisms. For a bounded coherent complex, take the finitely many truncation triangles with shifted coherent sheaves.
  Boundedness and finite dimensionality of coherent sheaf cohomology in the proper case give finitely many nonzero groups, all finite-dimensional. Hence the alternating dimension sums are comparable integers. An isomorphism of infinite-dimensional spaces gives an identification of spaces, but no integer term for the Euler characteristic.

### Appendix R

- R.1: Take a cutoff $\chi$ supported compactly in $D$ and equal to $1$ on a neighborhood of the smaller disc $D'$. Let $u=T(\chi f)$. The Cauchy–Green formula in Appendix R gives $\bar\partial u=\chi f\,d\bar z$, which equals $f\,d\bar z$ on $D'$.
- R.2: Here $\gamma_1=a$ and $\gamma_2=b$, so $H_1\alpha=T_1(\chi_1a)$ and $H_2\alpha=T_2(\chi_2b)$ are both functions.
  By R.1, $\partial_{\bar z_1}H_1\alpha=\chi_1a$ and $\partial_{\bar z_2}H_2\alpha=\chi_2b$. Restrict to the respective inner discs and wedge by $d\bar z_1$ and $d\bar z_2$ to get precisely $a\,d\bar z_1$ and $b\,d\bar z_2$ in R.2.
- R.3: R.1 solves for $\chi_j\gamma$. To get the original component $\gamma$ on the inner disc, take $\chi_j=1$ there.
  In an already eliminated direction $k$, the condition to preserve is $\partial_{\bar z_k}\gamma=0$. If the new cutoff also depends on $z_k$, differentiation introduces $(\partial_{\bar z_k}\chi)\gamma$. Unless it vanishes on the region in use, the next integration step need not preserve holomorphy in $z_k$. A cutoff depending only on the current integration variable removes that term.
- R.4: Write the $E$-valued form as the column $\alpha=(\alpha_1,\ldots,\alpha_r)^{\mathsf T}$. The differential matrix is $\operatorname{diag}(\bar\partial,\ldots,\bar\partial)$.
  If $\bar\partial_E\alpha=0$, use R.3 on the same sufficiently small polydisc to solve $\bar\partial\beta_j=\alpha_j$. The column $\beta=(\beta_1,\ldots,\beta_r)^{\mathsf T}$ then satisfies $\bar\partial_E\beta=\alpha$.

### Appendix S

- S.1: On $\mathbb P^2$, the top-degree classes are indexed by triples $a_0,a_1,a_2<0$ with $a_0+a_1+a_2=-3$.
  Only $(-1,-1,-1)$ occurs. Thus $[X_0^{-1}X_1^{-1}X_2^{-1}]$ is a basis of the one-dimensional cohomology.
- S.2: Take $j\ne0$. If $j\in I$, set $h(e_I)=(-1)^{\#\{i\in I:i<j\}}e_{I\setminus\{j\}}$.
  If $j\notin I$, set $h(e_I)=0$. The signs for adding and removing $j$ multiply to $1$. Composites involving adding or removing other vertices have opposite signs and cancel. Hence $\delta h+h\delta=\operatorname{id}$.
- S.3: For $d\ge0$, only $H^0$ contributes, so $\chi=\binom{d+3}{3}$. For $-3\le d\le-1$, all the groups vanish and one factor in the cubic polynomial also vanishes.
  For $d\le-4$, only $H^3$ is nonzero, with dimension $\binom{-d-1}{3}$. With the sign $(-1)^3$ we get $\chi=-\binom{-d-1}{3}=(d+1)(d+2)(d+3)/6$.
- S.4: Let $m_j$ be the top-degree class with exponent $-2$ on $X_j$ and $-1$ on the other two variables.
  The coefficient of $(X_0X_1X_2)^{-1}$ in $X_i m_j$ is $\delta_{ij}$, because only $i=j$ raises the unique exponent $-2$ to $-1$. With the bases ordered as $X_0,X_1,X_2$ and $m_0,m_1,m_2$, the matrix is the identity.

### Appendix T

- T.1: Order the basis of $H^0(\mathcal O(1))$ as $X_0,X_1,X_2$. For the ordered basis of $H^2(\mathcal O(-4))$ use the monomials $m_j$ with $X_j$-exponent $-2$ and other exponents $-1$.
  By T.2, $\operatorname{Tr}(X_i m_j)=\delta_{ij}$, so the matrix is $I_3$.
- T.2: We have $\omega_{\mathbb P^1}\simeq\mathcal O(-2)$. Choose $\gamma=[(X_0X_1)^{-1}]$ as basis of $H^1(\mathcal O(-2))$ and $1$ as basis of $H^0(\mathcal O)$.
  The product $1\cdot\gamma=\gamma$ has $\operatorname{Tr}(\gamma)=1$ by T.2. Thus $1\mapsto(\gamma\mapsto1)$ gives the desired duality isomorphism.
- T.3: The Euler sequence gives $\det T_{\mathbb P^1}=\mathcal O(2)$ and $\det T_{\mathbb P^2}=\mathcal O(3)$, so the canonical bundles are $\mathcal O(-2)$ and $\mathcal O(-3)$, respectively.
- T.4: The computations in this appendix use the monomial bases for $\mathcal O(d)$ and apply to these line bundles.
  To extend known vector bundle duality to coherent sheaves with finite vector bundle resolutions, Appendix O uses derived sheaf Hom and the natural pairing to induct on finite complexes. General Serre duality requires a separate theorem establishing the duality.

### Appendix U

- U.1: From $H/(1-e^{-H})\equiv1+H/2+H^2/12\pmod{H^3}$ we get
  $\operatorname{td}(T)=(1+H/2+H^2/12)^3=1+\tfrac32H+H^2$, with top coefficient $3/12+3/4=1$. Multiplying by $1+dH+\tfrac{d^2}{2}H^2$ gives the coefficient $1+\tfrac32d+\tfrac12d^2=(d+1)(d+2)/2$ of $H^2$.
- U.2: Let $u=e^H$. The substitution of U.3 makes the integral
  $\operatorname{Res}_{u=1}\frac{u^{d+3}}{(u-1)^4}\,du$. This is the third Taylor coefficient of $u^{d+3}$ at $1$, namely $(d+3)(d+2)(d+1)/3!$. Even when $d+3<0$, the function $u^{d+3}$ is holomorphic near $1$, so the computation still applies.
- U.3: The Euler sequence gives $[T]=(n+1)[\mathcal O(1)]-[\mathcal O]$ in $K$-theory. Multiplicativity of the Todd class gives $\operatorname{td}(\mathcal O(1))^{n+1}$.
- U.4: General HRR requires compatibility of pushforward, the Todd class, the Chern character, and the trace for arbitrary proper smooth varieties. This appendix proves the line bundle model on $\mathbb P^n$.

### Appendix V

- V.1: Use $X_j/X_{i_0}$ as affine coordinates on $U_{i_0}$. Requiring $X_{i_1},\ldots,X_{i_p}\ne0$ gives $\mathbb C^{n-p}\times(\mathbb C^\times)^p$.
  The space $\mathbb C^\times$ is Stein as the closed analytic subspace cut out by $uv=1$. Apply the finite product property of V.2.
- V.2: For $\mathcal F\twoheadrightarrow\mathcal G$, its kernel $\mathcal K$ is also coherent. Apply V.10 to $0\to\mathcal K\to\mathcal F\to\mathcal G\to0$.
  This gives surjectivity of $\Gamma(U,\mathcal F)\to\Gamma(U,\mathcal G)$, using precisely the vanishing $H^1(U,\mathcal K)=0$.
- V.3: Use the acyclic cover of V.8, with $U_1,U_2$ and $U_{12}$ Stein and $\mathcal F$ coherent.
  The two-term complex of V.9 goes from $\Gamma(U_1,\mathcal F)\oplus\Gamma(U_2,\mathcal F)$ to $\Gamma(U_{12},\mathcal F)$ by $(s_1,s_2)\mapsto s_2|-s_1|$, both restrictions taken on $U_{12}$. There is no degree-$2$ term, so $H^1$ is the cokernel.
- V.4: Cartan A gives generation by germs of global sections at each point. Finite generation gives a finite subfamily at the point. Shrink to a neighborhood where the same sections generate.
  On a noncompact space these neighborhoods may have no finite subcover. In Example V.5A, the rank at $n\in\mathbb Z$ is $|n|+1$, and any $r$ sections fail to generate a stalk of rank greater than $r$.

### Appendix W

- W.1: In $R=\mathbb C\{z\}$, each nonzero element is uniquely a power of $z$ times a unit, with exponent the order of vanishing.
  A nonzero ideal is generated by an element of least order. Therefore $R$ is a local principal ideal domain with unique nonzero prime $(z)$. The Krull dimension is $1$, and the complex dimension of $(z)/(z^2)$ is $1$, as required in W.1. For a finite $R$-module $M$, choose a surjection $R^b\to M$. Its kernel is a submodule of a finite free module over a principal ideal domain and is therefore finite free of the form $R^a$. This gives $0\to R^a\to R^b\to M\to0$.
- W.2: Choose a coordinate neighborhood $U$ of $p$ with $t(p)=0$. Then
  $0\to\mathcal O_U\xrightarrow{\cdot t}\mathcal O_U\xrightarrow{\operatorname{ev}_p}\mathbb C_p|_U\to0$ is exact. At $p$, a vanishing holomorphic germ is divisible by $t$. Elsewhere $t$ is a unit and the skyscraper stalk is zero. On the entire curve the first term is the invertible ideal sheaf $\mathcal O_X(-p)$ generated locally by the parameter.
- W.3: Use a locally free resolution of length at most $n$ to compute sheaf Ext. The Hom complex has no terms in degrees $>n$, so its cohomology vanishes there.
- W.4: The local matrices of W.5 are choices on individual neighborhoods. Gluing to a vector bundle complex requires termwise invertible transition matrices compatible with the differentials and satisfying the cocycle condition on triple overlaps.
  W.5 does not give these data. A global construction usually starts with a finite-rank vector bundle surjecting onto $\mathcal F$ and repeats for the coherent kernel. This requires a global generation or resolution hypothesis.

### Appendix X

- X.1: Let the resolution be $0\to E^{-2}\to E^{-1}\to E^0\to\mathcal F\to0$ and put $K=\operatorname{im}(E^{-1}\to E^0)$.
  Exactness gives $0\to E^{-2}\to E^{-1}\to K\to0$ and $0\to K\to E^0\to\mathcal F\to0$. For the first sequence, the long exact sequence and X.1 give finite dimensionality of all $H^q(X,K)$. Use the same argument on the second sequence to get finite-dimensional $H^q(X,\mathcal F)$.
- X.2: In a finite filtration $0=F_{-1}\subset F_0\subset\cdots\subset F_r=V$, each quotient $F_i/F_{i-1}$ is finite-dimensional. Induction along the short exact sequences makes every $F_i$ finite-dimensional.
- X.3: The first step of X.3 uses the global quasi-isomorphism $E^\bullet\simeq\mathcal F$ to replace $R\Gamma(\mathcal F)$ by $R\Gamma(E^\bullet)$.
  A local resolution alone cannot supply the global vector bundle cohomology used as input to this spectral sequence. Thus the finiteness of X.1 cannot be transferred by X.3 in that case.
- X.4: Grauert finiteness applies directly to coherent sheaves on any compact complex space, without requiring a global resolution.

### Appendix Y

- Y.1: Suppose, for example, that comparison is known for $\mathcal F',\mathcal F''$. Write $H_a^q(\mathcal G)=H^q(X,\mathcal G)$ and $H_h^q(\mathcal G)=H^q(X^{an},\mathcal G^{an})$.
  Here is the commutative diagram. Each downward arrow is an analytification comparison.
  $\begin{array}{ccccc}
  H_a^{q-1}(\mathcal F'') & {\to H_a^q(\mathcal F')} & {\to H_a^q(\mathcal F)} & {\to H_a^q(\mathcal F'')} & {\to H_a^{q+1}(\mathcal F')}\\
  \downarrow & \downarrow & \downarrow & \downarrow & \downarrow\\
  H_h^{q-1}(\mathcal F'') & {\to H_h^q(\mathcal F')} & {\to H_h^q(\mathcal F)} & {\to H_h^q(\mathcal F'')} & {\to H_h^{q+1}(\mathcal F')}
  \end{array}$.
  The rows are exact segments and the four outer vertical arrows are isomorphisms, so the five lemma gives the middle isomorphism. For comparison of $\mathcal F'$ or $\mathcal F''$, center the five-term window at the corresponding term.
- Y.2: Apply $H^0$ comparison to the coherent sheaf $\mathcal H=\mathcal Hom_X(\mathcal F,\mathcal G)$, then use compatibility of sheaf Hom.
  $\operatorname{Hom}_X(\mathcal F,\mathcal G)=H^0(X,\mathcal H)\xrightarrow{\sim}H^0(X^{an},\mathcal H^{an})\xrightarrow{\sim}
  \operatorname{Hom}_{X^{an}}(\mathcal F^{an},\mathcal G^{an})$.
  The composite is induced by analytification. The two conditions make it a bijection for each pair of objects.
- Y.3: Use affine acyclicity on the algebraic side of the standard two-set cover and Stein–Cartan B on the analytic side.
  Analytification takes a Laurent polynomial to the analytic Laurent series for the same function. On both sides the $H^0$ basis consists of $z^k$ for $0\le k\le d$, and the $H^1$ basis consists of $[z^k]$ for $d<k<0$. The extra infinite tails on the analytic side come from entire functions on the two charts in the elimination of Chapter 4, and give no new classes. The comparison preserves the basis term by term, and both sides vanish above degree $1$.
- Y.4: The fourth point of Y.6 uses properness for classical GAGA. The affine line $\mathbb A^1$ in Appendix Q shows that $H^0$ comparison can already fail without it.
  The first point additionally requires a topology on analytic sections and its condensation. The second requires constructing and checking comparison in the target analytic or liquid derived category. The third requires compatibility of the comparison functor with tensor, internal Hom, and trace. Tensor compatibility, for example, uses its monoidal structure.

### Appendix Z

- Z.1: For $u\in\ker d_q\cap\ker d_{q-1}^\ast$, both images are zero, hence in the domains of $d_q^\ast$ and $d_{q-1}$.
  Thus $u$ belongs to the domain of $\Delta_q$, and $\Delta_q u=d_{q-1}0+d_q^\ast0=0$.
- Z.2: In a finite-dimensional complex, $\operatorname{im}d_{q-1}$ is a closed subspace of $\ker d_q$. Its orthogonal complement in $\ker d_q$ is $\ker d_q\cap(\operatorname{im}d_{q-1})^\perp$.
  By the definition of the adjoint, $(\operatorname{im}d_{q-1})^\perp=\ker d_{q-1}^\ast$. The complement is therefore $\ker\Delta_q$. Each quotient class has a unique harmonic representative, and the harmonic space is finite-dimensional.
- Z.3: Let $Q:\ker D_q\to\ker D_q/\operatorname{im}D_{q-1}$ be the quotient map. If the quotient is Hausdorff, $\{0\}$ is closed.
  By continuity, $Q^{-1}(\{0\})=\operatorname{im}D_{q-1}$ is closed in $\ker D_q$. The operator $D_q$ is closed, so $\ker D_q$ is closed in the ambient Hilbert space, and the image is closed there as well.
- Z.4: Appendix Z establishes finiteness for vector bundle cohomology. Appendix X extends it to coherent sheaves with a finite global resolution.

### Appendix AA

- AA.1: When one factor changes by a $\bar\partial$-boundary, the other is closed. The Leibniz rule expresses the difference as $\pm\bar\partial\eta$ for an $(n,n-1)$-form $\eta$. Since $\partial\eta=0$, we have $\bar\partial\eta=d\eta$. Its integral is zero by Stokes' theorem on a compact manifold without boundary.
- AA.2: Fix a volume form $\nu$. Choose a Hermitian orthonormal basis $(e_j)$ in the source and its complementary-degree dual basis $(e^j)$ for the wedge and contraction pairing, so $\langle e_i,e^j\rangle=\delta_{ij}\nu$. For $v=\sum_j v_je_j$, the normalized Hodge dual is $\star v=\sum_j\overline{v_j}e^j$. The pairing is then $(\sum_j|v_j|^2)\nu$, which is nonzero for nonzero $v$.
- AA.3: The Hodge star is a conjugate-linear isomorphism of the two harmonic spaces, so they have the same dimension. A zero left kernel gives an injection from one space into the linear dual of the other. The latter space is finite-dimensional, as is its dual of the same dimension, so the injection is an isomorphism.
- AA.4: Given a finite globally defined locally free resolution, apply vector bundle duality term by term and use finite truncations to assemble the formula for $R\mathcal Hom(\mathcal F,\omega_X[n])$. For a general coherent sheaf, use the normalized dualizing complex and the derived duality input of AD.2–AD.3. Interpreting the result as a finite-dimensional perfect pairing also requires finiteness of coherent cohomology.

### Appendix AB

- AB.1: For a matrix map from a finite free sheaf, local sections of its kernel are holomorphic relations between its columns. Oka coherence gives finite generation of these relations on an open neighborhood. For two finitely presented sheaves, use finitely many generators and the specified relations to reduce the kernel calculation to such a map. This is the closure property in AB.3.
- AB.2: In the long exact sequence, $H^1(U,F')=0$, so $\Gamma(U,F)\to\Gamma(U,F'')$ is surjective.
- AB.3: Form the coherent quotient $\mathcal F/\mathcal I_x\mathcal F$ supported at $x$. Its global sections are $\mathcal F_x/\mathfrak m_x\mathcal F_x$. Cartan B gives global lifts of the residue classes. Lift a basis and apply Nakayama's lemma to get generators of $\mathcal F_x$. Higher jet quotients also let us lift prescribed finite-order data.
- AB.4: For a paracompact Hausdorff space, sheaf cohomology is the colimit of Čech cohomology over refinements of open covers. A nonzero class on a given cover represents zero in the colimit if it becomes a coboundary on some refinement. AB.5 provides precisely this refinement.

### Appendix AC

- AC.1: The local ring at a point is $\mathbb C$. A coherent sheaf there is a finitely generated $\mathbb C$-module, hence a finite-dimensional vector space.
- AC.2: The structure map $f$ of a compact Riemann surface to a point is proper. For a coherent sheaf $\mathcal F$, AC.1 makes $R^q f_*\mathcal F$ a coherent sheaf on the point. Its sole value is $H^q(X,\mathcal F)$, which is finite-dimensional by the first exercise in this group.
- AC.3: If $\mathcal H^q(\mathcal F)$ is nonzero only for $a\le q\le b$ and the fibers have complex dimension at most $d$, topological proper base change and the bound on the covering dimension of the fibers give $R^pf_*\mathcal H^q(\mathcal F)=0$ for $p>2d$. On a fiber take the topological inverse image of the sheaf. The total degree $p+q$ in the spectral sequence is thus confined to $[a,b+2d]$.
- AC.4: Appendix X transfers known finiteness for vector bundles through a finite globally defined locally free resolution. Grauert gives coherence of proper direct images for all coherent analytic sheaves. For a map to a point, this also covers compact complex spaces with singularities or without the given resolution.

### Appendix AD

- AD.1: For a curve, $n=1$ and the pairings are $H^0(F)\times\operatorname{Ext}^1(F,\omega)\to\mathbb C$ and $H^1(F)\times\operatorname{Hom}(F,\omega)\to\mathbb C$.
- AD.2: Local freeness makes $\mathcal Hom(E,-)=E^\vee\otimes-$ exact, so $R\mathcal Hom(E,\omega_X[n])\simeq(E^\vee\otimes\omega_X)[n]$. Taking degree-$-i$ cohomology of derived global sections gives $H^{n-i}(X,E^\vee\otimes\omega_X)$. With the same normalization of the Serre trace, evaluation followed by trace is the pairing of AA.3.
- AD.3: Algebraic duality is an exact contravariant functor on arbitrary complex vector spaces. Thus $H^{-i}(R\operatorname{Hom}_{\mathbb C}(C,\mathbb C))\cong H^i(C)^\vee$ requires no finite-dimensionality hypothesis. Grauert supplies finite dimensionality after this isomorphism, so the evaluation pairing identifies each side with the linear dual of the other.
- AD.4: On a pure-dimensional Cohen–Macaulay space, the normalized dualizing complex can be a shift of the canonical sheaf, which need not be invertible in the non-Gorenstein case. Without Cohen–Macaulayness the complex can have several nonzero cohomology sheaves. AD.3 still applies with the normalized dualizing complex.

### Appendix AE

- AE.1: Let $Y=*$. Its Todd class is $1$ and the Chern character takes a vector space class to its dimension. Hence the left side is $\sum_q(-1)^q\dim H^q(X,E)=\chi(X,E)$. Cohomological pushforward to a point integrates the top-degree component, giving AE.4 on the right.
- AE.2: For a short exact sequence of vector bundles $0\to E'\to E\to E''\to0$, the Whitney formula gives $\operatorname{ch}(E)=\operatorname{ch}(E')+\operatorname{ch}(E'')$. Multiplying by the fixed $\operatorname{td}(T_X)$ and integrating preserves additivity, respecting the short exact sequence relations in $K^0(X)$.
- AE.3: Use $Rg_\ast Rf_\ast=R(g\circ f)_\ast$ and $g_\ast f_\ast=(g\circ f)_\ast$.
- AE.4: On a singular space a coherent sheaf may lack a finite locally free resolution. A proper pushforward can also send a perfect complex to a bounded coherent complex that is not perfect. Record coherent pushforward in $G_0$, or work in $K_0(\operatorname{Perf})$ where preservation of perfectness is verified. The Todd correction for singular spaces requires a suitable version, such as the virtual tangent bundle in the lci case.

### Appendix AF

- AF.1: Write $g=\sum_{k\ge0}g_k(z')z_n^k$. For $f=z_n^d$, the quotient is $q=\sum_{k\ge d}g_k(z')z_n^{k-d}$ and the remainder is $r=\sum_{k<d}g_k(z')z_n^k$. Then $g=qz_n^d+r$. Check the degree bound and uniqueness coefficient by coefficient.
- AF.2: By AF.2, every $g$ can be written uniquely as $qf+r$ with $r$ a polynomial of degree less than $d$. Modulo $(f)$ the remainder has the class of $g$, so these powers generate. If a linear combination of degree less than $d$ belongs to $(f)$, uniqueness of the remainder makes it zero. Thus the powers form a basis.
- AF.3: If $g_m$ is the lowest nonzero homogeneous term of $g$, choose $a$ with $g_m(a)\ne0$ and take the new $z_n$-axis in direction $a$. The leading term of $g(ta)$ is $g_m(a)t^m$, so preparation applies in that direction. The coordinate change is invertible and finite generation transfers back to the original coordinates.
- AF.4: Formal power series division is coefficient recursion in the complete formal ring. For convergent power series, the quotient and remainder need a common positive radius of convergence. For example, the contraction bound at the same radius in AL.2 guarantees convergence of the resulting series on the selected polydisc.

### Appendix AG

- AG.1: On a two-set cover, the coboundary of a 0-cochain $(b_1,b_2)$ is $b_2|_{12}-b_1|_{12}$.
- AG.2: A $2$-cocycle has components $c_{ijk}$ on triple intersections. Closedness is the equation $c_{jkl}-c_{ikl}+c_{ijl}-c_{ijk}=0$ on quadruple intersections. To realize it as a coboundary, choose $b_{ij}$ on every double intersection so that $c_{ijk}=b_{jk}-b_{ik}+b_{ij}$. AG.5 handles data on the single overlap of a two-set cover. The simultaneous compatible decomposition here requires more.
- AG.3: Sheaf cohomology is the colimit of Čech cohomology under refinements. If a cocycle becomes a coboundary on a refinement, its class is zero in the colimit even if it was not a coboundary on the original cover. This also permits the use of a cofinal family of Stein covers.
- AG.4: The Runge–Cousin approach uses uniform approximation on compact sets, with its coherent sheaf version, to split overlap data after refinement. The $\bar\partial$ approach uses local Dolbeault exactness and global $L^2$ or integral kernel estimates for solving the equation. The reduction for general coherent sheaves in Appendix AH additionally requires a finite globally defined free resolution.

### Appendix AH

- AH.1: The space $\mathbb C$ is Stein. Since $(0,2)$-forms vanish in complex dimension one, the smooth Dolbeault resolution identifies $H^1(\mathbb C,\mathcal O)$ with $\Gamma(\mathbb C,\mathcal A^{0,1})$ modulo $\bar\partial\Gamma(\mathbb C,\mathcal A^{0,0})$. This quotient is zero by AH.4.
- AH.2: For $0\to\mathcal O^{r_1}\to\mathcal O^{r_0}\to\mathcal F\to0$, the long exact sequence contains $H^q(X,\mathcal O^{r_1})\to H^q(X,\mathcal O^{r_0})\to H^q(X,\mathcal F)\to H^{q+1}(X,\mathcal O^{r_1})$. For $q>0$, AH.5 gives zero for the two terms adjacent to $H^q(X,\mathcal F)$. Thus the middle term vanishes.
- AH.3: To show that the cocycle is a coboundary in the smooth Dolbeault complex, its primitive must be smooth. The weighted minimal-norm solution $u$ satisfies both $\bar\partial u=\alpha$ and $\bar\partial_\varphi^*u=0$. The elliptic equation $\Box_\varphi u=\bar\partial_\varphi^*\alpha$ has smooth right side, so $u$ is smooth and the class is zero.
- AH.4: AH.6 treats coherent sheaves on Stein manifolds equipped with a finite globally defined free resolution. Cartan B gives positive-degree vanishing for every coherent sheaf on a Stein complex space, including singular ones.

### Appendix AI

- AI.1: For $n\ge1$, $H^0(\mathbb P^n,\mathcal O(m+d))=S_{m+d}$ with $S_k=0$ for $k<0$. Hence $\Gamma_*(\mathcal O(d))=S(d)$. For $n=0$, the space $\mathbb P^0$ is a point with global sections $\mathbb C$ in every degree. Over $S=\mathbb C[X_0]$, multiplication by $X_0$ identifies adjacent one-dimensional homogeneous components, giving the graded module $\mathbb C[X_0,X_0^{-1}](d)$.
- AI.2: A finite-length graded module has finitely many nonzero degrees, so some power of each $X_i$ annihilates it. On the affine chart $D_+(X_i)$, sections of the associated sheaf are the degree-zero part after inverting $X_i$, which vanishes. The charts cover $\operatorname{Proj}S$, so the associated sheaf is zero.
- AI.3: If the presentation matrix is $(p_{ij})$ with $p_{ij}\in S_{b-a}$, then $\operatorname{Hom}(\mathcal F,\mathcal G)$ is the kernel of $H^0(\mathcal G(a))^{\oplus r}\to H^0(\mathcal G(b))^{\oplus s}$, with map $(s_i)_i\mapsto(\sum_i p_{ij}s_i)_j$. The kernel consists of the maps from the finite free presentation that descend to $\mathcal F$.
- AI.4: AI.2 gives finite generation in high degree for the construction of the coherent algebraic sheaf in AI.1. Truncation gives the same associated sheaf. On $D_+(X_i)$, multiply numerator and denominator of a degree-zero fraction by a sufficiently high power of $X_i$ to put its numerator in the truncation.

### Appendix AJ

- AJ.1: For a smooth curve $X$, $f^!\mathbb C=\omega_X[1]$.
- AJ.2: The Koszul resolution of an effective Cartier divisor is $[\mathcal O_X(-D)\to\mathcal O_X]$ in degrees $-1,0$. Taking derived Hom into $\mathcal O_X$ gives the injection $\mathcal O_X\to\mathcal O_X(D)$ in degrees $0,1$. Its cokernel is $i_*\mathcal O_D(D)$, so on $D$ we have $i^!\mathcal O_X\simeq\mathcal O_D(D)[-1]$.
- AJ.3: Two local factorizations $(i,p)$ and $(i',p')$ require a comparison of $i^!p^!$ with $i'^!p'^!$. The comparisons must be compatible for triples of factorizations so they glue on overlaps to a functor depending only on $f$. The composition rule also makes the traces from the corresponding counits compose.
- AJ.4: Take the structure map $f:X\to *$ and $G=\mathbb C$. The left side is $R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,F),\mathbb C)$, and the right is $R\Gamma(X,R\mathcal Hom_X(F,f^!\mathbb C))$. With the normalization $f^!\mathbb C=\omega_X^\bullet$ and the counit identified with the trace, this is AD.3.

### Appendix AK

- AK.1: Put $\xi=c_1(\mathcal O(1))$. In rational cohomology, $(a,b)\mapsto p^*a+p^*b\,\xi$ gives $H^k(X,\mathbb Q)\oplus H^{k-2}(X,\mathbb Q)\cong H^k(\mathbb P^1_X,\mathbb Q)$. The projective bundle is trivial, so $\xi^2=0$. Integration along the fiber gives $p_*(1)=0$ and $p_*(\xi)=1$.
- AK.2: Write $\pi:N\to Z$ and $s:Z\to N$. The canonical section of $\pi^*N$ vanishes on the zero section. The $k$th term of the Koszul resolution is $\pi^*\bigwedge^k N^\vee$, so $[s_*\mathcal O_Z]=\sum_k(-1)^k[\pi^*\bigwedge^k N^\vee]=\pi^*\lambda_{-1}(N^\vee)$. For a perfect class $a$, multiply by $\pi^*a$. The projection formula yields $[Rs_*]a$.
- AK.3: After removing the strict transform of the zero fiber in the blow-up, the embedding on each nonzero fiber is $Z\hookrightarrow X$. On the zero fiber it is the zero section $Z\hookrightarrow C_{Z/X}$. For a regular embedding the normal cone is the normal bundle. Deformation with supports then transfers the zero-section calculation back to the original embedding.
- AK.4: In a factorization $f=p\circ i$, first apply GRR to $p$ and $Ri_*E$, then substitute GRR for $i$ inside the expression pushed forward by $p_*$. Using $Rp_*Ri_*\simeq Rf_*$ and $p_*i_*=f_*$ gives GRR for $f$.

### Appendix AL

- AL.1: Here $a=0$ and hence $\Phi=0$. We have $q=H_d(g)$ and $r_0=R_d(g)$.
- AL.2: The Cauchy estimate gives $\|g_{m+d}\|_r\le\rho^{-m-d}\|g\|_{r,\rho}$. Therefore $\|H_d(g)\|_{r,\rho'}\le \rho^{-d}\sum_{m\ge0}(\rho'/\rho)^m\|g\|_{r,\rho}=\rho^{-d}(1-\rho'/\rho)^{-1}\|g\|_{r,\rho}$.
- AL.3: At the same radius $\rho'$, Cauchy's estimate gives $\|R_d(b)\|\le d\|b\|$. On the circle use $H_d(b)=(b-R_d(b))/w^d$ and then the maximum modulus principle to obtain $\|H_d\|\le(d+1)(\rho')^{-d}$. Hence $\|\Phi\|\le(d+1)(\rho')^{-d}\sum_i\|a_i\|_r(\rho')^i$. With $\rho'$ fixed, each $\|a_i\|_r$ tends to zero as $r\to0$.
- AL.4: The relations are $w e_j-\sum_kT_{kj}e_k=0$. Multiply by $w^{m-1}$ to get $w^me_j=\sum_kT_{kj}w^{m-1}e_k$. Repeat on each polynomial term to move the action of $w$ into the coefficient matrix. These action relations can be used together with the relations over the coefficient ring.

### Appendix AM

- AM.1: The condition $x\perp\operatorname{im}T$ says $\langle Tu,x\rangle=0$ for every $u\in\operatorname{Dom}T$. By definition of the adjoint, this is equivalent to $x\in\operatorname{Dom}T^*$ and $T^*x=0$. Taking orthogonal complements gives $\overline{\operatorname{im}T}=(\ker T^*)^\perp$.
- AM.2: If $T^\ast v=T^\ast v'$, then $v-v'\in\ker T^\ast$. Since $f\perp\ker T^\ast$, it follows that $\langle f,v\rangle=\langle f,v'\rangle$.
- AM.3: A complete metric permits compactly supported cutoff functions tending to $1$ with gradient bounds tending to zero. The product-rule errors for $T_q$ and $T_{q-1}^*$ are controlled by those gradients. The cutoffs therefore converge in both graph norms. Friedrichs regularization on the compactly supported parts then transfers the estimate from smooth compactly supported forms to the common domain.
- AM.4: In the flat metric, the curvature of $K_X^\vee$ is zero and $i\partial\bar\partial\varphi=i\,dz\wedge d\bar z=\omega$. The form after the identification in AM.2 has type $(1,1)$. The eigenvalue of $[\omega\wedge-,\Lambda]$ is then $1$. The positive term in the integral equals $\|u\|_\varphi^2$, giving $c=1$.

### Appendix AN

- AN.1: We have $H^0=\ker d$ and $H^1=\operatorname{coker}d$. The sequence $E^0\xrightarrow{d}E^1\to H^1\to0$ directly presents $H^1$. By AN.2, $H^0$ is coherent. Choose finitely many local generators of the kernel and finitely many relations, giving $\mathcal O_V^s\to\mathcal O_V^r\to H^0\to0$. The map $E^0\xrightarrow d E^1$ itself does not present the kernel.
- AN.2: Rank at least $r$ is equivalent to the nonvanishing of some $r\times r$ minor, an open condition. Thus rank is lower semicontinuous.
- AN.3: Let $k=\mathbb C(y)$ and $C=\operatorname{coker}d^q$. After tensoring the second short exact sequence of AN.6 with $k$, $\operatorname{Tor}_1^A(C,k)$ appears in the kernel of $B^{q+1}\otimes_A k\to E^{q+1}\otimes_Ak$. For the first sequence, $\operatorname{Tor}_1^A(B^{q+1},k)$ similarly appears in the kernel of $Z^q\otimes_Ak\to E^q\otimes_Ak$. When $C$ is flat, $B^{q+1}$ is also flat, so both Tor terms vanish.
- AN.4: A Banach complex with finitely many terms can still be infinite-dimensional in each term. Once a finite-rank free complex is obtained,
  verify that it computes $Rf_*\mathcal F$ and the fiber complexes. Then use closure of coherent sheaves under cohomology and semicontinuity of the rank of a finite matrix.

### Appendix AO

- AO.1: We have $A_n=\mathbb C[[t]]/(t^{n+1})$, with compatibility $\mathcal G_{n+1}\otimes_{A_{n+1}}A_n\cong\mathcal G_n$.
- AO.2: Since $A$ is Noetherian, choose a finite presentation $A^r\to A^s\to M\to0$. Artin–Rees makes completion exact on finite modules, so $\widehat M$ is the cokernel of $\widehat A^r\to\widehat A^s$. Tensoring the same presentation with $\widehat A$ gives the same cokernel by right exactness. This is the requested natural comparison map.
- AO.3: The sheaf Hom on an open set $V$ consists of morphisms $\mathcal F|_V\to\mathcal G|_V$. Taking $V=X$ gives $\operatorname{Hom}=H^0\mathcal Hom$. The levelwise comparison of Hom in AO.5 uses full faithfulness for formal coherent sheaves, since sheaf Hom need not commute with restriction to a single thickening.
- AO.4: AI uses high-degree global sections of twists to construct a finite graded module, then takes its associated sheaf. The formal method of AO first constructs a compatible system on thickenings. Properness and completeness of the base allow algebraization by the existence theorem. For an analytic sheaf, also compare analytic and algebraic formal data and verify that the formal data recover the analytic sheaf. The formal neighborhood of a single proper closed subspace does not suffice for global GAGA.

### Appendix AP

- AP.1: The right exact sequence is $G_0(Z)\xrightarrow{i_\ast}G_0(X)\xrightarrow{j^\ast}G_0(U)\to0$.
- AP.2: For a triangle $E'\to E\to E''\to E'[1]$, the relation is $[E]=[E']+[E'']$. Under the hypotheses of AP.5, pushforward gives a triangle in the same category, so $[Rf_*E]=[Rf_*E']+[Rf_*E'']$. Expressed as alternating sums of cohomology in $G_0$, the long exact sequence of the triangle cancels term by term in finitely many degrees, giving the same additive relation.
- AP.3: If $W\subset Z$ is an integral closed subvariety, $i$ is an isomorphism from $W$ onto its closed image $i(W)$ in $X$. The dimension is preserved and the function field degree is $1$, so $i_*[W]=[i(W)]$. Extend linearly on cycles. Compatibility of proper pushforward with rational equivalence gives descent to Chow groups.
- AP.4: Factor a projective morphism between smooth complex algebraic varieties as $X\xrightarrow{i}\mathbb P_Y^N\xrightarrow{p}Y$. Then $i$ is regular and $p$ is a projective bundle projection. AP.9 applies GRR to each factor and identifies the two resulting pushforwards with their composites. This reduction uses regularity of the embedding.

### Appendix AQ

- AQ.1: By AQ.1, $R\Gamma(X,\mathcal F)$ has bounded, finite-dimensional cohomology. In a representing complex, choose complements to the boundaries in each space of cycles. They give a quasi-isomorphism from the zero-differential complex $\bigoplus_q H^q(X,\mathcal F)[-q]$ to the original one. The source is a bounded complex of finite free complex vector spaces, hence perfect.
- AQ.2: On a compact Riemann surface, $n=1$ and $\omega_X=K_X$. Since the line bundle $L$ is locally free, $R\mathcal Hom(L,K_X[1])\simeq L^{-1}\otimes K_X[1]$. Taking degree-$-i$ cohomology of derived global sections, AQ.3 gives $H^i(X,L)^\vee\cong H^{1-i}(X,L^{-1}\otimes K_X)$ for $i=0,1$.
- AQ.3: An exact equivalence preserves short exact sequences, acyclic complexes, and quasi-isomorphisms. Applying it termwise to bounded complexes gives a triangulated equivalence whose quasi-inverse is induced termwise by the original quasi-inverse.
- AQ.4: The ordinary Euler characteristic $\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E)$ on the left of HRR requires finite dimensions and only finitely many nonzero terms. For a compact space, coherent finiteness and the bound on cohomological dimension give these two conditions, respectively. The alternating sum is therefore an integer.

### Appendix AR

- AR.1–AR.4: For solutions to the exercises on the main Clausen–Scholze theorems in complex geometry, see Section 6 of [the Volume III solutions](volume-3/SOLUTIONS.md).

## Volume IV

[Solutions to chapter exercises](volume-4/SOLUTIONS.md#chapter-exercises)

### Appendix E

[Volume IV, Appendix E solutions](volume-4/SOLUTIONS.md#appendix-e)

### Appendix F

[Volume IV, Appendix F solutions](volume-4/SOLUTIONS.md#appendix-f)

### Appendix G

[Volume IV, Appendix G solutions](volume-4/SOLUTIONS.md#appendix-g)
