# Chapter 2: Computing with sites, covers, and the sheaf condition

When two open subsets cover a space, compare their restrictions to the intersection. In a finite jointly surjective cover, one member can send several points to the same point of the base. We must also compare its restrictions along the two projections of its self-overlap. We compute this extra condition, then see how it enters the Čech differential and the gluing of continuous maps.

Fix a small site $\mathcal C$ with the requisite fiber products. For a larger test site take a small skeleton as in [Volume I, Appendix A](../volume-1/A_universes_and_size.md).

## 2.1 Matching families for a cover

Let $\{U_i\to U\}_{i\in I}$ be a finite cover in $\mathcal C$, and let $F:\mathcal C^{op}\to\mathbf{Set}$ be a presheaf. Write

$$
U_{ij}=U_i\times_U U_j .
$$

A matching family is a family $(s_i)_{i\in I}$ with $s_i\in F(U_i)$ satisfying

$$
s_i|_{U_{ij}}=s_j|_{U_{ij}}
\quad\text{in }F(U_{ij})
$$

for every $i,j$.

**Proposition 2.1.1 (The equalizer form for a finite cover).** The presheaf $F$ satisfies the sheaf condition for the cover $\{U_i\to U\}$ if and only if the natural diagram

$$
F(U)\longrightarrow
\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_{ij})
$$

exhibits $F(U)$ as the equalizer of the two arrows on the right.

