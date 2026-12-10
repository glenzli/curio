# Chapter 35 — Barr–Beck–Lurie Monadicity, Comonadicity, and Descent

[Chapter 21](21_higher_topos_theory.md) uses the Čech nerve to recover spaces of sections. Here each level takes values in a category, and we ask when the objects on a cover and their compatible morphisms both come from the base. Pullback of modules typically sits on the left of $f^*\dashv f_*$, giving the comonad $f^*f_*$. We first extend the monads of [Chapter 7](07_monads_and_algebras.md) to $\infty$-categories and then use $k\to k\times k$ to give explicit descent data.

## 35.1 Monads in $\infty$-categories

**Definition 35.1.** Let $C$ be an $\infty$-category. A monad is an associative algebra object in the monoidal $\infty$-category $\operatorname{Fun}(C,C)$ under composition of functors. Its data include a functor $T:C\to C$, a unit

$$
\eta:\operatorname{id}_C\to T
$$

and a multiplication

$$
\mu:T^2\to T
$$

together with all higher associativity and unit coherences. Specifying $\eta,\mu$ alone leaves these coherences undetermined in a general $\infty$-category.

**Definition 35.2.** A $T$-algebra is an object $X\in C$ with an action

$$
TX\to X
$$

satisfying coherent associativity and unit laws. The $\infty$-category of $T$-algebras is denoted

$$
\operatorname{Alg}_T(C).
$$

**Proposition 35.3.** If $F:C\rightleftarrows D:G$ is an adjunction, then $T=GF$ is a monad on $C$.

**Proof.** The unit $\eta:\operatorname{id}_C\to GF$ is the unit of the adjunction. The multiplication

$$
GFGF\xrightarrow{G\varepsilon F}GF
$$

is induced by its counit $\varepsilon:FG\to\operatorname{id}_D$. The triangle identities give the unit laws, and naturality of the counit gives associativity, using the coherences of the adjunction. $\square$

**Definition 35.4.** The comparison functor of the adjunction $F\dashv G$ is

$$
K:D\to\operatorname{Alg}_{GF}(C),
$$

sending $Y\in D$ to $GY$ with $GF$-action

$$
GFGY\xrightarrow{G\varepsilon_Y}GY
$$

as displayed.

## 35.2 Split simplicial objects and geometric realization

**Definition 35.5.** An augmented simplicial object of $C$ is a functor

$$
X_\bullet:\Delta_+^{op}\to C
$$

where $\Delta_+$ includes the augmentation object $[-1]$. Write $X_{-1}$ for the augmentation target.

**Definition 35.6.** An augmented simplicial object is split if there are coherent extra degeneracies $s_{-1}:X_n\to X_{n+1}$ for $n\ge-1$. In an ordinary category, these satisfy identities including $d_0s_{-1}=\operatorname{id}$ and $d_{i+1}s_{-1}=s_{-1}d_i$ and are compatible with the original degeneracies. They give a contraction to the augmentation.

For a functor $G:D\to C$, a simplicial object $Y_\bullet$ of $D$ is $G$-split if $G(Y_\bullet)$ extends to a split augmented simplicial object of $C$.

**External Theorem 35.7.** If $X_\bullet\to X_{-1}$ is a split augmented simplicial object, its geometric realization exists and the natural map

$$
|X_\bullet|\to X_{-1}
$$

