# Chapter 1 — Categories, Functors, and Natural Transformations

Two group homomorphisms can be composed, and a partial order is transitive along $x\leq y\leq z$. The category axioms express both kinds of composition in the same form. We then look at how functors preserve composition and how natural transformations make two functors compatible on the same morphism. A category with just one nonidentity morphism is enough to express these two levels of structure in a commutative square.

Size is part of the notation from the outset. We use the default size conventions of Appendix A. The set of objects and the set of all morphisms are small at the $\mathcal V$ level, and each Hom set is small at the $\mathcal U$ level. Unless stated otherwise, a small category means a $\mathcal U$-small category. This distinction matters for functor categories and the Yoneda embedding.

## 1.1 Definition of a Category

**Definition 1.1.** A category $\mathcal C$ consists of the following data.

1. A $\mathcal V$-small set of objects $\operatorname{Ob}(\mathcal C)$.
2. For any objects $X,Y\in\operatorname{Ob}(\mathcal C)$, a $\mathcal U$-small set
   $$
   \mathcal C(X,Y),
   $$
   whose elements are called morphisms from $X$ to $Y$.
3. For any $X,Y,Z\in\operatorname{Ob}(\mathcal C)$, a composition map
   $$
   \mathcal C(Y,Z)\times\mathcal C(X,Y)\longrightarrow\mathcal C(X,Z),
   \qquad (g,f)\longmapsto g\circ f.
   $$
4. For each object $X$, an identity morphism
   $$
   \operatorname{id}_X\in\mathcal C(X,X).
   $$

These data satisfy two axioms.

- Associativity. If $f:X\to Y$, $g:Y\to Z$, and $h:Z\to W$, then
  $$
  h\circ(g\circ f)=(h\circ g)\circ f.
  $$
- Identity laws. If $f:X\to Y$, then
  $$
  f\circ\operatorname{id}_X=f,\qquad
  \operatorname{id}_Y\circ f=f.
  $$

**Convention 1.2.** If $f\in\mathcal C(X,Y)$, we write $f:X\to Y$. Definition 1.1 gives the book's default notion of a $\mathcal V$-small, locally $\mathcal U$-small category. When the object set and the set of all morphisms are also $\mathcal U$-small, we call $\mathcal C$ a $\mathcal U$-small category. Any change to these size conventions must be stated.

**Example 1.3.** The category of sets $\mathbf{Set}_{\mathcal U}$ has $\mathcal U$-small sets as objects and functions as morphisms. It uses function composition and identity functions. Composition of functions is associative and identity functions satisfy the identity laws, so these data form a category.

**Example 1.4.** The objects of the category of groups $\mathbf{Grp}$ are groups with $\mathcal U$-small underlying sets. Its morphisms are group homomorphisms. Encodings of all such groups form a $\mathcal V$-small set, and the set of homomorphisms between any two fixed groups is $\mathcal U$-small. If $f:G\to H$ and $g:H\to K$ are group homomorphisms, then $g\circ f:G\to K$ is also a group homomorphism, since

$$
(g\circ f)(xy)=g(f(xy))=g(f(x)f(y))=g(f(x))g(f(y)).
$$

Identity functions are group homomorphisms, so $\mathbf{Grp}$ is a category.

**Example 1.5.** A partially ordered set $(P,\leq)$ gives a category $\mathcal P$ whose objects are the elements of $P$. If $x\leq y$, then $\mathcal P(x,y)$ has exactly one element. Otherwise $\mathcal P(x,y)=\varnothing$. Composition comes from transitivity $x\leq y\leq z\Rightarrow x\leq z$, and identities come from reflexivity $x\leq x$. A category with at most one morphism between any two objects is called thin. A preorder also yields a thin category. In that case, distinct objects can have morphisms in both directions and hence can be isomorphic.

We write $[1]$ for the category obtained from the two-element partial order $0<1$, with $s:0\to1$ as its unique nonidentity morphism. We will use it to compute natural transformations and presheaves.

**Example 1.6.** A monoid $(M,\cdot,e)$ gives a single-object category with object $*$. Denote the category by $\mathcal C_M$ and set

