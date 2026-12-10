# Chapter 46 — Cohesive Toposes, Modalities, and de Rham Reflection

A simplicial space has points in degree zero and a homotopy type obtained by gluing all levels. The first gives global sections and the second gives shape. Adjunctions link these operations to discrete and codiscrete objects. The space-valued presheaves of [Chapter 21](21_higher_topos_theory.md) give an example that can be computed levelwise. At the end we return to the derived prestacks of [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) for a different reflection, which discards higher degrees and nilpotents of the test rings.

## 46.1 The string of cohesive adjunctions

**Definition 46.1.** A cohesive $\infty$-topos here is an essential geometric morphism

$$
p:\mathcal H\to\mathcal S
$$

whose inverse image $p^*:\mathcal S\to\mathcal H$ and global sections $p_*:\mathcal H\to\mathcal S$ have further adjoints forming

$$
p_!=\Pi\dashv p^*=\operatorname{Disc}
\dashv p_*=\Gamma\dashv p^!=\operatorname{Codisc}.
$$

Require $\operatorname{Disc}$ and $\operatorname{Codisc}$ to be fully faithful and $\Pi$ to preserve finite products. Here $\Gamma$ is global sections, $\operatorname{Disc}$ and $\operatorname{Codisc}$ give discrete and codiscrete objects, respectively, and $\Pi$ is shape. These are the cohesion axioms we use below.

**External Theorem 46.2.** The opposite $N(\Delta)^{op}$ of the nerve of the simplex category is nonempty, and its diagonal functor into $N(\Delta)^{op}\times N(\Delta)^{op}$ is cofinal. Hence geometric realization of simplicial spaces commutes with finite products. The binary product comparison uses diagonal cofinality and the fact that products preserve colimits separately. The comparison for the terminal object uses the initial object $[0]$ of $N(\Delta)^{op}$, which makes its nerve contractible. See [Lurie, *Higher Topos Theory*, Lemma 5.5.8.4](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=524).

**Example 46.A (Four functors on simplicial spaces).** Take $\mathcal H=\operatorname{Fun}(N(\Delta)^{op},\mathcal S)$. The constant diagram functor $\operatorname{Disc}$ has left adjoint realization $\Pi X=|X|$ and right adjoint the diagram limit. The index category has initial object $[0]$, so $\Gamma X\simeq X_0$. Pointwise right Kan extension along the inclusion of $[0]$ gives the right adjoint to $\Gamma$. In degree $n$ the comma category is the discrete set of maps from $[n]$ to $[0]$, corresponding in $\Delta$ to the choice of a vertex of $[n]$. Thus

$$
(\operatorname{Codisc}S)_n\simeq S^{n+1}.
$$

The constant diagram functor preserves finite limits. Both $\Gamma\operatorname{Disc}$ and $\Gamma\operatorname{Codisc}$ are equivalent to the identity, so both embeddings are fully faithful. Theorem 46.2 gives the remaining finite product condition, so the four functors give a model of Definition 46.1.

**Proposition 46.3.** Suppose $\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}$. Then $\operatorname{Disc}$ is fully faithful if and only if the adjunction unit $\operatorname{id}\to\Gamma\operatorname{Disc}$ is an equivalence.

**Proof.** For $S,T\in\mathcal S$, the adjunction identifies the action of $\operatorname{Disc}$ on mapping spaces with

$$
\operatorname{Map}_{\mathcal S}(S,T)\longrightarrow
\operatorname{Map}_{\mathcal S}(S,\Gamma\operatorname{Disc}T),
$$

This map is postcomposition by the unit $\eta_T$. If each $\eta_T$ is an equivalence, it induces equivalences for all $S,T$. If $\operatorname{Disc}$ is fully faithful, the maps are equivalences for all $S$, and Yoneda makes each $\eta_T$ an equivalence. $\square$

## 46.2 Shape, flat, and sharp modalities

**Definition 46.4.** Cohesion gives three modalities

$$
\int=\operatorname{Disc}\Pi,\qquad
\flat=\operatorname{Disc}\Gamma,\qquad
\sharp=\operatorname{Codisc}\Gamma.
$$

