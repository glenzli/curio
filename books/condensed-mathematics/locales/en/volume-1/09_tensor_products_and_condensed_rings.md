# Chapter 9 — Tensor Products and Condensed Rings

On the two-point space $S=\{0,1\}$, let $e_0,e_1:S\to\mathbb Z$ be the two singleton indicator functions. The biadditive map $(u,v)\mapsto u(0)v(1)$ sends $e_0\otimes e_1$ in the objectwise tensor product to $1$, so this tensor is nonzero. Restriction to either point kills one of the factors and hence kills the tensor. By the local vanishing criterion of Chapter 4, sheafification kills this element. The sheafified tensor represents biadditive maps, giving the multiplication and unit of a condensed ring.

## 9.1 Tensor products in the sheaf category

For $A,B\in\mathbf{CondAb}$, first define a presheaf by

$$
P_{A,B}(S)=A(S)\otimes_{\mathbb Z}B(S),
\qquad S\in\mathbf{CHaus}.
$$

This gives an abelian-group-valued presheaf

$$
P_{A,B}:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}.
$$

which need not be a sheaf. We therefore sheafify.

**Definition 9.1.** The tensor product of condensed abelian groups $A$ and $B$ is

$$
A\otimes B=a(P_{A,B}),
$$

where $a$ is abelian-group-valued sheafification.

**Remark 9.2.** This is the usual tensor product of sheaves of abelian groups. The objectwise tensor product is the input to sheafification.

## 9.2 Universal property

**Definition 9.3.** Let $A,B,C\in\mathbf{CondAb}$. A biadditive morphism

$$
A\times B\to C
$$

assigns to each $S$ a biadditive map

$$
A(S)\times B(S)\to C(S),
$$

natural in $S$. Here $A\times B$ is the product of the underlying condensed sets, and biadditivity means additivity separately in the two factors. Denote the set of these morphisms by $\operatorname{Bilin}(A,B;C)$.

**Proposition 9.4.** The tensor product $A\otimes B$ represents biadditive morphisms. There is a natural bijection

$$
\operatorname{Hom}_{\mathbf{CondAb}}(A\otimes B,C)
\cong
\operatorname{Bilin}(A,B;C).
$$

**Proof.** The universal property of sheafification gives

$$
\operatorname{Hom}_{\mathbf{CondAb}}(a(P_{A,B}),C)
\cong
\operatorname{Hom}_{\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})}(P_{A,B},C).
$$

By the universal property of the ordinary tensor product of abelian groups applied objectwise, the right-hand side is equivalent to giving natural biadditive maps

$$
A(S)\times B(S)\to C(S)
$$

for all $S$. $\square$

## 9.3 The unit object

**Definition 9.5.** Give the abelian group $\mathbb Z$ the discrete topology and write $\underline{\mathbb Z}$ for its condensed abelian group.

**Proposition 9.6.** The object $\underline{\mathbb Z}$ is the tensor unit of $\mathbf{CondAb}$.

$$
\underline{\mathbb Z}\otimes A\simeq A.
$$

**Proof.** Proposition 9.4 identifies morphisms to $C$ with natural families $b_S$ of biadditive maps. Set $u_S(a)=b_S(1,a)$, where $1$ is the constant function, to obtain a sheaf morphism $u:A\to C$. Conversely, given $u$, an integer-valued function $n\in\underline{\mathbb Z}(S)$ has a finite clopen fiber decomposition $S=\coprod_k S_k$ with nonempty fibers $S_k=n^{-1}(k)$. Put $b_S(n,a)|_{S_k}=k\,u_S(a)|_{S_k}$ on each $S_k$ and glue by the sheaf condition. This is natural and biadditive. Restriction pulls back the decomposition, and additivity in the integer-valued functions is checked on their common clopen refinement. Any original $b_S$ has precisely these values on the $S_k$, so the two constructions are inverse. Yoneda gives the left unit isomorphism, and interchanging the two factors gives the right one. $\square$

**Remark 9.7.** The unit map corresponding to $u=\operatorname{id}_A$ sends $n\otimes a$ locally to $na$. Its inverse sends $a$ to the sheaf section represented by $1\otimes a$.

## 9.4 Symmetric monoidal structure

**Theorem 9.8.** With tensor product $\otimes$ and unit $\underline{\mathbb Z}$, the category $\mathbf{CondAb}$ is symmetric monoidal.

