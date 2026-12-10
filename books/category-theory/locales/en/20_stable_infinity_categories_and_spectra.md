# Chapter 20 — Stable $\infty$-Categories and Spectra

In abelian groups, the homomorphism $\mathbb Z\to\mathbb Z$ given by multiplication by $m\ge2$ has zero kernel and cokernel $\mathbb Z/m$. Regard it as a morphism in the derived $\infty$-category. Its fiber and cofiber differ by a shift. Pushouts in a stable category are also pullbacks, which gives a way to compute both objects. A t-structure then recovers the ordinary kernel and cokernel from the computation.

## 20.1 Pointed Categories and Zero Objects

**Definition 20.1.** A zero object of an $\infty$-category $C$ is both terminal and initial. If $C$ has a zero object, call $C$ pointed.

**Definition 20.2.** In a pointed $\infty$-category, if the relevant limit exists, the fiber of a morphism $f:X\to Y$ is the pullback

$$
\operatorname{fib}(f)=X\times_Y 0,
$$

If the relevant colimit exists, the cofiber is the pushout

$$
\operatorname{cofib}(f)=0\sqcup_X Y.
$$

## 20.2 Stability

**Definition 20.3.** An $\infty$-category $C$ is stable when it satisfies the following conditions.

1. $C$ has a zero object.
2. $C$ has all finite limits and finite colimits.
3. A square in $C$ is a pushout if and only if it is a pullback.

**Example 20.4.** The derived $\infty$-category of chain complexes, the $\infty$-category $\mathbf{Sp}$ of spectra, and the $\infty$-category of modules over a ring spectrum are all stable $\infty$-categories.

**Definition 20.8.** In a pointed $\infty$-category, whenever the corresponding cofiber or fiber exists, define

$$
\Sigma X=\operatorname{cofib}(X\to0),\qquad
\Omega X=\operatorname{fib}(0\to X).
$$

These are the suspension and loop object, respectively.

**Proposition 20.9.** If $C$ is a stable $\infty$-category, then $\Sigma:C\to C$ and $\Omega:C\to C$ are inverse equivalences.

**Proof.** For every $X$, the definition gives the pushout square

$$
\begin{matrix}
X&\longrightarrow&0\\
\downarrow&&\downarrow\\
0&\longrightarrow&\Sigma X.
\end{matrix}
$$

Since $C$ is stable, the square is also a pullback. The pullback property identifies $X$ with the fiber of $0\to\Sigma X$, so

$$
X\simeq\Omega\Sigma X.
$$

Dually, the pullback square defining $\Omega X$,

$$
\begin{matrix}
\Omega X&\longrightarrow&0\\
\downarrow&&\downarrow\\
0&\longrightarrow&X
\end{matrix}
$$

is also a pushout. Thus

$$
\Sigma\Omega X\simeq X.
$$

The universal properties give natural equivalences, so $\Sigma$ and $\Omega$ are inverse equivalences. $\square$

For $f:X\to Y$ set $Z=\operatorname{cofib}(f)$. The pushout defining the cofiber is also a pullback, giving $X\simeq Y\times_Z0$. Pulling back again along $0\to Y$ gives

$$
\operatorname{fib}(f)\simeq(Y\times_Z0)\times_Y0
\simeq0\times_Z0=\Omega\operatorname{cofib}(f).
$$

In $D(\mathbb Z)$ put $\mathbb Z$ in cohomological degree $0$ and write $[1]$ for suspension. The cofiber of multiplication by an integer $m\ge2$ is the mapping cone

$$
\operatorname{Cone}(m)
=\bigl(\mathbb Z\xrightarrow{m}\mathbb Z\bigr)
\qquad\text{(degrees $-1,0$)}.
$$

Projection to the quotient $\mathbb Z/m$ in degree $0$ is a quasi-isomorphism because $m$ is injective. This gives $\operatorname{cofib}(m)\simeq\mathbb Z/m[0]$ and $\operatorname{fib}(m)\simeq\mathbb Z/m[-1]$, with the fiber concentrated in cohomological degree $1$.

**External Theorem 20.5.** The homotopy category $hC$ of a stable $\infty$-category carries a natural triangulated structure.

The shift functor is given by suspension $\Sigma X=\operatorname{cofib}(X\to0)$. A morphism $f:X\to Y$ gives the cofiber sequence

$$
X\to Y\to\operatorname{cofib}(f)\to\Sigma X.
$$

