# Chapter 3: Computing Ext and Tor with projective resolutions

To compute Ext, resolve the first variable by projectives, apply the contravariant Hom functor, and take cohomology. To compute Tor, tensor such a resolution and take homology. The comparison theorem gives independence of the resolution, projectivity gives higher vanishing, and the horseshoe and snake constructions give connecting maps. These facts justify reading the kernel and cokernel of a two-term complex as the desired outputs.

Volume I constructs projective generators in $\mathbf{CondAb}$ and $\mathbf{CondMod}_R$. For a condensed commutative ring $R$, the relative tensor product is right exact. Projective $R$-modules are flat, so projective resolutions compute Tor.
[Projective resolutions](../volume-1/07_free_objects_and_projectives.md#76-projective-resolutions) ·
[Condensed modules](../volume-1/10_condensed_modules.md) · [Derived tensor products](../volume-1/11_derived_tensor_and_tor.md)

We prove the general rules, then use $0\to\underline{\mathbb Z}\xrightarrow{n}\underline{\mathbb Z}
\to\underline{\mathbb Z/n}\to0$ to compute Ext and Tor for $n\ne0$. The case $n=0$ calls for a different resolution.

## 3.1 Definition and well-definedness of Ext

Let $M,A\in\mathbf{CondAb}$. Choose a projective resolution

$$
\cdots\to P_2\to P_1\to P_0\to M\to0.
$$

and define

$$
\operatorname{Ext}^i_{\mathbf{CondAb}}(M,A)
=H^i\operatorname{Hom}_{\mathbf{CondAb}}(P_\bullet,A),
$$

where $\operatorname{Hom}(P_\bullet,A)$ denotes the cochain complex

$$
0\to\operatorname{Hom}(P_0,A)
\to\operatorname{Hom}(P_1,A)
\to\operatorname{Hom}(P_2,A)\to\cdots .
$$

**Proposition 3.1.1 (Independence of the resolution).** Up to natural isomorphism, these groups are independent of the choice of projective resolution.

**Proof.** Given two projective resolutions $P_\bullet\to M$ and $Q_\bullet\to M$, put $P_{-1}=Q_{-1}=M$ and call the arrows from degree zero to degree $-1$ the augmentations. First construct chain maps lifting $\operatorname{id}_M$ in both directions.

$$
P_\bullet\to Q_\bullet,\qquad Q_\bullet\to P_\bullet.
$$

Projectivity of $P_0$ lifts $P_0\to M$ along $Q_0\twoheadrightarrow M$ to $f_0:P_0\to Q_0$. Once $f_n$ has been constructed, $f_n d_P$ lands in the cycles of $Q_n$, since $d_Q f_n d_P=f_{n-1}d_P^2=0$. When $n=0$, use the augmentation identity. Exactness gives the surjection $Q_{n+1}\twoheadrightarrow \ker(d_Q:Q_n\to Q_{n-1})$. Projectivity of $P_{n+1}$ then gives the desired $f_{n+1}$. Interchange the two resolutions to construct the chain map in the reverse direction.

Let $f,g:P_\bullet\to Q_\bullet$ be two such lifts. Put $h_{-1}=0$ and suppose $h_0,\ldots,h_{n-1}$ have been chosen so that $f_k-g_k=d_Qh_k+h_{k-1}d_P$ for $k<n$. Then

$$
r_n=f_n-g_n-h_{n-1}d_P:P_n\longrightarrow Q_n
$$

lies in the kernel of the augmentation when $n=0$, since the two maps agree after augmentation. For $n\ge1$, the chain-map condition and the preceding homotopy equation give

$$
d_Qr_n
=(f_{n-1}-g_{n-1}-d_Qh_{n-1})d_P
=h_{n-2}d_P^2=0 .
$$

Thus $r_n$ lifts along the surjection from $Q_{n+1}$ onto that kernel, giving $h_n$. Induction gives $f-g=d_Qh+hd_P$. In either order, the two comparison maps compose to a lift of $\operatorname{id}_M$, so each composite is homotopic to the corresponding identity chain map. Applying $\operatorname{Hom}(-,A)$ and taking cohomology gives inverse isomorphisms. Changing the lifts gives the same isomorphism. Applying the same induction to lifts of general morphisms shows naturality in $M$.

## 3.2 Ext vanishing for projectives

**Proposition 3.2.1.** If $P$ is projective in $\mathbf{CondAb}$, then for every $A$,

$$
\operatorname{Ext}^i(P,A)=0,\qquad i>0.
$$

**Proof.** Take the projective resolution

$$
0\to P\xrightarrow{\operatorname{id}}P\to0
$$

concentrated in degree $0$. The complex for $\operatorname{Hom}(P,A)$ is then concentrated in degree $0$, so all higher cohomology groups are $0$.

More concretely, if $E$ is extremally disconnected, Volume I proves that the free condensed abelian group

$$
\mathbb Z[\underline E]
$$

is projective. Hence

$$
\operatorname{Ext}^i(\mathbb Z[\underline E],A)=0
\quad(i>0).
$$

The projectivity argument uses that a surjection $B\to C$ of condensed abelian groups is still surjective after evaluation at an extremally disconnected $E$, giving $B(E)\to C(E)$. We also have

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline E],A)
\cong A(E).
$$

