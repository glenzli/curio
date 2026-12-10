# Chapter 4: Examples of the solid tensor product

The tensor product of finite free groups is governed by a basis indexed by the Cartesian product. On replacing finite sets by Cantor spaces, a free solid element corresponds to compatible integer-valued measures on all finite quotients, beyond finite linear combinations of points. The external product of two such measure objects should live on $S\times T$. This is the content of the structure theorem for $\otimes^{L,\square}$. Using the ordinary tensor product instead can lose elements in infinite products and base changes.

Begin with the basis bijection for finite sets. For Cantor space, write down the finite quotients, transition maps, and compatible coefficients. Then use a sequence of rationals with no common denominator to see where the ordinary tensor product fails. The computations distinguish ordinary tensor products, derived tensor products, and solid derived tensor products. The comparison isomorphism in the infinite case is an external input from Scholze. We prove the finite case and the counterexample here.

## 4.1 Finite sets

For finite $S,T$, in the solid derived category we have

$$
\mathbb Z^\square[S]\simeq\underline{\mathbb Z[S]},
\qquad
\mathbb Z^\square[T]\simeq\underline{\mathbb Z[T]}.
$$

and hence

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\underline{\mathbb Z[S\times T]}.
$$

**Proof.** A finite set serves as its own finest finite quotient, so its measure object is a finite direct sum of copies of $\underline{\mathbb Z}$ indexed by its points. Each copy of $\underline{\mathbb Z}$ is the unit for the solid tensor product. The tensor product preserves finite direct sums, giving the following basis bijection for finite free groups.

$$
\mathbb Z[S]\otimes_{\mathbb Z}\mathbb Z[T]
\cong
\mathbb Z[S\times T],
\qquad
[s]\otimes[t]\mapsto[(s,t)].
$$

All the tensor summands are still units in degree zero, so the result is concentrated in degree zero.

## 4.2 Profinite sets

For profinite $S,T$, [External Input Theorem D.3 in Volume II](../volume-2/D_precise_input_theorem_register.md#d3-the-solid-tensor-formula-for-profinite-sets) gives

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

This is an external product of measures.

More precisely, $\mathbb Z^\square[S]$ represents solid integer-valued measures on $S$. Suppose

$$
S=\varprojlim_iS_i,\qquad T=\varprojlim_jT_j
$$

are inverse limits of finite sets. Then $S\times T=\varprojlim_{i,j}(S_i\times T_j)$ and the formulas at finite levels are compatible with the inverse limit. The deep input is that the solid tensor product has the structure needed for this profinite limit calculation. The ordinary tensor product of abelian groups does not give that result formally.

## 4.3 Worked example: External products of Cantor measures

Set

$$
S=\{0,1\}^{\mathbb N},
\qquad
S_m=\{0,1\}^m,
\qquad
S=\varprojlim_mS_m.
$$

The projection $p_m:S_{m+1}\to S_m$ forgets the last coordinate, inducing

$$
(p_m)_*:\mathbb Z[S_{m+1}]\to\mathbb Z[S_m],
\qquad
[(x,\varepsilon)]\mapsto[x].
$$

Thus a global section $\mu\in\mathbb Z^\square[S](*)$ is given by a compatible family $\mu\in\varprojlim_m\mathbb Z[S_m]$ with terms

$$
\mu_m=\sum_{x\in S_m}a_x^{(m)}[x],
$$

and compatibility condition

$$
a_x^{(m)}=a_{(x,0)}^{(m+1)}+a_{(x,1)}^{(m+1)}.
$$

This is the additivity relation for a finitely additive integer-valued measure on cylinder sets. For another element $\nu_n=\sum_{y\in S_n}b_y^{(n)}[y]$, define the external product at finite levels by

$$
\mu_m\boxtimes\nu_n
=
\sum_{(x,y)\in S_m\times S_n}
a_x^{(m)}b_y^{(n)}[(x,y)].
$$

Pushing forward in the $m$ and $n$ directions sums the coefficients according to the respective compatibility relations. The finite-level outputs therefore assemble into

$$
(\mu_m\boxtimes\nu_n)_{m,n}
\in
\varprojlim_{m,n}\mathbb Z[S_m\times S_n]
=\mathbb Z^\square[S\times S](*).
$$

The external theorem on the solid tensor product says this bilinear construction is represented by the isomorphism

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[S]
\simeq
\mathbb Z^\square[S\times S]
$$

The inputs are two compatible systems of finite-level coefficients. Take the external product at each level and check compatibility under pushforward. This gives a global section of the solid measure object on the product of Cantor spaces. Without the coefficient-summing relation, the finite-level family does not define an element of $\mathbb Z^\square[S](*)$ and there is no input for this calculation. The object-level isomorphism is stronger than this calculation of global sections and uses the external solid tensor theorem.

## 4.4 Objects given by products

Let $S,T$ be profinite spaces and choose free bases indexed by $I,J$ for $C(S,\mathbb Z)$ and $C(T,\mathbb Z)$, respectively. Then

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z},
\quad
\mathbb Z^\square[T]\cong\prod_J\underline{\mathbb Z},
$$