The triangles arising from cofiber sequences are the distinguished triangles of $hC$. [Lurie, HA, §1.1.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Definition 20.10.** A functor $F:C\to D$ between stable $\infty$-categories is exact if it preserves zero objects, finite limits, and finite colimits. Equivalently, it preserves pullback–pushout squares and zero objects.

**Proposition 20.11.** An exact functor preserves fibers, cofibers, and the sequences they determine. It is compatible with suspension and loops.

**Proof.** An exact functor preserves the pullbacks and pushouts in Definition 20.2, including the zero objects in these squares. Letting the source or target there be zero gives compatibility with suspension and loops. The resulting fiber and cofiber sequences formed from successive squares are also preserved. $\square$

**Proposition 20.AA.** Let $F:C\to D$ be a functor between stable $\infty$-categories. If $F$ preserves zero objects and finite colimits, then $F$ is exact.

**Proof.** A pullback square in $C$ is also a pushout. The functor $F$ sends it to a pushout in $D$, which is also a pullback. Furthermore, $F$ preserves terminal objects because zero objects are terminal in both categories. Terminal objects and pullbacks generate finite limits, so $F$ is exact. $\square$

**Corollary 20.AB.** A functor between stable $\infty$-categories that preserves finite colimits and zero objects is compatible with suspension, loops, fiber sequences, and cofiber sequences.

**Proof.** By Proposition 20.AA, $F$ is exact. Apply Proposition 20.11. $\square$

**Example 20.AC (Passing to the homotopy category).** An exact functor between stable $\infty$-categories induces a triangulated functor on homotopy categories. Lifting in the reverse direction requires action on mapping spaces and higher data compatible with composition.

## 20.3 Spectra

**Definition 20.6.** Define the $\infty$-category $\mathbf{Sp}$ of spectra as the stabilization of pointed spaces.

$$
\mathbf{Sp}=\operatorname{Stab}(\mathcal S_*).
$$

Equivalently, use the model of $\Omega$-spectra consisting of sequences $(E_n)_{n\ge0}$ with equivalences $E_n\simeq\Omega E_{n+1}$.

**External Theorem 20.7.** Let $C$ have finite limits. Its stabilization $\operatorname{Stab}(C)$ is a stable $\infty$-category. Evaluation at level $0$ of a spectrum object followed by forgetting the base point gives $\Omega^\infty:\operatorname{Stab}(C)\to C$. For every stable $\infty$-category $D$, composition with $\Omega^\infty$ induces an equivalence

$$
\operatorname{Fun}^{\mathrm{ex}}(D,\operatorname{Stab}(C))
\simeq \operatorname{Fun}^{\mathrm{lex}}(D,C),
$$

where the right side consists of finite-limit-preserving functors. If $C$ is presentable, so is $\operatorname{Stab}(C)$. In particular, $\mathbf{Sp}$ is a stable presentable $\infty$-category. [Lurie, HA, Corollary 1.4.2.23, Proposition 1.4.2.24, and §1.4.4](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=147)

**Definition 20.A.** A sequential prespectrum is a sequence of pointed spaces

$$
E_0,E_1,E_2,\dots
$$

together with structure maps

$$
\sigma_n:\Sigma E_n\to E_{n+1}\qquad(n\ge0).
$$

whose adjuncts are denoted by

$$
\tilde\sigma_n:E_n\to\Omega E_{n+1}.
$$

If each $\tilde\sigma_n$ is an equivalence of spaces, call $E$ an $\Omega$-spectrum. In the sequential model, spectra are obtained by a suitable stable localization of prespectra, with $\Omega$-spectra as fibrant objects.

**Example 20.B.** The sphere prespectrum has $S^n$ at level $n$ and structure maps given by the standard equivalences $\Sigma S^n\simeq S^{n+1}$. For $n=0$ the adjunct is $S^0\to\Omega S^1$. The source has two connected components, while the target has components indexed by $\mathbb Z$, so this adjunct fails to be an equivalence. The sphere prespectrum represents the sphere spectrum $\mathbb S$ in the stable localization. In an $\Omega$-spectrum model, level $n$ can be written as $\Omega^\infty\Sigma^n\mathbb S$. The sphere spectrum is the unit for the smash product.

**Definition 20.C.** The stable homotopy groups of a spectrum $E$ are defined by

$$
\pi_k(E)=\operatorname*{colim}_{n\ge\max(0,2-k)}\pi_{k+n}(E_n),
$$

The lower bound ensures that every term is an abelian group. The transition maps come from the adjoint structure maps $E_n\to\Omega E_{n+1}$ and the isomorphisms $\pi_{k+n}(\Omega E_{n+1})\cong\pi_{k+n+1}(E_{n+1})$. If $E$ is an $\Omega$-spectrum, these transition maps are isomorphisms, so for $n$ in the indicated range we have

$$
\pi_k(E)\cong \pi_{k+n}(E_n).
$$

## 20.4 Spectral Enrichment, Mapping Spectra, and the Smash Product

**External Theorem 20.D.** Every stable $\infty$-category $C$ is canonically enriched in spectra. For any $X,Y\in C$ there is a mapping spectrum

$$
\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\in\mathbf{Sp}
$$

satisfying

$$
\Omega^\infty\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)
\simeq
\operatorname{Map}_C(X,Y),
$$

