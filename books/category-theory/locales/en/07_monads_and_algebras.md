# Chapter 7 — Monads, Comonads, and Algebras

Chapter 4 extended an assignment on letters to a homomorphism out of a free monoid. Now allow the value of each letter to be a word itself. Substitution produces a list of words, and concatenation assembles the list into one word. Both Kleisli composition and free monoid homomorphisms can be computed in these two steps.

For the list monad, we need only finite lists, including the empty word, and the adjunction from Chapter 4. In Beck's theorem we will use coequalizers from Chapter 3 and spell out the required splitting condition.

## 7.1 The Definition of a Monad

**Definition 7.1.** A monad on a category $\mathcal C$ is a triple $(T,\eta,\mu)$, where

$$
T:\mathcal C\to\mathcal C
$$

is a functor and

$$
\eta:\operatorname{id}_{\mathcal C}\Rightarrow T,\qquad
\mu:T^2\Rightarrow T
$$

are natural transformations satisfying the unit and associativity laws:

$$
\mu\circ T\eta=\operatorname{id}_T,\qquad
\mu\circ \eta T=\operatorname{id}_T,
$$

and

$$
\mu\circ T\mu=\mu\circ\mu T:T^3\Rightarrow T.
$$

**Example 7.2.** Take the free monoid adjunction $F\dashv U$ of Example 4.2 and set $T=UF$. The set $T(S)$ consists of the finite words on $S$, including the empty word. The map $T(u)$ applies $u$ to each letter. The unit $\eta_S$ sends each element to its one-letter word. The multiplication $\mu_S:T^2(S)\to T(S)$ concatenates a list of words to form one word. For example, $\mu_S([[x,y],[\,],[x]])=[x,y,x]$. Relabeling the letters commutes with forming singletons and with concatenation, so both structure maps are natural. One can wrap each letter individually in a one-letter word or wrap the whole word in a singleton list. Concatenating in either case recovers the original word. For three nested levels, both orders of concatenation list the letters in the order given by the outer, middle, and inner indices. These are the unit and associativity laws.

## 7.2 The Monad of an Adjunction

**Proposition 7.3.** Suppose $F:\mathcal C\rightleftarrows\mathcal D:G$ and $F\dashv G$ form an adjunction with unit $\eta$ and counit $\varepsilon$. Then

$$
T=GF:\mathcal C\to\mathcal C
$$

with unit $\eta:\operatorname{id}_{\mathcal C}\to GF$ and multiplication

$$
\mu=G\varepsilon F:GFGF\to GF
$$

is a monad.

**Proof.** The unit laws are

$$
G\varepsilon F\circ GF\eta=\operatorname{id}_{GF},
\qquad
G\varepsilon F\circ\eta GF=\operatorname{id}_{GF},
$$

These are the images of the adjunction triangle identities under $F$ and $G$ as appropriate. Associativity requires

$$
G\varepsilon F\circ GF(G\varepsilon F)
=
G\varepsilon F\circ G\varepsilon FGF.
$$

This follows from naturality of $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$ at the morphism $\varepsilon_{F X}:FGF X\to F X$. $\square$

For the list monad, $\mu_S=U(\varepsilon_{F(S)})$. A letter in $F(U(F(S)))$ is itself a word on $S$. The counit evaluates each of these letters at itself, then multiplies them in $F(S)$. The product of the three terms $[x,y]$, $[\,]$, and $[x]$ of Example 7.2 is their concatenation $[x,y,x]$.

## 7.3 Algebras for a Monad

**Definition 7.4.** Let $(T,\eta,\mu)$ be a monad on $\mathcal C$. A $T$-algebra consists of an object $A\in\mathcal C$ and a morphism

$$
a:T A\to A
$$

satisfying

$$
a\circ\eta_A=\operatorname{id}_A,
\qquad
a\circ T(a)=a\circ\mu_A.
$$

If $(A,a)$ and $(B,b)$ are $T$-algebras, an algebra homomorphism $f:(A,a)\to(B,b)$ is a morphism $f:A\to B$ satisfying

$$
f\circ a=b\circ T(f).
$$

