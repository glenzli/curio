# Appendix B — The Comparison Theorem for Sites

For a full subcategory $\mathcal D\subset\mathcal C$, recovering a sheaf on $\mathcal C$ from a sheaf on $\mathcal D$ requires checking compatibility on overlaps using the subcategory. An overlap object outside $\mathcal D$ can itself be covered by objects of $\mathcal D$. This version applies to both profinite and extremally disconnected test spaces.

## B.1 A basis subsite

Let $\mathcal C$ be a small category with fiber products and the Grothendieck pretopology of Chapter 1. Let $\mathcal D\subset\mathcal C$ be a full subcategory and suppose every $U\in\mathcal C$ has a cover $\{D_i\to U\}_i$ with $D_i\in\mathcal D$. Call such a family a $\mathcal D$-cover. Every $\mathcal C$-cover $\{U_a\to U\}_a$ has a $\mathcal D$-refinement. Choose a $\mathcal D$-cover of each $U_a$ and compose its arrows with $U_a\to U$.

On $\mathcal D$, a sieve is a family of arrows to one object $D$ closed under precomposition. It is covering if it contains a $\mathcal D$-cover. This gives the induced topology $J|_{\mathcal D}$. The maximal sieve contains the identity cover. To pull back a covering sieve along $D'\to D$, pull back a contained cover in $\mathcal C$ and refine each pullback object by a $\mathcal D$-cover. Composition of covers gives transitivity. Equivalently, if a $\mathcal D$-sieve generates a covering sieve in $\mathcal C$, choose a $\mathcal C$-cover in the generated sieve and take a $\mathcal D$-refinement. Each refinement arrow factors through an arrow of the original sieve, and fullness implies that it belongs to that sieve.

## B.2 Checking overlaps in the subcategory

Let $G$ be a presheaf on $\mathcal D$. For a $\mathcal D$-cover $\{p_i:D_i\to U\}_i$, a family $g_i\in G(D_i)$ matches if for every $D'\in\mathcal D$ and maps $u:D'\to D_i$, $v:D'\to D_j$ with $p_i u=p_j v$, we have

$$
G(u)(g_i)=G(v)(g_j).
$$

If $U\in\mathcal D$, this is exactly the condition that the $g_i$ give compatible data on the generated sieve by restriction along arrows factoring through the $D_i$. Hence $G$ is a sheaf for the induced topology if and only if every matching family on a $\mathcal D$-cover glues uniquely. To see that the criterion handles every covering sieve, pick a cover in the sieve and glue. Along any arrow in the sieve, pull back the chosen cover and take a $\mathcal D$-refinement. The glued section and the original data agree on the refinement, so uniqueness gives equality on the domain of the arrow.

When $D_i\times_U D_j$ belongs to $\mathcal D$, one may test matching on that fiber product. When the overlap lies outside $\mathcal D$, for a sheaf $G$ we can use a $\mathcal D$-cover of the overlap. Pull it back along any $D'\to D_i\times_U D_j$, take a further $\mathcal D$-refinement, and use separatedness of $G$ to deduce equality on $D'$.

## B.3 Extending a sheaf from the basis

For a sheaf $G$ on $\mathcal D$, define

$$
\widetilde G(U)=\varprojlim_{(D\xrightarrow{a}U)\in(\mathcal D/U)^{\operatorname{op}}}G(D).
$$

An object of $\mathcal D/U$ is an arrow $a:D\to U$ with $D\in\mathcal D$. A morphism from $a':D'\to U$ to $a$ is a map $b:D'\to D$ such that $ab=a'$. An element of the limit consists of choices $x_a\in G(D)$ at all $a:D\to U$, satisfying $x_{a b}=G(b)(x_a)$ for every $b:D'\to D$ in $\mathcal D$. For $f:V\to U$, restriction sends $(x_a)_a$ to $(x_{f c})_{c:D\to V}$. The identity and composition laws follow, so $\widetilde G$ is a presheaf on $\mathcal C$.

## B.4 Computing the extension from any cover

