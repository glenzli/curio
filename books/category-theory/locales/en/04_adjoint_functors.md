# Chapter 4 — Adjoints

Assigning a value in a monoid to each letter determines the value of every finite word. The adjunction between free monoids and underlying sets expresses the correspondence between assignments and homomorphisms as a natural bijection. The identities at the two ends of this bijection give the unit and counit. We will compute their action on words.

By default, $\mathcal C,\mathcal D$ are locally $\mathcal U$-small, so the adjunction bijections take place in $\mathbf{Set}_{\mathcal U}$. Preservation of all small limits or colimits quantifies only over $\mathcal U$-small indexing categories. At another choice of universes, restate the existence and completeness hypotheses.

## 4.1 The Definition of an Adjunction

**Definition 4.1.** Let $F:\mathcal C\to\mathcal D$ and $G:\mathcal D\to\mathcal C$ be functors. We say $F$ is left adjoint to $G$, written $F\dashv G$, if there is a bijection natural in $X\in\mathcal C$ and $Y\in\mathcal D$

$$
\Phi_{X,Y}:\mathcal D(FX,Y)\xrightarrow{\cong}\mathcal C(X,GY).
$$

In this case, $G$ is called the right adjoint of $F$.

For $u:X'\to X$, $v:Y\to Y'$, and $f:FX\to Y$, naturality in the two variables means, respectively,

$$
\Phi_{X',Y}(f\circ F(u))
=\Phi_{X,Y}(f)\circ u,
$$

$$
\Phi_{X,Y'}(v\circ f)
=G(v)\circ\Phi_{X,Y}(f).
$$

The first variable is contravariant and the second is covariant. These two equations determine the direction of the transposition formulas that follow.

**Example 4.2 (Free monoids).** Let $\mathbf{Mon}$ be the category of monoids with underlying sets in $\mathcal U$ and homomorphisms preserving multiplication and the unit. For a set $S$, let $F(S)$ be the monoid of finite words on $S$, with concatenation as multiplication and the empty word $[\,]$ as unit. A function $u:S\to S'$ induces a homomorphism $F(u)$ by applying $u$ to each letter. This letter-by-letter action respects identities and composition, so $F$ is a functor.

Let $U:\mathbf{Mon}\to\mathbf{Set}_{\mathcal U}$ be the forgetful functor. The natural bijection

$$
\mathbf{Mon}(F(S),M)\cong\mathbf{Set}_{\mathcal U}(S,U(M))
$$

sends a homomorphism $h$ to $s\mapsto h([s])$. Conversely, an assignment $k:S\to U(M)$ extends uniquely to the homomorphism

$$
\bar k([s_1,\ldots,s_n])=k(s_1)\cdots k(s_n),\qquad
\bar k([\,])=1_M.
$$

Associativity ensures that the extension preserves concatenation. Each word is a concatenation of one-letter words, so the homomorphism condition also forces these values. Precomposing with $F(u)$ and then restricting to letters is the same as precomposing the original assignment with $u$. Postcomposing with a monoid homomorphism and then restricting applies that homomorphism to each value of the original assignment. Hence the bijection is natural in $S,M$ and gives $F\dashv U$. For example, with $k(x)=p$ and $k(y)=q$, we have $\bar k([x,y,x])=pqp$.

## 4.2 The Unit, Counit, and Triangle Identities

**Definition 4.3.** If $F\dashv G$, the *unit* is the natural transformation

$$
\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF
$$

whose component $\eta_X:X\to GFX$ is the image of $\operatorname{id}_{FX}$ under the adjunction bijection. The *counit* is the natural transformation

$$
\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}
$$

whose component $\varepsilon_Y:FGY\to Y$ is the image of $\operatorname{id}_{GY}$ under the inverse adjunction bijection.

In Example 4.2, restricting $\operatorname{id}_{F(S)}$ to the letters gives $\eta_S:x\mapsto[x]$. In the other direction, extending $\operatorname{id}_{U(M)}$ gives $\varepsilon_M:F(U(M))\to M$, which evaluates a word with letters in $M$ as the ordered product of those elements.

**Theorem 4.4.** Specifying an adjunction $F\dashv G$ is equivalent to specifying natural transformations

$$
\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF,\qquad
\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}
$$