Take the additive monoid $(\mathbb N,+,0)$ and let $a:T\mathbb N\to\mathbb N$ send a list to its sum, with the empty list sent to $0$. On $[[2,3],[\,],[2]]$, the map $a\circ T(a)$ first sums the blocks to give $[5,0,2]$ and then sums the results. The map $a\circ\mu_{\mathbb N}$ first concatenates the blocks to give $[2,3,2]$ and then sums the entries. For arbitrary blockings, associativity and the unit law for addition give equality. The sum of a singleton list is its only entry, so $a$ is a $T$-algebra. Here $a$ is precisely the underlying function of the counit at this monoid in Example 4.2.

**Proposition 7.5.** The $T$-algebras and their homomorphisms form a category, denoted by $\mathcal C^T$.

**Proof.** The identity is an algebra homomorphism because

$$
\operatorname{id}_A\circ a=a=a\circ T(\operatorname{id}_A).
$$

If $f:(A,a)\to(B,b)$ and $g:(B,b)\to(C,c)$ are algebra homomorphisms, then

$$
(g f)\circ a
=g\circ(f\circ a)
=g\circ b\circ T(f)
=c\circ T(g)\circ T(f)
=c\circ T(g f).
$$

so their composite is an algebra homomorphism. Associativity and the identity laws come from $\mathcal C$. $\square$

## 7.4 The Kleisli Category

**Definition 7.6.** The Kleisli category of a monad $(T,\eta,\mu)$, denoted by $\mathcal C_T$, has the following data.

- Its objects are those of $\mathcal C$.
- Its Hom sets are
  $$
  \mathcal C_T(X,Y)=\mathcal C(X,T Y).
  $$
- The Kleisli composite of $f:X\to T Y$ and $g:Y\to T Z$ is
  $$
  X\xrightarrow{f}T Y\xrightarrow{Tg}T^2 Z\xrightarrow{\mu_Z}T Z.
  $$
- The identity of $X$ is $\eta_X:X\to T X$.

**Proposition 7.7.** $\mathcal C_T$ is a category.

**Proof.** Let $f:X\to TY$ be a Kleisli morphism. Postcomposing with the identity of $Y$ after $f$ gives

$$
\mu_Y\circ T(\eta_Y)\circ f=f
$$

The monad unit law gives $\mu\circ T\eta=\operatorname{id}_T$. Precomposing by the identity of $X$ before $f$ gives

$$
\mu_Y\circ T(f)\circ\eta_X.
$$

By naturality of $\eta$, we have $T(f)\eta_X=\eta_{TY}f$. The other unit law $\mu_Y\eta_{TY}=\operatorname{id}_{TY}$ then shows that the composite with the left identity is $f$.

Now let

$$
f:X\to TY,\qquad g:Y\to TZ,\qquad h:Z\to TW.
$$

Composing $f$ with $g$ first, then with $h$, gives

$$
\mu_W\circ T(h)\circ \mu_Z\circ T(g)\circ f.
$$

By naturality of $\mu$ at $h:Z\to TW$,

$$
T(h)\circ \mu_Z=\mu_{TW}\circ T^2(h).
$$

so this composite equals

$$
\mu_W\circ\mu_{TW}\circ T^2(h)\circ T(g)\circ f.
$$

The other parenthesization first composes $g$ with $h$ and then with $f$, giving

$$
\mu_W\circ T(\mu_W\circ T(h)\circ g)\circ f
=\mu_W\circ T\mu_W\circ T^2(h)\circ T(g)\circ f.
$$

At $W$, the monad associativity law gives

$$
\mu_W\circ\mu_{TW}=\mu_W\circ T\mu_W.
$$

Thus the composites agree. The category $\mathcal C_T$ satisfies associativity and the identity laws. $\square$

## 7.5 The Kleisli and Eilenberg–Moore Adjunctions

**Proposition 7.8.** Every monad $(T,\eta,\mu)$ induces a Kleisli adjunction

$$
J:\mathcal C\rightleftarrows \mathcal C_T:G_T,\qquad J\dashv G_T,
$$

where $J$ is the identity on objects and sends $f:X\to Y$ to

$$
X\xrightarrow{f}Y\xrightarrow{\eta_Y}T Y
$$

as a Kleisli morphism. The functor $G_T$ sends an object $Y$ to $T Y$ and a Kleisli morphism $g:X\to T Y$ to

$$
T X\xrightarrow{T g}T^2Y\xrightarrow{\mu_Y}TY.
$$

The monad induced by this adjunction is the original $T$.

