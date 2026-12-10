# Chapter 50 — Stacks, Gerbes, and Nonabelian Cohomology

If all local objects are trivial, can the glued global objects still differ? A $\mathbb Z/2$-torsor on the circle gives an example. It is trivial on each of two open arcs, but the two components of their overlap can be glued by different isomorphisms. For groupoid-valued objects, the Čech condition of [Chapter 21](21_higher_topos_theory.md) records these isomorphisms and the morphisms comparing the glued objects.

## 50.1 Prestacks and stacks

**Definition 50.1.** Let $(\mathcal C,J)$ be a site. Here a prestack means a groupoid-valued pseudofunctor

$$
F:\mathcal C^{op}\to\mathbf{Grpd}.
$$

We write the formulas for covering families admitting pullbacks of overlaps. On a general site one can use covering sieves. The coherence isomorphisms between iterated restrictions of a pseudofunctor are understood in the formulas.

**Definition 50.2.** A prestack $F$ is a stack if, for each cover $\mathcal U=\{U_i\to U\}$, the natural restriction functor

$$
F(U)\longrightarrow\operatorname{Desc}(F,\mathcal U)
$$

is an equivalence of groupoids. See Definition 50.4 for the objects and morphisms of the descent groupoid on the right.

**Proposition 50.3.** A set-valued sheaf can be regarded as a stack valued in discrete groupoids.

**Proof.** In a discrete groupoid, an isomorphism on overlaps is equality of sections. Thus bijectivity on objects of the comparison functor is the equalizer condition of [Proposition 21.5](21_higher_topos_theory.md). $\square$

## 50.2 Gluing objects and isomorphisms

**Definition 50.4.** An object of the descent groupoid $\operatorname{Desc}(F,\mathcal U)$ of a cover $\mathcal U=\{U_i\to U\}$ consists of local objects $x_i\in F(U_i)$, isomorphisms

$$
\phi_{ij}:x_i|_{U_{ij}}\xrightarrow{\sim}x_j|_{U_{ij}}
$$

and the cocycle condition on triple overlaps

$$
\phi_{jk}\phi_{ij}=\phi_{ik}
$$

Restricting the triple-overlap condition along the diagonal shows that each $\phi_{ii}$ pulls back to the identity along the diagonal. A morphism $(x_i,\phi_{ij})\to(y_i,\psi_{ij})$ is a family of isomorphisms $\alpha_i:x_i\to y_i$ satisfying on each double overlap

$$
\psi_{ij}\,\alpha_i|_{U_{ij}}=\alpha_j|_{U_{ij}}\,\phi_{ij}.
$$

**Proposition 50.5.** The stack condition gives effective gluing of local objects with descent data.

**Proof.** Essential surjectivity supplies a global object $x$ and an identification of its restrictions with the given descent datum. Full faithfulness gives a unique isomorphism between two such gluings that respects the chosen identifications. A global object may still have automorphisms if only its isomorphism class is specified. $\square$

Gluing local isomorphisms verifies full faithfulness of the comparison functor. Realizing every local object datum also requires essential surjectivity. We check both conditions for torsors below.

## 50.3 Classifying stacks and torsors

**Definition 50.6.** Let $G$ be a sheaf of groups on the site. A $G$-torsor is a sheaf $P$ with a right $G$-action, locally isomorphic to the regular right action of $G$ on itself.

**Definition 50.7.** The classifying stack $BG$ sends $U$ to the groupoid of $G|_U$-torsors on $U$.

