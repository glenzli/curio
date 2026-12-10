# Appendix AH: Hörmander's $L^2$ Method and Stein Vanishing

## AH.0 Aim

Cartan's Theorem B can be proved by Runge and Cousin theorems or by solving $\bar\partial$ in $L^2$. This appendix develops the ingredients of the second proof.

1. Strictly plurisubharmonic exhaustions on Stein manifolds.
2. Hörmander's $L^2$ estimate as an input.
3. Global solvability for $\bar\partial$-closed forms.
4. Vanishing of Dolbeault cohomology.
5. Vanishing for coherent sheaves with a global finite free resolution.

Hörmander's estimate is the analytic input.

## AH.1 Stein Exhaustion

**Input theorem AH.1 (Stein exhaustion).** If $X$ is a Stein manifold, there is a smooth strictly plurisubharmonic exhaustion

$$
\rho:X\to\mathbb R
$$

whose sublevel sets

$$
X_c=\{x\in X\mid \rho(x)<c\}
$$

are relatively compact, and $X_c$ is strongly pseudoconvex for a regular value $c$.

## AH.2 Hörmander's $L^2$ Input

**Input theorem AH.2 (Hörmander's $L^2$ estimate).** Let $X$ be a complete Kähler Stein manifold and $\varphi$ a strictly plurisubharmonic weight. If

$$
\alpha\in L^2_{(0,q)}(X,E,\varphi),\qquad q>0,
$$

satisfies

$$
\bar\partial\alpha=0,
$$

and curvature positivity gives the estimate constant $C_q$, then there exists

$$
u\in L^2_{(0,q-1)}(X,E,\varphi)
$$

such that

$$
\bar\partial u=\alpha,\qquad
\|u\|_\varphi^2\le C_q\|\alpha\|_\varphi^2.
$$

Here one can take $E$ to be the trivial vector bundle. For a vector bundle one needs Nakano positivity or can use a twisted weight.

## AH.3 From $L^2$ Solutions to Smooth Solutions

**Input theorem AH.3 (elliptic regularity).** If $\alpha$ is a smooth $(0,q)$-form and $u$ is the weighted minimum-norm solution satisfying $\bar\partial_\varphi^*u=0$,

$$
\bar\partial u=\alpha,
$$

then $u$ is smooth. The weighted Dolbeault Laplacian satisfies $\Box_\varphi u=\bar\partial_\varphi^*\alpha$, allowing elliptic regularity as in AM.8.

**Proposition AH.4 (higher $\bar\partial$ vanishing on Stein manifolds).** For a Stein manifold $X$ and $q>0$,

$$
H^q(\Gamma(X,\mathcal A^{0,\bullet}),\bar\partial)=0.
$$

**Proof.** Take a smooth $\bar\partial$-closed $(0,q)$-form $\alpha$ and the complete Kähler metric $\omega$ of AM.7. Choose the strictly plurisubharmonic exhaustion $\rho$ of AH.1, translated so that $\rho\ge0$. On each compact shell $\{k\le\rho\le k+1\}$, choose the slope of an increasing convex function $h$ sufficiently large that the Levi form of $\varphi=h(\rho)$ satisfies the curvature lower bound of AM.2. Also make $h(k)$ large enough to bound the weighted squared integral of $\alpha$ on shell $k$ by $2^{-k}$. One smooth increasing convex function can meet these lower bounds on all shells. Thus $\alpha$ is in weighted $L^2$. Solve using AH.2 and take the minimum-norm preimage. AH.3 gives smoothness, so $\alpha$ represents the zero class.

## AH.4 Cartan's Theorem B for Finite Free Sheaves

**Theorem AH.5.** If $X$ is a Stein manifold, then

$$
H^q(X,\mathcal O_X^{\oplus r})=0
\qquad(q>0).
$$

**Proof.** The Dolbeault resolution gives

$$
H^q(X,\mathcal O_X^{\oplus r})
\cong
H^q(\Gamma(X,\mathcal A^{0,\bullet})^{\oplus r},\bar\partial).
$$

and the right side vanishes by AH.4.

**Theorem AH.6 (vanishing with a global finite free resolution).** Let $X$ be a Stein manifold and suppose $\mathcal F$ has a global finite free resolution

$$
0\to\mathcal O_X^{r_m}\to\cdots\to\mathcal O_X^{r_0}\to\mathcal F\to0.
$$

Then

$$
H^q(X,\mathcal F)=0
\qquad(q>0).
$$

**Proof.** Induct on the length of the resolution. Length zero follows from AH.5. In general, take

$$
0\to\mathcal K\to\mathcal O_X^{r_0}\to\mathcal F\to0,
$$

where $\mathcal K$ has a shorter finite free resolution. The long exact sequence and the induction hypothesis give $H^q(X,\mathcal F)=0$ for $q>0$.

## AH.5 Scope for General Coherent Sheaves

A general coherent sheaf on a Stein space need not come with a global finite free resolution in these lectures. The full proof of Cartan's Theorem B combines Oka coherence, Cartan's Theorem A, and gluing local resolutions with the Runge–Cousin or the $\bar\partial$ method.

In this appendix the analytic $\bar\partial$ input gives vanishing for free sheaves, and a global finite free resolution propagates that vanishing to a coherent sheaf. The general coherent case needs the fuller Oka–Cartan theory.

## Exercises

1. Use AH.4 to prove $H^1(\mathbb C,\mathcal O)=0$.
2. Write the part of the long exact sequence used by AH.6 to prove positive-degree vanishing when the resolution has length one.
3. Explain why the $L^2$ solution needs elliptic regularity before it gives a sheaf cohomology conclusion.
4. Compare the strength of AH.6 with Cartan's Theorem B.