is an equivalence. Every functor preserves the given splitting data and thus this colimit. See [Lurie, *Higher Algebra*, Remarks 4.7.2.3–4.7.2.4](https://www.math.ias.edu/~lurie/papers/HA.pdf).

The surjection $p:\{a,b,c\}\to\{0,1\}$ of Chapter 21 admits a section $s(0)=a,\ s(1)=c$. Prepend $s(p(u_0))$ to a tuple in its Čech nerve by setting $s_{-1}(u_0,\ldots,u_n)=(s(p(u_0)),u_0,\ldots,u_n)$. Deleting the new entry recovers the original tuple. Deleting or repeating another entry commutes with prepending, and prepending twice is the same as repeating the first entry after prepending once. The extra degeneracy in degree $-1$ is $s$. This gives a splitting, so Theorem 35.7 applies directly to this nerve.

## 35.3 The Barr–Beck–Lurie monadicity theorem

**External Theorem 35.8 (Barr–Beck–Lurie).** Let $F:C\rightleftarrows D:G$ with $F\dashv G$. The comparison functor $D\to\operatorname{Alg}_{GF}(C)$ is an equivalence if and only if both of the following hold.

1. The right adjoint $G$ is conservative.
2. $D$ has geometric realizations of all $G$-split simplicial objects, and $G$ preserves those realizations.

In this case $G$ is called monadic. The theorem requires realizations only for the specified split class. See [Lurie, *Higher Algebra*, Theorem 4.7.3.5](https://www.math.ias.edu/~lurie/papers/HA.pdf).

**Proposition 35.9.** If $G$ is monadic, then $G$ is conservative.

**Proof.** Monadicity identifies $G$ with the forgetful functor $\operatorname{Alg}_T(C)\to C$. If the underlying map of an algebra morphism is an equivalence, transport the algebra action and coherence along it to obtain an inverse equivalence of algebras. Thus the forgetful functor reflects equivalences. $\square$

**Example 35.10.** For a ring spectrum $A$, the module category $\operatorname{Mod}_A$ is monadic over $\mathbf{Sp}$. Its forgetful functor

$$
\operatorname{Mod}_A\to\mathbf{Sp}
$$

corresponds to the monad $A\otimes-$.

**Proof.** The free–forgetful adjunction is

$$
A\otimes-:\mathbf{Sp}\rightleftarrows\operatorname{Mod}_A:U.
$$

Its composite monad is $A\otimes-$, and its algebras are precisely the modules. The forgetful functor is conservative and preserves geometric realizations because these are computed on the underlying spectra. $\square$

## 35.4 Comonadic descent

**Definition 35.11.** For an adjunction $F:C\rightleftarrows D:G$, the comonad is $FG:D\to D$. If the comparison functor

$$
C\to\operatorname{Coalg}_{FG}(D)
$$

is an equivalence, then $F$ is comonadic.

**External Theorem 35.12 (Comonadic Barr–Beck–Lurie).** For $F\dashv G$, the left adjoint $F:C\to D$ is comonadic if and only if $F$ is conservative and $C$ has totalizations of all $F$-split cosimplicial objects preserved by $F$. Here $F$-split is the dual condition. After applying $F$, one can extend to a split coaugmented cosimplicial object with extra codegeneracies.

**Definition 35.13.** Let a contravariant coefficient system $\mathcal D$ take geometric objects to $\infty$-categories and geometric maps to pullback functors. For $f:U\to X$, take its Čech nerve $U_\bullet\to X$ as in [Definition 21.D](21_higher_topos_theory.md). We say that $\mathcal D$ has Čech descent for $f$ if the canonical restriction functor

$$
\mathcal D(X)\longrightarrow\operatorname{Tot}\bigl(\mathcal D(U_\bullet)\bigr)
$$

is an equivalence. The limit on the right is taken in $\mathbf{Cat}_\infty$, so it records local objects, compatible equivalences on overlaps, and higher coherences. It also recovers the mapping spaces between these data.

**Proposition 35.14.** Set $D^{-1}=\mathcal D(X)$ and $D^n=\mathcal D(U_n)$ to get an augmented cosimplicial diagram $D^\bullet$. Suppose $f^*:D^{-1}\to D^0$ is comonadic and satisfies the following Beck–Chevalley condition. For each $\alpha:[m]\to[n]$, including augmentation maps, write $\alpha^+$ for the map that adds an initial vertex on each side and sends the new vertex to the new vertex. The zeroth coface $d^0:D^j\to D^{j+1}$ has a right adjoint $r_j$, and the right-adjoint mate of the natural square formed by $\alpha,\alpha^+$ and $d^0$

$$
D^\bullet(\alpha)r_m\longrightarrow r_nD^\bullet(\alpha^+)
$$

is an equivalence. Under these assumptions the canonical restriction gives

$$
\mathcal D(X)\simeq\operatorname{Tot}\mathcal D(U_\bullet).
$$

**Proof.** By Theorem 35.12, $f^*$ is conservative, and the required split totalizations exist and are preserved. The dual of [Lurie, *Higher Algebra*, Corollary 4.7.5.3](https://www.math.ias.edu/~lurie/papers/HA.pdf) gives the equivalence under the augmented Beck–Chevalley condition. On the double overlap, if $p_1,p_2:U\times_XU\to U$ are the first and second projections, the condition gives $f^*f_*\simeq p_{2,*}p_1^*$. The coalgebra structure map $M\to f^*f_*M$ is thus adjoint to $p_2^*M\to p_1^*M$ on the overlap. The higher squares link this comparison with the coherences at each level. $\square$

## 35.5 Effective descent and faithfully flat descent

**External Theorem 35.15.** If $f:U\to X$ is an fpqc cover of quasi-compact quasi-separated schemes, then quasi-coherent complexes satisfy faithfully flat descent:

$$
\operatorname{QCoh}(X)\simeq\operatorname{Tot}\operatorname{QCoh}(U_\bullet).
$$

For a faithfully flat map $A\to B$ of connective $E_\infty$-rings, the affine statement uses the Amitsur diagram with derived tensor powers $B^{\otimes_A(n+1)}$. Faithful flatness means that $\pi_0A\to\pi_0B$ is faithfully flat and $\pi_*A\otimes_{\pi_0A}\pi_0B\simeq\pi_*B$. The input is flat descent for module categories. See [Lurie, *Spectral Schemes*, Definition 5.2, Theorem 6.1, and Corollary 6.13](https://www.math.ias.edu/~lurie/papers/DAG-VII.pdf). For schemes, start with an affine open cover of $X$. Over each affine open, the cover's inverse image is quasi-compact and can be refined by finitely many affine opens, whose disjoint union gives a faithfully flat affine cover. Zariski gluing for quasi-coherent complexes compares the refined data at each level.

**Proposition 35.16.** If $A\to B$ is a faithfully flat map of ordinary commutative rings, the category of $A$-modules is equivalent to the category of $B$-modules with Čech descent data.

**Proof.** Restrict the affine descent of Theorem 35.15 to degree zero. If the local term is a $B$-module $M$, the term at level $n$ is equivalent to the scalar extension of $M$ along any vertex $[0]\to[n]$. The corresponding ring map $B\to B^{\otimes_A(n+1)}$ is flat, so the terms are concentrated in degree zero. Their mapping spaces are discrete. Thus the descent datum is an isomorphism between the two pullbacks of $M$ over $B\otimes_AB$ satisfying the composition law over the triple tensor product. Morphisms commute with these isomorphisms. Conversely, the $A$-complex reconstructed by Theorem 35.15 becomes concentrated in degree zero after faithfully flat extension. Flatness gives $H^i(N\otimes_A^{\mathbf L} B)\cong H^i(N)\otimes_A B$, and faithfulness detects vanishing for $i\ne 0$, so $N$ is a module in degree zero. See [Stacks Project, Tag 023N](https://stacks.math.columbia.edu/tag/023N) for a direct proof in ordinary algebra. $\square$

Fix a field $k$, set $B=k\times k$, and take $k\to B$ to be the diagonal map. The two orthogonal idempotents make a $B$-module a pair of vector spaces $(M_0,M_1)$, with $B^{\otimes_k(n+1)}\cong k^{\{0,1\}^{n+1}}$. The $(i,j)$ component of the double tensor product requires an isomorphism $g_{ij}:M_i\to M_j$. The $(i,j,\ell)$ component of the triple tensor product requires $g_{j\ell}g_{ij}=g_{i\ell}$. Thus a single isomorphism $g_{01}$ determines every descent datum, with the other three maps given by the identities and $g_{01}^{-1}$. Taking $M_0$ recovers the global $k$-module. If the map between two descent data has components $v_0,v_1$, compatibility says $v_1g_{01}=g'_{01}v_0$, so $v_1$ is determined uniquely by $v_0$.

Extending scalars along the first projection $k\times k\to k$ retains only the first component of $(M_0,M_1)$. The ring map is flat because $k$ is a direct summand of $k\times k$, but the extension of scalars sends $0\to(0,k)$ to an isomorphism and fails to be conservative. As when we removed $c$ in Chapter 21, the local information leaves out a component.

## 35.6 Formal invariance of monadicity and descent

**Proposition 35.17.** For an adjunction $F:C\rightleftarrows D:G$, its comparison functor $K:D\to\operatorname{Alg}_{GF}(C)$ satisfies

$$
U\circ K\simeq G,
$$

where $U:\operatorname{Alg}_{GF}(C)\to C$ is the forgetful functor.

**Proof.** By Definition 35.4, the underlying object of $K(Y)$ is $GY$, with algebra action $G\varepsilon_Y$. Forgetting the algebra structure thus gives $GY$. This is natural in $Y$, so $U\circ K\simeq G$. $\square$

**Proposition 35.18 (Invariance of monadicity under equivalence).** Let $E:D'\simeq D$ be an equivalence of $\infty$-categories. If $G:D\to C$ is monadic, then $G\circ E:D'\to C$ is monadic.

**Proof.** Take the left adjoint $F$ of $G$. Then $G\circ E$ has left adjoint $E^{-1}\circ F$. The two adjunctions give monads equivalent to $GF$. The comparison functor

$$
D'\to\operatorname{Alg}_{GF}(C)
$$

is $E$ followed by the comparison equivalence $D\simeq\operatorname{Alg}_{GF}(C)$ and hence is an equivalence. Thus $G\circ E$ is monadic. $\square$

**Proposition 35.19.** Čech descent for the identity cover reduces to the identity. If $f=\operatorname{id}_X$, then

$$
\mathcal D(X)\simeq\lim_{[n]\in\Delta}\mathcal D(X).
$$

**Proof.** The Čech nerve of the identity is the constant simplicial object $X_\bullet=X$, giving a constant cosimplicial $\infty$-category. The index category $\Delta$ has terminal object $[0]$, so the groupoid completion of its nerve is contractible. By the limit property on mapping spaces, the limit of the constant diagram is equivalent to its value. $\square$

In [Chapter 51](51_categorical_galois_theory_descent_and_effective_descent.md), pullback between slices is right adjoint to postcomposition, so effective descent there is detected by monadicity. The position of pullback in the adjunction determines whether reconstruction uses a monad or a comonad.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-35)

<div data-mb-exercise="ct-35-1">

**Exercise 35.1.** Define a monad in an $\infty$-category.

</div>

<div data-mb-exercise="ct-35-2">

**Exercise 35.2.** Explain how an adjunction $F\dashv G$ induces the monad $GF$.

</div>

<div data-mb-exercise="ct-35-3">

**Exercise 35.3.** Define the comparison functor.

</div>

<div data-mb-exercise="ct-35-4">

**Exercise 35.4.** Define a split augmented simplicial object.

</div>

<div data-mb-exercise="ct-35-5">

**Exercise 35.5.** Prove that the geometric realization of a split augmented simplicial object is equivalent to the augmentation target.

</div>

<div data-mb-exercise="ct-35-6">

**Exercise 35.6.** State the Barr–Beck–Lurie monadicity theorem.

</div>

<div data-mb-exercise="ct-35-7">

**Exercise 35.7.** Prove that a monadic forgetful functor is conservative.

</div>

<div data-mb-exercise="ct-35-8">

**Exercise 35.8.** Explain why $\operatorname{Mod}_A\to\mathbf{Sp}$ corresponds to the monad $A\otimes-$.

</div>

<div data-mb-exercise="ct-35-9">

**Exercise 35.9.** Define a comonadic functor.

</div>

<div data-mb-exercise="ct-35-10">

**Exercise 35.10.** Define the Čech nerve and descent data.

</div>

<div data-mb-exercise="ct-35-11">

**Exercise 35.11.** Under the Beck–Chevalley condition of Proposition 35.14, explain why comonadicity gives Čech descent. Express $f^*f_*$ as a composite of pullback and direct image on the double overlap.

</div>

<div data-mb-exercise="ct-35-12">

**Exercise 35.12.** Let $k$ be a field and take the faithfully flat diagonal $k\to k\times k$. Write down a module descent datum and explain how to recover objects and morphisms.

</div>

<div data-mb-exercise="ct-35-13">

**Exercise 35.13.** Prove that composing the comparison functor with the forgetful functor recovers the right adjoint.

</div>

<div data-mb-exercise="ct-35-14">

**Exercise 35.14.** Prove that monadicity survives replacing the source by an equivalent category.

</div>

<div data-mb-exercise="ct-35-15">

**Exercise 35.15.** Prove that Čech descent for the identity cover reduces to the identity.

</div>
