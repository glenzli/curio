# Appendix I — The Horseshoe Lemma and Derived Functors

## I.0 Purpose

Chapters 8 and 11 use projective resolutions, Ext, Tor, long exact sequences, and dimension shifting. This appendix proves the required homological facts in an abelian category $\mathcal A$ with enough projectives. For the applications take

$$
\mathcal A=\mathbf{CondAb}
$$

or

$$
\mathcal A=\mathbf{CondMod}_R.
$$

## I.1 Comparison of projective resolutions

**Definition I.1.** An object $P\in\mathcal A$ is projective if the functor

$$
\operatorname{Hom}_{\mathcal A}(P,-)
$$

preserves epimorphisms.

**Proposition I.2 (lifting chain maps).** Let $P_\bullet\to A$ be a projective resolution, $Q_\bullet\to B$ any resolution, and $f:A\to B$ a morphism. Then there is a chain map

$$
\tilde f:P_\bullet\to Q_\bullet
$$

lifting $f$. Any two lifts are chain homotopic.

**Proof.** Write the augmentations as $P_0\to P_{-1}=A$ and $Q_0\to Q_{-1}=B$. In degree $0$, use projectivity of $P_0$ to lift $P_0\to A\xrightarrow f B$ along the epimorphism $Q_0\to B$. Suppose the construction reaches degree $n-1$. The chain map condition and $d_{P,n-1}d_{P,n}=0$ make $\tilde f_{n-1}d_{P,n}$ factor through $Z_{n-1}(Q)=\ker d_{Q,n-1}$. Exactness of the augmented resolution makes $Q_n\to Z_{n-1}(Q)$ epic, so projectivity supplies $\tilde f_n$.

For two lifts $\tilde f,\tilde f'$, write $u=\tilde f-\tilde f'$. Take $h_{-1}=0$ and construct $h_n:P_n\to Q_{n+1}$ inductively with

$$
u_n=d_{Q,n+1}h_n+h_{n-1}d_{P,n}.
$$

The map $u_0$ vanishes under the augmentation and lifts to $h_0$ along $Q_1\to Z_0(Q)$. If the preceding steps have been constructed, then $d_{Q,n}(u_n-h_{n-1}d_{P,n})=0$ because $u$ is a chain map and the preceding homotopy equality holds. Use $Q_{n+1}\twoheadrightarrow Z_n(Q)$ and projectivity of $P_n$ to lift to $h_n$. $\square$

**Corollary I.3.** The derived groups computed by applying an additive functor to a projective resolution are independent of the chosen resolution.

**Proof.** Proposition I.2 gives chain maps lifting the identity in both directions. Their composites are chain homotopic to the identity. Additive functors preserve the chain homotopy equations. Contravariant Hom changes the chain complexes into cochain complexes and still gives a homotopy equivalence. Taking cohomology or homology therefore gives natural isomorphisms. $\square$

## I.2 The horseshoe lemma

**Theorem I.4 (horseshoe lemma).** Suppose

$$
0\to A'\xrightarrow u A\xrightarrow v A''\to0
$$

is a short exact sequence in $\mathcal A$. Given projective resolutions of $A'$ and $A''$,

$$
P'_\bullet\to A',
\qquad
P''_\bullet\to A'',
$$

there is a projective resolution $P_\bullet\to A$ in which one can take

$$
P_n=P'_n\oplus P''_n.
$$

The resolutions fit into a degreewise split short exact sequence of complexes.

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

**Proof.** Write the augmentations at both ends as $\varepsilon'_0:P'_0\to A'$ and $\varepsilon''_0:P''_0\to A''$. Projectivity of $P''_0$ lets us lift along $v$ to $s_0:P''_0\to A$. Put $\varepsilon_0=(u\varepsilon'_0,s_0)$. This gives a commuting diagram with exact rows.