**Proof.** The functor $J$ sends $\operatorname{id}_X$ to $\eta_X$. For $f:X\to Y$ and $g:Y\to Z$, their Kleisli composite is

$$
\mu_Z T(\eta_Zg)\eta_Y f
=T(g)\eta_Y f=\eta_Z g f,
$$

using a monad unit law and then naturality of $\eta$. Thus $J$ is a functor. To verify $G_T$, the Kleisli identity $\eta_X:X\to TX$ is sent to

$$
T X\xrightarrow{T\eta_X}T^2X\xrightarrow{\mu_X}TX,
$$

which is $\operatorname{id}_{TX}$ by the unit law. If $f:X\to TY$ and $g:Y\to TZ$ are Kleisli morphisms, their Kleisli composite is

$$
\mu_ZTg f:X\to TZ.
$$

Applying $G_T$ to their composite gives

$$
\mu_ZT(\mu_ZTg f)
=\mu_ZT\mu_ZT^2gTf.
$$

Meanwhile,

$$
G_T(g)G_T(f)=\mu_ZTg\,\mu_YTf.
$$

By naturality of $\mu$ at $g:Y\to TZ$,

$$
Tg\,\mu_Y=\mu_{TZ}T^2g,
$$

Associativity $\mu_Z\mu_{TZ}=\mu_ZT\mu_Z$ then makes the two expressions equal. Thus $G_T$ is a functor.

Now we have the natural equality

$$
\mathcal C_T(JX,Y)=\mathcal C(X,TY)=\mathcal C(X,G_TY),
$$

Precomposition along a morphism in $\mathcal C$ uses $J$ on the left-hand side and reduces by the Kleisli formula to ordinary precomposition. Postcomposition along a morphism in $\mathcal C_T$ reduces by the same formula to postcomposition by its image under $G_T$. Thus the equality gives the natural adjunction bijection. The unit comes from the Kleisli identities and is $\eta_X$. The counit $JG_TY\to Y$ corresponds to $\operatorname{id}_{TY}:TY\to TY$. Since $G_TJ(f)=T(f)$ and $G_T$ sends this counit to $\mu_Y$, the induced monad is $(T,\eta,\mu)$. $\square$

**Proposition 7.9.** The forgetful functor

$$
U^T:\mathcal C^T\to\mathcal C,\qquad (A,a)\mapsto A
$$

has a left adjoint

$$
F^T:\mathcal C\to\mathcal C^T,\qquad X\mapsto(TX,\mu_X).
$$

We call $F^T X$ the free $T$-algebra. The adjunction bijection is

$$
\mathcal C^T((TX,\mu_X),(A,a))\cong\mathcal C(X,A).
$$

**Proof.** The algebra axioms for $(TX,\mu_X)$ are the monad unit and associativity laws at $X$. For a morphism $f:X\to Y$, let

$$
F^T(f)=T f:TX\to TY.
$$

This is an algebra homomorphism since naturality of $\mu$ gives

$$
T f\circ\mu_X=\mu_Y\circ T^2f.
$$

Thus $F^T$ is a functor.

Define a map

$$
\mathcal C^T((TX,\mu_X),(A,a))\to\mathcal C(X,A),
\qquad h\mapsto h\eta_X.
$$

For the reverse direction, given $k:X\to A$, let

$$
\bar k= a\circ T k:TX\to A.
$$

This is an algebra homomorphism because

$$
\bar k\mu_X
=aT k\mu_X
=a\mu_A T^2k
=aT aT^2k
=aT(aTk)
=aT\bar k,
$$

where the second step uses naturality of $\mu$ and the third uses the $T$-algebra associativity axiom. The two constructions are inverse. In one direction,

$$
\bar k\eta_X=aT k\eta_X=a\eta_Ak=k
$$

by naturality of $\eta$ and the algebra unit axiom. In the other direction, if $h:(TX,\mu_X)\to(A,a)$ is an algebra homomorphism, then

$$
aT(h\eta_X)
=aT h\,T\eta_X
=h\mu_XT\eta_X
=h.
$$

Naturality follows directly from associativity of composition. Thus $F^T\dashv U^T$. The bijection sends the identity on the free algebra to $\eta_X$. For an algebra $(A,a)$, the inverse bijection sends $\operatorname{id}_A$ to $a:T A\to A$, which is therefore the underlying morphism of the counit. Taking $(A,a)=(TX,\mu_X)$ gives the induced multiplication $\mu_X$, so this adjunction also induces the original monad. $\square$

