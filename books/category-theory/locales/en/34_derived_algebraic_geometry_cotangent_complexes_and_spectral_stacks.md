# Chapter 34 — Derived Algebraic Geometry, the Cotangent Complex, and Spectral Stacks

The classical fiber product of the origin with itself inside the affine line is still a point. The derived fiber product retains a degree-one Tor term in its coordinate ring. The relative cotangent complex of the same embedding also has one copy of the base field in a shifted degree. We fix the ring models for these computations, then use mapping spaces for square-zero extensions to study first-order deformations and formal moduli problems.

We use the spectral algebra notation for rings and modules from [Chapter 22](22_higher_algebra_and_infinity_operads.md). [Chapter 21](21_higher_topos_theory.md) recalls Čech descent and hyperdescent for the definition of a derived stack. Both affine computations use only the universal property of mapping spaces and a two-term free resolution over $k[x]$.

## 34.1 Derived rings and affine objects

**Definition 34.1.** Several related models of derived commutative rings have different domains of application.

1. Simplicial commutative rings give simplicial derived algebraic geometry.
2. Over a field $k$ of characteristic zero, use commutative dg $k$-algebras concentrated in nonpositive cohomological degrees or the equivalent model of connective $E_\infty$-$Hk$-algebras.
3. Connective $E_\infty$-rings give spectral algebraic geometry.

The general spectral model has the sphere spectrum as its base. In this chapter, we take the $\infty$-category $\operatorname{CAlg}^{cn}$ of connective $E_\infty$-rings in a fixed universe and use a larger universe for presheaf categories and limits of affine diagrams. For formal moduli problems we fix a characteristic-zero field. In positive characteristic, we keep simplicial commutative rings and spectral commutative rings in their respective models.

**Definition 34.2.** A derived affine scheme is

$$
\operatorname{Spec}A
$$

where $A\in\operatorname{CAlg}^{cn}$. The $\infty$-category of affine objects is

$$
\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}.
$$

**Proposition 34.3.** An ordinary commutative ring $R$ gives a discrete $E_\infty$-ring, embedding ordinary affine schemes into derived affine schemes.

**Proof.** Regard $R$ as the Eilenberg–Mac Lane $E_\infty$-ring $HR$ with homotopy only in $\pi_0$. The mapping space between discrete rings reduces to the set of ordinary ring homomorphisms. Thus $R\mapsto HR$ embeds ordinary commutative rings fully faithfully into the discrete part of the connective $E_\infty$-rings. Taking opposites gives the embedding of ordinary into derived affine schemes. $\square$

## 34.2 Derived stacks and descent

**Definition 34.4.** A prestack is a functor

$$
F:\operatorname{dAff}^{op}\to\mathcal S.
$$

For a Grothendieck topology $\tau$, we call $F$ a derived stack if it satisfies hyperdescent as in [Definition 21.B](21_higher_topos_theory.md). Čech descent refers to the sheaf condition tested just on the Čech nerves of covers.

**Definition 34.5.** The functor of points of a derived affine $\operatorname{Spec}A$ is

$$
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,-):\operatorname{CAlg}^{cn}\to\mathcal S.
$$

**Proposition 34.6.** Derived affine objects satisfy Yoneda full faithfulness:

$$
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
$$

**Proof.** By definition of the opposite category, $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$ makes the left-hand side equal to the right-hand side. The $\infty$-Yoneda lemma then gives full faithfulness in prestacks. $\square$

**External Theorem 34.7.** A functor $F:\operatorname{CAlg}^{cn}\to\mathcal S$ is represented by a spectral scheme if and only if its restriction to discrete rings is represented by an ordinary scheme and the following three conditions hold.

1. $F$ is nilcomplete, meaning $F(A)\simeq\lim_{n\ge0}F(\tau_{\le n}A)$.
2. $F$ is infinitesimally cohesive. It takes a homotopy pullback $A\times_B A'$ to a pullback of spaces whenever $A\to B$ and $A'\to B$ are surjective on $\pi_0$ with nilpotent kernels.
3. $F$ has a cotangent complex. At each affine point, a module compatible with base change represents the space of lifts along square-zero extensions by connective modules. Each representing module vanishes in sufficiently low homotopy degrees. See 34.13–34.14 for affine examples.

