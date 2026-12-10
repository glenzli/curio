# Appendix M: Finite Resolutions, Spectral Sequences, and Finiteness

## M.0 Aim

Given a finite Stein cover, Cartan's Theorem B supplies a way to compute coherent cohomology. The space of sections on a Stein open can be infinite-dimensional, as with the holomorphic functions on the unit disk. Finite dimensionality of the output uses a separate input. This appendix isolates the algebraic part of the argument.

1. Bounded complexes of finite-dimensional vector spaces have finite-dimensional cohomology.
2. For a bounded spectral sequence, finite dimensionality on one page propagates to the abutment.
3. Finite resolutions propagate an available finiteness result.
4. In complex geometry the finiteness inputs include Grauert, Fredholm–Hodge, and Clausen–Scholze.

## M.1 Finiteness in Linear Algebra

**Lemma M.1 (finite filtration).** Let $V$ be a complex vector space with a finite increasing filtration

$$
0=F^{-1}V\subset F^0V\subset\cdots\subset F^mV=V.
$$

If each graded piece

$$
\operatorname{gr}^p_FV=F^pV/F^{p-1}V
$$

is finite-dimensional, then $V$ is finite-dimensional and

$$
\dim V=\sum_{p=0}^m\dim\operatorname{gr}^p_FV.
$$

**Proof.** Apply dimension additivity successively to the short exact sequences

$$
0\to F^{p-1}V\to F^pV\to\operatorname{gr}^p_FV\to0
$$

This gives finite dimensionality and the dimension formula for each $F^pV$ by induction. Take $p=m$.

**Lemma M.2 (bounded finite-dimensional complex).** Let

$$
C^\bullet=(\cdots\to C^{n-1}\xrightarrow{d^{n-1}}C^n\xrightarrow{d^n}C^{n+1}\to\cdots)
$$

be a complex of complex vector spaces. If $C^\bullet$ is bounded and every $C^n$ is finite-dimensional, then every

$$
H^n(C^\bullet)
$$

is finite-dimensional.

**Proof.** There are inclusions

$$
H^n(C^\bullet)=\ker d^n/\operatorname{im}d^{n-1}.
$$

Since $\ker d^n$ is a subspace of the finite-dimensional space $C^n$, both it and its quotient are finite-dimensional.

**Proposition M.3 (Euler characteristic).** Under Lemma M.2,

$$
\sum_n(-1)^n\dim H^n(C^\bullet)
=
\sum_n(-1)^n\dim C^n.
$$

**Proof.** Put $Z^n=\ker d^n$ and $B^n=\operatorname{im}d^{n-1}$. The short exact sequences

$$
0\to Z^n\to C^n\to B^{n+1}\to0
$$

and

$$
0\to B^n\to Z^n\to H^n(C^\bullet)\to0
$$

give

$$
\dim C^n=\dim Z^n+\dim B^{n+1},
\qquad
\dim Z^n=\dim B^n+\dim H^n.
$$

Substitute into the finite alternating sums. The dimensions of the $B^n$ cancel in pairs.

## M.2 Propagation of Finiteness in a Spectral Sequence

**Definition M.4.** A first-quadrant spectral sequence $E_r^{p,q}$ is finite in total degree $n$ if there is a finite set $S_n\subset\mathbb Z_{\ge0}^2$ such that $E_r^{p,q}=0$ when $p+q=n$ and $(p,q)\notin S_n$.

A first-quadrant spectral sequence automatically has this property in each fixed total degree.

**Proposition M.5 (propagation of spectral sequence finiteness).** Let $E_r^{p,q}$ be a first-quadrant spectral sequence converging to $H^{p+q}$ with a finite filtration. If all terms of some page $E_{r_0}^{p,q}$ are finite-dimensional, each $H^n$ is finite-dimensional.

**Proof.** For each $r\ge r_0$,

$$
E_{r+1}^{p,q}
=
\ker(d_r:E_r^{p,q}\to E_r^{p+r,q-r+1})
/
\operatorname{im}(d_r:E_r^{p-r,q+r-1}\to E_r^{p,q}).
$$

