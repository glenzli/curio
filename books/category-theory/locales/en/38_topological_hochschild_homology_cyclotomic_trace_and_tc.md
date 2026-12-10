# Chapter 38 — Topological Hochschild Homology, the Cyclotomic Trace, and $TC$

The functor $THH$ of Chapter 30 sends Verdier localization to fiber sequences of spectra. To compare it with $K$-theory, we use the circle action on $THH$ and the cyclotomic Frobenius at each prime. We construct $TC$ from these data and give the hypotheses for relative comparison and for using finite coefficients.

## 38.1 $THH$ as a spectrum-valued trace

**Definition 38.1.** For a small idempotent-complete stable $\infty$-category $C$, its topological Hochschild homology $THH(C)$ is the spectrum-valued Hochschild trace of $C$. For $C=\operatorname{Perf}(R)$ we also write $THH(R)$.

**Example 38.2.** For an $E_1$-ring spectrum $R$, the cyclic bar construction computes $THH(R)$ by

$$
[n]\mapsto R^{\wedge(n+1)}.
$$

The tensor products are smash products over the sphere spectrum. The face maps use multiplication, with the last face multiplying the last and first factors. The degeneracy maps insert the unit. Geometric realization gives $THH(R)$.

**Proposition 38.3.** $THH$ is invariant under Morita equivalence.

**Proof.** $THH(C)$ is the trace of the identity bimodule in the stable Morita $(\infty,2)$-category. Morita equivalence identifies the bimodule endomorphism theories of the objects and their identity bimodules, so it identifies their traces. Thus for $R$ and $S$, if $\operatorname{Perf}(R)\simeq\operatorname{Perf}(S)$, then $THH(R)\simeq THH(S)$. $\square$

**External Theorem 38.4.** $THH$ is a localizing invariant. An exact sequence

$$
A\to B\to C
$$

gives a fiber sequence of spectra

$$
THH(A)\to THH(B)\to THH(C).
$$

