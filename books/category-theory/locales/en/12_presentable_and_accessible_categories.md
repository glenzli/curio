# Chapter 12 — Locally Presentable and Accessible Categories

Given a set $S$, its finite subsets grow by inclusion and their union recovers $S$. A map from a finite set to the union already appears at some finite stage, and equality of two such maps can be checked at a finite stage. We generalize these features to generation by a small family of objects and $\kappa$-compactness, and use them to prove that presheaf categories are locally finitely presentable. We use the size conventions of Appendix A.

## 12.1 Regular Cardinals and Filteredness

**Definition 12.1.** The regular cardinals in this chapter are $\mathcal U$-small infinite cardinals. Such a cardinal $\kappa$ is regular if the sum of fewer than $\kappa$ cardinals each smaller than $\kappa$ is again smaller than $\kappa$.

**Definition 12.2.** A small category $\mathcal J$ is $\kappa$-filtered if every diagram indexed by a category with strictly fewer than $\kappa$ morphisms, say $\mathcal I$ with diagram $\mathcal I\to\mathcal J$, admits a cocone. Taking $\mathcal I=\varnothing$ shows that $\mathcal J$ is nonempty. The term $\omega$-filtered is usually shortened to filtered.

**Example 12.3.** If every two elements of a nonempty poset have a common upper bound, every finite diagram has a cocone. Thus such a poset, viewed as a category, is filtered. For example, in the poset $\operatorname{Fin}(S)$ of finite subsets, a finite family has its union as an upper bound, and the empty subset ensures nonemptiness.

## 12.2 Compact Objects

**Definition 12.4.** Suppose $\mathcal C$ has $\kappa$-filtered colimits. An object $A\in\mathcal C$ is $\kappa$-compact, or $\kappa$-presentable, if the Hom functor

$$
\mathcal C(A,-):\mathcal C\to\mathbf{Set}
$$

preserves $\kappa$-filtered colimits.

**Example 12.5.** A set $A$ in $\mathbf{Set}$ is $\kappa$-compact if and only if $|A|<\kappa$. In particular, the $\omega$-compact objects are precisely the finite sets.

**Proof.** Suppose $|A|<\kappa$ and let $X:\mathcal J\to\mathbf{Set}$ be a $\kappa$-filtered diagram. We must show that the natural map

$$
\operatorname{colim}_{j\in\mathcal J}\mathbf{Set}(A,X_j)
\to
\mathbf{Set}\left(A,\operatorname{colim}_{j\in\mathcal J}X_j\right)
$$

is a bijection.

First prove surjectivity. Given a function

$$
f:A\to\operatorname{colim}_{j}X_j,
$$

for each $a\in A$, choose an index $j_a$ and an element $x_a\in X_{j_a}$ representing $f(a)$. The cardinality of $A$ is less than $\kappa$, and $\mathcal J$ is $\kappa$-filtered, so there is an object $j$ with morphisms $j_a\to j$ from all the $j_a$. Let $y_a\in X_j$ be the image of $x_a$ to obtain a function $g:A\to X_j$. It induces $f$ in the colimit, proving surjectivity.

For injectivity, suppose $g:A\to X_j$ and $h:A\to X_k$ induce the same function in $\operatorname{colim}_jX_j$. For each $a\in A$, the elements $g(a)$ and $h(a)$ are joined by a finite zigzag of generating identifications for the colimit equivalence relation. The indexing diagram of this zigzag has a cocone, giving morphisms $u_a:j\to\ell_a$ and $v_a:k\to\ell_a$ with $X(u_a)g(a)=X(v_a)h(a)$. Put all the $j\xrightarrow{u_a}\ell_a\xleftarrow{v_a}k$ in one diagram with each of the two endpoints included just once. This shape has fewer than $\kappa$ morphisms, so it has a cocone to $\ell$. Its legs at the two endpoints give one pair of maps $j\to\ell$ and $k\to\ell$ for all elements. Thus the images of $g$ and $h$ in $X_\ell$ agree pointwise.

