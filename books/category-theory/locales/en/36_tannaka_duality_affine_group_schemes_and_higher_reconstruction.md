# Chapter 36 — Tannaka Duality, Affine Group Schemes, and Higher Reconstruction

Representations of the multiplicative group decompose by integer weights. Compatibility of tensor automorphisms with addition of weights lets the weight-one summand determine the whole group functor. Classical reconstruction writes this computation as a coend from [Chapter 11](11_ends_and_coends.md). Higher reconstruction starts with $\operatorname{QCoh}(X)$ from [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) and determines which tensor functors arise by geometric pullback.

## 36.1 Classical Tannakian categories

**Definition 36.1.** Let $k$ be a field. A neutral Tannakian category is an essentially small rigid $k$-linear abelian symmetric monoidal category $\mathcal C$ satisfying $\operatorname{End}_{\mathcal C}(\mathbb 1)=k$, together with a faithful exact $k$-linear symmetric monoidal functor

$$
\omega:\mathcal C\to\operatorname{Vect}_k^{fd}.
$$

called the fiber functor $\omega$.

**Definition 36.2.** The tensor automorphism group functor of the fiber functor is

$$
\operatorname{Aut}^{\otimes}(\omega)(R)=
\operatorname{Aut}^{\otimes}(\omega_R)
$$

where $R$ ranges over commutative $k$-algebras and $\omega_R(X)=R\otimes_k\omega(X)$. The category $\operatorname{Proj}_R$ consists of finitely generated projective $R$-modules.

**External Theorem 36.3 (Classical Tannaka duality).** For a neutral Tannakian category $(\mathcal C,\omega)$, the functor $G=\operatorname{Aut}^{\otimes}(\omega)$ is an affine group scheme, and there is a symmetric monoidal equivalence

$$
\mathcal C\simeq\operatorname{Rep}_k^{fd}(G),
$$

