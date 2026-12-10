# Chapter 31 — Perverse Sheaves, Recollement, and t-Structures

To obtain a perverse sheaf, place a local system in degree $-1$ on a smooth complex curve and in degree $0$ on a point. The perverse t-structure expresses these shifts as support and cosupport conditions on the strata. The constant local system on a punctured ball can extend in several ways. The stalk and costalk at the origin determine which is the intermediate extension. For the six operations of an open–closed decomposition we use the notation of [Chapter 28](28_six_functor_formalism_base_change_and_projection_formula.md).

## 31.1 The constructible derived category and stratifications

**Definition 31.1.** Let $X$ be the analytification of a complex algebraic variety or a finite-dimensional complex analytic space, with a Whitney stratification by smooth complex submanifolds. Fix a finite stratification

$$
X=\bigsqcup_{\alpha\in A}S_\alpha.
$$

Fix a coefficient field $\Lambda$. Let $D^b_c(X,\Lambda)$ denote the constructible complexes $K$ in $D^b(X,\Lambda)$, meaning each cohomology sheaf $H^i(K)$ is locally constant on every $S_\alpha$ with stalks that are finite-dimensional $\Lambda$-vector spaces. For general morphisms in the algebraic setting, we allow a compatible algebraic Whitney refinement. Finite-dimensionality is used in the duality and boundedness statements. Over a general Noetherian coefficient ring, one must specify the duality, the finiteness conditions, and the t-structure separately.

**Definition 31.2.** For the inclusion $i_\alpha:S_\alpha\hookrightarrow X$ of a stratum, call

$$
i_\alpha^*K,\qquad i_\alpha^!K
$$

the restriction and corestriction of $K$ along the stratum, respectively.

**Proposition 31.3.** For a finite stratification, the stratum restrictions $\{i_\alpha^*\}_{\alpha\in A}$ are jointly conservative.

**Proof.** Each point $x\in X$ belongs to some $S_\alpha$, where $(i_\alpha^*K)_x\simeq K_x$. If all $i_\alpha^*K$ vanish, every cohomology sheaf of $K$ has zero stalks at every point, so $K\simeq0$. The restriction functors are exact. Apply this argument to the cofiber of an arbitrary map to see that they jointly reflect equivalences. $\square$

## 31.2 The standard and perverse t-structures

**Definition 31.4.** The standard t-structure on $D^b_c(X,\Lambda)$ is defined by ordinary sheaf cohomology:

$$
D^{\le0}=\{K\mid H^i(K)=0\text{ for }i>0\},
$$

$$
D^{\ge0}=\{K\mid H^i(K)=0\text{ for }i<0\}.
$$

Its heart is the abelian category of constructible sheaves.

**Definition 31.5.** In the setting of Definition 31.1, define the two halves for middle perversity by

$$
{}^pD^{\le0}(X)=
\{K\in D^b_c(X)\mid H^i(i_\alpha^*K)=0\text{ for all }i>-\dim_\mathbb C S_\alpha\},
$$

$$
{}^pD^{\ge0}(X)=
\{K\in D^b_c(X)\mid H^i(i_\alpha^!K)=0\text{ for all }i<-\dim_\mathbb C S_\alpha\}.
$$

**External Theorem 31.6.** The two classes above form a t-structure on $D^b_c(X)$ called the middle perverse t-structure. Its heart

$$
\operatorname{Perv}(X)={}^pD^{\le0}(X)\cap{}^pD^{\ge0}(X)
$$

