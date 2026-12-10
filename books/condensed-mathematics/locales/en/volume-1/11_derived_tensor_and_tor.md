# Chapter 11 — Derived Tensor Products and Tor

Tensoring $\underline{\mathbb Z}\xrightarrow{2}\underline{\mathbb Z}$ with $\underline{\mathbb Z/2}$ turns the original monomorphism into the zero map. In the long exact sequence the connecting homomorphism from $\operatorname{Tor}_1$ supplies the new kernel. We define these homology objects from the projective resolutions of Chapter 10 and compute the image of the connecting homomorphism in Section 11.6.

## 11.1 Right exactness of tensor products

Let $R$ be a commutative condensed ring. For fixed $N\in\mathbf{CondMod}_R$, there is a functor

$$
-\otimes_R N:\mathbf{CondMod}_R\to\mathbf{CondMod}_R.
$$

**Proposition 11.1.** The functor $-\otimes_R N$ is right exact.

**Proof.** Proposition E.8 of Appendix E constructs internal Hom and gives the adjunction

$$
\operatorname{Hom}_R(M\otimes_R N,P)
\cong
\operatorname{Hom}_R(M,\mathcal Hom_R(N,P)).
$$

The additive functor $-\otimes_RN$ therefore preserves cokernels and is right exact. $\square$