and

$$
\pi_n\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)
\cong
hC(\Sigma^nX,Y)
$$

where $n\in\mathbb Z$. Its level $j$ can be taken to be $\operatorname{Map}_C(X,\Sigma^j Y)$, with loop equivalences induced by $\Omega\Sigma\simeq\operatorname{id}_C$. The formula shows that the triangulated category $hC$ with its suspension gives these homotopy groups. Spectral enrichment further specifies the mapping spectra realizing the groups and their coherent composition. [Lurie, HA, §1.4.2 and §1.4.3](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=147)

**Proposition 20.E.** If $F:C\to D$ is an exact functor between stable $\infty$-categories, then $F$ induces a natural map of mapping spectra

$$
\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\to
\operatorname{Map}^{\operatorname{Sp}}_D(FX,FY).
$$

**Proof.** An exact functor preserves zero objects, finite limits, and finite colimits, and commutes with suspension. It sends the fiber and loop data in $C$ defining the levels and structure maps of the mapping spectra to the corresponding data in $D$. The universal property of mapping spectra gives the natural map of spectra. $\square$

**External Theorem 20.F.** $\mathbf{Sp}$ has a closed symmetric monoidal structure

$$
(E,F)\longmapsto E\wedge F
$$

called the smash product, with unit the sphere spectrum $\mathbb S$. There is an internal Hom spectrum $\underline{\operatorname{Hom}}(F,G)$ with natural equivalences

$$
\operatorname{Map}_{\mathbf{Sp}}(E\wedge F,G)
\simeq
\operatorname{Map}_{\mathbf{Sp}}(E,\underline{\operatorname{Hom}}(F,G)).
$$

Also, $E\wedge-$ and $-\wedge E$ preserve colimits and exact triangles.

**Definition 20.G.** A ring spectrum is an $E_1$-algebra in the monoidal $\infty$-category $\mathbf{Sp}$. A commutative ring spectrum is an $E_\infty$-algebra. For a ring spectrum $R$, the $R$-modules form a stable $\infty$-category $\operatorname{Mod}_R$. Chapter 22 describes its construction in the language of higher algebra.

## 20.5 t-Structures and Truncations

**Definition 20.12.** A t-structure on a stable $\infty$-category $C$ consists of full subcategories $C_{\ge0}$ and $C_{\le0}$ closed under equivalence. Write $C_{\ge n}=\Sigma^n C_{\ge0}$ and $C_{\le n}=\Sigma^n C_{\le0}$. Require the following conditions.

1. $\Sigma C_{\ge0}\subseteq C_{\ge0}$ and $\Omega C_{\le0}\subseteq C_{\le0}$.
2. For $A\in C_{\ge0}$ and $B\in C_{\le-1}$, the space $\operatorname{Map}_C(A,B)$ is contractible.
3. For each $X\in C$ there exists a fiber sequence $A\to X\to B$ with $A\in C_{\ge0}$ and $B\in C_{\le-1}$.

The heart is the full subcategory

$$
C^\heartsuit=C_{\ge0}\cap C_{\le0}
$$