The analogous criterion for spectral Deligne–Mumford stacks keeps these three conditions and requires the discrete restriction to agree with that of some spectral Deligne–Mumford stack. See [Lurie, *Spectral Algebraic Geometry*, Theorems 18.1.0.1–18.1.0.2, with §17.2.4 and §17.3 for the cotangent and completeness conditions](https://people.math.harvard.edu/~lurie/papers/SAG-rootfile.pdf#page=1388).

## 34.3 Quasicoherent sheaves and perfect complexes

**Definition 34.8.** For a derived affine $\operatorname{Spec}A$, define

$$
\operatorname{QCoh}(\operatorname{Spec}A)=\operatorname{Mod}_A,
$$

the stable presentable $\infty$-category of $A$-module spectra.

**Definition 34.9.** For a derived stack $X$, define $\operatorname{QCoh}(X)$ as the limit of $\operatorname{QCoh}$ over affine objects mapping to $X$:

$$
\operatorname{QCoh}(X)=
\lim_{(\operatorname{Spec}A\to X)\in(\operatorname{dAff}_{/X})^{op}}
\operatorname{Mod}_A.
$$

For the arrow in $(\operatorname{dAff}_{/X})^{op}$ arising from $\operatorname{Spec}B\to\operatorname{Spec}A$, the transition functor is pullback $-\otimes_AB:\operatorname{Mod}_A\to\operatorname{Mod}_B$. The limit is taken in $\mathbf{Cat}_\infty$. Its objects consist of a module on each affine test object, together with coherent identifications under these pullbacks.

**Proposition 34.10.** For $X=\operatorname{Spec}A$, Definition 34.9 recovers $\operatorname{Mod}_A$.

**Proof.** The identity is terminal in $\operatorname{dAff}_{/X}$ and therefore initial in its opposite. The limit of a diagram indexed by a category with an initial object is its value at that object. Thus

$$
\operatorname{QCoh}(X)\simeq\operatorname{Mod}_A.
$$

$\square$

**Definition 34.11.** Perfect complexes are objects of $\operatorname{QCoh}(X)$ that are locally compact $A$-modules. Write

$$
\operatorname{Perf}(X)\subseteq\operatorname{QCoh}(X).
$$

**External Theorem 34.12.** Let $X$ be a quasi-compact quasi-separated spectral scheme, or more generally a quasi-compact quasi-separated spectral algebraic space. Then $\operatorname{QCoh}(X)$ is a stable presentable $\infty$-category compactly generated by perfect complexes, and its compact objects are exactly $\operatorname{Perf}(X)$. For more general stacks, the perfectness hypothesis needs a separate check. See [Lurie, *Spectral Algebraic Geometry*, Proposition 9.6.1.1 and Corollary 9.1.5.5](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf#page=808).

## 34.4 Cotangent complex

**Definition 34.13.** For $A\in\operatorname{CAlg}^{cn}$, an $A$-module $L_A$ is a cotangent complex if for every $A$-module $M$ there is a natural equivalence

$$
\operatorname{Map}_{\operatorname{Mod}_A}(L_A,M)
\simeq
\operatorname{Der}(A,M),
$$

The right-hand side is the space of sections of the trivial square-zero extension $A\oplus M\to A$ in the slice $\operatorname{CAlg}_{/A}$ of spectral commutative rings. A map $A\to A\oplus M$ comes with a specified homotopy from its composite with the projection to $\operatorname{id}_A$. For general $M$ the maps are taken in all spectral commutative rings. For connective $M$ they can be taken in $\operatorname{CAlg}^{cn}$. The absolute cotangent complex used here is $L_{A/\mathbb S}$, relative to the sphere spectrum.

**Definition 34.14.** For a map $A\to B$, the relative cotangent complex $L_{B/A}$ represents $A$-linear derivations:

$$
\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M)
\simeq
\operatorname{Der}_A(B,M).
$$

Here $M$ is a $B$-module, and $\operatorname{Der}_A(B,M)$ is the space of sections of $B\oplus M\to B$ in $A$-algebras, so the section must be compatible with $A\to B$. For existence and construction see [Lurie, *Higher Algebra*, §7.3](https://www.math.ias.edu/~lurie/papers/HA.pdf).

**Proposition 34.15 (Transitivity triangle).** For $A\to B\to C$ there is a natural cofiber sequence

$$
C\otimes_B L_{B/A}\to L_{C/A}\to L_{C/B}.
$$

**Proof.** Let $M$ be any $C$-module. Restrict $M$ along $B\to C$ to regard it as a $B$-module. Restriction gives a fiber sequence of derivation spaces

$$
\operatorname{Der}_B(C,M)\to
\operatorname{Der}_A(C,M)\to
\operatorname{Der}_A(B,M).
$$

Take the homotopy fiber at the zero derivation on the right. In restricting, pull $C\oplus M\to C$ back along $B\to C$ to get $B\oplus M\to B$, where $M$ is now regarded as a $B$-module. A $B$-linear derivation is an $A$-linear derivation with a specified homotopy from its restriction to $B$ to the zero derivation. Representability and the scalar extension adjunction rewrite the sequence as

$$
\operatorname{Map}_{\operatorname{Mod}_C}(L_{C/B},M)\to
\operatorname{Map}_{\operatorname{Mod}_C}(L_{C/A},M)\to
\operatorname{Map}_{\operatorname{Mod}_C}(C\otimes_BL_{B/A},M).
$$

The mapping-space property of the cofiber and the $\infty$-Yoneda lemma give the desired natural cofiber sequence. $\square$

In commutative dg algebras over a characteristic-zero field $k$, let $A=k[x]$ and use $x\mapsto0$ to define $A\to k$. A derivation on $k[x]$ is determined by the image of $x$, so $L_{A/k}\simeq A\,dx$. Applying Proposition 34.15 to $k\to A\to k$ gives $k\,dx\to0\to L_{k/A}$, hence $L_{k/A}\simeq k[1]$, with $[1]$ the suspension in cohomological grading. Geometrically this is the relative cotangent complex of the origin in $\mathbb A_k^1$.

## 34.5 Formal moduli problems

**Definition 34.16.** Let $k$ be a characteristic-zero field. Write $\operatorname{Art}_k$ for the full subcategory of connective $E_\infty$-$k$-algebras augmented by $A\to k$ for which $\pi_0A$ is local Artinian with residue field $k$ and $\bigoplus_i\pi_iA$ is a finite-dimensional $k$-vector space. One may also use the model of commutative dg $k$-algebras in nonpositive cohomological degrees. A formal moduli problem is a functor

$$
F:\operatorname{Art}_k\to\mathcal S
$$

satisfying $F(k)\simeq *$ such that for a homotopy pullback $A'\times_A B$ in $\operatorname{Art}_k$, if both $A'\to A$ and $B\to A$ are surjective on $\pi_0$, the natural comparison

$$
F(A'\times_AB)\longrightarrow F(A')\times_{F(A)}F(B)
$$

is an equivalence. This is one formulation of the Schlessinger condition. See [Lurie, *DAG X*, Propositions 1.1.11 and 1.1.19](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf).

**External Theorem 34.17 (Lurie–Pridham).** Let $k$ be a characteristic-zero field. The $\infty$-category of formal moduli problems from Definition 34.16 is equivalent to the localization of dg Lie $k$-algebras at quasi-isomorphisms. The dg Lie algebras may be unbounded. The underlying complex of the dg Lie algebra corresponding to $F$ is $T_F[-1]$, where the $n$th space of the tangent spectrum $T_F$ is $F(k\oplus k[n])$ for $n\ge0$. See [Lurie, *DAG X*, Theorem 2.0.2](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf#page=31).

**The formal neighborhood of the origin.** Let $F(A)$ be the fiber of $\mathbb A^1_k(A)\to\mathbb A^1_k(k)$ at the origin. Because $k[x]$ is the free commutative $k$-algebra on one degree-zero generator, its space of algebra maps to $A$ is $\Omega^\infty A$. Thus

$$
F(A)\simeq\Omega^\infty\operatorname{fib}(A\to k),
$$

where the fiber is taken in $k$-modules. This formula preserves the pullbacks of Definition 34.16 and is contractible when $A=k$. For the ordinary dual numbers $A=k[\epsilon]/(\epsilon^2)$, its points send the coordinate by $x\mapsto a\epsilon$, with $a\in k$. More generally, $F(k\oplus k[n])\simeq\Omega^\infty k[n]$, so the tangent spectrum is $k$. This agrees with the dual of the cotangent complex of $k[x]$ at the origin in §34.4.

**Proposition 34.18.** Let $X$ be a derived stack over $k$ with relative cotangent complex $L_{X/k}$. If $x^*L_{X/k}$ is perfect at the $k$-point $x$, then its dual is the relative tangent complex:

$$
T_xX:=\underline{\operatorname{RHom}}_k(x^*L_{X/k},k)\in\operatorname{Mod}_k.
$$

**Proof.** For a connective $k$-module $M$, the space of first-order deformations of $x$ is the homotopy fiber of $X(k\oplus M)\to X(k)$ over $x$, with the map induced by the augmentation. The relative cotangent complex represents this deformation space as

$$
\operatorname{Map}_{\operatorname{Mod}_k}(x^*L_{X/k},M).
$$

Perfectness gives the dual $T_xX$ of $x^*L_{X/k}$ and yields a natural equivalence

$$
\operatorname{Map}_{\operatorname{Mod}_k}(x^*L_{X/k},M)
\simeq
\Omega^\infty(T_xX\otimes_kM).
$$

Thus $T_xX$ controls these first-order deformations linearly. For general $x^*L_{X/k}$ one can still form the internal derived dual. Using the tensor formula to compute all derivation spaces requires dualizability. $\square$

## 34.6 Ind-coherent sheaves and singular support

**Definition 34.19.** For a finite-type derived scheme $X$ over a characteristic-zero field $k$, write $\operatorname{Coh}(X)$ for the category of bounded complexes with coherent cohomology and set $\operatorname{IndCoh}(X)=\operatorname{Ind}(\operatorname{Coh}(X))$. If $X$ is smooth, $\operatorname{Coh}(X)=\operatorname{Perf}(X)$, so this definition yields an equivalence with $\operatorname{QCoh}(X)$. In the singular case, bounded coherent complexes become compact objects of $\operatorname{IndCoh}(X)$.

**External Theorem 34.20.** Use the base field of Definition 34.19. Let $X$ be quasi-smooth, meaning $L_{X/k}$ is perfect of Tor amplitude $[-1,0]$. Write $X_{\mathrm{cl}}$ for its classical truncation and $T_X$ for the dual of $L_{X/k}$. The space of singularities is the classical scheme

$$
\operatorname{Sing}(X)=\operatorname{Spec}_{X_{\mathrm{cl}}}
\operatorname{Sym}_{\mathcal O_{X_{\mathrm{cl}}}}\bigl(H^1(T_X)\bigr).
$$

For a conical closed subset $\mathcal N$ there is a full subcategory $\operatorname{IndCoh}_{\mathcal N}(X)$ of objects with singular support in $\mathcal N$. The zero section gives the standard fully faithful image of $\operatorname{QCoh}(X)$ in $\operatorname{IndCoh}(X)$. See [Arinkin–Gaitsgory, §2.3, Theorem 4.2.6, and §4.5.11](https://arxiv.org/abs/1201.6343). This reference also treats quasi-smooth Artin stacks.

**Remark 34.21.** For smooth $X$, $H^1(T_X)$ is zero, so all of $\operatorname{Sing}(X)$ is the zero section. For singular $X$, nonzero directions allow one to impose singular-support conditions on objects.

## 34.7 An affine computation and first-order consequences

**Proposition 34.22 (Affine pullbacks).** Given a diagram of connective $E_\infty$-rings

$$
B\to A,\qquad B\to C,
$$

there is a natural equivalence in $\operatorname{dAff}$

$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C
\simeq
\operatorname{Spec}(A\otimes_B C).
$$

**Proof.** For a test object $\operatorname{Spec}T$, the opposite-category definition and the pushout property of the tensor product in $\operatorname{CAlg}^{cn}$ give

$$
\begin{aligned}
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}T,\operatorname{Spec}(A\otimes_BC))
&\simeq\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A\otimes_BC,T)\\
&\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,T)
\times_{\operatorname{Map}_{\operatorname{CAlg}^{cn}}(B,T)}
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(C,T).
\end{aligned}
$$

