# Appendix G — Basic Ext and Tor Calculations

## G.0 Purpose

Chapter 8 defines $\operatorname{Ext}$ and Chapter 11 defines $\operatorname{Tor}$. We supply the basic computational rules needed in Volume I. Volume II handles the deeper $\operatorname{Ext}$ calculations from Scholze's lectures.

## G.1 Ext vanishes on projectives

**Proposition G.1.** If $P\in\mathbf{CondAb}$ is projective, then for every $A\in\mathbf{CondAb}$,

$$
\operatorname{Ext}^i_{\mathbf{CondAb}}(P,A)=0,\qquad i>0.
$$

**Proof.** Use $P$ itself in degree zero of the projective resolution. The cochain complex after applying $\operatorname{Hom}(-,A)$ is still concentrated in degree zero, so higher cohomology vanishes. $\square$

**Corollary G.2.** If $E$ is an extremally disconnected compact Hausdorff space, then

$$
\operatorname{Ext}^i_{\mathbf{CondAb}}(\mathbb Z[\underline E],A)=0,\qquad i>0.
$$

**Proof.** Chapter 7 proves that $\mathbb Z[\underline E]$ is projective. Apply Proposition G.1. $\square$

## G.2 Free resolutions and the Ext complex

For $M\in\mathbf{CondAb}$, take a projective resolution

$$
\cdots\to P_2\to P_1\to P_0\to M\to0.
$$

Then

$$
\operatorname{Ext}^i(M,A)
=
H^i\operatorname{Hom}(P_\bullet,A),
$$

where

$$
\operatorname{Hom}(P_\bullet,A):
0\to\operatorname{Hom}(P_0,A)\to\operatorname{Hom}(P_1,A)\to\operatorname{Hom}(P_2,A)\to\cdots.
$$

**Proposition G.3.** If each $P_n$ is a direct sum of objects $\mathbb Z[\underline{E}]$ with $E$ extremally disconnected, then

$$
\operatorname{Hom}(P_n,A)
$$

can be computed as a product of groups $A(E)$.

**Proof.** The free-object universal property gives

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)\cong A(E).
$$

Hom turns a direct sum into a product. Thus if

$$
P_n=\bigoplus_{\alpha\in I_n}\mathbb Z[\underline{E_\alpha}],
$$

then

$$
\operatorname{Hom}(P_n,A)\cong\prod_{\alpha\in I_n}A(E_\alpha).
$$

as asserted. $\square$

## G.3 Čech-type resolutions

Let $p:E\to S$ be a surjection in $\mathbf{CHaus}$ with $E$ extremally disconnected. Write

$$
E^{[n]}=
\underbrace{E\times_S\cdots\times_S E}_{n+1\text{ factors}}.
$$

We have the augmented simplicial object

$$
\cdots\rightrightarrows E^{[2]}\rightrightarrows E^{[1]}\rightrightarrows E\to S.
$$

**Proposition G.4.** Set $C_n=\mathbb Z[\underline{E^{[n]}}]$. The alternating sum of maps omitting one coordinate gives an augmented complex $C_\bullet\to\mathbb Z[\underline S]$. It is exact. If every $E^{[n]}$ is extremally disconnected, it is a projective resolution.

**Proof.** Before sheafifying the free presheaves, evaluate on each extremally disconnected test object $T$. Gleason lifting makes $\operatorname{Cont}(T,E)\to\operatorname{Cont}(T,S)$ surjective. Choose a section $\sigma$ of this surjection of sets. A generator of term $n$ is $(e_0,\ldots,e_n)$ with each $e_i:T\to E$ mapping to the same $b:T\to S$. Prepend $\sigma(b)$ and extend linearly to get a contraction $h$. Omitting the first coordinate gives the identity, and the remaining terms give $-h\,d$, so $dh+hd=\operatorname{id}$. The contraction on the augmentation sends $b$ to $\sigma(b)$.

Thus the homology of the free presheaf complex vanishes in every degree at every extremally disconnected $T$. Every test object has such a cover, so each section of a homology presheaf vanishes on some cover. Lemma H.5 gives zero sheafification. Theorem H.6 says that sheafification commutes with homology, so the augmented $C_\bullet$ is exact. If each $E^{[n]}$ is extremally disconnected, Theorem 7.5 makes each term projective. $\square$