**Remark 11.2.** A section of internal Hom over $S$ gives an $R(T)$-linear map $N(T)\to P(T)$ for every test map $T\to S$, compatible with restriction along the morphisms over $S$. This retains the parameter $S$. Evaluation on a point gives the ordinary $\operatorname{Hom}_R(N,P)$. See [Appendix E.4](E_sheaf_modules_and_internal_hom.md#e4-internal-hom) for the construction and the tensor adjunction. A module $F$ is flat if $F\otimes_R-$ also preserves monomorphisms and hence is exact.

## 11.2 Derived tensor products

Since $\mathbf{CondMod}_R$ has enough projectives, the right exact functor $-\otimes_R N$ has left derived functors.

**Definition 11.3.** For $M,N\in\mathbf{CondMod}_R$, take a projective resolution of $M$.

$$
\cdots\to P_2\to P_1\to P_0\to M\to 0.
$$

Define the derived tensor complex by

$$
P_\bullet\otimes_R N.
$$

Its homology objects are denoted by

$$
\operatorname{Tor}^R_i(M,N)
=
H_i(P_\bullet\otimes_R N).
$$

In particular,

$$
\operatorname{Tor}^R_0(M,N)\cong M\otimes_R N.
$$

Lifting the identity in both directions between two projective resolutions gives a chain homotopy equivalence (Proposition I.2 of Appendix I). The additive functor $-\otimes_RN$ preserves the chain homotopy equations. Thus homology is independent of the resolution.

After placing $P_\bullet$ in nonpositive cohomological degrees by $P^{-i}=P_i$, the augmentation is a quasi-isomorphism $P^\bullet\to M[0]$, meaning that it induces isomorphisms on all homology objects. By [Corollary E.10A of Appendix E](E_sheaf_modules_and_internal_hom.md#e5-flat-objects-and-left-derived-tensor), projective condensed $R$-modules are flat, and a bounded-above complex of flat modules is K-flat, meaning that tensoring with it preserves quasi-isomorphisms. Thus this same resolution works in the [derived tensor construction of Appendix H](H_exact_sheafification_and_derived_tools.md#h4-sheaves-of-modules-and-projective-and-flat-resolutions). In $D(R)$, where quasi-isomorphisms are inverted, $P^\bullet\otimes_RN$ represents $M\otimes_R^L N$, so $\operatorname{Tor}^R_i(M,N)=H^{-i}(M\otimes_R^L N)$.

## 11.3 Symmetry

**Theorem 11.4.** For $M,N\in\mathbf{CondMod}_R$, there is a natural isomorphism

$$
\operatorname{Tor}^R_i(M,N)
\simeq
\operatorname{Tor}^R_i(N,M).
$$

**Proof.** Take projective resolutions of $M,N$ and use cohomological degrees to get K-flat replacements

$$
P^\bullet\to M,\qquad Q^\bullet\to N.
$$

Tensoring with $P^\bullet$ preserves the quasi-isomorphism $Q^\bullet\to N$, so the direct-sum total complex of the double complex also represents $M\otimes_R^L N$. Interchange the factors for the other formula.

$$
M\otimes_R^LN\simeq P^\bullet\otimes_RQ^\bullet,
\qquad
N\otimes_R^LM\simeq Q^\bullet\otimes_RP^\bullet.
$$

The tensor product of complexes has degree-$n$ term $\bigoplus_{a+b=n}P^a\otimes_RQ^b$. Over a commutative condensed ring the tensor has a chain-level symmetry

$$
P^\bullet\otimes_RQ^\bullet
\to
Q^\bullet\otimes_RP^\bullet,
\qquad
p\otimes q\mapsto (-1)^{|p||q|}q\otimes p.
$$

If $p,q$ have degrees $a,b$, the total differential is $d(p\otimes q)=dp\otimes q+(-1)^a p\otimes dq$. After interchanging factors, the signs of the two terms are $(-1)^{ab+b}$ and $(-1)^{ab}$. These are exactly the signs of $q\otimes dp$ and $dq\otimes p$ obtained by taking the differential after interchanging. Interchanging twice gives the original complex. Thus in the derived category there is a natural isomorphism

$$
M\otimes_R^LN\simeq N\otimes_R^LM.
$$

Taking homology gives

$$
\operatorname{Tor}^R_i(M,N)
\simeq
\operatorname{Tor}^R_i(N,M).
$$

as required. $\square$

## 11.4 Vanishing of Tor for free modules

**Proposition 11.5.** If $P$ is a projective condensed $R$-module, then

$$
\operatorname{Tor}^R_i(P,N)=0
\qquad i>0.
$$

**Proof.** Use the projective resolution with $P_0=P$, augmentation $\operatorname{id}_P$, and all other terms zero. After tensoring with $N$, the complex is still concentrated in degree zero, so its positive-degree homology vanishes. $\square$

**Corollary 11.6.** If $E$ is extremally disconnected, then

$$
\operatorname{Tor}^R_i(R[\underline E],N)=0
\qquad i>0.
$$

**Proof.** Theorem 10.7 says that $R[\underline E]$ is projective. Apply Proposition 11.5. $\square$

## 11.5 Short exact sequences and the long exact Tor sequence

**Theorem 11.7.** Suppose

$$
0\to M'\to M\to M''\to 0
$$

is a short exact sequence in $\mathbf{CondMod}_R$. For every $N$, there is a natural long exact sequence

$$
\cdots\to
\operatorname{Tor}^R_1(M'',N)
\to
M'\otimes_R N
\to
M\otimes_R N
\to
M''\otimes_R N
\to 0.
$$

with connecting homomorphisms in all degrees $i\ge 1$,

$$
\operatorname{Tor}^R_i(M'',N)
\to
\operatorname{Tor}^R_{i-1}(M',N).
$$

**Proof.** The [horseshoe lemma](I_horseshoe_and_derived_functor_formalism.md#i2-the-horseshoe-lemma) replaces the three terms simultaneously by a degreewise split short exact sequence of projective complexes. Tensoring that split sequence is still exact in each degree, so the long exact homology sequence gives the connecting maps $\operatorname{Tor}_i^R(M'',N)\to\operatorname{Tor}_{i-1}^R(M',N)$. By Definition 11.3, degree-zero homology is the ordinary tensor product. Since the resolutions are zero in negative homological degrees, the long exact sequence ends with $M''\otimes_RN\to0$. Naturality follows from comparison of projective resolutions and the connecting maps for homology. [Construction of Tor in Appendix I](I_horseshoe_and_derived_functor_formalism.md#i5-the-long-exact-tor-sequence) $\square$

## 11.6 Extremally disconnected test objects and Tor

Set $R=\underline{\mathbb Z}$ and $B=\underline{\mathbb Z/2}$. Chapter 8 showed that condensation of discrete groups preserves exactness, giving

$$
0\to R\xrightarrow{2}R\longrightarrow B\to0.
$$

Both copies of $R=R[\underline *]$ are projective. Tensoring this resolution with $B$ gives $B\xrightarrow{0}B$, so $\operatorname{Tor}_1^R(B,B)\cong B$. In Theorem 11.7 we have $\operatorname{Tor}_1^R(R,B)=0$ and $R\otimes_R B\xrightarrow{2}R\otimes_R B$ is zero. Hence the connecting map $\operatorname{Tor}_1^R(B,B)\to R\otimes_R B$ is an isomorphism.

The middle horseshoe resolution also gives its formula. Take its differential from degree $1$ to $0$ to be $R\to R\oplus R$, $z\mapsto(-z,2z)$, with augmentation $(x,y)\mapsto 2x+y$. The image of the differential is exactly the kernel of the augmentation. The left resolution $R[0]$ includes into the first coordinate of degree $0$. The map to the right resolution is the identity in degree $1$ and projection onto the second coordinate in degree $0$. After tensoring with $B$, lift a section $b$ in degree $1$ of the right resolution. Its differential in the middle resolution is $(-b,0)$. Thus the connecting map takes $[b]$ to $-b=b$. For the same two-term resolution at arbitrary cyclic order, see [Appendix M](M_worked_ext_tor_examples.md).

## 11.7 Tor records the kernel lost by tensoring

In Section 11.6 the image of the connecting map is exactly the kernel of the leftmost map after ordinary tensoring. The next chapter retains this derived tensor and introduces a reflection determined by integer-valued measures for use with infinite products and complete modules.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-11)

<div data-mb-exercise="v1-11-1">

**Exercise 11.1.** Prove $\operatorname{Tor}^R_0(M,N)\cong M\otimes_R N$.

</div>

<div data-mb-exercise="v1-11-2">

**Exercise 11.2.** Let $E$ be extremally disconnected. Use the representing formula of Chapter 10 to prove that $R[\underline E]$ is projective, and deduce Corollary 11.6.

</div>

<div data-mb-exercise="v1-11-3">

**Exercise 11.3.** Starting at $\operatorname{Tor}^R_1(M',N)$ in Theorem 11.7, write six consecutive terms and identify the connecting homomorphism.

</div>

<div data-mb-exercise="v1-11-4">

**Exercise 11.4.** Consult the horseshoe lemma and explain why its proof uses only an abelian category with enough projectives.

</div>
