# Chapter 41 — Categorical Logic, Dependent Type Theory, and Univalence

Given a function $f:X\to Y$ and a predicate $U\subseteq X$, one can ask whether the fiber over $y$ has an element satisfying $U$. One can also retain every element satisfying $U$. The first operation is existential quantification and the second is dependent sum. We distinguish them, then use pullbacks to interpret substitution and path objects to interpret identity types. To test substitution, pull the whole question back along another function and compare quantifying before and after the pullback.

## 41.1 The subobject fibration and predicates

**Definition 41.1.** Let $\mathcal C$ have finite limits. The subobject poset $\operatorname{Sub}_{\mathcal C}(X)$ of $X$ consists of the isomorphism classes of monomorphisms $U\hookrightarrow X$, ordered by factorization.

**Definition 41.2.** The subobject assignment

$$
\operatorname{Sub}_{\mathcal C}:\mathcal C^{op}\to\mathbf{Pos}
$$

takes $f:X\to Y$ to the pullback functor $f^*:\operatorname{Sub}(Y)\to\operatorname{Sub}(X)$ and is called the predicate fibration of $\mathcal C$. We use a universe large enough that these subobject posets are objects of $\mathbf{Pos}$.

**Proposition 41.3.** If $\mathcal C$ has finite limits, then $\operatorname{Sub}_{\mathcal C}$ is contravariant.

**Proof.** Pullback along an identity gives an isomorphic monomorphism, so $(\operatorname{id}_X)^*=\operatorname{id}_{\operatorname{Sub}(X)}$. Let $X\xrightarrow fY\xrightarrow gZ$. By pasting pullbacks, pulling the subobject $U\hookrightarrow Z$ back along $gf$ is isomorphic to pulling back first along $g$ and then along $f$. Thus $(gf)^*=f^*g^*$. On isomorphism classes this is strict functoriality. $\square$

**Definition 41.4.** Use the regular categories of Definition 13.10. The monomorphism in the regular epimorphism–monomorphism factorization of a morphism is its image.

**Proposition 41.5.** In a regular category, the pullback functor of any $f:X\to Y$

$$
f^*:\operatorname{Sub}(Y)\to\operatorname{Sub}(X)
$$

has a left adjoint $\exists_f$ taking $U\hookrightarrow X$ to the image of $U\to Y$. If $u:X'\to X$ and $v:Y'\to Y$ form a pullback square relating $f':X'\to Y'$ and $f$, there is a Beck–Chevalley equality $v^*\exists_f=\exists_{f'}u^*$.