Its mapping spaces are discrete. For $A,B$ in the heart and $j>0$, we have $\Sigma^j A\in C_{\ge1}$, and orthogonality makes $\operatorname{Map}_C(\Sigma^j A,B)$ contractible. Thus the higher homotopy groups of $\operatorname{Map}_C(A,B)$ at the zero map vanish. Each mapping space is an infinite loop space, and translation carries any component to the component of zero. Every component is therefore contractible, so we may regard the heart as an ordinary category. [Lurie, HA, §1.2.1](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**External Theorem 20.13.** The heart of a t-structure is an abelian category. In many classical derived categories, the standard t-structure recovers the original abelian category.

**Definition 20.H.** Write the truncation functors associated to a t-structure as

$$
\tau_{\ge0}:C\to C_{\ge0},\qquad
\tau_{\le0}:C\to C_{\le0}.
$$

The truncation triangle in Definition 20.12 makes $\tau_{\ge n}$ right adjoint to the inclusion $C_{\ge n}\hookrightarrow C$ and $\tau_{\le n}$ left adjoint to the inclusion $C_{\le n}\hookrightarrow C$. To see this, apply the mapping-space functor with a test object in the relevant half of the t-structure. Orthogonality makes the term from the opposite half contractible and gives the required universal property. The $n$th cohomology object of $X$ is defined by

$$
H^n(X)=\tau_{\le0}\tau_{\ge0}(\Sigma^n X)\in C^\heartsuit.
$$

This convention gives $H^n(\Sigma X)\simeq H^{n+1}(X)$. In homological grading, the $n$th homology object is $H^{-n}(X)$.

This truncation depends on the chosen t-structure. The condition of being an $n$-truncated object in Chapter 21 tests all mapping spaces $\operatorname{Map}_C(Y,X)$. If $X\not\simeq0$, then for every $r>0$ the identity gives a nonzero element of $\pi_r\operatorname{Map}_C(\Sigma^{-r}X,X)$. Hence the only $n$-truncated objects of the ambient stable category are the zero objects. [Lurie, HA, Warning 1.2.1.9](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=39)

## 20.6 Exactness in the Heart

**Proposition 20.I.** If $f:A\to B$ is a morphism in the heart $C^\heartsuit$, its kernel and cokernel are given by the stable structure and truncation as follows.

$$
\ker(f)=H^0(\operatorname{fib}(f)),\qquad
\operatorname{coker}(f)=H^0(\operatorname{cofib}(f)).
$$

**Proof.** The inclusion $C_{\le0}\to C$ is a right adjoint, so $F=\operatorname{fib}(f)$ belongs to $C_{\le0}$ and $H^0(F)\simeq \tau_{\ge0}F$. For an object $K$ in the heart, use first the truncation adjunction and then the universal property of the fiber to obtain

$$
\operatorname{Map}_{C^\heartsuit}(K,H^0(F))
\simeq \operatorname{Map}_C(K,F)
\simeq \operatorname{Map}_C(K,A)\times_{\operatorname{Map}_C(K,B)}*.
$$

The two mapping spaces on the right are discrete. The formula gives all maps $K\to A$ whose composite to $B$ is zero, which is the kernel property. For the cokernel, use the closure of $C_{\ge0}$ under colimits and the left adjoint property of $\tau_{\le0}$ in the dual argument. $\square$

**External Theorem 20.J.** The kernels, cokernels, coimages, and images above satisfy the abelian category axioms in the heart. In particular, the canonical map $\operatorname{coim}(f)\to\operatorname{im}(f)$ is an isomorphism. The full proof uses t-structure orthogonality, truncation triangles, and fiber and cofiber calculations in a stable category.

**Proposition 20.P.** The heart $C^\heartsuit$ is additive, with its finite biproducts given by the finite products and coproducts in $C$.

**Proof.** A stable $\infty$-category has a zero object, which $C^\heartsuit$ inherits. For objects $A,B$ in the heart, the binary product and coproduct in the stable category agree. Denote the common object by $A\oplus B$. The truncation adjunctions keep it in $C_{\ge0}$ as a coproduct and in $C_{\le0}$ as a product. Taking $\pi_0$ of the mapping spaces gives

$$
hC(K,A\oplus B)\cong hC(K,A)\times hC(K,B),
$$

together with the dual coproduct property. Thus $A\oplus B$ is both a product and a coproduct in the heart. Addition is defined by the standard biproduct formula

$$
f+g=\nabla_B\circ(f\oplus g)\circ\Delta_A
$$

where $\Delta_A:A\to A\oplus A$ and $\nabla_B:B\oplus B\to B$ are the diagonal and codiagonal. This agrees with abelian group addition on $\pi_0$ of the mapping spectrum because the projections and inclusions induce the corresponding projections and inclusions on the mapping spectra. Addition therefore has inverses. $\square$

**Corollary 20.Q.** For a morphism $f:A\to B$ in the heart, the following conditions are equivalent.

1. $f$ is a monomorphism.
2. $\ker(f)\simeq0$；
3. $H^0(\operatorname{fib}(f))\simeq0$。

Dually, $f$ is an epimorphism if and only if $\operatorname{coker}(f)\simeq0$, or equivalently if and only if $H^0(\operatorname{cofib}(f))\simeq0$.

**Proof.** In any additive category with kernels, $f$ is a monomorphism if and only if its kernel is zero. If $f$ is a monomorphism, its kernel $k:K\to A$ satisfies $fk=0=f0$. Monicity gives $k=0$ and the kernel property forces $K\simeq0$. Conversely, if the kernel is zero and $fu=fv$, then $f(u-v)=0$. Thus $u-v$ factors uniquely through the zero kernel and $u=v$. The third condition follows from the kernel formula in Proposition 20.I. The statement about cokernels is dual. $\square$

**External Theorem 20.R (The long exact cohomology sequence).** Suppose

$$
X\to Y\to Z\to\Sigma X
$$

is a fiber–cofiber sequence in a stable $\infty$-category with a t-structure. There is a long exact sequence in the heart

$$
\cdots\to H^n(X)\to H^n(Y)\to H^n(Z)
\xrightarrow{\partial}
H^{n+1}(X)\to H^{n+1}(Y)\to\cdots.
$$

The boundary map $\partial$ comes from applying truncation to the connecting morphism $Z\to\Sigma X$ of the triangle. Exactness means that the image equals the kernel at each term. The theorem uses the abelian structure of the heart from External Theorem 20.J. Rotating triangles and applying truncation functors give the rest of the construction.

**Example 20.S.** If $C=D(\mathcal A)$ is the derived $\infty$-category of an abelian category $\mathcal A$ with its standard t-structure, then

$$
D(\mathcal A)^\heartsuit\simeq\mathcal A.
$$

For an object $X$, its $H^n(X)$ is the ordinary $n$th cohomology object of the chain complex. If a morphism $f:A\to B$ lies in the heart, then $\operatorname{fib}(f)$ and $\operatorname{cofib}(f)$ are represented by two-term complexes. Proposition 20.I recovers the ordinary kernel and cokernel in $\mathcal A$.

In the example with integers, $H^0(\operatorname{fib}(m))=0$ and $H^0(\operatorname{cofib}(m))=\mathbb Z/m$ are precisely the ordinary kernel and cokernel. The fiber still has nonzero $H^1=\mathbb Z/m$. Chapter 26 uses the cofiber to identify exactly which objects become zero upon inverting $m$.

## 20.7 Filtrations and Spectral Sequences

**Definition 20.K.** An increasingly filtered object consists of a diagram $p\mapsto F_pX$ indexed by $p\in\mathbb Z$ with compatible maps to $X$, for example

$$
0=F_{-1}X\to F_0X\to F_1X\to\cdots\to X.
$$

Its $p$th associated graded object is defined by

$$
\operatorname{gr}_pX=\operatorname{cofib}(F_{p-1}X\to F_pX).
$$

In a stable $\infty$-category with a t-structure, a spectral sequence organizes the cohomology of a filtered object through the cohomology of the individual $\operatorname{gr}_pX$.

**External Theorem 20.L (The spectral sequence of a finite filtration).** Let $C$ have a t-structure and let $X$ have a finite increasing filtration

$$
0=F_{-1}X\to F_0X\to\cdots\to F_NX=X.
$$

Then the exact couple construction gives a finite, hence strongly convergent, cohomological spectral sequence

$$
E_1^{p,q}=H^{p+q}(\operatorname{gr}_pX)
\Longrightarrow
H^{p+q}(X).
$$

For this increasing filtration, $d_r$ has bidegree $(-r,r+1)$. It decreases filtration degree by $r$ and increases total cohomological degree by $1$. The page $E_\infty$ is the associated graded of the finite filtration induced by $F_\bullet X$ on $H^*(X)$. Theorem 20.U works out the convergence calculation for this finite case. [Lurie, HA, §1.2.2, with cohomological indexing](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=52)

**Definition 20.M.** An exact couple consists of a pair of bigraded objects $D,E$ and three homogeneous morphisms of fixed bidegrees

$$
D\xrightarrow{i}D,\qquad D\xrightarrow{j}E,\qquad E\xrightarrow{k}D
$$

forming a triangle

$$
D\xrightarrow{j}E\xrightarrow{k}D\xrightarrow{i}D
$$

that is exact in the heart. Define the differential of the exact couple by

$$
d=jk:E\to E,
$$

Exactness gives $kj=0$, hence $d^2=0$. The derived exact couple uses $D'=\operatorname{im}i$ and $E'=\ker d/\operatorname{im}d$. For $i'$, restrict $i$. For $j'$, send $ix$ to $[jx]$. For $k'$, send the cycle class $[z]$ to $kz$. The formula for the second map is well defined because $\ker i=\operatorname{im}k$, so changing $x$ changes $jx$ by an element in the image of $jk$. The formula for the third map is well defined because $d z=0$ implies $kz\in\ker j=\operatorname{im}i$ and $k$ vanishes on $\operatorname{im}j$.

For example, if $j'(ix)=0$, then $jx=jky$ for some $y$, so $x-ky\in\ker j=\operatorname{im}i$. Since $iky=0$, this gives $ix\in\operatorname{im}i'$. If $k'[z]=0$, then $kz=0$. Writing $z=jx$ gives $[z]=j'(ix)$. If $w\in D'$ and $i'w=0$, write $w=kz$. Because $w\in D'=\ker j$, we have $dz=0$ and hence $w=k'[z]$. The reverse inclusions follow from vanishing of consecutive composites in the original couple. In an abelian category the representative calculations can be read in terms of generalized elements after pulling back along epimorphisms, or directly through factorizations via images and quotients. Iterating the same image and quotient operations gives the successive pages.

**Construction 20.N.** The filtered object

$$
\cdots\to F_{p-1}X\to F_pX\to F_{p+1}X\to\cdots
$$

gives the cofiber triangles

$$
F_{p-1}X\to F_pX\to\operatorname{gr}_pX\to\Sigma F_{p-1}X.
$$

Apply cohomology to the triangles and arrange them by $p$ to obtain an exact couple. Set $D_1^{p,q}=H^{p+q}(F_pX)$. Then $i$ comes from the filtration maps, $j$ comes from the quotient maps to $\operatorname{gr}_p X$, and $k$ is the connecting map into $H^{p+q+1}(F_{p-1}X)$. The resulting $E_1$ page is

$$
E_1^{p,q}=H^{p+q}(\operatorname{gr}_pX),
$$

The first differential $jk$ lowers filtration degree by one. The differential on page $r$ lifts the connecting map along $i^{r-1}$ before passing to the relevant associated graded object. It therefore lowers filtration degree by $r$ and still raises total degree by one.

**Definition 20.O.** Strong convergence in this section means that the induced filtration on each $H^n(X)$ is exhaustive, separated, and complete, and that $E_\infty^{p,n-p}$ identifies with the $p$th graded piece of the filtration. A finite filtration meets these three filtration conditions automatically. Recovering the target from the graded pieces can still involve finitely many extensions. For example, filter $\mathbb Z/4$ by the subgroup $2\mathbb Z/4$ and filter $(\mathbb Z/2)^2$ by its first factor. Both are concentrated in degree $0$, their spectral sequences each have two nonzero terms $\mathbb Z/2$, and all differentials vanish. The targets are respectively a nonsplit and a split extension.

**Definition 20.T.** An increasingly filtered object $F_\bullet X$ is finitely filtered if there are integers $a\le b$ such that

$$
F_pX\simeq0\quad(p<a),\qquad
F_pX\longrightarrow X\text{ is an equivalence}\quad(p\ge b).
$$

Then $X$ is built from the finitely many graded pieces $\operatorname{gr}_aX,\dots,\operatorname{gr}_bX$.

**Theorem 20.U (Convergence for a finite filtration).** Let $C$ have a t-structure and let $X$ be a finitely filtered object. In each total degree, the spectral sequence of Construction 20.N converges strongly to the finite filtration of $H^*(X)$. More precisely,

$$
E_\infty^{p,q}\cong
\operatorname{gr}_pH^{p+q}(X).
$$

**Proof.** Every page is supported in $a\le p\le b$, so once the page index exceeds $b-a$, all incoming and outgoing differentials vanish. For fixed $p,n$, compute the stable page in the initial exact couple. After $r-1$ derivations, the surviving initial cycles are $k^{-1}(\operatorname{im} i^{r-1})$ and the boundaries removed are $j(\ker i^{r-1})$, with the source and target of $i$ shifted in filtration degree. These descriptions follow from $d=jk$ and from the successive replacements of $D$ by $\operatorname{im}i$.

For sufficiently large $r$, the image $\operatorname{im} i^{r-1}$ in the target of $k$ comes from a zero filtration stage. The stable cycles are therefore $\ker k=\operatorname{im}j$. The boundaries affecting $H^n(F_pX)$ come from elements that vanish at some later stage. They are now exactly the image under $j$ of $\ker(H^n(F_pX)\to H^n(X))$. Also, $\ker j$ is the image of $H^n(F_{p-1}X)\to H^n(F_pX)$. Thus $E_\infty^{p,n-p}$ is $\operatorname{im}(H^n(F_pX)\to H^n(X))$ modulo $\operatorname{im}(H^n(F_{p-1}X)\to H^n(X))$, precisely the associated graded of the target. Finiteness of the induced filtration gives strong convergence. $\square$

**Definition 20.V.** The increasing filtration $F_\bullet X$ is exhaustive if the natural map

$$
\operatorname*{colim}_pF_pX\to X
$$

is an equivalence. It is separated if

$$
\lim_{m\ge0}F_{-m}X\simeq0
$$

where the limit is taken over the inverse tower $F_0X\leftarrow F_{-1}X\leftarrow F_{-2}X\leftarrow\cdots$. It is complete if the following natural map is an equivalence.

$$
X\longrightarrow\lim_{m\ge0} X/F_{-m}X.
$$

With this object-level definition the two conditions are equivalent whenever the relevant limits exist. Take the fibers $F_{-m}X$ term by term, then use preservation of fibers by limits to find that the fiber of the completion map is $\lim_{m\ge0}F_{-m}X$.

## 20.8 Truncation Towers and Convergence

**Definition 20.W.** A stable $\infty$-category with a t-structure is left complete if the following comparison functor is an equivalence.

$$
C\longrightarrow\lim_{n\ge0} C_{\le n},\qquad
X\longmapsto(\tau_{\le n}X)_{n\ge0}.
$$

The $\infty$-category on the right consists of compatible truncation towers with transition functors $\tau_{\le n}:C_{\le n+1}\to C_{\le n}$. Left completeness requires $X\to\lim_n\tau_{\le n}X$ to be an equivalence for every $X$. It also requires every compatible truncation tower $(X_n)$ to arise from the truncations of some $X$. Dually, right completeness means that $C^{op}$ with the dual t-structure is left complete, in which case $\operatorname*{colim}_{n\ge0}\tau_{\ge -n}X\to X$ is an equivalence. [Lurie, HA, §1.2.1, definition following Proposition 1.2.1.17](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=45)

**External Theorem 20.X (Convergence of a bounded-below increasing filtration).** Let $C$ be a stable $\infty$-category with sequential colimits and a t-structure whose $C_{\le0}$ is closed under sequential colimits. Suppose the filtration $F_\bullet X$ is exhaustive and that $F_pX\simeq0$ for sufficiently small $p$. For each $p,q$, the outgoing differential from $E_r^{p,q}$ vanishes for sufficiently large $r$, so the later pages form a sequence of epimorphisms there. Its colimit $E_\infty^{p,q}$ is isomorphic to the $p$th graded piece of the induced exhaustive filtration on $H^{p+q}(X)$. Here $E_\infty$ is defined by a colimit. Eventual stabilization at each position requires a separate check, for instance the local finiteness condition in Proposition 20.Z. [Lurie, HA, Proposition 1.2.2.14, with cohomological indexing](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=52)

**Example 20.Y (The Postnikov spectral sequence).** In a stable $\infty$-category with a left complete t-structure, the Postnikov tower

$$
\cdots\to\tau_{\le n}X\to\tau_{\le n-1}X\to\cdots
$$

has successive layers given by the cohomology objects. In fact $\operatorname{fib}(\tau_{\le n}X\to\tau_{\le n-1}X)\simeq\Sigma^n H^{-n}(X)$. Applying a cohomological functor to the tower gives an exact couple from the truncation triangles. To identify the graded result of the spectral sequence with the value of the functor on $X$, one must also check that the functor is compatible with the limit of the tower and that the appropriate spectral sequence convergence conditions hold.

**Proposition 20.Z.** Suppose $F_\bullet X$ is bounded below and exhaustive, and for each total degree $n$ the term $H^{n}(\operatorname{gr}_pX)$ is nonzero at only finitely many $p$. Then the corresponding spectral sequence has only finitely many possible nonzero differentials into or out of total degree $n$.

**Proof.** Fix total degree $n$. Incoming differentials originate in total degree $n-1$, and outgoing differentials reach total degree $n+1$. By hypothesis, the initial page in each of the three total degrees has nonzero terms at only finitely many filtration positions. Subsequent pages are supported at the same positions or fewer. Since $d_r$ lowers filtration degree by $r$, no nonzero differential can involve total degree $n$ once $r$ exceeds the maximum distance between these positions. The page therefore stabilizes in this total degree. $\square$

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-20)