Conversely, suppose $|A|\geq\kappa$. The subsets of $A$ of cardinality less than $\kappa$, ordered by inclusion, form a $\kappa$-filtered poset, since the union of fewer than $\kappa$ such subsets still has cardinality less than $\kappa$. Their colimit is $A$, and $\operatorname{id}_A$ factors through none of the inclusions. Thus $\mathbf{Set}(A,-)$ fails to preserve this colimit. $\square$

**Lemma 12.B.** Filtered colimits commute with finite limits in the category of sets.

**Proof.** Start with finite products. Finitely many components chosen in the individual colimits can be moved to a common stage, so the comparison map is surjective. If two finite families of components agree in their respective colimits, the common-stage criterion from Example 12.5 puts all the equalities at a single stage, proving injectivity. The comparison for the empty product is an isomorphism because a filtered category is nonempty and any two objects have a common successor. Next consider the equalizer of natural transformations $f,g:X\Rightarrow Y$. If the element represented by $x\in X_j$ satisfies $f(x)=g(x)$ in the colimit, the equality holds at a later stage. The element can then be represented by an element of the equalizer at that stage. If two representatives from equalizers agree in $\operatorname{colim}X$, they already agree at a common later stage and both still belong to its equalizer. Thus the comparison is again a bijection. Theorem 3.8 constructs finite limits using finite products and equalizers. $\square$

## 12.3 Accessible Categories

**Definition 12.6.** A category $\mathcal C$ is $\kappa$-accessible if it satisfies the following conditions.

1. $\mathcal C$ has $\kappa$-filtered colimits.
2. There is a small full subcategory of $\kappa$-compact objects, denoted by $\mathcal C_\kappa$.
3. Every object is a colimit of objects in $\mathcal C_\kappa$ indexed by a $\kappa$-filtered category.

If this holds for some regular cardinal $\kappa$, then $\mathcal C$ is accessible.

**Definition 12.7.** A category $\mathcal C$ is locally $\kappa$-presentable if it is $\kappa$-accessible and has all small colimits. It is locally presentable if there is a regular cardinal $\kappa$ for which it is locally $\kappa$-presentable.

**Example 12.8.** The category $\mathbf{Set}$ is locally $\omega$-presentable. Take a small skeleton of the finite sets as the generating family. Example 12.5 gives $\omega$-compactness and the next example gives generation by filtered colimits. Proposition 12.13 uses the same two conditions for presheaves on any small category.

**Example 12.18 (Recovering a set from its finite subsets).** Every set $S$ is the colimit of the diagram of inclusions $T\mapsto T$:

$$
S\cong\operatorname{colim}_{T\in\operatorname{Fin}(S)}T.
$$

A compatible family of maps from these finite subsets to $Y$ assigns a value on every singleton and therefore determines a function $S\to Y$. Compatibility ensures that this function restricts to the specified map on each $T$. Conversely, any function $S\to Y$ gives such a family. Example 12.3 shows that the index category is filtered.

## 12.4 Small Generating Families and Ind-Completions

**Definition 12.9.** For a small category $\mathcal A$, the category $\operatorname{Ind}_\kappa(\mathcal A)$ is the full subcategory of $\widehat{\mathcal A}$ on the presheaves isomorphic to colimits of $\kappa$-filtered diagrams of representables. The colimits are computed in $\widehat{\mathcal A}$.

**External Theorem 12.10.** A category $\mathcal C$ is $\kappa$-accessible if and only if it is equivalent, for some small category $\mathcal A$, to $\operatorname{Ind}_\kappa(\mathcal A)$. Starting with $\mathcal C$, one can take $\mathcal A$ to be a small skeleton of its $\kappa$-compact objects.

Up to equivalence, locally presentable categories are precisely the full reflective subcategories of presheaf categories on small categories whose inclusion preserves filtered colimits for some regular cardinal. See Adámek and Rosický, *Locally Presentable and Accessible Categories*, Proposition 2.26 and Theorem 1.46, respectively.

