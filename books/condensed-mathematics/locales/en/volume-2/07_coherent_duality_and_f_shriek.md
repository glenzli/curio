# Chapter 7. $f_!$, the Projection Formula, and Coherent Duality

For a proper map, ordinary derived pushforward already carries information on the fibers to the base. For a nonproper map such as $\operatorname{Spec}\mathbb Z[T]\to\operatorname{Spec}\mathbb Z$, ordinary pushforward does not package sections escaping toward infinity along the affine line as boundary data. Condensed methods construct compactly supported pushforward in the category of solid or analytic modules

$$
f_!
$$

and incorporate boundary terms, extension of scalars, and the projection formula in one derived functor.

Chapter 2 supplies the monoidal structure for solid modules, Chapter 3 supplies analytic modules, and Chapter 6 supplies localization and descent for Huber pairs. We take Scholze's construction of $f_!$ for finite-type affine maps as an external input. We then prove the categorical consequences in presentable stable categories. If $f_!$ is accessible and preserves colimits, the adjoint functor theorem gives its right adjoint $f^!$. Compatibility with internal Hom follows formally from the projection formula. The geometric construction and these categorical consequences have different sources.

## 7.1 Background

Write the affine line as the bounded chart $|T|\le1$ of Chapter 6. To push forward from this chart to the base, first extend its analytic modules along the open immersion into the chart that allows $|T|>1$. The functor $j_!$ constructed below is left adjoint to restriction $j^*$. Its definition determines how this extension treats the added boundary.

## 7.2 The Finite-Type Affine Case

Let $A$ be a finitely generated $\mathbb Z$-algebra and put

$$
f:\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z.
$$

Following Chapter 6, denote the affine chart and the relative analytic chart, respectively, by

$$
A^\square=(A,A)^\square,
\qquad
(A,A_{\mathbb Z}^+)^\square.
$$

**Input Theorem 7.1 (Scholze).** Let $j$ be
$\operatorname{Spa}(A,A)\to\operatorname{Spa}(A,A_{\mathbb Z}^+)$.
The functor $j^*$ restricts from the larger chart to the smaller one. Chapter 6 gives its fully faithful right adjoint $j_*$, the forgetful functor. This input constructs a second fully faithful functor $j_!$ out of the smaller chart, satisfying $j_!\dashv j^*\dashv j_*$. Composing with forgetting to the base along $j_!$ gives

$$
f_!:D(A^\square)\xrightarrow{j_!}
D((A,A_{\mathbb Z}^+)^\square)\longrightarrow D(\mathbb Z^\square).
$$

It is exact and preserves direct sums and compact objects. It satisfies the projection formula

$$
f_!\left((M\otimes_{\mathbb Z^\square}^LA^\square)
\otimes_{A^\square}^LN\right)
\simeq
M\otimes_{\mathbb Z^\square}^Lf_!N.
$$

Here $M\in D(\mathbb Z^\square)$ and $N\in D(A^\square)$. The right adjoint $f^!:D(\mathbb Z^\square)\to D(A^\square)$ preserves direct sums and satisfies $f^!M\simeq f^*M\otimes_{A^\square}^L f^!\mathbb Z$. The sources are S26, Theorems 8.1–8.2, and Proposition 9.6 for the geometric open immersion. For a general finite-type affine base $\operatorname{Spec}R$, Theorem 8.13 of the original lectures gives compactness preservation and this tensor formula for $f^!$ under the finite Tor-dimension hypothesis.

## 7.3 The Boundary Term

For $A=\mathbb Z[T]$, the map

$$
\mathbb A^1_{\mathbb Z}\to\operatorname{Spec}\mathbb Z
$$

is nonproper. Compactly supported pushforward records the boundary at infinity.

Chapter 6 identifies the open immersion $j$ with $U(T/1)$ in the relative chart. The coordinate ring on the open remains $\mathbb Z[T]$, and the bounded subring changes from $\mathbb Z$ to $\mathbb Z[T]$. The functor $f_!$ first extends analytic modules along $j_!$ to the chart with boundary and then pushes forward along the map from the relative chart to the base. S26, Lecture VIII, constructs $j_!$.

**Example 7.3 (The boundary term for the affine line).** For $A=\mathbb Z[T]$, let $A_\infty=\mathbb Z((T^{-1}))$ and regard it as a Laurent series ring with the condensed structure of S26, Lecture VIII. Taking one factor in S26, Observation 8.12, gives