$$
\begin{array}{ccccccccc}
0&\to&P'_0&\to&P'_0\oplus P''_0&\to&P''_0&\to&0\\
&&\downarrow\varepsilon'_0&&\downarrow\varepsilon_0&&\downarrow\varepsilon''_0\\
0&\to&A'&\xrightarrow{u}&A&\xrightarrow{v}&A''&\to&0 .
\end{array}
$$

Both outside vertical arrows are epic. The snake lemma gives both $\operatorname{coker}\varepsilon_0=0$ and a short exact sequence of the three kernels.

$$
0\to K'\to K\to K''\to0.
$$

Repeat the construction for this sequence. Compose the epimorphism $P'_1\oplus P''_1\to K$ with the inclusion into $P_0$ for the first differential. At each inductive step, the vertical arrows are composed with compatible kernel inclusions, so the inclusions and projections of the rows form chain maps. The resulting short exact sequence in each degree is the standard split sequence of a direct sum.

Given a morphism between the original short exact sequences, at each step lift the two end maps before lifting the middle one. On the right summand of the middle term, first use the lift on the right. The difference from the required map lands in the left term of the current short exact sequence in the target. Use projectivity of the right summand to lift this difference along the target epimorphism on the left and correct the middle map. Induction then gives a chain map between the short exact sequences of resolutions. $\square$

## I.3 Long exact sequences

**Lemma I.5 (cohomology of a short exact sequence of complexes).** If

$$
0\to C'^\bullet\to C^\bullet\to C''^\bullet\to0
$$

is a short exact sequence of complexes in an abelian category, there is a natural long exact sequence

