# Chapter 29 — Relative Categories, Simplicial Localization, and Model Comparisons

Chapter 16 inverts an arrow in an ordinary category using the universal property of localization. We now test against $\infty$-categories, comparing natural transformations and higher homotopies along with the functors after inversion. We state the universal property and present it using simplicial localization and Rezk's construction. Finally we describe when fibrant and cofibrant replacement in a model category compute the mapping spaces directly.

## 29.1 Relative Categories and $\infty$-Localization

**Definition 29.1.** A relative category is a pair $(\mathcal C,W)$ where $\mathcal C$ is an ordinary category and $W\subseteq\mathcal C$ is a wide subcategory containing all objects and identities. The morphisms of $W$ are called weak equivalences.

**Definition 29.2.** An $\infty$-categorical localization of $(\mathcal C,W)$ is an $\infty$-category $\mathcal C[W^{-1}]$ together with a functor

$$
\ell:N(\mathcal C)\to\mathcal C[W^{-1}]
$$

whose images $\ell(W)$ are equivalences and such that for every $\infty$-category $D$, precomposition induces a fully faithful embedding

$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\hookrightarrow\operatorname{Fun}(N\mathcal C,D)
$$

whose essential image consists of functors taking $W$ to equivalences.

**Proposition 29.3.** If $\mathcal C[W^{-1}]$ exists, it is unique up to equivalence.