## 3.3 Formulas from a two-term projective resolution

Suppose

$$
0\to P_1\xrightarrow{d}P_0\to M\to0
$$

is a projective resolution of $M$. For any $A$, define

$$
d^\vee:\operatorname{Hom}(P_0,A)\to\operatorname{Hom}(P_1,A),
\qquad
d^\vee(f)=f\circ d .
$$

**Proposition 3.3.1.** There are natural isomorphisms

$$
\operatorname{Hom}(M,A)\cong\ker d^\vee,
$$

$$
\operatorname{Ext}^1(M,A)\cong\operatorname{coker}d^\vee,
$$

and

$$
\operatorname{Ext}^i(M,A)=0\qquad(i\ge2).
$$

**Proof.** Apply $\operatorname{Hom}(-,A)$ termwise to the projective resolution $P_1\to P_0$. This gives the cochain complex computing global $\operatorname{RHom}(M,A)$

$$
0\to\operatorname{Hom}(P_0,A)
\xrightarrow{d^\vee}
\operatorname{Hom}(P_1,A)\to0
$$

whose degree-$0$ cohomology is $\ker d^\vee$. This consists exactly of the maps $P_0\to A$ that factor through $P_0\to M$, namely $\operatorname{Hom}(M,A)$. Degree-$1$ cohomology is the cokernel. The complex has no higher terms.

To compute $\operatorname{Ext}^1$ by hand, find a short projective resolution and compute the cokernel of the resulting homomorphism between two Hom groups.

## 3.4 Dimension shifting and the long exact sequence

Suppose

$$
0\to K\to P\to M\to0
$$

is exact and $P$ is projective. For any $A$ and $n\ge1$, there is a dimension-shifting isomorphism

$$
\operatorname{Ext}^{n+1}(M,A)\cong
\operatorname{Ext}^n(K,A).
$$

**Proof.** The short exact sequence gives the long exact sequence in Ext

$$
\cdots\to
\operatorname{Ext}^n(P,A)\to
\operatorname{Ext}^n(K,A)\to
\operatorname{Ext}^{n+1}(M,A)\to
\operatorname{Ext}^{n+1}(P,A)\to\cdots .
$$

By Proposition 3.2.1, $\operatorname{Ext}^m(P,A)=0$ for $m>0$. The middle arrow is therefore an isomorphism.

To compute the connecting homomorphism, use the horseshoe lemma to choose a degreewise split short exact sequence of projective resolutions. The functor $\operatorname{Hom}(-,A)$ reverses it to a short exact sequence of cochain complexes. Take the cohomology connecting map.
[The chain-level construction in Appendix I](../volume-1/I_horseshoe_and_derived_functor_formalism.md)

## 3.5 Definition and vanishing of Tor

Let $R$ be a condensed commutative ring and let $M,N\in\mathbf{CondMod}_R$. Choose a projective resolution $P_\bullet\to M$ and define

$$
\operatorname{Tor}_i^R(M,N)
=H_i(P_\bullet\otimes_RN).
$$

As for Ext, comparison maps between projective resolutions are unique up to chain homotopy, so this is independent of the resolution. Flatness of projective objects is also used here to ensure that projective resolutions compute the derived tensor product.

**Proposition 3.5.1 (Tor vanishing for flat objects).** If $M$ is a flat $R$-module, then

$$
\operatorname{Tor}_i^R(M,N)=0
\qquad(i>0)
$$

for every $N$.

**Proof.** First show that the second variable can be resolved. Take projective resolutions $P_\bullet,Q_\bullet$ of $M,N$ and consider the first-quadrant double complex $P_\bullet\otimes_RQ_\bullet$. Take homology in the two directions. By flatness of the projectives, one spectral sequence first reduces $Q_\bullet$ to $N$ and gives $H_i(P_\bullet\otimes_RN)$. The other first reduces $P_\bullet$ to $M$ and gives $H_i(M\otimes_RQ_\bullet)$. Both converge to the homology of the same total complex. Thus a projective resolution in either variable computes Tor.

If $M$ is flat, the functor $M\otimes_R-$ preserves exactness. Thus the resolution $Q_\bullet\to N$ is still exact in positive degrees after tensoring, and $H_i(M\otimes_RQ_\bullet)=0$ for $i>0$. The balanced computation gives the assertion.

