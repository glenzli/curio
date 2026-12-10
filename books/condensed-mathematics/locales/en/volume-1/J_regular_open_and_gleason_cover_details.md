# Appendix J — Regular Open Algebras and Gleason Covers

## J.0 Purpose

Appendix D describes how the regular open subsets of a compact Hausdorff space $X$ form a complete Boolean algebra and how

$$
E_X=\operatorname{Stone}(\operatorname{RO}(X))
$$

gives an extremally disconnected compact Hausdorff space with a surjection

$$
p:E_X\to X.
$$

The key is that each nonempty basic Stone open set contains an entire fiber. We use this to prove irreducibility of $p$, then use projectivity from Appendix O to prove uniqueness of the cover.

## J.1 Regular open subsets

Let $X$ be a topological space. An open subset $U\subset X$ is regular open if

$$
U=\operatorname{int}\overline U.
$$

Denote the set of regular open subsets by $\operatorname{RO}(X)$.

**Lemma J.1.** If $U,V\in\operatorname{RO}(X)$, then

$$
U\wedge V=U\cap V,
$$

$$
\neg U=\operatorname{int}(X\setminus U),
$$

$$
U\vee V=\operatorname{int}\overline{U\cup V}
$$

also belongs to $\operatorname{RO}(X)$.

**Proof.** For every open $W$, the set $\operatorname{int}\overline W$ is regular open because

$$
\operatorname{int}\overline{\operatorname{int}\overline W}
=
\operatorname{int}\overline W.
$$

This makes $U\vee V$ regular open.

For intersections, let $U,V$ be regular open, so $U\cap V$ is open. We must prove

$$
\operatorname{int}\overline{U\cap V}=U\cap V.
$$

Inclusion $U\cap V\subset\operatorname{int}\overline{U\cap V}$ holds for open sets. In the reverse direction,

$$
\overline{U\cap V}\subset \overline U
$$

gives

$$
\operatorname{int}\overline{U\cap V}\subset\operatorname{int}\overline U=U.
$$

Similarly,

$$
\operatorname{int}\overline{U\cap V}\subset V.
$$

Hence

$$
\operatorname{int}\overline{U\cap V}\subset U\cap V.
$$

so the intersection remains regular open.

For complements, put $W=\operatorname{int}(X\setminus U)$. It is open and

$$
\operatorname{int}\overline W
\subset
\operatorname{int}(X\setminus U)
=W,
$$

because $\overline W\subset X\setminus U$. The reverse inclusion holds for every open set. $\square$

**Lemma J.2.** For every topological space $X$, the set $\operatorname{RO}(X)$ under these operations is a complete Boolean algebra. The supremum of any family $(U_i)$ is

$$
\bigvee_i U_i
=
\operatorname{int}\overline{\bigcup_iU_i}.
$$

**Proof.** The regularization $r(W)=\operatorname{int}\overline W$ of an open set preserves finite intersections. Indeed, monotonicity gives $r(U\cap V)\subseteq r(U)\cap r(V)$. Put $O=r(U)\cap r(V)$. The sets $U\cap O$ and $V\cap O$ are dense open subsets of $O$, so their intersection is dense in $O$. The open set $O$ is therefore contained in $\operatorname{int}\overline{U\cap V}$, giving the reverse inclusion.

For regular open sets, intersection is the finite infimum and $r(\bigcup_i U_i)$ is the supremum. The supremum contains every $U_i$, and any regular open upper bound $W$ satisfies $r(\bigcup_i U_i)\subseteq r(W)=W$. Thus the finite lattice operations are commutative and associative and obey absorption. Distributivity follows from

$$
U\cap r(V\cup W)=r\!\left((U\cap V)\cup(U\cap W)\right)
$$

The complement satisfies

$$
U\cap\neg U=\varnothing
$$

and

$$
U\vee\neg U
=
\operatorname{int}\overline{U\cup\operatorname{int}(X\setminus U)}
=X,
$$