<div data-mb-exercise="ct-20-1">

**Exercise 20.1.** Show that the zero morphisms of a pointed ordinary category come from the zero object.

</div>

<div data-mb-exercise="ct-20-2">

**Exercise 20.2.** Write down the mapping cone of a map of chain complexes and compare it with the cofiber.

</div>

<div data-mb-exercise="ct-20-3">

**Exercise 20.3.** In $D(\mathbb Z)$ take the degree $0$ morphism $f=2:\mathbb Z/4\to\mathbb Z/4$. Compute the cohomology of $\operatorname{cofib}(f)$ using a two-term complex, then read off the kernel and cokernel of $f$ in the heart.

</div>

<div data-mb-exercise="ct-20-4">

**Exercise 20.4.** Look up the sequential spectrum model for spectra and give its structure maps.

</div>

<div data-mb-exercise="ct-20-5">

**Exercise 20.5.** Explain how stability and the t-structure axioms enter the proof that the heart is abelian.

</div>

<div data-mb-exercise="ct-20-6">

**Exercise 20.6.** Use stability to prove $\Omega\Sigma X\simeq X$.

</div>

<div data-mb-exercise="ct-20-7">

**Exercise 20.7.** Let $F:C\to D$ be exact. Prove $F(\Sigma X)\simeq\Sigma F(X)$.

