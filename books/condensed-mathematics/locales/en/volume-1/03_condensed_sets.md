# Chapter 3 — Condensed Sets

For a topological space $T$, the test functor $S\mapsto\operatorname{Cont}(S,T)$ records continuity and restriction along maps of test spaces. Gluing over finite jointly surjective covers imposes a further condition on its values. Chapter 2 used quotient maps to establish this gluing. We can now define an object directly by its behavior on compact Hausdorff test spaces, and compare representable spaces, discrete sets, and arbitrary topological spaces within one category.

We must state the size and full faithfulness bounds precisely. The test objects are fixed in $\mathbf{CHaus}_\kappa$, and the resulting functor is guaranteed to recover all maps only between the corresponding $\kappa$-compactly generated spaces. The governing identity is

$$
\mathbf{CondSet}_\kappa
=
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}}).
$$

Throughout this chapter we work at the $\kappa$-level fixed in Appendix A. We suppress the subscripts on $\mathbf{CHaus}_\kappa$ and $\mathbf{CondSet}_\kappa$.

## 3.1 Definition

**Definition 3.1.** A condensed set is a set-valued sheaf on the site

$$
(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}})
$$

so it is a contravariant functor

$$
X:\mathbf{CHaus}_\kappa^{\operatorname{op}}\to \mathbf{Set}_{\mathcal U}
$$

such that for every finite jointly surjective cover

$$
\{S_i\to S\}_{i=1}^n,\qquad n\ge0,
$$

the sequence

$$
X(S)\longrightarrow \prod_{i=1}^n X(S_i)
\rightrightarrows
\prod_{i,j}X(S_i\times_S S_j)
$$

is an equalizer in $\mathbf{Set}$.

We denote the category of condensed sets by

$$
\mathbf{CondSet}.
$$

If $n=0$, then $S=\varnothing$, and the formula gives the necessary condition $X(\varnothing)=*$.

**Remark 3.2.** The set $X(S)$ consists of sections parametrized by $S$. A change of parameters along $T\to S$ pulls back sections along $X(S)\to X(T)$. The equalizer recovers the global section from a compatible local family.

### Combining a covering family into one surjection

**Proposition 3.2A (explicit criterion for a condensed sheaf).** A set-valued presheaf $F$ on the compact Hausdorff test site is a sheaf if and only if it meets both of the following conditions.

1. For every finite family $(S_i)_i$, the restriction map $F(\coprod_i S_i)\to\prod_i F(S_i)$
   is bijective. The empty family gives $F(\varnothing)\cong *$.
2. For every continuous surjection $q:P\to S$, the following is an equalizer. The parallel arrows are induced by the two projections of the fiber product.

   $$
   F(S)\xrightarrow{q^*} F(P)\rightrightarrows F(P\times_S P).
   $$

**Proof.** If $F$ is a sheaf, the second condition is the sheaf condition for a single-member cover. The empty cover gives $F(\varnothing)\cong *$. For the cover by inclusions of the summands of $P=\coprod_i S_i$, the two projections within a summand coincide and distinct summands intersect in the empty space. Every family of sections therefore matches, and unique gluing gives the first condition.

Conversely, let $\{S_i\to S\}_i$ be any finite jointly surjective cover. If the index set is empty, then $S=\varnothing$ and the first condition gives the result. Otherwise set $P=\coprod_i S_i$. The induced map $q:P\to S$ is surjective, and the two summand indices decompose the fiber square into a finite disjoint union.

$$
P\times_S P\cong\coprod_{i,j}(S_i\times_S S_j).
$$

Apply the first condition to $P$ and $P\times_S P$. In coordinate $(i,j)$ the two arrows of the second condition then restrict $s_i$ and $s_j$ to $S_i\times_S S_j$, respectively. The equalizer thus expresses exactly the matching condition of Definition 3.1. $\square$

Profinite spaces are closed under finite disjoint unions and fiber products, so the same proof applies to the profinite site with finite jointly surjective covers. This is the form used in Definition 1.2 of Scholze's lectures. [Source references](SOURCES.md#sources-by-chapter)

**Counterexample 3.2B (single-member covers cannot detect disjoint unions).** Set $F(S)=\{0,1\}$ for every nonempty $S$, use identity restrictions between nonempty objects, and take $F(\varnothing)=*$. A single surjection onto a nonempty target has nonempty source and fiber square, so all the arrows in the equalizer diagram are identities. For an empty target the diagram consists of identities on a singleton. For the cover of a two-point space by its two singleton subspaces, however, every pair of values matches, while $F(\{0,1\})\to F(*)\times F(*)$ is the diagonal. Thus $(0,1)$ cannot be glued.

