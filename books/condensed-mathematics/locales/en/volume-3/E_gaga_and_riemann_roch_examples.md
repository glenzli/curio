# Appendix E: GAGA and Riemann–Roch Examples

## E.0 Aim

These elementary examples turn the statements of GAGA and Riemann–Roch in Chapters 6 and 7 into explicit calculations.

## E.1 The Analytification Functor

Let $X$ be a scheme of finite type over $\mathbb C$. Denote its analytification by

$$
X^{an}.
$$

If $\mathcal F$ is an algebraic coherent sheaf on $X$, its analytification

$$
\mathcal F^{an}
$$

is a coherent analytic sheaf on $X^{an}$.

In the proper case GAGA asserts that

$$
\mathcal F\mapsto\mathcal F^{an}
$$

gives an equivalence of coherent sheaf categories.

## E.2 Example: The Structure Sheaf on Projective Space

Let $X=\mathbb P^n_\mathbb C$. Then

$$
H^0(X,\mathcal O_X)=\mathbb C,
$$

and

$$
H^i(X,\mathcal O_X)=0,\qquad i>0.
$$

GAGA comparison gives the same cohomology for $\mathcal O$ on analytic projective space.

## E.3 Example: $\mathcal O(d)$ on $\mathbb P^1$

The classical calculation gives

$$
\dim H^0(\mathbb P^1,\mathcal O(d))=
\begin{cases}
d+1,&d\ge0,\\
0,&d<0,
\end{cases}
$$

and Serre duality gives

$$
H^1(\mathbb P^1,\mathcal O(d))
\cong
H^0(\mathbb P^1,\mathcal O(-d-2))^\vee.
$$

Therefore

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

## E.4 Checking Riemann–Roch

For $\mathbb P^1$, let $H$ be the hyperplane class. Then

$$
\operatorname{ch}(\mathcal O(d))=e^{dH}=1+dH
$$

because $H^2=0$. Also

$$
\operatorname{td}(T_{\mathbb P^1})=1+H.
$$

so

$$
\int_{\mathbb P^1}\operatorname{ch}(\mathcal O(d))
\operatorname{td}(T_{\mathbb P^1})
=
\int_{\mathbb P^1}(1+dH)(1+H)
=
d+1.
$$

This agrees with $\chi(\mathbb P^1,\mathcal O(d))=d+1$.

## E.5 Condensed Formulation

In the condensed or analytic framework, these identities have the following interpretations.

1. The sheaf $\mathcal O(d)$ gives a coherent object.
2. The object $R\Gamma(\mathbb P^1,\mathcal O(d))$ has finite type.
3. The trace computes the Euler characteristic.
4. The trace is compatible with the Chern character and the Todd class.

## E.6 Summary

These low-dimensional examples test the abstract forms of GAGA and Riemann–Roch. The line bundles $\mathcal O(d)$ on $\mathbb P^1$ give the first test.

## Exercises

[Solutions for Appendix E](../SOLUTIONS.md#appendix-e-1).

**Exercise E.1.** Use a Čech cover to compute $H^0(\mathbb P^1,\mathcal O(d))$.

**Exercise E.2.** Use Serre duality to deduce the dimension of $H^1(\mathbb P^1,\mathcal O(d))$.

**Exercise E.3.** Expand $\operatorname{ch}(\mathcal O(d))\operatorname{td}(T_{\mathbb P^1})$ directly and compute its integral.