Here $\int$ is the shape reflection, $\flat$ is the coreflection to discrete objects, and $\sharp$ is the reflection to codiscrete objects. The adjunctions give $\int\dashv\flat\dashv\sharp$. The functor $\flat$ carries a comonad structure, while $\int$ and $\sharp$ carry monad structures. Definition 46.1 requires $\Pi$ to preserve finite products. When applying the results about finite limits below, one must separately check the chosen reflector.

**Proposition 46.5.** If $\operatorname{Disc}$ is fully faithful, then $\flat$ is an idempotent comonad.

**Proof.** We have $\flat=\operatorname{Disc}\Gamma$. Calculate

$$
\flat\flat
=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma
\simeq \operatorname{Disc}(\Gamma\operatorname{Disc})\Gamma
\simeq \operatorname{Disc}\Gamma
=\flat,
$$

where the middle equivalence uses $\Gamma\operatorname{Disc}\simeq\operatorname{id}$ from full faithfulness of $\operatorname{Disc}$. $\square$

## 46.3 Modalities and left exact localization

**Definition 46.6.** For a reflective localization of an $\infty$-topos $\mathcal H$

$$
L:\mathcal H\to\mathcal H_L
$$

the reflective modality is left exact if $L$ preserves finite limits. The inclusion of the local objects is a right adjoint, so this is equivalent to preservation of finite limits by the associated idempotent endofunctor.

**Proposition 46.7.** A left exact localization preserves pullbacks.

**Proof.** Left exactness means preservation of finite limits. A pullback is a finite limit, so $L$ sends pullback squares to pullback squares. $\square$

**Proposition 46.8.** If $L$ is a left exact localization and the three objects of $Y\to W\leftarrow Z$ are $L$-local, their pullback $Y\times_WZ$ is $L$-local.

**Proof.** Write $Y,Z$ for the local objects and set $X=Y\times_WZ$. Applying $L$ gives

$$
LX\simeq L(Y\times_WZ)\simeq LY\times_{LW}LZ.
$$

The hypotheses identify the right-hand side with $Y\times_WZ=X$ by the components of the unit on the diagram's three objects. Hence the unit $X\to LX$ is an equivalence. $\square$

**Proposition 46.9.** For any reflective localization $L:\mathcal H\to\mathcal H_L$, the full subcategory of $L$-local objects is closed under small limits.

**Proof.** Let $D:K\to\mathcal H$ be a small diagram whose values $D(k)$ are $L$-local. Put $X=\lim_KD$. For any map $u:A\to B$ made an equivalence by $L$, locality of each $D(k)$ gives

$$
\operatorname{Map}_{\mathcal H}(B,D(k))\simeq \operatorname{Map}_{\mathcal H}(A,D(k)).
$$

Taking the limit over $K$ gives $\operatorname{Map}_{\mathcal H}(B,X)\simeq\operatorname{Map}_{\mathcal H}(A,X)$. The orthogonality characterization of local objects shows that $X$ is local. $\square$

**Counterexample 46.B.** In Example 46.A, regard each nerve level of the groupoid $BC_2$ as a discrete space, giving a simplicial space $Q$. Both maps $*\to Q$ select its unique vertex and its degeneracies. Their levelwise pullback is the constant point. Realization turns the pair into $*\to BC_2$, with homotopy pullback $\Omega BC_2\simeq C_2$. Thus the shape functor $\Pi$ preserves finite products but fails to preserve this pullback.

## 46.4 Modal type theory

**Definition 46.10.** Modal type theory studies operations on types with a unit in dependent type theory. Here we use the following semantics. Regard a left exact reflection $L$ as an idempotent endofunctor of $\mathcal H$. It takes a type $A\to\Gamma$ over context $\Gamma$ to

$$
\bigcirc_\Gamma A=\Gamma\times_{L\Gamma}LA\longrightarrow\Gamma .
$$

The unit is induced by $A\to LA$ and $A\to\Gamma$. For $f:\Delta\to\Gamma$, left exactness gives $L(\Delta\times_\Gamma A)\simeq L\Delta\times_{L\Gamma}LA$. Pulling this back along $\Delta\to L\Delta$ gives $\Delta\times_{L\Gamma}LA$ on both sides, so the modality is compatible with substitution.