## 3.2 Representable condensed sets

By Theorem 2.8, every object of $\mathbf{CHaus}$ gives a condensed set.

**Definition 3.3.** For $K\in\mathbf{CHaus}$, write

$$
\underline K=h_K,
\qquad
\underline K(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,K).
$$

This is the condensed set represented by the compact Hausdorff space $K$.

**Proposition 3.4.** The functor

$$
\mathbf{CHaus}\to \mathbf{CondSet},
\qquad
K\mapsto \underline K
$$

is fully faithful.

**Proof.** The Yoneda formula of Section 1.1 gives a natural bijection in the presheaf category.

$$
\operatorname{Hom}_{\widehat{\mathbf{CHaus}}}(h_K,h_L)
\cong h_L(K)
=\operatorname{Hom}_{\mathbf{CHaus}}(K,L).
$$

Since $h_K$ and $h_L$ are sheaves and sheaves form a full subcategory of presheaves, this is still the set of natural transformations between them in the sheaf category. Hence the functor is fully faithful. $\square$

**Remark 3.5.** For every condensed set $X$, Yoneda also gives $\operatorname{Hom}_{\mathbf{CondSet}}(\underline S,X)\cong X(S)$. Chapter 7 extends this representation to free condensed abelian groups.

## 3.3 Condensed sets arising from topological spaces

This construction can also take a topological space beyond the compact Hausdorff category as its target.

**Definition 3.6.** Let $T$ be a $\mathcal U$-small topological space. Define the presheaf

$$
\underline T:\mathbf{CHaus}^{\operatorname{op}}\to \mathbf{Set}
$$

by

$$
\underline T(S)=\operatorname{Cont}(S,T),
$$

where $\operatorname{Cont}$ denotes the set of continuous maps. For a continuous map $f:S'\to S$, restriction is precomposition.

