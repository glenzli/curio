# Chapter 7 — Free Objects and Projective Generators

Chapter 6 proved that evaluation $A\mapsto A(E)$ preserves short exact sequences for an extremally disconnected space $E$. To use this observation in homological algebra, we need a condensed abelian group representing evaluation. The free-object adjunction and the Yoneda lemma give $\operatorname{Hom}(\mathbb Z[\underline E],A)\cong A(E)$, so exactness of evaluation is exactly projectivity of $\mathbb Z[\underline E]$.

To construct a projective resolution of any condensed abelian group, turn its sections on extremally disconnected test objects into linear generator maps, then take the kernel of the map from their direct sum. Section 7.6 turns this procedure into the differential of a complex.

## 7.1 The free abelian group functor

For ordinary sets there is a free abelian group functor

$$
\mathbb Z[-]:\mathbf{Set}\to\mathbf{Ab},
$$

left adjoint to the forgetful functor

$$
U:\mathbf{Ab}\to\mathbf{Set}.
$$

Thus for a set $X$ and abelian group $A$ there is a natural bijection

$$
\operatorname{Hom}_{\mathbf{Ab}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{Set}}(X,U(A)).
$$

The free objects in condensed abelian groups give the sheaf version of this adjunction.

## 7.2 Constructing free condensed abelian groups

For $X\in\mathbf{CondSet}$, first define the presheaf

$$
P_X:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}
$$

by

$$
P_X(S)=\mathbb Z[X(S)].
$$

Restriction along $g:S'\to S$ sends the basis element $[x]$ to $[g^*x]$ and extends $\mathbb Z$-linearly. Even when $X$ is a sheaf, $P_X$ may be only a presheaf. For example, if $X=\underline *$, all its values are $\mathbb Z$. In particular, the nonzero value at the empty space violates the sheaf condition for the empty cover.

**Definition 7.1.** The free condensed abelian group on a condensed set $X$ is the sheafification of $P_X$.

$$
\mathbb Z[X]=a(P_X),
$$

Here

$$
a:\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})
\to
\mathbf{CondAb}
$$

is the sheafification functor.

**Proposition 7.2.** The functor

$$
\mathbb Z[-]:\mathbf{CondSet}\to\mathbf{CondAb}
$$

is left adjoint to the forgetful functor

$$
U:\mathbf{CondAb}\to\mathbf{CondSet}.
$$

That is, there is a natural bijection

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)).
$$

**Proof.** The universal property of sheafification gives

$$
\operatorname{Hom}_{\mathbf{CondAb}}(a(P_X),A)
\cong
\operatorname{Hom}_{\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})}(P_X,A).
$$

A morphism on the right is determined by the images of the generators $[x]$ at every test object. Compatibility of these images with restriction makes the required naturality equality hold on generators and hence on their linear combinations. Thus giving a morphism on the right is equivalent to giving a natural transformation

$$
X\to U(A).
$$

or an element of

$$
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)).
$$

Naturality follows from the objectwise adjunction and the universal property of sheafification. $\square$

## 7.3 Free objects on representables

For $S\in\mathbf{CHaus}$, write $\underline S=h_S$. The Yoneda lemma and Proposition 7.2 give the following.

**Proposition 7.3.** For every $A\in\mathbf{CondAb}$, there is a natural isomorphism

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong
A(S).
$$

**Proof.**

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(\underline S,U(A))
\cong
U(A)(S)
=A(S),
$$

The second isomorphism is the Yoneda lemma. $\square$

This isomorphism takes a linear morphism to its value at $S$ on the generator $[\operatorname{id}_S]$, so it preserves addition. We can construct such a linear morphism by first gluing local sections.

### A linear section of the even–odd cover

**Example 7.3A.** Take the even–odd cover from the [beginning of Chapter 6](06_extremally_disconnected_spaces.md), and write $P=S_{\rm e}\sqcup S_{\rm o}$ and $q:P\to S$. Both branches share $\infty$ in $S$ and have separate limit points $\infty_{\rm e},\infty_{\rm o}$ in $P$. Chapter 6 showed that $q$ has no continuous section. We now construct a linear section of $\mathbb Z[\underline q]$.