A subquotient of a finite-dimensional vector space is finite-dimensional, so all later pages are finite-dimensional. With total degree $n$ fixed, only finitely many $(p,q)$ are possible in the first quadrant. Convergence gives a finite filtration

$$
0=F^{m+1}H^n\subset F^mH^n\subset\cdots\subset F^0H^n=H^n
$$

with

$$
\operatorname{gr}^p_FH^n\cong E_\infty^{p,n-p}.
$$

Apply Lemma M.1 to the finite-dimensional graded pieces.

**Corollary M.6 (bounded nonzero range).** If $E_2^{p,q}$ is nonzero only in the finite rectangle

$$
0\le p\le a,\qquad 0\le q\le b
$$

and its terms there are finite-dimensional, then all $H^n$ are finite-dimensional and $H^n=0$ for $n>a+b$.

**Proof.** Apply Proposition M.5. There are no nonzero graded pieces in total degrees exceeding $a+b$, so $H^n=0$ in those degrees.

## M.3 Propagating Finiteness along a Resolution

Let $X$ be a space and $\mathcal A$ the category of sheaves of abelian groups on $X$.

**Proposition M.7 (finite acyclic resolution).** Let

$$
0\to\mathcal F\to K^0\to K^1\to\cdots\to K^m\to0
$$

be exact in $\mathcal A$. Suppose each $K^j$ is acyclic for global sections, i.e.

$$
H^i(X,K^j)=0,\qquad i>0,
$$

and each $\Gamma(X,K^j)$ is finite-dimensional. Then every

$$
H^n(X,\mathcal F)
$$

is finite-dimensional and $H^n(X,\mathcal F)=0$ for $n>m$.

**Proof.** The exact sequence gives the acyclic resolution $K^\bullet$ of $\mathcal F$. Thus

$$
R\Gamma(X,\mathcal F)\simeq\Gamma(X,K^\bullet).
$$

The right side is a length-$m$ complex of finite-dimensional vector spaces. Its cohomology is finite-dimensional by Lemma M.2, with no cohomology for $n>m$ by its length.

**Proposition M.8 (two-out-of-three for finiteness).** Let $P(\mathcal F)$ mean that all the $H^n(X,\mathcal F)$ are finite-dimensional. If the short exact sequence

$$
0\to\mathcal F'\to\mathcal F\to\mathcal F''\to0
$$

induces a long exact cohomology sequence and two of its terms satisfy $P$, then the third does as well.

**Proof.** In each degree $n$ take the exact segment