Likewise, applying $L$ to $\bigcirc_\Gamma A$ yields $L\Gamma\times_{LL\Gamma}LLA\simeq LA$, so applying $\bigcirc_\Gamma$ twice agrees with applying it once. If $B\simeq\Gamma\times_{L\Gamma}LB$, the pullback property and the reflective adjunction give $\operatorname{Map}_{/\Gamma}(A,B)\simeq\operatorname{Map}_{/L\Gamma}(LA,LB)$. Replacing $A$ by $\bigcirc_\Gamma A$ gives the same space, so the unit also has the universal property of a reflection in the slice over $\Gamma$.

**Proposition 46.11.** A left exact modality preserves identity types interpreted by pullback of the diagonal.

**Proof.** Let $x,y$ be two sections of a type $A\to\Gamma$ over $\Gamma$. In the slice $\mathcal H_{/\Gamma}$, the identity type is $\Gamma\times_{A\times_\Gamma A}A$, with defining arrows $(x,y)$ and the relative diagonal. Apply $L$ to the pullbacks forming $A\times_\Gamma A$ and the identity type to get

$$
L(\Gamma\times_{A\times_\Gamma A}A)
\simeq L\Gamma\times_{LA\times_{L\Gamma}LA}LA.
$$

Pullback along $\Gamma\to L\Gamma$ gives the modal identity type over $\Gamma$. $\square$

## 46.5 The de Rham reflection for derived prestacks

**Definition 46.12.** Fix a field $k$ and let $\mathcal R$ be the $\infty$-category of connective commutative spectral $Hk$-algebras. Write $\mathcal R_{\mathrm{red}}$ for the subcategory of reduced ordinary commutative $k$-algebras, with Eilenberg–Mac Lane embedding $j:\mathcal R_{\mathrm{red}}\hookrightarrow\mathcal R$. For $R\in\mathcal R$, set

$$
R_{\mathrm{red}}=\pi_0(R)/\sqrt{0}.
$$

Thus $R_{\mathrm{red}}$ first takes the classical truncation and then quotients out its nilpotent elements. Denote this operation by $\mathrm{red}:\mathcal R\to\mathcal R_{\mathrm{red}}$.

**Proposition 46.13.** There is an adjunction $\mathrm{red}\dashv j$, and the functor $j^*$ restricting prestacks along $j$ has a fully faithful right adjoint $\mathrm{red}^*$, given by precomposition along $\mathrm{red}$.

**Proof.** Mapping spaces into discrete rings are discrete sets of ring maps on $\pi_0$. If the target is reduced, every map kills nilpotents and factors uniquely through $R_{\mathrm{red}}$, giving the first adjunction. For a space-valued functor $Y$ on $\mathcal R_{\mathrm{red}}$, pointwise right Kan extension along $j$ takes the limit over $R\downarrow j$ at $R$. The map $R\to jR_{\mathrm{red}}$ is initial in this comma category, so the limit is $Y(R_{\mathrm{red}})$. This gives the second adjunction. Because $\mathrm{red}\,j\simeq\operatorname{id}$, its counit is an equivalence, so $\mathrm{red}^*$ is fully faithful. $\square$

**Definition 46.14.** For a space-valued prestack $X$ on $\mathcal R$, its de Rham prestack is the reflection $\mathrm{red}^*j^*X$, given ringwise by

$$
X_{\mathrm{dR}}(R)=X(jR_{\mathrm{red}}).
$$