</div>

<div data-mb-exercise="ct-20-8">

**Exercise 20.8.** Give the adjoint structure maps $E_n\to\Omega E_{n+1}$ of a sequential prespectrum.

</div>

<div data-mb-exercise="ct-20-9">

**Exercise 20.9.** Give the structure maps of the sphere prespectrum $E_n=S^n$. Compare the connected components of $S^0$ and $\Omega S^1$ and decide whether this prespectrum is already an $\Omega$-spectrum.

</div>

<div data-mb-exercise="ct-20-10">

**Exercise 20.10.** Use External Theorem 20.D to recover the homotopy groups of a mapping spectrum from $hC$ with its suspension. State which additional data spectral enrichment specifies directly.

</div>

<div data-mb-exercise="ct-20-11">

**Exercise 20.11.** Prove that an exact functor induces $hC(\Sigma^nX,Y)\to hD(\Sigma^nFX,FY)$.

</div>

<div data-mb-exercise="ct-20-12">

**Exercise 20.12.** Explain why a ring spectrum should be regarded as an $E_1$-algebra in $\mathbf{Sp}$.

</div>

<div data-mb-exercise="ct-20-13">

**Exercise 20.13.** Explain why $H^0(\operatorname{fib}(f))$ lies in the heart.

</div>

<div data-mb-exercise="ct-20-14">

