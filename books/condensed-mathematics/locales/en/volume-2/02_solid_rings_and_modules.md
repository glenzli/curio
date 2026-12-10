# Chapter 2. Solid Rings and Solid Modules

The reflective subcategory from Chapter 1 can support algebra only if there is a suitable multiplication. The ordinary derived tensor product $M\otimes^L_{\mathbb Z}N$ can leave the solid subcategory. A candidate product must therefore first tensor in $D(\mathbf{CondAb})$ and then apply $L^\square$. The nonformal step is to show that the kernel of the localization is a tensor ideal. Associativity, symmetry, and the unit can then descend from the ambient category.

We use solidification from Chapter 1 and the condensed tensor product, derived tensor product, and free solid objects from Volume I, Chapters 9–13. Scholze's monoidal localization theorem and the multiplication formula for free objects are external inputs. The definitions and type checks for solid rings, solid modules, and the relative solid tensor product are then formal consequences. The $p$-adic integers and finitely generated algebras illustrate how this reflection differs from ordinary completion.

## 2.1 The Solid Tensor Product

Let $M,N\in D_{\square}(\mathbb Z)$.

**Definition 2.1.** The derived solid tensor product is defined by

$$
M\otimes_{\mathbb Z}^{L,\square}N
=
L^\square(M\otimes_{\mathbb Z}^{L}N).
$$

The right-hand side first takes the ordinary derived tensor product in $D(\mathbf{CondAb})$ and then applies derived solidification.

**Input Theorem 2.2 (Scholze).** The category $D_{\square}(\mathbb Z)$ is closed symmetric monoidal under $\otimes_{\mathbb Z}^{L,\square}$, with unit $\mathbb Z^\square$.

**Proof idea.** If $L^\square f$ is an equivalence, the solidification of $K=\operatorname{cofib}(f)$ is zero. By the tensor-ideal property in S26, Theorem 6.2, the solidification of $K\otimes_{\mathbb Z}^LY$ is zero as well. Thus tensoring by $Y$ and then solidifying still inverts $f$. One can replace either factor this way, so the associativity and symmetry constraints of the ambient tensor product descend. The same input compares the tensor product $(M\otimes_{\mathbb Z}N)^\square$ on the solid heart with its derived functor.

## 2.2 A Multiplication Formula for Free Solid Objects

**Input Theorem 2.3 (Scholze).** If $S,T$ are profinite sets, then

$$
\mathbb Z^\square[S]\otimes_{\mathbb Z}^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

In particular, if

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z},
\qquad
\mathbb Z^\square[T]\cong\prod_J\underline{\mathbb Z},
$$

then

$$
\left(\prod_I\underline{\mathbb Z}\right)
\otimes_{\mathbb Z}^{L,\square}
\left(\prod_J\underline{\mathbb Z}\right)
\simeq
\prod_{I\times J}\underline{\mathbb Z}.
$$

On finite quotients, this comparison sends the two measures to their exterior product. The weight at a pair of points is the product of their two weights. Passing to a coarser finite quotient sums over the fibers, which agrees with multiplying first and then summing in both directions. This gives a natural exterior product map. Theorem 2.3 identifies the effect of this map on the solid tensor product. The identity matrix in Exercise 2.3 provides a direct test of the coordinate map for the ordinary tensor product.

## 2.3 Solid Rings

**Definition 2.4.** An ordinary solid ring is a commutative ring object in the heart $\mathbf{Solid}$. Its data and axioms are as follows.

1. A solid abelian group $R$.
2. Multiplication
   $$
   R\otimes^\square R\to R.
   $$
3. A unit
   $$
   \mathbb Z^\square\to R.
   $$
4. The associativity, commutativity, and unit laws.

## 2.4 Solid Modules

**Definition 2.5.** If $R$ is an ordinary solid ring, an ordinary solid $R$-module is an $R$-module object in $\mathbf{Solid}$. The category is denoted by

$$
R\text{-}\mathbf{Mod}_{\square}.
$$

In the stable category, for a commutative algebra object $B\in D_\square(\mathbb Z)$, write

$$
D_{\square}(B)=\operatorname{Mod}_{B}\bigl(D_\square(\mathbb Z)\bigr).
$$

**Proposition 2.6.** For a commutative algebra object $B\in D_\square(\mathbb Z)$, the category $D_\square(B)$ is presentable and stable, with relative derived solid tensor product

$$
-\otimes_B^{L,\square}-.
$$