The right-hand side is the mapping space from $\operatorname{Spec}T$ to the pullback

$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C
$$

as desired by the $\infty$-Yoneda lemma. $\square$

For $A=k[x]\to k$ from after Proposition 34.15, the two-term free $A$-module resolution $[A\xrightarrow{x}A]$ computes the underlying complex of $k\otimes_A^{\mathbf L}k$. After tensoring, the differential is zero, so $\pi_0$ and $\pi_1$ each equal $k$. The classical intersection keeps only $\pi_0$ of the ring. The derived pullback also records $\operatorname{Tor}^{k[x]}_1(k,k)$.

**Proposition 34.23.** For a map $A\to B$, $L_{B/A}\simeq0$ if and only if the derivation space $\operatorname{Der}_A(B,M)$ is contractible for every $B$-module $M$.

**Proof.** By Definition 34.14,

$$
\operatorname{Der}_A(B,M)\simeq
\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M).
$$

If $L_{B/A}\simeq0$, the right-hand side is the space of maps from zero to $M$ and is contractible. Conversely, if these mapping spaces are contractible for every $M$, then $L_{B/A}$ and the zero object represent the same functor. Yoneda in the stable $\infty$-category gives $L_{B/A}\simeq0$. $\square$

**Proposition 34.24 (The origin of the tangent map).** Let $f:X\to Y$ be a map of derived stacks over a field $k$ with relative cotangent complexes. Let $x$ be a $k$-point of $X$, put $y=f\circ x$, and assume that $x^*L_{X/k}$ and $y^*L_{Y/k}$ are perfect. Functoriality of the relative cotangent complexes gives

