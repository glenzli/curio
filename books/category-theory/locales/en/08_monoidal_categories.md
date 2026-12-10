# Chapter 8 — Monoidal Categories and Coherence

To form a product of three sets, one can group the first two or the last two. Both parenthesizations have projections to the same three sets, so there is a canonical isomorphism preserving the projections. A monoidal category includes isomorphisms for reparenthesizing and removing units. Its coherence axioms make the resulting composites agree. Throughout this part we will also use a strict example, addition of parity degrees.

## 8.1 Monoidal Categories

**Definition 8.1.** A monoidal category is a sextuple

$$
(\mathcal C,\otimes,\mathbb 1,\alpha,\lambda,\rho)
$$

where $\mathcal C$ is a category, $\otimes:\mathcal C\times\mathcal C\to\mathcal C$ is a functor, $\mathbb 1\in\mathcal C$ is a unit object,

$$
\alpha_{X,Y,Z}:(X\otimes Y)\otimes Z\xrightarrow{\cong}X\otimes(Y\otimes Z)
$$

is the associativity constraint, and

$$
\lambda_X:\mathbb 1\otimes X\xrightarrow{\cong}X,\qquad
\rho_X:X\otimes\mathbb 1\xrightarrow{\cong}X
$$

are the left and right unit constraints. The three constraints are natural in each variable and obey the pentagon and triangle axioms.

**Definition 8.2.** The pentagon axiom requires the two paths that reparenthesize from $((W\otimes X)\otimes Y)\otimes Z$ to $W\otimes(X\otimes(Y\otimes Z))$ to agree, so that

$$
\alpha_{W,X,Y\otimes Z}\circ\alpha_{W\otimes X,Y,Z}
=
(\operatorname{id}_W\otimes\alpha_{X,Y,Z})
\circ\alpha_{W,X\otimes Y,Z}
\circ(\alpha_{W,X,Y}\otimes\operatorname{id}_Z).
$$

The triangle axiom requires that

$$
(X\otimes\mathbb 1)\otimes Y
\xrightarrow{\alpha_{X,\mathbb 1,Y}}
X\otimes(\mathbb 1\otimes Y)
\xrightarrow{\operatorname{id}_X\otimes\lambda_Y}
X\otimes Y
$$

equal

$$
(X\otimes\mathbb 1)\otimes Y
\xrightarrow{\rho_X\otimes\operatorname{id}_Y}
X\otimes Y.
$$

**Example 8.3.** Every category $(\mathcal C,\times,1)$ with finite products has a Cartesian monoidal structure. The associativity and unit isomorphisms are determined by the projections to the individual factors. In the pentagon and triangle, the two paths give the same projections and are therefore equal by product uniqueness. One example is $(\mathbf{Set},\times,*)$, where $*$ is a singleton. For a $\mathcal U$-small field $k$, the category of vector spaces also has a monoidal structure $(\mathbf{Vect}_k,\otimes_k,k)$. The associativity and unit isomorphisms reparenthesize pure tensors and apply scalar multiplication, respectively. The two paths around the pentagon preserve the same sequence of factors in a pure tensor, and the two paths around the triangle both send $(x\otimes a)\otimes y$ to $a(x\otimes y)$, proving the equations.

Parity degrees also form a monoidal category. Let $G=\mathbb Z/2=\{0,1\}$, and let $\mathcal G$ be the discrete category on $G$, where each object has only its own identity morphism. Set $i\otimes j=i+j$ by addition modulo $2$, with unit $0$. Here $1\otimes1=0$, and reparenthesizing or inserting $0$ gives the same object, so the associativity and unit constraints are identities. Later chapters keep the notation $\mathcal G$ and addition modulo $2$.

## 8.2 Strict Monoidal Categories and Coherence

**Definition 8.4.** A monoidal category is *strict* if $\alpha,\lambda,\rho$ are all identity natural transformations.

