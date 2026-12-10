# Appendix E — Sheaves of Modules, Internal Hom, and Derived Tensor

## E.0 Purpose

We work on a small site $(\mathcal C,J)$ with fiber products and write $\mathcal E=\operatorname{Sh}(\mathcal C,J)$. The example in the main chapters is $\mathcal E=\mathbf{CondSet}$. We build internal Hom from module morphisms on slices and deduce right exactness from the tensor adjunction.

## E.1 Ring objects and module objects

**Definition E.1.** A ring object $R$ of $\mathcal E$ is an abelian group object with multiplication and unit

$$
R\times R\to R,\qquad 1\to R
$$

satisfying associativity, distributivity, and the unit laws. If the multiplication is commutative, it is a commutative ring object.

**Definition E.2.** An $R$-module object is an abelian group object $M$ with an action

$$
R\times M\to M
$$

satisfying the usual module axioms. The $R$-modules form a category

$$
R\text{-}\mathbf{Mod}(\mathcal E).
$$

When $\mathcal E=\mathbf{CondSet}$ and $R$ is a condensed ring, this is the category of condensed $R$-modules of the main chapters.

## E.2 Abelian structure and local exactness

**Theorem E.3.** The category $R\text{-}\mathbf{Mod}(\mathcal E)$ is Grothendieck abelian. In particular, it has all small limits and colimits, filtered colimits are exact, and it has a generator.