The quotient $R\to jR_{\mathrm{red}}$ induces the unit $X\to X_{\mathrm{dR}}$ of the reflection. Both functors in the composite are given by precomposition, so the idempotent reflector preserves finite limits pointwise. See [Gaitsgory–Rozenblyum, *Crystals and D-modules*, §1.1](https://arxiv.org/abs/1111.2087) for the classical source. The computation takes place in prestacks. A differential cohesion structure with infinitesimal neighborhoods and their adjoints requires a choice of geometric morphism. See [Schreiber, Definition 3.5.1 and §3.10.1](https://arxiv.org/abs/1310.7930).

**Proposition 46.15.** Suppose $X$ is invariant under reduction, meaning that for each $R\in\mathcal R$ the map $X(R)\to X(jR_{\mathrm{red}})$ is an equivalence. Then $X$ is local for the de Rham reflection.

**Proof.** By Definition 46.14, the hypothesis means that the unit is pointwise an equivalence. Equivalences of functors are tested pointwise, so $X$ is local. $\square$

**Example 46.C.** The points of the affine line $X=\mathbb A^1_k$ over the ordinary dual numbers $R=k[\epsilon]/(\epsilon^2)$ are $a+b\epsilon$. The unit $X(R)\to X_{\mathrm{dR}}(R)$ takes $a+b\epsilon$ to $a$. For fixed $a$ it identifies the lifts given by every $b$. This is the test ring used in [Chapter 34](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md) to compute tangent vectors by square-zero extension.

## 46.6 The modal interpretation of cohomology

**Definition 46.16.** For a coefficient object $A$ in $\mathcal H$ with specified $n$-fold delooping $B^nA$, set

$$
H^n(X;A)=\pi_0\operatorname{Map}_{\mathcal H}(X,B^nA)
$$

This gives a set of homotopy classes. For example, for space-valued coefficients in a discrete abelian group, take $B^nA=K(A,n)$ to get ordinary cohomology in degree $n$.

**Proposition 46.17.** Suppose the classifying object for the coefficients is $\operatorname{Disc}(B^nA)$, where $B^nA$ is an $n$-fold delooping in spaces. Then the corresponding cohesive cohomology is the cohomology of the shape space $\Pi X$ represented by $B^nA$.

**Proof.** By $\Pi\dashv\operatorname{Disc}$,

$$
\operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
\simeq
\operatorname{Map}_{\mathcal S}(\Pi X,B^nA).
$$

Taking $\pi_0$ identifies the cohesive cohomology of $X$ with ordinary homotopy cohomology of its shape $\Pi X$. $\square$

## 46.7 Shape, discretization, and modalities

In the simplicial space model, take $X=Q$ to be the simplicial $BC_2$ of Counterexample 46.B and the constant classifying object $\operatorname{Disc}K(C_2,1)$. Proposition 46.17 transfers the homotopy classes to $BC_2$. Functors between one-object groupoids are group homomorphisms, and natural isomorphisms identify conjugate homomorphisms. Since $C_2$ is abelian, the mapping space has two components, corresponding to the trivial and identity homomorphisms $C_2\to C_2$.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-46)

<div data-mb-exercise="ct-46-1">

**Exercise 46.1.** Write the standard string of adjunctions of a cohesive topos.

</div>

<div data-mb-exercise="ct-46-2">

**Exercise 46.2.** Explain the roles of $\Pi,\operatorname{Disc},\Gamma,\operatorname{Codisc}$.

</div>

<div data-mb-exercise="ct-46-3">

**Exercise 46.3.** Prove that a left adjoint is fully faithful exactly when the unit is an equivalence.

</div>

<div data-mb-exercise="ct-46-4">

**Exercise 46.4.** Define the shape, flat, and sharp modalities.

</div>

<div data-mb-exercise="ct-46-5">

**Exercise 46.5.** Prove that $\flat$ is idempotent.

</div>

<div data-mb-exercise="ct-46-6">

**Exercise 46.6.** Define a left exact modality.

</div>

<div data-mb-exercise="ct-46-7">

**Exercise 46.7.** Prove that a left exact localization preserves pullbacks.

</div>

<div data-mb-exercise="ct-46-8">

**Exercise 46.8.** Explain the relation between left exact modalities and identity types.

</div>

<div data-mb-exercise="ct-46-9">

**Exercise 46.9.** Define modal type theory.

</div>

<div data-mb-exercise="ct-46-10">

**Exercise 46.10.** In Example 46.A, write the first two levels of $\operatorname{Codisc}(S)$, describe the two faces and the degeneracy, and explain full faithfulness.

</div>

<div data-mb-exercise="ct-46-11">

**Exercise 46.11.** Define de Rham shape.

</div>

<div data-mb-exercise="ct-46-12">

**Exercise 46.12.** Explain how the local object condition gives $X\simeq X_{\mathrm{dR}}$.

</div>

<div data-mb-exercise="ct-46-13">

**Exercise 46.13.** Write the mapping-space expression for cohomology.

</div>

<div data-mb-exercise="ct-46-14">

**Exercise 46.14.** Prove that the shape modality expresses cohomology on the homotopy type.

</div>

<div data-mb-exercise="ct-46-15">

**Exercise 46.15.** Prove that the local objects of a left exact localization are closed under finite limits.

</div>
