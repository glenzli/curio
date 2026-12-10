# Chapter 8: Pushforward with Compact Support, Base Change, and Duality

A nonzero constant section on a punctured disk can be pushed along the open immersion to a neighborhood of the origin. Under extension by zero, the stalk at the origin is instead zero. This calculation distinguishes $f_*$ from $f_!$. For a proper structure map, the two pushforwards agree, so ordinary and compactly supported global sections give two ways to view the Serre trace. The adjunctions and projection formula express the relationship. We also specify the category in which Clausen–Scholze construct these functors.

## 8.1 Types of the Six Operations

For a suitable map of analytic or condensed ringed spaces $f:X\to Y$, suppose we have stable closed symmetric monoidal categories $\mathcal D(X)$ and $\mathcal D(Y)$. The types of the six operations are

$$
f^*: \mathcal D(Y)\to\mathcal D(X),
\qquad
f_*: \mathcal D(X)\to\mathcal D(Y),
$$

$$
f_!: \mathcal D(X)\to\mathcal D(Y),
\qquad
f^!: \mathcal D(Y)\to\mathcal D(X),
$$

together with the operations internal to each $\mathcal D(X)$,

$$
-\otimes_X-,
\qquad
R\mathcal Hom_X(-,-).
$$

The adjunctions are

$$
f^*\dashv f_*,
\qquad
f_!\dashv f^!,
\qquad
A\otimes_X-\dashv R\mathcal Hom_X(A,-).
$$

The first pair consists of pullback and ordinary pushforward. The second consists of pushforward with support and exceptional pullback. For the internal Hom calculation we also assume the projection formula for compactly supported pushforward.

$$
f_!(F\otimes_X f^*G)
\simeq
f_!F\otimes_YG.
$$

Volume II records the $f_!$ input in a specific affine finite-type setting. Chapter 5 proves the internal Hom equivalence conditional on the adjunctions and the projection formula. Section 8.4 states the external theorem for complex analytic spaces used here.

## 8.2 Worked Example: Two Pushforwards along an Open Immersion

In the classical category of sheaves of complex vector spaces, let

$$
j:\mathbb C^\times\hookrightarrow\mathbb C
$$

be the open immersion and let $\underline{\mathbb C}_U$ be the classical sheaf of locally constant functions on $U=\mathbb C^\times$. Compute the stalk at the origin.

For extension by zero,

$$
(j_!\underline{\mathbb C}_U)_0=0,
$$

A section of the extension by zero must vanish on some neighborhood of each boundary point. On a small disk centered at the origin, a nonzero constant function on its punctured part never vanishes, so it cannot represent a section of the extension by zero at the origin. For ordinary pushforward,

$$
(j_*\underline{\mathbb C}_U)_0
=
\varinjlim_{0\in V}
\Gamma(V\cap\mathbb C^\times,\underline{\mathbb C}_U).
$$

Take a sufficiently small connected disk $V$. The punctured disk $V\setminus\{0\}$ is still connected, so the global sections of its constant sheaf are $\mathbb C$. Restrictions preserve constants, giving

$$
(j_*\underline{\mathbb C}_U)_0\cong\mathbb C.
$$

Consequently the natural transformation

$$
j_!\underline{\mathbb C}_U
\longrightarrow
j_*\underline{\mathbb C}_U
$$

is $0\to\mathbb C$ on the stalk at the origin. On the open set $U$, both pushforwards retain the original sections. This computes ordinary pushforward of classical sheaves, the degree-zero cohomology of derived pushforward.

In the classical six-functor formalism an open immersion also satisfies $j^!\simeq j^*$. If $i:\{0\}\hookrightarrow\mathbb C$, check the recollement triangle

$$
j_!j^*F\longrightarrow F\longrightarrow i_*i^*F\longrightarrow j_!j^*F[1]
$$

on stalks. On $U$ the first arrow is the identity and the third term is zero. At $0$ the first term is zero and the second arrow is the identity. To use such a triangle in the analytic module category, one also needs the gluing theorem for the corresponding open and closed pullbacks and pushforwards. External Input Theorem 8.3 gives the compactly supported pushforward for open immersions in that category.

## 8.3 Proper Maps and Duality

The six-functor formalism comes with a comparison transformation

$$
f_!\longrightarrow f_*.
$$