$$
x^*f^*L_{Y/k}\simeq y^*L_{Y/k}\to x^*L_{X/k},
$$

and linear duality yields the map of tangent complexes

$$
T_xX\to T_yY.
$$

**Proof.** For a connective $k$-module $M$, compose the lift $\widetilde x:\operatorname{Spec}(k\oplus M)\to X$ of $x$ with $f$ to get the lift $f\circ\widetilde x$ of $y$. The resulting natural map of deformation spaces goes from $X$ to $Y$. By representability of the relative cotangent complex, this map is induced by precomposition with $y^*L_{Y/k}\to x^*L_{X/k}$. Applying the internal Hom to $k$ to this map of $k$-modules yields $T_xX\to T_yY$. $\square$

## 34.8 Higher information in intersections and deformations

The same closed embedding leads to two calculations. The affine pullback corresponds to a derived tensor product on the ring side, and the relative cotangent complex represents square-zero lifts. Testing lifts on all of $\operatorname{Art}_k$ leads to the formal moduli problems of Theorem 34.17.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-34)

<div data-mb-exercise="ct-34-1">

**Exercise 34.1.** List three standard models of derived commutative rings.

</div>

<div data-mb-exercise="ct-34-2">

**Exercise 34.2.** Define a derived affine scheme.

</div>