**Proof.** Write $\ell:N\mathcal C\to L$ and $\ell':N\mathcal C\to L'$ for the localization functors. By the universal property, $\ell'$ factors as $u\ell$ and $\ell$ factors as $v\ell'$, where $u:L\to L'$ and $v:L'\to L$ and the factorizations come with the corresponding equivalences in the functor categories. Thus $(vu)\ell\simeq\ell$ and $(uv)\ell'\simeq\ell'$. Precomposition with each localization functor is fully faithful, so $vu\simeq\operatorname{id}_L$ and $uv\simeq\operatorname{id}_{L'}$. The localizations are therefore equivalent under $N\mathcal C$. $\square$

**Definition 29.4.** The class $W$ is saturated if a morphism $f$ belongs to $W$ exactly when it becomes an isomorphism in the ordinary localization $\mathcal C[W^{-1}]_{\operatorname{ord}}$.

**Proposition 29.5.** The original morphisms that become equivalences in the $\infty$-localization form the saturation of $W$. They are exactly the morphisms that become isomorphisms in the ordinary localization $\mathcal C[W^{-1}]_{\operatorname{ord}}$.

**Proof.** Let $L=\mathcal C[W^{-1}]$. For an ordinary target $A$, every functor $L\to N(A)$ factors through $hL$ since the mapping spaces of $N(A)$ are discrete. Applying the same fact to $L\times\Delta^1$ gives the correspondence for natural transformations. With ordinary targets, Definition 29.2 thus gives $hL$ the universal property of the ordinary localization. By Definition 18.3, an original morphism becomes an equivalence in $L$ exactly when it becomes an isomorphism in $hL$. This identifies the two classes. If $W$ is replaced by that class, the original localization already inverts it, so localizing again gives the same ordinary localization. $\square$

For example, inverting the sole nonidentity arrow of $[1]$ in Chapter 16 gives the two-object groupoid $J$ as the ordinary localization. This proposition identifies it with the homotopy category of the corresponding higher localization. The models below supply the mapping spaces beyond the Hom sets recorded by the ordinary localization.

## 29.2 Simplicial Categories and Dwyer–Kan Equivalences

**Definition 29.6.** A simplicial category $\mathcal A$ is a $\mathbf{sSet}$-enriched category. Its objects form a set, and its Hom objects are simplicial sets

$$
\operatorname{Map}_{\mathcal A}(x,y),
$$

with composition given by simplicial maps

$$
\operatorname{Map}_{\mathcal A}(y,z)\times\operatorname{Map}_{\mathcal A}(x,y)\to\operatorname{Map}_{\mathcal A}(x,z).
$$

**Definition 29.7.** If $\mathcal A$ is a simplicial category, its homotopy category $\pi_0\mathcal A$ has the same objects and Hom sets defined by

$$
\pi_0\mathcal A(x,y)=\pi_0\operatorname{Map}_{\mathcal A}(x,y).
$$

**Definition 29.8.** A simplicial functor $F:\mathcal A\to\mathcal B$ is a Dwyer–Kan equivalence if it satisfies the following conditions.

1. For every $x,y$, the map of mapping simplicial sets
   $$
   \operatorname{Map}_{\mathcal A}(x,y)\to\operatorname{Map}_{\mathcal B}(Fx,Fy)
   $$
   is a weak homotopy equivalence.
2. $\pi_0F:\pi_0\mathcal A\to\pi_0\mathcal B$ is essentially surjective.

**Proposition 29.9.** A Dwyer–Kan equivalence induces an equivalence of homotopy categories.

**Proof.** The first condition gives isomorphisms on the Hom sets of $\pi_0$, so $\pi_0F$ is fully faithful. The second gives essential surjectivity. Hence $\pi_0F$ is an equivalence of categories. $\square$

## 29.3 From Simplicial Localization to Quasi-Categories

**External Theorem 29.15.** There is a homotopy coherent nerve functor

$$
N_{\operatorname{hc}}:\mathbf{sCat}\to\mathbf{sSet}
$$

It sends a simplicial category with Kan mapping objects to a quasi-category. Write $\mathfrak C[-]$ for its left adjoint. The objects of $\mathfrak C[\Delta^n]$ are $0,\ldots,n$. The mapping simplicial set from $i$ to $j$ for $i\le j$ is the nerve of the poset of subsets of $[i,j]$ that contain both endpoints $i,j$, ordered by inclusion. For $i>j$ it is empty. Composition takes unions of subsets. In particular, in the mapping simplicial set from $0$ to $2$, the inclusion $\{0,2\}\subset\{0,1,2\}$ is an edge comparing the direct edge with the two-step composite. A homotopy coherent $2$-simplex thus retains the comparison itself. [Lurie, HTT, Definition 1.1.5.1 and Proposition 1.1.5.10](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**Proposition 29.16.** If all the Hom simplicial sets of $\mathcal A$ are discrete, there is a natural isomorphism

$$
N_{\operatorname{hc}}(\mathcal A)\cong N(\pi_0\mathcal A).
$$

**Proof.** Put $A=\pi_0\mathcal A$. A simplicial functor into $\mathcal A$ is exactly an ordinary functor from the $\pi_0$-category of the source to $A$. Evaluating the free homotopy coherent category on $\Delta^n$ and applying $\pi_0$ gives $[n]$ because its mapping simplicial set from $i$ to $j$ is connected for $i\le j$. Thus an $n$-simplex of $N_{\operatorname{hc}}(\mathcal A)$ is precisely a functor $[n]\to A$. Faces and degeneracies come from precomposition, so the degreewise isomorphisms give a simplicial isomorphism. $\square$

**External Theorem 29.10 (Dwyer–Kan simplicial localization).** Every relative category $(\mathcal C,W)$ has a simplicial category $L(\mathcal C,W)$ called the simplicial localization. Take a fibrant replacement in the Bergner model structure so that its mapping simplicial sets become Kan complexes, and then take the homotopy coherent nerve. The resulting quasi-category realizes the $\infty$-categorical localization $\mathcal C[W^{-1}]$. The hammock localization gives an explicit Dwyer–Kan equivalent model.

The construction changes the form of the data at each step. Its input is an ordinary category with weak equivalences. Each Hom of $L(\mathcal C,W)$ is a simplicial set, and fibrant replacement replaces these Homs by Kan complexes. The functor $N_{\operatorname{hc}}$ then assembles the composition and coherence data into a quasi-category.

**External Theorem 29.17 (The Bergner–Joyal comparison).** The adjunction $\mathfrak C[-]\dashv N_{\operatorname{hc}}$ is a Quillen equivalence between simplicial categories with the Bergner model structure and simplicial sets with the Joyal model structure. The weak equivalences are Dwyer–Kan equivalences and categorical equivalences, respectively. [Lurie, HTT, Theorem 2.2.5.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

## 29.4 The $\infty$-Categories Presented by Model Categories

**Definition 29.11.** For a model category $\mathcal M$, denote the subcategory of weak equivalences by $W_{\mathcal M}$. Its underlying $\infty$-category is

$$
\mathcal M_\infty=\mathcal M[W_{\mathcal M}^{-1}].
$$

**External Theorem 29.12.** If $\mathcal M$ is a simplicial model category, with $x$ cofibrant and $y$ fibrant, then the mapping space in $\mathcal M_\infty$ is equivalent to the derived simplicial mapping space

$$
\operatorname{Map}_{\mathcal M_\infty}(x,y)\simeq\operatorname{Map}_{\mathcal M}(x,y).
$$

For a general model category, derived mapping spaces can be computed using cosimplicial or simplicial resolutions, or hammock localization.

**Corollary 29.13.** A Quillen equivalence induces an equivalence of underlying $\infty$-categories.

**Proof.** Theorem 16.9 gives a higher derived adjunction between the localizations. Taking homotopy categories recovers the adjunction of Theorem 16.8. If the original adjunction is a Quillen equivalence, the ordinary derived unit and counit have isomorphism components. Definition 18.3 therefore makes the higher unit and counit equivalences on each component, so the two derived functors are inverse equivalences. $\square$

**Remark 29.14.** Corollary 29.13 tests an existing higher unit and counit. The equivalence of homotopy categories alone supplies no such data. Example 18.18 computes two categories with equivalent homotopy categories and different mapping spaces.

## 29.5 Complete Segal spaces

**Definition 29.18.** A simplicial space is a functor

$$
X:\Delta^{op}\to\mathcal S.
$$

It satisfies the Segal condition if for all $n\ge2$ the natural map

$$
X_n\to X_1\times_{X_0}\cdots\times_{X_0}X_1
$$

is an equivalence.

**Definition 29.19.** The homotopy category of a Segal space $X$ has points of $X_0$ as objects. Its Hom set from $x$ to $y$ is the set of connected components of the homotopy fiber of $(d_1,d_0):X_1\to X_0\times X_0$ over $(x,y)$, and composition comes from the Segal equivalence. Write $X_{\operatorname{eq}}\subseteq X_1$ for the union of components of edges representing isomorphisms in the homotopy category. If the degeneracy map

$$
X_0\to X_{\operatorname{eq}}
$$

is an equivalence, call $X$ complete. CSS abbreviates complete Segal space.

**Proposition 29.20.** The Segal condition makes $X_0$ the space of objects, $X_1$ the space of morphisms, and $X_2$ the space encoding composition.

**Proof.** For $n=2$, the Segal map

$$
X_2\longrightarrow X_1\times_{X_0}X_1
$$

is an equivalence. For a given composable pair of edges its homotopy fiber is contractible. Taking the middle face $d_1$ of a $2$-simplex in that fiber gives a composite. For $n=3$, the Segal equivalence places the two orders of composition in faces of the same $3$-simplex, giving associativity coherence. $\square$

**External Theorem 29.21 (The Rezk nerve and the CSS model).** At level $n$, the Rezk classification diagram of a relative category takes the category of functors $[n]\to\mathcal C$ with only the natural transformations that belong objectwise to $W$, then takes its nerve. In general the classification diagram still needs a fibrant replacement in the complete Segal space model structure. This gives a complete Segal space presenting $\mathcal C[W^{-1}]$. If a space-valued diagram already satisfies the Segal condition, one can use Rezk completion directly. [Rezk, A model for the homotopy theory of homotopy theory, §3](https://arxiv.org/abs/math/9811037) [Mazel-Gee, The universality of the Rezk nerve, Theorem 3.8](https://arxiv.org/abs/1510.03150)

The Joyal–Tierney comparison relates complete Segal spaces to the Joyal model of quasi-categories. The Barwick–Kan comparison goes from the relative category model to complete Segal spaces. Theorem 29.17 connects the Joyal and Bergner models. [Joyal–Tierney, Quasi-categories vs Segal spaces](https://arxiv.org/abs/math/0607820) [Barwick–Kan, Relative categories: another model for the homotopy theory of homotopy theories](https://arxiv.org/abs/1011.1691)

## 29.6 Choosing a Model

| Given data or desired computation | Construction |
| --- | --- |
| An ordinary category $\mathcal C$ and a class $W$ to invert | Form a relative category, then use 29.10 or 29.21 to take the higher localization. |
| A simplicial model category and two objects whose mapping space is needed | Replace them by a cofibrant source and fibrant target as in 29.12, then use the enriched mapping simplicial set. |
| Mapping simplicial sets with strict enriched composition, to be studied using cones, slices, or inner horns | Take the homotopy coherent nerve as in 29.15. |
| The spaces of objects, morphisms, and composable strings in separate degrees | Use a complete Segal space and its levels $X_n$, as in Definitions 29.18–29.19. |

**Proposition 29.22.** A construction depending only on the universal property of $\infty$-categorical localization is invariant across the relative category, simplicial category, quasi-category, and complete Segal space models.

**Proof.** Pass from each model to the $\infty$-category it presents by the appropriate fibrant or cofibrant replacement. The derived equivalences of Theorems 29.17 and 29.21 identify the resulting presentations up to equivalence. If the construction is characterized only by the universal property of $\mathcal C[W^{-1}]$, the object obtained after changing models satisfies the same property, and uniqueness in Proposition 29.3 identifies the results up to equivalence. $\square$

**Example 29.23.** Presentable $\infty$-categories can be modeled by left Bousfield localizations of combinatorial model categories, or directly by accessible localizations of presheaf $\infty$-categories. Left adjoints, local objects, mapping spaces, and Bousfield localization have the same $\infty$-categorical meanings across these models.

## 29.7 Formal Consequences of Localization

**Proposition 29.24 (Deriving a relative functor).** Suppose

$$
F:(\mathcal C,W)\to(\mathcal D,V)
$$

is a relative functor, meaning $F(W)\subseteq V$. If both $\infty$-categorical localizations exist, there is an essentially unique functor

$$
\overline F:\mathcal C[W^{-1}]\to\mathcal D[V^{-1}]
$$

for which the diagram

$$
N\mathcal C\to\mathcal C[W^{-1}]\xrightarrow{\overline F}\mathcal D[V^{-1}]
$$

with

$$
N\mathcal C\xrightarrow{NF}N\mathcal D\to\mathcal D[V^{-1}]
$$

commutes up to equivalence. The construction is compatible with composition, and its space of choices is contractible.

**Proof.** The composite

$$
N\mathcal C\xrightarrow{NF}N\mathcal D\to\mathcal D[V^{-1}]
$$

sends $W$ to equivalences and therefore belongs to the essential image of the precomposition functor in Definition 29.2. The precomposition functor is an equivalence onto its essential image, so its homotopy fiber over the displayed composite is contractible. The points of that fiber are precisely $\overline F$ with a chosen comparison equivalence. For a composite $G\circ F$, deriving directly and deriving in succession both solve the same factorization problem, giving a compatible natural equivalence. $\square$

**Proposition 29.25 (Localization at isomorphisms).** If $W$ consists exactly of the isomorphisms of $\mathcal C$, then

$$
N\mathcal C\to\mathcal C[W^{-1}]
$$

is an equivalence of $\infty$-categories.

**Proof.** For an $\infty$-category $D$, every functor $N\mathcal C\to D$ automatically sends isomorphisms in $\mathcal C$ to equivalences in $D$. Hence the essential image condition of Definition 29.2 holds for every functor, so precomposition gives

$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\simeq\operatorname{Fun}(N\mathcal C,D)
$$

for every $D$. The $\infty$-categorical Yoneda criterion yields $\mathcal C[W^{-1}]\simeq N\mathcal C$. $\square$

**Proposition 29.26.** Dwyer–Kan equivalences of simplicial categories with Kan mapping spaces satisfy $2$-out-of-$3$.

**Proof.** Let $\mathcal A\xrightarrow{F}\mathcal B\xrightarrow{G}\mathcal C$ be simplicial functors. Taking $\pi_0$, the $2$-out-of-$3$ property of equivalences of ordinary categories supplies essential surjectivity in all three cases. For $x,y\in\mathcal A$, the composite is

$$
\operatorname{Map}_{\mathcal A}(x,y)\to
\operatorname{Map}_{\mathcal B}(Fx,Fy)\to
\operatorname{Map}_{\mathcal C}(GFx,GFy).
$$

The $2$-out-of-$3$ property of weak equivalences of simplicial sets handles the mapping-space condition for $F$ and $GF$. To test $G$ it gives that the second arrow is a weak equivalence. In this last case, $\pi_0F$ is known to be essentially surjective, so every object of $\mathcal B$ is homotopy equivalent to some $Fx$. Precomposition and postcomposition along these equivalences induce homotopy equivalences of mapping spaces. With inverse edges chosen, both composite actions are homotopic to the actions of identity edges. Since $G$ commutes with these actions, it induces weak equivalences on the mapping spaces for all pairs of objects of $\mathcal B$. $\square$

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-29)

<div data-mb-exercise="ct-29-1">

**Exercise 29.1.** Define a relative category.

</div>

<div data-mb-exercise="ct-29-2">

**Exercise 29.2.** State the universal property of $\infty$-categorical localization.

</div>

<div data-mb-exercise="ct-29-3">

**Exercise 29.3.** Prove uniqueness of a localization satisfying its universal property.

</div>

<div data-mb-exercise="ct-29-4">

**Exercise 29.4.** Define a saturated class of weak equivalences.

</div>

<div data-mb-exercise="ct-29-5">

**Exercise 29.5.** Define a simplicial category.

</div>

<div data-mb-exercise="ct-29-6">

**Exercise 29.6.** Define a Dwyer–Kan equivalence.

</div>

<div data-mb-exercise="ct-29-7">

**Exercise 29.7.** Prove that a Dwyer–Kan equivalence induces an equivalence of homotopy categories.

</div>

<div data-mb-exercise="ct-29-8">

**Exercise 29.8.** For a model category $\mathcal M$, define its underlying $\infty$-category.

</div>

<div data-mb-exercise="ct-29-9">

**Exercise 29.9.** Explain why Quillen equivalences compare mapping spaces as well as homotopy categories.

</div>

<div data-mb-exercise="ct-29-10">

**Exercise 29.10.** Describe the action of the homotopy coherent nerve.

</div>

<div data-mb-exercise="ct-29-11">

**Exercise 29.11.** Explain how the homotopy coherent nerve of a simplicial category with discrete Hom objects gives the ordinary nerve.

</div>

<div data-mb-exercise="ct-29-12">

**Exercise 29.12.** Define the Segal condition for a simplicial space.

</div>

<div data-mb-exercise="ct-29-13">

**Exercise 29.13.** Define a complete Segal space.

</div>

<div data-mb-exercise="ct-29-14">

**Exercise 29.14.** Explain the role of the Rezk nerve.

</div>

<div data-mb-exercise="ct-29-15">

**Exercise 29.15.** Explain why a construction characterized by the universal property of localization is independent of the model.

</div>

<div data-mb-exercise="ct-29-16">

**Exercise 29.16.** Prove that a relative functor induces an essentially unique functor between localizations.

</div>

<div data-mb-exercise="ct-29-17">

**Exercise 29.17.** Prove that if only ordinary isomorphisms are inverted, the $\infty$-localization is equivalent to the ordinary nerve.

</div>

<div data-mb-exercise="ct-29-18">

**Exercise 29.18.** Prove that Dwyer–Kan equivalences satisfy $2$-out-of-$3$.

</div>
