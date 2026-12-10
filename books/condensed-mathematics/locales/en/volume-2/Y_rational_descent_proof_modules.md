# Appendix Y. The Proof of Rational Descent

Chapter 6 uses rational Čech descent for discrete Huber pairs. Here we prove its categorical steps. Intersecting rational opens correspond to compatible reflective localizations, and the localizations of a finite cover are jointly conservative. These two properties recover global objects by a finite limit.

## Y.1 Čech nerve

Let $X=\bigcup_{i=1}^nU_i$ be a finite rational cover. The $m$th level of its Čech nerve is

$$
U_m=\coprod_{i_0,\ldots,i_m} U_{i_0}\cap\cdots\cap U_{i_m}.
$$

Taking products of analytic module categories over the summands gives the cosimplicial stable category

$$
[m]\longmapsto D(U_m)=\prod_{i_0,\ldots,i_m}D(U_{i_0}\cap\cdots\cap U_{i_m}).
$$

**Definition Y.1 (Descent category).** Put
$\operatorname{Desc}(U_\bullet)=\operatorname{Tot}D(U_\bullet)$.
Its objects consist of objects on each $U_i$, equivalences on overlaps, and all higher coherences.

**Proposition Y.1a (Indexing finite intersections).** Let $P$ be the poset of nonempty subsets of the cover's index set, ordered by inclusion, and let $U_I=\bigcap_{i\in I}U_i$. When restriction is compatible with intersections,
$\operatorname{Desc}(U_\bullet)\simeq\varprojlim_{I\in P}D(U_I)$.

**Proof.** Expand the products in each cosimplicial degree. The totalization is a limit over the category whose objects are nonempty finite tuples of indices $(i_0,\ldots,i_m)$. A morphism is an order-preserving map selecting the source tuple from the target tuple. The projection to cosimplicial degree has unique pullback of the tuple along each order-preserving map. Taking products degree by degree is therefore right Kan extension along this projection. Sending a tuple to the set of its indices gives a functor to $P$. Fix $I\in P$. The tuples mapping to $I$ are those with all indices in $I$. Choose $i\in I$ and prepend $i$ to each tuple, giving an endofunctor. The original tuple includes as its tail, and the singleton tuple $(i)$ includes as its first term. These inclusions give natural transformations from the identity and from the constant functor, respectively, to the endofunctor. The nerve of this comma category is contractible. By the criterion for a coinitial functor, restriction along the index-set functor preserves the limit. ∎

## Y.2 Full Faithfulness from Mapping Spaces

**Proposition Y.2 (Mapping-space descent).** Suppose for every $M,N\in D(X)$ the natural map

$$
\operatorname{Map}_{D(X)}(M,N)
\longrightarrow
\operatorname{Tot}\operatorname{Map}_{D(U_\bullet)}(M|_{U_\bullet},N|_{U_\bullet})
$$

is an equivalence. Then the restriction functor $D(X)\to\operatorname{Desc}(U_\bullet)$ is fully faithful.

**Proof.** In a limit of categories, mapping spaces between compatible objects are limits of component mapping spaces. The displayed map therefore tests full faithfulness on every pair of objects. ∎

## Y.3 Essential Surjectivity from Gluing

**Proposition Y.3 (Gluing objects).** If every compatible family $(M_i,\varphi_{ij},\varphi_{ijk},\ldots)$ of local objects comes from some $M\in D(X)$, restriction is essentially surjective.

**Proof.** Compatible families are the objects of the descent category. The condition puts every such object in the essential image of restriction. ∎

## Y.4 Finite Descent for Compatible Localizations

**Proposition Y.4 (Gluing over finite intersections).** Let $\mathcal C$ be a stable $\infty$-category. For every $I\in P$, let $\mathcal C_I$ be a full stable subcategory whose inclusion admits an exact left adjoint. Postcompose each left adjoint with the inclusion to obtain localization endofunctors $L_I$ of $\mathcal C$. Assume the following.

