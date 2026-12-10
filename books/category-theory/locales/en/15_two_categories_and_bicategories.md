# Chapter 15 — 2-Categories, Bicategories, and Weak Coherence

Small categories have functors between them, and functors have natural transformations between them. Natural transformations compose vertically between the same two categories and horizontally along composition of the categories' functors. We compute both forms of composition in $\mathbf{Cat}$, then see how tensor products of bimodules give the same structure, with an associator comparing different parenthesizations. Splitting horizontal composition into two whiskerings lets us compare the components of the interchange law at the same object.

## 15.1 Strict 2-Categories

**Definition 15.1.** A strict 2-category $\mathcal K$ consists of the following data.

1. Objects $A,B,C,\dots$.
2. For every pair of objects $A,B$, a Hom category $\mathcal K(A,B)$.
3. For every triple $A,B,C$, a composition functor
   $$
   \mathcal K(B,C)\times\mathcal K(A,B)\to\mathcal K(A,C);
   $$
4. For each $A$, an identity object $\operatorname{id}_A\in\mathcal K(A,A)$.

The two parenthesizations of triple composition must give the same functor. Composition with the identity object $\operatorname{id}_A$ must be the identity functor on the appropriate Hom category.

**Example 15.2.** $\mathbf{Cat}_{\mathcal U}$ is a strict 2-category. Its objects are $\mathcal U$-small categories, its 1-morphisms are functors, and its 2-morphisms are natural transformations. This 2-category is small at the level of $\mathcal V$. We abbreviate it to $\mathbf{Cat}$ in this chapter.

**Definition 15.3.** In a 2-category, the morphisms of the Hom categories are called 2-morphisms. If $f,g:A\to B$ are 1-morphisms, a 2-morphism is written

$$
\alpha:f\Rightarrow g.
$$

Vertical composition is composition in a Hom category. Horizontal composition is the action of the composition functor on morphisms.

## 15.2 Horizontal Composition and the Interchange Law

**Proposition 15.4.** In a strict 2-category, horizontal and vertical composition of 2-morphisms satisfy the interchange law

$$
(\beta'\circ_v\beta)\circ_h(\alpha'\circ_v\alpha)
=
(\beta'\circ_h\alpha')\circ_v(\beta\circ_h\alpha)
$$

whenever sources and targets match.

**Proof.** The composition functor between Hom categories defines horizontal composition. Since a functor preserves composition of morphisms, composing vertically and then horizontally gives the same morphism as composing horizontally and then vertically. $\square$

In $\mathbf{Cat}$, take $F,F':\mathcal A\to\mathcal B$, $G,G':\mathcal B\to\mathcal C$, and natural transformations $\alpha:F\Rightarrow F'$ and $\beta:G\Rightarrow G'$. The component of their horizontal composite at $x\in\mathcal A$ can be computed along either of the following paths.