Write $F(T)=\mathbb Z[\underline T]$ for brevity. The inclusions $j_{\rm e},j_{\rm o}$ of the branches into $P$ give Dirac sections $[j_{\rm e}]\in F(P)(S_{\rm e})$ and $[j_{\rm o}]\in F(P)(S_{\rm o})$, respectively. Write $\delta_{\rm e},\delta_{\rm o}$ for the Dirac elements of $F(P)(*)$ at the two limit points. In the following formula a $\delta$ denotes the corresponding constant section pulled back from a point.

$$
\begin{aligned}
a_{\rm e}&=[j_{\rm e}]-\delta_{\rm e}+\delta_{\rm o},\\
a_{\rm o}&=[j_{\rm o}].
\end{aligned}
$$

Both sections have value $\delta_{\rm o}$ on the overlap $\{\infty\}$ and hence glue to an $a\in F(P)(S)$. Proposition 7.3 turns $a$ into $s:F(S)\to F(P)$. Under $F(q)$ the difference of the limit points cancels, so the restriction of $F(q)(a)$ to each branch is its Dirac section. Thus $F(q)(a)$ is the Dirac section of $\operatorname{id}_S$, or equivalently $F(q)\circ s=\operatorname{id}_{F(S)}$.

This computes a section of a particular surjection. To prove that $F(S)$ is projective, we would have to check lifting against every epimorphism. The next section uses exactness of evaluation to do this for extremally disconnected parameter spaces.

## 7.4 Projective objects from extremally disconnected spaces

**Definition 7.4.** An object $P$ of an abelian category $\mathcal A$ is projective if the functor

$$
\operatorname{Hom}_{\mathcal A}(P,-):\mathcal A\to\mathbf{Ab}
$$

is exact.

**Theorem 7.5.** If $E$ is extremally disconnected compact Hausdorff, then

$$
\mathbb Z[\underline E]
$$

is projective in $\mathbf{CondAb}$.

**Proof.** By Proposition 7.3,

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline E],-)
\cong
\operatorname{ev}_E.
$$

Theorem 6.11 shows that $\operatorname{ev}_E$ is exact. Hence $\mathbb Z[\underline E]$ is projective. $\square$

## 7.5 Enough projectives

**Definition 7.6.** An abelian category $\mathcal A$ has enough projectives if for every object $A\in\mathcal A$ there is a projective object $P$ and an epimorphism

$$
P\to A.
$$

**Theorem 7.7.** The category $\mathbf{CondAb}$ has enough projectives. More precisely, each $A\in\mathbf{CondAb}$ has an epimorphism of the form

$$
\bigoplus_{\alpha}\mathbb Z[\underline{E_\alpha}]
\to A
$$

where every $E_\alpha$ is extremally disconnected compact Hausdorff.

**Proof.** Take a direct sum over all pairs $(E,a)$, with $E$ running through a set of representatives of extremally disconnected compact Hausdorff spaces and $a\in A(E)$. By Proposition 7.3 each such $a$ corresponds to a morphism

$$
\mathbb Z[\underline E]\to A.
$$

Together these morphisms give

$$
\Phi:\bigoplus_{(E,a)}\mathbb Z[\underline E]\to A.
$$

To show that $\Phi$ is epic, use the local criterion for sheaf epimorphisms. Take $S\in\mathbf{CHaus}$ and $b\in A(S)$. Theorem 6.9 gives an extremally disconnected cover $q:E\to S$. Restrict to obtain

$$
q^*b\in A(E).
$$

We may first replace $E$ by its representative in the chosen skeleton via an isomorphism. The direct sum then has a term indexed by $(E,q^*b)$, in which $[\operatorname{id}_E]$ supplies a section mapping to $q^*b$. The local lifting criterion makes $\Phi$ epic. Hom out of the direct sum is the product of the individual Hom functors. Products preserve surjectivity in $\mathbf{Ab}$, so the direct sum is projective. $\square$

