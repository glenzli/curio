# Notation

This page collects the fixed notation used throughout Category Theory. The same notation is used in the chapters that follow.

## Set Theory and Size

- Fix Grothendieck universes
  $$
  \omega\in\mathcal U\in\mathcal V\in\mathcal W.
  $$
  Unless stated otherwise, a set means an $\mathcal U$-small set, that is, a set in bijection with an element of $\mathcal U$.
- The notation $\mathbf{Set}_{\mathcal U}$ denotes the category of sets in $\mathcal U$. It is small at level $\mathcal V$ and locally $\mathcal U$-small, but it is not small at level $\mathcal U$.
- The category $\mathbf{Cat}_{\mathcal U}$ has as objects codes for categories whose object and total morphism sets are in $\mathcal U$. Its morphisms are functors. It is small at level $\mathcal V$ and locally $\mathcal U$-small by Proposition A.5.
- A category is $\mathcal U$-small if its object set and total morphism set are $\mathcal U$-small. It is locally $\mathcal U$-small if each Hom-set is $\mathcal U$-small.
- Unless otherwise stated, ordinary categories are small at level $\mathcal V$ and locally $\mathcal U$-small. The word “small” in small category, small limit, and small colimit means $\mathcal U$-small.
- An essentially $\mathcal U$-small category is equivalent to an $\mathcal U$-small category. Its given object set need not itself belong to $\mathcal U$.

## Ordinary Category Theory

- We usually denote a category by $\mathcal C,\mathcal D,\mathcal E$.
- We write a typical object as $X\in\mathcal C$ or $X\in\operatorname{Ob}(\mathcal C)$.
- We write the Hom-set as
  $$
  \mathcal C(X,Y)=\operatorname{Hom}_{\mathcal C}(X,Y).
  $$
- For a morphism $f\in\mathcal C(X,Y)$ we write $f:X\to Y$.
- We write the identity morphism as $\operatorname{id}_X:X\to X$.
- For the composite $X\xrightarrow{f}Y\xrightarrow{g}Z$ we write $g\circ f:X\to Z$.
- We write the opposite category as $\mathcal C^{\operatorname{op}}$.
- We write a functor as $F:\mathcal C\to\mathcal D$.
- We write a natural transformation as $\alpha:F\Rightarrow G$ and its component at $X$ as $\alpha_X:F(X)\to G(X)$.
- We write the functor category as
  $$
  \operatorname{Fun}(\mathcal C,\mathcal D).
  $$
- We write the set of natural transformations as
  $$
  \operatorname{Nat}(F,G).
  $$
  If the source category $\mathcal C$ is $\mathcal U$-small and the target is locally $\mathcal U$-small, this set is $\mathcal U$-small. If $\mathcal C$ is only small at level $\mathcal V$, it is in general only guaranteed to be $\mathcal V$-small.

## Presheaves, Yoneda, and Representability

- For an $\mathcal U$-small category $\mathcal C$, the notation $\widehat{\mathcal C}$ denotes the category of presheaves with values in $\mathcal U$-small sets:
  $$
  \widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set}_{\mathcal U}).
  $$
- We write the Yoneda embedding as
  $$
  y:\mathcal C\to\widehat{\mathcal C},\qquad
  X\mapsto h_X=\mathcal C(-,X).
  $$
- We write the covariant representable functor as $\mathcal C(X,-)$ and the contravariant representable functor as $\mathcal C(-,X)$.
- We express universal properties as natural isomorphisms where possible, for example
  $$
  \mathcal C(X,\lim D)\cong \operatorname{Cone}(X,D).
  $$

## Limits, Adjunctions, and Kan Extensions

- We usually write the small indexing category as $\mathcal J$.
- We write a diagram as $D:\mathcal J\to\mathcal C$.
- We write limits and colimits as $\lim_{\mathcal J}D$ and $\operatorname{colim}_{\mathcal J}D$, respectively.
- For $U:\mathcal I\to\mathcal J$, cofinality uses the comma categories $j/U$, and initiality uses $U/j$.
- We write an adjunction as
  $$
  F:\mathcal C\rightleftarrows\mathcal D:G,\qquad F\dashv G.
  $$
- We write the unit and counit as
  $$
  \eta:\operatorname{id}_{\mathcal C}\Rightarrow GF,\qquad
  \varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}.
  $$