$$
(\beta\circ_h\alpha)_x
=\beta_{F'x}\circ G(\alpha_x)
=G'(\alpha_x)\circ\beta_{Fx}.
$$

Equality of the two paths is precisely naturality of $\beta$ at the morphism $\alpha_x:Fx\to F'x$. Vertical composition composes the components object by object.

## 15.3 Bicategories

**Definition 15.5.** In a bicategory, the associative and identity laws for 1-morphisms of a strict 2-category are replaced by specified invertible 2-morphisms. The data consist of objects, Hom categories, composition functors, an associativity constraint

$$
a_{h,g,f}:(h g)f\Rightarrow h(g f)
$$

and left and right identity constraints $\lambda_f:\operatorname{id}_B f\Rightarrow f$ and $\rho_f:f\operatorname{id}_A\Rightarrow f$ for $f:A\to B$. These constraints are natural isomorphisms in the Hom categories and satisfy pentagon and triangle coherence axioms. For one object, the three constraints and their axioms give the associativity, unit, and coherence conditions of Chapter 8.

**Example 15.6.** Take rings as objects. A 1-morphism $R\to S$ is a left $S$-, right $R$-bimodule, and 2-morphisms are bimodule homomorphisms. Given $M:R\to S$ and $N:S\to T$, the composite $N\circ M$ corresponds to the $(T,R)$-bimodule $N\otimes_S M$. The regular bimodule of the ring $R$ is the identity. Example 15.14 computes the associator for this composition.

## 15.4 Equivalences and Adjoint Equivalences

**Definition 15.7.** In a 2-category, a 1-morphism $f:A\to B$ is an equivalence if there exist $g:B\to A$ and invertible 2-morphisms

$$
g f\cong\operatorname{id}_A,\qquad
f g\cong\operatorname{id}_B.
$$

**Definition 15.8.** An adjoint equivalence consists of $f:A\to B$ and $g:B\to A$ with invertible unit $\eta:\operatorname{id}_A\Rightarrow gf$ and counit $\varepsilon:fg\Rightarrow\operatorname{id}_B$ satisfying $(\varepsilon f)(f\eta)=\operatorname{id}_f$ and $(g\varepsilon)(\eta g)=\operatorname{id}_g$. In a bicategory the corresponding composites also include associators and unitors.

**External Theorem 15.9.** For an equivalence $f:A\to B$ in a 2-category with quasi-inverse $g$, one can choose an invertible unit and counit making $f\dashv g$ an adjoint equivalence.

In a strict $2$-category there is a direct construction. First choose an invertible $\eta:\operatorname{id}_A\Rightarrow gf$. For every $Z$, the functor $\mathcal K(B,Z)\to\mathcal K(A,Z)$ given by precomposition with $f$ is an equivalence, with precomposition by $g$ as a quasi-inverse. Thus there is a unique invertible $\varepsilon:fg\Rightarrow\operatorname{id}_B$ satisfying $\varepsilon f=(f\eta)^{-1}$, which is the first triangle identity. Apply the interchange law to $\eta$ with itself, then cancel the invertible $\eta$ to obtain $\eta gf=gf\eta$. It follows that

$$
((g\varepsilon)(\eta g))f=(g\varepsilon f)(\eta gf)
=(g\varepsilon f)(gf\eta)=\operatorname{id}_{gf}.
$$

The functor given by precomposition with $f$ is faithful, so $(g\varepsilon)(\eta g)=\operatorname{id}_g$.

## 15.5 2-Functors, Pseudofunctors, and Basic Examples

**Definition 15.10.** A strict $2$-functor $F:\mathcal K\to\mathcal L$ consists of a function on objects and functors on Hom categories

$$
F_{A,B}:\mathcal K(A,B)\to\mathcal L(FA,FB)
$$

and preserves composition of $1$-morphisms, identity $1$-morphisms, and vertical and horizontal composition of $2$-morphisms strictly.

**Definition 15.11.** A pseudofunctor between bicategories gives a function on objects, functors on Hom categories, and natural invertible composition and identity constraints

$$
m_{g,f}:Fg\,Ff\Rightarrow F(gf),\qquad
e_A:\operatorname{id}_{FA}\Rightarrow F(\operatorname{id}_A).
$$

For three composable morphisms, the two paths from $(Fh\,Fg)Ff$ to $F(h(gf))$ must agree. One uses $m_{h,g}$, $m_{hg,f}$, and $F(a_{h,g,f})$ in succession. The other uses $a_{Fh,Fg,Ff}$, $m_{g,f}$, and $m_{h,gf}$ in succession. Each constraint acts on the relevant factors. The left and right identity constraints must also be compatible. Starting from $\operatorname{id}_{FB}Ff$, the unitor in the target must equal the composite that uses $e_B$, then $m_{\operatorname{id}_B,f}$, and then $F(\lambda_f)$. The right identity condition uses $e_A$, $m_{f,\operatorname{id}_A}$, and $F(\rho_f)$ symmetrically.

**Example 15.12 (One object).** A one-object strict $2$-category is equivalent to a strict monoidal category in the following sense. The Hom category $\mathcal K(*,*)$ of the sole object $*$ has a strict monoidal structure given by composition of $1$-morphisms. Similarly, a one-object bicategory amounts to a monoidal category, with the bicategory's coherence isomorphisms supplying its associativity and unit constraints.

**Proposition 15.13.** Under the default size and choice conventions in Appendix A, a
$1$-morphism in the strict $2$-category $\mathbf{Cat}$,
$F:\mathcal C\to\mathcal D$, is an equivalence in the sense of Definition 15.7 if and only if
$F$ is fully faithful and essentially surjective, hence an ordinary equivalence of categories in the sense of Chapter 1.

**Proof.** If $F$ is a $2$-categorical equivalence in $\mathbf{Cat}$, there exist a functor
$G:\mathcal D\to\mathcal C$ and natural isomorphisms
$GF\cong\operatorname{id}_{\mathcal C}$、
$FG\cong\operatorname{id}_{\mathcal D}$. The direction of Theorem 1.24 that requires no choice gives that
$F$ is fully faithful and essentially surjective. Conversely, if $F$ is fully faithful and essentially surjective, Theorem 1.24
uses $\mathcal V$-small choice to construct such a $G$ and two natural isomorphisms. Thus $F$ is an equivalence in
$\mathbf{Cat}$. $\square$

**Example 15.14 (Scope of strictification).** Add $P:T\to U$ to Example 15.6. The triple tensor products have the comparison

$$
(P\otimes_T N)\otimes_S M\xrightarrow{\;\cong\;}
P\otimes_T(N\otimes_S M),
\qquad
(p\otimes n)\otimes m\longmapsto p\otimes(n\otimes m).
$$

The two balancing relations come from $T$ and $S$, respectively. They make both the displayed map and the reverse reparenthesization well defined. For four factors, the two paths in the pentagon give the same result on every pure tensor. Inserting an identity bimodule gives triangle coherence by the left and right multiplication actions. This proves directly on elements that the associator is a natural isomorphism. The monoidal coherence theorem gives a strict model up to suitable equivalence. The original tensor-product model uses the displayed isomorphism. [Chapter 8](08_monoidal_categories.md)

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-15)