For proper $f$, the comparison in the complex analytic category of Clausen–Scholze is an isomorphism by External Input Theorem 8.3 below. Substituting this isomorphism into the calculation with adjunctions and the projection formula in Proposition 5.7 gives the internal Hom form of duality.

**Proposition 8.1.** Suppose $f$ is proper, $f_!\simeq f_*$, and the projection formula holds. Then

$$
f_*R\mathcal Hom_X(F,f^!G)
\simeq
R\mathcal Hom_Y(f_*F,G).
$$

**Proof.** Proposition 5.7 proves from the two adjunctions and the projection formula that

$$
f_*R\mathcal Hom_X(F,f^!G)
\simeq
R\mathcal Hom_Y(f_!F,G).
$$

Substitute the proper comparison isomorphism $f_!F\simeq f_*F$.

If $Y=*$ and $X$ is a compact complex manifold of dimension $n$, the smooth duality input identifies $f^!\mathbf1$ with $\omega_X[n]$. Substituting gives the Serre formula in the analytic category. To recover the classical formula of Chapter 5, also use the comparison between coherent realization and the dualizing object.
[Coherent duality in Chapter 5](05_serre_duality.md#54-the-trace-as-the-counit-of-an-adjunction)

## 8.4 Composition, Base Change, and Mates

For $X\xrightarrow{f}Y\xrightarrow{g}Z$, compactly supported pushforward is expected to have a coherent composition equivalence

$$
(g\circ f)_!\simeq g_!f_!.
$$

**Proposition 8.2.** If the displayed equivalence holds and all three right adjoints exist, then

$$
(g\circ f)^!\simeq f^!g^!.
$$

**Proof.** For $A\in\mathcal D(X)$ and $B\in\mathcal D(Z)$,

$$
\begin{aligned}
\operatorname{Map}(g_!f_!A,B)
&\simeq\operatorname{Map}(f_!A,g^!B)\\
&\simeq\operatorname{Map}(A,f^!g^!B).
\end{aligned}
$$

Thus $f^!g^!$ is right adjoint to $g_!f_!\simeq(g\circ f)_!$. Right adjoints are unique up to natural isomorphism.

For a Cartesian square

$$
\begin{matrix}
X'&\xrightarrow{g'}&X\\
\downarrow f'&&\downarrow f\\
Y'&\xrightarrow{g}&Y
\end{matrix}
$$

the base-change transformation for compactly supported pushforward is

$$
g^*f_!\longrightarrow f'_!g'^*.
$$