**External Theorem 8.5 (Mac Lane's coherence theorem).** Every monoidal category is monoidally equivalent to a strict monoidal category. The equivalence is a functor equipped with tensor and unit structure isomorphisms, as in Definition 8.6. Fix a sequence of object variables. Form formal tensor expressions by inserting units and parentheses. All structural morphisms between two such expressions built from $\alpha,\lambda,\rho$, their inverses, identities, tensor products, and composition are equal.

When this book omits parentheses around tensors, the unique structural morphism from this theorem changes between parenthesizations. See [Mac Lane, *Categories for the Working Mathematician*, 2nd ed., §§VII.2 and XI.3](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Textbooks/Mac_Lane1998CategoriesForTheWorkingMathematician.2ndEdition.pdf).

## 8.3 Monoidal Functors

**Definition 8.6.** Let $\mathcal C,\mathcal D$ be monoidal categories. A lax monoidal functor consists of a functor $F:\mathcal C\to\mathcal D$, structure morphisms natural in $X,Y$, and a unit morphism

$$
\phi_{X,Y}:F X\otimes F Y\to F(X\otimes Y),
\qquad
\phi_0:\mathbb 1_{\mathcal D}\to F(\mathbb 1_{\mathcal C})
$$

satisfying the equations below. Superscripts $\mathcal C,\mathcal D$ indicate the category of the constraint morphism.

$$
\begin{aligned}
F(\alpha^{\mathcal C}_{X,Y,Z})\circ\phi_{X\otimes Y,Z}
 \circ(\phi_{X,Y}\otimes\operatorname{id}_{FZ})
&=\phi_{X,Y\otimes Z}\circ(\operatorname{id}_{FX}\otimes\phi_{Y,Z})
\circ\alpha^{\mathcal D}_{FX,FY,FZ},\\
F(\lambda^{\mathcal C}_X)\circ\phi_{\mathbb1_{\mathcal C},X}
\circ(\phi_0\otimes\operatorname{id}_{FX})
&=\lambda^{\mathcal D}_{FX},\\
F(\rho^{\mathcal C}_X)\circ\phi_{X,\mathbb1_{\mathcal C}}
\circ(\operatorname{id}_{FX}\otimes\phi_0)
&=\rho^{\mathcal D}_{FX}.
\end{aligned}
$$

If all structure morphisms are isomorphisms, the functor is *strong monoidal*. If they are all identities, it is *strict monoidal*. An oplax monoidal functor has structure morphisms $F(X\otimes Y)\to FX\otimes FY$ and $F(\mathbb1_{\mathcal C})\to\mathbb1_{\mathcal D}$, with coherence given by requiring $F^{\operatorname{op}}:\mathcal C^{\operatorname{op}}\to\mathcal D^{\operatorname{op}}$ to be lax monoidal. The opposite categories use the same tensor order, and their constraints are the inverses of the original constraints viewed in the opposite categories.

**Definition 8.7.** A monoidal natural transformation between lax monoidal functors $F,G:\mathcal C\to\mathcal D$ is a natural transformation $\theta:F\Rightarrow G$ such that

$$
\theta_{X\otimes Y}\circ\phi^F_{X,Y}
=
\phi^G_{X,Y}\circ(\theta_X\otimes\theta_Y)
$$

and $\theta_{\mathbb 1}\circ\phi^F_0=\phi^G_0$.

## 8.4 Braiding, Symmetry, and Algebra Objects

**Definition 8.8.** A braided monoidal category is a monoidal category $\mathcal C$ equipped with natural isomorphisms

$$
\beta_{X,Y}:X\otimes Y\xrightarrow{\cong}Y\otimes X
$$

satisfying two hexagon axioms. The first requires that the following composite from $X\otimes(Y\otimes Z)$ to $(Y\otimes Z)\otimes X$ equal $\beta_{X,Y\otimes Z}$:

$$
\alpha_{Y,Z,X}^{-1}
\circ(\operatorname{id}_Y\otimes\beta_{X,Z})
\circ\alpha_{Y,X,Z}
\circ(\beta_{X,Y}\otimes\operatorname{id}_Z)
\circ\alpha_{X,Y,Z}^{-1}.
$$

The second requires that the following composite from $(X\otimes Y)\otimes Z$ to $Z\otimes(X\otimes Y)$ equal $\beta_{X\otimes Y,Z}$:

$$
\alpha_{Z,X,Y}
\circ(\beta_{X,Z}\otimes\operatorname{id}_Y)
\circ\alpha_{X,Z,Y}^{-1}
\circ(\operatorname{id}_X\otimes\beta_{Y,Z})
\circ\alpha_{X,Y,Z}.
$$

If, in addition,

$$
\beta_{Y,X}\circ\beta_{X,Y}=\operatorname{id}_{X\otimes Y},
$$

the category is called symmetric monoidal.

In $\mathcal G$ from Example 8.3, $i+j=j+i$, so the braiding $\beta_{i,j}$ can be taken to be the identity. Both sides of each hexagon equation and of the symmetry equation are identities of the same object.

**Definition 8.9.** An algebra object in a monoidal category $\mathcal C$ consists of an object $A$ and morphisms

$$
m:A\otimes A\to A,\qquad u:\mathbb 1\to A
$$

satisfying the associativity and unit laws

$$
m\circ(m\otimes\operatorname{id}_A)
=
m\circ(\operatorname{id}_A\otimes m)\circ\alpha_{A,A,A},
$$

and

$$
m\circ(u\otimes\operatorname{id}_A)=\lambda_A,\qquad
m\circ(\operatorname{id}_A\otimes u)=\rho_A
$$

in $\mathcal C$.

**Definition 8.10.** In a braided monoidal category $\mathcal C$, an algebra object $A$ is called commutative if

$$
m\circ\beta_{A,A}=m.
$$

**Example 8.11.** The algebra objects in $\mathbf{Vect}_k$ are the usual associative unital $k$-algebras. Commutative algebra objects are precisely commutative $k$-algebras.

## 8.5 Functoriality, Monads, and Boundary Examples

**Proposition 8.12.** A lax monoidal functor $F:\mathcal C\to\mathcal D$ takes algebra objects of $\mathcal C$ to algebra objects of $\mathcal D$. In particular, strong monoidal functors have this property.

**Proof.** Let the multiplication and unit of $A$ be

$$
m:A\otimes A\to A,\qquad u:\mathbb1_{\mathcal C}\to A.
$$

Give $FA$ multiplication

$$
FA\otimes FA\xrightarrow{\phi_{A,A}}F(A\otimes A)\xrightarrow{F m}FA,
$$

and unit

$$
\mathbb1_{\mathcal D}\xrightarrow{\phi_0}F(\mathbb1_{\mathcal C})
\xrightarrow{F u}FA.
$$

Write $m'=F(m)\circ\phi_{A,A}$ for the new multiplication. By naturality of $\phi$ at $m$, we can express $m'\circ(m'\otimes\operatorname{id})$ as

$$
F\bigl(m\circ(m\otimes\operatorname{id})\bigr)
\circ\phi_{A\otimes A,A}\circ(\phi_{A,A}\otimes\operatorname{id}).
$$

Use associativity for $A$, then rewrite the composite of $F(\alpha^{\mathcal C}_{A,A,A})$ with the two instances of $\phi$ using Definition 8.6. Naturality of $\phi$ then gives $m'\circ(\operatorname{id}\otimes m')\circ\alpha^{\mathcal D}_{FA,FA,FA}$. Similarly, expand the left unit law and use naturality of $\phi$ at $u$ to obtain $F(m\circ(u\otimes\operatorname{id}))\circ\phi_{\mathbb1_{\mathcal C},A}\circ(\phi_0\otimes\operatorname{id})$. The left unit law of $A$ and Definition 8.6 give $\lambda^{\mathcal D}_{FA}$. The right unit law uses the corresponding right unit coherence axiom. $\square$

**Example 8.13 (Algebra objects for the Cartesian monoidal structure).** In $(\mathbf{Set},\times,*)$, the morphism $m:A\times A\to A$ gives a binary operation and $u:*\to A$ picks out a unit element. The equations of Definition 8.9 are exactly the monoid axioms. The braiding swaps the coordinates, so the commutativity law of Definition 8.10 is usual commutativity.

**Example 8.14 (The coproduct monoidal structure).** In $(\mathbf{Set},\sqcup,\varnothing)$, every set $A$ has a canonical algebra object structure

$$
A\sqcup A\xrightarrow{\nabla}A,\qquad \varnothing\to A,
$$

where $\nabla$ is the identity on each copy. Both parenthesizations of the triple product restrict to the identity on each of the three copies, proving associativity. These restrictions verify the unit laws, which conversely force the multiplication to be $\nabla$. Thus the structure is unique.

**Proposition 8.15 (Monads as algebra objects).** Let $\mathcal C$ be a category. If the functor category $\operatorname{Fun}(\mathcal C,\mathcal C)$ exists, it is a strict monoidal category under functor composition $\circ$ with unit functor $\operatorname{id}_{\mathcal C}$. Its algebra objects are precisely monads on $\mathcal C$.

**Proof.** Functor composition is strictly associative and the identity functor is a strict left and right unit. Thus

$$
(\operatorname{Fun}(\mathcal C,\mathcal C),\circ,\operatorname{id}_{\mathcal C})
$$

is a strict monoidal category. An algebra object consists of an endofunctor $T$ and natural transformations

$$
\mu:T\circ T\Rightarrow T,\qquad
\eta:\operatorname{id}_{\mathcal C}\Rightarrow T
$$

satisfying associativity and unit laws. Expanding the diagrams gives precisely the monad axioms of Definition 7.1. $\square$

**Example 8.16 (An obstruction to braiding).** Some monoidal categories admit no braiding. Consider the monoidal structure on $\operatorname{Fun}(\mathbf{Set},\mathbf{Set})$ under composition. A braiding would give, for any two endofunctors $F,G$, a natural isomorphism $F\circ G\cong G\circ F$. Take the constant two-element-set functor $K_2$ and the square functor $S(X)=X\times X$. Then

$$
K_2\circ S\cong K_2,\qquad
S\circ K_2\cong K_4,
$$

Their values on each set have two and four elements, respectively, so there can be no natural isomorphism. Thus this monoidal category has no braiding.

A set-valued presheaf on $\mathcal G$ assigns a set to each degree. [Chapter 11](11_ends_and_coends.md) uses a coend to assemble pairs of elements satisfying $i+j=d$. [Chapter 9](09_closed_categories_and_day_convolution.md) then identifies this computation as a tensor product on the presheaf category.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-8)