is an abelian category. See [BBD, *Faisceaux pervers*, §§1.4 and 2.1](https://publications.ias.edu/deligne/paper/396) and [Maxim–Schürmann, *Constructible sheaf complexes in complex geometry and applications*, Theorem 2.18](https://people.math.wisc.edu/~lmaxim/handbook.pdf).

**Example 31.7.** On a pure $d$-dimensional complex manifold $X$ with one stratum, a finite-rank local system $L$ gives the perverse sheaf $L[d]$. Here $i^*=i^!=\operatorname{id}$, and together the two vanishing conditions require that cohomology be concentrated in degree $-d$.

**Proposition 31.8.** If $X$ is a point, then $\operatorname{Perv}(X)$ is the category of finite-dimensional $\Lambda$-modules.

**Proof.** The only stratum has dimension $0$, with $i^*=i^!=\operatorname{id}$. The perverse conditions become $H^i(K)=0$ for $i>0$ and for $i<0$, so the cohomology of $K$ is concentrated in degree $0$. The heart is therefore the category of ordinary finite-dimensional $\Lambda$-modules. $\square$

## 31.3 Recollement and gluing t-structures

For open–closed decompositions in bounded constructible categories, we take $Z$ to be a closed union of strata in a compatible stratification, with the induced stratification on $U$. For an analytic open embedding and a general input $K$, first verify that $j_!K$ is constructible for some compatible Whitney stratification of $X$. Then $Rj_*K\simeq Rj_*j^*j_!K$ is also constructible. More generally, for complex algebraic morphisms, $Rf_*,Rf_!$ preserve bounded algebraically constructible complexes. For analytic morphisms, a sufficient condition is that $f$ be proper on the support of the complex. See [Maxim–Schürmann, Theorems 2.5–2.6](https://people.math.wisc.edu/~lmaxim/handbook.pdf).

**Definition 31.9.** Let $j:U\hookrightarrow X$ be an open embedding and $i:Z\hookrightarrow X$ its closed complement, and suppose the relevant bounded constructible categories admit the recollement of Chapter 28. A t-structure is glued along this recollement from t-structures on $U$ and $Z$ if

$$
K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z),
$$

$$
K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z).
$$

**External Theorem 31.10 (BBD gluing).** In a recollement

$$
D(Z)\rightleftarrows D(X)\rightleftarrows D(U)
$$