When this is a projective resolution, $\operatorname{Hom}(C_\bullet,A)$ is the Čech cochain complex formed by $A(E^{[\bullet]})$. In general each fiber product $E^{[n]}$ still needs to be tested. Choosing extremally disconnected covers term by term does not by itself give compatible differentials. A general calculation uses an injective resolution $A\to I^\bullet$ and the first-quadrant double complex $\operatorname{Hom}(C_p,I^q)$. Taking cohomology first in $p$, injectivity of each $I^q$ concentrates this in $p=0$, yielding $\operatorname{Hom}(\mathbb Z[\underline S],I^\bullet)$. This computes Ext as in Definition 8.3. To check agreement, replace $C_\bullet$ by a projective resolution and calculate the resulting double complex using collapse in the two directions. Taking cohomology first in $q$ instead gives

$$
E_1^{p,q}=
\operatorname{Ext}^q_{\mathbf{CondAb}}(\mathbb Z[\underline{E^{[p]}}],A)
\Longrightarrow
\operatorname{Ext}^{p+q}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A).
$$

Each total-degree diagonal is finite, so the double-complex spectral sequence converges. [Double-complex spectral sequences and convergence](https://stacks.math.columbia.edu/tag/012X)

## G.4 Basic Tor vanishing

Let $R$ be a commutative condensed ring.

**Proposition G.5.** If $F$ is a flat condensed $R$-module, then

$$
\operatorname{Tor}_i^R(F,M)=0,\qquad i>0.
$$

**Proof.** Flatness means $F\otimes_R-$ is exact. Hence $F\otimes_R^L M$ is represented by the ordinary tensor $F\otimes_R M$, and higher homology vanishes. $\square$

**Corollary G.6.** For extremally disconnected $E$, the free module

$$
R[\underline E]=R\otimes\mathbb Z[\underline E]
$$

satisfies

$$
\operatorname{Tor}_i^R(R[\underline E],M)=0,\qquad i>0.
$$

**Proof.** Appendix E proves that $R[\underline E]$ is flat. Apply Proposition G.5. $\square$

## G.5 Long exact sequences and dimension shifting

**Proposition G.7.** A short exact sequence

$$
0\to A'\to A\to A''\to0
$$

induces the long exact sequence

$$
0\to\operatorname{Hom}(M,A')\to\operatorname{Hom}(M,A)
\to\operatorname{Hom}(M,A'')
\to\operatorname{Ext}^1(M,A')\to\cdots.
$$

**Proof.** Take a projective resolution $P_\bullet\to M$. Projectivity of each $P_n$ gives the short exact sequence of complexes after applying Hom in each degree.

$$
0\to\operatorname{Hom}(P_\bullet,A')
\to\operatorname{Hom}(P_\bullet,A)
\to\operatorname{Hom}(P_\bullet,A'')\to0.
$$

The short exact sequence of complexes gives a long exact sequence on cohomology. $\square$

If

$$
0\to K\to P\to M\to0
$$

is short exact and $P$ is projective, the long exact sequence gives

$$
\operatorname{Ext}^{i+1}(M,A)\cong\operatorname{Ext}^{i}(K,A),
\qquad i\ge1.
$$

This is called dimension shifting.

See Appendix I for full proofs of the horseshoe lemma, the long exact sequences, and dimension shifting.

## G.6 Scope of the calculations in Volume I

For $\mathbb Z[\underline S]$, Proposition G.4 gives a resolution from a cover and a condition for computing Ext term by term. For discrete cyclic groups, [Appendix M](M_worked_ext_tor_examples.md) uses a two-term resolution by multiplication by an integer to read off Ext and Tor. Volume II treats tensor products and Ext in categories of solid and analytic modules.

## Exercises

**Exercise G.1.** Prove $\operatorname{Ext}^0(M,A)=\operatorname{Hom}(M,A)$.

**Exercise G.2.** For extremally disconnected $E$, prove projectivity of $\mathbb Z[\underline E]$ directly from lifting.

**Exercise G.3.** Given a two-term projective resolution

$$
0\to P_1\to P_0\to M\to0
$$

write $\operatorname{Ext}^1(M,A)$ as a cokernel.

**Exercise G.4.** Prove that if $M$ has a projective resolution of length $n$, then $\operatorname{Ext}^i(M,A)=0$ for $i>n$.
