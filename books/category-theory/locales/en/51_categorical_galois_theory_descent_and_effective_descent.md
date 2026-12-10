# Chapter 51 — Categorical Galois Theory, Descent, and Effective Descent

[Chapter 50](50_stacks_gerbes_and_nonabelian_cohomology.md) glues objects and isomorphisms in a given stack. Here we start with a map $p:E\to B$ and ask whether the slice $\mathcal C_{/B}$ can be recovered from $\mathcal C_{/E}$ with transition data over common fibers. We return to the three-to-two-point example of [Chapter 21](21_higher_topos_theory.md), first describing descent of objects and morphisms and then identifying the transition data as an algebra over a monad as in [Chapter 7](07_monads_and_algebras.md).

## 51.1 Descent datum

**Definition 51.1.** Let $p:E\to B$ be a morphism in a category $\mathcal C$ with pullbacks. A descent datum for an object $X\to E$ is an isomorphism

$$
\theta:\pi_1^*X\xrightarrow{\sim}\pi_2^*X
$$

over $E\times_BE$. Its pullback along the diagonal must be the identity, and its pullbacks along the projections $\pi_{ij}$ of the triple fiber product must satisfy $\pi_{23}^*\theta\circ\pi_{12}^*\theta=\pi_{13}^*\theta$.

**Definition 51.2.** The objects of the descent category $\operatorname{Desc}(p)$ are objects over $E$ equipped with descent data. A morphism $u:(X,\theta_X)\to(Y,\theta_Y)$ is a morphism over $E$ satisfying $\pi_2^*u\circ\theta_X=\theta_Y\circ\pi_1^*u$.

**Proposition 51.3.** Pullback $p^*:\mathcal C_{/B}\to\mathcal C_{/E}$ induces the comparison functor

$$
\operatorname{cmp}_p:\mathcal C_{/B}\longrightarrow\operatorname{Desc}(p).
$$

**Proof.** Given $Y\to B$, pull back to get $p^*Y=E\times_BY\to E$. Over $E\times_BE$, both pullbacks are canonically isomorphic to $E\times_BE\times_BY$, and the isomorphism between them gives descent data. The universal property of pullback gives the diagonal and triple-overlap conditions. Pullbacks of morphisms over $B$ respect these canonical isomorphisms. $\square$

## 51.2 Effective descent

**Definition 51.4.** A morphism $p:E\to B$ is an effective descent morphism if $\operatorname{cmp}_p$ is an equivalence of categories. Essential surjectivity says each descent datum comes from a global object. Full faithfulness says global morphisms are recovered uniquely from compatible local morphisms.

**Computing in sets.** For a surjection $p:E\to B$, write $X\to E$ as a family $(X_e)_{e\in E}$. The descent isomorphism at $(e,e')$ gives $\theta_{e,e'}:X_e\to X_{e'}$ whenever $p(e)=p(e')$. For each $b\in B$, set

$$
Y_b=\left(\coprod_{p(e)=b}X_e\right)\big/\!\sim,\qquad
x\in X_e\ \sim\ \theta_{e,e'}(x)\in X_{e'}.
$$

The identity, inverse, and composition conditions make these identifications an equivalence relation. Each $X_e\to Y_{p(e)}$ is a bijection. One can move any representative to $X_e$ along a transition, and the transition from $X_e$ to $X_e$ is the identity. Compatible morphisms descend to functions on the fiberwise quotients, and any function on the quotients determines compatible local morphisms uniquely. Thus $\coprod_bY_b\to B$ recovers the descent data.

For the example $p:\{a,b,c\}\to\{0,1\}$, take $X_a=\{x,y\}$, $X_b=\{u,v\}$, and $X_c=\{w\}$, and let $\theta_{a,b}$ send $x,y$ to $v,u$, respectively. The quotient gives $Y_0=\{\{x,v\},\{y,u\}\}$ and $Y_1=\{\{w\}\}$. Removing $c$ loses the fiber $Y_1$ from the local data. Take the object over $B$ with one element only over $1$. The map from the empty object to it becomes an isomorphism after pullback, although it is not an isomorphism over $B$. The same argument applies to a point missed by any nonsurjection, so effective descent morphisms in sets are exactly the surjections.

**Proposition 51.5.** If $p$ is an isomorphism, then $p$ is an effective descent morphism.

**Proof.** If $p$ is an isomorphism, then $E\times_BE\cong E$, so the diagonal condition forces the transition to be the identity. The forgetful functor $\operatorname{Desc}(p)\to\mathcal C_{/E}$ is thus an equivalence, as is pullback $p^*$. Together they identify $\operatorname{cmp}_p$ as an equivalence. $\square$