## 12.5 Accessible Functors

**Definition 12.11.** A functor between accessible categories is accessible if, for some regular cardinal $\kappa$, it preserves $\kappa$-filtered colimits.

**Proposition 12.12.** A left adjoint $F:\mathcal C\to\mathcal D$ between locally presentable categories is accessible.

**Proof.** Theorem 4.7 gives that $F$ preserves all small colimits, in particular $\omega$-filtered colimits. Both categories are accessible, so $F$ satisfies Definition 12.11. $\square$

## 12.6 Presheaf Categories and the Adjoint Functor Theorem

**Proposition 12.13.** If $\mathcal C$ is a small category, the presheaf category

$$
\widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})
$$

is locally $\omega$-presentable. The representable presheaves form a small generating family. Their finite colimits give a family of $\omega$-compact objects sufficient to build every presheaf by filtered colimits.

**Proof.** Colimits of presheaves are computed pointwise, so $\widehat{\mathcal C}$ has all small colimits. The density theorem of Chapter 5 gives, for every presheaf $P$, a canonical isomorphism

$$
P\cong\operatorname*{colim}_{(C,x)\in\int_{\mathcal C}P}yC.
$$

where $\int_{\mathcal C}P$ is the category of elements of $P$. This category is small since $\mathcal C$ is small and $P(C)$ are sets. A representable presheaf $yC$ is compact for pointwise filtered colimits. By Yoneda,

$$
\widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
\cong
(\operatorname{colim}_jP_j)(C)
\cong
\operatorname{colim}_jP_j(C)
\cong
\operatorname{colim}_j\widehat{\mathcal C}(yC,P_j).
$$

The Hom set out of a colimit is the corresponding limit of Hom sets. Lemma 12.B therefore gives that finite colimits of representables are still $\omega$-compact. There are only a small set of isomorphism classes of such objects, since they can be presented by finitely many representables and finitely many arrows between them, and $\mathcal C$ is small.

Finally, write the small colimit in the density formula as a filtered colimit of finite presentations. Write $J=\int_{\mathcal C}P$, and for each object $j=(C,x)$ of the diagram write $D_j=yC$ for the corresponding representable presheaf. Let $(O,M)$ range over pairs in $J$ consisting of a finite object set $O$ and a finite arrow set $M$, with both endpoints of every arrow of $M$ belonging to $O$. For every $(O,M)$ take the coequalizer

$$
Q_{O,M}=
\operatorname{coeq}\left(
\coprod_{m:i\to j\ \in M} D_i
\rightrightarrows
\coprod_{i\in O}D_i
\right).
$$

On the summand indexed by $m:i\to j$, the two maps are respectively the inclusion into summand $i$ and the composite along $D(m)$ into summand $j$. The pairs $(O,M)$ ordered by componentwise inclusion form a filtered poset, with unions giving upper bounds for finite families and inclusions inducing maps between the corresponding $Q_{O,M}$. A compatible family of maps from all the $Q_{O,M}$ is exactly a family of maps out of every $D_i$ compatible with every arrow in $J$, since every object and arrow appears in a finite presentation. Thus $\operatorname{colim}_{(O,M)}Q_{O,M}\cong P$. These $Q_{O,M}$ are finite colimits of representables, so $\widehat{\mathcal C}$ is locally $\omega$-presentable. $\square$

**Definition 12.14.** For a locally presentable category $\mathcal C$, a small full subcategory $\mathcal G$ is a strong generator if a morphism $f:X\to Y$ is an isomorphism if and only if for all $G\in\mathcal G$ the map

$$
\mathcal C(G,f):\mathcal C(G,X)\to\mathcal C(G,Y)
$$

is a bijection.

**Proposition 12.15.** If $\mathcal C$ is locally $\kappa$-presentable, a small skeleton of its $\kappa$-compact objects is a strong generator.