any t-structures on $D(Z)$ and $D(U)$ determine a unique glued t-structure on $D(X)$ by the formulas of Definition 31.9. The perverse t-structure is obtained by successively gluing the standard t-structures on the strata, shifted by complex dimension, along decompositions into a closed stratum and its open complement. See [BBD, *Faisceaux pervers*, Theorem 1.4.10](https://publications.ias.edu/sites/default/files/Faisceaux%20pervers.pdf#page=49).

**Proposition 31.11.** If the perverse t-structure on $X=U\sqcup Z$ is glued from those on $U,Z$, then $K\in\operatorname{Perv}(X)$ if and only if

$$
j^*K\in\operatorname{Perv}(U),\qquad i^*K\in{}^pD^{\le0}(Z),\qquad i^!K\in{}^pD^{\ge0}(Z).
$$

**Proof.** The complex $K$ is perverse if and only if $K\in{}^pD^{\le0}(X)$ and $K\in{}^pD^{\ge0}(X)$. By the definition of gluing, the first condition is equivalent to

$$
j^*K\in{}^pD^{\le0}(U),\quad i^*K\in{}^pD^{\le0}(Z),
$$

and the second to

$$
j^*K\in{}^pD^{\ge0}(U),\quad i^!K\in{}^pD^{\ge0}(Z).
$$

Combining both conditions on $j^*$ gives $j^*K\in\operatorname{Perv}(U)$. $\square$

## 31.4 Intermediate extension

**Definition 31.12.** For a perverse t-structure glued from $U$ and its closed complement, define intermediate extension on the heart by

$$
j_{!*}P=\operatorname{im}\bigl({}^pj_!P\to{}^pj_*P\bigr),
$$

where ${}^pj_!P={}^{p}H^0(j_!P)$ and ${}^pj_*P={}^{p}H^0(Rj_*P)$. The arrow is induced by $j_!P\to Rj_*P$, and the image is taken in the perverse heart. On the heart, $j^*$ is exact, and these two functors are its left and right adjoints, which are right and left exact, respectively.

**External Theorem 31.13.** If $P\in\operatorname{Perv}(U)$, its intermediate extension $j_{!*}P$ together with the identification on the open part is characterized by the following conditions. It is unique up to a unique isomorphism preserving the identification.

1. It comes with $j^*j_{!*}P\simeq P$.
2. It has no nonzero subobject or quotient supported on $Z=X\setminus U$.

The support condition here is equivalent to vanishing after applying $j^*$. See [BBD, *Faisceaux pervers*, §1.4](https://publications.ias.edu/deligne/paper/396) and [Maxim–Schürmann, Proposition 2.44](https://people.math.wisc.edu/~lmaxim/handbook.pdf).

**Proof.** Write $L={}^pj_!P$ and $R={}^pj_*P$. For any object $Q$ supported on the closed complement, adjunction gives $\operatorname{Hom}(L,Q)=0=\operatorname{Hom}(Q,R)$. Hence $L\to\operatorname{im}(L\to R)$ rules out nonzero quotients supported there, while $\operatorname{im}(L\to R)\hookrightarrow R$ rules out nonzero subobjects supported there. On the open part, $L\to R$ becomes the identity, so its image restricts to $P$. Conversely, if $K$ satisfies the two conditions, adjunction gives $L\to K\to R$, with both maps restricting to the identity. By exactness of $j^*$, the cokernel of the first map and the kernel of the second are supported on the closed complement, so both vanish. This identifies $K$ with the image. The difference of two compatible identifications is zero on the open part, so its image would be a subobject supported on the closed complement. Thus the identification is unique. $\square$

**Proposition 31.14.** If $P$ is a simple perverse sheaf, then $j_{!*}P$ is simple.

**Proof.** Let $0\ne Q\subseteq j_{!*}P$ be a perverse subobject. Restriction to $U$ gives $j^*Q\subseteq P$. Since $P$ is simple, $j^*Q$ is either $0$ or $P$. If $j^*Q=0$, then $Q$ is supported on $Z$, contrary to the absence of nonzero subobjects of the intermediate extension with that support. Hence $j^*Q=P$. The quotient $j_{!*}P/Q$ restricts to zero on $U$, so it is supported on $Z$. Since the intermediate extension has no nonzero quotient supported there, the quotient vanishes and $Q=j_{!*}P$. $\square$

**Calculation on a punctured ball.** Let $X$ be the open ball in $\mathbb C^d$ centered at $0$, with $d\ge 1$. Set $U=X\setminus\{0\}$ and $i:\{0\}\hookrightarrow X$. Take $P=\Lambda_U[d]$. A small punctured ball deformation retracts onto $S^{2d-1}$, so the nonzero cohomology of $i^*Rj_*P$ is in degrees $-d$ and $d-1$, with a copy of $\Lambda$ in each. For $d\ge 2$, degree $d-1$ violates the support condition on the closed stratum. Thus the ordinary derived direct image already lies outside the perverse heart.

The constant complex $\Lambda_X[d]$ has stalk $\Lambda[d]$ and costalk $\Lambda[-d]$, the latter computed by the relative cohomology of a small ball and its punctured complement. On the open part it restricts to $P$, and at the origin it satisfies both inequalities of Definition 31.5. For any finite-dimensional $\Lambda$-vector space $V$, both $\operatorname{Hom}(V,i^!\Lambda_X[d])$ and $\operatorname{Hom}(i^*\Lambda_X[d],V)$ vanish. By adjunction and Proposition 31.17 this rules out nonzero subobjects and quotients supported on the closed complement. Theorem 31.13 therefore gives $j_{!*}P\simeq\Lambda_X[d]$.

## 31.5 Verdier duality and the perverse heart

**External Theorem 31.15.** For constructible complexes with finite-dimensional stalks over a field as in Definition 31.1, Verdier duality $\mathbb D_X$ is a contravariant equivalence and exchanges the two halves of the perverse t-structure:

$$
\mathbb D_X({}^pD^{\le0})={}^pD^{\ge0},\qquad
\mathbb D_X({}^pD^{\ge0})={}^pD^{\le0}.
$$

Thus $\mathbb D_X$ restricts to a contravariant equivalence

$$
\operatorname{Perv}(X)^{op}\simeq\operatorname{Perv}(X).
$$

**How the degrees are exchanged.** Verdier duality is a contravariant equivalence and satisfies $i_\alpha^!\mathbb D_X K\simeq\mathbb D_{S_\alpha}(i_\alpha^*K)$ and $i_\alpha^*\mathbb D_X K\simeq\mathbb D_{S_\alpha}(i_\alpha^!K)$. On a stratum of complex dimension $d$ the dualizing complex is $\Lambda[2d]$. Taking finite-dimensional stalk duals changes degree $r$ to $-r-2d$. Thus $r\le-d$ corresponds precisely to $-r-2d\ge-d$, and conversely. This exchanges the two halves. See [Maxim–Schürmann, Corollary 2.11](https://people.math.wisc.edu/~lmaxim/handbook.pdf).

**Proposition 31.16.** If $P\in\operatorname{Perv}(U)$, then

$$
\mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_U P).
$$

**Proof.** Verdier duality exchanges $j_!$ and $j_*$ and takes the perverse heart to its opposite. It therefore takes ${}^pj_!P\to{}^pj_*P$ to the dual map

$$
{}^pj_!(\mathbb D_U P)\to{}^pj_*(\mathbb D_U P)
$$

in the opposite direction. A contravariant equivalence sends images to images, since in abelian categories it exchanges kernels and cokernels and respects the isomorphism between the image and coimage. This gives the desired equivalence. $\square$

**Proposition 31.17 (The heart with closed support).** Under the t-structure glued by recollement, $i_*:\operatorname{Perv}(Z)\to\operatorname{Perv}(X)$ is fully faithful, with essential image the perverse sheaves satisfying $j^*K\simeq0$.

**Proof.** Recollement gives $j^*i_*\simeq0$, $i^*i_*\simeq\operatorname{id}$, and $i^!i_*\simeq\operatorname{id}$. If $H\in\operatorname{Perv}(Z)$, the gluing criterion applies:

$$
j^*i_*H\simeq0,\qquad i^*i_*H\simeq H\in{}^pD^{\le0}(Z),\qquad i^!i_*H\simeq H\in{}^pD^{\ge0}(Z),
$$

Thus $i_*H\in\operatorname{Perv}(X)$. Full faithfulness is part of the recollement axioms.

Conversely, if $K\in\operatorname{Perv}(X)$ and $j^*K\simeq0$, then the recollement triangle

$$
j_!j^*K\to K\to i_*i^*K
$$

gives $K\simeq i_*i^*K$. Applying $i^!$ yields $i^!K\simeq i^*K$. Since $K$ is perverse, the gluing criterion gives $i^*K\in{}^pD^{\le0}(Z)$ and $i^!K\in{}^pD^{\ge0}(Z)$, so $i^*K\in\operatorname{Perv}(Z)$. Thus $K$ belongs to the essential image of $i_*$. $\square$

## 31.6 Nearby and vanishing cycles

**Definition 31.18.** Let $f:X\to\mathbb C$ be a complex algebraic or analytic map, with $i:X_0=f^{-1}(0)\hookrightarrow X$ and $j:X_\eta=X\setminus X_0\hookrightarrow X$. Pull back the universal cover of $\mathbb C^\times$ along $f|_{X_\eta}$ and write the resulting cover as $p:\widetilde X_\eta\to X_\eta$. Define the nearby cycles by $R\psi_f(K)=i^*R(j\circ p)_*p^*K$ and the vanishing cycles by the cofiber of the specialization map $i^*K\to R\psi_f(j^*K)$. The variance of the two functors is as follows.

$$
R\psi_f:D^b_c(X_\eta,\Lambda)\to D^b_c(X_0,\Lambda),
\qquad
R\phi_f:D^b_c(X,\Lambda)\to D^b_c(X_0,\Lambda).
$$

The algebraic case uses algebraically constructible complexes. In the analytic case, the inputs in $D^b_c(X_\eta,\Lambda)$ are restricted to those that extend to bounded constructible complexes on $X$.

**External Theorem 31.19.** In the complex algebraic or analytic constructible setting above, there is a standard distinguished triangle

$$
i^*K\longrightarrow R\psi_f(j^*K)\longrightarrow R\phi_f(K)\longrightarrow i^*K[1].
$$

These functors give bounded constructible complexes, after refining the target stratification for $f$ if needed. For middle perversity, $R\psi_f[-1]$ and $R\phi_f[-1]$ are t-exact for the corresponding perverse t-structures. Deck transformations of the universal cover induce monodromy. See [Maxim–Schürmann, §4.1 and Theorem 4.22](https://people.math.wisc.edu/~lmaxim/handbook.pdf).

**Remark 31.20.** If $f$ is the coordinate of a complex disk and $K=\Lambda_X[1]$, the inverse image of a small punctured disk in the exponential universal cover is a left half-plane. It is contractible, so $R\psi_f(j^*K)\simeq\Lambda[1]$, and the specialization map restricts constant sections and is an equivalence. Thus $R\phi_f(K)\simeq0$ and $R\psi_f(j^*K)[-1]\simeq\Lambda$, which lies in the perverse heart on a point.

## 31.7 The heart in stratified geometry

The punctured ball calculation distinguishes two questions. Stratification and finiteness ensure constructibility of the derived extension. The degrees at the origin determine whether it lies in the perverse heart. The intermediate extension lies in that heart and has no nonzero subobject or quotient supported on the closed complement.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-31)

<div data-mb-exercise="ct-31-1">

**Exercise 31.1.** Define the constructible derived category $D^b_c(X,\Lambda)$.

</div>

<div data-mb-exercise="ct-31-2">

**Exercise 31.2.** Prove that the stratum restrictions for a finite stratification are jointly conservative.

</div>

<div data-mb-exercise="ct-31-3">

**Exercise 31.3.** Write down the standard t-structure.

</div>

<div data-mb-exercise="ct-31-4">

**Exercise 31.4.** State the support and cosupport conditions of the middle perverse t-structure.

</div>

<div data-mb-exercise="ct-31-5">

**Exercise 31.5.** Prove that perverse sheaves on a one-point space are finite-dimensional modules.

</div>

<div data-mb-exercise="ct-31-6">

**Exercise 31.6.** Define gluing of t-structures by a recollement.

</div>

<div data-mb-exercise="ct-31-7">

**Exercise 31.7.** Characterize $K\in\operatorname{Perv}(X)$ using the gluing conditions.

</div>

<div data-mb-exercise="ct-31-8">

**Exercise 31.8.** Define the intermediate extension $j_{!*}$. In the punctured ball of this chapter, take $d\ge 2$, compute the cohomology of $i^*Rj_*\Lambda_U[d]$, and decide whether $Rj_*\Lambda_U[d]$ lies in the perverse heart.

</div>

<div data-mb-exercise="ct-31-9">

**Exercise 31.9.** Use the characterization of intermediate extension by the absence of nonzero subobjects and quotients supported on the closed complement to show that it preserves simple objects.

</div>

<div data-mb-exercise="ct-31-10">

**Exercise 31.10.** State how Verdier duality acts on the perverse t-structure.

</div>

<div data-mb-exercise="ct-31-11">

**Exercise 31.11.** Prove $\mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_UP)$.

</div>

<div data-mb-exercise="ct-31-12">

**Exercise 31.12.** Explain the role of nearby and vanishing cycles in the theory of perverse sheaves.

</div>

<div data-mb-exercise="ct-31-13">

**Exercise 31.13.** For a t-structure glued by recollement, show that perverse sheaves supported on the closed complement $Z$ form a category equivalent to $\operatorname{Perv}(Z)$.

</div>