**Proposition 7.10.** There is a fully faithful functor

$$
\mathcal C_T\to\mathcal C^T
$$

taking each object $X$ to the free algebra $(TX,\mu_X)$ and each Kleisli morphism $f:X\to TY$ to the algebra homomorphism

$$
TX\xrightarrow{T f}T^2Y\xrightarrow{\mu_Y}TY.
$$

**Proof.** The adjunction of Proposition 7.9 gives the natural bijection

$$
\mathcal C^T(F^TX,F^TY)\cong\mathcal C(X,U^TF^TY)=\mathcal C(X,TY).
$$

The right-hand side is precisely $\mathcal C_T(X,Y)$. Under the bijection, $f:X\to TY$ corresponds to the algebra homomorphism $\mu_YT f$. Its underlying morphism agrees with $G_T(f)$. Thus preservation of identities and composition by $G_T$ implies the same for the algebra homomorphisms by faithfulness of the forgetful functor $U^T$. The functor is bijective on Hom sets, hence fully faithful. $\square$

### List Substitution and Free Monoids

Take the list monad of Example 7.2. Let $X=\{x\}$, $Y=\{u,v\}$, and $Z=\{a,b\}$. The Kleisli morphism $f:X\to TY$ sends $x$ to $[u,v,u]$, while $g:Y\to TZ$ sends $u$ to $[a,b]$ and $v$ to the empty list $[\,]$. Applying $g$ entrywise to $f(x)$ gives $[[a,b],[\,],[a,b]]$. Concatenating by the monad multiplication then gives the value at $x$ of the composite, namely $[a,b,a,b]$. Proposition 7.10 sends $f,g$ to homomorphisms between the free monoids generated by the corresponding sets among $X,Y,Z$. Their composite again sends the generator $x$ to $[a,b,a,b]$.

An algebra $a:T A\to A$ for the list monad assigns a value to each finite list. Define the unit $e=a([\,])$ as the value of the empty list, and define $p\cdot q=a([p,q])$. The algebra unit law gives $a([p])=p$. Apply the algebra multiplication law to the nested lists $[[\,],[p]]$ and $[[p],[\,]]$ to obtain the monoid unit laws. The lists $[[p,q],[r]]$ and $[[p],[q,r]]$ both concatenate to $[p,q,r]$, giving $(p\cdot q)\cdot r=p\cdot(q\cdot r)$. The same algebra law allows us to split any nonempty list into a prefix and its last element and evaluate recursively. Conversely, evaluating lists as ordered products in a monoid satisfies both algebra axioms. A function that preserves evaluation of the empty list and of binary products preserves evaluation of all finite lists. Thus the algebra homomorphisms are precisely the monoid homomorphisms.

## 7.6 Monadicity

**Definition 7.11.** Given an adjunction $F\dashv G$ with induced monad $T=GF$, the comparison functor

$$
K:\mathcal D\to\mathcal C^T
$$

sends $Y\in\mathcal D$ to the $T$-algebra

$$
(G Y,\, G\varepsilon_Y:GFGY\to GY).
$$

The triangle identities give the unit law for this algebra. Apply naturality of $\varepsilon$ to $\varepsilon_Y:FGY\to Y$ and then apply $G$ to obtain the multiplication law. For $h:Y\to Y'$, the underlying morphism of $K(h)$ is $G(h)$. Naturality of $\varepsilon$ at $h$ makes it an algebra homomorphism. Identities and composition are preserved by $G$.

If $K$ is an equivalence of categories, the right adjoint $G$ is called *monadic*.

A *split coequalizer* of a parallel pair $f,g:X\rightrightarrows Y$ consists of $q:Y\to Q$, $s:Q\to Y$, and $t:Y\to X$ satisfying

$$
q f=q g,\qquad q s=\operatorname{id}_Q,\qquad f t=\operatorname{id}_Y,\qquad g t=s q.
$$

If $hf=hg$, then $h=hft=hgt=hsq$, and $qs=\operatorname{id}_Q$ ensures that $hs$ is the unique factorization. Thus $q$ is a coequalizer. Every functor preserves the equations and hence preserves this coequalizer.

