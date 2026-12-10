# Chapter 3 — Limits and Colimits

Given $A\to C\leftarrow B$, a pair of maps to $A$ and $B$ defines a map into the pullback precisely when the two maps agree after composition into $C$. For an arbitrary diagram, a limit represents families of maps satisfying the corresponding compatibility conditions. Reversing the arrows gives colimits. We will use products to assemble families of maps and equalizers to impose compatibility equations, then apply both constructions to presheaves.

By default, the indexing category $\mathcal J$ is $\mathcal U$-small and the target category $\mathcal C$ is locally $\mathcal U$-small, so cone morphisms and all Hom sets still belong to $\mathbf{Set}_{\mathcal U}$. For diagrams at the level of $\mathcal V$, strengthen the completeness hypotheses accordingly.

## 3.1 Cones and Limits

**Definition 3.1.** Let $\mathcal J$ be $\mathcal U$-small and let $D:\mathcal J\to\mathcal C$ be a diagram. A cone with vertex $X\in\mathcal C$ over $D$ consists of a family of morphisms

$$
\lambda_j:X\to D(j),\qquad j\in\mathcal J
$$

such that for every morphism $\alpha:j\to k$,

$$
D(\alpha)\circ\lambda_j=\lambda_k.
$$

A cone morphism between cones $(X,\lambda)$ and $(Y,\mu)$ is a morphism $u:X\to Y$ satisfying

$$
\mu_j u=\lambda_j\qquad(\forall j\in\mathcal J).
$$

Identities and composition are inherited from $\mathcal C$ and respect these equations. This gives the locally $\mathcal U$-small category of cones $\operatorname{Cone}(D)$.

**Definition 3.2.** A limit of a diagram $D$ is a terminal object in its cone category $\operatorname{Cone}(D)$. Explicitly, it is a cone $(L,\pi_j:L\to D(j))$ such that for every cone $(X,\lambda_j)$ there is a unique morphism $u:X\to L$ satisfying

$$
\pi_j\circ u=\lambda_j
$$

for every $j$. We write

$$
L=\lim_{\mathcal J}D.
$$

The notation denotes the vertex of a chosen limit cone. Different choices have canonically isomorphic vertices.

**Proposition 3.3 (Uniqueness of the limit cone).** If $(L,\pi_j)$ and $(L',\pi'_j)$ are limit cones over $D$, then there is a unique isomorphism

$$
u:L\xrightarrow{\cong}L'
$$

satisfying $\pi'_j u=\pi_j$ for every $j$. The uniqueness is among cone morphisms and so requires preservation of every projection.

**Proof.** Since $(L',\pi')$ is terminal in $\operatorname{Cone}(D)$, there is a unique cone morphism $u:(L,\pi)\to(L',\pi')$. Likewise there is a unique cone morphism $v:(L',\pi')\to(L,\pi)$. Both the composite $vu$ and $\operatorname{id}_{(L,\pi)}$ are cone morphisms from the terminal object $(L,\pi)$ to itself, so they agree. Similarly, $uv=\operatorname{id}_{(L',\pi')}$, so $u$ is invertible. Any other isomorphism $u'$ satisfying $\pi'_ju'=\pi_j$ is a morphism between the same two cones. Terminality gives $u'=u$. $\square$

## 3.2 Basic Examples

**Example 3.4.** If $\mathcal J=\varnothing$, a cone from $X$ over the empty diagram carries no additional data. A limit of the empty diagram is a terminal object.

**Definition 3.5.** The product of objects $A,B\in\mathcal C$ is the limit of their discrete two-object diagram, written $A\times B$. It comes with projections

$$
p_A:A\times B\to A,\qquad p_B:A\times B\to B
$$

and satisfies the natural bijection

$$
\mathcal C(X,A\times B)\cong\mathcal C(X,A)\times\mathcal C(X,B).
$$

The bijection sends $u:X\to A\times B$ to $(p_Au,p_Bu)$ and is natural in $X\in\mathcal C^{\operatorname{op}}$. Between two product cones there is only one isomorphism preserving $p_A,p_B$. The underlying objects can have other isomorphisms. For example, in $\mathbf{Set}_{\mathcal U}$ take $A=B=2$. The set $2\times2$ has many permutations, and only the identity preserves both standard projections.

**Definition 3.6.** An equalizer of parallel morphisms $f,g:A\to B$ is an object $E$ with a morphism $e:E\to A$ satisfying $f e=g e$, such that for every $h:X\to A$ with $fh=gh$ there is a unique $u:X\to E$ with $e u=h$.

