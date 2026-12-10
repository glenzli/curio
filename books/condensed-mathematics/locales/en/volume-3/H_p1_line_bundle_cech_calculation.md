# Appendix H: Čech Cohomology of Line Bundles on $\mathbb P^1$

## H.0 Aim

We compute

$$
H^0(\mathbb P^1,\mathcal O(d)),
\qquad
H^1(\mathbb P^1,\mathcal O(d)).
$$

explicitly, term by term in the Čech complex. This is the basic example for Riemann–Roch, GAGA, and Serre duality in Volume III.

## H.1 Cover and Transition Function

Let

$$
\mathbb P^1=\operatorname{Proj}\mathbb C[X_0,X_1].
$$

and take the standard open cover

$$
U_0=\{X_0\ne0\}\cong\mathbb A^1_z,
\qquad
U_\infty=\{X_1\ne0\}\cong\mathbb A^1_w,
$$

The coordinates satisfy

$$
z=\frac{X_1}{X_0},
\qquad
w=\frac{X_0}{X_1}=z^{-1}
$$

on the overlap

$$
U_0\cap U_\infty\cong\mathbb G_m
$$

For the line bundle $\mathcal O(d)$, take the local frames

$$
e_0=X_0^d\quad\text{on }U_0,
\qquad
e_\infty=X_1^d\quad\text{on }U_\infty.
$$

For $d<0$, the negative powers denote dual powers of the local frames of $\mathcal O(1)$.

On the overlap,

$$
e_\infty=X_1^d=(zX_0)^d=z^d e_0.
$$

Thus if a section is $f_0(z)e_0$ on $U_0$ and $f_\infty(w)e_\infty$ on $U_\infty$, the gluing condition is

$$
f_0(z)=z^d f_\infty(1/z).
$$

## H.2 The Čech Complex

The cover has two opens, so the Čech complex has terms

$$
C^0=
\Gamma(U_0,\mathcal O(d))
\oplus
\Gamma(U_\infty,\mathcal O(d)),
$$

$$
C^1=
\Gamma(U_0\cap U_\infty,\mathcal O(d)),
$$

and no higher terms. Trivialize the bundle by $e_0$ on the overlap to get

$$
C^0=
\mathbb C[z]\oplus\mathbb C[w],
\qquad
C^1=
\mathbb C[z,z^{-1}].
$$

The differential

$$
\delta:C^0\to C^1
$$

is

$$
\delta(f_0(z),f_\infty(w))
=
z^d f_\infty(z^{-1})-f_0(z).
$$

Hence

$$
H^0(\mathbb P^1,\mathcal O(d))=\ker\delta,
\qquad
H^1(\mathbb P^1,\mathcal O(d))=\operatorname{coker}\delta.
$$

## H.3 Computing $H^0$

**Proposition H.3.1.** If $d\ge0$, then

$$
H^0(\mathbb P^1,\mathcal O(d))
\cong
\{ \text{polynomials } f_0(z)\in\mathbb C[z]\mid \deg f_0\le d\}.
$$

In particular,

$$
\dim_\mathbb C H^0(\mathbb P^1,\mathcal O(d))=d+1.
$$

If $d<0$, then

$$
H^0(\mathbb P^1,\mathcal O(d))=0.
$$

**Proof.** An element $(f_0,f_\infty)\in C^0$ is in $\ker\delta$ if and only if

$$
f_0(z)=z^d f_\infty(z^{-1}).
$$

First let $d\ge0$. If

$$
f_\infty(w)=\sum_{m=0}^N a_mw^m,
$$

then

$$
z^d f_\infty(z^{-1})
=
\sum_{m=0}^N a_mz^{d-m}.
$$

This is a polynomial in $z$ precisely when every exponent $d-m$ appearing is nonnegative, i.e. $m\le d$. Thus $f_0$ is a polynomial of degree at most $d$. Conversely, given

$$
f_0(z)=\sum_{k=0}^d b_kz^k,
$$

put

$$
f_\infty(w)=w^d f_0(w^{-1})
=
\sum_{k=0}^d b_kw^{d-k},
$$