<div data-mb-exercise="ct-15-1">

**Exercise 15.1.** Give the formula for horizontal composition of natural transformations in $\mathbf{Cat}$.

</div>

<div data-mb-exercise="ct-15-2">

**Exercise 15.2.** Verify the interchange law in $\mathbf{Cat}$.

</div>

<div data-mb-exercise="ct-15-3">

**Exercise 15.3.** Explain which associativity constraint makes the tensor product of bimodules into a bicategory and why it fails to yield a strict 2-category.

</div>

<div data-mb-exercise="ct-15-4">

**Exercise 15.4.** Define a 2-functor and a pseudofunctor, and compare their data.

</div>

<div data-mb-exercise="ct-15-5">

**Exercise 15.5.** Look up the coherence theorem for bicategories and explain its relation to Mac Lane's coherence theorem.

</div>

<div data-mb-exercise="ct-15-6">

**Exercise 15.6.** Show that a one-object strict $2$-category gives a strict monoidal category.

</div>

<div data-mb-exercise="ct-15-7">

**Exercise 15.7.** Prove the converse in Proposition 15.13. An ordinary equivalence of categories gives a $2$-categorical equivalence in $\mathbf{Cat}$.

</div>

<div data-mb-exercise="ct-15-8">

**Exercise 15.8.** For three bimodules $M,N,P$, write down the source and target of the associativity isomorphism for their tensor product.

</div>

<div data-mb-exercise="ct-15-9">

**Exercise 15.9.** Write the composition coherence condition for a pseudofunctor on three composable $1$-morphisms. How many morphisms does the bicategory's pentagon reparenthesize?

</div>
