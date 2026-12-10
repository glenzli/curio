# Chapter 13 — Solid Tensor Products

For the ordinary tensor product of two countable products of integers, a section gives at most a finite sum of rank-one matrices. The solidified tensor also contains the infinite identity matrix. Section 13.3 uses this calculation to explain why we tensor in the condensed category first and then solidify. To verify the example, consider the columns. The columns of a finite sum of rank-one matrices lie in a finite-dimensional rational subspace, whereas the columns of the identity matrix are linearly independent.

## 13.1 The completed tensor product

Let $M,N\in\mathbf{Solid}$.

**Definition 13.1.** The solid tensor product of $M$ and $N$ is

$$
M\otimes^\square N
=
(M\otimes N)^\square.
$$

where the right-hand side first tensors in $\mathbf{CondAb}$ and then solidifies.

In the derived category the derived solid tensor product is

$$
M\otimes_{\mathbb Z}^{L,\square}N
=
(M\otimes_{\mathbb Z}^{L}N)^{L\square},
$$

where $(-)^{L\square}$ is derived solidification, the left adjoint of $D(\mathbf{Solid})\hookrightarrow D(\mathbf{CondAb})$. Existence of this reflection and its comparison with ordinary solidification use S26 Theorem 5.8(ii).

**Remark 13.2.** Completion follows tensoring in this definition. An ordinary tensor product may leave the solid category, so the last step solidifies it.

## 13.2 Symmetric monoidal structure

**Input theorem 13.3 (Scholze).** The operation $\otimes^\square$ makes $\mathbf{Solid}$ a symmetric monoidal category. Its derived category $D(\mathbf{Solid})$ has the corresponding derived symmetric monoidal structure.

S26 Theorem 6.2 makes ordinary and derived solidification symmetric monoidal. The natural map

$$
(M\otimes N)^\square
\to
(M^\square\otimes N^\square)^\square
$$

is therefore an isomorphism. [Scholze, Lecture VI](https://arxiv.org/html/2605.03658v1)

## 13.3 Calculations on free solid objects

For profinite sets $S,T$, there is a natural isomorphism

$$
\mathbb Z^\square[S]\otimes^{L,\square}\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

Proposition 9.4 and the free-object universal property give $\mathbb Z[\underline S]\otimes\mathbb Z[\underline T]\cong\mathbb Z[\underline{S\times T}]$, with the generator at $(s,t)$ the tensor of the two generators. Proposition E.10 of Appendix E gives flatness of free condensed abelian groups, so this ordinary tensor formula also computes the derived tensor. Input Theorem 12.9 makes $\mathbb Z^\square[S]$ solid, and S26 Theorem 5.8(ii) makes its degree-zero complex solid. For any solid complex $C$, Definition 12.5 identifies derived Hom into $C$ from $\mathbb Z^\square[S]$ with derived Hom from $\mathbb Z[\underline S]$. The universal property of derived reflection thus identifies $\mathbb Z[\underline S]^{L\square}$ with $\mathbb Z^\square[S]$ in degree zero. Derived monoidality of Theorem 13.3 now gives the stated isomorphism.

**Input theorem 13.4 (Scholze).** At the fixed $\kappa$-level of this volume, for sets $I,J$ of cardinality less than $\kappa$,

$$
\left(\prod_I\underline{\mathbb Z}\right)
\otimes^{L,\square}
\left(\prod_J\underline{\mathbb Z}\right)
\simeq
\prod_{I\times J}\underline{\mathbb Z}.
$$

**Source.** S26 Proposition 6.3. This is a formula for derived solid tensor products and gives vanishing of higher homology on the left. It compares with the exterior product map induced naturally by the measures on finite quotients. See [Input Theorem D.3 of Volume II](../volume-2/D_precise_input_theorem_register.md) for the size and functoriality conventions used here.

**Example 13.4A (ordinary tensor products can leave the solid category).** Let $P=\prod_{n\ge1}\underline{\mathbb Z}$. Input Theorem 12.9 makes $P$ solid. The tensor of Chapter 9 tensors objectwise and then sheafifies. Any finite jointly surjective cover of a point has a nonempty member, from which choosing a point gives a refinement by the identity cover. By local representation and the local vanishing criterion in Chapter 4, sheafification does not change sections on the point, so $(P\otimes P)(*)=\mathbb Z^{\mathbb N}\otimes_{\mathbb Z}\mathbb Z^{\mathbb N}$. By derived compatibility in S26 Theorem 6.2, $(P\otimes P)^\square$ is degree-zero cohomology of $P\otimes^{L,\square}P$. Input Theorem 13.4 gives $(P\otimes P)^\square(*)\cong\mathbb Z^{\mathbb N\times\mathbb N}$. Under the unit of solidification, the $(i,j)$ entry of $a\otimes b$ is $a_i b_j$, by the two coordinate projections. Thus any element in the image is a finite sum of such matrices, whose columns span a finite-dimensional subspace in $\mathbb Q^{\mathbb N}$. The columns of the infinite identity matrix are linearly independent, so it is outside the image. The unit on sections at a point fails to be surjective, so $P\otimes P$ is not solid.

## 13.4 Solid rings and solid modules

**Definition 13.5.** A solid ring is a commutative ring object of $\mathbf{Solid}$, that is, a solid abelian group $R$ with multiplication and unit

$$
R\otimes^\square R\to R,
\qquad
\mathbb Z^\square\to R.
$$

Here $\mathbb Z^\square$ is the solidification of $\underline{\mathbb Z}$, the unit of the solid tensor structure. The isomorphism $\underline{\mathbb Z}\cong\mathbb Z[\underline *]$ and Input Theorem 12.9 identify the solidification with $\mathbb Z^\square[*]\cong\underline{\mathbb Z}$. The notation $\mathbb Z^\square$ indicates the tensor structure under consideration.

**Definition 13.6.** For a solid ring $R$, a solid $R$-module is an $R$-module object of $\mathbf{Solid}$.

This gives the category

$$
\mathbf{SolidMod}_R.
$$

For $R=\underline{\mathbb Z}^\square$, the category $\mathbf{SolidMod}_R$ is $\mathbf{Solid}$.

## 13.5 Solidification and completion

The real numbers with the usual topology form a complete topological group and $\underline{\mathbb R}(*)=\mathbb R$. Yet S26 Corollary 6.1(iii) gives $(\underline{\mathbb R})^{L\square}\simeq0$. Thus the choice of measures changes which objects participate in the tensor product. To set up a completeness condition for real analysis that retains the real numbers, the next chapter uses analytic rings to specify measures. [Scholze, Lecture VI](https://arxiv.org/html/2605.03658v1)

## 13.6 Solidification after tensoring

The solidified tensor makes the exterior product of measure objects stay in the solid category. We will retain this compatibility of tensor and reflection and replace the input of integer-valued measures by measures that depend on a coefficient ring.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-13)

<div data-mb-exercise="v1-13-1">

**Exercise 13.1.** Explain why the definition requires solidification even when $M,N$ are solid.

</div>

<div data-mb-exercise="v1-13-2">

**Exercise 13.2.** Assuming $\mathbb Z^\square[S]\otimes^{L,\square}\mathbb Z^\square[T]\simeq\mathbb Z^\square[S\times T]$, prove that for finite discrete $S,T$ this is the ordinary tensor product formula for free abelian groups.

</div>

<div data-mb-exercise="v1-13-3">

**Exercise 13.3.** Write the associativity, commutativity, and unit laws for a solid ring.

</div>