under which $\omega$ corresponds to the forgetful functor. See [Deligne–Milne, *Tannakian Categories*, Theorem 2.11](https://jmilne.org/math/articles/1982b.pdf).

**Example 36.4.** If $G$ is an affine group scheme, then $\operatorname{Rep}_k^{fd}(G)$ with its forgetful functor to $\operatorname{Vect}_k^{fd}$ is a neutral Tannakian category. Kernels and cokernels inherit the $k[G]$-coaction. The multiplication of $k[G]$ gives the tensor product, and inversion in the group gives the coaction on the linear dual. The unit is the trivial one-dimensional representation. These constructions verify Definition 36.1, and Proposition 36.6 recovers the group.

## 36.2 Reconstruction by a coend

**Definition 36.5.** Using a small skeleton of the source of the fiber functor of Definition 36.1, define the matrix coefficient coalgebra in $\operatorname{Vect}_k$ by

$$
H_\omega=\int^{X\in\mathcal C}\omega(X)^\vee\otimes\omega(X).
$$

Write $[\lambda,x]_X$ for the class of a matrix coefficient. For a basis $(x_i)$ of $\omega(X)$ and its dual basis $(x_i^\vee)$, the comultiplication takes the class to $\sum_i[\lambda,x_i]_X\otimes[x_i^\vee,x]_X$ and the counit takes it to $\lambda(x)$. This formula inserts the basis-independent coevaluation, so it respects the naturality relations of the coend. The tensor product induces multiplication $[\lambda,x]_X[\mu,y]_Y=[\lambda\otimes\mu,x\otimes y]_{X\otimes Y}$, the tensor unit $\mathbb 1$ gives the algebra unit, and duals give the antipode.

**Proposition 36.6.** If $\mathcal C=\operatorname{Rep}_k^{fd}(G)$, the coend formula for $\mathcal O(G)$ recovers the coordinate Hopf algebra of $G$.

**Proof.** Write $H=k[G]$ and regard a representation $V$ as a right $H$-comodule with coaction $\rho_V$. Define $c_V(\lambda,v)=(\lambda\otimes\operatorname{id})\rho_V(v)$. For a morphism $f:V\to W$ of representations, $c_W(\mu,f(v))=c_V(\mu\circ f,v)$, giving a map $H_\omega\to H$.

For $h\in H$, write $\Delta h=\sum_i h_i\otimes k_i$ with the $k_i$ linearly independent. Comparing the coefficients of $k_i$ in the third factor of coassociativity shows that $V=\operatorname{span}(h_i)$ is a right subcomodule. Applying the counit in the second factor gives $h\in V$. Set $d(h)=[\epsilon|_V,h]_V$. If a different finite-dimensional right subcomodule $V'$ is chosen, the coend relations from the inclusions in $V+V'$ identify the two formulas. Thus $d$ is well defined and linear. The counit law gives $c_V(\epsilon|_V,h)=h$. Conversely, $v\mapsto c_V(\lambda,v)$ is a right comodule map with finite-dimensional image, and composing with $\epsilon$ yields $\lambda$. The coend relation for this map gives $d(c_V(\lambda,v))=[\lambda,v]_V$, proving that the two maps are inverse. Matrix coefficients multiply under tensor product. The unit, dual, and comultiplication correspond to the trivial representation, inversion, and composition of actions, respectively. Hence the isomorphism preserves the Hopf structure. $\square$

**Proposition 36.7.** Rigidity allows tensor automorphisms to be recovered from their matrix coefficients on objects.

**Proof.** Rigidity gives evaluation and coevaluation

$$
X^\vee\otimes X\to\mathbb 1,\qquad \mathbb 1\to X\otimes X^\vee.
$$

For a commutative $k$-algebra $R$, an $R$-linear natural transformation $u$ gives a map $H_\omega\to R$ sending $[\lambda,x]_X$ to $\lambda_R(u_X(x))$. Conversely, finite-dimensionality makes the coefficients uniquely determine each $u_X$, and the coend relations give naturality. Requiring $u$ to preserve the unit and tensor product is exactly the condition that the map preserve unit and multiplication. Compatibility with evaluation and coevaluation makes the transpose of $u_{X^\vee}$ an inverse to $u_X$, so these tensor transformations are automatically invertible. $\square$

**Computing the multiplicative group.** For $\mathbb G_m$, the Laurent monomials in its coaction give the weight decomposition $V=\bigoplus_n V_n$. Write $\rho(v)$ as $\sum_n v_n\otimes t^n$. Comparing coefficients of $t^n$ in coassociativity gives $\rho(v_n)=v_n\otimes t^n$, and the counit gives $v=\sum_n v_n$. A tensor natural automorphism acts on the one-dimensional representation of weight $n$ by a scalar $r_n\in R^\times$. Naturality for the maps defined by all weight-$n$ vectors makes it act on the whole block $R\otimes_k V_n$ by $r_n$. The tensor law gives $r_{m+n}=r_mr_n$ and $r_0=1$, so $r_n=r_1^n$. Conversely, every $r_1\in R^\times$ gives such a transformation, recovering $\mathbb G_m(R)=R^\times$.

## 36.3 Higher Tannaka reconstruction of stacks from $\operatorname{QCoh}$

**Definition 36.8.** Let $X$ be a spectral stack. The category of quasi-coherent complexes

$$
\operatorname{QCoh}(X)
$$

uses the affine limit model of Definition 34.9 and carries a tensor product and stable structure. In the geometric setting of Theorem 36.10, we use its presentable symmetric monoidal structure. Write $\operatorname{Fun}^{L,\otimes}$ for the category of symmetric monoidal functors preserving small colimits. The superscript $\simeq$ means taking the maximal subgroupoid, with tensor natural equivalences and higher homotopies between these functors.

**Definition 36.9.** For a derived stack $X$ and a connective $E_\infty$-ring $A$, there is a pullback functor

$$
x^*:\operatorname{QCoh}(X)\to\operatorname{Mod}_A
$$

corresponding to the point $x:\operatorname{Spec}A\to X$. This gives a natural map

$$
X(A)\to
\operatorname{Fun}^{L,\otimes}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$

**External Theorem 36.10 (A higher Tannaka theorem).** Let $X$ be a Noetherian spectral algebraic stack with quasi-affine diagonal, and let $A$ be a connective $E_\infty$-ring. Pullback gives an equivalence

$$
X(A)\simeq
\operatorname{Fun}^{L,\otimes}_{cn,pc}
(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq,
$$

where the right-hand side uses functors preserving connective and pseudocoherent objects. We use the geometric notion of pseudocoherence in the cited paper. In the ordinary algebraic case, one can represent these objects locally by bounded-above complexes of vector bundles. Below, “good” refers to these two conditions. See [Bhatt–Halpern-Leistner, *Tannaka duality revisited*, Theorem 1.4 and §3.2](https://arxiv.org/abs/1507.01925).

**Proposition 36.11.** If $X=\operatorname{Spec}R$, the higher Tannaka map becomes

$$
\operatorname{Map}_{\operatorname{CAlg}}(R,A)
\simeq
\operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq.
$$

**Proof.** The left-hand side is the affine point space. A strong symmetric monoidal functor preserving small colimits sends the unit $R$ to the unit $A$, inducing an $E_\infty$-ring map $R\to A$ on the endomorphism spectra of the units. The symmetric monoidal universal property of spectral module categories gives the inverse construction by extension of scalars along that ring map

$$
-\otimes_R A:\operatorname{Mod}_R\to\operatorname{Mod}_A.
$$

The two constructions are inverse on mapping spaces. The universal property of module categories records the $R$-action on the unit. See [Lurie, *Higher Algebra*, Theorem 4.8.5.16 and Corollary 4.8.5.21](https://www.math.ias.edu/~lurie/papers/HA.pdf). $\square$

## 36.4 Descent and Tannaka reconstruction

**Proposition 36.12.** Suppose $X$ has an affine cover $U\to X$ and $\operatorname{QCoh}$ satisfies Čech descent. Then $\operatorname{QCoh}(X)$ can be recovered from the cosimplicial diagram $\operatorname{QCoh}(U_\bullet)$.

**Proof.** By faithfully flat descent, or descent for the topology in use,

$$
\operatorname{QCoh}(X)\simeq\operatorname{Tot}\operatorname{QCoh}(U_\bullet).
$$

where $U_\bullet$ is the Čech nerve. The totalization glues the quasi-coherent categories over the cover with their higher coherent identifications. $\square$

**Corollary 36.13 (Tannaka reconstruction and geometric descent).** Suppose $X$ satisfies the hypotheses of Theorem 36.10 and fpqc descent. For a faithfully flat map $A\to B$ of connective $E_\infty$-rings,

$$
X(A)\simeq\lim_{[n]\in\Delta} X\bigl(B^{\otimes_A(n+1)}\bigr).
$$

**Proof.** This is descent for $X$ along an fpqc cover of the test affine $\operatorname{Spec}A$. Apply Theorem 36.10 at each level to identify the right-hand side with $cn,pc$ tensor functors from $\operatorname{QCoh}(X)$ to the various $\operatorname{Mod}_{B^{\otimes_A(n+1)}}$, with their compatibility data. Ring maps in the Amitsur diagram act by extension of scalars on tensor functors, compatibly with pullback of points of $X$. $\square$


## 36.5 Group objects, classifying stacks, and representation categories

**Definition 36.14.** Let $G$ be an affine flat group scheme over a field $k$. Its classifying stack $BG$ sends a $k$-algebra $A$ to the groupoid of fpqc-locally trivial right $G$-torsors on $\operatorname{Spec}A$. The spectral version uses spaces in place of groupoids. The trivial torsor gives the base point $\operatorname{Spec}k\to BG$. See [Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) for gluing torsors.

**External Theorem 36.15.** An affine flat group scheme $G$ over a field $k$ satisfies

$$
\operatorname{QCoh}(BG)\simeq\operatorname{Rep}(G)
$$

as symmetric monoidal stable $\infty$-categories. Here $\operatorname{Rep}(G)$ consists of complexes of $k$-modules with a coherent $k[G]$-coaction. The point determined by the trivial torsor is an fpqc cover, and its Čech nerve in degree $n$ is $G^n$. The module descent of Theorem 35.15 gives $\operatorname{QCoh}(BG)$ by totalizing these module categories. The first level gives the coaction, the composition at the second level gives coassociativity, and totalization records the higher compatibilities. For classical group schemes, the dualizable objects in the standard heart are exactly the finite-dimensional representations. These admit the usual dual representations. Conversely, the fiber functor preserves dualizability, and a degree-zero dualizable complex over $k$ is finite-dimensional.

**Computing dualizability and compactness.** Take $k=\mathbb F_2$ and let $G$ be the constant group $C_2$. Descent from the base point amounts to giving a coherent $C_2$ action on a complex over $k$. The forgetful functor to $D(k)$ is conservative and preserves geometric realizations, which are computed pointwise. Its left adjoint equips an object with the free $C_2$ action. By Theorem 35.8, the resulting category is the module category $D(k[C_2])$ of the free action monad $k[C_2]\otimes_k-$, with diagonal tensor product action.

Let $g$ generate $C_2$, so $k[C_2]=k[\epsilon]/(\epsilon^2)$ with $\epsilon=g-1$. The trivial representation $k$ is the unit and hence dualizable. The infinite free resolution with differentials given by multiplication by $\epsilon$ has kernel and image $(\epsilon)$ in each positive degree and final quotient $k$. On applying $\operatorname{Hom}_{k[C_2]}(-,k)$, all differentials are zero, giving $\operatorname{Ext}^n(k,k)\cong k$ for all $n\ge0$. If $k$ were compact, it would be a retract of a bounded complex of finite projective modules, and these Ext groups would vanish in sufficiently high degrees. Thus this dualizable object is not compact in $\operatorname{QCoh}(BC_2)$.

**Proposition 36.16.** Let $G,H$ be classical affine group schemes. If $\operatorname{QCoh}(BG)\simeq\operatorname{QCoh}(BH)$ is a symmetric monoidal equivalence compatible with base point pullback, then $G\simeq H$.

**Proof.** Forgetting the coaction along the base point detects whether cohomology is concentrated in degree zero. Thus an equivalence compatible with the fiber functor identifies the standard hearts. Restrict to their dualizable objects. By Theorem 36.15 this identifies the finite-dimensional representation categories with their fiber functors. The classical reconstruction in 36.3 and 36.6 identifies $G$ and $H$. $\square$

## 36.6 Formal consequences of the Tannaka map

**Proposition 36.17 (Detecting equivalence of stacks by $\operatorname{QCoh}$).** Let $X,Y$ be derived stacks in the setting of Theorem 36.10. Suppose

$$
\Phi:\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)
$$

is a symmetric monoidal equivalence preserving small colimits, and it and its inverse both preserve connective and pseudocoherent objects. Then $\Phi$ induces an equivalence of point functors

$$
X(A)\simeq Y(A)
$$

for all connective $E_\infty$-rings $A$, and hence $X\simeq Y$.

**Proof.** For each $A$, precomposition with $\Phi$ gives an equivalence

$$
\operatorname{Fun}^{L,\otimes}_{\operatorname{good}}(\operatorname{QCoh}(Y),\operatorname{Mod}_A)^\simeq
\simeq
\operatorname{Fun}^{L,\otimes}_{\operatorname{good}}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$

By Theorem 36.10, the sides are equivalent to $Y(A)$ and $X(A)$, respectively. Thus the functors of points of $X$ and $Y$ are equivalent. Yoneda gives $X\simeq Y$. $\square$

**Proposition 36.18 (Reconstruction of morphisms).** Under the assumptions of Theorem 36.10, a morphism $f:X\to Y$ is determined by the symmetric monoidal functor

$$
f^*:\operatorname{QCoh}(Y)\to\operatorname{QCoh}(X)
$$

of pullback.

**Proof.** For each $A$ and point $x:\operatorname{Spec}A\to X$, the composite

$$
\operatorname{QCoh}(Y)\xrightarrow{f^*}\operatorname{QCoh}(X)\xrightarrow{x^*}\operatorname{Mod}_A
$$

is the tensor pullback for the point $f\circ x:\operatorname{Spec}A\to Y$. Higher Tannaka duality identifies these tensor functors with their points in $Y(A)$. Naturality in $A$ makes $f^*$ determine $f$ as a natural transformation of functors of points. $\square$

**Proposition 36.19.** Suppose the spectral classifying stack $BG$ satisfies Theorem 36.10. The loop group stack at $\operatorname{Spec}k\to BG$ is represented by the tensor automorphisms of its fiber functor.

**Proof.** For each test ring $A$, pullback at the trivial torsor $x_A$ is the fiber functor followed by extension of scalars to $\operatorname{Mod}_A$. Theorem 36.10 gives an equivalence on loop spaces at $x_A$, taking automorphisms of $x_A$ in $BG(A)$ to tensor automorphisms of $x_A^*$. Left multiplication determines an automorphism of a trivial right torsor, so the first loop space is $G(A)$. These equivalences are natural in $A$ and give the asserted identification of group stacks. $\square$

## 36.7 Recovering geometry from a tensor category

For the multiplicative group, the one-dimensional weight representations determine every tensor automorphism. For a general group, the matrix coefficient coend assembles the same kind of information. For the higher point functor, the essential image criterion in Theorem 36.10 identifies the tensor functors that meet the geometric conditions.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-36)

<div data-mb-exercise="ct-36-1">

**Exercise 36.1.** Define a neutral Tannakian category.

</div>

<div data-mb-exercise="ct-36-2">

**Exercise 36.2.** Define the tensor automorphism group functor of a fiber functor.

</div>

<div data-mb-exercise="ct-36-3">

**Exercise 36.3.** State classical Tannaka duality.

</div>

<div data-mb-exercise="ct-36-4">

**Exercise 36.4.** Write the coend formula for the matrix coefficient coalgebra.

</div>

<div data-mb-exercise="ct-36-5">

**Exercise 36.5.** Use evaluation and coevaluation to explain why tensor natural transformations are invertible. Then use the integer weight decomposition to compute the tensor automorphism group of the fiber functor of $\mathbb G_m$ over a commutative $k$-algebra $R$.

</div>

<div data-mb-exercise="ct-36-6">

**Exercise 36.6.** Write the natural map from $X(A)$ to the space of tensor functors in higher Tannaka duality, specifying which morphisms the right-hand side retains.

</div>

<div data-mb-exercise="ct-36-7">

**Exercise 36.7.** Prove the Tannaka formula for the affine case $\operatorname{Spec}R$.

</div>

<div data-mb-exercise="ct-36-8">

**Exercise 36.8.** Explain the role of $\operatorname{QCoh}$ descent in Tannaka reconstruction.

</div>

<div data-mb-exercise="ct-36-9">

**Exercise 36.9.** Define the classifying stack $BG$.

</div>

<div data-mb-exercise="ct-36-10">

**Exercise 36.10.** Explain how $\operatorname{QCoh}(BG)$ and $\operatorname{Rep}(G)$ are related. For $k=\mathbb F_2$ and $G=C_2$, compute $\operatorname{Ext}^n(k,k)$ for the trivial representation and decide whether it is compact in $\operatorname{QCoh}(BG)$.

</div>

<div data-mb-exercise="ct-36-11">

**Exercise 36.11.** Prove that $\operatorname{QCoh}(BG)$ with its fiber functor recovers $G$.

</div>

<div data-mb-exercise="ct-36-12">

**Exercise 36.12.** Under the higher Tannaka hypotheses, prove that a suitable tensor equivalence $\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)$ gives $X\simeq Y$.

</div>

<div data-mb-exercise="ct-36-13">

**Exercise 36.13.** Explain how $f^*:\operatorname{QCoh}(Y)\to\operatorname{QCoh}(X)$ reconstructs a morphism $f:X\to Y$.

</div>