**Remark 7.8.** The indexing set of the direct sum is $\coprod_E A(E)$ with $E$ running through the chosen skeleton of $\mathbf{ED}_\kappa$. By Proposition A.4 its object set is $\mathcal U$-small, so the disjoint union is $\mathcal U$-small.

**Corollary 7.9 (compact projective generators).** The objects $\mathbb Z[\underline E]$ for $E\in\mathbf{ED}_\kappa$ form a family of compact projective generators. Compactness means that $\operatorname{Hom}(\mathbb Z[\underline E],-)$ preserves small filtered colimits.

**Proof.** Theorems 7.5 and 7.7 give projectivity and generation. By Appendix B, condensed abelian groups are equivalent to abelian-group-valued presheaves on $\mathbf{ED}_\kappa$ taking finite disjoint unions to products. Finite products in $\mathbf{Ab}$ are finite direct sums and thus commute with small colimits. Hence pointwise small colimits on extremally disconnected test objects still satisfy the sheaf condition of Corollary B.3 and give the colimits of condensed abelian groups. Therefore $\operatorname{ev}_E$ preserves small filtered colimits and Proposition 7.3 gives compactness. $\square$

## 7.6 Projective resolutions

Theorem 7.7 lets us construct a projective resolution of any condensed abelian group $A$. First take an epimorphism

$$
P_0\to A,
$$

Let $K_1=\ker(P_0\to A)$. Then take an epimorphism

$$
P_1\to K_1.
$$

Compose $P_1\to K_1$ with $K_1\hookrightarrow P_0$ to get $d_1$. Write $d_0$ for the augmentation $P_0\to A$. Recursively compose an epimorphism $P_n\to K_n=\ker d_{n-1}$ with the kernel inclusion to obtain $d_n:P_n\to P_{n-1}$. Then $d_{n-1}d_n=0$ and $\operatorname{im}d_n=\ker d_{n-1}$. This gives the exact augmented chain complex

$$
\cdots\to P_2\to P_1\to P_0\to A\to 0,
$$

with each $P_i$ projective.

For homology calculations, $P_\bullet$ contains only projective terms in degrees $n\ge0$. The augmentation $P_0\to A$ identifies $H_0(P_\bullet)\cong A$ and the higher homology vanishes. Chapter 8 uses this resolution to define $\operatorname{Ext}$.

## 7.7 The objects representing evaluation

Free condensed abelian groups extend the Yoneda evaluation formula to

$$
\operatorname{Hom}(\mathbb Z[\underline S],A)\cong A(S).
$$

For extremally disconnected $S=E$, evaluation is exact, so $\mathbb Z[\underline E]$ is projective. Extremally disconnected covers let a direct sum of these objects surject onto any $A$. Repeatedly covering the kernels gives a projective resolution. Chapter 8 can therefore use the representing objects to detect exactness and define $\operatorname{Ext}$ without assuming objectwise cokernels.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-7)

<div data-mb-exercise="v1-7-1">

**Exercise 7.1.** Construct both directions of the natural bijection of Proposition 7.2 and check that they are inverse.

</div>

<div data-mb-exercise="v1-7-2">

**Exercise 7.2.** Let $E$ be extremally disconnected. Use Theorem 6.11 to prove directly that $\mathbb Z[\underline E]$ is projective.

</div>

<div data-mb-exercise="v1-7-3">

**Exercise 7.3.** In the proof of Theorem 7.7, explain in detail why local lifting makes $\Phi$ a sheaf epimorphism.

</div>

<div data-mb-exercise="v1-7-4">

**Exercise 7.4.** Prove that the direct sum of a small family of projective objects in an abelian category is projective whenever the direct sum exists. Explain how to assemble the lifts on summands into one lift.

</div>

<div data-mb-exercise="v1-7-5">

**Exercise 7.5.** Keep the notation of Example 7.3A. Let $i:F(*)\to F(P)$ send the point generator to $\delta_{\rm e}-\delta_{\rm o}$. Use the matching condition at $\infty$ to show that $F(q)$ is the cokernel of $i$, and construct a left inverse of $i$. Deduce the kernel of $F(q)$.

</div>