<div data-mb-exercise="ct-34-3">

**Exercise 34.3.** Prove that ordinary affine schemes embed into derived affine schemes.

</div>

<div data-mb-exercise="ct-34-4">

**Exercise 34.4.** Define prestacks and derived stacks.

</div>

<div data-mb-exercise="ct-34-5">

**Exercise 34.5.** Prove the formula for mapping spaces of derived affine objects.

</div>

<div data-mb-exercise="ct-34-6">

**Exercise 34.6.** Define $\operatorname{QCoh}(\operatorname{Spec}A)$.

</div>

<div data-mb-exercise="ct-34-7">

**Exercise 34.7.** Explain how $\operatorname{QCoh}(X)$ is defined as a limit of an affine diagram.

</div>

<div data-mb-exercise="ct-34-8">

**Exercise 34.8.** Prove that for $X=\operatorname{Spec}A$, $\operatorname{QCoh}(X)\simeq\operatorname{Mod}_A$.

</div>

<div data-mb-exercise="ct-34-9">

**Exercise 34.9.** State the representability property of the cotangent complex.

</div>

<div data-mb-exercise="ct-34-10">

**Exercise 34.10.** Prove the transitivity triangle for cotangent complexes. Use it to compute $L_{k/k[x]}$ for the map given by $x\mapsto0$ over a characteristic-zero field $k$.

</div>

<div data-mb-exercise="ct-34-11">

**Exercise 34.11.** Define a formal moduli problem.

</div>

<div data-mb-exercise="ct-34-12">

**Exercise 34.12.** State the Lurie–Pridham theorem.

</div>

<div data-mb-exercise="ct-34-13">

**Exercise 34.13.** Explain how the tangent complex at a point is obtained by dualizing the cotangent complex.

</div>

<div data-mb-exercise="ct-34-14">

**Exercise 34.14.** Compare the uses of $\operatorname{QCoh}$ and $\operatorname{IndCoh}$.

</div>

<div data-mb-exercise="ct-34-15">

**Exercise 34.15.** Prove the pullback formula for derived affine objects
$$
\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C\simeq\operatorname{Spec}(A\otimes_BC).
$$

</div>

<div data-mb-exercise="ct-34-16">

**Exercise 34.16.** Prove that $L_{B/A}\simeq0$ is equivalent to contractibility of all $A$-linear derivation spaces $\operatorname{Der}_A(B,M)$.

</div>

<div data-mb-exercise="ct-34-17">

**Exercise 34.17.** Explain how a map $X\to Y$ induces a map of tangent complexes at a point.

</div>