**External Theorem 7.12 (Beck's monadicity theorem).** Suppose $G:\mathcal D\to\mathcal C$ has a left adjoint. A parallel pair $f,g:X\rightrightarrows Y$ is $G$-split if its image $Gf,Gg$ admits a split coequalizer in $\mathcal C$. Then $G$ is monadic if and only if $G$ is conservative (reflects isomorphisms), every parallel pair in $\mathcal D$ that is $G$-split has a coequalizer, and $G$ preserves these coequalizers.

Riehl's *Category Theory in Context*, Theorem 5.5.1, states the condition as creation up to isomorphism of coequalizers of $G$-split pairs. The existence and preservation conditions above ensure that any specified coequalizer lifts up to isomorphism. By conservativity the comparison morphism from the known coequalizer to any cocone that becomes the specified coequalizer under $G$ is an isomorphism, so that cocone is itself a coequalizer.

## 7.7 Examples and Boundaries

**Example 7.13 (The identity monad).** The identity functor $\operatorname{id}_{\mathcal C}$, with both unit and multiplication the identity transformation, is a monad. An Eilenberg–Moore algebra consists of an object $A$ and a morphism $\operatorname{id}_A:A\to A$, so $\mathcal C^{\operatorname{id}}\cong\mathcal C$. Its Kleisli category also equals $\mathcal C$.

**Definition 7.14.** A monad $(T,\eta,\mu)$ is *idempotent* if its multiplication

$$
\mu:T^2\to T
$$

is a natural isomorphism. For any monad, $\mu\circ\eta T=\operatorname{id}_T=\mu\circ T\eta$. In the idempotent case, both $\eta T$ and $T\eta$ are inverses of $\mu$. Conversely, if either is an isomorphism, so is $\mu$.

The unit suffices to test for algebras of an idempotent monad. If $a:TA\to A$ is an algebra structure, then $a\eta_A=\operatorname{id}_A$. In the other direction, by naturality of $\eta$ at $a$ and by $\eta_{TA}=T(\eta_A)$, we have

$$
\eta_A a=T(a)\eta_{TA}=T(a\eta_A)=\operatorname{id}_{TA}.
$$

Hence $a$ must be $\eta_A^{-1}$. Conversely, if $\eta_A$ is invertible, then $T(\eta_A^{-1})=\mu_A$, so $\eta_A^{-1}$ satisfies the algebra multiplication law. If the units of $A,B$ are both invertible, $\eta_B f=T(f)\eta_A$ also gives $f\eta_A^{-1}=\eta_B^{-1}T(f)$. Hence every underlying morphism between such objects is an algebra homomorphism.

**Proposition 7.15.** If $L:\mathcal C\rightleftarrows\mathcal A:I$ is a reflective subcategory and $I$ is fully faithful, the induced monad

$$
T=IL:\mathcal C\to\mathcal C
$$

is idempotent, and its forgetful functor identifies the algebra category with the full subcategory of $\mathcal C$ on all objects isomorphic to objects in the image of $I(A)$.

**Proof.** The multiplication of the adjunction is

$$
ILIL\xrightarrow{I\varepsilon L}IL,
$$

where $\varepsilon:LI\to\operatorname{id}_{\mathcal A}$ is the counit. By the second part of Proposition 4.9, $\varepsilon$ is a natural isomorphism, so $I\varepsilon L$ is too. The triangle identities give $\eta_{IA}=(I\varepsilon_A)^{-1}$. Conversely, if $\eta_X:X\to ILX$ is an isomorphism, then $X$ is isomorphic to an object in the image of $I$. By the criterion after Definition 7.14, the algebra category of the induced monad is precisely the full subcategory on these objects. $\square$

**Example 7.16 (Two standard adjunctions for the same monad).** Every monad $T$ arises from at least two standard adjunctions, the Kleisli adjunction

$$
J:\mathcal C\rightleftarrows\mathcal C_T:G_T
$$

and the Eilenberg–Moore adjunction

$$
F^T:\mathcal C\rightleftarrows\mathcal C^T:U^T.
$$

Both induce the same monad $T$. Proposition 7.10 gives an equivalence from the Kleisli category to the full subcategory of $\mathcal C^T$ on free algebras. For the list monad, the essential image consists of the free monoids. In a free monoid, a word $w$ satisfying $ww=w$ must have length zero. The two-element monoid with identity $1$ and another element satisfying $z^2=z$, namely $z$, gives a list algebra outside the essential image.

## 7.8 From Adjunctions to Categories of Algebras

**Definition 7.17.** A comonad on $\mathcal C$ consists of an endofunctor $S:\mathcal C\to\mathcal C$ and natural transformations $\epsilon:S\Rightarrow\operatorname{id}_{\mathcal C}$ and $\delta:S\Rightarrow S^2$ satisfying

$$
(S\epsilon)\circ\delta=(\epsilon S)\circ\delta=\operatorname{id}_S,
\qquad
(S\delta)\circ\delta=(\delta S)\circ\delta.
$$

A $S$-coalgebra consists of an object $A$ and a morphism $c:A\to SA$ satisfying $\epsilon_Ac=\operatorname{id}_A$ and $\delta_Ac=S(c)c$. A coalgebra morphism $f:(A,c)\to(B,d)$ satisfies $S(f)c=df$.

For comonads, take Definition 7.1 on $\mathcal C^{\operatorname{op}}$ and reverse all the arrows. The coalgebra definition follows similarly from Definition 7.4. Given an adjunction $F:\mathcal C\rightleftarrows\mathcal D:G$, we obtain on $\mathcal C$ the monad $GF$. Applying Proposition 7.3 to the opposite adjunction gives on $\mathcal D$ a comonad $FG$ with counit $\varepsilon$ and comultiplication $F\eta G$.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-7)