$$
H^n(\mathcal F')\to H^n(\mathcal F)\to H^n(\mathcal F'')
\to H^{n+1}(\mathcal F').
$$

If $\mathcal F'$ and $\mathcal F''$ satisfy $P$, then

$$
\ker\bigl(H^n(\mathcal F)\to H^n(\mathcal F'')\bigr)
$$

is a finite-dimensional quotient of $H^n(\mathcal F')$, and

$$
\operatorname{im}\bigl(H^n(\mathcal F)\to H^n(\mathcal F'')\bigr)
$$

is a finite-dimensional subspace of $H^n(\mathcal F'')$. Hence $H^n(\mathcal F)$ is an extension of those two finite-dimensional spaces.

If $\mathcal F$ and $\mathcal F''$ satisfy $P$, use the segment

$$
H^{n-1}(\mathcal F'')\to H^n(\mathcal F')
\to H^n(\mathcal F)\to H^n(\mathcal F'').
$$

The kernel of the map out of $H^n(\mathcal F')$ is a quotient of $H^{n-1}(\mathcal F'')$, and its image is a subspace of $H^n(\mathcal F)$, so $H^n(\mathcal F')$ is finite-dimensional.

If $\mathcal F'$ and $\mathcal F$ satisfy $P$, use the segment

$$
H^n(\mathcal F')\to H^n(\mathcal F)
\to H^n(\mathcal F'')\to H^{n+1}(\mathcal F').
$$

The kernel of the map out of $H^n(\mathcal F'')$ is a quotient of $H^n(\mathcal F)$, and its image is a subspace of $H^{n+1}(\mathcal F')$, so $H^n(\mathcal F'')$ is finite-dimensional.

## M.4 Double Complexes and Hypercohomology

**Proposition M.9 (total cohomology of a finite double complex).** Let $C^{p,q}$ be a first-quadrant double complex. Suppose

1. Only finitely many terms $C^{p,q}$ are nonzero.
2. Each $C^{p,q}$ is finite-dimensional.

Then the total complex

$$
\operatorname{Tot}^nC=\bigoplus_{p+q=n}C^{p,q}
$$

has finite-dimensional cohomology.

**Proof.** Each $\operatorname{Tot}^nC$ is a finite direct sum of finite-dimensional spaces, and the total complex is bounded. Apply Lemma M.2.

**Proposition M.10 (criterion for finite-dimensional hypercohomology).** Let $K^\bullet$ be a bounded complex of sheaves. Suppose there is a spectral sequence

$$
E_2^{p,q}=H^p(X,\mathcal H^q(K^\bullet))
\Rightarrow
\mathbb H^{p+q}(X,K^\bullet),
$$

whose page $E_2^{p,q}$ is supported on a finite rectangle and is finite-dimensional there. Then the hypercohomology

$$
\mathbb H^n(X,K^\bullet)
$$

is finite-dimensional.

**Proof.** Apply Corollary M.6.

## M.5 The Extra Finiteness Input for Stein Čech Computation

Let $X$ be a compact complex manifold, $\mathfrak U=\{U_i\}$ a finite Stein cover, and $\mathcal F$ a coherent analytic sheaf. Cartan's Theorem B gives vanishing of higher cohomology on finite intersections, so the Čech complex

$$
C^p(\mathfrak U,\mathcal F)
=
\prod_{i_0<\cdots<i_p}
\mathcal F(U_{i_0\cdots i_p})
$$

computes $H^\bullet(X,\mathcal F)$.

In general,

$$
\mathcal F(U_{i_0\cdots i_p})
$$

is infinite-dimensional. For example, on the unit disk $\Delta\subset\mathbb C$,

$$
\mathcal O(\Delta)
$$

contains the resulting convergent power series and is infinite-dimensional over $\mathbb C$. The finite-term hypothesis in Proposition M.9 does not give finite dimensionality of those Čech groups.

**Conclusion M.11.** A Stein Čech cover gives a computational model. To obtain finite dimensionality use an additional result such as

1. Grauert's finiteness theorem.
2. Fredholm–Hodge theory of the Dolbeault elliptic complex.
3. Finiteness results of Clausen–Scholze in the condensed or analytic framework.

## M.6 Relation to Volume III

The finiteness argument of Chapter 4 has three ingredients.

1. The Dolbeault or Čech model gives a complex computing $R\Gamma(X,\mathcal F)$.
2. The Fredholm–Hodge or Grauert input gives a finiteness result for the derived object.
3. The linear algebra and spectral sequence arguments here propagate finiteness through complexes, filtrations, resolutions, and exact sequences.

We prove the formal propagation. The finiteness result it uses comes from the complex geometry inputs.

## M.7 Exercises

[Solutions for Appendix M](../SOLUTIONS.md#appendix-m-2).

**Exercise M.1.** In Proposition M.8, give the bounds on $\dim H^n(\mathcal F')$ and $\dim H^n(\mathcal F'')$ from the other two sheaves in the respective cases.

**Exercise M.2.** Construct a bounded complex with nonzero terms, all its nonzero terms infinite-dimensional, and all its cohomology zero. Explain what it shows about deducing finite dimensionality of the terms from finite dimensionality of cohomology.

**Exercise M.3.** Prove that $\mathcal O(\Delta)$ on the unit disk is infinite-dimensional over $\mathbb C$.

**Exercise M.4.** Suppose $E_2^{p,q}$ is nonzero only for $0\le p\le2$ and $0\le q\le1$. List the possible graded pieces of the filtration on $H^2$.
