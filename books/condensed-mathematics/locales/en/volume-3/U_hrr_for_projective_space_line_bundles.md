# Appendix U: Hirzebruch–Riemann–Roch for Line Bundles on Projective Space

## U.0 Aim

We prove Hirzebruch–Riemann–Roch in the case

$$
X=\mathbb P^n,\qquad E=\mathcal O(d)
$$

namely,

$$
\chi(\mathbb P^n,\mathcal O(d))
=
\int_{\mathbb P^n}\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^n}).
$$

The Čech computation of Appendix S gives the left-hand side. A formal power series calculation in the Chow or cohomology ring gives the right-hand side. This provides an explicit check of the HRR formula.

## U.1 The Cohomology Ring and Integration

Let

$$
H=c_1(\mathcal O(1))\in H^2(\mathbb P^n,\mathbb Z).
$$

Then

$$
H^\bullet(\mathbb P^n,\mathbb Q)
\cong
\mathbb Q[H]/(H^{n+1}),
$$

and integration is normalized by

$$
\int_{\mathbb P^n}H^n=1.
$$

Thus for any polynomial $P(H)$,

$$
\int_{\mathbb P^n}P(H)
$$

is the coefficient of $H^n$.

## U.2 The Chern Character and Todd Class

**Proposition U.1.** We have

$$
\operatorname{ch}(\mathcal O(d))=e^{dH}.
$$

**Proof.** The Chern character of a line bundle $L$ is

$$
\operatorname{ch}(L)=e^{c_1(L)}.
$$

and $c_1(\mathcal O(d))=dH$.

**Proposition U.2.** We have

$$
\operatorname{td}(T_{\mathbb P^n})
=
\left(\frac{H}{1-e^{-H}}\right)^{n+1}.
$$

**Proof.** The Euler sequence gives

$$
0\to\mathcal O
\to
\mathcal O(1)^{\oplus(n+1)}
\to
T_{\mathbb P^n}
\to0.
$$

The Todd class is multiplicative in short exact sequences,

$$
\operatorname{td}(B)=\operatorname{td}(A)\operatorname{td}(C).
$$

and $\operatorname{td}(\mathcal O)=1$. The Todd class of the line bundle $\mathcal O(1)$ is

$$
\frac{H}{1-e^{-H}}.
$$

giving the formula.

## U.3 Extracting the Coefficient on the Right

The right-hand side of HRR is

$$
[H^n]\,
e^{dH}\left(\frac{H}{1-e^{-H}}\right)^{n+1}.
$$

**Lemma U.3.** For every integer $d$,

$$
[H^n]\,
e^{dH}\left(\frac{H}{1-e^{-H}}\right)^{n+1}
=
\binom{d+n}{n},
$$

where the right side is understood as the polynomial

$$
\frac{(d+1)(d+2)\cdots(d+n)}{n!}
$$

**Proof.** Write the coefficient as a residue,

$$
[H^n]F(H)=\operatorname{Res}_{H=0}\frac{F(H)}{H^{n+1}}\,dH.
$$

and substitute

$$
F(H)=e^{dH}\left(\frac{H}{1-e^{-H}}\right)^{n+1}
$$

to obtain

$$
\operatorname{Res}_{H=0}
\frac{e^{dH}}{(1-e^{-H})^{n+1}}\,dH.
$$

Put $u=e^H$. Then $dH=du/u$ and

$$
1-e^{-H}=1-u^{-1}=\frac{u-1}{u}.
$$

so the residue becomes

$$
\operatorname{Res}_{u=1}
\frac{u^d}{((u-1)/u)^{n+1}}\frac{du}{u}
=
\operatorname{Res}_{u=1}
\frac{u^{d+n}}{(u-1)^{n+1}}\,du.
$$

This is the coefficient of $(u-1)^n$ in the Taylor expansion of $u^{d+n}$ at $u=1$. The generalized binomial expansion gives the coefficient

$$
\binom{d+n}{n}.
$$

## U.4 Comparison with Čech Cohomology

**Theorem U.4 (HRR for line bundles on $\mathbb P^n$).** For every $d\in\mathbb Z$,

$$
\chi(\mathbb P^n,\mathcal O(d))
=
\int_{\mathbb P^n}
\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^n}).
$$

**Proof.** Appendix S gives

$$
\chi(\mathbb P^n,\mathcal O(d))
=
\binom{d+n}{n}
$$

with the same polynomial interpretation. Propositions U.1 and U.2 and Lemma U.3 compute the right side as the same number.

## U.5 Low-Dimensional Checks

For $n=1$,

$$
\operatorname{td}(T_{\mathbb P^1})
=
\left(\frac{H}{1-e^{-H}}\right)^2
=
1+H
$$

in the ring with $H^2=0$. Therefore

$$
\int_{\mathbb P^1}e^{dH}(1+H)
=
[H](1+dH)(1+H)
=d+1.
$$

For $n=2$,

$$
\chi(\mathbb P^2,\mathcal O(d))
=
\frac{(d+1)(d+2)}2.
$$

For example, the result is $0$ for $d=-1,-2$, when all cohomology vanishes by Appendix S. At $d=-3$ the result is $1$, corresponding to the one-dimensional $H^2(\mathcal O(-3))$.

## Exercises

[Solutions for Appendix U](../SOLUTIONS.md#appendix-u).

1. Expand the Todd class directly for $n=2$ and check that the coefficient of $H^2$ is $\frac{(d+1)(d+2)}2$.
2. For $n=3$, compute $\int e^{dH}\operatorname{td}(T_{\mathbb P^3})$ by the residue method.
3. Explain why the Euler sequence suffices to compute the Todd class of $T_{\mathbb P^n}$.
4. Explain which parts of HRR for general smooth proper varieties require additional input beyond the case here.