**Exercise 20.14.** For a morphism $f:A\to B$ in the heart, state the universal property of its cokernel and compare it with $H^0(\operatorname{cofib}(f))$.

</div>

<div data-mb-exercise="ct-20-15">

**Exercise 20.15.** Give the associated graded objects for the two-step filtration $0\to F_0X\to X$.

</div>

<div data-mb-exercise="ct-20-16">

**Exercise 20.16.** Prove $d^2=0$ in an exact couple.

</div>

<div data-mb-exercise="ct-20-17">

**Exercise 20.17.** Explain why a finite filtration gives only finitely many nonzero $E_1^{p,q}$ in each total degree.

</div>

<div data-mb-exercise="ct-20-18">

**Exercise 20.18.** Explain why the $E_\infty$ page generally gives the associated graded of the target, with any extensions still to be resolved.

</div>

<div data-mb-exercise="ct-20-19">

**Exercise 20.19.** In a category with biproducts, define the sum $f+g$ of two morphisms $f,g:A\to B$.

</div>

<div data-mb-exercise="ct-20-20">

**Exercise 20.20.** In an additive category show that if $\ker(f)=0$, then $f$ is a monomorphism.

</div>

<div data-mb-exercise="ct-20-21">

**Exercise 20.21.** For the triangle in the derived category given by the short exact sequence $0\to A\to B\to C\to0$, write the long exact sequence of External Theorem 20.R.