$$
\mathcal C_M(*,*)=M,
$$

Composition is multiplication in $M$, and the identity morphism is $e$. Associativity and the identity laws are exactly the monoid axioms. Conversely, a category with one object gives a monoid.

## 1.2 Opposite Categories

**Definition 1.7.** For a category $\mathcal C$, its opposite category $\mathcal C^{\operatorname{op}}$ is defined as follows.

- $\operatorname{Ob}(\mathcal C^{\operatorname{op}})=\operatorname{Ob}(\mathcal C)$.
- For any objects $X,Y$,
  $$
  \mathcal C^{\operatorname{op}}(X,Y)=\mathcal C(Y,X).
  $$
- If $f:X\to Y$ and $g:Y\to Z$ are morphisms in $\mathcal C^{\operatorname{op}}$, the corresponding morphisms in $\mathcal C$ are $f:Y\to X$ and $g:Z\to Y$, respectively. Define
  $$
  g\circ_{\operatorname{op}} f=f\circ_{\mathcal C}g.
  $$
- The identity morphisms are the same as in $\mathcal C$.

**Proposition 1.8.** $\mathcal C^{\operatorname{op}}$ is a category, and

$$
(\mathcal C^{\operatorname{op}})^{\operatorname{op}}=\mathcal C
$$

as categories, with strict equality under the definition of the opposite category above.

**Proof.** We need only verify associativity and the identity laws. Suppose that in $\mathcal C^{\operatorname{op}}$ we have

$$
X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}W.
$$

The corresponding morphisms in $\mathcal C$ are

$$
Y\xrightarrow{f}X,\qquad Z\xrightarrow{g}Y,\qquad W\xrightarrow{h}Z.
$$

Then

$$
h\circ_{\operatorname{op}}(g\circ_{\operatorname{op}}f)
=(g\circ_{\operatorname{op}}f)\circ_{\mathcal C}h
=(f\circ_{\mathcal C}g)\circ_{\mathcal C}h,
$$

whereas

$$
(h\circ_{\operatorname{op}}g)\circ_{\operatorname{op}}f
=f\circ_{\mathcal C}(g\circ_{\mathcal C}h).
$$

The two expressions are equal by associativity of composition in $\mathcal C$. The identity laws follow from the identity laws in $\mathcal C$. Taking the opposite a second time restores both the directions of the Hom sets and the order of composition, so it recovers the original category. $\square$

## 1.3 Functors

**Definition 1.9.** Let $\mathcal C,\mathcal D$ be categories. A functor

$$
F:\mathcal C\to\mathcal D
$$

consists of the following data.

1. For each object $X\in\mathcal C$, an object $F(X)\in\mathcal D$.
2. For each morphism $f:X\to Y$, a morphism
   $$
   F(f):F(X)\to F(Y).
   $$

These data satisfy the following conditions.

- $F(\operatorname{id}_X)=\operatorname{id}_{F(X)}$.
- If $X\xrightarrow{f}Y\xrightarrow{g}Z$, then
  $$
  F(g\circ f)=F(g)\circ F(f).
  $$

**Definition 1.10.** A contravariant functor from $\mathcal C$ to $\mathcal D$ is a functor

$$
\mathcal C^{\operatorname{op}}\to\mathcal D.
$$

Equivalently, it sends a morphism $f:X\to Y$ to $F(f):F(Y)\to F(X)$ and satisfies the reversed composition law

$$
F(g\circ f)=F(f)\circ F(g).
$$

**Example 1.11.** The forgetful functor

$$
U:\mathbf{Grp}\to\mathbf{Set}_{\mathcal U}
$$

sends each group to its underlying set and each homomorphism to its underlying function. It preserves identity morphisms and composition, so it is a functor.

**Example 1.12.** Fix a category $\mathcal C$ and an object $A\in\mathcal C$. If $\mathcal C$ is locally small, then

$$
\mathcal C(A,-):\mathcal C\to\mathbf{Set}_{\mathcal U}
$$

is a covariant functor. It sends an object $X$ to the set $\mathcal C(A,X)$, and a morphism $f:X\to Y$ induces the function