**External Theorem 50.8.** The functor $BG$ is a stack. Define nonabelian cohomology $H^1(U,G)$ to be the set $\pi_0 BG(U)$ of isomorphism classes, pointed by the trivial torsor. If $G$ is a sheaf of abelian groups, this agrees with ordinary sheaf cohomology $H^1(U,G)$. See [Giraud, *Cohomologie non abélienne*, Chapter III](https://link.springer.com/chapter/10.1007/978-3-662-62103-5_5) and [Stacks Project, Tag 03AG](https://stacks.math.columbia.edu/tag/03AG).

**Gluing objects and morphisms.** Given local torsors $P_i$ with transitions $\phi_{ij}$, for $V\to U$ write $V_i=V\times_U U_i$ and $V_{ij}=V\times_U U_i\times_U U_j$. Define $P(V)$ as the compatible families of local sections

$$
\bigl\{(s_i)_i\in\prod_iP_i(V_i):\ \phi_{ij}(s_i|_{V_{ij}})=s_j|_{V_{ij}}\text{ for all }i,j\bigr\}.
$$

Both sets of restrictions in the definition are sheaf morphisms, so this equalizer gives a sheaf. If $V\to U$ factors through some $U_i$, pull $s\in P_i(V)$ back along $V_j\to V$ and transport by $\phi_{ij}$ to get a section in $P_j(V_j)$. The triple-overlap condition gives compatibility. Conversely, for a compatible family restrict its component on $V_i$ along the diagonal section $V\to V_i$ to get $s$. Compatibility recovers the original components, giving $P|_{U_i}\cong P_i$. The componentwise right actions are compatible with $\phi_{ij}$, so they glue to a global action that is locally a torsor. Compatible local equivariant isomorphisms act on this equalizer componentwise, and their compatible inverses show they descend uniquely. This proves essential surjectivity and full faithfulness. See [Stacks Project, Tag 04TS](https://stacks.math.columbia.edu/tag/04TS) for general sheaf gluing.

**Proposition 50.9.** If $G$ is the trivial group sheaf, then $BG$ is equivalent to the terminal stack.

**Proof.** A torsor under the trivial group has exactly one section on each member of a trivializing cover. The sections restrict to the same unique section on overlaps. Pulling the cover back to any test object gives the same gluing of a unique section, so the torsor is isomorphic to the terminal sheaf and has only the identity automorphism. $\square$

## 50.4 Gerbes

**Definition 50.10.** A stack $\mathcal G$ is a gerbe if for each $V\in\mathcal C$ there is a cover $\{V_i\to V\}$ with all $\mathcal G(V_i)$ nonempty, and any $x,y\in\mathcal G(V)$ become isomorphic on some cover.

**Definition 50.11.** Let $A$ be a sheaf of abelian groups. An $A$-banded gerbe has isomorphisms $\underline{\operatorname{Aut}}(x)\simeq A|_V$ for each object $x$ of each $\mathcal G(V)$. These isomorphisms are compatible with restriction and identify conjugation induced by any $x\cong y$ with the identity of $A|_V$.

**External Theorem 50.12.** If $A$ is a sheaf of abelian groups, the equivalence classes of $A$-banded gerbes are classified by ordinary sheaf cohomology

$$
H^2(U,A)
$$

Here $H^2(U,A)$ is abelian sheaf cohomology on the slice site. The zero class corresponds to $BA|_U$, and equivalences in the classification must preserve the given band. See [Giraud, *Cohomologie non abélienne*, Chapter IV, §3.4.2](https://link.springer.com/chapter/10.1007/978-3-662-62103-5_6).

For example, if $\mathcal G(U)$ has an object $x$, then $\underline{\operatorname{Iso}}(x|_V,y)$ is an $A|_V$-torsor by precomposition with automorphisms of $x|_V$. This gives $\mathcal G|_U\to BA|_U$. After locally choosing $x|_V\cong y$, morphisms identify with translations by $A|_V$, so the functor gives an isomorphism of the sheaves of morphisms. Any $A$-torsor is locally trivial. Applying the same morphism correspondence to its transition translations and gluing via the stack condition gives its preimage. Thus the gerbe has a global object precisely when it is equivalent to $BA|_U$.

## 50.5 Transitions on double overlaps and the circle example

**Proposition 50.13.** For a sheaf of groups $G$, the transition maps of a right $G$-torsor on a trivializing cover $\{U_i\to U\}$ give a 1-cocycle

$$
g_{ij}\in G(U_{ij})
$$

satisfying $g_{ij}g_{jk}=g_{ik}$.

**Proof.** Let $\phi_i:P|_{U_i}\to G|_{U_i}$ be a right $G$-equivariant trivialization. Here $g_{ij}$ goes from patch $j$ to patch $i$, so Definition 50.4 uses the opposite indexing $g_{ji}$. An equivariant automorphism $h$ of the regular right $G$-action satisfies $h(x)=h(1)x$. Thus $\phi_i\phi_j^{-1}$ is left multiplication by $g_{ij}=(\phi_i\phi_j^{-1})(1)$, and composition on a triple overlap gives

$$
g_{ij}g_{jk}=g_{ik}.
$$

$\square$

Take $X=S^1$ with cover $U=X\setminus\{1\}$ and $V=X\setminus\{-1\}$, and let $G$ be the sheaf of locally constant $\mathbb Z/2$-valued functions. Both $U$ and $V$ are connected, and their overlap has upper and lower components. Take trivial torsors on both arcs and let the transition from $V$ to $U$ add $0$ on the upper component and $1$ on the lower component. Use inverse transitions in the reverse direction and identity transitions for the same arc. The triple-overlap condition holds because a repeated arc reduces composition to an identity or an inverse law. Theorem 50.8 gives a global torsor.

A global section would have constant coordinates $h_U,h_V\in\mathbb Z/2$ on $U,V$. Compatibility would require $h_U-h_V$ to equal $0$ on the upper component and $1$ on the lower component, a contradiction. Thus there is no global section and the torsor is nontrivial. The two trivial local objects specify this gluing only with the transition isomorphisms.

More generally, a torsor trivial on this cover has transition values $(a,b)\in(\mathbb Z/2)^2$ on the two overlap components. Changing the two trivializations adds $h_U-h_V$ to both values, so $b-a$ classifies the isomorphism classes. If $b-a=0$ the transitions reduce to identities, and $b-a=1$ is the case with no global section.

## 50.6 Higher stacks

**Definition 50.14.** Here a higher stack is a sheaf of spaces satisfying the hyperdescent condition of [Definition 21.B](21_higher_topos_theory.md):

$$
F:\mathcal C^{op}\to\mathcal S.
$$

**Proposition 50.15.** With stack morphisms and invertible natural transformations between them, the nerve gives an equivalence between groupoid-valued stacks and the $1$-truncated part of hypercomplete space-valued sheaves.

**Proof.** The nerve identifies the homotopy theory of groupoids, equivalences, and natural isomorphisms with $1$-truncated spaces. Groupoid-valued pseudofunctors correspond to coherent functors into those spaces. The pointwise nerve identifies the descent groupoid with the Čech limit in spaces. Conversely, the fundamental groupoid recovers local objects, transitions, and their compatibility. The resulting sheaves of spaces are exactly the $1$-truncated sheaves, and Chapter 21 shows that every finitely truncated sheaf is hypercomplete. $\square$

**Proposition 50.16.** If $F$ is a groupoid-valued stack and $x,y\in F(U)$, then the isomorphism presheaf

$$
V\longmapsto \operatorname{Iso}_{F(V)}(x|_V,y|_V)
$$

is a sheaf on $U$.

**Proof.** For any $V\to U$ and any cover of its source, overlap-compatible local isomorphisms give precisely a morphism of Definition 50.4 between the restrictions of $x|_V$ and $y|_V$. Full faithfulness of the comparison functor recovers a unique isomorphism in $F(V)$. $\square$

The torsor on the circle with no global section is still a global object from effective descent data. [The next chapter](51_categorical_galois_theory_descent_and_effective_descent.md) moves to slices along a morphism, distinguishing whether given data come from a global object and whether compatible local morphisms descend uniquely.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-50)

<div data-mb-exercise="ct-50-1">

**Exercise 50.1.** Define a groupoid-valued prestack.

</div>

<div data-mb-exercise="ct-50-2">

**Exercise 50.2.** Define the stack condition.

</div>

<div data-mb-exercise="ct-50-3">

**Exercise 50.3.** Prove that a set-valued sheaf is a discrete stack.

</div>

<div data-mb-exercise="ct-50-4">

**Exercise 50.4.** Write down descent data.

</div>

<div data-mb-exercise="ct-50-5">

**Exercise 50.5.** Explain how the stack condition gives effective gluing.

</div>

<div data-mb-exercise="ct-50-6">

**Exercise 50.6.** Define a $G$-torsor.

</div>

<div data-mb-exercise="ct-50-7">

**Exercise 50.7.** Define the classifying stack $BG$.

</div>

<div data-mb-exercise="ct-50-8">

**Exercise 50.8.** Explain the relation between $H^1(U,G)$ and torsors.

</div>

<div data-mb-exercise="ct-50-9">

**Exercise 50.9.** Prove that the classifying stack of the trivial group is terminal.

</div>

<div data-mb-exercise="ct-50-10">

**Exercise 50.10.** Define a gerbe and an $A$-banded gerbe.

</div>

<div data-mb-exercise="ct-50-11">

**Exercise 50.11.** Explain the relation between $H^2(U,A)$ and gerbes.

</div>

<div data-mb-exercise="ct-50-12">

**Exercise 50.12.** Write the Čech 1-cocycle of a $G$-torsor on a trivializing cover. For $\mathbb Z/2$-torsors trivial on the chosen circle cover, compute how transition values change with trivialization, how many isomorphism classes occur, and which have a global section.

</div>

<div data-mb-exercise="ct-50-13">

**Exercise 50.13.** Define higher stacks.

</div>

<div data-mb-exercise="ct-50-14">

**Exercise 50.14.** Explain how 1-stacks embed into higher stacks.

</div>

<div data-mb-exercise="ct-50-15">

**Exercise 50.15.** Prove that the isomorphism presheaf of two objects of a stack is a sheaf.

</div>