**Proposition 3.5.2 (Tor from a short projective resolution).** If

$$
0\to P_1\xrightarrow{d}P_0\to M\to0
$$

is a projective resolution of an $R$-module, then

$$
\operatorname{Tor}_1^R(M,N)\cong
\ker(P_1\otimes_RN\to P_0\otimes_RN),
$$

$$
M\otimes_RN\cong
\operatorname{coker}(P_1\otimes_RN\to P_0\otimes_RN),
$$

and $\operatorname{Tor}_i^R(M,N)=0$ for $i\ge2$.

**Proof.** The complex $P_\bullet\otimes_RN$ has terms only in degrees $1$ and $0$. Its first homology is the kernel, its zeroth homology is the cokernel, and there are no higher terms. Right exactness of the tensor product identifies the zeroth homology with $M\otimes_RN$.

## 3.6 Worked example：$\underline{\mathbb Z/n}$

Fix $n\ne0$. The point $*$ is extremally disconnected, so $\underline{\mathbb Z}=\mathbb Z[\underline *]$ is projective in $\mathbf{CondAb}$. By [exactness of condensation for discrete groups](../volume-1/08_exactness_and_first_ext.md#85-differences-from-ordinary-abelian-groups), the multiplication-by-$n$ resolution of ordinary abelian groups goes to the projective resolution

$$
0\to\underline{\mathbb Z}
\xrightarrow{\,n\,}\underline{\mathbb Z}
\to\underline{\mathbb Z/n}\to0.
$$

For $A\in\mathbf{CondAb}$, the representing formula $\operatorname{Hom}(\underline{\mathbb Z},A)=A(*)$ turns the Hom complex into

$$
A(*)\xrightarrow{\,n\,}A(*).
$$

Taking cohomology gives

$$
\operatorname{Hom}(\underline{\mathbb Z/n},A)
=A(*)[n]:=\ker(n:A(*)\to A(*)),
$$

$$
\operatorname{Ext}^1(\underline{\mathbb Z/n},A)
=A(*)/nA(*),
\qquad
\operatorname{Ext}^i=0\quad(i\ge2).
$$

Tensor the resolution by $N$ in the category of $\underline{\mathbb Z}$-modules. Both projective terms give $N$, and the differential is still multiplication by $n$. Proposition 3.5.2 thus gives an isomorphism of condensed abelian groups

$$
\operatorname{Tor}_1^{\underline{\mathbb Z}}
(\underline{\mathbb Z/n},N)
\cong N[n],
$$

where $N[n]:=\ker(n:N\to N)$. Also,

$$
\underline{\mathbb Z/n}\otimes N
\cong N/nN,
\qquad
\operatorname{Tor}_i=0\quad(i\ge2).
$$

If $A=N=\underline{\mathbb Z/m}$ with $m\ge1$ and $g=\gcd(m,n)$, the kernel and cokernel are isomorphic to the appropriate versions of $\underline{\mathbb Z/g}$ for their types. Ext returns the global sections $\mathbb Z/g$. Tor returns the condensed group $\underline{\mathbb Z/g}$. For $n=0$, the zero map cannot be the first monomorphism of the projective resolution. In this case $\underline{\mathbb Z/0}=\underline{\mathbb Z}$ is itself projective and flat, and the resolution concentrated in degree zero gives vanishing of all positive Ext and Tor.

## 3.7 The category of the resolution determines the answer

Evaluation at extremally disconnected objects helps construct projective generators. Knowing $M(E)$ alone does not give Ext. One must still compute kernels and relations in $\mathbf{CondAb}$ or $\mathbf{CondMod}_R$. Resolutions of ordinary topological vector spaces are taken in a different category. For objects already in a solid, analytic, or liquid subcategory, the tensor product typically also involves localization. Chapters 4 and 5 use the failure for ordinary infinite products to show why the $\otimes_R$ of this section cannot simply be carried over.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-3)

<div data-mb-exercise="v4-3-1">

**Exercise 3.1.** Let $S$ be a finite set. Prove $\operatorname{Ext}^i(\mathbb Z[\underline S],A)=0$ for $i>0$.

</div>

<div data-mb-exercise="v4-3-2">

**Exercise 3.2.** Given a two-term projective resolution, write down the short exact extension corresponding to an element of $\operatorname{Ext}^1(M,A)$. Verify that changing its representative in the cokernel gives an equivalent extension.

</div>

<div data-mb-exercise="v4-3-3">

**Exercise 3.3.** Suppose $M$ has a projective resolution of length $n$. Prove that $\operatorname{Ext}^i(M,A)=0$ for $i>n$.

</div>