$$
\mathcal C(A,f):\mathcal C(A,X)\to\mathcal C(A,Y),
\qquad u\mapsto f\circ u.
$$

Preservation of identities follows from the identity laws, and preservation of composition follows from associativity.

**Example 1.13.** Likewise, for a fixed object $A$,

$$
\mathcal C(-,A):\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}
$$

is a contravariant functor. A morphism $f:X\to Y$ in the original category induces the function

$$
\mathcal C(Y,A)\to\mathcal C(X,A),
\qquad v\mapsto v\circ f.
$$

## 1.4 Natural Transformations

**Definition 1.14.** Let $F,G:\mathcal C\to\mathcal D$ be functors. A natural transformation

$$
\alpha:F\Rightarrow G
$$

assigns to each object $X\in\mathcal C$ a morphism

$$
\alpha_X:F(X)\to G(X)
$$

such that for every morphism $f:X\to Y$, the following equality holds in $\mathcal D$.

$$
G(f)\circ\alpha_X=\alpha_Y\circ F(f).
$$

This is the naturality condition. Equivalently, the following square commutes.

$$
\begin{matrix}
F(X)&\xrightarrow{F(f)}&F(Y)\\
\downarrow{\alpha_X}&&\downarrow{\alpha_Y}\\
G(X)&\xrightarrow{G(f)}&G(Y).
\end{matrix}
$$

If $F,G:\mathcal C^{\operatorname{op}}\to\mathcal D$ are contravariant functors, read the same definition in $\mathcal C^{\operatorname{op}}$. Thus for $f:X\to Y$ in the original category, the component types and the naturality equation are

$$
F(f):F(Y)\to F(X),\qquad G(f):G(Y)\to G(X),
$$

$$
G(f)\circ\alpha_Y=\alpha_X\circ F(f).
$$

The covariant equation $G(f)\alpha_X=\alpha_YF(f)$ and the contravariant equation use different directions. Check the direction of $f$ in the source category before drawing the naturality square.

On $[1]$, a set-valued functor $F$ is specified by two sets and a function $F(s):F(0)\to F(1)$. For two such functors $F,G$, a natural transformation consists of two functions $\alpha_0,\alpha_1$ satisfying commutativity of the square above at $f=s$. If the functors have source $[1]^{\operatorname{op}}$, the only compatibility equation to check is $G(s)\alpha_1=\alpha_0 F(s)$. Chapter 2 uses precisely this condition to compute a presheaf on a single arrow.

**Example 1.15.** Fix a $\mathcal U$-small field $k$. Let $\mathbf{Vect}_k$ be the category of vector spaces with $\mathcal U$-small underlying sets over $k$. Double dualization gives a functor

$$
(-)^{**}:\mathbf{Vect}_k\to\mathbf{Vect}_k.
$$

For each vector space $V$, define

$$
\eta_V:V\to V^{**},\qquad
\eta_V(v)(\lambda)=\lambda(v)
$$

where $\lambda\in V^*$. If $f:V\to W$ is a linear map, naturality requires

$$
f^{**}\circ\eta_V=\eta_W\circ f.
$$

Compute at $v\in V$ and $\mu\in W^*$ to obtain

$$
\bigl(f^{**}(\eta_V(v))\bigr)(\mu)=\eta_V(v)(\mu\circ f)=\mu(f(v)),
$$

and

$$
\eta_W(f(v))(\mu)=\mu(f(v)).
$$

The two values agree, so $\eta:\operatorname{id}\Rightarrow(-)^{**}$ is a natural transformation.

**Definition 1.16.** If $\alpha:F\Rightarrow G$ and $\beta:G\Rightarrow H$ are natural transformations, their vertical composite $\beta\alpha:F\Rightarrow H$ is defined by

$$
(\beta\alpha)_X=\beta_X\circ\alpha_X.
$$

**Proposition 1.17.** The vertically composed family $\beta\alpha$ is a natural transformation.

**Proof.** For any $f:X\to Y$, naturality of $\alpha$ gives

$$
G(f)\circ\alpha_X=\alpha_Y\circ F(f),
$$