**Proof.** First establish that the small skeleton exists. Write any $\kappa$-compact object $A$ as a $\kappa$-filtered colimit of objects of the small full subcategory in Definition 12.6. Compactness makes $\operatorname{id}_A$ factor through some structure map $G_i\to A$, so $A$ is a retract of $G_i$. Two splittings of the same idempotent of one object are isomorphic. If $s r=s'r'$, with $rs=\operatorname{id}$ and $r's'=\operatorname{id}$, then $r's$ and $rs'$ are inverse. There is a small set of generating objects and each endomorphism set is small, so there is a small set of isomorphism classes of retracts.

Let $\mathcal G$ be this small skeleton and suppose $\mathcal C(G,f)$ is bijective for every $G\in\mathcal G$. Choose any $Z\in\mathcal C$. By local $\kappa$-presentability we can write

$$
Z\cong\operatorname*{colim}_{i\in I}G_i,
$$

where $I$ is a small $\kappa$-filtered category and $G_i\in\mathcal G$. The Hom functor turns colimits in its first variable into limits, so

$$
\mathcal C(Z,f)\cong
\lim_{i\in I^{op}}\mathcal C(G_i,f)
$$

is also bijective. Taking $Z=Y$, surjectivity gives $s:Y\to X$ with $fs=\operatorname{id}_Y$. Taking $Z=X$, use $f(sf)=f=f\operatorname{id}_X$ and injectivity to obtain $sf=\operatorname{id}_X$. Thus $f$ is an isomorphism. The converse follows from preservation of isomorphisms by functors. $\square$

**External Theorem 12.16 (Adjoint functor theorem for locally presentable categories).** Let $\mathcal C,\mathcal D$ be locally presentable categories. A functor

$$
F:\mathcal C\to\mathcal D
$$

has a right adjoint if and only if $F$ preserves all small colimits. A functor $G:\mathcal D\to\mathcal C$ has a left adjoint if and only if $G$ preserves all small limits and is accessible.

The criteria have different hypotheses. In the first, preservation of all small colimits already includes the filtered colimit preservation required by Definition 12.11. See Riehl, *Category Theory in Context*, Theorem 4.6.17, and Adámek and Rosický, Theorem 1.66. For the higher-categorical version see Chapter 23.

## 12.7 Detection by Generators and Dependence on the Cardinal

**Proposition 12.17 (Detecting natural isomorphisms on compact generators).** Let $\mathcal C$ be locally $\kappa$-presentable and let $\mathcal G$ be a small skeleton of its $\kappa$-compact objects. Suppose $\mathcal D$ has $\kappa$-filtered colimits and the functors

$$
F,G:\mathcal C\to\mathcal D
$$

preserve $\kappa$-filtered colimits. If a natural transformation $\eta:F\Rightarrow G$ has, at every $A\in\mathcal G$, an isomorphism $\eta_A$ as its component, then $\eta$ is a natural isomorphism.

**Proof.** Choose any $X\in\mathcal C$. By local $\kappa$-presentability, we can write $X$ as a colimit of objects of $\mathcal G$ indexed by a $\kappa$-filtered category:

$$
X\cong\operatorname{colim}_{i\in\mathcal J}A_i.
$$

Since $F,G$ preserve these colimits,

$$
F X\cong\operatorname{colim}_i F A_i,\qquad
G X\cong\operatorname{colim}_i G A_i.
$$

the component $\eta_X$ agrees with the map of colimits induced by $\eta_{A_i}$. Each $\eta_{A_i}$ is an isomorphism, so their colimit is an isomorphism. This holds at every object. $\square$

**Example 12.A (One generator and infinitely many relations).** Let $k$ be a field and $R=k[x_1,x_2,\ldots]$. Write $I_n=(x_1,\ldots,x_n)$ and $I=\bigcup_n I_n$. The $R$-module $M=R/I$ is generated by $1+I$. The quotient maps form a filtered diagram $R/I_1\to R/I_2\to\cdots$ with colimit $M$. Indeed, compatible maps from the $R/I_n$ into any module are equivalent to a map out of $R$ that kills every $I_n$, which amounts to a map out of $M$.

