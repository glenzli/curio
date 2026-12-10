# Chapter 52 — Polynomial Functors, Species, Analytic Functors, and W-Types

The two coordinates of an ordered pair are fixed, so compatible projections determine a unique pairing. After forgetting the order, the same projections can give two pairings. A pullback detects this difference and explains the uses of orbit sets for set-valued species and groupoid quotients retaining the symmetric group action. Sets of positions also describe the subtrees attached to each node and lead to the question of when this description gives a W-type.

## 52.1 Polynomial functors

**Definition 52.1.** In a category with pullbacks, dependent sums, and dependent products, a diagram

$$
I\xleftarrow{s}E\xrightarrow{p}B\xrightarrow{t}J
$$

defines the polynomial functor

$$
P:\mathcal C_{/I}\to\mathcal C_{/J}
$$

as the composite

$$
P=\Sigma_t\Pi_p s^*.
$$

**Proposition 52.2.** In $\mathbf{Set}$, if $I=J=1$, then

$$
P(X)=\sum_{b\in B}X^{E_b}
$$

where $E_b=p^{-1}(b)$.

**Proof.** Over the terminal slice, $s^*$ leaves the set $X$ unchanged. The dependent product $\Pi_p$ over the fiber $E_b$ gives $X^{E_b}$. The dependent sum $\Sigma_t$ along $B\to1$ is the disjoint union over all $b\in B$, giving the formula. $\square$

## 52.2 Containers

**Definition 52.3.** A container in sets consists of a set $B$ of shapes and a position map $E\to B$. Its extension is

$$
X\mapsto\sum_{b\in B}X^{E_b}.
$$

**Proposition 52.4.** The extension of a unary container in sets gives a polynomial functor of type $1\leftarrow E\to B\to1$. A natural transformation between two such extensions is equivalent to a shape map $g:B\to B'$ and backward position maps $h_b:E'_{g(b)}\to E_b$ on each fiber.

**Proof.** The middle map $E\to B$ is exactly the shape and position data. Proposition 52.2 gives the extension formula. For a natural transformation $\eta$, consider $(b,\operatorname{id}_{E_b})$ at $X=E_b$. Its image consists of a shape $g(b)$ and a labeling $h_b:E'_{g(b)}\to E_b$. For any $x:E_b\to X$, naturality along $x$ requires $\eta_X(b,x)=(g(b),x\circ h_b)$. Conversely, this formula defines a natural transformation and respects composition. Thus containers with these shape and position maps are equivalent to polynomial functors with natural transformations as arrows. $\square$

## 52.3 Species

**Definition 52.5.** A species is a functor

$$
F:\mathbf{FinBij}\to\mathbf{Set},
$$

where $\mathbf{FinBij}$ is the groupoid of finite sets and bijections.

**Definition 52.6.** The analytic functor of a species $F$ is

$$
\widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
$$

Here $F[n]$ is the value of $F$ on the standard $n$-element set, and $\times_{\Sigma_n}$ denotes orbits under simultaneous renumbering of structures and labels. Groupoid- and space-valued versions use the homotopy quotient. A set-valued $F$ can also be treated as a discrete groupoid before taking this quotient.

$$
\widehat F(X)\simeq
\coprod_{n\ge0}\bigl(F[n]\times X^n\bigr)_{h\Sigma_n}.
$$

For example, a species with one structure only in arity $2$ gives a singleton orbit set at $X=1$. The groupoid version is $B\Sigma_2$. The transposition fixes the unique labeled structure, giving a nontrivial automorphism of that object.

**Proposition 52.7.** If $F[n]=1$ for all $n$, then $\widehat F(X)$ is the finite multiset functor.

**Proof.** The formula becomes

$$
\widehat F(X)=\sum_{n\ge0}X^n/\Sigma_n.
$$