since every open set disjoint from $U$ lies in $\operatorname{int}(X\setminus U)$. Double complement returns $r(U)=U$. Arbitrary infima follow by complementing the suprema of complements. $\square$

## J.2 The map from the Stone space to $X$

Now let $X$ be compact Hausdorff and put

$$
B=\operatorname{RO}(X),
\qquad
E_X=\operatorname{Stone}(B).
$$

Points $\mathfrak u\in E_X$ can be identified with ultrafilters on $B$. For $U\in B$, the corresponding basic Stone clopen is

$$
\widehat U=\{\mathfrak u\mid U\in\mathfrak u\}.
$$

**Lemma J.3.** For every $\mathfrak u\in E_X$, the family of closed sets

$$
\{\overline U\mid U\in\mathfrak u\}
$$

has the finite intersection property and hence has nonempty intersection.

**Proof.** If $U_1,\ldots,U_n\in\mathfrak u$, then

$$
U_1\wedge\cdots\wedge U_n
=
U_1\cap\cdots\cap U_n
\in\mathfrak u.
$$

A filter omits $0=\varnothing$, so this intersection is nonempty. The intersection of the closures is therefore also nonempty. By compactness the intersection of the whole family of closed sets is nonempty. $\square$

**Lemma J.4.** This intersection contains exactly one point.

**Proof.** Suppose $x\ne y$ both lie in

$$
\bigcap_{U\in\mathfrak u}\overline U.
$$

Using normality of compact Hausdorff spaces, take an open set $O$ with

$$
x\in O,\qquad y\notin\overline O.
$$

Put

$$
V=\operatorname{int}\overline O.
$$

Then $V\in\operatorname{RO}(X)$, $x\in V$, and $O$ can be chosen small enough for $y\notin\overline V$. Since $\mathfrak u$ is an ultrafilter, it contains $V$ or $\neg V$.

If $V\in\mathfrak u$, then $y\in\overline V$, a contradiction. If $\neg V\in\mathfrak u$, then $x\in\overline{\neg V}$. But

$$
\overline{\neg V}
=
X\setminus V
$$

holds for regular open $V$, contradicting $x\in V$. The intersection has at most one point. Lemma J.3 supplies a point, proving uniqueness. $\square$

**Definition J.5.** Define the map

$$
p:E_X\to X
$$

by

$$
\{p(\mathfrak u)\}
=
\bigcap_{U\in\mathfrak u}\overline U
$$

using the uniqueness of this point.

## J.3 Continuity and surjectivity

**Proposition J.6.** The map $p:E_X\to X$ is continuous.

**Proof.** Let $O\subset X$ be open. To show $p^{-1}(O)$ open, take $\mathfrak u\in p^{-1}(O)$ and put $x=p(\mathfrak u)\in O$. Normality gives an open set $W$ with

$$
x\in W,\qquad \overline W\subset O.
$$

Put

$$
V=\operatorname{int}\overline W.
$$

Then $V\in\operatorname{RO}(X)$, $x\in V$, and $\overline V\subset O$. If $V\notin\mathfrak u$, then $\neg V\in\mathfrak u$, giving

$$
x=p(\mathfrak u)\in\overline{\neg V}=X\setminus V,
$$

contrary to $x\in V$. Thus $V\in\mathfrak u$, so $\mathfrak u\in\widehat V$.

If $\mathfrak v\in\widehat V$, then $p(\mathfrak v)\in\overline V\subset O$. Hence

$$
\mathfrak u\in \widehat V\subset p^{-1}(O).
$$

Every point has such a basic Stone neighborhood, so $p^{-1}(O)$ is open. $\square$

**Proposition J.7.** The map $p:E_X\to X$ is surjective.

**Proof.** Fix $x\in X$ and let

$$
\mathcal F_x=\{U\in\operatorname{RO}(X)\mid x\in U\}.
$$

This is a proper filter. We have $X\in\mathcal F_x$, $\varnothing\notin\mathcal F_x$, and finite intersections still contain $x$. Extend $\mathcal F_x$ to an ultrafilter $\mathfrak u_x$. For any $U\in\mathfrak u_x$, if $x\notin\overline U$, there is a regular open neighborhood $V$ such that