**Example 3.7.** In $\mathbf{Set}$, the equalizer of $f,g:A\to B$ is the subset

$$
\{a\in A\mid f(a)=g(a)\}\subseteq A
$$

with its inclusion map.

Given $A\xrightarrow{f}C\xleftarrow{g}B$, the limit of this diagram is called the pullback and is written $A\times_C B$. Its projections $p_A,p_B$ satisfy $fp_A=gp_B$, and every pair satisfying $fu=gv$ with legs $u:X\to A$ and $v:X\to B$ factors uniquely through the pullback. The leg to $C$ is determined by this equation.

## 3.3 Constructing Finite Limits

**Theorem 3.8.** If a category $\mathcal C$ has a terminal object, all binary products, and all equalizers, then $\mathcal C$ has all finite limits.

**Proof.** Let $D:\mathcal J\to\mathcal C$, where $\mathcal J$ has finitely many objects and morphisms. First construct the product of any finite family by induction. Use a terminal object for the empty product. For $n+1$ objects, form the binary product of the product of the first $n$ objects with the last object. Thus both of the following finite products exist:

$$
P=\prod_{j\in\operatorname{Ob}\mathcal J}D(j),
\qquad
Q=\prod_{\alpha:j\to k}D(k).
$$

For every morphism $\alpha:j\to k$, there are two morphisms from $P$ to $D(k)$:

$$
D(\alpha)\circ p_j:P\to D(k),
\qquad
p_k:P\to D(k).
$$

By the universal property of products, these components give two morphisms

$$
s,t:P\rightrightarrows Q.
$$

Take their equalizer

$$
E\xrightarrow{e}P.
$$

Set $\pi_j=p_j\circ e:E\to D(j)$. The equalizer condition $s e=t e$ says precisely that for every $\alpha:j\to k$,

$$
D(\alpha)\pi_j=\pi_k,
$$

so $(E,\pi_j)$ is a cone.

If $(X,\lambda_j)$ is any cone, the universal property of the product gives a unique $h:X\to P$ with $p_j h=\lambda_j$. The cone condition gives $s h=t h$, so the equalizer property gives a unique $u:X\to E$ with $e u=h$. Hence $\pi_j u=\lambda_j$.

Finally, this $u$ is unique among cone morphisms. If $u':X\to E$ also satisfies $\pi_j u'=\lambda_j$, then for all the product projections we have

$$
p_j e u'=\lambda_j=p_j e u.
$$

Uniqueness for the product gives $eu'=eu$. The equalizer morphism $e$ is monic. If $er=er'$, then $r,r'$ are both factorizations of the same morphism through $e$, and uniqueness for the equalizer gives $r=r'$. Thus $u'=u$, and $(E,\pi)$ is a limit cone. $\square$

## 3.4 Cocones and Colimits

**Definition 3.9.** A cocone from a diagram $D:\mathcal J\to\mathcal C$ to an object $X$ is a family of morphisms

$$
\iota_j:D(j)\to X
$$

such that for every $\alpha:j\to k$,

$$
\iota_k\circ D(\alpha)=\iota_j.
$$

**Definition 3.10.** A colimit is a cocone $(\operatorname{colim}D,\iota_j)$ such that for every cocone $(X,\mu_j)$ there is a unique morphism $u:\operatorname{colim}D\to X$ satisfying $u\iota_j=\mu_j$.

Coproducts and coequalizers are dual to products and equalizers, respectively. The colimit of a diagram $A\xleftarrow{f}C\xrightarrow{g}B$ is called a pushout and is written $A\sqcup_C B$. A morphism from $A\sqcup_C B$ to $X$ corresponds to a pair satisfying $uf=vg$, with legs $u:A\to X$ and $v:B\to X$.

**Corollary 3.11.** If a category has an initial object, all binary coproducts, and all coequalizers, then it has all finite colimits.

**Proof.** Apply Theorem 3.8 to the opposite category. $\square$

## 3.5 Pointwise Limits and Colimits in Functor Categories

**Proposition 3.12.** Let $\mathcal A,\mathcal J$ be $\mathcal U$-small, and suppose $\mathcal C$ is locally $\mathcal U$-small and has all limits of shape $\mathcal J$. For every diagram

$$
D:\mathcal J\to\operatorname{Fun}(\mathcal A,\mathcal C),
$$

the limit exists in the functor category and is computed pointwise:

$$
(\lim_{\mathcal J}D)(A)\cong\lim_{\mathcal J}(D(-)(A)).
$$

Dually, if $\mathcal C$ has all colimits of shape $\mathcal J$, then the functor category has colimits of that shape, also computed pointwise.

**Proof.** For each $A\in\mathcal A$, let

$$
L(A)=\lim_{j\in\mathcal J}D(j)(A)
$$

with projections

$$
\pi_{j,A}:L(A)\to D(j)(A).
$$

If $u:A\to B$ is a morphism in $\mathcal A$, then for each $j$ there is a morphism

$$
D(j)(u):D(j)(A)\to D(j)(B).
$$

The family

$$
D(j)(u)\circ\pi_{j,A}:L(A)\to D(j)(B)
$$

is a cone over the diagram $j\mapsto D(j)(B)$ because for $\alpha:j\to k$,

$$
D(k)(u)\pi_{k,A}
=D(k)(u)D(\alpha)_A\pi_{j,A}
=D(\alpha)_B D(j)(u)\pi_{j,A}.
$$

By the universal property of the limit $L(B)$, there is a unique morphism

$$
L(u):L(A)\to L(B)
$$

such that

$$
\pi_{j,B}L(u)=D(j)(u)\pi_{j,A}
$$

for every $j$. If $u=\operatorname{id}_A$, then $L(u)$ and $\operatorname{id}_{L(A)}$ have the same composites with all projections $\pi_{j,A}$, so they agree. If $A\xrightarrow{u}B\xrightarrow{v}C$, the composites of $L(v)L(u)$ and $L(vu)$ with each projection $\pi_{j,C}$ are both

$$
D(j)(v)D(j)(u)\pi_{j,A}=D(j)(vu)\pi_{j,A},
$$

so uniqueness for the limit makes them equal. Thus $L:\mathcal A\to\mathcal C$ is a functor.

For each $j$, the family of projections $\pi_{j,A}$ is natural in $A$, since the equation above is precisely the naturality square

$$
D(j)(u)\pi_{j,A}=\pi_{j,B}L(u).
$$

Thus $\pi_j:L\Rightarrow D(j)$ is a cone in the functor category.

Suppose $M:\mathcal A\to\mathcal C$ comes with a cone $\lambda_j:M\Rightarrow D(j)$. For each $A$, the family $\lambda_{j,A}:M(A)\to D(j)(A)$ is a cone in $\mathcal C$ over $j\mapsto D(j)(A)$. Thus there is a unique

$$
\lambda_A:M(A)\to L(A)
$$

such that $\pi_{j,A}\lambda_A=\lambda_{j,A}$. If $u:A\to B$, then the composites of $L(u)\lambda_A$ and $\lambda_B M(u)$ with the projection $\pi_{j,B}$ are both

$$
D(j)(u)\lambda_{j,A}=\lambda_{j,B}M(u),
$$

where we used the naturality of $\lambda_j$. Thus $\lambda_A$ forms a natural transformation $\lambda:M\Rightarrow L$ satisfying $\pi_j\lambda=\lambda_j$. Uniqueness at each object follows from the limit $L(A)$. For the colimit version, use $\operatorname{Fun}(\mathcal A,\mathcal C)^{\operatorname{op}}\cong\operatorname{Fun}(\mathcal A^{\operatorname{op}},\mathcal C^{\operatorname{op}})$ and reverse $\mathcal J$. $\square$

Use the presheaf from [Example 2.16](02_universal_properties_and_yoneda.md), denoted by $P$, to compute a pointwise equalizer. Interchange, in $P(1)$, the elements $u,v$ and keep fixed, in $P(0)$, the element $a,b$. This gives a natural transformation $\sigma:P\Rightarrow P$, since $P(s)$ sends both $u,v$ to $a$. The equalizer of $\sigma$ and $\operatorname{id}_P$ is still, at $0$, the set $\{a,b\}$, and at $1$ it is empty. The restriction is the unique empty function. The pointwise computation finds the fixed points in each set, with restriction maps inherited from the original presheaf.

## 3.6 Representability and Preservation of Limits

**Proposition 3.13.** Let $\mathcal J$ be $\mathcal U$-small. If $D:\mathcal J\to\mathcal C$ has limit cone $(L,\pi)$, there is an isomorphism natural in $\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$

$$
\mathcal C(X,L)\cong \lim_{j\in\mathcal J}\mathcal C(X,Dj)
$$

where the limit on the right is taken in $\mathbf{Set}_{\mathcal U}$. Dually, if $D$ has colimit $Q$, there is an isomorphism natural in $X\in\mathcal C$