- We write left and right Kan extensions along $K:\mathcal C\to\mathcal D$ as
  $$
  \operatorname{Lan}_K F,\qquad \operatorname{Ran}_K F.
  $$
- We write comma categories as $K/d$, $d/K$, $\mathcal C/X$, or $X/\mathcal C$.
- We write the category of elements as $\int_{\mathcal C}P$.
- We usually write a reflective subcategory as
  $$
  L:\mathcal C\rightleftarrows\mathcal A:I,\qquad L\dashv I,
  $$
  Here $I:\mathcal A\hookrightarrow\mathcal C$ is the inclusion. For a coreflective subcategory we write $I\dashv R$.
- We write a monad as $(T,\eta,\mu)$, its Kleisli category as $\mathcal C_T$, and its Eilenberg–Moore category as $\mathcal C^T$. We write the free–forgetful adjunction as
  $$
  F^T:\mathcal C\rightleftarrows\mathcal C^T:U^T,
  $$
  We write the Kleisli adjunction as $J:\mathcal C\rightleftarrows\mathcal C_T:G_T$.

## Monoidal Categories, Enrichment, and Coends

- We write the monoidal unit as $\mathbb 1$.
- We write the internal Hom as $[X,Y]$.
- We write an end and a coend as
  $$
  \int_C H(C,C),\qquad \int^C H(C,C).
  $$
- We write Day convolution as $P\star Q$.
- We usually write the base monoidal category for enrichment as $\mathcal V$.
- In an $\mathcal V$-enriched category, we write the Hom object as $\mathcal A(A,B)\in\mathcal V$.
- We write the enriched natural transformation object as $\operatorname{Nat}_{\mathcal V}(F,G)$.
- We write the enriched functor category as $\operatorname{Fun}_{\mathcal V}(\mathcal A,\mathcal B)$.
- In an enriched category, we tensor the object $A$ by $V\in\mathcal V$ to obtain $V\odot A$, and cotensor it by $V$ to obtain $A^V$.

## Toposes and Presentable Categories

- We usually denote a regular cardinal by $\kappa$.
- For the full subcategory of $\kappa$-compact objects, we write $\mathcal C_\kappa$.
- We write the Ind-completion as $\operatorname{Ind}_\kappa(\mathcal A)$.
- We write a site as $(\mathcal C,J)$.
- We write the category of sheaves as $\operatorname{Sh}(\mathcal C,J)$.
- We write the category of $\infty$-sheaves as $\operatorname{Sh}_\infty(\mathcal C,J)$.
- We write the $\infty$-category of spaces as $\mathcal S$.
- We usually denote the augmented simplicial object of a cover or a hypercover by $U_\bullet\to U$.
- We write the matching object of a hypercover as $M_n(U_\bullet)$.
- We often write an $\infty$-topos as $\mathcal X,\mathcal Y$.
- For the category of space-valued presheaves on a small $\infty$-category $C$, we write
  $$
  \mathcal P(C)=\operatorname{Fun}(C^{op},\mathcal S).
  $$
- We write the $\infty$-Yoneda embedding as $j:C\to\mathcal P(C)$.
- We write the Ind-completion of an $\infty$-category as $\operatorname{Ind}_\kappa(C)$.
- For presentable $\infty$-categories, we write their $\infty$-category with left adjoints as $\operatorname{Pr}^L$, and the corresponding one with right adjoints as $\operatorname{Pr}^R$.
- For the full subcategory of $n$-truncated objects, we write $\mathcal X_{\le n}$.
- We write the $n$-truncation functor as $\tau_{\le n}$.
- We write the hypercompletion of an $\infty$-topos $\mathcal X$ as $\widehat{\mathcal X}$.
- We write a geometric morphism as $f:\mathcal X\to\mathcal Y$ and its adjunction as
  $$
  f^*:\mathcal Y\rightleftarrows\mathcal X:f_*.
  $$
- We write the $\infty$-category of spectra as $\mathbf{Sp}$.
- We write the heart as $C^\heartsuit$.

## Higher Category Theory

