# Appendix N. Hypotheses for Analytic Descent and Rational Localization

## N.0 Purpose

Analytic rings connect localization, measure objects, tensor products, and geometric covers. We record the theorem-level inputs needed for these operations and prove the descent and gluing consequences that the main chapters use. The analytic ring theorems of Scholze are external inputs.

## N.1 Analytic Ring Data

Let $A$ be a condensed commutative ring. The analytic structure specifies test objects and measure objects

$$
S\mapsto\mathcal M[S]
$$

with natural maps

$$
A[\underline S]\to\mathcal M[S].
$$

Write the cofiber as

$$
K_S^\mathcal M
=
\operatorname{cofib}(A[\underline S]\to\mathcal M[S]).
$$

**Definition N.1.** An object $C\in D(A)$ is $\mathcal M$-analytic if

$$
R\operatorname{Hom}_A(K_S^\mathcal M,C)\simeq0
$$

for every test object $S$.

## N.2 List of Inputs

**Input N.2 (Reflectivity).** The analytic objects form a reflective local subcategory

$$
D(A,\mathcal M)\subset D(A),
$$

The left adjoint is

$$
L_{(A,\mathcal M)}.
$$

**Input N.3 (Tensor-ideal property).** The localization kernel is a tensor ideal.

$$
N\in\ker L_{(A,\mathcal M)}
\Rightarrow
N\otimes_A^LX\in\ker L_{(A,\mathcal M)}.
$$

**Input N.4 (Rational localization).** For a rational subset $U\subset X$ of a Huber pair or affinoid datum there is an analytic ring

$$
(A_U,\mathcal M_U)
$$

and a restriction functor

$$
D(A,\mathcal M)\to D(A_U,\mathcal M_U)
$$

compatible with algebraic rational localization.

**Input N.5 (Rational Čech descent).** If $X=\bigcup_iU_i$ is a finite rational cover, the natural functor

$$
D(A,\mathcal M)
\to
\operatorname{Tot}\bigl(D(A_{U_\bullet},\mathcal M_{U_\bullet})\bigr)
$$

is an equivalence.

## N.3 Analytic Tensor Products

**Proposition N.6.** Under N.2–N.3, the category $D(A,\mathcal M)$ is stable symmetric monoidal with tensor product

$$
M\otimes^{L,\mathcal M}_AN
=
L_{(A,\mathcal M)}(M\otimes_A^LN).
$$

**Proof.** Apply the monoidal Bousfield localization criterion of Appendix K. The tensor-ideal property lets the tensor product descend to the local category. ∎

**Proposition N.7.** If $B$ is an algebra object over $A$, the relative tensor product after analytic localization satisfies

$$
L(M\otimes_B^LN)
\simeq
LM\otimes_{LB}^{L,\mathcal M}LN.
$$

**Proof.** Apply the bar-construction argument of Appendix K to analytic localization. ∎

## N.4 Gluing from Descent

**Proposition N.8 (Gluing objects).** Under N.5 an object of $D(A,\mathcal M)$ is equivalent data to the following.

1. An object $M_i$ on each $U_i$.
2. On each overlap $U_{ij}$, an equivalence
   $$
   M_i|_{U_{ij}}\simeq M_j|_{U_{ij}};
   $$
3. Coherent homotopies on triple and higher overlaps.

**Proof.** The $0$-level of the totalization records objects on the $U_i$. The $1$-level records equivalences on overlaps, and the higher levels record their coherences. By N.5, the global category is the limit of all these data. ∎

**Proposition N.9 (Descent for maps).** Under N.5 the mapping spaces satisfy

$$
\operatorname{Map}(M,N)
\simeq
\operatorname{Tot}\operatorname{Map}_{D(U_\bullet)}
(M|_{U_\bullet},N|_{U_\bullet}).
$$

**Proof.** In a limit of categories, mapping spaces between compatible objects are limits of the component mapping spaces. Apply this to the Čech diagram. For finite covers, Proposition Y.1a also expresses the limit using the finite intersections. ∎

## N.5 Scope for Huber Pairs

When the discrete Huber pair $(A,A^+)$ gives an analytic ring, we use the following consequences.

1. A rational subset induces an analytic ring localization.
2. A finite rational cover satisfies descent.
3. If restriction preserves compactness, a finite rational cover detects compactness by Proposition R.16.

Detection of coherent objects and the geometric construction of $f_!$ require their own theorems. Appendix Y proves descent for discrete Huber pairs. Chapter 7 treats $f_!$ for finite-type affine maps.

## Exercises

1. Show that the associativity constraint of N.6 comes from associativity of the ambient tensor product.
2. Write the gluing data for an object on a two-open rational cover.
3. Explain why N.9 generally requires higher totalization data.
4. Explain the difference between descent for analytic module categories over a rational cover and ordinary sheaf descent.