**Proof.** Proposition H.11 constructs this category from presheaves of modules and sheafification. Kernels and small limits are computed objectwise because they satisfy the sheaf condition directly. Cokernels and small colimits are computed first in presheaves of modules and then sheafified. The proof also shows that the underlying abelian group sheaf reflects short exact sequences. A generator is the direct sum of the free sheaves of modules that represent evaluation on the test objects. [Construction of the category of modules](H_exact_sheafification_and_derived_tools.md#h4-sheaves-of-modules-and-projective-and-flat-resolutions) $\square$

**Proposition E.4.** An $R$-module morphism

$$
M\to N
$$

is monic, epic, or an isomorphism exactly when it has the corresponding property locally on covers. On the condensed site, evaluation on extremally disconnected test objects detects these properties.

**Proof.** A monomorphism is equivalent to a zero objectwise kernel. For epimorphisms, the class of $n\in N(U)$ in the presheaf cokernel vanishes in its sheafification exactly when it vanishes on some cover, by Lemma H.5. This is local lifting. An isomorphism requires both conditions. On the condensed site there are extremally disconnected covers, and splitting changes local lifts into global lifts on extremally disconnected objects. Separatedness detects kernels along these covers. $\square$

## E.3 Tensor products

Let $R$ be a commutative ring object.

**Definition E.5.** For $R$-modules $M,N$, their tensor product

$$
M\otimes_R N
$$

represents the functor of bilinear maps as follows.

$$
\operatorname{Hom}_{R}(M\otimes_R N,P)
\cong
\operatorname{Bilin}_R(M,N;P).
$$

Equivalently, sheafify the presheaf

$$
U\mapsto M(U)\otimes_{R(U)}N(U)
$$

to obtain the object with this bilinear universal property in sheaves.

**Proposition E.6.** The functor

$$
M\otimes_R-:R\text{-}\mathbf{Mod}(\mathcal E)\to R\text{-}\mathbf{Mod}(\mathcal E)
$$

is a left adjoint and therefore preserves all colimits. In particular, it is right exact.

**Proof.** Proposition E.8 constructs the right adjoint $\mathcal Hom_R(M,-)$ in the next section. A left adjoint preserves cokernels, so this additive functor is right exact. $\square$

## E.4 Internal Hom

**Definition E.7.** For $R$-modules $M,N$, their internal Hom presheaf is

$$
U\mapsto
\operatorname{Hom}_{R|_U}(M|_U,N|_U),
$$

Here $R|_U,M|_U,N|_U$ denote restrictions to the slice site $\mathcal C/U$. Restriction along $V\to U$ restricts further to $\mathcal C/V$. Each element of $R(U)$ acts on a module morphism by its restrictions to the slice objects $W\to U$.

**Proposition E.8.** For arbitrary $M,N,P$, there is a natural adjunction isomorphism

$$
\operatorname{Hom}_R(P\otimes_R M,N)
\cong
\operatorname{Hom}_R(P,\mathcal Hom_R(M,N)).
$$

Thus $R\text{-}\mathbf{Mod}(\mathcal E)$ is closed symmetric monoidal.

**Proof.** First check that $\mathcal Hom_R(M,N)$ is a sheaf. Given a cover $\{U_i\to U\}$ and compatible local module morphisms, take $V\to U$ and $m\in M(V)$. Apply the local morphisms to the restriction of $m$ on each $V\times_UU_i$. The resulting $N$-sections are compatible and glue uniquely. Uniqueness of gluing gives linearity in $m$ and naturality in $V$, yielding a unique module morphism from $M|_U$ to $N|_U$.

Given $\alpha:P\otimes_R M\to N$, each $U$ and $s\in P(U)$ give an $R|_U$-linear map

$$
M|_U\to N|_U,\qquad m\in M(V)\longmapsto\alpha_V(s|_V\otimes m)
\quad(V\to U).
$$

This defines $P\to\mathcal Hom_R(M,N)$. Conversely, given $\beta:P\to\mathcal Hom_R(M,N)$, use evaluation

$$
\mathcal Hom_R(M,N)\otimes_R M\to N
$$

composed with $\beta\otimes\operatorname{id}_M$ to obtain $P\otimes_RM\to N$. The constructions are inverse and commute with restrictions. $\square$

## E.5 Flat objects and left derived tensor

**Definition E.9.** An $R$-module $F$ is flat if

$$
F\otimes_R-
$$

is exact.

**Proposition E.10.** If $X$ is a sheaf of sets, the free $R$-module $R[X]$ is flat.

**Proof.** Let $P(U)=R(U)^{(X(U))}$ be the free $R(U)$-module with basis $X(U)$. The objectwise universal property identifies the sheafification of $P$ with $R[X]$. Tensor is compatible with sheafification, so $R[X]\otimes_R M$ is the sheafification of the presheaf

$$
U\longmapsto P(U)\otimes_{R(U)}M(U)
\cong M(U)^{(X(U))}
$$

This uses local gluing of bilinear maps. For any sheaf $N$, take a natural family of $R(U)$-bilinear maps $P(U)\times M(U)\to N(U)$. Represent sheaf sections in the first variable locally by sections of $P$. Two local representatives agree on a refinement of the overlap, so their bilinear images glue uniquely. This gives the extended bilinear map and the required tensor universal property. [Stacks Lemma 18.26.1](https://stacks.math.columbia.edu/tag/0GMW)

If $M\to N$ is monic, each $M(U)\to N(U)$ is injective and remains so after taking direct sums. Exact sheafification preserves the monomorphism. Thus $R[X]\otimes_R-$ preserves monomorphisms, and right exactness gives flatness. $\square$

**Corollary E.10A (flat resolutions).** Every $R$-module has a resolution by free $R$-modules, and projective $R$-modules are flat. Every bounded-above complex of flat modules is K-flat.

**Proof.** For the underlying sheaf of sets $X$ of $M$, the map $R[X]\to M$ sends each generator $[m]$ to $m$ at every $U$, so it is epic. Repeat on the kernels to obtain a free resolution. If $M$ is projective, the epimorphism splits and $M$ is a direct summand of a flat object, hence flat.

For a bounded flat complex $F^\bullet$, filter by the subcomplexes in degrees $n\ge a$ and lower $a$ step by step. Each successive quotient is a flat module placed in one degree. The short exact sequences are split degreewise and remain short exact after tensoring with an acyclic complex. Since tensoring with a flat module preserves acyclicity, the long exact sequence shows that bounded flat complexes are K-flat. Every bounded-above flat complex is the filtered union of these bounded subcomplexes. Tensor products and the sums in the total complex preserve colimits, and filtered colimits are exact. Hence the whole complex is K-flat. $\square$

**Theorem E.11.** The derived category

$$
D(R)
$$

admits a left derived tensor product

$$
-\otimes_R^L-.
$$

It can be computed using a K-flat resolution, and satisfies

$$
H^0(M\otimes_R^L N)=M\otimes_R N
$$

when $M,N$ are placed in degree $0$.

**Proof.** Proposition H.11 makes $R\text{-}\mathbf{Mod}(\mathcal E)$ a Grothendieck abelian category. Input Theorem H.13 gives a K-flat replacement for each complex. For $M^\bullet,N^\bullet$, take a K-flat replacement $P^\bullet\to M^\bullet$ and define

$$
M^\bullet\otimes_R^LN^\bullet=P^\bullet\otimes_RN^\bullet.
$$

Proposition H.15 and the subsequent construction on morphisms show that $-\otimes_R^L-$ gives a bifunctor on the derived category. For $M,N$ concentrated in degree $0$, Corollary E.10A allows a free resolution in nonpositive degrees. Its degree-zero cohomology is the cokernel of $P^{-1}\otimes_RN\to P^0\otimes_RN$, which is $M\otimes_R N$ by right exactness. $\square$

## E.6 Tor objects

**Definition E.12.** For $R$-modules $M,N$, define

$$
\operatorname{Tor}_i^R(M,N)=H^{-i}(M\otimes_R^L N).
$$

In homological grading one can write $H_i$. This book uses cohomological grading, so negative degrees correspond to positive Tor indices.

**Proposition E.13.** If $F$ is flat, then

$$
\operatorname{Tor}_i^R(F,N)=0,\qquad i>0.
$$

**Proof.** Flatness makes $F\otimes_R-$ exact, so we can compute the derived tensor without resolving $F$. Higher homology vanishes. $\square$

## E.7 Uses in the main chapters

1. The condensed rings and tensor products of Chapter 9 use Definition E.5.
2. The category of condensed modules of Chapter 10 uses Theorem E.3.
3. Derived tensor products in Chapter 11 use Theorem E.11.
4. The solid and analytic tensor products from Chapter 12 onward apply solidification or analytic localization after this tensor product.

## Exercises

**Exercise E.1.** Prove the bilinear universal property of tensor products in presheaves of modules.

**Exercise E.2.** Prove that sheafification gives the bilinear universal property of tensor products in sheaves.

**Exercise E.3.** For a condensed ring $R$, prove $R\otimes_R M\simeq M$.

**Exercise E.4.** Prove that if $F$ is flat, the short exact sequence

$$
0\to M'\to M\to M''\to0
$$

remains exact after applying $F\otimes_R-$.