<div data-mb-exercise="ct-7-1">

**Exercise 7.1.** Verify the unit and associativity laws for the free monoid monad.

</div>

<div data-mb-exercise="ct-7-2">

**Exercise 7.2.** Show that the algebra category of the monad induced by the free abelian group adjunction is equivalent to $\mathbf{Ab}$.

</div>

<div data-mb-exercise="ct-7-3">

**Exercise 7.3.** Give the unit and multiplication of the powerset monad $\mathcal P$ on $\mathbf{Set}$.

</div>

<div data-mb-exercise="ct-7-4">

**Exercise 7.4.** In the list substitution of Section 7.5, add a Kleisli morphism $h$ sending $a$ to $[c]$ and $b$ to $[d,c]$. Compute the two parenthesizations, composing $f,g$ first and composing $g,h$ first, respectively, and give their values at $x$. Identify where concatenation occurs in each calculation.

</div>

<div data-mb-exercise="ct-7-5">

**Exercise 7.5.** Give the definition of a comonad and its coalgebras by duality.

</div>

<div data-mb-exercise="ct-7-6">

**Exercise 7.6.** Verify that $J:\mathcal C\to\mathcal C_T$ of Proposition 7.8 is a functor.

</div>

<div data-mb-exercise="ct-7-7">

**Exercise 7.7.** Give the counit of the Kleisli adjunction $J\dashv G_T$ and check that the induced multiplication is $\mu$.

</div>

<div data-mb-exercise="ct-7-8">

**Exercise 7.8.** Prove that $aTk:TX\to A$ of Proposition 7.9 is the unique extension of $k:X\to A$ to a $T$-algebra homomorphism.

</div>

<div data-mb-exercise="ct-7-9">

**Exercise 7.9.** For the list monad, describe the free $T$-algebras and the Kleisli morphisms.

</div>

<div data-mb-exercise="ct-7-10">

**Exercise 7.10.** Prove that the functor of Proposition 7.10 preserves Kleisli composition.

</div>

<div data-mb-exercise="ct-7-11">

**Exercise 7.11.** Show that the Kleisli and Eilenberg–Moore categories of the identity monad are both isomorphic to the original category.

</div>

<div data-mb-exercise="ct-7-12">

**Exercise 7.12.** Let $L\dashv I$ be a reflective subcategory. Give the unit and multiplication of the induced idempotent monad.

</div>

<div data-mb-exercise="ct-7-13">

**Exercise 7.13.** For the abelianization reflection $\mathbf{Grp}\to\mathbf{Ab}$, describe the value of the induced idempotent monad on a group $G$.

</div>

<div data-mb-exercise="ct-7-14">

**Exercise 7.14.** Explain why different adjunctions can induce the same monad, using the Kleisli and Eilenberg–Moore adjunctions as examples.

</div>