$$
\mathcal C(Q,X)\cong \lim_{j\in\mathcal J^{op}}\mathcal C(Dj,X).
$$

The set-valued limit on the right exists because $\mathcal J$ is $\mathcal U$-small and $\mathbf{Set}_{\mathcal U}$ has all $\mathcal U$-small limits.

**Proof.** An element $u\in\mathcal C(X,L)$ gives the family

$$
\pi_j u:X\to D(j).
$$

Since $(L,\pi_j)$ is a cone, this family satisfies, for every $\alpha:j\to k$,

$$
D(\alpha)\pi_j u=\pi_k u.
$$

This is precisely the condition for membership in the limit in $\mathbf{Set}$

$$
\lim_j\mathcal C(X,Dj)
$$

Conversely, a compatible family $\lambda_j:X\to D(j)$ is a cone from $X$ over $D$, so the universal property of $L$ gives a unique $u:X\to L$ with $\pi_j u=\lambda_j$. The two constructions are inverse. For $f:X'\to X$, precomposition by $u\mapsto uf$ is compatible with the family $\lambda_j\mapsto \lambda_j f$, giving naturality in $X$. Reverse the arrows for the colimit case. $\square$

**Definition 3.14.** Let $F:\mathcal C\to\mathcal D$ be a functor, and suppose $D:\mathcal J\to\mathcal C$ has a limit cone $(L,\pi_j)$. If

$$
(F L,F\pi_j)
$$

is a limit cone over $FD$, we say $F$ preserves this limit. If every cone whose $F$-image is a limit cone is itself a limit cone, we say $F$ reflects this limit. Preservation and reflection of colimits are defined dually.

Proposition 3.13 shows that every covariant Hom functor $\mathcal C(X,-)$ preserves all existing small limits. The contravariant Hom functor $\mathcal C(-,X)$ takes small colimits in $\mathcal C$ to limits in $\mathbf{Set}_{\mathcal U}$.

## 3.7 Final Functors

**Definition 3.15.** A functor $U:\mathcal I\to\mathcal J$ is called final or cofinal if for each $j\in\mathcal J$, the comma category $j/U$ is nonempty and its underlying undirected graph is connected. The objects of $j/U$ are pairs

$$
(i,\alpha:j\to U i).
$$

A morphism from $(i,\alpha)$ to $(i',\alpha')$ satisfies $U(u)\alpha=\alpha'$ and is given by $u:i\to i'$. Identities and composition are inherited from $\mathcal I$. Connectedness means that any two objects are joined by a finite zigzag, where each step can follow a morphism in either direction.

Dually, $U$ is called initial if for each $j$ the comma category $U/j$ is nonempty and connected. Its objects are $(i,\beta:Ui\to j)$, and its morphisms $u:i\to i'$ satisfy $\beta' U(u)=\beta$.

**Theorem 3.16 (Cofinality).** If $U:\mathcal I\to\mathcal J$ is final and $D:\mathcal J\to\mathcal C$, precomposition gives a bijection natural in each $X\in\mathcal C$

$$
\operatorname{Cocone}(D,X)\cong \operatorname{Cocone}(DU,X).
$$

Consequently, if either of the two colimits below exists, then both do, and there is a canonical isomorphism

$$
\operatorname{colim}_{i\in\mathcal I}D(Ui)\cong
\operatorname{colim}_{j\in\mathcal J}D(j).
$$

Dually, if $U$ is initial, then

$$
\lim_{j\in\mathcal J}D(j)\cong
\lim_{i\in\mathcal I}D(Ui)
$$

Existence of either limit implies existence of the other.

**Proof.** A cocone from $D$ to $X$, denoted by $\lambda_j:D(j)\to X$, restricts to a cocone on $DU$, denoted by $\lambda_{Ui}:D(Ui)\to X$.

Conversely, suppose we are given a cocone on $DU$

$$
\mu_i:D(Ui)\to X.
$$

For each $j$, choose an object of $j/U$, say $(i,\alpha:j\to Ui)$, and define

$$
\lambda_j=\mu_i\circ D(\alpha):D(j)\to X.
$$

The definition is independent of the choice. Indeed, if

$$
u:(i,\alpha)\to(i',\alpha')
$$

is a morphism in $j/U$, then $\alpha'=U(u)\alpha$, and the cocone condition gives