Naturality of $\beta$ gives

$$
H(f)\circ\beta_X=\beta_Y\circ G(f).
$$

Therefore

$$
H(f)\circ(\beta_X\circ\alpha_X)
=(H(f)\circ\beta_X)\circ\alpha_X
=(\beta_Y\circ G(f))\circ\alpha_X
=\beta_Y\circ(G(f)\circ\alpha_X)
=\beta_Y\circ(\alpha_Y\circ F(f))
=(\beta_Y\circ\alpha_Y)\circ F(f).
$$

This is the naturality of $\beta\alpha$. $\square$

**Definition 1.18.** If $F,G:\mathcal C\to\mathcal D$ are functors, the set of all natural transformations $F\Rightarrow G$ is denoted by

$$
\operatorname{Nat}(F,G).
$$

If $\mathcal C$ is $\mathcal U$-small and $\mathcal D$ is locally $\mathcal U$-small, Proposition A.6 ensures that $\operatorname{Nat}(F,G)$ is $\mathcal U$-small. Functors and natural transformations form the functor category

$$
\operatorname{Fun}(\mathcal C,\mathcal D).
$$

Its objects are functors $\mathcal C\to\mathcal D$, its morphisms are natural transformations, and its composition is vertical composition.

If $\mathcal C$ is small only at the $\mathcal V$ level, then in general $\operatorname{Nat}(F,G)$ is guaranteed to be only $\mathcal V$-small. In this case, $\operatorname{Fun}(\mathcal C,\mathcal D)$ is automatically only locally $\mathcal V$-small. The notation $\operatorname{Nat}$ does not change this size level.

## 1.5 Isomorphisms, Faithfulness, Fullness, and Essential Surjectivity

A morphism $f:X\to Y$ is a monomorphism if it is left cancellable, meaning that $fu=fv$ implies $u=v$. It is an epimorphism if it is right cancellable, meaning that $uf=vf$ implies $u=v$. Both cancellation laws quantify over all parallel morphisms $u,v$ with the appropriate source and target.

**Definition 1.19.** A morphism in a category $\mathcal C$, written $f:X\to Y$, is an isomorphism if there is a morphism $g:Y\to X$ such that

$$
g\circ f=\operatorname{id}_X,\qquad
f\circ g=\operatorname{id}_Y.
$$

The morphism $g$ is then called the inverse of $f$ and is denoted by $f^{-1}$.

**Proposition 1.20.** The inverse of an isomorphism is unique.

**Proof.** Suppose $g,h:Y\to X$ are both inverses of $f:X\to Y$. Then

$$
g=g\circ\operatorname{id}_Y
=g\circ(f\circ h)
=(g\circ f)\circ h
=\operatorname{id}_X\circ h
=h.
$$

Hence the inverse is unique. $\square$

**Definition 1.21.** Let $F:\mathcal C\to\mathcal D$ be a functor.

- $F$ is faithful if for every $X,Y\in\mathcal C$, the function
  $$
  F_{X,Y}:\mathcal C(X,Y)\to\mathcal D(FX,FY)
  $$
  is injective.
- $F$ is full if each $F_{X,Y}$ is surjective.
- $F$ is fully faithful if each $F_{X,Y}$ is bijective.
- $F$ is essentially surjective if for every $D\in\mathcal D$ there exist $C\in\mathcal C$ and an isomorphism $F(C)\cong D$.

A subcategory consists of selected objects and selected morphisms between them. It contains the identities of those objects and is closed under composition. If it retains all ambient morphisms between the selected objects, it is called a full subcategory, and its inclusion is fully faithful. The essential image of $F$ is the full subcategory of objects isomorphic to some $F(C)$.

**Example 1.22.** The inclusion functor

$$
\mathbf{Ab}\hookrightarrow\mathbf{Grp}
$$

is fully faithful because it induces the identity on the set of homomorphisms between two fixed abelian groups. Nonabelian groups lie outside its essential image.

## 1.6 Equivalences of Categories