satisfying the triangle identities

$$
\varepsilon_{F X}\circ F(\eta_X)=\operatorname{id}_{F X},
\qquad
G(\varepsilon_Y)\circ\eta_{G Y}=\operatorname{id}_{G Y}.
$$

**Proof.** First construct the unit and counit from the natural isomorphism of Hom functors $\Phi$. Set

$$
\eta_X=\Phi_{X,FX}(\operatorname{id}_{FX}),
\qquad
\varepsilon_Y=\Phi^{-1}_{GY,Y}(\operatorname{id}_{GY}).
$$

First check that they are natural. If $u:X\to X'$, use naturality of $\Phi$ from Definition 4.1 in its second and first variables, respectively, to obtain

$$
\begin{aligned}
GF(u)\eta_X
&=GF(u)\Phi_{X,FX}(\operatorname{id}_{FX})\\
&=\Phi_{X,FX'}(F(u))\\
&=\Phi_{X',FX'}(\operatorname{id}_{FX'})u
=\eta_{X'}u.
\end{aligned}
$$

Thus $\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF$ is natural. Write $\Psi=\Phi^{-1}$. The naturality equations for the inverse bijection are equivalent to those for $\Phi$. If $v:Y\to Y'$, then

$$
\begin{aligned}
v\varepsilon_Y
&=v\Psi_{GY,Y}(\operatorname{id}_{GY})\\
&=\Psi_{GY,Y'}(G(v))\\
&=\Psi_{GY',Y'}(\operatorname{id}_{GY'})F(G(v))\\
&=\varepsilon_{Y'}FG(v).
\end{aligned}
$$

so $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$ is natural.

The same naturality equations give the full transposition formulas. If $f:FX\to Y$, then

$$
\Phi_{X,Y}(f)
=G(f)\Phi_{X,FX}(\operatorname{id}_{FX})
=G(f)\eta_X.
$$

If $g:X\to GY$, then

$$
\Psi_{X,Y}(g)
=\Psi_{GY,Y}(\operatorname{id}_{GY})F(g)
=\varepsilon_YF(g).
$$

Substituting $\eta_X=\Phi(\operatorname{id}_{FX})$ into $\Psi\Phi=\operatorname{id}$ gives

$$
\varepsilon_{FX}F(\eta_X)=\operatorname{id}_{FX}.
$$

Substituting $\varepsilon_Y=\Psi(\operatorname{id}_{GY})$ into $\Phi\Psi=\operatorname{id}$ gives

$$
G(\varepsilon_Y)\eta_{GY}=\operatorname{id}_{GY}.
$$

These are the two triangle identities.

Conversely, given natural transformations $\eta,\varepsilon$ satisfying the triangle identities, define

$$
\Phi_{X,Y}(f)=G(f)\eta_X,
\qquad
\Psi_{X,Y}(g)=\varepsilon_YF(g).
$$

If $f:FX\to Y$, then

$$
\begin{aligned}
\Psi_{X,Y}(\Phi_{X,Y}(f))
&=\varepsilon_YFG(f)F(\eta_X)\\
&=f\varepsilon_{FX}F(\eta_X)\\
&=f,
\end{aligned}
$$

where the second line uses naturality of $\varepsilon$ at $f:FX\to Y$ and the third uses the first triangle identity. If $g:X\to GY$, then

$$
\begin{aligned}
\Phi_{X,Y}(\Psi_{X,Y}(g))
&=G(\varepsilon_Y)GF(g)\eta_X\\
&=G(\varepsilon_Y)\eta_{GY}g\\
&=g,
\end{aligned}
$$

where the second line uses naturality of $\eta$ at $g:X\to GY$ and the third uses the second triangle identity. Thus $\Phi$ and $\Psi$ are inverse for each pair of objects.

Finally, check naturality explicitly. For $u:X'\to X$ and $v:Y\to Y'$,

$$
\begin{aligned}
\Phi_{X',Y}(fF(u))
&=G(f)GF(u)\eta_{X'}
=G(f)\eta_Xu
=\Phi_{X,Y}(f)u,\\
\Phi_{X,Y'}(vf)
&=G(v)G(f)\eta_X
=G(v)\Phi_{X,Y}(f).
\end{aligned}
$$

Similarly,

$$
\begin{aligned}
\Psi_{X',Y}(gu)
&=\varepsilon_YF(g)F(u)
=\Psi_{X,Y}(g)F(u),\\
\Psi_{X,Y'}(G(v)g)
&=\varepsilon_{Y'}FG(v)F(g)
=v\varepsilon_YF(g)
=v\Psi_{X,Y}(g).
\end{aligned}
$$

Thus the bijections are natural in both variables and define an adjunction. Extracting the unit and counit from the reconstructed bijections gives

$$
\Phi_{X,FX}(\operatorname{id}_{FX})=\eta_X,\qquad
\Psi_{GY,Y}(\operatorname{id}_{GY})=\varepsilon_Y,
$$

The $\eta,\varepsilon$ taken from the original Hom bijections reconstruct those bijections by the transposition formulas. Thus the two constructions are inverse. $\square$

We can check both triangle identities directly for the free monoid adjunction. The first wraps each letter of $[x,y,x]$ to give $[[x],[y],[x]]$. Then $\varepsilon_{F(S)}$ evaluates this list in $F(S)$, concatenating the three one-letter words to recover the original word. The second wraps $m\in U(M)$ as $[m]$, then evaluates it by $U(\varepsilon_M)$ to recover $m$.

## 4.3 Universal Arrows

**Definition 4.5.** Given $G:\mathcal D\to\mathcal C$ and an object $X\in\mathcal C$, a universal arrow from $X$ to $G$ consists of an object $Y\in\mathcal D$ and a morphism $\eta:X\to GY$ such that for every $Z\in\mathcal D$ and every $f:X\to GZ$ there is a unique $\bar f:Y\to Z$ satisfying

$$
G(\bar f)\circ\eta=f.
$$

**Proposition 4.6 (Constructing a functor from universal arrows).** Suppose that for each $X\in\mathcal C$ we are given a universal arrow from $X$ to $G:\mathcal D\to\mathcal C$

$$
\eta_X:X\to G(FX),
$$

Then these data uniquely determine the action of $F$ on morphisms, making $F$ a left adjoint to $G$ with unit $\eta$. Conversely, the components of any adjunction unit are universal arrows of this form.

Under the axiom of choice for $\mathcal V$-small families in Appendix A, the existence of a universal arrow for every $X$ is therefore equivalent to the existence of a left adjoint to $G$. Without the choice principle, the hypothesis must supply a chosen family of universal arrows.

**Proof.** If $F\dashv G$, let $\eta_X:X\to GFX$ be the unit. Given $Z\in\mathcal D$ and $f:X\to GZ$, let $\bar f:FX\to Z$ be the inverse image of $f$ under the adjunction bijection

$$
\mathcal D(FX,Z)\cong\mathcal C(X,GZ)
$$

The transposition formula gives

$$
G(\bar f)\circ\eta_X=f.
$$

If $h:FX\to Z$ also satisfies $G(h)\eta_X=f$, then $h$ and $\bar f$ have the same image under the adjunction bijection, so $h=\bar f$. Hence $\eta_X$ is a universal arrow from $X$ to $G$.

Conversely, use the family of universal arrows in the hypothesis

$$
\eta_X:X\to G(FX).
$$

For a morphism $u:X\to X'$, apply the universal property of $\eta_X$ to the composite

$$
X\xrightarrow{u}X'\xrightarrow{\eta_{X'}}G(FX')
$$

to obtain a unique morphism $F(u):FX\to FX'$ satisfying

$$
G(F(u))\eta_X=\eta_{X'}u.
$$

If $u=\operatorname{id}_X$, then $F(u)$ and $\operatorname{id}_{FX}$ satisfy the same equation, so they are equal. If $X\xrightarrow{u}X'\xrightarrow{v}X''$, then both $F(v)F(u)$ and $F(vu)$ satisfy

$$
G(-)\eta_X=\eta_{X''}vu,
$$

so they are equal by uniqueness. Thus $F$ is a functor and $\eta$ is a natural transformation $\operatorname{id}_{\mathcal C}\Rightarrow GF$.

Now define

$$
\Phi_{X,Z}:\mathcal D(FX,Z)\to\mathcal C(X,GZ),
\qquad
h\mapsto G(h)\eta_X.
$$

The universal property of the arrows makes $\Phi_{X,Z}$ a bijection for every $X,Z$. For $u:X'\to X$ and $k:Z\to Z'$, the equations

$$
G(kh)\eta_X=G(k)G(h)\eta_X,\qquad
G(hF(u))\eta_{X'}=G(h)\eta_Xu
$$

give naturality in $Z$ and $X$, respectively. Thus $F\dashv G$. $\square$

## 4.4 Preservation of Limits and Colimits by Adjoints

**Theorem 4.7.** Left adjoints preserve all existing $\mathcal U$-small colimits, and right adjoints preserve all existing $\mathcal U$-small limits.

**Proof.** Suppose $F:\mathcal C\to\mathcal D$ is left adjoint to $G$ with unit $\eta$. Take a $\mathcal U$-small category $\mathcal J$, a diagram $H:\mathcal J\to\mathcal C$, and a colimit cocone

$$
\iota_j:H(j)\to L.
$$

For any $Y\in\mathcal D$, apply the adjunction, the representability formula for the colimit, and the adjunction componentwise to obtain the bijections

$$
\begin{aligned}
\mathcal D(FL,Y)
&\cong\mathcal C(L,GY)\\
&\cong\lim_{j\in\mathcal J^{\operatorname{op}}}
       \mathcal C(H(j),GY)\\
&\cong\lim_{j\in\mathcal J^{\operatorname{op}}}
       \mathcal D(FH(j),Y).
\end{aligned}
$$

All three steps are natural in $Y$, so their composite is a natural bijection. We still need to identify the composite with the map induced by the specified cocone $(F\iota_j)$. For $q:FL\to Y$, the first step sends it to $G(q)\eta_L$ and the second step gives the family

$$
G(q)\eta_L\iota_j.
$$

By naturality of $\eta$ at $\iota_j$,

$$
G(q)\eta_L\iota_j
=G(q)GF(\iota_j)\eta_{H(j)}
=G(qF(\iota_j))\eta_{H(j)}.
$$

The inverse adjunction bijection in the last step sends this component back to $qF(\iota_j):FH(j)\to Y$. Thus the composite bijection is precisely

$$
q\longmapsto(qF(\iota_j))_j,
$$

which is the universal property of the cocone $(F\iota_j)$. Therefore $FL$ is a colimit of $FH$.

For right adjoints, consider the adjunction between opposite categories

$$
G^{\operatorname{op}}\dashv F^{\operatorname{op}}:
\mathcal D^{\operatorname{op}}\rightleftarrows
\mathcal C^{\operatorname{op}}.
$$

The result just proved says that the left adjoint $G^{\operatorname{op}}$ preserves colimits. Reversing arrows makes these limits in the original categories and shows that $G$ preserves limits. Taking the opposite leaves the $\mathcal U$-smallness of the indexing category intact. $\square$

For example, $F(\{x,y\})$ is a coproduct of $F(\{x\})$ and $F(\{y\})$ in $\mathbf{Mon}$. The two coproduct maps send their single generators to $[x]$ and $[y]$, respectively. Thus assignments from the two free monoids into one monoid combine into an assignment on the two letters.

## 4.5 Uniqueness of Adjoints

**Proposition 4.8 (Uniqueness compatible with the adjunction).** Suppose $F\dashv G$ and $F'\dashv G$ are two adjunctions, with their units and counits written

$$
(\eta,\varepsilon),\qquad(\eta',\varepsilon').
$$

There is a unique natural isomorphism $\theta:F\Rightarrow F'$ satisfying

$$
G(\theta_X)\eta_X=\eta'_X
\qquad(\forall X\in\mathcal C).
$$

The same $\theta$ satisfies the equivalent compatibility equation for counits

$$
\varepsilon'_Y\theta_{GY}=\varepsilon_Y
\qquad(\forall Y\in\mathcal D).
$$

Thus two left adjoints are uniquely isomorphic by a natural isomorphism compatible with the specified adjunctions. In general $F$ and $F'$ can have other natural isomorphisms between them.

**Proof.** By Proposition 4.6, $\eta_X:X\to G(FX)$ is a universal arrow from $X$ to $G$. Applying its universal property to $\eta'_X:X\to G(F'X)$ gives a unique morphism

$$
\theta_X:FX\to F'X
$$

satisfying $G(\theta_X)\eta_X=\eta'_X$. Interchanging the adjunctions gives a unique $\rho_X:F'X\to FX$ satisfying $G(\rho_X)\eta'_X=\eta_X$. Thus

$$
G(\rho_X\theta_X)\eta_X
=G(\rho_X)\eta'_X
=\eta_X.
$$

The morphism $\operatorname{id}_{FX}$ satisfies the same equation. By uniqueness for the universal arrow, $\rho_X\theta_X=\operatorname{id}_{FX}$. Interchanging $F,F'$ gives $\theta_X\rho_X=\operatorname{id}_{F'X}$, so each $\theta_X$ is invertible.

If $u:X\to X'$, compare $\theta_{X'}F(u)$ and $F'(u)\theta_X:FX\to F'X'$. Applying $G$ and precomposing with $\eta_X$ gives

$$
\begin{aligned}
G(\theta_{X'}F(u))\eta_X
&=G(\theta_{X'})\eta_{X'}u
=\eta'_{X'}u,\\
G(F'(u)\theta_X)\eta_X
&=GF'(u)\eta'_X
=\eta'_{X'}u.
\end{aligned}
$$

The first line uses naturality of $\eta$ and the definition of $\theta_{X'}$. The second uses the definition of $\theta_X$ and naturality of $\eta'$. By uniqueness for the universal arrow $\eta_X$,

$$
\theta_{X'}F(u)=F'(u)\theta_X.
$$

so $\theta:F\Rightarrow F'$ is a natural isomorphism.

Next prove counit compatibility. By transposition for the first adjunction, the transpose of $\varepsilon_Y:FGY\to Y$ is $\operatorname{id}_{GY}$. On the other hand,

$$
\begin{aligned}
G(\varepsilon'_Y\theta_{GY})\eta_{GY}
&=G(\varepsilon'_Y)G(\theta_{GY})\eta_{GY}\\
&=G(\varepsilon'_Y)\eta'_{GY}\\
&=\operatorname{id}_{GY},
\end{aligned}
$$

The last line is a triangle identity for the second adjunction. Thus $\varepsilon'_Y\theta_{GY}$ and $\varepsilon_Y$ have the same transpose under the first adjunction and are equal.

Finally, if $\widetilde\theta:F\Rightarrow F'$ also satisfies unit compatibility, then each $\widetilde\theta_X$ and $\theta_X$ is the unique morphism supplied by the universal property of $\eta_X$ applied to $\eta'_X$. Thus the components are equal and $\widetilde\theta=\theta$.

The counit condition also determines the same $\theta$ uniquely. Indeed, for a natural transformation $\tau:F\Rightarrow F'$, put

$$
\delta_Y=\varepsilon'_Y\tau_{GY}:FGY\to Y.
$$

By naturality of $\tau$ at $\eta'_X:X\to GF'X$ and a triangle identity for the second adjunction,

$$
\delta_{F'X}F(\eta'_X)
=\varepsilon'_{F'X}\tau_{GF'X}F(\eta'_X)
=\varepsilon'_{F'X}F'(\eta'_X)\tau_X
=\tau_X.
$$

Thus $\tau\mapsto\varepsilon'(\tau G)$ is injective, so at most one natural transformation satisfies $\varepsilon'(\tau G)=\varepsilon$. The natural transformation $\theta$ just constructed satisfies the equation, so both conditions select the same compatible isomorphism. $\square$

## 4.6 Fully Faithful Adjoints and Reflective Subcategories

**Proposition 4.9.** Let $F:\mathcal C\rightleftarrows\mathcal D:G$ with $F\dashv G$, with unit $\eta$ and counit $\varepsilon$.

1. $F$ is fully faithful if and only if $\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF$ is a natural isomorphism.
2. $G$ is fully faithful if and only if $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$ is a natural isomorphism.

**Proof.** We prove the first statement. For any $X,Y\in\mathcal C$, the adjunction gives the bijection

$$
\mathcal D(FX,FY)\cong\mathcal C(X,GFY).
$$

Under this bijection the morphism $F(f):FX\to FY$ corresponds to

$$
X\xrightarrow{f}Y\xrightarrow{\eta_Y}GFY.
$$

Thus the natural map

$$
\mathcal C(X,Y)\to\mathcal D(FX,FY)
$$

identifies under the adjunction with

$$
\mathcal C(X,Y)\xrightarrow{\mathcal C(X,\eta_Y)}\mathcal C(X,GFY).
$$

If $F$ is fully faithful, then this map is bijective for all $X$. The Yoneda lemma implies that $\eta_Y:Y\to GFY$ is an isomorphism. This holds for all $Y$, so $\eta$ is a natural isomorphism.

Conversely, if $\eta$ is a natural isomorphism, any $h:FX\to FY$ corresponds to

$$
G(h)\eta_X:X\to GFY.
$$

Composing with $\eta_Y^{-1}:GFY\to Y$ then gives

$$
\eta_Y^{-1}G(h)\eta_X:X\to Y.
$$

This construction inverts the map induced by $F$ on Hom sets, so $F$ is fully faithful. For the second statement, dualize or apply the first to the opposite adjunction $G^{op}\dashv F^{op}$. $\square$

**Definition 4.10.** Let $\mathcal A$ be a full subcategory of $\mathcal C$ with inclusion functor

$$
I:\mathcal A\hookrightarrow\mathcal C.
$$

If $I$ has a left adjoint $L:\mathcal C\to\mathcal A$, the subcategory $\mathcal A$ is *reflective* in $\mathcal C$, the functor $L$ is the *reflector*, and the unit

$$
\eta_X:X\to I L X
$$

is called the reflection of $X$ into $\mathcal A$. If $I$ has a right adjoint, then $\mathcal A$ is a *coreflective subcategory*.

**Proposition 4.11.** For a full subcategory $I:\mathcal A\hookrightarrow\mathcal C$, giving a left adjoint $L\dashv I$ amounts to specifying, for each $X\in\mathcal C$, an object $LX\in\mathcal A$ and a morphism

$$
\eta_X:X\to I L X
$$

such that for every $A\in\mathcal A$, the map $h\mapsto I(h)\circ\eta_X$ gives a bijection

$$
\mathcal A(LX,A)\cong \mathcal C(X,I A).
$$

In this case the counit

$$
L I A\to A
$$

is an isomorphism.

**Proof.** The bijection is precisely the universal arrow condition of Definition 4.5 for an arrow from $X$ to $I$. Proposition 4.6 gives the functor $L$, the adjunction and its unit, and recovers these universal arrows from the adjunction. Since $I$ is fully faithful, the second part of Proposition 4.9 gives that the counit $LIA\to A$ is an isomorphism. $\square$

## 4.7 Colimits in Reflective Subcategories

**Proposition 4.12.** Let $\mathcal A\subseteq\mathcal C$ be a reflective subcategory with reflector $L:\mathcal C\to\mathcal A$ and inclusion $I:\mathcal A\hookrightarrow\mathcal C$. Let $D:\mathcal J\to\mathcal A$ be a diagram. If there is a colimit in $\mathcal C$

$$
C=\operatorname{colim}_{j\in\mathcal J}I D(j),
$$

then the colimit in $\mathcal A$ exists and is given by

$$
L C
$$

Dually, limits in a coreflective subcategory can be found by taking the limit in the ambient category and then applying the coreflector.

**Proof.** Write $i_j:I D(j)\to C$ for the colimit structure maps in $\mathcal C$. The composites

$$
I D(j)\xrightarrow{i_j}C\xrightarrow{\eta_C}I L C
$$

correspond, by full faithfulness of $I$, to morphisms in $\mathcal A$

$$
\bar i_j:D(j)\to L C.
$$

These form a cocone on $D$. For any $A\in\mathcal A$, there are natural bijections

$$
\mathcal A(L C,A)
\cong \mathcal C(C,I A)
\cong \lim_{j\in\mathcal J^{op}}\mathcal C(I D(j),I A)
\cong \lim_{j\in\mathcal J^{op}}\mathcal A(D(j),A).
$$

The first step is the adjunction, the second represents the colimit of $C$, and the third uses full faithfulness of $I$. For $h:L C\to A$, the morphism obtained in component $j$ has $I$-image $I(h)\eta_C i_j=I(h\bar i_j)$. Thus the composite bijection is exactly the universal property of the cocone $(\bar i_j)$. The dual argument is the same with arrows reversed. $\square$

## 4.8 Examples and Boundaries

**Example 4.13 (Adjunctions in posets).** Regard posets $P,Q$ as thin categories. The monotone maps

$$
f:P\to Q,\qquad g:Q\to P
$$

form an adjunction $f\dashv g$ if and only if for every $p\in P,q\in Q$

$$
f(p)\le q\quad\Longleftrightarrow\quad p\le g(q).
$$

This is a Galois connection. The unit condition is $p\le g f(p)$ and the counit condition is $f g(q)\le q$. The triangle identities hold automatically in thin categories, where each Hom set has at most one element.

**Example 4.14 (Products and coproducts as adjoints).** If $\mathcal C$ has binary products, the diagonal functor

$$
\Delta:\mathcal C\to\mathcal C\times\mathcal C,\qquad X\mapsto(X,X)
$$

has a right adjoint

$$
\times:\mathcal C\times\mathcal C\to\mathcal C,\qquad (A,B)\mapsto A\times B,
$$

by the natural bijection

$$
\mathcal C(X,A\times B)\cong\mathcal C(X,A)\times\mathcal C(X,B)
\cong(\mathcal C\times\mathcal C)(\Delta X,(A,B)).
$$

If $\mathcal C$ has binary coproducts, then $\Delta$ has a left adjoint $\sqcup$, by the bijection

$$
\mathcal C(A\sqcup B,X)\cong\mathcal C(A,X)\times\mathcal C(B,X)
\cong(\mathcal C\times\mathcal C)((A,B),\Delta X).
$$

Thus products and coproducts are respectively right and left adjoint to the same diagonal functor.

**Example 4.15 (A left adjoint that fails to preserve limits).** The free group functor

$$
F:\mathbf{Set}\to\mathbf{Grp}
$$

is left adjoint to the forgetful functor. Its Hom bijection again comes from assigning values to generators. The extension sends inverse letters to inverses of the corresponding group elements, and canceling adjacent inverse letters preserves the value. Naturality again follows from relabeling generators under precomposition and applying a homomorphism under postcomposition. A terminal object of $\mathbf{Set}$ is the singleton $1$, and $F(1)\cong\mathbb Z$. The trivial group is terminal in $\mathbf{Grp}$, so this left adjoint fails to preserve terminal objects.

Dually, right adjoints may fail to preserve colimits. The forgetful functor $U:\mathbf{Grp}\to\mathbf{Set}$ is right adjoint, yet it sends the initial object of $\mathbf{Grp}$, the trivial group, to a singleton. The initial object of $\mathbf{Set}$ is empty.

Chapter 6 applies the universal arrow characterization in Proposition 4.6 to find a left adjoint to precomposition. Chapter 7 returns to Example 4.2, treating words in $F(S)$ as new letters and computing how the counit concatenates them.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-4)

<div data-mb-exercise="ct-4-1">

**Exercise 4.1.** Prove that the free abelian group functor $\mathbb Z[-]:\mathbf{Set}\to\mathbf{Ab}$ is left adjoint to the forgetful functor.

</div>

<div data-mb-exercise="ct-4-2">

**Exercise 4.2.** Give the right adjoint to the product functor $A\times -:\mathbf{Set}\to\mathbf{Set}$ and prove the adjunction bijection.

</div>

<div data-mb-exercise="ct-4-3">

**Exercise 4.3.** Use the unit and counit to prove that right adjoints preserve terminal objects.

</div>

<div data-mb-exercise="ct-4-4">

**Exercise 4.4.** Suppose $F\dashv G$. Show that $F$ is fully faithful if and only if the unit $\eta:\operatorname{id}\Rightarrow GF$ is a natural isomorphism.

</div>

<div data-mb-exercise="ct-4-5">

**Exercise 4.5.** Dualize Theorem 4.7 to give a complete proof that right adjoints preserve limits.

</div>

<div data-mb-exercise="ct-4-6">

**Exercise 4.6.** Prove directly that $G$ is fully faithful if and only if the counit $\varepsilon:FG\to\operatorname{id}_{\mathcal D}$ is a natural isomorphism.

</div>

<div data-mb-exercise="ct-4-7">

**Exercise 4.7.** Let $\mathcal A\subseteq\mathcal C$ be a reflective subcategory. Show that if the ambient colimit of $D:\mathcal J\to\mathcal A$ already lies in $\mathcal A$, then it is also a colimit in $\mathcal A$.

</div>

<div data-mb-exercise="ct-4-8">

**Exercise 4.8.** In Example 4.2 take $S=\{x,y\}$ and the additive monoid $M=(\mathbb N,+,0)$. Let $k:S\to U(M)$ send $x$ to $2$ and $y$ to $3$. Use the inverse transposition formula in Theorem 4.4 to compute $\bar k$ on the empty word and on $[y,x,y]$. Give two distinct lists with the same image under $\varepsilon_M$ and use Proposition 4.9 to decide whether $U$ is fully faithful.

</div>

<div data-mb-exercise="ct-4-9">

**Exercise 4.9.** Show that the abelianization functor
$$
(-)_{\operatorname{ab}}:\mathbf{Grp}\to\mathbf{Ab}
$$
makes $\mathbf{Ab}$ a reflective subcategory of $\mathbf{Grp}$.

</div>

<div data-mb-exercise="ct-4-10">

**Exercise 4.10.** Give the dual definition of a coreflective subcategory and show that its limits can be computed by taking ambient limits and then applying the coreflector.

</div>

<div data-mb-exercise="ct-4-11">

**Exercise 4.11.** Let $f:P\to Q$ and $g:Q\to P$ be monotone maps between posets. Show that $f\dashv g$ if and only if $f(p)\le q\Leftrightarrow p\le g(q)$.

</div>

<div data-mb-exercise="ct-4-12">

**Exercise 4.12.** Prove that if $\mathcal C$ has a terminal object then the unique functor $\mathcal C\to *$ has a right adjoint. If $\mathcal C$ has an initial object, prove that the functor has a left adjoint.

</div>

<div data-mb-exercise="ct-4-13">

**Exercise 4.13.** When $\mathcal C$ is Cartesian closed, prove that the product functor $A\times -$ is left adjoint to the exponential functor $(-)^A$.

</div>

<div data-mb-exercise="ct-4-14">

**Exercise 4.14.** Give an example of a right adjoint that fails to preserve coproducts.

</div>