**Proof.** The image is the least subobject through which $U\to Y$ factors. Indeed, if $U\to Y$ factors through a monomorphism $V\hookrightarrow Y$, then $U\to V$ also coequalizes the parallel pair coequalized by the regular epimorphism in the image factorization. Hence $U\to V$ factors through the image. By the universal property of pullback, $U\to Y$ factors through $V$ exactly when $U\le f^*V$, so $\exists_f(U)\le V\Longleftrightarrow U\le f^*V$. Image factorizations are stable under pullback. Therefore the image of the pullback of $U\to Y$ along $v$ is both $v^*\exists_f(U)$ and $\exists_{f'}(u^*U)$. $\square$

Take $X=\{a,b,c\}$ and $Y=\{0,1\}$, and set $f(a)=f(b)=0$ and $f(c)=1$. For $U=\{a,b\}$, we get $\exists_f(U)=\{0\}$. In $\mathbf{Set}$ in general, $y\in\exists_f(U)$ if and only if $f^{-1}(y)\cap U$ is nonempty.

## 41.2 Cartesian closed semantics and intuitionistic propositional logic

**Definition 41.6.** Use the cartesian closed categories of Definition 9.6, with exponentials characterized by $-\times A\dashv(-)^A$.

**Definition 41.7.** The Heyting structure used here means that $\mathcal C$ has finite limits, each $\operatorname{Sub}(X)$ is a Heyting algebra, and pullback preserves the Heyting algebra operations. Interpreting universal quantification along arbitrary reindexing additionally requires right adjoints to pullback on subobject posets and the Beck–Chevalley condition.

**Proposition 41.8.** Under Definition 41.7, conjunction of predicates on $X$ is given by pullback. Implication $P\Rightarrow Q$ is given by the right adjoint to $(-)\wedge P$ and satisfies

$$
R\le(P\Rightarrow Q)\quad\Longleftrightarrow\quad R\wedge P\le Q
$$

where $P,Q,R$ are subobjects of $X$.

**Proof.** The meet in the subobject poset is the pullback of the monomorphisms $P,Q\hookrightarrow X$ over $X$. Heyting implication is, by definition, right adjoint to $(-)\wedge P$, hence the displayed equivalence. $\square$

In $\mathbf{Set}$, $\forall_f(U)=\{y\in Y\mid f^{-1}(y)\subseteq U\}$, since $f^*V\subseteq U$ says that the whole fiber over each point of $V$ lies in $U$. If $f^{-1}(y)=\varnothing$, then $y\in\forall_f(U)$.

**External Theorem 41.9.** An elementary topos is Barr-exact, each slice $\mathcal E/X$ is cartesian closed, and each $\operatorname{Sub}_{\mathcal E}(X)$ is a Heyting algebra. [McLarty, *Elementary Categories, Elementary Toposes*, image factorization in Chapter 16, Lemmas 16.17–16.18, Theorems 17.2 and 17.5, and the discussion after Exercise 17.12](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Textbooks/McLarty1992ElementaryCategoriesElementaryToposes.pdf).

## 41.3 Locally cartesian closed categories and dependent types

**Definition 41.10.** A category $\mathcal C$ is locally cartesian closed if $\mathcal C$ has finite limits and each slice $\mathcal C/X$ is cartesian closed.

**Definition 41.11.** For $f:X\to Y$, the substitution functor is pullback

$$
f^*:\mathcal C/Y\to\mathcal C/X.
$$

Its left adjoint, when it exists, is denoted $\Sigma_f$, and its right adjoint, when it exists, $\Pi_f$. In type-theoretic semantics, $\Sigma_f$ interprets dependent sum types and $\Pi_f$ interprets dependent function types.

**Proposition 41.12.** In any category with pullbacks, $f^*:\mathcal C/Y\to\mathcal C/X$ has a left adjoint $\Sigma_f$, with $\Sigma_f(U\to X)$ given by the composite $U\to X\xrightarrow fY$.

**Proof.** Given $p:U\to X$ and $q:V\to Y$, a slice morphism $\Sigma_f(p)\to q$ is a commutative triangle

$$
U\to V\to Y
$$

with composite $fp$. A morphism $p\to f^*q$ is a map from $U$ to the pullback $X\times_YV$ whose component to $X$ is $p$. By the universal property of the pullback this is equivalent to a map $U\to V$ with $q(U\to V)=fp$. Thus

$$
\operatorname{Hom}_{\mathcal C/Y}(\Sigma_f p,q)\cong
\operatorname{Hom}_{\mathcal C/X}(p,f^*q),
$$

naturally in $p,q$. $\square$

Use the same $f$ and $U$ as in §41.1. The fiber of $\Sigma_f(U\hookrightarrow X)$ over $0$ is $\{a,b\}$ and its fiber over $1$ is empty. In a general regular category, $\exists_f(U)$ is the image of $\Sigma_f(U\hookrightarrow X)$. Here the two witnesses over $0$ give the same truth value.

**Proposition 41.13.** If $\mathcal C$ is locally cartesian closed, each $f^*$ has a right adjoint $\Pi_f$.

**Proof.** Given $p:P\to X$, view $P$ and $X$ as objects of $\mathcal C/Y$ over $Y$ via $fp$ and $f$, respectively. Postcomposition with $p$ induces an arrow $p^X:P^X\to X^X$ of slice exponentials. Define

$$
\Pi_f(P)=P^X\times_{X^X}1_{\mathcal C/Y},
$$

where $1_{\mathcal C/Y}\to X^X$ corresponds to $\operatorname{id}_X$. A morphism from $Z\to Y$ into this pullback is exactly a map from $Z\times_YX$ to $P$ over $Y$ whose composite with $p$ equals $Z\times_YX\to X$. This is a morphism in $\mathcal C/X$ from $f^*Z$ to $P$. The bijection is natural in $Z$ and $p$, so $f^*\dashv\Pi_f$. $\square$

## 41.4 Comprehension categories

**Definition 41.14.** A comprehension category consists of a fibration $p:\mathcal T\to\mathcal C$ and a functor

$$
\chi:\mathcal T\to\mathcal C^{\to}
$$

with $\operatorname{cod}\chi=p$ and with $\chi$ sending cartesian arrows to pullback squares. Objects $\Gamma\in\mathcal C$ interpret contexts. Objects of the fiber $\mathcal T_\Gamma$ interpret types in $\Gamma$, and $\chi(A):\Gamma.A\to\Gamma$ interprets context extension.

**Definition 41.15.** For $A\in\mathcal T_\Gamma$, a term of $A$ is a section in $\mathcal C$

$$
s:\Gamma\to\Gamma.A
$$

satisfying $\chi(A)s=\operatorname{id}_\Gamma$.

**Proposition 41.16.** In a comprehension category, substitution along $f:\Delta\to\Gamma$ is given by cartesian lifting and is compatible with pullback of context extensions.

**Proof.** A cartesian lift in the fibration gives $f^*A\in\mathcal T_\Delta$ and the cartesian arrow $f^*A\to A$. By definition, the comprehension functor $\chi$ sends this to a pullback square

$$
\begin{array}{ccc}
\Delta.f^*A&\to&\Gamma.A\\
\downarrow&&\downarrow\\
\Delta&\xrightarrow f&\Gamma .
\end{array}
$$

For a term $s:\Gamma\to\Gamma.A$, the pullback property applied to $f$ and $sf$ gives the unique section $s[f]:\Delta\to\Delta.f^*A$. For $g:\Theta\to\Delta$, composition of cartesian lifts gives the canonical isomorphism $(fg)^*A\cong g^*f^*A$, under which the two substitutions agree. To interpret judgmental substitution equalities literally, choose reindexing data preserving identities and composites strictly. $\square$

## 41.5 Identity types and path objects

**Definition 41.17.** Let the base category have finite limits and a weak factorization system $(\mathcal L,\mathcal R)$. Use the maps in $\mathcal R$ as display maps. A path object for a display map $p:E\to B$ comes from factoring the relative diagonal

$$
E\xrightarrow{r}\operatorname{Id}_p(E)\xrightarrow{q}E\times_BE
$$

with $r\in\mathcal L$ and $q\in\mathcal R$. Reflexivity is given by $r$. Given a motive $d:D\to\operatorname{Id}_p(E)$ in $\mathcal R$ and a map $s:E\to D$ with $ds=r$, the lifting property gives $J:\operatorname{Id}_p(E)\to D$ satisfying $dJ=\operatorname{id}$ and $Jr=s$. The latter equality is the computation rule for the eliminator.

**External Theorem 41.18.** A weak factorization system on a finitely complete category, with a functorial choice of path objects in each slice for right-class maps, stable under base change, supplies a model of intensional Martin-Löf identity types. For a particular strict syntax one must specify the coherence data, including the choice of eliminators under substitution. [Awodey–Warren, Theorem 3.1 and §4](https://www.contrib.andrew.cmu.edu/~awodey/preprints/homotopy.pdf).

**Proposition 41.19.** In groupoid semantics, the identity type of two objects is given by their set of isomorphisms.

**Proof.** Take the arrow groupoid $G^{[1]}$, whose objects are arrows in $G$ and whose maps are commutative squares. The functor $G\to G^{[1]}$ takes $x$ to $\operatorname{id}_x$. A square between identity arrows is determined by one side, and each $u:x\to y$ is isomorphic via $(\operatorname{id}_x,u)$ to $\operatorname{id}_x$. Thus this functor is an equivalence. The endpoint functor $G^{[1]}\to G\times G$ is an isofibration, since the arrow $u$ lifts along the endpoint isomorphisms $(a:x\to x',b:y\to y')$ to $bua^{-1}:x'\to y'$. For fixed endpoints the fiber is the discrete groupoid on $\operatorname{Iso}_G(x,y)$, which gives the identity type. $\square$

## 41.6 Univalence and $\infty$-topos semantics

**Definition 41.20.** In homotopy semantics, a universe is a fibration $p:\mathcal U_\bullet\to\mathcal U$ whose pullbacks classify a class of small types. It is univalent if, for any $A,B:\Gamma\to\mathcal U$, the canonical map induced by transport along paths

$$
\operatorname{idtoequiv}:\operatorname{Id}_{\mathcal U}(A,B)\longrightarrow\operatorname{Equiv}_\Gamma(A,B)
$$

is an equivalence.

**External Theorem 41.21.** Let $\kappa$ be strongly inaccessible. The Kan simplicial set model has a univalent universe classifying Kan fibrations with fibers of cardinality less than $\kappa$ in each degree. In an $\infty$-topos, for all sufficiently large regular cardinals $\lambda$, there is an object classifier for relatively $\lambda$-compact maps. Representability identifies the mapping space into the classifying object with the space of those maps and their equivalences, giving univalence. [Kapulkin–Lumsdaine, §2.1 and Theorem 3.4.1](https://ems.press/content/serial-article-files/32555), [Lurie, *Higher Topos Theory*, Definition 6.1.6.1 and Theorem 6.1.6.8](https://www.math.ias.edu/~lurie/papers/HTT.pdf).

**Proposition 41.22.** Univalence turns an equivalence of types into an identity path, allowing dependent transport along the path.

**Proof.** Let $e:A\simeq B$ be an equivalence of types in a single universe. Univalence gives an equivalence

$$
\operatorname{Id}_{\mathcal U}(A,B)\simeq \operatorname{Equiv}(A,B),
$$

so $e$ corresponds to a path $p:A=B$. The type-theoretic elimination rule transports any construction depending on the universe element along this identity path. In particular, structure depending on $A$ transports along $p$ to structure on $B$. This is transport along propositional or path equality, while the expressions $A$ and $B$ need not be judgmentally equal. $\square$

## 41.7 Geometric logic and inverse image

**Definition 41.23.** Geometric formulas are built from atomic formulas, including equations, by finite conjunctions, small disjunctions, and existential quantification. The empty conjunction is $\top$ and the empty disjunction is $\bot$. The axioms of a geometric theory are sequents $\varphi\vdash_{\vec x}\psi$ in finite contexts, where $\varphi,\psi$ are geometric formulas.

**Proposition 41.24.** The inverse image $f^*$ of a geometric morphism $f:\mathcal E\to\mathcal F$ preserves the interpretation of geometric logic.

**Proof.** The functor $f^*$ preserves finite limits and hence context products, equalizers for equations, and pullbacks for finite conjunction and substitution. It preserves monomorphisms and, as a left adjoint, preserves coequalizers, so it preserves images given by regular epimorphism–monomorphism factorizations. Existential quantification is the image along a projection, and a small disjunction is the image of the map from the coproduct of subobjects into the context. Induction on formulas gives compatibility for the interpreting subobjects. A sequent asserts factorization of one subobject through another, and $f^*$ preserves that factorization. $\square$

## 41.8 Contexts, fibers, and identity types

Chapter 44 uses geometric sequents to specify covers in syntactic categories. Chapter 45 writes relational composition as conjunction followed by existential quantification of the middle variable, which directly uses the pullback compatibility of images in Proposition 41.5.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-41)

<div data-mb-exercise="ct-41-1">

**Exercise 41.1.** Define the subobject poset $\operatorname{Sub}_{\mathcal C}(X)$.

</div>

<div data-mb-exercise="ct-41-2">

**Exercise 41.2.** Prove that the subobject assignment is contravariant in morphisms.

</div>

<div data-mb-exercise="ct-41-3">

**Exercise 41.3.** Define a regular category.

</div>

<div data-mb-exercise="ct-41-4">

**Exercise 41.4.** Let $\pi:\{0,1\}\times\{a,b\}\to\{0,1\}$ be the projection and take the subobject $S=\{(0,a),(0,b),(1,b)\}$. Compute $\exists_\pi(S)$ and $\forall_\pi(S)$, and give the sizes of the fibers of $\Sigma_\pi(S\hookrightarrow\{0,1\}\times\{a,b\})$ over $0$ and $1$.

</div>

<div data-mb-exercise="ct-41-5">

**Exercise 41.5.** Define a cartesian closed category.

</div>

<div data-mb-exercise="ct-41-6">

**Exercise 41.6.** Explain the adjoint characterization of Heyting implication.

</div>

<div data-mb-exercise="ct-41-7">

**Exercise 41.7.** Define a locally cartesian closed category.

</div>

<div data-mb-exercise="ct-41-8">

**Exercise 41.8.** Prove $\Sigma_f\dashv f^*$.

</div>

<div data-mb-exercise="ct-41-9">

**Exercise 41.9.** Explain how $\Pi_f$ interprets dependent function types.

</div>

<div data-mb-exercise="ct-41-10">

**Exercise 41.10.** Define a comprehension category.

</div>

<div data-mb-exercise="ct-41-11">

**Exercise 41.11.** Explain why a term is a section of a context extension.

</div>

<div data-mb-exercise="ct-41-12">

**Exercise 41.12.** Interpret identity types using groupoids.

</div>

<div data-mb-exercise="ct-41-13">

**Exercise 41.13.** Define a univalent universe.

</div>

<div data-mb-exercise="ct-41-14">

**Exercise 41.14.** Prove that the inverse image of a geometric morphism preserves the interpretation of geometric logic.

</div>