**Definition 1.23.** A functor $F:\mathcal C\to\mathcal D$ is an equivalence of categories if $F$ is fully faithful and essentially surjective. Two categories $\mathcal C,\mathcal D$ are equivalent if there is an equivalence of categories $F:\mathcal C\to\mathcal D$.

This definition gives two ways to check that the same mathematical structure has different presentations. Full faithfulness says that $F$ gives a bijection on the morphism set between any two objects. Essential surjectivity says that every object in $\mathcal D$ is isomorphic to some $F(C)$.

**Theorem 1.24 (Quasi-Inverse Criterion for Equivalence).** Suppose $F:\mathcal C\to\mathcal D$. Consider the following conditions.

1. $F$ is fully faithful and essentially surjective.
2. There are a functor $G:\mathcal D\to\mathcal C$ and natural isomorphisms
   $$
   \varepsilon:FG\xRightarrow{\cong}\operatorname{id}_{\mathcal D},
   \qquad
   \eta:\operatorname{id}_{\mathcal C}\xRightarrow{\cong}GF.
   $$

Condition 2 implies condition 1 without the axiom of choice. Conversely, condition 1 implies condition 2 under the size conventions of Appendix A and the axiom of choice for $\mathcal V$-small families. Thus the two descriptions of an equivalence of categories are equivalent in the metatheory of this book.

**Proof.** First assume condition 1. Use choice for the $\mathcal V$-small set $\operatorname{Ob}(\mathcal D)$ to choose, for each $D\in\mathcal D$, an object $G(D)\in\mathcal C$ and an isomorphism

$$
\varepsilon_D:F(GD)\xrightarrow{\cong}D.
$$

For a morphism $u:D\to D'$, full faithfulness gives a unique morphism