**Proof.** Swapping the factors gives the symmetry. For three factors, first extend any natural triadditive map $A(S)\times B(S)\times C(S)\to D(S)$ linearly in $A,B$ objectwise. Sections of $A\otimes B$ are locally represented by elements of the objectwise tensor product. Given a third input, glue the values of the linear extension over a cover to get a natural biadditive map in $(A\otimes B),C$. Distinct local representatives agree on a refinement of the overlap, so the values glue uniquely in $D$. Additivity and compatibility with restriction can also be checked on a common refinement. The reverse construction restricts along pure tensors. Thus $(A\otimes B)\otimes C$ represents natural triadditive families. Extending first in $B,C$ gives the same representation for $A\otimes(B\otimes C)$. There is therefore a unique associativity constraint carrying $(a\otimes b)\otimes c$ to $a\otimes(b\otimes c)$.

The argument applies to more factors as well. A morphism from any parenthesized tensor product to a sheaf is determined by its values on pure tensors at all test objects. The two pentagon composites preserve their order, and the two hexagon composites give the same permutation. The two composites for the unit triangle act on $a\otimes n\otimes b$ by $na\otimes b$ and $a\otimes nb$, respectively. On every clopen fiber of $n$, ordinary integer bilinearity makes the sections equal. Separatedness then gives global equality. Thus all the coherence axioms hold. $\square$

## 9.5 Condensed rings

**Definition 9.9.** A condensed ring is a commutative ring object of $\mathbf{CondAb}$. It consists of a condensed abelian group $R$ with multiplication and unit

$$
\mu:R\otimes R\to R,
\qquad
\eta:\underline{\mathbb Z}\to R,
$$

satisfying associativity, commutativity, and the unit axioms.

Equivalently, a condensed ring is a ring-valued sheaf on $\mathbf{CHaus}$.

$$
R:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ring}
$$

Its underlying abelian-group-valued functor is a condensed abelian group. Concretely, $\mu$ amounts to a natural objectwise biadditive multiplication, and $\eta$ is determined by the unit at a point. Pullback from the point gives the unit for each test object. The associativity and commutativity axioms on pure tensors are the ordinary ring axioms, so the two descriptions recover one another.

**Remark 9.10.** Here $\mathbf{Ring}$ means commutative unital rings by default. Noncommutative rings will be specified explicitly where needed.

## 9.6 Condensed rings arising from topological rings

**Definition 9.11.** Let $R$ be a topological ring. Define

$$
\underline R(S)=\operatorname{Cont}(S,R),
\qquad S\in\mathbf{CHaus}.
$$

Pointwise addition, multiplication, and the unit make $\underline R(S)$ a ring.

**Proposition 9.12.** If $R$ is a topological ring, then $\underline R$ is a condensed ring.

**Proof.** Chapter 3 showed that the underlying set-valued functor is a sheaf, and Chapter 4 explained how a topological abelian group gives a condensed abelian group. Continuity of the multiplication

$$
R\times R\to R
$$

and unit map $*\to R$ gives natural multiplication and unit pointwise. The ring axioms hold pointwise for every $S$. Hence $\underline R$ is a condensed ring. $\square$

**Example 9.13.** A discrete commutative ring $R$ gives a condensed ring $\underline R$. For a compact Hausdorff space $S$,

$$
\underline R(S)=\operatorname{Cont}(S,R_{\operatorname{disc}})
$$

is the ring of locally constant $R$-valued functions.

## 9.7 Tensor products and free objects

For $S\in\mathbf{CHaus}$, the free condensed abelian group $\mathbb Z[\underline S]$ satisfies

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)\cong A(S).
$$

The tensor product relates to free objects as follows.

For a condensed ring $R$, define

$$
R[\underline S]=R\otimes \mathbb Z[\underline S].
$$

This will be a free $R$-module.

## 9.8 Multiplication after gluing

The sheafified objectwise tensor product represents condensed bilinear morphisms and gives $A\otimes B$. The same universal property makes $\underline{\mathbb Z}$ its unit. Condensed rings then become commutative ring objects of $\mathbf{CondAb}$, with continuous operations on topological rings as basic examples. The formula $R[\underline S]=R\otimes\mathbb Z[\underline S]$ leads to modules. The next chapter shows that this object represents evaluation at $S$ and is projective when $S$ is extremally disconnected.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-9)

<div data-mb-exercise="v1-9-1">

**Exercise 9.1.** Prove that the natural bijection of Proposition 9.4 is compatible with composition.

</div>

<div data-mb-exercise="v1-9-2">

**Exercise 9.2.** Let $R$ be a discrete ring and $S$ a finite discrete space. Prove

$$
\underline R(S)\cong R^S.
$$

</div>

<div data-mb-exercise="v1-9-3">

**Exercise 9.3.** Write the commuting diagrams for associativity and the unit laws of a condensed ring.

</div>

<div data-mb-exercise="v1-9-4">

**Exercise 9.4.** Take $A=B=\underline{\mathbb Z}$ and let $S$ be discrete with $m$ points. Compute the restriction from the objectwise tensor product to the product of tensors at all the points, and compute its kernel. For which $m$ does separatedness fail?

</div>
