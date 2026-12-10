# Chapter 10 — Condensed Modules

Given a condensed $R$-module $M$ and a section $m\in M(S)$, how can we use $m$ as a generator? Extend scalars in the free condensed abelian group of Chapter 7 to get $R[\underline S]$, representing $M\mapsto M(S)$. When $S$ is extremally disconnected, this free module is projective. We can then use such modules to cover kernels successively.

## 10.1 Definition of condensed modules

Let $R$ be a condensed ring.

**Definition 10.1.** A condensed $R$-module is a condensed abelian group $M$ with an action morphism

$$
\alpha:R\otimes M\to M,
$$

satisfying the usual associativity and unit laws.

$$
(rs)m=r(sm),\qquad 1m=m.
$$

The category of condensed $R$-modules is denoted by

$$
\mathbf{Mod}_R(\mathbf{CondAb})
$$

or, for short, by

$$
\mathbf{CondMod}_R.
$$

**Remark 10.2.** By Proposition 9.4, the action amounts to an $R(S)$-module structure for each $S$, with restrictions along $S'\to S$ satisfying $(rm)|_{S'}=r|_{S'}\,m|_{S'}$. The underlying abelian group satisfies the sheaf condition. Exactness, including the calculation of kernels and cokernels that it uses, can be checked on the underlying condensed abelian groups. [Construction of the module category in Appendix H](H_exact_sheafification_and_derived_tools.md#h4-sheaves-of-modules-and-projective-and-flat-resolutions)

## 10.2 Examples from topological modules

**Definition 10.3.** Let $R$ be a topological ring and $M$ a topological $R$-module, meaning that $M$ is a topological abelian group and the action

$$
R\times M\to M
$$

is continuous. Define

$$
\underline M(S)=\operatorname{Cont}(S,M).
$$

**Proposition 10.4.** The object $\underline M$ is a condensed $\underline R$-module.

**Proof.** Chapter 4 gives the condensed abelian group $\underline M$ and Chapter 9 gives the condensed ring $\underline R$. The action is defined pointwise.

$$
(\rho\cdot m)(s)=\rho(s)m(s),
$$

Here $\rho:S\to R$ and $m:S\to M$ are continuous. Continuity of the original action $R\times M\to M$ implies continuity of the composite

$$
S\xrightarrow{(\rho,m)}R\times M\to M
$$

Precomposition is compatible with this pointwise action. Thus it gives a natural biadditive map inducing the action morphism. The module axioms hold pointwise. $\square$

## 10.3 Free condensed $R$-modules

Let $X\in\mathbf{CondSet}$ and define

$$
R[X]=R\otimes \mathbb Z[X].
$$

where $\mathbb Z[X]$ is the free condensed abelian group of Chapter 7. The action is given by $r'\otimes(r\otimes x)\mapsto(r'r)\otimes x$. The multiadditive universal property from Proposition 9.4 and Theorem 9.8 makes this formula well-defined in the sheaf category. The axioms of $R$ give associativity and the unit law.

**Proposition 10.5.** The object $R[X]$ is the free condensed $R$-module on $X$. For every $M\in\mathbf{CondMod}_R$ there is a natural bijection

$$
\operatorname{Hom}_{\mathbf{CondMod}_R}(R[X],M)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(M)),
$$

where $U$ forgets to condensed sets.

**Proof.** Use two adjunctions. First, extension of scalars

$$
R\otimes -:\mathbf{CondAb}\to\mathbf{CondMod}_R
$$

is left adjoint to the forgetful functor $\mathbf{CondMod}_R\to\mathbf{CondAb}$. Explicitly, $g:L\to U_{\mathbf{Ab}}(M)$ defines a linear morphism $R\otimes L\to M$ by $r\otimes x\mapsto r\,g(x)$. Conversely, a linear morphism determines the images of $1\otimes x$. By $R$-linearity these constructions are inverse, so

$$
\operatorname{Hom}_{\mathbf{CondMod}_R}(R\otimes \mathbb Z[X],M)
\cong
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],U_{\mathbf{Ab}}(M)).
$$

Proposition 7.2 of Chapter 7 then gives

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],U_{\mathbf{Ab}}(M))
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(M)).
$$

This proves the adjunction. $\square$

## 10.4 Free modules on representables

Taking $X=\underline S$ gives

$$
R[\underline S]=R\otimes \mathbb Z[\underline S].
$$

**Proposition 10.6.** For every $M\in\mathbf{CondMod}_R$, there is a natural isomorphism

$$
\operatorname{Hom}_{\mathbf{CondMod}_R}(R[\underline S],M)
\cong
M(S).
$$

**Proof.** Proposition 10.5 and the Yoneda lemma give

$$
\operatorname{Hom}_{\mathbf{CondMod}_R}(R[\underline S],M)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(\underline S,U(M))
\cong
M(S).
$$

