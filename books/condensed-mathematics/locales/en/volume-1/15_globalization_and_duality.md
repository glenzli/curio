# Chapter 15 — An Outline of Globalization and Coherent Duality

Every prime $p$ is already invertible in the discrete field $\mathbb Q$. If we additionally require that $1/p$ be bounded, does this cut out a smaller region geometrically? A discrete Huber pair records the ordinary coordinate ring and its bounded subring together. This chapter computes the localization and uses affine $f_!$ to explain how the pair of rings enters pushforward. For example, $|p|_p<1$ for the $p$-adic valuation, so the condition $|1/p|\le1$ excludes that valuation.

## 15.1 Discrete Huber pairs

**Definition 15.1.** A discrete Huber pair is a pair

$$
(A,A^+)
$$

where $A$ is a discrete commutative ring and $A^+\subseteq A$ is a subring with the same unit, integrally closed in $A$. This means every element of $A$ integral over $A^+$ belongs to $A^+$. In the discrete topology each element of $A$ is power-bounded.

Scholze's lectures associate an analytic ring to a discrete Huber pair.

$$
(A,A^+)\mapsto (A,A^+)^\square.
$$

For a finitely generated $\mathbb Z$-algebra $A$, write $A_{\mathbb Z}^+$ for the integral closure of the image of $\mathbb Z$ in $A$. By S26 Remark 7.9, $A^\square=(A,A)^\square$ is the analytic ring of Example 14.4. The analytic ring relative to $\mathbb Z$ is $(A,A_{\mathbb Z}^+)^\square$, denoted by $(A,\mathbb Z)_\square$ in S26. In the relative structure the measure module is obtained by extending scalars on the integer-valued measures, namely $\mathbb Z^\square[S]\otimes_{\underline{\mathbb Z}}\underline A$. In the absolute structure one instead takes the inverse limit of the $A$-valued weights on finite quotients as in Example 14.4. These correspond to absolute and relative adification of $\operatorname{Spec}A$, respectively. In the separated finite-type case the absolute adification embeds as an open in the relative adification, by S26 Proposition 9.6. This allows the relative space to incorporate the nonproper boundary. For an arbitrary discrete Huber pair, the construction is the colimit over finitely generated pairs given after S26 Definition 9.1.

## 15.2 Spa and rational subsets

**Definition 15.2.** For a discrete Huber pair $(A,A^+)$, define

$$
\operatorname{Spa}(A,A^+)
$$

to be the set of equivalence classes of valuations on $A$ satisfying $|a|\le1$ for all $a\in A^+$. A valuation here is a map $|\cdot|:A\to\Gamma\cup\{0\}$, with $\Gamma$ a multiplicatively written totally ordered abelian group, such that $|0|=0$, $|1|=1$, $|ab|=|a||b|$, and $|a+b|\le\max(|a|,|b|)$. Two valuations are equivalent if they induce the same relation of comparison of sizes on $A$.

Under the discrete convention of S26, the rational subset for $f,g_1,\ldots,g_n\in A$ is

$$
U\left(\frac{g_1,\dots,g_n}{f}\right)
=
\{x\mid |f(x)|\ne0\ \text{ and for all }i,\ |g_i(x)|\le |f(x)|\}.
$$

These subsets form a basis. We allow $n=0$, in which case the only condition is $|f(x)|\ne0$. If $f$ is nilpotent, every valuation sends $f$ to zero, so the corresponding rational open is empty. For the spectral space properties, see S26 Lecture IX.

## 15.3 Localization of analytic rings

On $U=U\bigl(\frac{g_1,\ldots,g_n}{f}\bigr)$ the value of $f$ is nonzero and each $g_i/f$ is bounded. By S26 Proposition 9.3 the corresponding Huber pair is $(B,B^+)$, with $B=A[1/f]$ and $B^+$ the integral closure of $A^+[g_1/f,\ldots,g_n/f]$ in $B$. Here $A^+$ is taken via its image in $B$. For maps of analytic rings, restriction of modules, and descent on rational covers, see [Chapter 6 of Volume II](../volume-2/06_discrete_huber_pairs_and_analytic_rings.md).