**External Theorem 51.6.** Effective descent morphisms in a Barr-exact category are precisely the regular epimorphisms. In particular, in a Grothendieck topos they are precisely the epimorphisms. See [Janelidze–Sobral, *Descent for regular epimorphisms in Barr exact Goursat categories*, Theorem 1.3(a)–(b)](https://www.mat.uc.pt/preprints/ps/p0903.pdf) and [Janelidze–Sobral–Tholen, *Beyond Barr exactness: effective descent morphisms*](https://www.cambridge.org/core/books/categorical-foundations/beyond-barr-exactness-effective-descent-morphisms/22CC0E73C38004AF64190CDE67739B31).

**Proof outline.** Suppose $p$ is a regular epimorphism. For global objects $X,Y$, a compatible local morphism $p^*X\to p^*Y$ projected to $Y$ coequalizes the kernel pair of $p^*X\to X$. Since this projection is a regular epimorphism, the local map factors uniquely through $X$. Compatibility over $B$ can be tested after that epimorphism. This gives full faithfulness using only regularity.

For essential surjectivity let $q:X\to E$ have descent data. Define an internal relation on $X$ by generalized elements $(x,\theta_{q(x),e'}(x))$ with $p(e')=p(q(x))$. The $q$-value of the second entry recovers $e'$, giving a monomorphism $E\times_B X\hookrightarrow X\times X$. The descent laws make it an equivalence relation. Barr exactness gives a quotient $r:X\to Y$ with this relation as the kernel pair of $r$. The composite $pq$ factors through $Y$.

The canonical map $h=(q,r):X\to E\times_B Y$ is monic since two elements with the same $r$-value and the same $q$-value can be related only by the identity transition. The regular epimorphism $E\times_B X\to E\times_B Y$ factors through it by sending $(e',x)$ first to $\theta_{q(x),e'}(x)$. Hence $h$ is an isomorphism, compatible with the descent data pulled back from $Y$, giving the required global object. Conversely, if the descent comparison is an equivalence, $p^*$ is conservative because forgetting the descent datum is conservative. In the regular epi–mono factorization of $p$, let $m$ be the mono. Then $p^*m$ is an isomorphism, so $m$ is an isomorphism. $\square$

## 51.3 The monadicity criterion

**Proposition 51.7.** Let $\mathcal C$ have pullbacks. The postcomposition functor

$$
\Sigma_p:\mathcal C_{/E}\to\mathcal C_{/B}
$$

is left adjoint to $p^*$, and the associated descent monad is

$$
T=p^*\Sigma_p
$$

on $\mathcal C_{/E}$. Its Eilenberg–Moore category is canonically equivalent to $\operatorname{Desc}(p)$. Hence $p$ is an effective descent morphism exactly when its right adjoint $p^*$ is monadic.

**Proof.** Write $q:X\to E$. In the slice, $TX=E\times_B X$ with first projection to $E$. The unit is $x\mapsto(q(x),x)$, and multiplication forgets the middle $E$ coordinate. Write an algebra action as $a(e',x)$, sending $x$ to the fiber over $e'$. These formulas also apply to generalized elements from arbitrary test objects, so they apply in a general $\mathcal C$. The unit and multiplication laws become

$$
a(q(x),x)=x,\qquad a(e'',a(e',x))=a(e'',x).
$$

Set $\theta_{e,e'}(x)=a(e',x)$. The two algebra laws give the diagonal and composition conditions and make the reverse transition an inverse. Conversely, use $\theta_{q(x),e'}$ to define the action satisfying the two algebra laws. Algebra morphisms commute with these actions, exactly the compatibility of Definition 51.2. This identifies $\operatorname{Alg}_T(\mathcal C_{/E})$ with $\operatorname{Desc}(p)$ and the adjunction comparison functor with $\operatorname{cmp}_p$. $\square$

## 51.4 Galois structures

**Definition 51.8.** A categorical Galois structure consists of data

$$
\Gamma=(\mathcal C,\mathcal X,I,H,\eta,\varepsilon,\mathcal E,\mathcal F),
$$

where $I\dashv H$ is an adjunction

$$
I:\mathcal C\rightleftarrows\mathcal X:H
$$

and $\mathcal E\subseteq\operatorname{Mor}(\mathcal C)$ and $\mathcal F\subseteq\operatorname{Mor}(\mathcal X)$ are extension classes containing isomorphisms and closed under composition and pullback, with $I(\mathcal E)\subseteq\mathcal F$ and $H(\mathcal F)\subseteq\mathcal E$. The required pullbacks must exist. Write $\mathcal C^{\mathcal E}_{/B}$ for the full subcategory of $\mathcal C_{/B}$ on objects in $\mathcal E$, using analogous notation for $\mathcal X$. In the induced adjunction $I^B\dashv H^B$, its left adjoint $I^B$ takes $p$ to $I(p)$, and its right adjoint $H^B$ takes $Q\to IB$ to $B\times_{HIB}HQ\to B$. The structure is admissible if $H^B$ is fully faithful for every $B$.

An extension $q:B'\to B$ is monadic if the pullback $q^*:\mathcal C^{\mathcal E}_{/B}\to\mathcal C^{\mathcal E}_{/B'}$ is monadic. This tests the comparison on the slices of extensions. If $\mathcal E$ includes all arrows, it is the effective descent condition of Proposition 51.7.

**Definition 51.9.** An extension $p:E\to B$ is a trivial covering if the naturality square of the unit

$$
\begin{array}{c}
E\xrightarrow{\eta_E}HIE\\
\downarrow p\qquad\downarrow HIp\\
B\xrightarrow{\eta_B}HIB
\end{array}
$$

is a pullback. Call $p$ a covering if a monadic extension $q:B'\to B$ makes $q^*p$ a trivial covering. In this case $q$ splits $p$.

**Proposition 51.10.** In an admissible Galois structure, trivial coverings are stable under pullback along morphisms in $\mathcal E$.

**Proof.** Let $h:B'\to B$ belong to $\mathcal E$. By Definition 51.9, a trivial covering over $B$ is isomorphic to one of the form $B\times_{HIB}HQ\to B$, where $Q\to IB$ is in $\mathcal F$. As $H$ preserves pullbacks and the unit is natural, the pullback along $h$ is

$$
B'\times_{HIB'}H(IB'\times_{IB}Q).
$$

The arrow $IB'\times_{IB}Q\to IB'$ is still an extension. The displayed object lies in the essential image of the right adjoint on extension slices. Admissibility makes this right adjoint fully faithful, so the unit on its essential image is an isomorphism. The unit square of Definition 51.9 then shows that the pullback covering is trivial. $\square$

## 51.5 Normal extensions and the Galois groupoid

**Definition 51.11.** An extension $p:E\to B$ is normal if $p$ is monadic and $p^*p$ is a trivial covering, meaning $p$ is split by itself.

**Definition 51.12.** In an admissible Galois structure, the Galois groupoid of a normal extension $p:E\to B$ is obtained from the kernel pair

$$
E\times_BE\rightrightarrows E
$$

by applying $I$ termwise. Both kernel pair projections are trivial coverings, and $I$ preserves the pullbacks of composable arrows along them. This follows from the pullback calculation in Proposition 51.10 and $I^BH^B\cong\operatorname{id}$. The reflected composition therefore still has the fiber product of composable arrows as its domain.

**External Theorem 51.13 (Fundamental theorem of categorical Galois theory).** Let $\Gamma$ be an admissible Galois structure and $p:E\to B$ a monadic extension. The category of coverings split by $p$ is equivalent to that of internal discrete fibrations over the Galois pregroupoid $\operatorname{Gal}_\Gamma(p)$, with fibration components in $\mathcal F$. This pregroupoid applies $I$ to the kernel pair groupoid diagram of $p$ and retains the object of composable pairs and its projections. In general that object may cease to be a pullback. If $p$ is normal, Definition 51.12 gives an internal groupoid. The equivalent description uses actions of this groupoid whose structure maps to the base object lie in $\mathcal F$. See [Duckerts-Antoine–Everaert, *A classification theorem for normal extensions*, Introduction and §2](https://arxiv.org/abs/1604.02604).

Monadicity first recovers global objects and morphisms on extension slices. Restrict the comparison equivalence to objects whose pullbacks are trivial. Then $I^E\dashv H^E$ identifies the descent data for trivial extensions and gives the internal discrete fibration description.

## 51.6 A classical example

**Proposition 51.14.** Let $L/K$ be a finite Galois extension and $G=\operatorname{Gal}(L/K)$. The category of $L$-vector spaces with descent data for $K\to L$ is equivalent to that of $L$-vector spaces with semilinear $G$-action. Extension of scalars gives an equivalence from $K$-vector spaces to this category.

**Proof.** For a finite Galois extension,

$$
L\otimes_KL\cong\prod_{\sigma\in G}L,\qquad
a\otimes b\longmapsto (a\sigma(b))_{\sigma\in G}.
$$

On the $\sigma$ component, the structure maps are the identity and $\sigma$, respectively. With the variance of Definition 51.1, first apply $v\mapsto1\otimes v$ and then the inverse of the descent isomorphism on that component, giving $\rho_\sigma(av)=\sigma(a)\rho_\sigma(v)$. The $(\sigma,\tau)$ component of the triple tensor product, given by $a\otimes b\otimes c\mapsto a\sigma(b)\sigma\tau(c)$, turns the cocycle condition into $\rho_\sigma\rho_\tau=\rho_{\sigma\tau}$. The correspondence also identifies compatible morphisms. Finally, $K\to L$ is faithfully flat, so Proposition 35.16 identifies $K$-vector spaces with $L$-vector spaces with descent data by extending scalars. $\square$

For $\mathbb C/\mathbb R$, let $c:V\to V$ be a conjugate-semilinear involution and $V^c$ the real vector space of fixed points. For any $v\in V$ put

$$
u=\frac{v+c(v)}2,\qquad w=\frac{v-c(v)}{2i}.
$$

Since $c(iw)=-ic(w)$, substitution gives $c(u)=u$ and $c(w)=w$, with $v=u+iw$. If $u+iw=0$, applying $c$ and subtracting gives $w=0$ and then $u=0$. Thus $V=V^c\oplus iV^c$ as real vector spaces, and the canonical map $\mathbb C\otimes_{\mathbb R}V^c\to V$ is an isomorphism compatible with the semilinear action. A complex-linear map commuting with $c$ is also determined uniquely by its real-linear restriction to $V^c$.

**Proposition 51.15.** Effective descent is invariant under isomorphic replacement. If $e:E'\xrightarrow{\sim}E$ is an isomorphism in $\mathcal C_{/B}$, then $p:E\to B$ is effective descent if and only if $pe:E'\to B$ is effective descent.

**Proof.** The isomorphism $e$ induces an equivalence of slices

$$
e^*:\mathcal C_{/E}\simeq\mathcal C_{/E'}
$$

and, by compatibility of pullback with isomorphisms, an equivalence of descent categories

$$
\operatorname{Desc}(p)\simeq\operatorname{Desc}(pe).
$$

Under these equivalences the comparisons $\operatorname{cmp}_p$ and $\operatorname{cmp}_{pe}$ correspond. Thus either one is an equivalence exactly when the other is. $\square$

Transitions for a finite surjection record points in the same fiber. For a finite Galois extension they also record scalar automorphisms, which is why they recover a semilinear action. Both computations specify objects on the overlap and the directions of the two pullbacks before checking the composition law and compatibility for morphisms.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-51)

<div data-mb-exercise="ct-51-1">

**Exercise 51.1.** Define a descent datum.

</div>

<div data-mb-exercise="ct-51-2">

**Exercise 51.2.** Define the descent category.

</div>

<div data-mb-exercise="ct-51-3">

**Exercise 51.3.** Construct the descent comparison $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$ induced by pullback $p^*$.

</div>

<div data-mb-exercise="ct-51-4">

**Exercise 51.4.** Define an effective descent morphism.

</div>

<div data-mb-exercise="ct-51-5">

**Exercise 51.5.** Prove that isomorphisms are effective descent morphisms.

</div>

<div data-mb-exercise="ct-51-6">

**Exercise 51.6.** State the effective descent property of epimorphisms in a topos.

</div>

<div data-mb-exercise="ct-51-7">

**Exercise 51.7.** Write the slice adjunction $\Sigma_p\dashv p^*$. Explain how an algebra action for $p^*\Sigma_p$ gives invertible transitions, and use it to characterize effective descent.

</div>

<div data-mb-exercise="ct-51-8">

**Exercise 51.8.** Define a categorical Galois structure.

</div>

<div data-mb-exercise="ct-51-9">

**Exercise 51.9.** Define trivial coverings and coverings.

</div>

<div data-mb-exercise="ct-51-10">

**Exercise 51.10.** Prove that trivial coverings are stable under pullback.

</div>

<div data-mb-exercise="ct-51-11">

**Exercise 51.11.** Define a normal extension.

</div>

<div data-mb-exercise="ct-51-12">

**Exercise 51.12.** Define the Galois groupoid.

</div>

<div data-mb-exercise="ct-51-13">

**Exercise 51.13.** State the fundamental theorem of categorical Galois theory and explain the role of monadicity.

</div>

<div data-mb-exercise="ct-51-14">

**Exercise 51.14.** Explain the correspondence between descent data and semilinear group actions for finite Galois extensions. For $\mathbb C/\mathbb R$, prove directly that a complex vector space is recovered from the fixed points of a conjugate-semilinear involution.

</div>

<div data-mb-exercise="ct-51-15">

**Exercise 51.15.** Prove that effective descent is invariant when the covering object is replaced by an isomorphic one.

</div>
