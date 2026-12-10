# Appendix B — The Simplex Category and Details of the Nerve

The face and degeneracy generators give a way to compute order-preserving maps in $\Delta$. This appendix gives the canonical factorization and then determines how inner horn data fix the long edges in the nerve of an ordinary category.

## B.1 Generators

**Definition B.1.** Write $[n]=\{0,\ldots,n\}$ and read the composite $gf$ as first $f$, then $g$. For $n\ge 1$ and $0\le i\le n$, the face map

$$
\delta^i:[n-1]\to[n]
$$

is the order-preserving injection omitting $i$. For $n\ge 0$ and $0\le i\le n$, the degeneracy map

$$
\sigma^i:[n+1]\to[n]
$$

is the order-preserving surjection sending both $i$ and $i+1$ to $i$.

**Proposition B.2.** Every order-preserving map in $\Delta$ has a unique canonical factorization

$$
\delta^{a_r}\cdots\delta^{a_1}\sigma^{b_1}\cdots\sigma^{b_s},
\qquad a_1<\cdots<a_r,\quad b_1<\cdots<b_s.
$$

Either string of face or degeneracy maps can be empty.

**Proof.** Let $\alpha:[m]\to[n]$ be order-preserving and put $\operatorname{im}(\alpha)=\{r_0<\cdots<r_p\}$. There is a unique order-preserving surjection

$$
q:[m]\to[p]
$$

such that $\alpha(i)=r_{q(i)}$, and a unique order-preserving injection

$$
i:[p]\to[n],\qquad a\mapsto r_a
$$

such that $\alpha=i q$. Let $a_1<\cdots<a_r$ be the omitted elements of the target. Composing the face maps from right to left inserts a missing index greater than all the ones previously inserted at each step. Thus $\delta^{a_r}\cdots\delta^{a_1}$ omits precisely these elements. Let $b_1<\cdots<b_s$ be the positions satisfying $q(b_k)=q(b_k+1)$. Composing from right to left merges adjacent pairs at the largest indices first and leaves lower indices unchanged. Thus $\sigma^{b_1}\cdots\sigma^{b_s}$ identifies precisely the specified adjacent pairs. An order-preserving injection is determined by its image and an order-preserving surjection by the adjacent pairs it identifies. This proves uniqueness of both strings. $\square$

## B.2 Simplicial Identities

**Proposition B.3.** For all indices for which the indicated composites are defined, the face and degeneracy maps satisfy

$$
\delta^j\delta^i=\delta^i\delta^{j-1}\qquad (i<j),
$$

$$
\sigma^j\sigma^i=\sigma^i\sigma^{j+1}\qquad (i\le j),
$$

together with

$$
\sigma^j\delta^i=
\begin{cases}
\delta^i\sigma^{j-1},& i<j,\\
\operatorname{id},& i=j\text{ or }i=j+1,\\
\delta^{i-1}\sigma^j,& i>j+1.
\end{cases}
$$

**Proof.** Both sides of the first formula are order-preserving injections omitting exactly $i,j$. Both sides of the second formula are order-preserving surjections that merge the two adjacent pairs in the source indexed by $i$ and $j+1$. If the pairs share an element, all three elements merge into a single point.

In the mixed formula, first omit position $i$, then merge the original positions $j,j+1$. If $i<j$, the positions to merge in the shortened list are $j-1,j$, and the resulting image omits position $i$. If $i=j$ or $i=j+1$, the omitted element belongs to the merged pair and the result is an order-preserving bijection. If $i>j+1$, the merged positions remain $j,j+1$ and the image omits position $i-1$. These data determine the right-hand maps in the three cases. $\square$

## B.3 Unique Inner Horn Fillers for the Nerve

**Theorem B.4.** For an ordinary category $\mathcal C$, every inner horn $\Lambda_i^n\to N(\mathcal C)$ in $N(\mathcal C)$ has a unique filler $\Delta^n\to N(\mathcal C)$.

**Proof.** An $n$-simplex $\Delta^n\to N(\mathcal C)$ is equivalent to a functor $[n]\to\mathcal C$. This in turn amounts to objects $X_0,\dots,X_n$ and morphisms $f_{ab}:X_a\to X_b$ for $0\le a\le b\le n$ satisfying

$$
f_{aa}=\operatorname{id}_{X_a},\qquad
f_{bc}\circ f_{ab}=f_{ac}.
$$

An inner horn $\Lambda_i^n\to N(\mathcal C)$ gives these data on every $(n-1)$-face except the $i$th face. In particular, it contains all consecutive edges $f_{a,a+1}$. Define the long edges to be the composites

$$
f_{ab}=f_{b-1,b}\circ\cdots\circ f_{a,a+1}.
$$

Associativity of ordinary composition ensures that these composites define a functor $[n]\to\mathcal C$. We must check that its restriction agrees with the prescribed inner horn on each given face. For $n=2$, the inner horn consists of just the two consecutive edges. For $n\ge 4$, every triangle omits at least two vertices, so at least one of the given faces contains it. For each long edge $a\to b$, compatibility on the triangle $(a,b-1,b)$, applied inductively in $b-a$, shows that the prescribed $f_{ab}$ is the composite above.

For $n=3$, the horn contains the triangles $(0,1,2)$ and $(1,2,3)$, hence $f_{02}=f_{12}f_{01}$ and $f_{13}=f_{23}f_{12}$. If $i=1$, the triangle $(0,1,3)$ gives $f_{03}=f_{13}f_{01}$. If $i=2$, the triangle $(0,2,3)$ gives $f_{03}=f_{23}f_{02}$. Both computations give the composite of the consecutive edges.

The constructed functor thus agrees with the given data on the vertices and edges of the inner horn. Each given face is a functor whose other simplices are determined by its vertices, edges, and composites. Thus the functor really extends the inner horn.

Any filler must match the given consecutive edges, and the long edges of the functor $[n]\to\mathcal C$ are uniquely determined by composing them. Hence the filler is unique. $\square$

Chapter 17 defines quasi-categories by the existence of inner horn fillers. The long-edge calculation here shows how strict composition determines even the long edges already specified by a horn in an ordinary nerve.

## Exercises

[Solutions to this appendix's exercises](SOLUTIONS.md#appendix-b)

<div data-mb-exercise="ct-b-1">

**Exercise B.1.** Write a surjection–injection factorization of an order-preserving map $[2]\to[4]$ of your choice.

</div>

<div data-mb-exercise="ct-b-2">

**Exercise B.2.** Verify the formula $\delta^j\delta^i=\delta^i\delta^{j-1}$ pointwise.

</div>

<div data-mb-exercise="ct-b-3">

**Exercise B.3.** For $n=3,i=1$, draw the missing face of $\Lambda_1^3$ by hand.

</div>