**Example 15.2A.** Take $(A,A^+)=(\mathbb Q,\mathbb Z)$ and any prime $p$, and let $U=U(1/p)$ be the rational open with numerator $1$ and denominator $p$. Since $p\in A^+$ we have $|p|\le1$. The additional condition $1\le |p|$ for $U$ picks out exactly the points satisfying $|p|=1$. The trivial valuation belongs to $U$ and the $p$-adic valuation has $|p|_p=p^{-1}<1$, so $U$ is a proper open subset. After localization, $B=\mathbb Q$ and $B^+=\mathbb Z[1/p]$, since the latter is a localization of $\mathbb Z$ and is integrally closed in $\mathbb Q$. The computation changes only the bounded subring.

## 15.4 Affine finite-type $f_!$

Let $A$ be a finitely generated $\mathbb Z$-algebra and set

$$
f:\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z.
$$

**Input theorem 15.3 (Scholze).** The restriction functor $j_*:D(A^\square)\hookrightarrow D((A,A_{\mathbb Z}^+)^\square)$ of S26 Theorem 8.1 forms an adjoint chain $j_!\dashv j^*\dashv j_*$ with analytic base change $j^*$ and extension at the boundary $j_!$. The functor $j^*=-\otimes^L_{(A,A_{\mathbb Z}^+)^\square}A^\square$ goes from the relative to the absolute category, and $j_!$ and $j_*$ go the other way. The tensor products here and below with analytic-ring subscripts are the analytic derived tensors of Section 14.4. Set

$$
f_!:D(A^\square)\xrightarrow{j_!}
D((A,A_{\mathbb Z}^+)^\square)\longrightarrow D(\mathbb Z^\square),
$$

where the last arrow is restriction of scalars along the base ring map. S26 Theorem 8.2 gives the following properties.

1. The functor commutes with direct sums.
2. It preserves compact objects.
3. It satisfies the projection formula
   $$
   f_!((M\otimes_{\mathbb Z^\square}^L A^\square)\otimes_{A^\square}^L N)
   \simeq
   M\otimes_{\mathbb Z^\square}^L f_!N.
   $$
   for $M\in D(\mathbb Z^\square)$ and $N\in D(A^\square)$.
4. It has a right adjoint $f^!:D(\mathbb Z^\square)\to D(A^\square)$.

For example, let $A=\mathbb Z[T]$ and set $u=T^{-1}$. S26 Observation 8.11 describes the boundary at infinity by the Laurent series ring $A_\infty=\mathbb Z((u))=\mathbb Z[[u]][1/u]$ with its $u$-adic topology. The map $A\to A_\infty$ sends $T$ to $u^{-1}$ and is injective. The object $j_!A$ is the fiber of this map in the relative analytic derived category. Restricting along the base ring gives $f_!A$. See [Chapter 7 of Volume II](../volume-2/07_coherent_duality_and_f_shriek.md) for the calculation.

## 15.5 Coherent duality

Given $f_!\dashv f^!$, we can study the image $f^!\mathbb Z^\square$ of the unit module of the base category as a relative dualizing object. Chapter 7 of Volume II develops the affine case and its adjunction. [Chapter 5 of Volume III](../volume-3/05_serre_duality.md) discusses coherent duality in complex geometry.

## 15.6 Boundary terms in pushforward

The boundary fiber in the example lives in the relative analytic module category and uses the adjunction between the absolute and relative analytic structures. Globalizing the affine calculation requires descent over rational covers. Volume II begins with these analytic localization problems.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-15)

<div data-mb-exercise="v1-15-1">

**Exercise 15.1.** State the three basic properties of a valuation and explain the condition $|A^+|\le1$ in $\operatorname{Spa}(A,A^+)$.

</div>

<div data-mb-exercise="v1-15-2">

**Exercise 15.2.** In the same Huber pair as Example 15.2A, use $U(p/1)$. Compute the open and its corresponding bounded subring, and compare with the results for $U(1/p)$.

</div>

<div data-mb-exercise="v1-15-3">

**Exercise 15.3.** Write the fiber triangle defining $j_!A$. For $A=\mathbb Z[T]$, use the injectivity of $A\to A_\infty$ to express $j_!A$ as a shift of a cokernel.

</div>

<div data-mb-exercise="v1-15-4">

**Exercise 15.4.** In the proper case with an available comparison isomorphism $f_!\simeq f_*$, rewrite the adjunction formula for $f_!\dashv f^!$ using ordinary pushforward.

</div>