<div data-mb-exercise="ct-8-1">

**Exercise 8.1.** Give the monoidal structure on $(\mathbf{Set},\sqcup,\varnothing)$ and decide whether it is Cartesian.

</div>

<div data-mb-exercise="ct-8-2">

**Exercise 8.2.** Suppose a monoidal category has only one object. Use functoriality of the tensor and naturality of both unit constraints to prove that morphism composition is commutative and that tensor and composition give the same operation on morphisms. Explain how to construct a strict monoidal category from a commutative monoid in the other direction.

</div>

<div data-mb-exercise="ct-8-3">

**Exercise 8.3.** Prove that strong monoidal functors take algebra objects to algebra objects.

</div>

<div data-mb-exercise="ct-8-4">

**Exercise 8.4.** Give the dual definition of a coalgebra object.

</div>

<div data-mb-exercise="ct-8-5">

**Exercise 8.5.** State the hexagon axioms for braided and symmetric monoidal categories.

</div>

<div data-mb-exercise="ct-8-6">

**Exercise 8.6.** Show that coalgebra objects in $(\operatorname{Fun}(\mathcal C,\mathcal C),\circ,\operatorname{id}_{\mathcal C})$ are precisely comonads on $\mathcal C$.

</div>

<div data-mb-exercise="ct-8-7">

**Exercise 8.7.** Show that the category of algebra objects in $(\mathbf{Set},\times,*)$ is equivalent to the category of monoids.

</div>

<div data-mb-exercise="ct-8-8">

**Exercise 8.8.** Show that every object of $(\mathbf{Set},\sqcup,\varnothing)$ has exactly one algebra object structure and decide whether that structure is commutative.

</div>

<div data-mb-exercise="ct-8-9">

**Exercise 8.9.** Let $F:\mathcal C\to\mathcal D$ be a lax monoidal functor. Verify the associativity law for $FA$ in Proposition 8.12 by checking the diagrams.

</div>

<div data-mb-exercise="ct-8-10">

**Exercise 8.10.** Use the constant two-element-set functor and the square functor to show that $\operatorname{Fun}(\mathbf{Set},\mathbf{Set})$ under composition admits no braiding.

</div>
