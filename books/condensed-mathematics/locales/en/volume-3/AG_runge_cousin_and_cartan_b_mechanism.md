# Appendix AG: Runge Approximation, Cousin Problems, and Cartan's Theorem B

## AG.0 Aim

A proof of Cartan's Theorem B eliminates the Čech cocycles of coherent sheaves on Stein spaces by approximation and splitting. We describe the chain of implications linking Runge approximation and the Cousin problems to Theorem B.

The Runge approximation and Cousin solution theorems are classical inputs.

## AG.1 Runge Pairs

**Definition AG.1.** An open subset $V\subset U$ in a Stein space is Runge if $\mathcal O(U)$ restricts densely to $\mathcal O(V)$ in the compact-open topology.

**Input theorem AG.2 (Runge approximation).** If $V\subset U$ is a Runge pair, each $f\in\mathcal O(V)$ can be approximated uniformly on compact subsets of $V$ by functions from $\mathcal O(U)$.

**Input theorem AG.3 (Runge approximation for coherent sheaves).** If $V\subset U$ is a Stein Runge pair and $\mathcal F$ a coherent sheaf on $U$, then

$$
\Gamma(U,\mathcal F)\to\Gamma(V,\mathcal F)
$$

has dense image in the natural Fréchet topology.

## AG.2 Cousin Splitting on Two Opens

Suppose

$$
U=U_1\cup U_2
$$

is a cover by Stein opens and $U_{12}$ is Stein.

**Input theorem AG.4 (additive Cousin splitting on two opens).** For this fixed cover by two Stein opens, let $\mathcal F$ be a coherent sheaf on the Stein space $U$ and $c\in\Gamma(U_{12},\mathcal F)$ a section on the overlap. There exist

$$
b_1\in\Gamma(U_1,\mathcal F),\qquad b_2\in\Gamma(U_2,\mathcal F)
$$

such that

$$
c=b_2|_{U_{12}}-b_1|_{U_{12}}.
$$

**Proposition AG.5.** Under AG.4, Čech $H^1$ for the two-open cover vanishes.

**Proof.** A 1-cocycle on the two-open cover is a section $c\in\Gamma(U_{12},\mathcal F)$. By AG.4 it is the coboundary of the zero-cochain $(b_1,b_2)$.

## AG.3 Higher Vanishing

**Input theorem AG.6 (Leray–Cartan cover refinement).** Given a positive-degree Čech cocycle of a coherent sheaf on a Stein space, some Stein open refinement makes the pulled-back cocycle a boundary.

**Theorem AG.7 (mechanism for Cartan's Theorem B).** If $U$ is Stein and $\mathcal F$ coherent, then

$$
H^q(U,\mathcal F)=0
\qquad(q>0).
$$

**Proof.** Sheaf cohomology on a paracompact Hausdorff space is the colimit of Čech cohomology over refinements of open covers. Stein open covers are cofinal, so a Čech cocycle on such a cover represents any class. AG.6 makes it a boundary on a refinement, so the class is zero in the colimit.

## AG.4 Deriving Cartan's Theorem A

Cartan's Theorem A follows from Theorem B and lifting finite jets. Given $x\in U$ and a germ in $\mathcal F_x$, choose a finite-order neighborhood quotient $\mathcal Q$ recording its jet. In the short exact sequence

$$
0\to\mathcal K\to\mathcal F\to\mathcal Q\to0
$$

the sheaf $\mathcal K$ is coherent. Theorem B gives

$$
H^1(U,\mathcal K)=0,
$$

so

$$
\Gamma(U,\mathcal F)\to\Gamma(U,\mathcal Q)
$$

is surjective. A lift realizes the given finite jet at $x$. In particular, lift a basis of residue classes of order-zero jets and use Nakayama's lemma to get generators of the stalk, as in AB.8.

## AG.5 Relation to the Dolbeault Method

On a smooth Stein domain, another route to Cartan's Theorem B uses solutions of $\bar\partial$.

1. Use the Dolbeault resolution to compute coherent sheaf cohomology.
2. Use a solution operator for $\bar\partial$ to prove vanishing of higher cohomology.
3. Use resolutions of coherent sheaves to reduce to finite free sheaves.

This route uses $L^2$ or integral kernel estimates. Both the Runge–Cousin route and the $\bar\partial$ route give Cartan's Theorem B.

## Exercises

1. Write the Čech 1-coboundary formula for a two-open cover.
2. Explain why AG.5 does not directly handle a 2-cocycle on a triple overlap.
3. Explain the role of the direct limit over refinements in AG.7.
4. Compare the analytic inputs of the Runge–Cousin and $\bar\partial$ routes.