1. We have $\mathcal C_{I\cup J}=\mathcal C_I\cap\mathcal C_J$ and equivalences $L_IL_J\simeq L_{I\cup J}$ compatible with the localization units.
2. If $L_{\{i\}}M\simeq 0$ holds for every cover index $i$, then $M\simeq0$.

For $I\subset J$, use $L_J|_{\mathcal C_I}$ as the restriction functor. Then

$$
\Phi:\mathcal C\longrightarrow \varprojlim_{I\in P}\mathcal C_I,\qquad
M\longmapsto(L_I M)_{I\in P}
$$

is an equivalence.

**Proof.** Take a compatible family $(M_I)_{I\in P}$, with coherent equivalences $L_JM_I\simeq M_J$ for $I\subset J$. The adjunctions give a compatible diagram of maps $M_I\to M_J$ in $\mathcal C$. Let $\Psi((M_I))=\varprojlim_I M_I$ be its finite limit in $\mathcal C$ and fix $i$. By exactness and hypothesis 1,

$$
L_{\{i\}}\Psi((M_I))\simeq
\varprojlim_{I\in P}L_{\{i\}}M_I
\simeq \varprojlim_{I\in P}M_{I\cup\{i\}}
\simeq M_{\{i\}}.
$$

The middle step uses $L_IM_I\simeq M_I$. For the last step, first restrict to index subsets containing $i$. The diagram sends the arrow from any $I$ to $I\cup\{i\}$ to an identity, so cones over the two posets agree. The subposet of subsets containing $i$ has initial object $\{i\}$.

The comparison $\Phi\Psi((M_I))\to(M_I)$ induced by the limit projections is an equivalence in each singleton component. Further localization gives the other components, so the comparison is an equivalence. Apply the same calculation to $M\to\Psi\Phi M$. After each singleton localization it is an equivalence. Exactness makes every localization of its fiber vanish, and hypothesis 2 makes the fiber zero in $\mathcal C$. ∎

## Y.5 Geometric Inputs for Rational Localization

**Input Theorem Y.5 (Scholze).** Fix a discrete Huber pair $(A,A^+)$ and put $X=\operatorname{Spa}(A,A^+)$. For a rational open $U$, the forgetful functor $D(U)\to D((A,A^+)^\square)$ is fully faithful, with analytic base change as its exact left adjoint. For $U,V$, the intersection corresponds to the intersection of local subcategories and to two commuting localizations. If finitely many $U_i$ cover $X$, their localizations jointly detect zero objects.

**Source and scope.** See S26, Propositions 10.1–10.2 and Lemma 10.3. Joint detection of zero objects uses the rational cover refinement in S26, Lemma 10.4. Proposition Y.4 gives the finite-cover argument of S26, Proposition 10.5. RC26, Theorem 5.6.8, gives the corresponding categorical descent in the light setting.

## Y.6 Consequences of Descent

**Theorem Y.6 (Rational descent for discrete Huber pairs).** In the setting of Y.5, analytic modules glue along finite rational covers. Mapping spaces satisfy the totalization formula in Y.2, and local restrictions detect zero objects. If $M|_{U_I}$ is compact on every finite intersection, then $M$ is compact. The analytic tensor product is compatible with restriction.

**Proof.** Compatibility and joint conservativity of the localizations supply the two hypotheses of Y.4. Propositions Y.4 and Y.1a give the descent equivalence. Detection of zero objects is part of Y.5. For compactness, restrictions preserve colimits. Mapping out of $M$ is the finite limit of the corresponding mapping spaces over the intersections. Filtered colimits commute with finite limits in spaces, so $\operatorname{Map}(M,-)$ preserves filtered colimits. Compatibility with tensor products follows from symmetric monoidality of analytic base change. ∎

## Exercises

1. For a two-open cover, write down the data of an object of $\operatorname{Desc}(U_\bullet)$.
2. Prove Y.2.
3. Apply Proposition Y.4 to a compatible family on two opens and compute the glued object. Identify where joint detection of zero objects is used.
4. Explain the difference between rational descent and ordinary sheaf descent.