$$
j_! A\simeq\operatorname{fib}(A\longrightarrow A_\infty)
\qquad\text{in }D((A,\mathbb Z)^\square).
$$

The arrow includes polynomials into Laurent series. Place both objects in degree zero. After forgetting to the base, the fiber is computed by the two-term complex $A\to A_\infty$ in degrees $0,1$. Thus

$$
0\longrightarrow H^0(f_!A)\longrightarrow A\longrightarrow A_\infty
\longrightarrow H^1(f_!A)\longrightarrow0.
$$

The middle arrow is injective, so $f_!A\simeq(A_\infty/A)[-1]$. The quotient is taken in condensed abelian groups. The usual affine pushforward gives the global sections $\mathbb Z[T]$ in degree zero.

## 7.4 The Projection Formula

The projection formula expresses compatibility of $f_!$ with tensor products. Let

$$
M\in D(\mathbb Z^\square),
\qquad
N\in D(A^\square).
$$

Then

$$
f_!(f^*M\otimes_{A^\square}^LN)
\simeq
M\otimes_{\mathbb Z^\square}^Lf_!N,
$$

where

$$
f^*M=M\otimes_{\mathbb Z^\square}^LA^\square.
$$

This formula is the main technical condition for coherent duality.

## 7.5 The Right Adjoint $f^!$

Exactness and preservation of direct sums in Input Theorem 7.1 imply that $f_!$ preserves colimits. The adjoint functor theorem for presentable categories also gives the right adjoint

$$
f^!.
$$

**Proposition 7.2.** If $f_!$ is an accessible colimit-preserving functor between presentable stable categories, then $f_!$ has a right adjoint.

**Proof.** Apply the adjoint functor theorem for presentable categories, in Appendix F, Corollary F.3. In triangulated language, one can use the Brown representability version in Appendix F, Theorem F.5. ∎

Appendix F also proves that if the projection formula holds, the right adjoint $f^!$ and internal Hom satisfy

$$
f^!\mathcal Hom(M,Y)
\simeq
\mathcal Hom(f^*M,f^!Y).
$$

The derivation in Appendix F uses the closed tensor structure, adjunction, and the projection formula. Theorem 7.1 also gives the following for the affine maps here.
$f^!M\simeq f^*M\otimes_{A^\square}^Lf^!\mathbb Z$.

## 7.6 The Setting for Coherent Duality

Let $\mathbf1_Y$ be the tensor unit in the base category, and write $\omega_f=f^!\mathbf1_Y$. The counit at $\mathbf1_Y$ gives the trace $f_!\omega_f\to\mathbf1_Y$. Where the proper comparison $f_!\simeq f_*$ holds, it also gives $f_*\omega_f\to\mathbf1_Y$. Chapter 8 uses a relative duality theorem to identify $\omega_f$ for a compact complex manifold mapping to a point. The same adjunction then gives the Serre pairing.

## 7.7 From Compactly Supported Pushforward to Its Dual Right Adjoint

The external input supplies $f_!$ for nonproper maps and the projection formula. The adjoint functor theorem for presentable categories gives $f_!\dashv f^!$, and the projection formula gives compatibility of $f^!$ with internal Hom. Boundary contributions enter the duality functor directly, beyond what ordinary $f_*$ records. Chapter 8 connects this formalism to the Dolbeault complex, coherent sheaves, and the categorical setting for GAGA comparison. Volume III develops the external inputs and formal consequences for the complex-geometric theorems themselves.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-7)

<div data-mb-exercise="v2-7-1">

**Exercise 7.1.** State the comparison in the proper case. Then use Example 7.3 to compare the cohomological degrees of ordinary and compactly supported pushforward for the affine line.

</div>

<div data-mb-exercise="v2-7-2">

**Exercise 7.2.** Check the type of $f^*M=M\otimes_{\mathbb Z^\square}^LA^\square$ in the projection formula.

</div>

<div data-mb-exercise="v2-7-3">

**Exercise 7.3.** Construct a point of the relative chart of Chapter 6 outside $|T|\le1$. On the point, give the unique negative-power representative of each class in the boundary quotient $\mathbb Z((T^{-1}))/\mathbb Z[T]$ of Example 7.3.

</div>

<div data-mb-exercise="v2-7-4">

**Exercise 7.4.** Consult Volume I, Appendix G, and compute $\underline{\mathbb Z/p}\otimes^{L,\square}\underline{\mathbb Z/p}$. Explain what the projection formula would miss if it used only the tensor product on the heart.

</div>