- The notation $\Delta$ denotes the simplex category. Its objects are finite nonempty linearly ordered sets $[n]=\{0<\cdots<n\}$, and its morphisms are order-preserving maps.
- The notation $\mathbf{sSet}_{\mathcal U}$ denotes the category of $\mathcal U$-small simplicial sets.
  $$
  \operatorname{Fun}(\Delta^{\operatorname{op}},\mathbf{Set}_{\mathcal U}).
  $$
- We write the standard $n$-simplex as $\Delta^n$.
- In $\Delta$ we write a coface map as $\delta^i:[n-1]\to[n]$ and a codegeneracy map as $\sigma^i:[n+1]\to[n]$. On a simplicial set $X$ they induce $d_i:X_n\to X_{n-1}$ and $s_i:X_n\to X_{n+1}$, respectively.
- We write the $i$th horn as $\Lambda_i^n\subseteq\Delta^n$.
- We write the join of simplicial sets as $X\star Y$. The cone point of $K^{\triangleleft}=\Delta^0\star K$ is on the left, and that of $K^{\triangleright}=K\star\Delta^0$ is on the right.
- We write a slice quasi-category as $C_{/p}$ or $C_{p/}$.
- In the marked simplicial set $C^\flat$ only the degenerate edges are marked, while in $C^\sharp$ all edges are marked. For a quasi-category $C$, the notation $C^\natural$ marks the equivalences. For a Cartesian fibration $p:X\to S$, the notation $X^\natural_p$ marks all $p$-Cartesian edges.
- We write the scaled nerve as $N^{sc}(\mathcal B)$.
- We write the $2$-category of the walking adjunction as $\operatorname{Adj}$.
- A quasi-category is a simplicial set satisfying all inner horn-filling conditions.
- Unless stated otherwise, an $\infty$-category means a quasi-category.
- For the nerve of an ordinary category $\mathcal C$, we write $N(\mathcal C)$.
- The notation $\mathcal{Cat}_\infty$ denotes the $\infty$-categories of small size, organized as an $\infty$-category. The universe level is determined by the context.
- We denote Cartesian and coCartesian fibrations by $\operatorname{CartFib}_{/S}$ and $\operatorname{coCartFib}_{/S}$, respectively.
- In a Cartesian fibration, the restriction functor along $\alpha:s\to t$ is written $\alpha^*:X_t\to X_s$.
- We denote the $\infty$-category of Cartesian sections by $\operatorname{Sect}^{Cart}_S(X)$.

## Stability, Higher Algebra, and Morita Theory

- We write a mapping spectrum in a stable $\infty$-category as $\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)$.
- We write the smash product of spectra as $E\wedge F$.
- We index t-structures using suspension, with $C_{\ge n}=\Sigma^n C_{\ge0}$ and $C_{\le n}=\Sigma^n C_{\le0}$. The two truncations are $\tau_{\ge n},\tau_{\le n}$, and the $n$th cohomology is $H^n(X)=\tau_{\le0}\tau_{\ge0}(\Sigma^n X)$. Homological indexing has the opposite sign.
- We write a filtered object as $F_\bullet X$ and its associated graded object as $\operatorname{gr}_pX$.
- We write the $E_r$-page of a spectral sequence as $E_r^{p,q}$.
- We write the $\infty$-categories of left modules, right modules, and bimodules as $\operatorname{LMod}_A(C)$, $\operatorname{RMod}_A(C)$, and ${}_{A}\operatorname{BMod}_{B}(C)$, respectively.
- We write the relative tensor product as $M\otimes_A N$.
- We write the two-sided bar construction as $\operatorname{Bar}_\bullet(M,A,N)$.
- We write a Morita $\infty$-category as $\operatorname{Mor}_1(C)$.
- We write the center of an algebra $A$ as $Z(A)$.
- We write factorization homology as $\int_M A$.
- We denote a profunctor by $P:\mathcal C\nrightarrow\mathcal D$, meaning $P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}$.
- The companion and conjoint profunctors associated to a functor $F:\mathcal C\to\mathcal D$ are $F_*$ and $F^*$, respectively.
- We write the Cauchy or Karoubi completion as $\operatorname{Kar}(\mathcal C)$.
- We write a weighted colimit as $W\star D$.
- We also denote an $\mathcal V$-profunctor by $M:\mathcal A\nrightarrow\mathcal B$, meaning $M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V$.
- We write the bicategory of enriched profunctors as $\mathbf{Prof}_{\mathcal V}$.
- We often write the subcategory of compact objects as $C^\omega$.
- We often write a localizing subcategory as $L\subseteq C$ and a Verdier quotient as $C/L$.
- We usually write a Bousfield localization as $L:C\to C$. We write the $L$-acyclic fiber as $A_X$.
- We write the category of chain complexes of $k$-modules as $\operatorname{Ch}(k)$.
- We often write a dg category as $\mathcal A,\mathcal B$ and its homotopy category as $H^0(\mathcal A)$.
- We write the category of right dg modules as $\operatorname{Mod}_{\mathcal A}$ and the derived $\infty$-category of modules as $D(\mathcal A)$.
- We write a representable right dg module as $h_a=\mathcal A(-,a)$.
- We write the subcategory of perfect dg modules as $\operatorname{Perf}(\mathcal A)$.
- We write the dg nerve as $N_{\operatorname{dg}}(\mathcal A)$.
- We write a dg bimodule as $M:\mathcal A\nrightarrow\mathcal B$ or $M:\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k)$.
- We write the derived relative tensor product of dg bimodules as $M\otimes^{\mathbb L}_{\mathcal B}N$.
- We write Hochschild chains as $HH(\mathcal A)$.
- We often write the coefficient category for the six operations as $\mathcal D(X)$.
- For a morphism $f:X\to Y$, we write the six operations as
  $$
  f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes_X-,\quad \underline{\operatorname{Hom}}_X(-,-).
  $$