$$
\cdots\to H^n(C')\to H^n(C)\to H^n(C'')
\xrightarrow{\delta}
H^{n+1}(C')\to\cdots.
$$

**Proof.** Write $Z^n$ for the subobject of cycles and $B^n$ for the subobject of boundaries. Apply the snake lemma to the short exact rows in degrees $n,n+1$ with the differentials as vertical arrows. This gives

$$
0\to Z^n(C')\to Z^n(C)\to Z^n(C'')
\xrightarrow{\partial} C'^{n+1}/B^{n+1}(C')
\to C^{n+1}/B^{n+1}(C).
$$

After pullback along $C^n\times_{C''^n} Z^n(C'')\twoheadrightarrow Z^n(C'')$, the map $\partial$ lifts and then differentiates. Since two successive differentials give zero, its values lie in $H^{n+1}(C')$. If the cycle comes from $d(C''^{n-1})$, lift a preimage along $C^{n-1}\twoheadrightarrow C''^{n-1}$ and take its differential as the lift of the cycle. The next differential is zero, so $\partial$ kills $B^n(C'')$ and descends to $\delta$. The snake lemma gives exactness at $H^n(C'')$ and $H^{n+1}(C')$. At $H^n(C)$, if a cycle maps to a boundary, lift a preimage for the boundary and subtract the differential of this lift from the original cycle. The remaining cycle comes from $C'$. These lifts can be made after pullback along epimorphisms, so the argument holds in every abelian category. Naturality of the snake lemma gives naturality of $\delta$. $\square$

**Theorem I.6 (long exact Ext sequence).** A short exact sequence

$$
0\to B'\to B\to B''\to0
$$

and any $A$ give the long exact sequence

$$
0\to\operatorname{Hom}(A,B')\to\operatorname{Hom}(A,B)
\to\operatorname{Hom}(A,B'')
\to\operatorname{Ext}^1(A,B')\to\cdots.
$$

**Proof.** Take a projective resolution $P_\bullet\to A$. Each $P_n$ is projective, so applying $\operatorname{Hom}(P_n,-)$ degreewise gives a short exact sequence of complexes.

$$
0\to\operatorname{Hom}(P_\bullet,B')
\to\operatorname{Hom}(P_\bullet,B)
\to\operatorname{Hom}(P_\bullet,B'')\to0.
$$

Take cohomology and apply Lemma I.5. $\square$

**Theorem I.7 (long exact Ext sequence in the first variable).** A short exact sequence

$$
0\to A'\to A\to A''\to0
$$

and any $B$ give the long exact sequence

$$
0\to\operatorname{Hom}(A'',B)\to\operatorname{Hom}(A,B)
\to\operatorname{Hom}(A',B)
\to\operatorname{Ext}^1(A'',B)\to\cdots.
$$

**Proof.** By Theorem I.4 take compatible projective resolutions to get a short exact sequence of complexes.

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

This sequence splits in each degree, so applying the additive contravariant functor $\operatorname{Hom}(-,B)$ gives a short exact sequence of cochain complexes.

$$
0\to\operatorname{Hom}(P''_\bullet,B)
\to\operatorname{Hom}(P_\bullet,B)
\to\operatorname{Hom}(P'_\bullet,B)\to0.
$$

Lemma I.5 yields the long exact sequence. $\square$

## I.4 Dimension shifting

**Proposition I.8 (dimension shifting).** If

$$
0\to K\to P\to A\to0
$$

is short exact and $P$ is projective, then for $n\ge1$,

$$
\operatorname{Ext}^{n+1}(A,B)
\cong
\operatorname{Ext}^n(K,B).
$$

**Proof.** Apply Theorem I.7 to the short exact sequence. Projectivity gives

$$
\operatorname{Ext}^m(P,B)=0
$$

for $m>0$. The neighboring terms in the long exact sequence vanish, leaving the natural isomorphism

$$
\operatorname{Ext}^n(K,B)\cong\operatorname{Ext}^{n+1}(A,B).
$$

as required. $\square$

## I.5 The long exact Tor sequence

Suppose moreover that $\mathcal A$ has a right exact bifunctor $\otimes$ and we can use projective resolutions to define its left derived functors $\operatorname{Tor}_i$.

**Theorem I.9.** A short exact sequence

$$
0\to A'\to A\to A''\to0
$$

and any $N$ give a natural long exact sequence

$$
\cdots\to
\operatorname{Tor}_1(A'',N)
\to A'\otimes N
\to A\otimes N
\to A''\otimes N
\to0.
$$

**Proof.** Apply the horseshoe lemma to obtain compatible projective resolutions.

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

In each degree, the sequence consists of the inclusion and projection of a split sum. The additive functor $-\otimes N$ preserves finite direct sums, so tensoring gives a short exact sequence of chain complexes. The homological version of Lemma I.5 gives the long exact Tor sequence. Right exactness computes degree-zero homology as the ordinary tensor product. For a morphism between original short exact sequences, Theorem I.4 constructs comparison maps of resolutions. Proposition I.2 ensures the induced homology maps on each term are independent of the lift. Thus the connecting homomorphisms are natural. $\square$

## I.6 Uses in the main chapters

1. Corollary I.3 gives the independence of the resolution in the definition of Ext in Chapter 8.
2. Proposition 8.5 is a special case of Theorem I.7 and vanishing of Ext on projectives.
3. Theorems I.6–I.8 give the long exact sequences and dimension shifting of Appendix G.
4. Theorem I.9 gives the long exact Tor sequence of Chapter 11.

## Exercises

**Exercise I.1.** Write out degrees $0$ and $1$ in the chain homotopy construction of Proposition I.2.

**Exercise I.2.** Use the snake lemma to prove the short exact sequence of kernels in the horseshoe lemma.

**Exercise I.3.** Let $P_1\to P_0\to A\to0$ begin a projective resolution, and put $K_1=\ker(P_0\to A)$ and $K_2=\ker(P_1\to K_1)$. Use Proposition I.8 to express $\operatorname{Ext}^2(A,B)$ as the cokernel of a map between two ordinary Hom groups. Then consider the case when $P_1\to P_0$ is monic.

**Exercise I.4.** Write the splitting in degree $n$ of the sequence of projective complexes of Theorem I.9 and explain why tensoring preserves exactness in each degree. Give an example of a nonsplit sequence that fails to be exact after tensoring termwise.