**Proof.** By Theorems 1.5 and 2.2 and Appendix V, Theorem V.9, the base category is presentable and stable, and the tensor product preserves colimits separately. Presentability and the relative symmetric monoidal tensor product follow from the general construction of module categories. The finite limits and colimits of modules are computed in the base category, so the module category is stable. The relative tensor product preserves colimits separately. The adjoint functor theorem therefore gives the closed structure. [Higher Algebra, Corollary 4.2.3.7 and Theorem 4.5.2.1](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 2.5 Examples

**Example 2.7.** The initial solid ring is $\mathbb Z^\square$. Its $\mathbb Z^\square$-modules are solid abelian groups.

**Example 2.8 (Two operations on the integers).** Solidification fixes $\underline{\mathbb Z}$, since $\mathbb Z^\square[\ast]=\underline{\mathbb Z}$ is already solid. For a prime $p$, the $p$-adic completion instead gives

$$
\underline{\mathbb Z_p}\cong
\varprojlim_{m\ge1}\underline{\mathbb Z/p^m\mathbb Z}.
$$

Condensation preserves inverse limits objectwise on test spaces. The category $\mathbf{Solid}$ is closed under cokernels and limits in condensed abelian groups, so each $\underline{\mathbb Z/p^m\mathbb Z}$ and their inverse limit are solid. At the point, $\underline{\mathbb Z}$ is countable, whereas the value of $\underline{\mathbb Z_p}$ contains every $p$-adic expansion with digits in $0,1$. The two objects cannot be isomorphic.
[S26 Theorem 5.8(i)](https://arxiv.org/abs/2605.03658v1)

**Example 2.9.** For a finitely generated $\mathbb Z$-algebra $A$, the construction of Volume I

$$
A^\square[S]=\varprojlim_iA[S_i]
$$

gives measures over $\underline A$. In Chapter 6 we denote the corresponding analytic ring by $A^\square=(A,A)^\square$ and consider measure objects for the same base ring with other bounded subrings $A^+$.

**Example 2.10 (Tensor product of $p$-adic and $\ell$-adic integers).** Take distinct primes $p,\ell$. Example 2.8 gives two solid objects $\underline{\mathbb Z_p}$ and $\underline{\mathbb Z_\ell}$. At the point the ordinary derived tensor product has degree-zero cohomology $\mathbb Z_p\otimes_{\mathbb Z}\mathbb Z_\ell$. The covering sieve on the point contains the identity, so sheafification of the tensor product presheaf preserves this section value. The pure tensor $1\otimes1$ rationalizes to the pure tensor of two nonzero vectors and is therefore nonzero.

For the same pair of objects, S26, Example 6.4, gives
$$
\underline{\mathbb Z_p}\otimes_{\mathbb Z}^{L,\square}\underline{\mathbb Z_\ell}
\simeq0.
$$
Give $\mathbb Z[[U]]$ the coefficientwise product topology as a condensed ring. Evaluation $\sum_n a_n U^n\mapsto\sum_n a_n p^n$ is continuous because evaluation modulo $p^k$ uses only the first $k$ coefficients. The $p$-adic digit expansion gives a continuous section on the underlying sets. When the evaluation vanishes, set $b_n=-\sum_{j=0}^n a_jp^j/p^{n+1}$. The numerator is divisible by $p^{n+1}$, so the coefficientwise calculation gives $\sum a_nU^n=(U-p)\sum b_n U^n$. Each $b_n$ uses only finitely many input coefficients. The identification of the kernel thus respects the topology. Multiplication by $U-p$ is injective because the leading nonzero coefficient of a series is multiplied by $-p$. The continuous section makes evaluation a condensed epimorphism. The cofiber is consequently $\underline{\mathbb Z_p}$ concentrated in degree zero. Apply the same calculation to $V-\ell$.

The product formula identifies the solid tensor product of the power series rings with $R=\mathbb Z[[U,V]]$. Tensor products commute with cofibers, so the desired object is computed by tensoring the two-term complexes $[R\xrightarrow{U-p}R]$ and $[R\xrightarrow{V-\ell}R]$. In each two-term complex, the identity map from the target term back to the source term gives a null-homotopy of multiplication. Hence multiplication by $U-p$ and by $V-\ell$ is null-homotopic on the tensor product complex. By Bézout's identity an integral linear combination has constant term $1$, so this combination is a unit in $R$. The identity is null-homotopic, and the complex is zero. [Scholze's lectures, Example 6.4](https://arxiv.org/abs/2605.03658v1)

The first three sections use specified measure objects with integer coefficients. Chapter 3 allows the base ring and measures to vary together and gives the axiom needed for the derived tensor product to descend.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-2)

<div data-mb-exercise="v2-2-1">

**Exercise 2.1.** Prove that for finite discrete $S,T$, Theorem 2.3 reduces to the ordinary tensor product formula for free abelian groups.

</div>

<div data-mb-exercise="v2-2-2">

**Exercise 2.2.** Write the associativity square in the definition of an ordinary solid ring.

</div>

<div data-mb-exercise="v2-2-3">

**Exercise 2.3.** Take $I=J=\mathbb N$. Prove that the coordinate map
$\left(\prod_I\mathbb Z\right)\otimes_{\mathbb Z}\left(\prod_J\mathbb Z\right)
\to\prod_{I\times J}\mathbb Z$ does not have the infinite identity matrix in its image.

</div>

<div data-mb-exercise="v2-2-4">

**Exercise 2.4.** Compare the universal properties of $p$-adic completion and solidification.

</div>