Let $\{p_i:D_i\to U\}_i$ be a $\mathcal D$-cover. Restriction sends an element of $\widetilde G(U)$ to the matching family $g_i=x_{p_i}$. Conversely, given a matching family, pull back to $D_i\times_U D\to D$ for each $a:D\to U$. Cover the pullback objects in $\mathcal D$ and compose to get a $\mathcal D$-cover $\{q_l:D_l'\to D\}_l$. Each $D_l'$ also has a map $r_l$ to a $D_i$. Use the section $G(r_l)(g_i)$ there. For any overlap test in $\mathcal D$, the two composites to $U$ agree, so the sections match. The sheaf condition for $G$ glues them uniquely to $x_a\in G(D)$.

Any two choices give the same sections on a common $\mathcal D$-refinement, obtained by taking fiber products in $\mathcal C$ and covering them again in $\mathcal D$. Separatedness then gives the same $x_a$. Pulling the local data back along $b:D'\to D$ and refining likewise gives $x_{a b}=G(b)(x_a)$. When $a=p_i$, the sections used in the construction agree with the original $g_i$ on every local test, so $x_{p_i}=g_i$. If we start with a compatible family $x_a$, its restrictions to the $D_l'$ are exactly the prescribed local sections, and uniqueness recovers the original $x_a$. These constructions are inverse, computing the extension from the matching families for any $\mathcal D$-cover.

## B.5 The extension satisfies the sheaf condition

Take a $\mathcal C$-cover $\{U_a\to U\}_a$ and a matching family $s_a\in\widetilde G(U_a)$. Cover each $U_a$ by $\{D_{a\alpha}\to U_a\}_\alpha$ in $\mathcal D$ and compose these into a $\mathcal D$-cover of $U$. The components of $s_a$ on the $D_{a\alpha}$ form a matching family. Indeed, any two overlap tests on an object of $\mathcal D$ combine to an arrow into $U_a\times_U U_b$. Since $s_a,s_b$ agree on that overlap, the two components agree on the test object. The bijection of B.4 gives a unique $s\in\widetilde G(U)$. Check $s|_{U_a}=s_a$ on the chosen $\mathcal D$-cover term by term. This gives existence and uniqueness, so $\widetilde G$ is a sheaf.

## B.6 Restriction and extension are inverse

**Theorem B.1 (site comparison).** Under the hypotheses of B.1 the restriction functor

$$
\rho:\operatorname{Sh}(\mathcal C,J)\longrightarrow
\operatorname{Sh}(\mathcal D,J|_{\mathcal D})
$$

is an equivalence of categories with quasi-inverse $G\mapsto\widetilde G$.

**Proof.** Let $F$ be a sheaf on $\mathcal C$. For a matching family on a $\mathcal D$-cover, use a $\mathcal D$-cover of each overlap to verify agreement on that overlap. The sheaf condition of $F$ then gives unique gluing, so $F|_{\mathcal D}$ is a sheaf for the induced topology. For every $U\in\mathcal C$, the same argument identifies $F(U)$ with matching families on any $\mathcal D$-cover of $U$. By B.4, the natural restriction map $F(U)\to\widetilde{(F|_{\mathcal D})}(U)$ is bijective.

Conversely, for $D\in\mathcal D$, the value of a compatible family at $(D,\operatorname{id}_D)$ gives $\widetilde G(D)\cong G(D)$, with inverse given by restriction along all $\mathcal D$-arrows. The constructions commute with restriction and sheaf morphisms, giving natural isomorphisms. $\square$

**Corollary B.2.** If full subcategories $\mathcal D_1,\mathcal D_2\subset\mathcal C$ both satisfy the covering hypothesis of B.1, their sheaf categories for the induced topologies are equivalent.

**Proof.** Apply Theorem B.1 to each inclusion. $\square$

The same construction applies to abelian-group-valued sheaves. The limits are taken in $\mathbf{Ab}$, and the natural isomorphisms on each test object are induced by restrictions and hence preserve the group operations.

## B.7 Application to condensed sets

At the fixed bound of Appendix A, Proposition A.3 gives an extremally disconnected cover of every compact Hausdorff space. Extremally disconnected compact Hausdorff spaces are profinite, so both $\mathbf{ED}_\kappa$ and $\mathbf{ProFin}_\kappa$ satisfy the covering hypothesis of B.1. Restriction therefore gives equivalences

$$
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}})
\simeq \operatorname{Sh}(\mathbf{ProFin}_\kappa,J_{\operatorname{surj}})
\simeq \operatorname{Sh}(\mathbf{ED}_\kappa,J|_{\mathbf{ED}_\kappa}).
$$

A fiber product of profinite spaces over a compact Hausdorff base is profinite by Lemma 5.5, so the matching condition on that site can use the usual fiber product equalizer.

**Corollary B.3 (sheaf condition on the extremally disconnected site).** A presheaf $G$ of sets or abelian groups on the extremally disconnected site is a sheaf if and only if it takes finite disjoint unions to products. The empty disjoint union corresponds to the terminal object.

**Proof.** For a finite jointly surjective family $\{E_i\to E\}_i$ of extremally disconnected objects, Proposition 6.7 gives a section $\sigma$ of $q:\coprod_i E_i\to E$. The subspaces $E_i'=\sigma^{-1}(E_i)$ are clopen and extremally disconnected, since closure of an open set in a clopen subspace agrees with closure in the original space. They form a finite clopen partition of $E$. The maps $E_i'\to E_i$ furnished by $\sigma$ show that the partition refines the cover. Thus finite clopen partitions form a basis of covers for the induced topology. Distinct parts of a partition overlap on the empty space, and the self-overlap of a part is that part. The empty cover requires $G(\varnothing)$ to be terminal. The remaining matching conditions are thus equivalent to $G(E)\cong\prod_iG(E_i')$. $\square$

## Exercises

**Exercise B.1.** Check how the local sections built from two covers in B.4 agree on the common refinement.

**Exercise B.2.** For the open-set site of a poset category, read Theorem B.1 as the statement that a sheaf is determined by its values on a basis of open sets.

**Exercise B.3.** For the basis condition of $\mathbf{ProFin}$ in $\mathbf{CHaus}$, explain why the fiber products can still be covered by profinite spaces.