The fiber sequence can also be read in cyclotomic spectra. Theorem 38.7 gives the natural lift on exact functors, and the forgetful functor to spectra is exact and conservative, so the cofiber square can be checked on the underlying spectra. [Blumberg–Gepner–Tabuada, §10.1](https://arxiv.org/abs/1001.2282) [Nikolaus–Scholze, Corollary II.1.6](https://arxiv.org/abs/1707.01799)

## 38.2 The circle action and cyclotomic structure

**Definition 38.5.** Let $\mathbb T=S^1$. A spectrum with a circle action is a functor

$$
B\mathbb T\to\mathbf{Sp}.
$$

The cyclic symmetry of the cyclic bar construction gives $THH(C)$ a natural $\mathbb T$-action.

**Definition 38.6.** A cyclotomic spectrum is a $\mathbb T$-spectrum $X$ with a Frobenius structure map for each prime $p$

$$
\varphi_p:X\to X^{tC_p}
$$

Here the finite-group Tate construction $X^{tC_p}$ is the cofiber of the norm $X_{hC_p}\to X^{hC_p}$. It carries a residual $\mathbb T/C_p$-action. Pull this action back along $\mathbb T\xrightarrow{\sim}\mathbb T/C_p$, the inverse of $[z]\mapsto z^p$, and require $\varphi_p$ to be $\mathbb T$-equivariant. [Nikolaus–Scholze, Definition II.1.1](https://arxiv.org/abs/1707.01799)

**External Theorem 38.7.** For each small idempotent-complete stable $\infty$-category $C$, $THH(C)$ naturally lifts to a cyclotomic spectrum, functorially for exact functors.

**Proposition 38.8.** After forgetting the cyclotomic structure, $THH(C)$ retains its circle action.

**Proof.** A cyclotomic spectrum includes an underlying spectrum with $\mathbb T$-action, together with the Frobenius maps. Forgetting the Frobenius maps gives the spectrum with circle action. $\square$

## 38.3 Defining $TC$

**Definition 38.9.** For a spectrum $X$ with circle action, write

$$
TC^-(X)=X^{h\mathbb T},\qquad TP(X)=X^{t\mathbb T}.
$$

For a cyclotomic spectrum $X$, $TC(X)$ is the spectrum of maps from the sphere spectrum with its standard cyclotomic structure to $X$. The integral formula is

$$
TC(X)\simeq\operatorname{fib}\left(
X^{h\mathbb T}
\xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
\prod_{p\text{ prime}}(X^{tC_p})^{h(\mathbb T/C_p)}
\right).
$$

The first map comes from applying homotopy fixed points to $\varphi_p$. The second, $\operatorname{can}_p$, uses $X^{h\mathbb T}\simeq (X^{hC_p})^{h(\mathbb T/C_p)}$ followed by $X^{hC_p}\to X^{tC_p}$. This imposes Frobenius compatibility at every prime at once. [Nikolaus–Scholze, Proposition II.1.9](https://arxiv.org/abs/1707.01799)

If the underlying spectrum of $X$ is bounded below, the Tate orbit identification compares the target at the given prime after $p$-completion with $TP(X)^\wedge_p$, giving

$$
TC(X)^\wedge_p\simeq\operatorname{fib}\left(
TC^-(X)^\wedge_p\xrightarrow{\varphi_p^{h\mathbb T}-\operatorname{can}_p}
TP(X)^\wedge_p
\right)
$$

The two maps use the homotopy fixed points and the comparison above. Comparing genuine cyclotomic spectra with the Nikolaus–Scholze model also requires the underlying spectrum to be bounded below. [Nikolaus–Scholze, Theorem II.3.8 and Remark II.4.3](https://arxiv.org/abs/1707.01799)

**Definition 38.10.** For a small stable $\infty$-category $C$, define

$$
TC(C)=TC(THH(C)).
$$

**Proposition 38.11.** If $THH(C)\simeq THH(D)$ as cyclotomic spectra, then $TC(C)\simeq TC(D)$.

**Proof.** $TC$ is a functor on cyclotomic spectra. Functors between $\infty$-categories preserve equivalences, giving the result. $\square$

## 38.4 Cyclotomic trace

**External Theorem 38.12 (Cyclotomic trace).** Write $K$ for connective algebraic $K$-theory. There is a natural transformation

$$
\operatorname{tr}_{cycl}:K(C)\to TC(C)
$$

from algebraic $K$-theory to topological cyclic homology, the cyclotomic trace. It is natural in exact functors and compatible with Morita equivalences. The trace also extends to nonconnective $K$-theory. [Blumberg–Gepner–Tabuada, §10](https://arxiv.org/abs/1001.2282)

**Definition 38.13.** The Dennis trace is the natural transformation

$$
K(C)\to THH(C),
$$

obtained by composing the cyclotomic trace with the canonical map $TC(C)\to THH(C)^{h\mathbb T}\to THH(C)$. The first step forgets Frobenius compatibility, and the second forgets the circle action.

**Proposition 38.14.** If $C\simeq D$ are Morita equivalent, then the square for the cyclotomic trace

$$
\begin{array}{c}
K(C)\to TC(C)\\
\downarrow\quad\downarrow\\
K(D)\to TC(D)
\end{array}
$$

commutes and its vertical arrows are equivalences.

**Proof.** Both $K$ and $TC$ are Morita invariant, and the cyclotomic trace is natural for exact functors and Morita equivalences. The Morita equivalence gives the two vertical equivalences and naturality gives the square. $\square$

## 38.5 The Dundas–Goodwillie–McCarthy theorem

**External Theorem 38.15 (Dundas–Goodwillie–McCarthy).** Let $A\to B$ be a map of connective $E_1$-ring spectra such that $\pi_0(A)\to\pi_0(B)$ is surjective with nilpotent kernel. The relative cyclotomic trace gives an integral equivalence

$$
\operatorname{fib}(K(A)\to K(B))
\simeq
\operatorname{fib}(TC(A)\to TC(B)).
$$

Thus the $p$-completions of the two relative spectra are equivalent for each prime $p$. For example, the map $k[\epsilon]/(\epsilon^2)\to k$ in Chapter 27 has square-zero kernel and satisfies the hypotheses. [Dundas–Goodwillie–McCarthy, *The Local Structure of Algebraic K-Theory*](https://link.springer.com/book/10.1007/978-1-4471-4393-2) [Clausen–Mathew–Morrow, Theorem 1.2 and its footnote](https://arxiv.org/abs/1803.10897)

**Proposition 38.16.** Under the assumptions of Theorem 38.15, computing the fiber of $TC(A)\to TC(B)$ computes the $p$-completion of relative $K$-theory.

**Proof.** First take the relative fiber and then its spectral $p$-completion. The computation on the right gives $\pi_j(K(A,B)^\wedge_p)$. If one computes this spectrum by $\lim_r K(A,B)/p^r$, the Milnor short exact sequence is needed to compute its homotopy groups from the stages, with a possible $\lim^1$ term. $\square$

## 38.6 The categorical role of trace methods

**Proposition 38.17.** $TC$ sends the exact sequences of Definition 30.1 to fiber sequences of spectra. For general small stable categories it can fail to preserve filtered colimits.

**Proof.** Theorem 38.4 sends an exact sequence to a fiber sequence in cyclotomic spectra. Mapping spectra out of a fixed object preserve limits, so $TC$ preserves this fiber sequence. Ordinary $TC$ can fail to preserve filtered colimits, which is the other axiom of Definition 30.10. $\square$ [Blumberg–Gepner–Tabuada, discussion after Theorem 1.12](https://arxiv.org/abs/1001.2282)

**Remark 38.18.** For cyclotomic spectra whose underlying spectra have zero negative homotopy groups, the finite-coefficient functor $X\mapsto TC(X)/p$ preserves small colimits. In particular, it preserves filtered colimits on connective $E_1$-ring spectra. Here $/p$ denotes the cofiber of multiplication by $p$. For $TC(-)^\wedge_p$ one also takes an inverse limit over $r$, so the finite-coefficient result does not apply directly. [Clausen–Mathew–Morrow, Theorem 2.7 and Corollary 2.15](https://arxiv.org/abs/1803.10897)

## 38.7 Relative traces and formal consequences

**Definition 38.19.** For an exact functor $F:C\to D$, define relative $K$-theory and relative $TC$ as the fibers

$$
K(C,D)=\operatorname{fib}(K(C)\to K(D)),
\qquad
TC(C,D)=\operatorname{fib}(TC(C)\to TC(D)).
$$

**Proposition 38.20.** The cyclotomic trace naturally induces a relative trace

$$
K(C,D)\to TC(C,D).
$$

**Proof.** The natural transformation $K\to TC$ gives a commutative square

$$
\begin{array}{c}
K(C)\to K(D)\\
\downarrow\quad\downarrow\\
TC(C)\to TC(D).
\end{array}
$$

A commutative square in a stable $\infty$-category induces a natural map between its fibers. Thus

$$
\operatorname{fib}(K(C)\to K(D))\to
\operatorname{fib}(TC(C)\to TC(D)).
$$

is the relative cyclotomic trace. $\square$

**Proposition 38.21.** If $A\to B\to C$ is an exact sequence of small idempotent-complete stable $\infty$-categories and $THH(A)\simeq0$, then

$$
THH(B)\simeq THH(C).
$$

If $THH(C)\simeq0$, then $THH(A)\simeq THH(B)$.

**Proof.** External Theorem 38.4 gives a fiber sequence

$$
THH(A)\to THH(B)\to THH(C).
$$

A map with zero fiber in a stable category is an equivalence. Hence $THH(A)\simeq0$ makes $THH(B)\to THH(C)$ an equivalence. If $THH(C)\simeq0$, the fiber of $THH(B)\to0$ is $THH(B)$ and is also equivalent to $THH(A)$. Thus $THH(A)\simeq THH(B)$. $\square$

**Proposition 38.22.** Suppose exact functors $C\to D$ and $C'\to D'$ are Morita equivalent. That is, there is a homotopy-commutative square in which $C\simeq C'$ and $D\simeq D'$ are Morita equivalences. Their relative $K$-theories are equivalent, as are their relative $TC$.

**Proof.** Both $K$ and $TC$ are Morita invariant. This gives a square of fiber sequences with vertical equivalences

$$
K(C)\to K(D),\qquad K(C')\to K(D')
$$

and the corresponding $TC$ square. In a stable category, when a comparison of two maps is an equivalence on source and target, the fibers are equivalent as well. This identifies the relative $K$ and $TC$. $\square$

## 38.8 Using localization to transfer a comparison

If an exact sequence $A\to B\to C$ satisfies $THH(A)\simeq0$, Proposition 38.21 makes $THH(B)\to THH(C)$ an equivalence. This is a map of cyclotomic spectra. The forgetful functor reflects equivalences, so $TC(B)\to TC(C)$ is also an equivalence. The argument uses a single finite fiber construction and therefore needs no interchange of $TC$ with filtered colimits.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-38)

<div data-mb-exercise="ct-38-1">

**Exercise 38.1.** Define $THH(C)$ as a trace.

</div>

<div data-mb-exercise="ct-38-2">

**Exercise 38.2.** Write the cyclic bar construction for an $E_1$-ring $R$.

</div>

<div data-mb-exercise="ct-38-3">

**Exercise 38.3.** Prove that $THH$ is Morita invariant.

</div>

<div data-mb-exercise="ct-38-4">

**Exercise 38.4.** Explain why $THH$ has a circle action.

</div>

<div data-mb-exercise="ct-38-5">

**Exercise 38.5.** State the direction of the cyclotomic Frobenius and the residual action. Identify the map whose cofiber is $X^{tC_p}$.

</div>

<div data-mb-exercise="ct-38-6">

**Exercise 38.6.** State the cyclotomic refinement of $THH$.

</div>

<div data-mb-exercise="ct-38-7">

**Exercise 38.7.** Write the integral fiber formula for $TC$. Explain how to express its $p$-completion using $TC^-$ and $TP$ when the underlying spectrum is bounded below.

</div>

<div data-mb-exercise="ct-38-8">

**Exercise 38.8.** Prove that a cyclotomic equivalence induces an equivalence on $TC$.

</div>

<div data-mb-exercise="ct-38-9">

**Exercise 38.9.** State the cyclotomic trace.

</div>

<div data-mb-exercise="ct-38-10">

**Exercise 38.10.** Explain how the Dennis trace is related to the cyclotomic trace.

</div>

<div data-mb-exercise="ct-38-11">

**Exercise 38.11.** State the Dundas–Goodwillie–McCarthy theorem.

</div>

<div data-mb-exercise="ct-38-12">

**Exercise 38.12.** Explain the categorical role of trace methods.

</div>

<div data-mb-exercise="ct-38-13">

**Exercise 38.13.** Define relative $K$-theory and relative $TC$.

</div>

<div data-mb-exercise="ct-38-14">

**Exercise 38.14.** Prove that the cyclotomic trace induces a relative trace $K(C,D)\to TC(C,D)$.

</div>

<div data-mb-exercise="ct-38-15">

**Exercise 38.15.** Prove that $THH(A)=0$ implies $THH(B)\simeq THH(C)$ in an exact sequence.

</div>