$$
x\in V,\qquad V\cap U=\varnothing.
$$

Then $V\in\mathcal F_x\subset\mathfrak u_x$. This contradicts $U,V\in\mathfrak u_x$ with empty intersection. Hence $x\in\overline U$ for all $U\in\mathfrak u_x$, so

$$
x\in\bigcap_{U\in\mathfrak u_x}\overline U.
$$

By Definition J.5, $p(\mathfrak u_x)=x$. Thus $p$ is surjective. $\square$

## J.4 Extremal disconnectedness and irreducibility

**Proposition J.8.** The space $E_X$ is extremally disconnected compact Hausdorff.

**Proof.** The algebra $B=\operatorname{RO}(X)$ is a complete Boolean algebra. Proposition D.8 proves that its Stone space is extremally disconnected. A Stone space is compact Hausdorff, giving the result. $\square$

**Theorem J.9 (Gleason covers).** For every compact Hausdorff space $X$, the space

$$
E_X=\operatorname{Stone}(\operatorname{RO}(X))
$$

is extremally disconnected compact Hausdorff. The construction above gives an irreducible continuous surjection

$$
p:E_X\to X.
$$

Irreducibility here means that the image under $p$ of every proper closed subset of $E_X$ is proper in $X$.

**Proof.** Extremal disconnectedness, continuity, and surjectivity follow from J.8, J.6, and J.7, respectively. For any $U\in\operatorname{RO}(X)$, we have $p^{-1}(U)\subseteq\widehat U$. An ultrafilter omitting $U$ contains $\neg U$, so its point lies in $\overline{\neg U}=X\setminus U$.

Given a proper closed subset $F\subsetneq E_X$, choose a nonempty basic Stone open $\widehat U$ in its complement. Because $U$ is nonempty, take any $x\in U$. Its entire fiber $p^{-1}(x)$ lies in $\widehat U$, hence $x\notin p(F)$. $\square$

## J.5 Uniqueness of the projective cover

**Proposition J.10.** If $p:P\to X$ and $q:Q\to X$ are irreducible surjections between compact Hausdorff spaces and $P,Q$ are extremally disconnected, then there is a unique homeomorphism $h:P\to Q$ over $X$.

**Proof.** [Theorem O.6 of Appendix O](O_gleason_projectivity_modules.md) gives a map $h:P\to Q$ over $X$ by projectivity of $P$. Its image is closed and maps onto $X$, so irreducibility of $q$ makes $h$ surjective. Use projectivity of $Q$ to choose a section of $h$. Its image is again closed and maps onto $X$. Irreducibility of $p$ makes the section surjective onto $P$, hence it is the inverse of $h$.

If two homeomorphisms over $X$ differ at a point, choose disjoint open neighborhoods of the two values. Pull them back along the respective maps and intersect to obtain a nonempty open set $W$ of $P$. By irreducibility of $p$, a whole fiber lies in $W$. Both homeomorphisms take that fiber onto the same whole fiber of $Q$, which would then lie in two disjoint open sets. This is impossible, proving uniqueness. $\square$

[Stacks Project, extremally disconnected projective covers](https://stacks.math.columbia.edu/tag/090D)

## Exercises

**Exercise J.1.** Prove that $\overline{\neg V}=X\setminus V$ for regular open $V$.

**Exercise J.2.** In Proposition J.6, explain how to use normality in a compact Hausdorff space to choose $W$ with $\overline{\operatorname{int}\overline W}\subset O$.

**Exercise J.3.** For finite discrete $X$, compute $\operatorname{RO}(X)$, $E_X$, and $p:E_X\to X$.

**Exercise J.4.** Let $X$ be nonempty. Check that the surjection $E_X\sqcup E_X\to X$ induced by two copies of $p:E_X\to X$ still has an extremally disconnected source, and find a proper closed subset mapping onto $X$.