$$
\underline T(S)\to \underline T(S'),
\qquad
\varphi\mapsto \varphi\circ f.
$$

**Proposition 3.7.** For any $\mathcal U$-small topological space $T$, the presheaf $\underline T$ is a condensed set.

**Proof.** A continuous map to $T$ from a finite disjoint union is determined uniquely by continuous maps on the summands, and there is a unique map from the empty space to $T$. This gives the first condition of Proposition 3.2A. For a continuous surjection $q:P\to S$, if a continuous map $g:P\to T$ has equal restrictions along the two projections from $P\times_S P$, then $g$ is constant on each fiber, giving a unique factorization $g=\varphi\circ q$. Lemma 2.6 makes $q$ a quotient map, so $\varphi$ is continuous. This gives the second condition. $\square$

**Remark 3.8.** The compact Hausdorff hypothesis in Proposition 3.7 concerns the test space $S$. The proof allows any topological target $T$.

## 3.4 Discrete sets

**Definition 3.9.** Let $A$ be a $\mathcal U$-small set with the discrete topology. We again write its associated condensed set as

$$
\underline A.
$$

For $S\in\mathbf{CHaus}$,

$$
\underline A(S)=\operatorname{Cont}(S,A_{\operatorname{disc}}).
$$

Since $A$ is discrete and $S$ is compact, a continuous map $S\to A$ has finite image and each of its fibers is clopen. Conversely, specifying a value in $A$ on each member of a finite clopen partition defines a continuous map.

**Example 3.10.** If $S$ is nonempty and connected, a continuous map into a discrete space has one value. Therefore

$$
\underline A(S)\cong A
$$

The bijection sends a constant function to its value.

If $S$ is a finite discrete set with $m$ points, then

$$
\underline A(S)\cong A^m.
$$

Thus a discrete set gives a functor that detects the clopen decompositions of the test space.

## 3.5 Points and global sections

**Definition 3.11.** The set of global sections of a condensed set $X$ is

$$
\Gamma(X)=X(*),
$$

where $*$ is the one-point compact Hausdorff space.

If $X=\underline T$ comes from a topological space $T$, then

$$
\Gamma(\underline T)=\operatorname{Cont}(*,T)
\cong |T|,
$$

the underlying set of $T$.

**Remark 3.12.** Two topologies on the same set give the same value on a point, but may allow different continuous families. If they give distinct subsets of the set of functions on some $S$, the identity at the point cannot give a condensed isomorphism. Naturality along every point $*\to S$ would require the isomorphism to preserve each underlying function on $S$.

## 3.6 Morphisms of condensed sets

**Definition 3.13.** A morphism between condensed sets $X,Y$ is a natural transformation of sheaves

$$
\eta:X\to Y.
$$

In other words, for every $S\in\mathbf{CHaus}$, there is a map

$$
\eta_S:X(S)\to Y(S),
$$

and for every $f:S'\to S$ the following equality holds.
$$
Y(f)\circ \eta_S=\eta_{S'}\circ X(f).
$$

Applying the transformation and then restricting gives the same section as restricting and then applying the transformation.

**Proposition 3.14.** For topological spaces $T,U$, any continuous map $a:T\to U$ induces a morphism of condensed sets

$$
\underline a:\underline T\to \underline U.
$$

**Proof.** For each $S\in\mathbf{CHaus}$, define

$$
\underline a_S:\operatorname{Cont}(S,T)\to \operatorname{Cont}(S,U),
\qquad
\varphi\mapsto a\circ \varphi.
$$

For $f:S'\to S$,

$$
(a\circ \varphi)\circ f=a\circ(\varphi\circ f).
$$

So naturality holds and the condensed morphism is defined. $\square$

## 3.7 The scope of the topological-space construction

**Definition 3.15.** For a $\mathcal U$-small topological space $T$, let $T_{\kappa\text{-cg}}$ have the same underlying set as $T$ and the final topology for all continuous maps

$$
S\longrightarrow T,\qquad S\in\mathbf{CHaus}_\kappa,
$$

Thus $U\subseteq T$ is open in $T_{\kappa\text{-cg}}$ if and only if its preimage in $S$ is open for every such map. If the natural continuous bijection $T_{\kappa\text{-cg}}\to T$ is a homeomorphism, call $T$ $\kappa$-compactly generated.

**Theorem 3.16 (condensation of topological spaces).** For arbitrary $\mathcal U$-small topological spaces $T,Y$, evaluation on a point gives a natural bijection

$$
\operatorname{Hom}_{\mathbf{CondSet}_\kappa}(\underline T,\underline Y)
\cong \operatorname{Cont}(T_{\kappa\text{-cg}},Y).
$$

The condensation functor $T\mapsto\underline T$ is therefore faithful and becomes fully faithful when restricted to $\kappa$-compactly generated spaces. The natural continuous map $T_{\kappa\text{-cg}}\to T$ also induces an isomorphism

$$
\underline{T_{\kappa\text{-cg}}}\xrightarrow{\sim}\underline T.
$$

**Proof.** Let $\eta:\underline T\to\underline Y$ be a natural transformation and set $a=\eta_*:|T|\to|Y|$. Take any $S\in\mathbf{CHaus}_\kappa$ and any continuous $f:S\to T$. For each point $s:*\to S$, naturality gives

$$
\eta_S(f)\circ s=a\circ f\circ s.
$$

Hence $\eta_S(f)=a\circ f$, and this belongs to $\operatorname{Cont}(S,Y)$. Thus $a$ is continuous for the final topology of Definition 3.15. Conversely, a continuous map $a:T_{\kappa\text{-cg}}\to Y$ can be composed with each $f:S\to T$, since the same set map $f:S\to T_{\kappa\text{-cg}}$ is continuous by that definition. Precomposition is compatible with these composites, which therefore give a natural transformation with value $a$ at the point. The two constructions are inverse. The map $T_{\kappa\text{-cg}}\to T$ induces a bijection on every test space, giving the stated condensed isomorphism. $\square$

This construction is the topological-space case of Proposition 1.7 in S26. To recover continuity from a condensed morphism, it is enough here that the source space is $\kappa$-compactly generated.

**Counterexample 3.17 (condensation need not recover an arbitrary topology).** Let $\lambda=\kappa^+$ and give the ordinal interval $T=[0,\lambda]$ its order topology. The singleton $\{\lambda\}$ is open in $T_{\kappa\text{-cg}}$ and fails to be open in $T$. Thus the identity of sets $T\to T_{\kappa\text{-cg}}$ induces a condensed morphism even though it is discontinuous.

**Proof.** Take $S\in\mathbf{CHaus}_\kappa$ and a continuous $f:S\to T$. The set $f(S)\setminus\{\lambda\}$ has cardinality less than $\kappa$, and $\operatorname{cf}(\lambda)=\lambda>\kappa$, so some $\beta<\lambda$ satisfies $f(S)\setminus\{\lambda\}\subseteq[0,\beta]$. Hence

$$
f^{-1}(\{\lambda\})=f^{-1}((\beta,\lambda])
$$

is open in $S$. This holds for all $f$, so $\{\lambda\}$ is open in the final topology. On the other hand, $\lambda$ is a limit ordinal. Every basic neighborhood of $\lambda$ in the order topology contains a smaller ordinal, so $\{\lambda\}$ is not open in $T$. Theorem 3.16 supplies the condensed morphism corresponding to the identity function. $\square$

## 3.8 Three kinds of objects and a scope limit

The definition via the site gives

$$
\mathbf{CondSet}_\kappa
=
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}}).
$$