$$
\mu_i=\mu_{i'}D(Uu).
$$

Hence

$$
\mu_iD(\alpha)
=\mu_{i'}D(Uu)D(\alpha)
=\mu_{i'}D(\alpha').
$$

Since $j/U$ is connected, applying this equality along any finite zigzag shows that all choices give the same morphism $\lambda_j$.

We now check that $\lambda$ is a cocone on $D$. If $\beta:j'\to j$ and $(i,\alpha:j\to Ui)$ is an object of $j/U$, then $(i,\alpha\beta:j'\to Ui)$ is an object of $j'/U$. Independence of the choice therefore gives

$$
\lambda_{j'}=\mu_iD(\alpha\beta)=\mu_iD(\alpha)D(\beta)=\lambda_jD(\beta).
$$

Thus $\lambda$ is a cocone. The two constructions are inverse. Restricting a cocone on $D$ and then recovering it by the formula above gives the original family by the cocone condition. Extending a cocone on $DU$ and then restricting it gives, at $Ui$, the value obtained by choosing $(i,\operatorname{id}_{Ui})$, namely $\mu_i$. Naturality follows since the constructions commute with postcomposition by $X\to X'$. The colimit statement follows by representability. The statement about initial functors and limits is dual. $\square$

**Proposition 3.17.** If $U:\mathcal I\to\mathcal J$ has a left adjoint $L:\mathcal J\to\mathcal I$, then $U$ is final. If $U$ has a right adjoint, then $U$ is initial.

The proof uses the adjunction unit and Hom bijection from Chapter 4. To compute with indexing categories having an initial or terminal object, you can go straight to Example 3.18.

**Proof.** Let $L\dashv U$ with unit $\eta_j:j\to U L j$. For each $j$, the object

$$
(L j,\eta_j)
$$

is initial in $j/U$. Indeed, for every $(i,\alpha:j\to Ui)$, the adjunction bijection gives a unique morphism $\bar\alpha:L j\to i$ satisfying $U(\bar\alpha)\eta_j=\alpha$. This is precisely the unique morphism in $j/U$ from $(L j,\eta_j)$ to $(i,\alpha)$. Thus $j/U$ is nonempty and connected, so $U$ is final. The case of a right adjoint is dual and yields a terminal object in $U/j$. $\square$

**Example 3.18.** If $\mathcal J$ has a terminal object $t$, the functor selecting $t$, namely $* \to \mathcal J$, is final because for each $j\in\mathcal J$ there is a unique morphism $j\to t$. The diagram restricted to $*$ has colimit $D(t)$, so by Theorem 3.16 the colimit of $D$ exists and is isomorphic to $D(t)$. Dually, if $\mathcal J$ has initial object $s$, then $D(s)$ gives a limit of $D$.

## 3.8 Examples, Counterexamples, and Creation of Limits

**Example 3.19 (Coequalizers in Set).** In $\mathbf{Set}$, the coequalizer of parallel functions $f,g:A\rightrightarrows B$ is the quotient map

$$
q:B\to B/{\sim},
$$

where $\sim$ is the smallest equivalence relation generated by $f(a)\sim g(a)$ for all $a\in A$.

Indeed, $qf=qg$. If $h:B\to X$ satisfies $hf=hg$, then $h$ takes the same value on each related pair in the generating relation and therefore on each equivalence class of the generated relation. Thus there is a unique function $\bar h:B/{\sim}\to X$ satisfying $\bar hq=h$. This is precisely the universal property of the coequalizer.

**Definition 3.20.** For each diagram $D:\mathcal J\to\mathcal C$ of the given class, suppose every limit cone over $F D$ in $\mathcal D$ is the exact image of a unique cone in $\mathcal C$, and this lift is a limit cone over $D$. Then $F:\mathcal C\to\mathcal D$ *strictly creates* limits of this class. A weaker sense of creation is also possible. It requires each specified limit cone to be isomorphic to the image of a lifted cone and requires $F$ to reflect limits of this class. Creation of colimits is defined dually.

**Example 3.21 (Limits on Underlying Sets in an Algebraic Category).** The forgetful functor

$$
U:\mathbf{Grp}\to\mathbf{Set}
$$

creates small limits. Given a group-valued diagram $D:\mathcal J\to\mathbf{Grp}$, first take the underlying set limit in $\mathbf{Set}$

$$
L=\lim_{\mathcal J}U D.
$$

View $L$ as the set of compatible families $(x_j)_j$. Define multiplication, the identity, and inverses coordinatewise:

$$
(x_j)_j(y_j)_j=(x_jy_j)_j,\qquad
e=(e_j)_j,\qquad
(x_j)_j^{-1}=(x_j^{-1})_j.
$$

Since $D(\alpha)$ are group homomorphisms, these operations preserve compatibility. The projections $L\to D(j)$ are group homomorphisms. The projections jointly distinguish compatible families, so requiring them to be homomorphisms determines every operation uniquely. If $G$ is any group equipped with a compatible family of homomorphisms to $D$, the underlying functions factor uniquely through the set limit. The coordinate formulas show that the factorization is still a group homomorphism. Thus the lift is unique and gives a limit in $\mathbf{Grp}$.

**Example 3.22 (Necessity of the Equalizer Hypothesis).** Let $\mathbf{Set}_{\ne\varnothing}$ be the category of nonempty sets and functions. It has a terminal object and binary products. A singleton is still terminal, and the Cartesian product of two nonempty sets is still nonempty. Take two functions

$$
f,g:\{*\}\rightrightarrows\{0,1\},
\qquad f(*)=0,\quad g(*)=1.
$$

In $\mathbf{Set}$ their equalizer is the empty set. If an equalizer in $\mathbf{Set}_{\ne\varnothing}$ were given by $e:E\to\{*\}$, then $E$ would be nonempty. Choose $x\in E$. Then

$$
f(e(x))=g(e(x)),
$$

which means $0=1$, a contradiction. Thus in Theorem 3.8 the existence of equalizers does not follow from existence of a terminal object and binary products.

The representability formulas for limits and colimits lead into Chapter 4. For products, a morphism from $X$ to $A\times B$ is equivalent to a morphism from $(X,X)$ to $(A,B)$. This gives the adjunction between the product and diagonal functors.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-3)

<div data-mb-exercise="ct-3-1">

**Exercise 3.1.** Give the diagram defining the pullback $A\times_C B$ as a limit and state its universal property.

</div>

<div data-mb-exercise="ct-3-2">

**Exercise 3.2.** Show that in $\mathbf{Set}$ the pullback is the set
$$
\{(a,b)\in A\times B\mid f(a)=g(b)\}.
$$

</div>

<div data-mb-exercise="ct-3-3">

**Exercise 3.3.** Dualize Definition 3.6 to state the full universal property of a coequalizer.

</div>

<div data-mb-exercise="ct-3-4">

**Exercise 3.4.** Prove that if $\mathcal C$ has all small products and equalizers, then $\mathcal C$ has all small limits.

</div>

<div data-mb-exercise="ct-3-5">

**Exercise 3.5.** Prove that small limits and small colimits in the presheaf category $\widehat{\mathcal C}$ are computed pointwise.

</div>

<div data-mb-exercise="ct-3-6">

**Exercise 3.6.** Prove the colimit version of Proposition 3.13 and specify its naturality variable.

</div>

<div data-mb-exercise="ct-3-7">

**Exercise 3.7.** Prove that if $U:\mathcal I\to\mathcal J$ has a left adjoint, then for every $j$ the category $j/U$ has an initial object.

</div>

<div data-mb-exercise="ct-3-8">

**Exercise 3.8.** Suppose $A$ is a subposet of $P$. Express in order-theoretic terms the condition that the inclusion $A\hookrightarrow P$ is final.

</div>

<div data-mb-exercise="ct-3-9">

**Exercise 3.9.** If $\mathcal J$ has terminal object $t$, show directly that $D(t)$ satisfies the universal property of $\operatorname{colim}_{\mathcal J}D$.

</div>

<div data-mb-exercise="ct-3-10">

**Exercise 3.10.** Let $A\subseteq P$ be a cofinal subposet of a filtered poset $P$, and let $D:P\to\mathbf{Set}$. Show that the natural map
$$
\operatorname{colim}_{a\in A}D(a)\to\operatorname{colim}_{p\in P}D(p)
$$
is a bijection.

</div>

<div data-mb-exercise="ct-3-11">

**Exercise 3.11.** Show that the equivalence relation in Example 3.19 is the smallest one satisfying $qf=qg$.

</div>

<div data-mb-exercise="ct-3-12">

**Exercise 3.12.** Show that the forgetful functor $\mathbf{Ring}\to\mathbf{Set}$ creates small limits. Here unital rings include the zero ring, and homomorphisms preserve the unit.

</div>

<div data-mb-exercise="ct-3-13">

**Exercise 3.13.** Show that $\mathbf{Set}_{\ne\varnothing}$ has all finite products and fails to have all finite limits.

</div>