- We write the unit object of $\mathcal D(X)$ as $\mathbb 1_X$.
- In a Cartesian square, we often denote the top horizontal map by $g'$ and the left vertical map by $f'$. Together with $f,g$ they satisfy $fg'=gf'$.
- We write the structure morphism as $p_X:X\to *$ and the dualizing object as $\omega_X=p_X^!\mathbb 1_*$.
- We write the Verdier duality functor as $\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)$.
- We write a relative category as $(\mathcal C,W)$, where $W$ is the class of weak equivalences.
- We write the $\infty$-categorical localization as $\mathcal C[W^{-1}]$.
- For a simplicial category, we write the Hom-simplicial set as $\operatorname{Map}_{\mathcal A}(x,y)$ and the homotopy category as $\pi_0\mathcal A$.
- We write Dwyer–Kan simplicial localization as $L(\mathcal C,W)$.
- We write the coherent nerve as $N_{\operatorname{hc}}$.
- We often abbreviate complete Segal space to CSS and denote a simplicial space by $X:\Delta^{op}\to\mathcal S$.
- We write the $\infty$-categories that are small, idempotent-complete, and stable, organized as an $\infty$-category, as $\operatorname{Cat}^{\operatorname{perf}}_\infty$.
- We write additive and localizing motives as $\operatorname{Mot}_{\operatorname{add}}$ and $\operatorname{Mot}_{\operatorname{loc}}$, respectively, with universal functors $U_{\operatorname{add}}$ and $U_{\operatorname{loc}}$.
- We write algebraic $K$-theory, Hochschild homology, and topological Hochschild homology as $K(C)$, $HH(C)$, and $THH(C)$, respectively.
- We write the constructible derived category as $D^b_c(X,\Lambda)$ or $D^b_c(X)$.
- We often write the inclusion of a stratum as $i_\alpha:S_\alpha\hookrightarrow X$.
- We write the two halves of the perverse t-structure as ${}^pD^{\le0}(X)$ and ${}^pD^{\ge0}(X)$.
- We write the heart of perverse sheaves as $\operatorname{Perv}(X)$.
- We write the intermediate extension along an open immersion $j:U\hookrightarrow X$ as $j_{!*}$.
- We write nearby cycles and vanishing cycles as $\psi_f$ and $\phi_f$, respectively.
- We write the Bousfield class of a spectrum $E$ as $\langle E\rangle$.
- We write Morava $K$-theory as $K(n)$ and often write Johnson–Wilson localization as $L_n$.
- We write a telescope spectrum as $T(n)$ and finite localization as $L_n^f$.
- We write $K(n)$-localization as $L_{K(n)}$.
- We write the sheaf of differential operators as $D_X$ and the derived category of regular holonomic $D_X$-modules as $D^b_{\operatorname{rh}}(D_X)$.
- We write the de Rham and solution functors as $\operatorname{DR}_X$ and $\operatorname{Sol}_X$, respectively.
- We write the characteristic variety as $\operatorname{Char}(M)\subseteq T^*X$.
- We write the category of connective $E_\infty$-rings, as an $\infty$-category, as $\operatorname{CAlg}^{cn}$. We write the category of derived affines as $\operatorname{dAff}$.
- We write a derived prestack as $F:\operatorname{dAff}^{op}\to\mathcal S$.
- For a derived stack, we write quasi-coherent complexes as $\operatorname{QCoh}(X)$ and perfect complexes as $\operatorname{Perf}(X)$.
- We write the cotangent complex as $L_A,L_{B/A},L_X$. At a point $x$ we write the tangent complex as $T_xX$.
- We write ind-coherent sheaves as $\operatorname{IndCoh}(X)$ and the subcategory cut out by a singular support condition as $\operatorname{IndCoh}_{\mathcal N}(X)$.
- In an $\infty$-category, we usually write a monad as $T:C\to C$ and its $\infty$-category of algebras as $\operatorname{Alg}_T(C)$.
- We write the Čech nerve as $U_\bullet\to X$ and its totalization as $\operatorname{Tot}$.
- We write the fiber functor of a neutral Tannakian category as $\omega:\mathcal C\to\operatorname{Vect}_k^{fd}$.
- We write the group functor of tensor automorphisms as $\operatorname{Aut}^{\otimes}(\omega)$.
- We write the classifying stack as $BG$ and the category of representations as $\operatorname{Rep}(G)$.
- We often write a tensor triangular category as $T$ and its Balmer spectrum as $\operatorname{Spc}(T)$.
- We write the Balmer support of an object $x\in T$ as $\operatorname{supp}(x)$.
- We often write a prime thick tensor ideal as $\mathfrak p$.
- We write topological Hochschild homology as $THH(C)$ or $THH(R)$.
- We write topological cyclic homology as $TC(C)$ or $TC(R)$.
- We write the circle group as $\mathbb T=S^1$ and the Tate construction as $X^{tC_p}$.
- We write the cyclotomic trace as $\operatorname{tr}_{cycl}:K(C)\to TC(C)$.
- We write the Goodwillie $n$-excisive approximation as $P_nF$ and the homogeneous layer as $D_nF$.
- We write the cross-effect as $\operatorname{cr}_nF$ and the Goodwillie derivative as $\partial_nF$.
- We denote the category of smooth schemes over $S$ by $\operatorname{Sm}_S$ and motivic spaces by $\mathbf H(S)$.
- We write the stable motivic homotopy category as $\mathbf{SH}(S)$.
- We write the Tate sphere as $T=\mathbb A^1/(\mathbb A^1\setminus0)$ and the Thom space as $\operatorname{Th}(V)$.
- We write the motivic Eilenberg–Mac Lane spectrum as $H\mathbb Z$.
- We write the subobject poset as $\operatorname{Sub}_{\mathcal C}(X)$ and its existential left adjoint as $\exists_f$.
- On slices, we write substitution, dependent sum, and dependent product as
  $$
  \Sigma_f\dashv f^*\dashv\Pi_f.
  $$