To test whether $\operatorname{Hom}_R(M,-)$ preserves this colimit, consider the comparison map

$$
\operatorname{colim}_n\operatorname{Hom}_R(M,R/I_n)
\longrightarrow \operatorname{Hom}_R(M,M).
$$

Its image omits $\operatorname{id}_M$. If this morphism lifted through some $R/I_n$, the image of $1+I$ in $R/I_n$ would be nonzero, since its image under the quotient map would be $1+I$. But $x_{n+1}$ acts as zero in $M$, and multiplication in the integral domain $R/I_n\cong k[x_{n+1},x_{n+2},\ldots]$ by $x_{n+1}$ cannot kill a nonzero element. This contradicts $R$-linearity of the lift. Hence this cyclic module fails to be $\omega$-compact.

**Example 12.19 (Compactness depends on the cardinal).** Presentability depends on the chosen regular cardinal. A countably infinite set fails to be $\omega$-compact because it is infinite. It is $\omega_1$-compact because its cardinality is less than $\omega_1$, which implies $\omega_1$-compactness by Example 12.5.

Chapter 23 replaces Hom sets by mapping spaces to define higher-categorical compactness. The two independent questions from this chapter carry over. Is a given object compact enough, and can the objects of that kind generate the category by filtered colimits?

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-12)

<div data-mb-exercise="ct-12-1">

**Exercise 12.1.** Prove that finite sets in $\mathbf{Set}$ are $\omega$-compact.

</div>

<div data-mb-exercise="ct-12-2">

**Exercise 12.2.** Prove that no infinite set is $\omega$-compact.

</div>

<div data-mb-exercise="ct-12-3">

**Exercise 12.3.** Prove that the presheaf category $\widehat{\mathcal C}$ is generated under small colimits by the representables.

</div>

<div data-mb-exercise="ct-12-4">

**Exercise 12.4.** Let $n\ge 1$. Prove that the cyclic group $C_n=\langle x\mid x^n=1\rangle$ in $\mathbf{Grp}$ is $\omega$-compact. For a filtered colimit of groups, one can define multiplication and inverses on the underlying set by moving the elements to a common stage.

</div>

<div data-mb-exercise="ct-12-5">

**Exercise 12.5.** Compare a generating family with a family of compact objects generating under filtered colimits.

</div>

<div data-mb-exercise="ct-12-6">

**Exercise 12.6.** Prove that the functor $\widehat{\mathcal C}(yC,-)$ on the presheaf category preserves filtered colimits.

</div>

<div data-mb-exercise="ct-12-7">

**Exercise 12.7.** Use the density theorem to explain why the representables form a generating family.

</div>

<div data-mb-exercise="ct-12-8">

**Exercise 12.8.** Explain how strong generators detect isomorphisms.

</div>

<div data-mb-exercise="ct-12-9">

**Exercise 12.9.** Suppose $\mathcal C,\mathcal D$ are locally presentable. Explain why a functor $F:\mathcal C\to\mathcal D$ that preserves all small colimits is accessible, then state the criteria of Theorem 12.16 for having a right adjoint and for having a left adjoint.

</div>

<div data-mb-exercise="ct-12-10">

**Exercise 12.10.** Prove that $\operatorname{Fin}(S)$ is filtered for every set $S$.

</div>

<div data-mb-exercise="ct-12-11">

**Exercise 12.11.** In Proposition 12.17, explain why $\eta_X$ identifies with the colimit of the family of isomorphisms $\eta_{A_i}$.

</div>

<div data-mb-exercise="ct-12-12">

**Exercise 12.12.** Give an example of an object that is compact relative to some $\kappa$ and fails to be compact relative to a smaller regular cardinal.

</div>