**Proof.** By [the sheaf condition in Volume I](../volume-1/01_sites_and_sheaves.md#13-matching-families-and-the-sheaf-condition), the equalizer of the parallel arrows is the set of matching families. The restriction map on the left is bijective precisely when every matching family has a unique global preimage.

If $F$ takes values in abelian groups, the equalizer is the kernel of the difference of the two arrows. The sheaf condition is equivalent to exactness at $F(U)$ and $\prod_i F(U_i)$ in the sequence below.

$$
0\to F(U)\to\prod_iF(U_i)
\xrightarrow{d^0}
\prod_{i,j}F(U_{ij}),
\qquad
d^0((s_i))=\bigl(\pi_2^*s_j-\pi_1^*s_i\bigr)_{i,j},
$$

Here $\pi_1:U_{ij}\to U_i$ and $\pi_2:U_{ij}\to U_j$ are the two projections.

## 2.2 Self-overlaps and triple intersections in a two-member cover

If the maps in $\{U_1\to U,U_2\to U\}$ are monomorphisms, then $U_i\times_U U_i\cong U_i$, with both projections equal to the identity. Interchanging indices $1$ and $2$ gives the same compatibility condition. Thus the sheaf condition is equivalent to the following natural isomorphism.

$$
F(U)\cong F(U_1)\times_{F(U_1\times_U U_2)} F(U_2).
$$

The next Čech differential uses triple fiber products even when the covering family has a single member. For a presheaf $F$ of abelian groups, write $U_{ijk}=U_i\times_U U_j\times_U U_k$, allowing repeated indices, and define

$$
C^0=\prod_iF(U_i),\qquad
C^1=\prod_{i,j}F(U_{ij}),\qquad
C^2=\prod_{i,j,k}F(U_{ijk})
$$

and

$$
(d^0s)_{ij}=s_j|_{U_{ij}}-s_i|_{U_{ij}},
$$

$$
(d^1t)_{ijk}
=t_{jk}|_{U_{ijk}}
-t_{ik}|_{U_{ijk}}
+t_{ij}|_{U_{ijk}} .
$$

**Example 2.2 (A Čech component on a self-overlap).** Use the cover $\{V,W\}$ of [Volume I, Example 1.6B](../volume-1/01_sites_and_sheaves.md#self-overlaps-for-noninjective-cover-maps) and regard the codomain $\{0,1\}$ as the additive group $\mathbb Z/2$. On the finite discrete test site take $F(A)=\operatorname{Map}(A,\mathbb Z/2)$. Set $s=(f_V,f_W)\in C^0$. The mixed component $(d^0s)_{VW}$ is zero at $(c,1)$, whereas the self-overlap component at $(a,b)$ gives

$$
(d^0s)_{VV}(a,b)=f_V(b)-f_V(a)=1\in\mathbb Z/2.
$$

Hence $s$ does not lie in $\ker d^0$. This coordinate detects the different values at two preimages in the same member of the cover.

**Lemma 2.2.1 (The Čech differential squares to zero).** For every presheaf $F$ of abelian groups, $d^1d^0=0$.

**Proof.** For $s=(s_i)$, compute on $U_{ijk}$.

$$
\begin{aligned}
(d^1d^0s)_{ijk}
&=(s_k-s_j)-(s_k-s_i)+(s_j-s_i)\\
&=0.
\end{aligned}
$$

Each term denotes a section further restricted to $U_{ijk}$. Functoriality of restriction puts all three terms in the same group.

## 2.3 The sheaf condition for representables

Let $T\in\mathbf{CHaus}$ and set

$$
h_T(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,T).
$$

On the compact Hausdorff site used in condensed mathematics, a cover can be taken to be a finite family $\{S_i\to S\}$ such that the induced map $\coprod_iS_i\to S$ is surjective.

**Proposition 2.3.1 (Representable presheaves on the compact Hausdorff site are sheaves).** For every $T\in\mathbf{CHaus}$, $h_T$ is a sheaf.

**Proof.** Let $\{S_i\to S\}$ be a cover and let $f_i:S_i\to T$ be a matching family. Since $\coprod_iS_i\to S$ is surjective, there is at most one set map $f:S\to T$ with $f|_{S_i}=f_i$. The matching condition says that if $x_i\in S_i$ and $x_j\in S_j$ map to the same $x\in S$, then $f_i(x_i)=f_j(x_j)$. Thus $f$ is well defined.

It remains to prove continuity. The finite coproduct $\coprod_iS_i$ is compact Hausdorff. The map

$$
q:\coprod_iS_i\to S
$$

is a continuous surjection from a compact space onto a Hausdorff space. It is closed and therefore a quotient map. The composite $f\circ q$ agrees with $f_i$ on each $S_i$, so it is continuous. The quotient topology for $q$ now gives continuity of $f$. Thus every matching family has a unique gluing and $h_T$ is a sheaf.

The proof explains why representables are sheaves in condensed mathematics: compactness, the Hausdorff condition, and the definition of covers together give the quotient map needed for gluing.

## 2.4 Comparison with a basis subsite

To recover sections from a smaller test site, determine how to compare their restrictions to a double intersection. If the intersection belongs to the test site, compute the equalizer there. Otherwise, cover the intersection by test objects and check the restrictions on the cover.

**Theorem 2.4.1 (Comparison with a stable basis subsite, finite version).** Suppose $\mathcal C$ has finite fiber products and its topology is generated by finite covering families. Let $i:\mathcal D\hookrightarrow\mathcal C$ be a full subcategory with the induced topology, and suppose every $U\in\mathcal C$ has a finite cover by objects of $\mathcal D$. Assume also that $D_a\times_U D_b$ belongs to $\mathcal D$ whenever $D_a,D_b\in\mathcal D$. Then restriction is an equivalence

$$
i^\ast:\operatorname{Sh}(\mathcal C)\xrightarrow{\sim}
\operatorname{Sh}(\mathcal D).
$$

**Proof.** The comparison theorem for the induced topology in [Volume I, Appendix B](../volume-1/B_site_comparison_theorem.md) gives the equivalence under the covering hypothesis, with quasi-inverse given by the limit of sections over $\mathcal D/U$. If $\{D_a\to U\}$ is a chosen $\mathcal D$-cover, every double intersection lies in $\mathcal D$, so the quasi-inverse $\widetilde H$ satisfies

$$
\widetilde H(U)
\cong
\operatorname{Eq}\left(
\prod_a H(D_a)
\rightrightarrows
\prod_{a,b}H(D_a\times_U D_b)
\right).
$$

Here we use the sheaf condition for $\widetilde H$ on $\mathcal C$. The values on test objects come from $H$.

For example, take $\mathcal C=\mathbf{CHaus}$ and $\mathcal D=\mathbf{ProFin}$. A double intersection is a closed subspace of $D_a\times D_b$ since $U$ is Hausdorff, so it is profinite. For $\mathcal D=\mathbf{ED}$ use the general comparison in Appendix B. Choose a cover of each double intersection by test objects. The two restrictions agree on the intersection if they agree on this cover, by uniqueness in the sheaf condition for $\widetilde H$.

## 2.5 From local matching to a smaller test site

The matching object for a finite cover is an equalizer. Functoriality of restriction makes the Čech differential square to zero. To glue compact Hausdorff representables, we also use that a jointly surjective family gives a quotient map. Stable basis comparison uses covers, intersections, and common refinements to recover a sheaf on $\mathcal C$ from data on $\mathcal D$. On the extremally disconnected side we may need an extra cover to compare restrictions to an intersection. Chapter 3 uses similar finite-complex calculations on projective resolutions, this time to compute Ext and Tor.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-2)

<div data-mb-exercise="v4-2-1">

**Exercise 2.1.** For a cover by three objects, write down $C^0,C^1,C^2$ and the two Čech differentials.

</div>

<div data-mb-exercise="v4-2-2">

**Exercise 2.2.** Identify where compactness and the Hausdorff condition are used in Proposition 2.3.1.

</div>

<div data-mb-exercise="v4-2-3">

**Exercise 2.3.** Suppose matching families on two $\mathcal D$-covers agree after pullback to a common refinement. Prove that they define the same section of $\widetilde H(U)$.

</div>

<div data-mb-exercise="v4-2-4">

**Exercise 2.4.** In Example 2.2, change only $f_V(b)$ to $0$. List the elements of $V\times_U V$, check the gluing condition for this new family, and give the global function.

</div>
