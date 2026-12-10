# Chapter 30 — DG Quotients, Localizing Invariants, and Noncommutative Motives

In Chapter 26, two intersecting branches separate after localization, so the quotient of compact objects needs a new direct summand. For a given dg model, the Drinfeld quotient makes specified objects zero by adjoining contracting homotopies. To write an exact sequence for localizing invariants such as nonconnective $K$-theory, we also need the idempotent-complete stable quotient. This chapter compares the universal properties of the two constructions.

## 30.1 Exact sequences of stable categories

**Definition 30.1.** Let $A\to B\to C$ be a sequence of exact functors between small idempotent-complete stable $\infty$-categories. It is an exact sequence if the following conditions hold.

1. $A\to B$ is fully faithful.
2. The composite $A\to C$ is zero.
3. The induced functor
   $$
   \operatorname{Kar}(B/A)\to C
   $$
   is an equivalence of stable $\infty$-categories.

Here $B/A$ is the stable Verdier quotient, and $\operatorname{Kar}$ denotes idempotent completion.

**Proposition 30.2.** Let $B$ be a small idempotent-complete stable $\infty$-category and $A\subseteq B$ an idempotent-complete stable full subcategory. Then

$$
A\to B\to\operatorname{Kar}(B/A)
$$

is an exact sequence.

**Proof.** The inclusion $A\to B$ is fully faithful. By the definition of the Verdier quotient, the quotient functor $B\to B/A$ sends objects of $A$ to zero. The third condition in Definition 30.1 becomes the identity identification

$$
\operatorname{Kar}(B/A)\to\operatorname{Kar}(B/A),
$$

and hence is an equivalence. $\square$

**Definition 30.3.** A small stable $\infty$-category $C$ is flasque if there is an exact functor $T:C\to C$ such that

$$
\operatorname{id}_C\oplus T\simeq T.
$$

This gives the infinite absorption used in an Eilenberg swindle in $C$.

**Proposition 30.4.** Let $E$ take values in a stable $\infty$-category $\mathcal D$ and send pointwise direct sums $F\oplus G$ of exact functors to sums $[E(F)]+[E(G)]$ in $\mathrm h\mathcal D$. If $C$ is flasque, then $E(C)\simeq0$. If $C$ is idempotent complete, this applies to the additive invariants of Definition 30.9.

**Proof.** Applying $E$ to $\operatorname{id}_C\oplus T\simeq T$ gives, in $\mathrm h\mathcal D$,

$$
E(\operatorname{id}_C)+E(T)=E(T)
$$

Cancellation gives $[\operatorname{id}_{E(C)}]=0$, so $E(C)$ is isomorphic to zero in $\mathrm h\mathcal D$ and hence equivalent to zero in $\mathcal D$. Proposition 30.21 identifies the binary direct sums preserved by $E$ for the invariants of Definition 30.9. For $F,G:C\to D$, write $F\oplus G$ as the composite of the diagonal $C\to C\oplus C$, the functor $F\times G$, and the fold $D\oplus D\to D$. Since $E$ preserves the projections and inclusions of direct sums, it takes the three functors to the diagonal, the block-diagonal map, and the fold. Their composite is the sum of the two maps. $\square$

## 30.2 DG quotients and the Drinfeld quotient

**Definition 30.5.** Let $\mathcal A\subseteq\mathcal B$ be a full dg subcategory. A dg quotient $\mathcal B/\mathcal A$ is a dg category equipped with a dg functor

$$
q:\mathcal B\to\mathcal B/\mathcal A
$$

