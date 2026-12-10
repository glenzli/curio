# Appendix C — Categorical Properties of Sheaves of Abelian Groups

## Purpose of this appendix

Chapters 4 and 8 use standard properties of sheaves of abelian groups. They form an abelian category, compute kernels objectwise, need sheafification for cokernels, and have a local lifting criterion for epimorphisms. We prove these properties to the extent needed in Volume I.

## C.1 The abelian category of presheaves

Let $(\mathcal C,J)$ be a site. The category of abelian-group-valued presheaves

$$
\operatorname{PSh}(\mathcal C;\mathbf{Ab})
=
\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Ab})
$$

is abelian.

Kernels, cokernels, images, and coimages are computed objectwise. For example, if $f:F\to G$, then

$$
(\ker f)(U)=\ker(F(U)\to G(U)),
$$

$$
(\operatorname{coker} f)(U)=\operatorname{coker}(F(U)\to G(U)).
$$

because finite limits and colimits in the functor category into an abelian category are computed objectwise.

## C.2 Sheafification

Let

$$
i:\operatorname{Sh}(\mathcal C;\mathbf{Ab})
\hookrightarrow
\operatorname{PSh}(\mathcal C;\mathbf{Ab})
$$

be the inclusion. Its left adjoint is sheafification,

$$
a:\operatorname{PSh}(\mathcal C;\mathbf{Ab})
\to
\operatorname{Sh}(\mathcal C;\mathbf{Ab}).
$$

so for a presheaf $F$ and a sheaf $A$ there is a natural isomorphism

$$
\operatorname{Hom}_{\operatorname{Sh}}(aF,A)
\cong
\operatorname{Hom}_{\operatorname{PSh}}(F,iA).
$$

The following result is proved in Appendix H of Volume I. We use that proof as the reference in later chapters.

**Theorem C.1.** Abelian-group-valued sheafification is exact.

**Proof.** See Theorem H.6 of Appendix H. Its proof uses the plus construction, the local vanishing criterion, and objectwise exactness of short exact sequences of presheaves. $\square$

## C.3 The sheaf category is abelian

**Theorem C.2.** The category $\operatorname{Sh}(\mathcal C;\mathbf{Ab})$ is abelian.

**Proof.** Let $f:A\to B$ be a sheaf morphism.

The kernel is computed objectwise.

$$
\ker_{\operatorname{Sh}}(f)=\ker_{\operatorname{PSh}}(f),
$$

A kernel is a limit and the sheaf condition is stable under limits.

The cokernel is the sheafification of the presheaf cokernel.

$$
\operatorname{coker}_{\operatorname{Sh}}(f)
=
a(\operatorname{coker}_{\operatorname{PSh}}(f)).
$$

The image and coimage are treated in the same way. Since presheaves form an abelian category and sheafification is exact, the natural map

$$
\operatorname{coim}(f)\to\operatorname{im}(f)
$$

is an isomorphism. Thus the sheaf category is abelian. $\square$

## C.4 Local lifts characterize epimorphisms

**Proposition C.3.** Let $f:A\to B$ be a morphism of abelian-group-valued sheaves. It is a sheaf epimorphism if and only if for every object $U$ and element $b\in B(U)$ there is a cover $\{U_i\to U\}$ such that each restriction

$$
b|_{U_i}\in B(U_i)
$$

comes from an $a_i\in A(U_i)$.

**Proof.** If $f$ is epic, its cokernel is zero. This cokernel is obtained by sheafifying the presheaf cokernel. A section vanishes after sheafification exactly when it vanishes locally. Thus the class of $b$ in the presheaf cokernel is locally zero, or equivalently $b$ comes from $A$ locally.

Conversely, if every $b$ locally comes from $A$, every local section of the presheaf cokernel vanishes on some cover, so its sheafification is zero. Thus the sheaf cokernel is zero and $f$ is epic. $\square$

## C.5 A local criterion for exactness

By Proposition C.3, a complex

$$
A\to B\to C
$$

is exact at $B$ exactly when any $b\in B(U)$ mapping to $0\in C(U)$ has a cover $\{U_i\to U\}$ with each $b|_{U_i}$ coming from $A(U_i)$.

This is the local lifting argument used in Chapters 6 and 8.

## C.6 Summary

The basic algebraic properties of condensed abelian groups are those of abelian-group-valued sheaves on the chosen site. All these results apply to

$$
\mathbf{CondAb}
=
\operatorname{Sh}(\mathbf{CHaus},J_{\operatorname{surj}};\mathbf{Ab}).
$$

## Exercises

**Exercise C.1.** Prove that the sheaf condition is preserved by arbitrary small limits.

**Exercise C.2.** Give a sheaf epimorphism that fails to be surjective on some object.

**Exercise C.3.** Use Proposition C.3 to prove again the assertion of Theorem 6.11 that evaluation on an extremally disconnected space preserves epimorphisms.
