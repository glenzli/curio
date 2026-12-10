# Appendix AN: Banach Complexes in the Proof of Grauert's Theorem

## AN.0 Aim

Appendix AC takes Grauert's direct image theorem as an input and derives finite-dimensional coherent cohomology on compact complex spaces. Here we relate the local Banach complexes to finite-rank free models and explain the semicontinuity and base-change conditions that can be checked in those finite models.

Grauert's theorem remains an input. The appendix proves formal consequences and identifies the separate steps needed for its proof.

## AN.1 Privileged Covers and Banach Spaces of Sections

Let

$$
f:X\to Y
$$

be a proper holomorphic map and let $\mathcal F$ be a coherent analytic sheaf on $X$. To discuss classical fiber cohomology, also suppose $\mathcal F$ is flat over $Y$. Fix $y_0\in Y$.

**Proof ingredient AN.1 (privileged covers).** Grauert's local analysis starts with a small Stein neighborhood $V$ of $y_0$ and finitely many coordinate charts over it. Choose a privileged cover appropriate to the coherent sheaf. Banach norms on compactly contained polycylinders control the restriction maps.

A Stein cover whose intersections are acyclic for $\mathcal F$ suffices for Čech computation as in Appendix I. Replacing sections by normed models, proving the comparison, and obtaining a finite-rank free model are further analytic steps.
[Grauert's original article](https://www.numdam.org/item/?id=PMIHES_1960__5__5_0) and [an account of the Kiehl–Verdier proof](https://www.numdam.org/item/AST_1974__16__49_0/).

## AN.2 Coherent Cohomology of a Finite Complex

We prove the algebraic portion of Grauert's argument here.

Put $A=\mathcal O_Y(V)$ and consider a bounded complex

$$
E^\bullet:\quad
0\to E^0\xrightarrow{d^0}E^1\xrightarrow{d^1}\cdots\xrightarrow{d^{m-1}}E^m\to0,
$$

whose terms $E^i$ are finite free $A$-modules.

**Proposition AN.2 (finite presentation of cohomology for a finite free complex).** Suppose $E^\bullet$ comes from a complex of finite-rank free $\mathcal O_V$-modules. Its cohomology sheaves

$$
\mathcal H^i(E^\bullet)=\ker d^i/\operatorname{im}d^{i-1}
$$

are coherent analytic sheaves.

**Proof.** The ring sheaf $\mathcal O_V$ is coherent, and finite-rank free analytic sheaves are coherent. This category is closed under kernels, images, and cokernels, so $\ker d^i$, $\operatorname{im}d^{i-1}$, and their quotient are all coherent.

**Input AN.3 (a finite model for semicontinuity).** Use a bounded complex $E^\bullet$ of finite-rank free $\mathcal O_V$-modules representing $Rf_*\mathcal F$ on $V$, with each $E^\bullet_y=E^\bullet\otimes_{\mathcal O_V}\mathbb C(y)$ computing $R\Gamma(X_y,\mathcal F|_{X_y})$. Constructing and verifying both comparisons is an input from relative coherent cohomology. For coherence of general Grauert direct images, one can use AC.1 directly.

**Theorem AN.4 (local coherent direct image model).** With the comparison hypotheses of AN.3,

$$
R^qf_\ast\mathcal F|_V
$$

is given by a finitely presented analytic sheaf and hence is coherent.

**Proof.** By AN.3, $R^qf_\ast\mathcal F|_V\simeq\mathcal H^q(E^\bullet)$. Apply Proposition AN.2.

## AN.3 Semicontinuity and Base Change

Let $E^\bullet$ be a finite free $A$-complex. For $y\in V$, write

$$
E^\bullet_y=E^\bullet\otimes_A\mathbb C(y).
$$

**Proposition AN.5 (semicontinuity of the dimension of a finite complex).** The function

$$
y\mapsto \dim_{\mathbb C}H^q(E^\bullet_y)
$$

is upper semicontinuous.

**Proof.** In a local frame the differential $d^i_y$ is a matrix of evaluations of holomorphic functions at $y$. Matrix rank is lower semicontinuous because nonvanishing of an $r\times r$ minor is an open condition. Therefore

$$
\dim H^q(E_y^\bullet)=
\dim E^q_y-\operatorname{rank}d_y^q-\operatorname{rank}d_y^{q-1}
$$

is upper semicontinuous.

**Proposition AN.6 (a sufficient base-change condition).** Let $E^\bullet$ be a finite free $A$-module complex. If $\operatorname{coker}(d^q:E^q\to E^{q+1})$ is flat over $A$, the natural map

$$
H^q(E^\bullet)\otimes_A\mathbb C(y)
\to
H^q(E^\bullet_y)
$$

is an isomorphism for every $y$. One can also check this condition in the local rings.

**Proof.** Truncate $E^\bullet$ and take the short exact sequences

$$
0\to Z^q\to E^q\to B^{q+1}\to0
$$

and

$$
0\to B^{q+1}\to E^{q+1}\to\operatorname{coker}d^q\to0.
$$

The latter two terms of the second sequence are flat, so $B^{q+1}$ is flat. The second sequence stays exact after tensoring with $\mathbb C(y)$, and then so does the first. Thus $Z^q\otimes_A\mathbb C(y)$ is the kernel of the fiber differential. The image of the preceding fiber differential is the image of $B^q\otimes_A\mathbb C(y)$ in this kernel, since $E^{q-1}\to B^q$ is surjective. By right exactness of tensor, the quotient is $H^q(E^\bullet)\otimes_A\mathbb C(y)$.

**Example AN.6.1 (base change can fail with locally free cohomology).** Let $A=\mathbb C\{t\}$ and take $A\xrightarrow{t} A$ in degrees $0,1$. The module $H^0$ is zero and hence free. Tensoring with $k=A/(t)$ makes the differential zero and gives fiber $H^0=k$. Base change in degree zero is therefore $0\to k$. The nonflat cokernel $A/(t)$ in the next degree allows the discrepancy.

## AN.4 Finiteness on Compact Spaces

**Corollary AN.7 (Grauert over a point).** If $Y=\{*\}$, then AN.4 makes

$$
H^q(X,\mathcal F)
$$

finite-dimensional.

**Proof.** At a point $A=\mathbb C$, and finitely presented $\mathbb C$-modules are finite-dimensional vector spaces. The local model of AN.4 at the single point gives $R^qf_\ast\mathcal F=H^q(X,\mathcal F)$.

## AN.5 Applying the Result in Condensed or Analytic Geometry

When using Grauert's theorem in Volume III, specify the following data.

1. The proper map $f:X\to Y$.
2. The coherent sheaf $\mathcal F$ or bounded coherent complex.
3. The local complex and its comparisons with $Rf_*\mathcal F$ and with fiber cohomology.
4. Coherence of $R^qf_\ast\mathcal F$ obtained from finite presentation.

In the category of Clausen–Scholze, proper pushforward without boundary preserves pseudo-coherent complexes by CS26 Theorem 12.18. Preserving perfect complexes calls for additional hypotheses, such as those in Lemma 14.8 of their lectures for compact complex manifolds.

## Exercises

1. For a two-term complex $E^0\to E^1$ of finite-rank free $\mathcal O_V$-modules, explain how to obtain local finite presentations of $H^0$ and $H^1$.
2. Prove lower semicontinuity of matrix rank.
3. Locate the Tor term in AN.6.
4. Suppose only that a Čech complex consists of finitely many Banach modules. Explain why applying AN.4 and AN.5 still requires the finite-rank model and the comparisons of AN.3.