that makes the objects of $\mathcal A$ zero in the derived sense. In the localization of small $k$-linear dg categories at quasi-equivalences, precomposition with $q$ identifies the derived mapping space from $\mathcal B/\mathcal A$ to $\mathcal D$ with the components of the mapping space from $\mathcal B$ to $\mathcal D$ that send the objects of $\mathcal A$ to contractible objects. An object is contractible if its identity vanishes in $H^0(\mathcal D)$. [Drinfeld, Theorem 1.6.2](https://arxiv.org/abs/math/0210114)

**External Theorem 30.6 (Drinfeld quotient).** Let $\mathcal A\subseteq\mathcal B$ be a full dg subcategory over a commutative base ring $k$. Assume that the morphism complexes of $\mathcal B$ are homotopically flat over $k$, meaning that tensoring them with any acyclic complex gives an acyclic complex. For each $a\in\mathcal A$, freely adjoin a degree $-1$ contracting homotopy $\varepsilon_a:a\to a$ with $d\varepsilon_a=\operatorname{id}_a$. The resulting dg category gives the derived dg quotient. Over an arbitrary base ring, one can first take a homotopically flat replacement and apply this construction to the full subcategory corresponding to $\mathcal A$. Over a field, the morphism complexes automatically satisfy the flatness condition. See [Drinfeld, §§3.1–3.3](https://arxiv.org/abs/math/0210114).

**Proposition 30.7.** If $\mathcal A\subseteq\mathcal B$ is a full dg subcategory, then the objects of $\mathcal A$ become zero objects in $H^0(\mathcal B/\mathcal A)$.

**Proof.** In the Drinfeld quotient model, each $a\in\mathcal A$ has a degree $-1$ element $\varepsilon_a:a\to a$ with $d\varepsilon_a=\operatorname{id}_a$. Thus $\operatorname{id}_a$ is a boundary in the Hom complex and its class in $H^0$ is zero. If the identity of an object in an ordinary category is zero, the object is a zero object. For any $x$, a morphism $x\to a$ agrees with its postcomposition by $\operatorname{id}_a$ and is therefore zero. The same argument applies to any morphism $a\to x$. $\square$

**External Theorem 30.8.** Let $\mathcal B$ be a small pretriangulated dg category and $\mathcal A\subseteq\mathcal B$ a full pretriangulated dg subcategory. Write $(\mathcal B/\mathcal A)^{\mathrm{pretr}}$ for the pretriangulated hull of the dg quotient, obtained from representable modules by adjoining finite shifts and cones. There is an equivalence of stable $\infty$-categories

$$
N_{\operatorname{dg}}\bigl((\mathcal B/\mathcal A)^{\mathrm{pretr}}\bigr)
\simeq N_{\operatorname{dg}}(\mathcal B)/N_{\operatorname{dg}}(\mathcal A).
$$

Derived extension of scalars $q_!$ is exact and sends representable modules to the corresponding representable modules. It therefore gives an exact functor from the stable quotient on the right to the dg nerve on the left. Drinfeld's quotient theorem gives the triangulated Verdier quotient comparison on homotopy categories, and taking the homotopy category is compatible with the stable quotient here. The functor is thus an equivalence on homotopy categories. Exactness makes it identify the Hom groups of all shifts, so it induces equivalences on mapping spectra. [Drinfeld, §1.3 and Theorem 1.6.2](https://arxiv.org/abs/math/0210114) [Blumberg–Gepner–Tabuada, Corollary 5.11 and Proposition 5.14](https://arxiv.org/abs/1001.2282)

Apply $\operatorname{Kar}$ to both sides to obtain the idempotent-complete categories of Definition 30.1. The left-hand side is then $\operatorname{Perf}(\mathcal B/\mathcal A)$. Even the quotient of two idempotent-complete categories on the right may require new retracts, as in the example of inverting $x+y$ in Chapter 26.

## 30.3 Localizing invariants

**Definition 30.9.** Let $\operatorname{Cat}^{\operatorname{perf}}_\infty$ be the $\infty$-category of small idempotent-complete stable $\infty$-categories and exact functors. An additive invariant is a functor

$$
E:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\mathcal D,
$$

to a stable presentable $\infty$-category $\mathcal D$ that preserves filtered colimits and sends split-exact sequences to direct sum decompositions.

An exact sequence $A\xrightarrow{i}B\xrightarrow{q}C$ as in Definition 30.1 is split exact if $i,q$ have exact right adjoints $i^R,q^R$, respectively, and the adjunction maps give $i^Ri\simeq\operatorname{id}_A$ and $qq^R\simeq\operatorname{id}_C$. [Blumberg–Gepner–Tabuada, Definition 5.18](https://arxiv.org/abs/1001.2282)

**Definition 30.10.** A localizing invariant preserves filtered colimits and sends exact sequences

$$
A\to B\to C
$$

to fiber sequences

$$
E(A)\to E(B)\to E(C)
$$

in its target.

**Proposition 30.11.** Every localizing invariant is additive.

**Proof.** The splitting data give an exact section $q^R$ of the quotient functor. Applying $E$ gives a fiber sequence

$$
E(A)\to E(B)\to E(C).
$$

whose last arrow has a section obtained by applying $E$ to the original section. Thus the fiber sequence splits as $E(B)\simeq E(A)\oplus E(C)$. This decomposition takes place in the target of the invariant. $\square$

**Example 30.12.** Nonconnective algebraic $K$-theory and $THH$ are localizing invariants on $\operatorname{Cat}^{\operatorname{perf}}_\infty$. For a fixed commutative base ring $k$, Hochschild homology $HH_k$ and ordinary cyclic homology $HC_k$ give examples on the Morita localization of $k$-linear dg categories. Ordinary $TC$ also sends exact sequences to fiber sequences. Preservation of filtered colimits can fail, as explained in Proposition 38.17. [Blumberg–Gepner–Tabuada, §§9–10](https://arxiv.org/abs/1001.2282) [Keller, *On Differential Graded Categories*, Theorem 5.2](https://arxiv.org/abs/math/0601185)

**External Theorem 30.13.** Nonconnective algebraic $K$-theory sends exact sequences of small idempotent-complete stable $\infty$-categories to fiber sequences of spectra:

$$
K(A)\to K(B)\to K(C).
$$

## 30.4 The universal properties of noncommutative motives

**External Theorem 30.14 (Universal additive motive).** There is a stable presentable $\infty$-category $\operatorname{Mot}_{\operatorname{add}}$ and a functor

$$
U_{\operatorname{add}}:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\operatorname{Mot}_{\operatorname{add}}
$$

such that for every stable presentable $\infty$-category $\mathcal D$, precomposition induces an equivalence

$$
\operatorname{Fun}^L(\operatorname{Mot}_{\operatorname{add}},\mathcal D)
\simeq
\operatorname{Fun}_{\operatorname{add}}(\operatorname{Cat}^{\operatorname{perf}}_\infty,\mathcal D).
$$

**External Theorem 30.15 (Universal localizing motive).** There is a stable presentable $\infty$-category $\operatorname{Mot}_{\operatorname{loc}}$ and a functor

$$
U_{\operatorname{loc}}:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\operatorname{Mot}_{\operatorname{loc}}
$$

such that left adjoints $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ correspond to localizing invariants with values in $\mathcal D$.

**Proposition 30.16.** If two small idempotent-complete stable $\infty$-categories $A,B$ are equivalent in $\operatorname{Mot}_{\operatorname{loc}}$, then every localizing invariant $E$ satisfies $E(A)\simeq E(B)$.

**Proof.** Theorem 30.15 gives a unique factorization of $E$ as

$$
\operatorname{Cat}^{\operatorname{perf}}_\infty\xrightarrow{U_{\operatorname{loc}}}
\operatorname{Mot}_{\operatorname{loc}}\xrightarrow{\overline E}\mathcal D
$$

where $\overline E$ preserves small colimits. Given $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$, apply $\overline E$ to get $E(A)\simeq E(B)$. $\square$

## 30.5 Traces, Hochschild homology, and localization

**External Corollary 30.17.** Let $k$ be a commutative base ring. The derived Hochschild chain complex $HH_k$ of small $k$-linear dg categories sends derived Morita equivalences to equivalences in $\mathcal D(k)$.

**Explanation.** Chapter 27 expresses Hochschild chains as the derived trace of the identity bimodule:

$$
HH_k(\mathcal A)=\mathcal A\otimes^{\mathbb L}_{\mathcal A^{op}\otimes_k^{\mathbb L}\mathcal A}\mathcal A.
$$

Keller's mixed complex construction passes through the Morita localization. Forgetting the mixed operator then yields Hochschild chains. This factorization makes the construction preserve Morita equivalences. Chapter 48 computes this comparison directly by a two-sided bar construction for one-object algebras. See [Keller, *On Differential Graded Categories*, Theorem 5.2(a)](https://arxiv.org/abs/math/0601185).

**External Theorem 30.18.** Given an exact sequence $A\to B\to C$ of small idempotent-complete stable $\infty$-categories, spectrum-valued $THH$ gives a fiber sequence. If the sequence has compatible $k$-linear dg models, algebraic Hochschild homology gives a fiber sequence

$$
HH_k(A)\to HH_k(B)\to HH_k(C).
$$

Ordinary cyclic homology $HC_k$ takes the homotopy orbits of $HH_k$ under the circle action, so it also preserves localization sequences and filtered colimits. [Keller, *On Differential Graded Categories*, Theorem 5.2](https://arxiv.org/abs/math/0601185) [Blumberg–Gepner–Tabuada, §10.1](https://arxiv.org/abs/1001.2282)

**Example 30.19.** If $R$ is a $k$-algebra and $n\ge1$, then the matrix ring $M_n(R)$ and $R$ are Morita equivalent over $k$, so

$$
K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
$$

## 30.6 Formal consequences and the zero criterion

**Proposition 30.20.** Let $E$ be a localizing invariant, and suppose

$$
A\to B\to C
$$

is an exact sequence. If $E(A)\simeq0$, then $E(B)\to E(C)$ is an equivalence. If $E(C)\simeq0$, then $E(A)\to E(B)$ is an equivalence.

**Proof.** A localizing invariant sends the exact sequence to a fiber sequence

$$
E(A)\to E(B)\to E(C).
$$

In a stable category, a map with zero fiber is an equivalence, so $E(A)\simeq0$ implies $E(B)\simeq E(C)$. If $E(C)\simeq0$, the fiber of $E(B)\to0$ is $E(B)$. The same fiber is equivalent to $E(A)$, so $E(A)\to E(B)$ is an equivalence. $\square$

**Proposition 30.21.** If $E$ is an additive invariant, then

$$
E(A\oplus B)\simeq E(A)\oplus E(B)
$$

for small idempotent-complete stable $\infty$-categories $A,B$.

**Proof.** There is a split-exact sequence

$$
A\to A\oplus B\to B,
$$

in which the first arrow includes the first summand. The second arrow is the projection and is split by the inclusion of the second summand. An additive invariant sends split-exact sequences to direct sum decompositions by definition. $\square$

**Proposition 30.22.** If the dg categories $\mathcal A,\mathcal B$ are derived Morita equivalent, then every additive or localizing invariant defined through their categories of perfect modules takes the same value on them.

**Proof.** Derived Morita equivalence means that

$$
\operatorname{Perf}(\mathcal A)\simeq\operatorname{Perf}(\mathcal B)
$$

are equivalent as small idempotent-complete stable $\infty$-categories. Additive and localizing invariants are functors defined on $\operatorname{Cat}^{\operatorname{perf}}_\infty$ and therefore send equivalent objects to equivalent objects. This gives

$$
E(\operatorname{Perf}(\mathcal A))\simeq E(\operatorname{Perf}(\mathcal B)).
$$

which is precisely the comparison of dg invariants defined through perfect modules. $\square$

## 30.7 A direct summand after localization

Take $R=k[x,y]/(xy)$ and $s=x+y$, and let $A$ be the thick subcategory of $\operatorname{Perf}(R)$ generated by $\operatorname{cofib}(s:R\to R)$. Chapter 26 proves $\operatorname{Perf}(R[1/s])\simeq\operatorname{Kar}(\operatorname{Perf}(R)/A)$. In the idempotent-completed quotient, the idempotent $e=x/s$ splits the free module $R[1/s]$ and produces a direct summand of virtual rank $(1,0)$. The fiber sequence of a localizing invariant has the whole of $E(\operatorname{Perf}(R[1/s]))$ as its final term.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-30)

<div data-mb-exercise="ct-30-1">

**Exercise 30.1.** Define an exact sequence of small idempotent-complete stable $\infty$-categories.

</div>

<div data-mb-exercise="ct-30-2">

**Exercise 30.2.** Prove that $A\subseteq B$ gives an exact sequence $A\to B\to\operatorname{Kar}(B/A)$.

</div>

<div data-mb-exercise="ct-30-3">

**Exercise 30.3.** Define a flasque stable category.

</div>

<div data-mb-exercise="ct-30-4">

**Exercise 30.4.** Explain why the Eilenberg swindle makes additive invariants vanish.

</div>

<div data-mb-exercise="ct-30-5">

**Exercise 30.5.** State the universal property of a dg quotient.

</div>

<div data-mb-exercise="ct-30-6">

**Exercise 30.6.** Prove that objects of $\mathcal A$ become zero in $H^0$ of the Drinfeld quotient.

</div>

<div data-mb-exercise="ct-30-7">

**Exercise 30.7.** Define an additive invariant.

</div>

<div data-mb-exercise="ct-30-8">

**Exercise 30.8.** Define a localizing invariant.

</div>

<div data-mb-exercise="ct-30-9">

**Exercise 30.9.** Prove that every localizing invariant is additive.

</div>

<div data-mb-exercise="ct-30-10">

**Exercise 30.10.** Write the localization fiber sequence for $K$-theory.

</div>

<div data-mb-exercise="ct-30-11">

**Exercise 30.11.** State the universal property of $\operatorname{Mot}_{\operatorname{add}}$.

</div>

<div data-mb-exercise="ct-30-12">

**Exercise 30.12.** State the universal property of $\operatorname{Mot}_{\operatorname{loc}}$.

</div>

<div data-mb-exercise="ct-30-13">

**Exercise 30.13.** Prove that an equivalence of motives induces an equivalence for every localizing invariant.

</div>

<div data-mb-exercise="ct-30-14">

**Exercise 30.14.** Write the derived trace formula for Hochschild chains over a commutative base ring $k$ and identify the derived enveloping category.

</div>

<div data-mb-exercise="ct-30-15">

**Exercise 30.15.** For a $k$-algebra $R$ and $n\ge1$, explain why $K(M_n(R))\simeq K(R)$ and $HH_k(M_n(R))\simeq HH_k(R)$.

</div>

<div data-mb-exercise="ct-30-16">

**Exercise 30.16.** Let $E$ be a localizing invariant. Prove that $E(A)=0$ implies $E(B)\simeq E(C)$ in an exact sequence $A\to B\to C$.

</div>

<div data-mb-exercise="ct-30-17">

**Exercise 30.17.** Prove that an additive invariant sends $A\oplus B$ to $E(A)\oplus E(B)$.

</div>

<div data-mb-exercise="ct-30-18">

**Exercise 30.18.** Prove that derived Morita equivalent dg categories have the same additive and localizing invariants.

</div>