The set $X^n/\Sigma_n$ consists of unordered lists of length $n$ with repetitions allowed, or $n$-element multisets. Taking the disjoint union over $n$ gives the finite multisets. $\square$

## 52.4 Analytic functors and symmetric group actions

**Proposition 52.8.** Taking the quotient $\times_{\Sigma_n}$ in an analytic functor forgets the numbering of the positions.

**Proof.** The set $F[n]$ describes structures on the standard $n$-element set. Elements of $X^n$ give $X$-labels to $n$ positions. The symmetric group $\Sigma_n$ simultaneously permutes the numbering of the structure and the label positions. The orbits identify differences caused by numbering, leaving $F$-structures on unnumbered finite sets with their $X$-labels. $\square$

**A pullback for unordered pairs.** Let $Q(X)=X^2/\Sigma_2$ be the functor of unordered pairs with repetition. Take $D=\{0,1\}$ and consider the comparison for $D\to1\leftarrow D$

$$
Q(D\times D)\longrightarrow Q(D)\times_{Q(1)}Q(D).
$$

The elements $[(0,0),(1,1)]$ and $[(0,1),(1,0)]$ on the left differ, but both coordinate projections give $[0,1]$ in each case, so the comparison is not injective. For a general $X\to Z\leftarrow Y$, suppose the unordered pairs agree after mapping to $Z$. Choose representatives and permute one so the $Z$ labels match coordinatewise. This gives a pairing in $X\times_ZY$. Thus the comparison is always surjective, which is preservation of weak pullbacks. For the groupoid and homotopy pullback versions, see [Kock, *Data types with symmetries and polynomial functors over groupoids*, §§1.2 and 3.7](https://arxiv.org/abs/1210.0828).

## 52.5 W-types

**Definition 52.9.** For a polynomial endofunctor $P:\mathcal C\to\mathcal C$, a $P$-algebra is an object $A$ with a structure map $\alpha:P(A)\to A$. A homomorphism $f:(A,\alpha)\to(B,\beta)$ satisfies $f\alpha=\beta P(f)$. The W-type of $P$ is the initial object of this algebra category

$$
\alpha:P(W)\to W.
$$

**Theorem 52.10.** Suppose $\mathcal C$ has small colimits and $P:\mathcal C\to\mathcal C$ preserves $\kappa$-filtered colimits for a small infinite regular cardinal $\kappa$. Then $P$ has an initial algebra. In particular, an accessible polynomial endofunctor on a locally presentable category has a W-type.

**Proof.** Start the initial chain at the initial object $X_0=0$. Set $X_{\alpha+1}=P X_\alpha$, and for limit ordinals $\lambda\le\kappa$ set $X_\lambda=\operatorname{colim}_{\alpha<\lambda}X_\alpha$. Write $i_{\alpha,\beta}:X_\alpha\to X_\beta$ for the chain maps and $w_\alpha$ for the successive maps. The first map comes from initiality, and at successors take $w_{\alpha+1}=P(w_\alpha)$. At a limit, the maps $P(i_{\alpha,\lambda})w_\alpha$ form a compatible cocone to $P X_\lambda$ inducing $w_\lambda$. The construction preserves $w_\beta i_{\alpha,\beta}=P(i_{\alpha,\beta})w_\alpha$ by functoriality at successors and by the defining cocone at limits. Therefore, for $\alpha<\beta$,

$$
i_{\alpha+1,\beta+1}
=w_\beta i_{\alpha+1,\beta}
=P(i_{\alpha+1,\beta})P(w_\alpha)
=P(i_{\alpha,\beta}),
$$

This uses $w_\beta i_{\alpha+1,\beta}=P(i_{\alpha+1,\beta})w_{\alpha+1}$, $w_{\alpha+1}=P(w_\alpha)$, and composition in the chain. It identifies the diagram after applying $P$ with the successor subdiagram of the original chain.

Regularity of the ordinal $\kappa$ gives a common upper bound for fewer than $\kappa$ indices, so the first $\kappa$ stages form a $\kappa$-filtered diagram. The functor $P$ preserves its colimit, giving

$$
P X_\kappa\cong \operatorname{colim}_{\alpha<\kappa}X_{\alpha+1}\cong X_\kappa.
$$

The second isomorphism uses cofinality of the successor indices. Write $\theta:P X_\kappa\to X_\kappa$ for the composite, so $\theta P(i_\alpha)=i_{\alpha+1}$.

For an algebra $\beta:P B\to B$, start with the unique map $X_0\to B$ and set $h_{\alpha+1}=\beta P(h_\alpha)$. At limits use the colimit to define $h_\lambda$. Initiality of $X_0$ gives compatibility with the first chain map. Applying $P$ and postcomposing with $\beta$ preserve this compatibility at successors, and the cocone property gives it at limits. The resulting $h:X_\kappa\to B$ satisfies $h\theta=\beta P(h)$, since after precomposition with any $P(i_\alpha)$ both sides equal $h_{\alpha+1}$. Conversely, any algebra map is unique on $X_0$, determined by the algebra equation at successors, and determined by colimits at limits. Hence it must be $h$. $\square$

**Example 52.A (Binary trees with ordered children).** In sets take $P(X)=1\sqcup X^2$. The first four stages of the initial chain have sizes $0,1,2,5$. Each step retains a single leaf and uses two trees from the previous stage as left and right children. The first map is the empty inclusion, and later maps apply the preceding inclusion at each position. Thus $X_n$ consists of trees of height less than $n$, with a leaf of height $0$. The functor $P$ preserves filtered colimits, so $\kappa=\omega$ gives all finite binary trees. An algebra homomorphism starts with the value of the leaf and recursively applies the given binary operation at each node.

Finite sets show the role of the colimit hypothesis. If $(W,\theta)$ is an initial $P$-algebra, there is a unique algebra morphism $u:(W,\theta)\to(PW,P\theta)$. The structure map $\theta$ is an algebra morphism in the other direction. Initiality gives $\theta u=\operatorname{id}_W$ and the algebra equation gives $u\theta=P(\theta u)=\operatorname{id}_{PW}$. If $P(X)=1\sqcup X$, no finite set satisfies $W\cong1\sqcup W$. Thus this polynomial's W-type does not exist in finite sets, even though finite sets form an elementary topos.

**Proposition 52.11.** In a category with a terminal object and binary coproducts, the initial algebra for $1+(-)$ is a natural numbers object with zero and successor.

**Proof.** A $P$-algebra is an object $A$ with a map $1+A\to A$, equivalently a point $z:1\to A$ and a successor $s:A\to A$. Initiality among $P$-algebras is exactly initiality among pointed objects with an endomorphism, the universal property of a natural numbers object. $\square$

## 52.6 Polynomial monads and operads

**Definition 52.12.** A polynomial monad is a polynomial functor $P$ with the monad structure

$$
\eta:\operatorname{id}\to P,\qquad \mu:P^2\to P
$$

whose unit and multiplication are cartesian natural transformations compatible with polynomial strength. Cartesian means that every naturality square is a pullback. See [Gambino–Kock, *Polynomial functors and polynomial monads*, §4.1](https://arxiv.org/abs/0906.4931).

**External Theorem 52.13.** A nonsymmetric colored operad with finite ordered inputs gives a polynomial monad on the slice $\mathbf{Set}_{/I}$ over its color set $I$. The set $B$ consists of operations, $E$ of operations with a marked input position, $s$ reads the input color, and $t$ the output color. Identities give the unit, and operadic substitution gives multiplication. In each substitution, the input positions are the ordered concatenation of the inner input positions. See [Gambino–Kock, §§5.15–5.18](https://arxiv.org/abs/0906.4931) and [Kock, §1.2](https://arxiv.org/abs/1210.0828). Symmetric groups can introduce the orbit behavior computed after Proposition 52.8. In sets, analytic functors with symmetric group quotients need not satisfy Proposition 52.15.

**Proposition 52.14.** The list functor $X\mapsto\sum_{n\ge0}X^n$ is a monad with singleton lists as unit and concatenation as multiplication.

**Proof.** Replacing each item by a singleton list and then concatenating recovers the list. Wrapping the entire list in an outer singleton and then concatenating also recovers it. These are the unit laws. For three nested layers of lists, flattening either layer first reads the same items in order, giving associativity. The functor also takes account of the empty list. $\square$

**Proposition 52.15.** A unary polynomial functor in sets

$$
P(X)=\sum_{b\in B}X^{E_b}
$$

preserves pullbacks.

**Proof.** For a pullback $X\times_ZY$ there is a natural bijection

$$
(X\times_ZY)^{E_b}\cong X^{E_b}\times_{Z^{E_b}}Y^{E_b}
$$

for each $b\in B$. Thus

$$
P(X\times_ZY)
\cong
\sum_{b\in B}\bigl(X^{E_b}\times_{Z^{E_b}}Y^{E_b}\bigr).
$$

On the other hand, an element of $P(X)\times_{P(Z)}P(Y)$ must have matching shape $b$, since $P(Z)$ is a disjoint union indexed by $b\in B$. At fixed $b$ its component is precisely $X^{E_b}\times_{Z^{E_b}}Y^{E_b}$. Hence the two expressions are naturally isomorphic. $\square$

## 52.7 Combinatorial structures and recursive types

The pullback in Proposition 52.15 pairs entries position by position within one shape. For unordered pairs, renumbering makes the projections compatible but loses uniqueness of the pairing. Retaining the action groupoid of Definition 52.6 keeps track of the symmetries as well.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-52)

<div data-mb-exercise="ct-52-1">

**Exercise 52.1.** Define a polynomial functor $P=\Sigma_t\Pi_ps^*$.

</div>

<div data-mb-exercise="ct-52-2">

**Exercise 52.2.** Derive $P(X)=\sum_{b\in B}X^{E_b}$ in sets.

</div>

<div data-mb-exercise="ct-52-3">

**Exercise 52.3.** Define a container.

</div>

<div data-mb-exercise="ct-52-4">

**Exercise 52.4.** Prove that extending a container gives a unary polynomial functor. Explain how a natural transformation of extensions determines its shape map and backward position maps.

</div>

<div data-mb-exercise="ct-52-5">

**Exercise 52.5.** Define a species.

</div>

<div data-mb-exercise="ct-52-6">

**Exercise 52.6.** Write the analytic functor formula.

</div>

<div data-mb-exercise="ct-52-7">

**Exercise 52.7.** Prove that the constant species gives the finite multiset functor.

</div>

<div data-mb-exercise="ct-52-8">

**Exercise 52.8.** Explain what the $\Sigma_n$-quotient does.

</div>

<div data-mb-exercise="ct-52-9">

**Exercise 52.9.** Define a W-type. For the set functor $P(X)=1\sqcup X^3$, compute the first four sizes in the initial chain starting with the empty set. Describe the colimit and explain how to construct its unique homomorphism to a given algebra.

</div>

<div data-mb-exercise="ct-52-10">

**Exercise 52.10.** Prove that a natural numbers object is the W-type of $1+X$.

</div>

<div data-mb-exercise="ct-52-11">

**Exercise 52.11.** Define a polynomial monad.

</div>

<div data-mb-exercise="ct-52-12">

**Exercise 52.12.** Prove that the list functor is a monad.

</div>

<div data-mb-exercise="ct-52-13">

**Exercise 52.13.** Prove that unary polynomial functors in sets preserve pullbacks. For $D=\{0,1\}$ and the unordered pair functor $Q$, calculate the size of each fiber of $Q(D\times D)\to Q(D)\times Q(D)$.

</div>