- We write context extension in a comprehension category as $\Gamma.A\to\Gamma$.
- We write a universe as $\mathcal U$ and the type of equivalences in univalence as $\operatorname{Equiv}(A,B)$.
- We write the category of little disks as $\operatorname{Disk}_n$ and the category of manifolds as $\operatorname{Mfld}_n$.
- We write factorization homology as $\int_MA$ and the overcategory of disks as $\operatorname{Disk}_{n/M}$.
- We write the category of $E_n$-algebras as $\operatorname{Alg}_{E_n}(C)$.
- We write the $n$-fold delooping as $B^nA$ and the compactly supported mapping space as $\operatorname{Map}_c(M,B^nA)$.
- We write the category of profinite sets as $\operatorname{ProFin}$.
- We write condensed sets and condensed abelian groups as $\operatorname{Cond}(\mathbf{Set})$ and $\operatorname{Cond}(\mathbf{Ab})$, respectively.
- We write the condensation of a discrete set or a topological space as $\underline A$ or $\underline T$.
- We write solidification as $(-)^{\mathrm{solid}}$ and the solid tensor product as $\otimes^{\mathrm{solid}}$.
- We write solid $A$-modules as $\operatorname{Mod}^{\mathrm{solid}}_A$ and the solid derived category as $D_{\mathrm{solid}}(A)$.
- For a theory $T$, we write its syntactic category as $\mathcal C_T^{\operatorname{syn}}$, its classifying topos as $\mathcal E_T$, and its generic model as $U_T$.
- We write the category of geometric morphisms as $\operatorname{Geom}(\mathcal F,\mathcal E)$ and the category of $T$-models as $\operatorname{Mod}_T(\mathcal F)$.
- We often write a tripos as $P:\mathcal C^{op}\to\mathbf{Heyt}$ and the classifying object for its generic predicate as $\Omega$.
- We write a relation as $R:X\nrightarrow Y$, the graph relation of a morphism $f$ as $\Gamma_f$, and the converse relation as $R^\circ$.
- We write the regular and exact completions as $\mathcal C_{\mathrm{reg}}$ and $\mathcal C_{\mathrm{ex}}$, respectively.
- We write the cohesive string of adjoints as $\Pi\dashv\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}$.
- We write the cohesive modalities as $\int,\flat,\sharp$. We write the modality in context $\Gamma$ as $\bigcirc_\Gamma$, the de Rham prestack as $X_{\mathrm{dR}}$, and the classical reduced quotient of a test ring as $R_{\mathrm{red}}$.
- We write the exit-path $\infty$-category of a stratified space as $\operatorname{Exit}(X)$.
- We write constructible sheaves as $\operatorname{Shv}_{cbl}(X;\mathcal S)$.
- We write the $n$-fold Morita category as $\operatorname{Alg}_n(C)$.
- We write the Morita trace as $\operatorname{Tr}(\operatorname{id}_A)$.
- We write the Koszul dual of an augmented $E_n$-algebra as $A^!$ and the $n$-fold bar construction as $\operatorname{Bar}^n(A)$.
- We write a derivator as $\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}$, its restriction functor as $u^*$, and a homotopy Kan extension as $u_!,u_*$.
- We write the derivator induced by an $\infty$-category $C$ as $\mathbb D_C(I)=h\operatorname{Fun}(N(I),C)$.
- We write the descent category of a stack as $\operatorname{Desc}(F,U_\bullet)$ and a classifying stack as $BG$.
- We write the descent category of a descent morphism $p:E\to B$ as $\operatorname{Desc}(p)$.
- We write the Galois group as $\operatorname{Gal}(L/K)$.
- A polynomial functor is represented by a diagram $I\xleftarrow{s}E\xrightarrow{p}B\xrightarrow{t}J$ and denoted by $P=\Sigma_t\Pi_ps^*$.
- We write the analytic functor of a species as $\widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n$.
- We usually write a W-type as $W$ and its structure map as $\alpha:P(W)\to W$. The stages in the initial chain for the initial algebra of an accessible endofunctor are denoted by $X_\alpha$.
- We write an $\infty$-cosmos as $\mathcal K$, its homotopy 2-category as $\mathcal K_2$, and a mapping quasi-category as $\operatorname{map}_{\mathcal K}(A,B)$.
- We express orthogonality of morphisms as $f\perp g$ and orthogonality of classes of morphisms using ${}^\perp\mathcal S$ and $\mathcal S^\perp$.
- We write an orthogonal factorization system as $(\mathcal E,\mathcal M)$ and a weak factorization system as $(\mathcal L,\mathcal R)$.
- We usually write a sketch as $\mathcal S$ and a theory as $\mathbb T$.
- We write the Karoubi envelope as $\operatorname{Kar}(\mathcal C)$.

## Language Used in Proofs

- We reserve “isomorphism” for an invertible morphism or a strict isomorphism of ordinary categories.
- In ordinary category theory, “equivalence” usually means equivalence of categories. In an $\infty$-category it refers to an equivalence edge in the corresponding mapping space. The context must specify which meaning is intended.
- Any claim of naturality must specify the variables in which it holds.
- When describing uniqueness in a higher-categorical setting, specify strict uniqueness, at-most-one uniqueness, or uniqueness up to a contractible space of choices.