$$
G(u):G(D)\to G(D')
$$

satisfying

$$
F(G(u))=\varepsilon_{D'}^{-1}\circ u\circ\varepsilon_D.
$$

By definition,

$$
F(G(\operatorname{id}_D))
=\varepsilon_D^{-1}\varepsilon_D
=\operatorname{id}_{F(GD)};
$$

Since $F$ is faithful, $G(\operatorname{id}_D)=\operatorname{id}_{G(D)}$. If $D\xrightarrow{u}D'\xrightarrow{v}D''$, then

$$
\begin{aligned}
F(G(v)G(u))
&=\varepsilon_{D''}^{-1}v\varepsilon_{D'}
  \varepsilon_{D'}^{-1}u\varepsilon_D\\
&=\varepsilon_{D''}^{-1}vu\varepsilon_D
=F(G(vu)).
\end{aligned}
$$

Again by faithfulness, $G(v)G(u)=G(vu)$, so $G$ is a functor. Rearranging its defining equation gives

$$
u\varepsilon_D=\varepsilon_{D'}F(G(u)),
$$

This is precisely the naturality of $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$.

For $C\in\mathcal C$, fullness gives a unique morphism

$$
\eta_C:C\to GF C,\qquad
F(\eta_C)=\varepsilon_{FC}^{-1}.
$$

Likewise there is a morphism $\xi_C:GF C\to C$ satisfying $F(\xi_C)=\varepsilon_{FC}$. Hence

$$
F(\xi_C\eta_C)=\operatorname{id}_{FC},
\qquad
F(\eta_C\xi_C)=\operatorname{id}_{FGFC}.
$$

Since $F$ is faithful, $\xi_C\eta_C=\operatorname{id}_C$ and $\eta_C\xi_C=\operatorname{id}_{GFC}$, so $\eta_C$ is invertible. If $f:C\to C'$, then

$$
\begin{aligned}
F(GF(f)\eta_C)
&=F(GF(f))\varepsilon_{FC}^{-1}\\
&=\varepsilon_{FC'}^{-1}F(f)\varepsilon_{FC}\varepsilon_{FC}^{-1}\\
&=\varepsilon_{FC'}^{-1}F(f)
=F(\eta_{C'}f).
\end{aligned}
$$

By faithfulness of $F$, $GF(f)\eta_C=\eta_{C'}f$. Thus $\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF$ is a natural isomorphism, proving that condition 1 implies condition 2.

Now assume condition 2. For each $D\in\mathcal D$, the isomorphism $\varepsilon_D:F(GD)\to D$ shows that $F$ is essentially surjective. If $f,g:X\rightrightarrows Y$ and $F(f)=F(g)$, naturality of $\eta$ gives

$$
\eta_Yf=GF(f)\eta_X=GF(g)\eta_X=\eta_Yg.
$$

Cancelling the invertible $\eta_Y$ gives $f=g$, so $F$ is faithful.

To prove fullness, first show that $G$ is faithful. If $a,b:D\rightrightarrows D'$ and $G(a)=G(b)$, naturality of $\varepsilon$ gives

$$
a\varepsilon_D=\varepsilon_{D'}FG(a)
=\varepsilon_{D'}FG(b)=b\varepsilon_D.
$$

Cancelling the invertible $\varepsilon_D$ gives $a=b$. Given $h:FX\to FY$, define

$$
f=\eta_Y^{-1}\circ G(h)\circ\eta_X:X\to Y.
$$

Naturality of $\eta$ at $f$ gives

$$
GF(f)\eta_X=\eta_Yf=G(h)\eta_X.
$$

Cancelling $\eta_X$ gives $G(F(f))=G(h)$. By faithfulness of $G$, $F(f)=h$. Hence $F$ is full, and condition 2 implies condition 1. $\square$

**Remark 1.25.** Choice enters only in constructing the object values of $G$ and the isomorphisms $\varepsilon_D$ from condition 1. Verifying full faithfulness and essential surjectivity from given quasi-inverse data uses no choice.

In the proof, $F(\eta_C)=\varepsilon_{FC}^{-1}$ is the defining equation for $\eta$. Together with $\varepsilon$, this transformation satisfies the triangle identities of Theorem 4.4. The first follows directly from the definition. For the second, insert $u=\varepsilon_D$ into the formula for $F(G(u))$ to obtain $F(G(\varepsilon_D))=\varepsilon_{FGD}$, which is inverse to $F(\eta_{GD})$. Faithfulness of $F$ then gives $G(\varepsilon_D)\eta_{GD}=\operatorname{id}_{GD}$. This organizes an equivalence of ordinary categories as an adjoint equivalence. Proposition 4.8 gives uniqueness compatible with the adjunction structure. Chapter 15 treats the bicategorical case.

## 1.7 Skeletons and Boundary Examples

**Definition 1.26.** A skeleton of a category $\mathcal C$ is a full subcategory $\mathcal S\subseteq\mathcal C$ with the following properties.

1. Every object of $\mathcal C$ is isomorphic to some object of $\mathcal S$.
2. Distinct objects of $\mathcal S$ are not isomorphic in $\mathcal C$.

**Proposition 1.27.** If $\mathcal S$ is a skeleton of $\mathcal C$, then its inclusion functor

$$
I:\mathcal S\hookrightarrow\mathcal C
$$

is an equivalence of categories.

**Proof.** Because $\mathcal S$ is a full subcategory, for any $A,B\in\mathcal S$ the Hom map

$$
\mathcal S(A,B)\to\mathcal C(IA,IB)
$$

is the identity bijection, so $I$ is fully faithful. By the definition of a skeleton, every $C\in\mathcal C$ is isomorphic to some $I(S)$, so $I$ is essentially surjective. Therefore $I$ is an equivalence of categories. $\square$

**Example 1.28.** A skeleton of the category of finite sets $\mathbf{FinSet}$ consists of the sets

$$
\{0,\dots,n-1\},\qquad n\ge 0
$$

Each finite set is isomorphic to the standard finite set of its unique cardinality. Thus this skeleton is equivalent to $\mathbf{FinSet}$ and, in general, differs from $\mathbf{FinSet}$ as a category.

**Example 1.29 (Independence of the Conditions).** None of faithfulness, fullness, and essential surjectivity follows from the other two. Write $BG$ for the one-object category obtained from the group $G$ regarded as a monoid.

1. The inclusion $\mathbf{Ab}\hookrightarrow\mathbf{Grp}$ is fully faithful and fails to be essentially surjective.
2. The unique functor from the one-object group category $BG$ to the terminal category $*$ is full and essentially surjective. If $G$ is nontrivial, the map on the sole Hom set sends every element to the same identity morphism, so the functor is not faithful.
3. The unique functor from the discrete one-object category $*$ to the one-object group category $BG$ is essentially surjective and faithful. If $G$ is nontrivial, then it is not full, because
   $$
   *(*,*)=\{\operatorname{id}\}\to BG(*,*)=G
   $$
   is not surjective.

These examples show why an equivalence of categories has conditions on both objects and Hom sets. Control of either alone is insufficient.

**Proposition 1.30.** If $F:\mathcal C\to\mathcal D$ is an equivalence of categories, then $F$ reflects isomorphisms. If $F(f)$ is an isomorphism in $\mathcal D$, then $f$ is an isomorphism in $\mathcal C$.

**Proof.** Suppose $f:X\to Y$ and $F(f)$ has inverse $u:FY\to FX$. Since $F$ is full, there exists $g:Y\to X$ with $F(g)=u$. Then

$$
F(gf)=F(g)F(f)=uF(f)=\operatorname{id}_{FX}=F(\operatorname{id}_X),
$$

Faithfulness of $F$ gives $gf=\operatorname{id}_X$. Similarly,

$$
F(fg)=F(f)u=\operatorname{id}_{FY}=F(\operatorname{id}_Y),
$$

Hence $fg=\operatorname{id}_Y$, so $f$ is an isomorphism. $\square$

The Hom functors in Examples 1.12 and 1.13 use morphisms from a chosen test object to $A$, or from $A$ to a test object. Chapter 2 compares such functors by natural transformations and uses them to express universal properties.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-1)

<div data-mb-exercise="ct-1-1">

**Exercise 1.1.** Verify that rings and ring homomorphisms form a category. Specify whether your rings are required to have a unit and whether homomorphisms preserve it.

</div>

<div data-mb-exercise="ct-1-2">

**Exercise 1.2.** Let $M$ be a monoid. Prove that for $M$ and its one-object category $\mathcal C_M$, the isomorphisms are exactly the invertible elements of $M$.

</div>

<div data-mb-exercise="ct-1-3">

**Exercise 1.3.** Let $(P,\leq)$ be a partially ordered set. Prove that two objects in its associated thin category are isomorphic if and only if they are equal in the partially ordered set.

</div>

<div data-mb-exercise="ct-1-4">

**Exercise 1.4.** For a fixed object $A\in\mathcal C$, verify in detail that $\mathcal C(A,-)$ is a functor.

</div>

<div data-mb-exercise="ct-1-5">

**Exercise 1.5.** Suppose $F,G,H:\mathcal C\to\mathcal D$, $\alpha:F\Rightarrow G$, and $\beta:G\Rightarrow H$. Verify that vertical composition is associative, and specify the identity natural transformation.

</div>

<div data-mb-exercise="ct-1-6">

**Exercise 1.6.** Give a fully faithful functor that is not essentially surjective.

</div>

<div data-mb-exercise="ct-1-7">

**Exercise 1.7.** Prove that if $F:\mathcal C\to\mathcal D$ and $G:\mathcal D\to\mathcal E$ are both fully faithful, then $GF$ is fully faithful.

</div>

<div data-mb-exercise="ct-1-8">

**Exercise 1.8.** Construct an equivalence of categories that is not an isomorphism of categories. Explain why it cannot be a strict isomorphism.

</div>

<div data-mb-exercise="ct-1-9">

**Exercise 1.9.** Prove that if a category has a skeleton, it is unique up to equivalence.

</div>

<div data-mb-exercise="ct-1-10">

**Exercise 1.10.** Prove that a fully faithful functor reflects isomorphisms.

</div>

<div data-mb-exercise="ct-1-11">

**Exercise 1.11.** Give an essentially surjective functor that is not faithful.

</div>

<div data-mb-exercise="ct-1-12">

**Exercise 1.12.** Let $G$ be a nontrivial group. Compare the one-object group category $BG$ with the terminal category $*$. Determine whether the unique functor $BG\to *$ is full, faithful, and essentially surjective.

</div>