**External input theorem 8.3 (Clausen–Scholze compactly supported pushforward).** In the category of Hausdorff complex analytic spaces of Clausen–Scholze, every map $f:X\to Y$ has a colimit-preserving $f_!:C_X\to C_Y$, where $C_X$ is the derived category of liquid quasi-coherent sheaves. The functor $f_!$ is characterized by agreeing with $f_*$ on compactly supported objects. It satisfies the projection formula, composition, and base change for the Cartesian square above. If $\operatorname{Supp}(F)\to Y$ is proper, the comparison $f_!F\to f_*F$ is an equivalence. For open immersions, $f_!$ is also left adjoint to $f^*$. In presentable categories with an appropriate fixed cardinal bound, the adjoint functor theorem supplies $f^!$. The displayed square is a pullback in the source category of complex analytic spaces.
[CS26, Theorem 12.15 and Lecture XIII](https://arxiv.org/pdf/2605.11731v1#page=116)

If $f$ is proper, so is the base change $f'$. Replacing both compactly supported pushforwards by ordinary pushforwards gives proper base change. To use this equivalence in classical coherent subcategories, check that the functors preserve the chosen subcategories and that the source square realizes the required derived pullback.

Take the inverse equivalence $b:f'_!g'^*\xrightarrow{\sim}g^*f_!$ and its mate under the two vertical adjunctions to get

$$
g'^*f^!
\longrightarrow f'^!f'_!g'^*f^!
\xrightarrow{\,f'^!b f^!\,} f'^!g^*f_!f^!
\longrightarrow f'^!g^*.
$$

The first and last maps come from the unit and counit, respectively.

**Example 8.4 (invertibility of the base-change mate).** Let $\mathcal A=D(\mathbb C)$ and $\mathcal B=\mathcal A\times\mathcal A$. The right adjoint $R:\mathcal B\to\mathcal A$ of the diagonal functor $L:\mathcal A\to\mathcal B$ is finite direct sum. Put $f_!=g'^*=L$ and $f'_!=g^*=\operatorname{id}_{\mathcal B}$. Then $b$ can be the identity of $L$, while its mate is the counit $LR\to\operatorname{id}_{\mathcal B}$. On $(V,0)$ this is $(V,V)\to(V,0)$, whose second component $V\to0$ is not invertible when $V\ne0$. Invertibility of the base-change mate for $f^!$ therefore requires an independent hypothesis. Clausen–Scholze prove such compatibility separately for smooth maps.
[CS26, Proposition 13.1](https://arxiv.org/pdf/2605.11731v1#page=121)

## 8.5 Three Earlier Theorems in the Six-Functor Formalism

Coherent finiteness and boundedness give a perfect model for pushforward to a point. Through Proposition 8.1, Serre duality identifies

$$
R\mathcal Hom_Y(f_!F,G)
$$

with the pushforward to $Y$ of dualizing Hom on $X$. GAGA identifies $R\Gamma$ on the two sides by coherent analytification. Comparing relative traces requires comparison of pushforward, its right adjoint, and their units and counits. GRR compares the action of $f_*$ in $K$-theory and in cohomology.

## 8.6 Preservation under Pushforward and Singular Duality

The functor $f_!$ of External Input Theorem 8.3 is defined on all of $C_X$. To use it on the pseudo-coherent subcategory $D_{\mathrm{pc}}(X)$, first check whether the support $Z$ maps properly to $Y$, then check whether pushforward preserves pseudo-coherence. For proper maps without boundary, CS26 Theorems 12.15 and 12.18 give these steps, respectively. For nonproper maps a concrete research question is to find coefficient subcategories preserved by pushforward and to verify their base-change conditions.

For a smooth map, $f^!\mathbf1$ is a shift of the relative canonical bundle. For singular spaces, one can start from the classical analytic dualizing complex of Appendix AD and ask whether $f^!\mathbf1$ belongs to the image of the coherent realization and whether the comparison preserves trace. Chapter 7's Hodge-cohomological GRR compares the Todd-corrected Chern character with pushforward on compact complex manifolds. Extending the comparison to a broader relative setting requires specifying cohomology and pushforward and verifying each of the same commutation relations. See [Volume IV, Chapter 8](../volume-4/08_catalogue_and_open_problems.md) for spectrum-valued coefficients.

## 8.7 From the Boundary Stalk to the Global Formula

Return to the compact projective line and take $f:\mathbb P^1\to *$. Proper comparison gives $f_!\simeq f_*$ and smooth duality gives $f^!\mathbf 1\simeq\omega_{\mathbb P^1}[1]$. Under coherent comparison, $f_!\mathcal O_{\mathbb P^1}\simeq\mathbf1$ because only the constant sections of the structure sheaf contribute. By adjunction the counit corresponds to the identity of $f^!\mathbf1$, so it is nonzero on $H^1(\omega_{\mathbb P^1})$. Normalize the identification of the dualizing object to give $[z^{-1}dz]$ the value $1$, as in Chapter 5. This gives the trace that extracts that coefficient.
[Residue normalization in Chapter 5](05_serre_duality.md#normalizing-integration-and-residues)

## Exercises

[Solutions for this chapter](SOLUTIONS.md#chapter-8)

<div data-mb-exercise="v3-8-1">

**Exercise 8.1.** For $j:\mathbb C^\times\hookrightarrow\mathbb C$, compute the stalks $(j_!\underline{\mathbb C})_x$ and $(j_*\underline{\mathbb C})_x$ for $x\ne0$. Describe the natural transformation on every stalk.

</div>

<div data-mb-exercise="v3-8-2">

**Exercise 8.2.** Prove Proposition 8.2 using only the adjunction isomorphisms and check that the isomorphism is natural in $A,B$.

</div>

<div data-mb-exercise="v3-8-3">

**Exercise 8.3.** Suppose $f$ is proper in the Cartesian square. Rewrite $g^*f_!\simeq f'_!g'^*$ step by step as proper base change for ordinary pushforward, and identify both places where $f_!\simeq f_*$ is used.

</div>