the asserted isomorphism. $\square$

## 10.5 Projective modules from extremally disconnected spaces

**Theorem 10.7.** If $E$ is extremally disconnected compact Hausdorff, then

$$
R[\underline E]
$$

is projective in $\mathbf{CondMod}_R$.

**Proof.** By Proposition 10.6,

$$
\operatorname{Hom}_{\mathbf{CondMod}_R}(R[\underline E],-)
\cong
(-)(E).
$$

Short exact sequences of condensed $R$-modules are detected on the underlying condensed abelian groups. Theorem 6.11 gives exactness of evaluation on extremally disconnected $E$. Hence the Hom functor is exact and $R[\underline E]$ is projective. $\square$

## 10.6 Enough projective modules

**Theorem 10.8.** The category $\mathbf{CondMod}_R$ has enough projectives. More precisely, for each $M\in\mathbf{CondMod}_R$ there is an epimorphism

$$
\bigoplus_\alpha R[\underline{E_\alpha}]
\to M,
$$

where the $E_\alpha$ are extremally disconnected compact Hausdorff spaces.

**Proof.** As in Theorem 7.7, take the direct sum over pairs $(E,m)$ with $E$ ranging over representatives of extremally disconnected compact Hausdorff spaces and $m\in M(E)$. Proposition 10.6 associates to each $m$ a morphism

$$
R[\underline E]\to M.
$$

Their sum gives $\Phi$. For any $S$ and $x\in M(S)$ take an extremally disconnected cover $E\to S$. The restriction $x|_E\in M(E)$ is the image of a generator. Thus $\Phi$ is locally surjective as a sheaf map and hence epic. Its domain is a direct sum of projective objects and remains projective. $\square$

## 10.7 Relative tensor products

For $M,N\in\mathbf{CondMod}_R$, define the relative tensor product

$$
M\otimes_R N
$$

as the coequalizer in $\mathbf{CondAb}$.

$$
M\otimes R\otimes N
\rightrightarrows
M\otimes N
\to
M\otimes_R N.
$$

The two arrows send $m\otimes r\otimes n$ to $(rm)\otimes n$ and $m\otimes(rn)$, respectively. For any condensed abelian group $P$, a morphism from this coequalizer to $P$ amounts to a natural biadditive map $b:M\times N\to P$ with $b(rm,n)=b(m,rn)$. The ordinary objectwise relative tensor product $M(S)\otimes_{R(S)}N(S)$ also represents this balanced condition. Sheafifying its presheaf gives the same universal property, hence the displayed coequalizer. Commutativity makes $r(m\otimes n)=(rm)\otimes n=m\otimes(rn)$ a compatible $R(S)$-action on the objectwise relative tensor products. After sheafification this gives the condensed $R$-module structure. Requiring a map to an $R$-module $P$ to be $R$-linear amounts to requiring $b(rm,n)=r b(m,n)$. [The bilinear universal property](E_sheaf_modules_and_internal_hom.md#e3-tensor-products) · [Sheafification of modules](H_exact_sheafification_and_derived_tools.md#h4-sheaves-of-modules-and-projective-and-flat-resolutions)

**Remark 10.9.** The relative tensor product in general requires sheafifying the objectwise construction, or equivalently taking the coequalizer in the sheaf category.

## 10.8 Free modules and test spaces

An internal action gives a condensed $R$-module. Topological $R$-modules give examples through their continuous families. The adjunction calculation

$$
\operatorname{Hom}_R(R[\underline S],M)\cong M(S)
$$

relates the free module to evaluation on the test space. When $S$ is extremally disconnected, the right-hand side is exact and the free module is projective. Extremally disconnected covers give enough projectives. The coequalizer in the sheaf category gives the relative tensor product. With the domain, codomain, and projective resolutions for $-\otimes_RN$ now specified, the next chapter takes its left derived functor.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-10)

<div data-mb-exercise="v1-10-1">

**Exercise 10.1.** Write the commuting diagrams for associativity and the unit law in the definition of a condensed $R$-module.

</div>

<div data-mb-exercise="v1-10-2">

**Exercise 10.2.** Let $R$ be a discrete ring, $M$ a discrete $R$-module, and $S$ a finite discrete space. Prove

$$
\underline M(S)\cong M^S
$$

as $\underline R(S)$-modules.

</div>

<div data-mb-exercise="v1-10-3">

**Exercise 10.3.** Prove that the isomorphism of Proposition 10.6 is natural in $M$.

</div>

<div data-mb-exercise="v1-10-4">

**Exercise 10.4.** Prove that $\Phi$ in Theorem 10.8 is a sheaf epimorphism.

</div>

<div data-mb-exercise="v1-10-5">

**Exercise 10.5.** Write out the universal property of the relative tensor product $M\otimes_R N$.

</div>