Subcanonicity sends each compact Hausdorff space $K$ to the representable $\underline K$, and the quotient-map argument sends every topological space $T$ to $\underline T$. For discrete $A$, the values can be read directly from clopen decompositions of the test space. Counterexample 3.17 shows why dropping the $\kappa$-compact generation hypothesis can destroy full faithfulness. The next chapter uses the same site and gluing rule with abelian groups as values, so that kernels, cokernels, and exactness become meaningful.

## 3.9 Distinct compact-subset data for the same topology

**Example 3.18.** Give $T=[0,1]$ its usual topology. Consider the subpresheaf of $\underline T$ given by

$$
X(S)=\{f\in\operatorname{Cont}(S,T)\mid f(S)\text{ is at most countable}\}.
$$

The presheaf $X$ is a sheaf, and $X(*)=T$. The final topology for the maps $S\to X(*)$ corresponding to sections of $X$ is the usual topology on $T$. Nevertheless $X$ and $\underline T$ are not isomorphic.

**Proof.** Restriction preserves countability of the image. A matching family for a finite jointly surjective cover first glues in $\underline T$. The glued map has image equal to the finite union of the local images, which is again at most countable. Thus $X$ is a sheaf. All continuous maps from a point satisfy the image condition. The usual topology makes the sections of $X$ continuous. Conversely, if $W\subset T$ is not open in the usual topology, take $t\in W$ and a sequence $t_n\in T\setminus W$ with $t_n\to t$. The test space $\{t\}\cup\{t_n:n\ge1\}$ is countable compact Hausdorff. Its inclusion belongs to $X$, and the preimage of $W$ is not open in it. Thus the stated final topology is the usual topology.

Since $|T|=2^{\aleph_0}<\kappa$, we may test on $T$. If $\eta:\underline T\to X$ were an isomorphism, $g=\eta_T(\operatorname{id}_T)$ would have at most countable image. But $g(t)=\eta_*(t)$ for all $t\in T$, since $\eta$ commutes with restriction along the inclusion of a point. This contradicts bijectivity of $\eta_*$. $\square$

**Further reading.** Böhnlein, Bruske, and Wegner regard the countable compact subsets and the collection of all compact subsets in this example as two compactologies. Section 3 of the 2026 revision of their paper proves that $\kappa$-compactological spaces are equivalent to quasi-separated $\kappa$-condensed sets. Here quasi-separated means that whenever the diagonal $X\to X\times X$ is pulled back along a representable, the pullback admits a surjection from a single representable. Section 4 further identifies all $\kappa$-condensed sets as the ex/reg completion of that category. Example 3.18 corresponds to Example 2.6 and Remark 2.10 of the paper. [Source 8](SOURCES.md)

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-3)

<div data-mb-exercise="v1-3-1">

**Exercise 3.1.** Let $q:P\to S$ be a continuous surjection of compact Hausdorff spaces, and $T$ a topological space. Given a continuous map $g:P\to T$ whose restrictions along the two projections from $P\times_S P$ agree, write down the descended function on $S$ and show that each open set has open preimage.

</div>

<div data-mb-exercise="v1-3-2">

**Exercise 3.2.** Let $A$ be discrete and let $S=S_1\sqcup S_2$ be a disjoint union of two nonempty clopen subspaces. Prove

$$
\underline A(S)\cong \underline A(S_1)\times \underline A(S_2).
$$

</div>

<div data-mb-exercise="v1-3-3">

**Exercise 3.3.** Let $K,L\in\mathbf{CHaus}$. Use the Yoneda lemma to prove

$$
\operatorname{Hom}_{\mathbf{CondSet}}(\underline K,\underline L)
\cong
\operatorname{Hom}_{\mathbf{CHaus}}(K,L).
$$

</div>

<div data-mb-exercise="v1-3-4">

**Exercise 3.4.** Give examples of spaces $T,U$ with the same underlying set and different topologies, and explain why $\underline T$ and $\underline U$ can differ.

</div>

<div data-mb-exercise="v1-3-5">

**Exercise 3.5.** Check where Counterexample 3.17 uses that $\lambda$ is a limit ordinal and where it uses $\operatorname{cf}(\lambda)>\kappa$.

</div>