and in the stable category of solid modules

$$
\prod_I\underline{\mathbb Z}
\otimes^{L,\square}
\prod_J\underline{\mathbb Z}
\simeq
\prod_{I\times J}\underline{\mathbb Z}.
$$

The product decompositions of the measure objects follow from Nöbeling's theorem and [the measure-duality formula in Volume I, Appendix F](../volume-1/F_nobeling_and_solid_calculations.md). To identify the product index, consider the following map in ordinary abelian groups.

$$
C(S,\mathbb Z)\otimes_{\mathbb Z}C(T,\mathbb Z)
\longrightarrow C(S\times T,\mathbb Z),
\qquad
f\otimes g\longmapsto ((s,t)\mapsto f(s)g(t)).
$$

A continuous integer-valued function is locally constant on clopen rectangles. Cover $S\times T$ by finitely many such rectangles and refine $S$ and $T$ by the sides of the rectangles. The function then factors through a finite quotient $S_i\times T_j$. For each pair of finite quotients, the map sends the tensor of two indicator functions to the indicator function of the product point, making it an isomorphism. Take the filtered colimit in both directions and use preservation of colimits by ordinary tensor in each variable. The products of the two sets of basis functions thus give a basis of $C(S\times T,\mathbb Z)$ indexed by $I\times J$. Apply the solid tensor formula of Section 4.2 and the measure-duality decomposition for this basis to obtain the asserted product formula.

**Counterexample for the ordinary tensor product.** The natural map

$$
\left(\prod_{n\ge1}\mathbb Z\right)\otimes_{\mathbb Z}\mathbb Q
\longrightarrow
\prod_{n\ge1}\mathbb Q
$$

is not surjective. The source is the localization of $\prod_n\mathbb Z$ at the nonzero integers, so every element can be written

$$
\frac{(a_n)_n}{m}
$$

with the same denominator $m$ in every coordinate. The element

$$
\left(1,\frac12,\frac13,\frac14,\ldots\right)
$$

has no common bounded denominator and therefore lies outside the image. This shows where ordinary tensor fails to commute coordinatewise with an infinite product. The solid tensor formula corrects this failure.

## 4.5 Where the lack of a common denominator causes failure

For a finite set, the ordinary free object is already solid and has no higher Tor, so the basis calculation suffices. For Cantor space, the inverse limit over finite quotients and solidification are part of the output. Tensoring in $\mathbf{Ab}$ alone loses the sequence $(1,1/2,1/3,\ldots)$ of Section 4.4 because it has no common denominator. Thus the ordinary tensor product fails to preserve the relevant infinite product and cannot yield the isomorphism of measure objects in Section 4.3. Apply the formula to solid objects using $\otimes^{L,\square}$, with the profinite limits interpreted in the localized category. Chapter 5 generalizes this procedure of specifying the local objects and then localizing the tensor product to analytic rings.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-4)

<div data-mb-exercise="v4-4-1">

**Exercise 4.1.** Verify the tensor formula for finite sets.

</div>

<div data-mb-exercise="v4-4-2">

**Exercise 4.2.** Explain why the profinite case can be viewed as an external product of measures.

</div>

<div data-mb-exercise="v4-4-3">

**Exercise 4.3.** Use the Cantor system of Section 4.3 and assign mass $1$ to the root cylinder for each measure. The first rule splits a cylinder of mass $a$ into left and right cylinders of mass $a+1,-1$. The second splits a cylinder of mass $b$ into $0,b$. Compute the external product matrix on $S_1\times S_1$ and push it forward to $S_0\times S_1$. Explain why the first measure is not a finite Dirac combination.

</div>

<div data-mb-exercise="v4-4-4">

**Exercise 4.4.** Prove that $\left(1,\frac12,\frac13,\ldots\right)$ is outside the image of $\left(\prod_n\mathbb Z\right)\otimes\mathbb Q$.

</div>