This is polynomial in $w$ and satisfies the gluing condition. This gives the isomorphism.

For $d<0$, every term in $z^d f_\infty(z^{-1})$ has exponent $d-m<0$. Equality with a polynomial $f_0(z)$ forces $f_\infty=0$, and gluing also gives $f_0=0$.

## H.4 Computing $H^1$

**Proposition H.4.1.** If $d\ge-1$, then

$$
H^1(\mathbb P^1,\mathcal O(d))=0.
$$

If $d\le-2$, then

$$
H^1(\mathbb P^1,\mathcal O(d))
\cong
\bigoplus_{k=d+1}^{-1}\mathbb C\cdot z^k.
$$

In particular,

$$
\dim_\mathbb C H^1(\mathbb P^1,\mathcal O(d))=-d-1.
$$

**Proof.** Every Laurent polynomial

$$
g(z)=\sum_{k=r}^s c_kz^k
\in\mathbb C[z,z^{-1}]
$$

lies in $C^1$. Two types of terms generate the image of the differential.

1. The contribution $-f_0(z)$ gives all $z^k$ with $k\ge0$.
2. The contribution $z^d f_\infty(z^{-1})$ gives all exponents $d-m$ with $m\ge0$, i.e. all $k\le d$.

Therefore

$$
\operatorname{im}\delta
=
\left\langle z^k\mid k\ge0\right\rangle
+
\left\langle z^k\mid k\le d\right\rangle.
$$

If $d\ge-1$, then

$$
\mathbb Z=\{k\ge0\}\cup\{k\le d\},
$$

because the two parts already cover the integers at $d=-1$. Hence every Laurent monomial is in $\operatorname{im}\delta$, giving $H^1=0$.

For $d\le-2$, the remaining exponents are

$$
d+1,d+2,\ldots,-1.
$$

The classes of these monomials generate the quotient $H^1$. They are linearly independent because $\operatorname{im}\delta$ is spanned by monomials with exponents in $\{k\ge0\}\cup\{k\le d\}$, disjoint from the remaining exponents. This gives the isomorphism.

## H.5 The Euler Characteristic

Use H.3.1 and H.4.1.

For $d\ge0$,

$$
\chi(\mathbb P^1,\mathcal O(d))
=
(d+1)-0=d+1.
$$

For $d=-1$,

$$
\chi(\mathbb P^1,\mathcal O(-1))=0-0=0=d+1.
$$

For $d\le-2$,

$$
\chi(\mathbb P^1,\mathcal O(d))
=
0-(-d-1)=d+1.
$$

Thus for every $d\in\mathbb Z$,

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

in agreement with the Riemann–Roch calculation of Appendix F.

## H.6 Checking Serre Duality

Since

$$
\omega_{\mathbb P^1}\cong\mathcal O(-2),
$$

Serre duality predicts

$$
H^1(\mathbb P^1,\mathcal O(d))^\vee
\cong
H^0(\mathbb P^1,\mathcal O(-d-2)).
$$

For $d\le-2$, the dimension of the right side is

$$
(-d-2)+1=-d-1,
$$

as in H.4.1. For $d\ge-1$ both sides are zero. The Čech calculation thus agrees with Serre duality.

More explicitly a basis of $H^1(\mathcal O(d))$ is

$$
z^{d+1},z^{d+2},\ldots,z^{-1}.
$$

and a basis of $H^0(\mathcal O(-d-2))$ is

$$
1,z,\ldots,z^{-d-2}.
$$

The residue pairing pairs powers whose exponents sum to $-1$, giving a nondegenerate pairing.

## Exercises

[Solutions for Appendix H](../SOLUTIONS.md#appendix-h-1).

**Exercise H.1.** Check that the transition function $e_\infty=z^de_0$ used here agrees with the usual definition of $\mathcal O(d)$.

**Exercise H.2.** Write bases for $H^0$ and $H^1$ for each $d=1,0,-1,-2,-3$.

**Exercise H.3.** Use H.3.1 and H.4.1 together to prove $\chi(\mathbb P^1,\mathcal O(d))=d+1$.

**Exercise H.4.** Write the matrix of the residue pairing for $d=-3$.