</div>

<div data-mb-exercise="ct-20-22">

**Exercise 20.22.** List all the $\operatorname{gr}_pX$ of the three-step filtration $0\to F_0X\to F_1X\to X$.

</div>

<div data-mb-exercise="ct-20-23">

**Exercise 20.23.** Explain why a finite filtration rules out the problem of infinitely many extensions in a spectral sequence.

</div>

<div data-mb-exercise="ct-20-24">

**Exercise 20.24.** Explain why the ordinary cohomology objects of a complex belong to the heart for the standard t-structure.

</div>

<div data-mb-exercise="ct-20-25">

**Exercise 20.25.** Explain what it means for a filtration to be exhaustive.

</div>

<div data-mb-exercise="ct-20-26">

**Exercise 20.26.** Compare the separated and complete conditions.

</div>

<div data-mb-exercise="ct-20-27">

**Exercise 20.27.** State the definition of a left complete t-structure.

</div>

<div data-mb-exercise="ct-20-28">

**Exercise 20.28.** Explain which obstructions to spectral sequence convergence a finite filtration rules out automatically.

</div>

<div data-mb-exercise="ct-20-29">

**Exercise 20.29.** Relate the graded pieces of a Postnikov tower to its cohomology objects.

</div>

<div data-mb-exercise="ct-20-30">

**Exercise 20.30.** Prove that the finitely many nonzero terms in Proposition 20.Z rule out an infinite chain of differentials.

</div>

<div data-mb-exercise="ct-20-31">

**Exercise 20.31.** Derive $\operatorname{fib}(f)\simeq\Omega\operatorname{cofib}(f)$ in a stable $\infty$-category.

</div>

<div data-mb-exercise="ct-20-32">

**Exercise 20.32.** Suppose $F:C\to D$ preserves zero objects and finite colimits. Prove that $F$ commutes with the loop functor.

</div>

<div data-mb-exercise="ct-20-33">

**Exercise 20.33.** Explain why an exact functor of triangulated categories may lack information about the mapping spectra.

</div>
