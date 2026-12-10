# Chapter 22 — Higher Algebra, $\infty$-Operads, and Monoidal $\infty$-Categories

Given a right and a left module over an associative algebra, how do we identify their two actions? In sets we take a balanced quotient. In spaces we must also retain the homotopies among these identifications. The two-sided bar construction provides an answer in both settings. To describe the multiplications and units at each level, we first set up the language of operations in several variables and show how it recovers ordinary algebra. We then turn to modules and Morita equivalence. [Chapter 8](08_monoidal_categories.md) [Chapter 19](19_cartesian_fibrations_and_straightening.md)

## 22.1 From Operads to $\infty$-Operads

**Definition 22.1.** An ordinary colored operad records operations with several inputs and one output, together with their composition. A set of colors replaces the single object, and operations take the form

$$
(x_1,\dots,x_n)\to y.
$$

**Definition 22.2.** An $\infty$-operad is given by an $\infty$-category and a functor

$$
\mathcal O^\otimes\to N(\mathbf{Fin}_*)
$$

satisfying the three conditions on lifts, mapping spaces, and fibers in Definition 22.A.

**Remark 22.3.** We use Lurie's convention for $\infty$-operads. Other models include dendroidal sets, simplicial operads, and complete Segal operads.

## 22.2 Active and Inert Morphisms in $\mathbf{Fin}_*$

**Definition 22.4.** Write $\langle n\rangle=\{*,1,\dots,n\}$. A morphism $f:\langle m\rangle\to\langle n\rangle$ is inert if for each $j\in\{1,\dots,n\}$ the set $f^{-1}(j)$ has exactly one element. The morphism $f$ is active if

$$
f^{-1}(*)=\{*\}.
$$

**Proposition 22.5.** Every morphism in $\mathbf{Fin}_*$ factors as an inert morphism followed by an active morphism.

**Proof.** Let $f:\langle m\rangle\to\langle n\rangle$ and put

$$
T=\{i\in\{1,\dots,m\}\mid f(i)\ne *\}.
$$

Take a pointed set $\langle k\rangle$ whose nonbasepoint elements correspond bijectively to $T$. Define

$$
\rho:\langle m\rangle\to\langle k\rangle
$$

by sending the elements of $T$ to the nonbasepoint elements according to that bijection and sending $*$ and $\{1,\dots,m\}\setminus T$ to $*$. Then $\rho$ is inert, because every nonbasepoint of $\langle k\rangle$ has a unique preimage. Define

$$
\alpha:\langle k\rangle\to\langle n\rangle
$$

by sending the nonbasepoint corresponding to $i\in T$ to $f(i)$ and sending $*$ to $*$. Since $f(i)\ne *$ for $i\in T$, we have $\alpha^{-1}(*)=\{*\}$ and $\alpha$ is active. Checking the basepoint and the other elements gives $f=\alpha\rho$. $\square$

**Remark 22.6.** In an $\infty$-operad, inert morphisms govern projections onto the input slots, and active morphisms govern operations on the inputs. The Segal condition says that these slots determine the whole fiber.

For example, send the first and third of four inputs to output 1 and the fourth to output 2, discarding the second. The inert part retains $1,3,4$ in order and renumbers them as $1,2,3$. The active part sends its first two slots to output 1 and its third to output 2. For the input $(X_1,X_2,X_3,X_4)$, the two outputs have active inputs $(X_1,X_3)$ and $(X_4)$, respectively.

## 22.3 Segal Conditions and Multimapping Spaces

For $1\le i\le n$, define the inert morphism

$$
\rho_i:\langle n\rangle\to\langle1\rangle
$$

by $\rho_i(i)=1$ and send every other element, including the basepoint, to $*$.

**Definition 22.A.** Suppose

$$
p:\mathcal O^\otimes\to N(\mathbf{Fin}_*)
$$

is an inner fibration. The following conditions make it an $\infty$-operad.

1. For each inert morphism $f:\langle m\rangle\to\langle n\rangle$ and each object $X$ over $\langle m\rangle$, there is a $p$-coCartesian edge from $X$ over $f$. Call such edges inert edges of $\mathcal O^\otimes$.
2. Given any morphism $f:\langle m\rangle\to\langle n\rangle$ and objects $X,Y$ lying over $\langle m\rangle,\langle n\rangle$ respectively, let $\operatorname{Map}^{f}(X,Y)$ be the fiber over $f$ of the mapping space from $X$ to $Y$. Choose inert edges $Y\to Y_i$ over $\rho_i$. The map induced by postcomposition,
   $$
   \operatorname{Map}^{f}(X,Y)\longrightarrow
   \prod_{i=1}^n\operatorname{Map}^{\rho_i f}(X,Y_i)
   $$
   is an equivalence.
3. For each $n\ge0$, the functor induced by inert edges,
   $$
   \mathcal O^\otimes_{\langle n\rangle}
   \longrightarrow
   \prod_{i=1}^n\mathcal O^\otimes_{\langle1\rangle}
   $$
   is an equivalence. The second condition already gives full faithfulness, so here essential surjectivity suffices.

The last two conditions give the Segal conditions. An object over $\langle n\rangle$ is given by a list $(X_1,\dots,X_n)$ of $n$ colors. When $n=0$ the list is empty and the fiber is equivalent to the terminal $\infty$-category. [Lurie, HA, Definition 2.1.1.10](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Definition 22.B.** Let $X_1,\dots,X_n,Y\in\mathcal O^\otimes_{\langle1\rangle}$. Choose an object $X$ over $\langle n\rangle$ that projects to $X_1,\dots,X_n$. Let

$$
\mu:\langle n\rangle\to\langle1\rangle
$$

be the active morphism sending every nonbasepoint to $1$. The multimapping space from $(X_1,\dots,X_n)$ to $Y$ consists of morphisms covering $\mu$, namely

$$
\operatorname{Mul}_{\mathcal O}(X_1,\dots,X_n;Y)
=\operatorname{fib}_{\mu}\Bigl(
\operatorname{Map}_{\mathcal O^\otimes}(X,Y)
\to
\operatorname{Map}_{N(\mathbf{Fin}_*)}(\langle n\rangle,\langle1\rangle)
\Bigr).
$$

By the Segal condition, the choices of $X$ together with identifications of its entries with $X_1,\dots,X_n$ form a contractible space. The definition therefore depends only on the given colors.

**Example 22.C.** For $n=1$, the space $\operatorname{Mul}_{\mathcal O}(X;Y)$ consists of unary operations. For $n=0$, the space $\operatorname{Mul}_{\mathcal O}(;Y)$ consists of nullary operations. If $\mathcal O^\otimes=C^\otimes$ comes from a symmetric monoidal $\infty$-category, take a coCartesian edge over $\mu$ with the tensor product as its target. Every operation from $X$ to $Y$ lying over $\mu$ factors through that edge, with the factor in the fiber $C$ over $\langle1\rangle$. By the dual of the universal property in Definition 19.1,

$$
\operatorname{Mul}_{C}(X_1,\dots,X_n;Y)
\simeq \operatorname{Map}_{C}(X_1\otimes\cdots\otimes X_n,Y).
$$

The empty tensor product is the monoidal unit.

## 22.4 Monoidal and Symmetric Monoidal $\infty$-Categories

**Definition 22.7.** A symmetric monoidal $\infty$-category is an $\infty$-operad

$$
C^\otimes\to N(\mathbf{Fin}_*)
$$

whose structure functor is a coCartesian fibration. In other words, coCartesian lifts over arbitrary base edges exist with every specified source object. Its underlying $\infty$-category is $C=C^\otimes_{\langle1\rangle}$. Definition 22.A gives the fiber equivalence $C^\otimes_{\langle n\rangle}\simeq C^n$. CoCartesian transport along the folding map $\langle n\rangle\to\langle1\rangle$ gives the $n$-ary tensor product, with $n=0$ giving the tensor unit.

A monoidal $\infty$-category without a symmetry requirement can be represented by a coCartesian fibration $C^\otimes\to N(\Delta^{op})$. Inclusions $[1]\to[n]$ of consecutive pairs of vertices give $n$ projections on passing to the opposite category, and these must induce equivalences $C^\otimes_{[n]}\simeq (C^\otimes_{[1]})^n$. The order of the consecutive intervals retains the order of the inputs. [Lurie, HA, Definition 2.0.0.7 and §4.1.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Example 22.8.** Spaces, spectra, derived $\infty$-categories of chain complexes, and presentable $\infty$-categories all have monoidal $\infty$-category structures for suitable tensor products.

## 22.5 Algebra Objects and the Ordinary Case

**Definition 22.9.** Let $\mathcal O^\otimes$ be an $\infty$-operad and $C^\otimes$ a symmetric monoidal $\infty$-category. An $\mathcal O$-algebra in $C$ is a functor over $N(\mathbf{Fin}_*)$ that preserves inert edges,

$$
\mathcal O^\otimes\to C^\otimes.
$$

Such functors span the full subcategory of the $\infty$-category of functors over the base denoted by

$$
\operatorname{Alg}_{\mathcal O}(C).
$$

**Example 22.10.** When $\mathcal O=E_1$, the category $\operatorname{Alg}_{E_1}(C)$ is the $\infty$-category of associative algebra objects. In the nonsymmetric monoidal setting, an associative algebra can also be defined as an inert-edge-preserving section of $C^\otimes\to N(\Delta^{op})$. Taking $\mathcal O=E_\infty$ and using the symmetric monoidal structure gives the $\infty$-category of commutative algebra objects.

**Proposition 22.Y.** Let $\mathcal C$ be an ordinary monoidal category, viewed as a monoidal $\infty$-category $N(\mathcal C)^\otimes$ with discrete mapping spaces. The $E_1$-algebra objects in $N(\mathcal C)^\otimes$ are exactly the ordinary algebra objects in $\mathcal C$.

**Proof.** An $E_1$-algebra gives an object $A$, a multiplication

$$
\mu:A\otimes A\to A
$$

and a unit

$$
\eta:\mathbb 1\to A,
$$

together with associativity and unit homotopies from the coherence simplices of the $E_1$-operad. The mapping spaces in $N(\mathcal C)^\otimes$ are discrete, so these homotopies yield the ordinary associative and unit laws. Conversely, for an ordered block of inputs use iterated multiplication, and for an empty block use the unit. Apply this construction to each block in order if there are several outputs. The associative law makes multiplication within blocks followed by multiplication of the results agree with direct iterated multiplication. The unit laws handle empty blocks. This defines an associative algebra structure compatible with composition and the inert projections. $\square$

**Proposition 22.Z.** In the symmetric monoidal setting of Definition 22.9, a strong symmetric monoidal $\infty$-functor sends $\mathcal O$-algebras to $\mathcal O$-algebras.

**Proof.** Let $F:C^\otimes\to D^\otimes$ be a functor over $N(\mathbf{Fin}_*)$ preserving coCartesian edges. If

$$
A:\mathcal O^\otimes\to C^\otimes
$$

is an $\mathcal O$-algebra, then the composite

$$
\mathcal O^\otimes\xrightarrow{A}C^\otimes\xrightarrow{F}D^\otimes
$$

preserves inert edges and defines an $\mathcal O$-algebra in $D$. This step only uses preservation of inert edges and therefore also applies to lax symmetric monoidal functors. $\square$

**Example 22.AA.** Under the strong symmetric monoidal functor $\Sigma^\infty_+:\mathcal S\to\mathbf{Sp}$, an $E_\infty$-space maps to an $E_\infty$-ring spectrum. This is the higher analogue of transporting an algebra structure along a monoidal functor. The construction uses the symmetric monoidal structure of this functor.

## 22.6 $E_n$-Algebras

**Definition 22.11.** The $E_n$-operad is given by the homotopy types of little disk configurations in $\mathbb R^n$. The operad $E_1$ governs associative algebras, $E_\infty$ governs homotopy commutative algebras, and finite $n$ govern intermediate degrees of higher commutativity.

**External Theorem 22.12 (Dunn additivity).** For $m,n\ge0$, the Boardman–Vogt tensor product of little disks operads satisfies

$$
E_m\otimes E_n\simeq E_{m+n}.
$$

If $C$ is a presentable symmetric monoidal $\infty$-category and its tensor product separately preserves small colimits, there is a further natural equivalence

$$
\operatorname{Alg}_{E_m}\bigl(\operatorname{Alg}_{E_n}(C)\bigr)
\simeq
\operatorname{Alg}_{E_{m+n}}(C).
$$

The outer algebra structure uses the induced symmetric monoidal structure on $\operatorname{Alg}_{E_n}(C)$. [Lurie, HA, Theorem 5.1.2.2](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 22.7 Free Algebras, Modules, and Relative Tensor Products

**External Theorem 22.13.** Let $\mathcal O^\otimes$ be a small $\infty$-operad and $C$ a presentable symmetric monoidal $\infty$-category whose tensor product preserves small colimits in each variable. Then $\operatorname{Alg}_{\mathcal O}(C)$ is presentable. Choose a set $S$ representing the equivalence classes of colors. The forgetful functor $\operatorname{Alg}_{\mathcal O}(C)\to\prod_{s\in S} C$ evaluating at the chosen colors preserves small limits and small sifted colimits. It is therefore accessible, and the adjoint functor theorem gives a free algebra left adjoint. In the one-color case the target is $C$. [Lurie, HA, §3.1.3 and §3.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Definition 22.14.** For an $E_1$-algebra $A$, the category $\operatorname{LMod}_A(C)$ is the fiber at $A$ of the restriction from algebras for the left-module operad to the algebra color. This two-color operad records ordered operations. An algebra multiplication takes only inputs of the algebra color, and a left-module action takes a string of algebra colors followed by a module color. The empty algebra string gives the algebra unit, and a string containing only the module color gives the identity module operation. Definition 22.D unpacks these data. [Lurie, HA, §4.2.1](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**Definition 22.D.** Let $C^\otimes$ be a monoidal $\infty$-category and $A\in\operatorname{Alg}_{E_1}(C)$. A left $A$-module is an object $M\in C$ with an action

$$
A\otimes M\to M
$$

and all the homotopy coherent associativity and unit laws required by the $E_1$-algebra structure. Left modules form the $\infty$-category

$$
\operatorname{LMod}_A(C).
$$

The right module category $\operatorname{RMod}_A(C)$ is defined dually. If $A,B$ are $E_1$-algebras, an $(A,B)$-bimodule carries a left $A$-action and a right $B$-action that commute coherently. The category is denoted by

$$
{}_{A}\operatorname{BMod}_{B}(C).
$$

**Definition 22.E.** If $M\in\operatorname{RMod}_A(C)$ and $N\in\operatorname{LMod}_A(C)$, their bar construction is the simplicial object

$$
\operatorname{Bar}_\bullet(M,A,N)
$$

with

$$
\operatorname{Bar}_n(M,A,N)=M\otimes A^{\otimes n}\otimes N.
$$

The faces come from the right action of $M$, the left action of $N$, and multiplication in $A$. The degeneracies come from the unit of $A$. When the geometric realization exists, define the relative tensor product by

$$
M\otimes_A N=\left|\operatorname{Bar}_\bullet(M,A,N)\right|.
$$

**External Theorem 22.F.** If $C$ is a presentable monoidal $\infty$-category and its tensor product separately preserves small colimits, the bar construction above has a geometric realization giving the relative tensor product $M\otimes_A N$. For each test object $P\in C$, the space of maps from $M\otimes_A N$ to $P$ is given by

$$
\operatorname{Map}_C(M\otimes_A N,P)
\simeq
\lim_{[n]\in\Delta}\operatorname{Map}_C(M\otimes A^{\otimes n}\otimes N,P).
$$

The points on the right are homotopy coherent $A$-balanced maps. Level $0$ gives $M\otimes N\to P$, level $1$ compares composites through the actions on the two sides, and the higher levels record homotopies compatible with multiplication and the unit. [Lurie, HA, §4.4.2](https://www.math.ias.edu/~lurie/papers/HA.pdf)

**Example 22.G.** If $C=\mathbf{Sp}$ and $A=R$ is a ring spectrum, then $\operatorname{LMod}_R(\mathbf{Sp})$ is the stable $\infty$-category of left $R$-module spectra. For a right $R$-module spectrum $M$ and a left $R$-module spectrum $N$, the relative tensor product

$$
M\otimes_RN
$$

is given by the two-sided bar construction and lifts the derived tensor product to spectra.

**Example 22.AB (The same bar construction in sets and in spaces).** Take $A=C_2=\{1,s\}$ and let both ends be singletons with trivial action. Level $n$ is $C_2^n$. The outer faces drop the corresponding end entries, the interior faces multiply adjacent entries, and the degeneracies insert $1$. This is precisely the nerve of the one-object groupoid with automorphism group $C_2$.

Taking the colimit in $N(\mathbf{Set})$ identifies every element of level $n$ with the images of its vertices, giving a singleton. In spaces $\mathcal S$, view the same $C_2^n$ as discrete spaces and take their geometric realization to obtain the classifying space $BC_2$. It is also connected, yet the loop space at its basepoint is discrete with two points $1,s$. These are the two compatible paths from the earlier homotopy pullback calculation. [Chapter 18](18_limits_adjunctions_in_infinity_categories.md)

## 22.8 Morita Equivalence and Centers

**Definition 22.H.** Let $C$ be a presentable monoidal $\infty$-category whose tensor product preserves small colimits in each variable. The objects of the Morita $(\infty,2)$-category $\operatorname{Mor}_1(C)$ are $E_1$-algebras. A $1$-morphism from $A$ to $B$ is an $(A,B)$-bimodule, a $2$-morphism is a bimodule map, and the higher data come from the bimodule $\infty$-category. Relative tensor product composes $1$-morphisms according to

$$
{}_{B}N_{C}\circ {}_{A}M_{B}
=
{}_{A}(M\otimes_BN)_{C}.
$$

The bar construction and the universal property of relative tensor products give higher associativity. See Chapter 48 for the full construction and higher Morita categories. [Chapter 48](48_higher_morita_traces_and_en_koszul_duality.md)

**Definition 22.N.** In the Morita $\infty$-category, $E_1$-algebras $A$ and $B$ are Morita equivalent if there exist bimodules

$$
{}_{A}M_{B},\qquad {}_{B}N_{A}
$$

and equivalences

$$
M\otimes_BN\simeq A,\qquad
N\otimes_AM\simeq B
$$

as $(A,A)$-bimodules and $(B,B)$-bimodules, respectively. Equivalently, $M$ is an invertible 1-morphism in the Morita $\infty$-category.

**Definition 22.R.** For an $E_1$-algebra $A$, its identity bimodule is $A$ itself, with both $A$-actions given by multiplication

$$
A\otimes A\to A
$$

It is denoted ${}_AA_A$ and is the identity 1-morphism of the object $A$ in the Morita $\infty$-category.

**Proposition 22.S (Unit laws).** In the monoidal category of External Theorem 22.F, if ${}_AM_B$ is an $(A,B)$-bimodule, then there are natural equivalences

$$
A\otimes_A M\simeq M,\qquad M\otimes_BB\simeq M
$$

of $(A,B)$-bimodules.

**Proof.** The first equivalence comes from geometric realization of the bar construction

$$
\operatorname{Bar}_n(A,A,M)=A\otimes A^{\otimes n}\otimes M
$$

The augmentation multiplies the $n+1$ factors of $A$ and then acts on $M$. After forgetting the left action, inserting the unit of $A$ on the far left gives an extra degeneracy. The unit law gives $d_0s_{-1}=\operatorname{id}$, and naturality and associativity give the other extra degeneracy identities. Therefore the realization of the augmentation is an equivalence. The tensor product preserves geometric realizations in each variable, so the realization of bimodules is computed on underlying objects. The forgetful functor also reflects equivalences. For the second equivalence insert the unit of $B$ on the far right. $\square$

**Proposition 22.T.** If ${}_AM_B$ and ${}_BN_A$ define a Morita equivalence, so that

$$
M\otimes_BN\simeq A,\qquad N\otimes_AM\simeq B,
$$

then the tensor functors

$$
-\otimes_AM:\operatorname{RMod}_A(C)\to\operatorname{RMod}_B(C)
$$

and

$$
-\otimes_BN:\operatorname{RMod}_B(C)\to\operatorname{RMod}_A(C)
$$

are inverse equivalences.

**Proof.** For a right $A$-module $P$, associativity of relative tensor products gives

$$
(P\otimes_AM)\otimes_BN
\simeq
P\otimes_A(M\otimes_BN)
\simeq
P\otimes_AA
\simeq
P,
$$

The last step is Proposition 22.S. For a right $B$-module $Q$, the same argument gives

$$
(Q\otimes_BN)\otimes_AM
\simeq
Q\otimes_B(N\otimes_AM)
\simeq
Q\otimes_BB
\simeq
Q.
$$

These equivalences are natural in module morphisms, so the two functors are inverse equivalences. $\square$

**Example 22.U (Morita equivalence of matrix algebras).** Let $k$ be a field, let $V$ be a nonzero finite-dimensional $k$-vector space, and put $A=\operatorname{End}_k(V)$. Take

$$
M={}_AV_k,\qquad N={}_kV^*_A.
$$

Then $A$ and $k$ are Morita equivalent.

**Proof.** The first composite is

$$
M\otimes_kN=V\otimes_kV^*\to\operatorname{End}_k(V)=A,
$$

sending $v\otimes\varphi$ to the rank-one operator $w\mapsto v\varphi(w)$. Finite-dimensional linear algebra makes it an isomorphism of vector spaces. The left and right $A$-actions are composition on the left and right of operators, so it is an isomorphism of $(A,A)$-bimodules.

The second composite is

$$
N\otimes_AM=V^*\otimes_{\operatorname{End}_k(V)}V\to k,\qquad
\varphi\otimes v\mapsto\varphi(v).
$$

This map respects the $A$-balancing relations. Choose a basis $e_1,\dots,e_n$ and its dual basis $e^1,\dots,e^n$. The matrix units $E_{1i}$ satisfy $e^i=e^1E_{1i}$ and $E_{1i}e_j=\delta_{ij}e_1$, so $e^i\otimes e_j=\delta_{ij}(e^1\otimes e_1)$ in the balanced tensor product. Evaluation carries the latter generator to $1$ and is therefore an isomorphism. This verifies both inverse conditions of Definition 22.N. $\square$

**Definition 22.I.** In our presentable symmetric monoidal setting, the center of an $E_1$-algebra $A$ is the internal endomorphism object of its regular bimodule,

$$
Z(A)=\operatorname{End}_{{}_{A}\operatorname{BMod}_{A}(C)}(A).
$$

Its representing property identifies the space of maps from $T\in C$ to $Z(A)$ with the space of bimodule maps from $T\otimes A$ to $A$, naturally in $T$. The bimodule actions act through the $A$ factor. The next theorem describes the resulting multiplication structure.

**External Theorem 22.J (A higher Deligne theorem).** Let $C$ be a presentable symmetric monoidal stable $\infty$-category whose tensor product separately preserves small colimits. For an $E_n$-algebra $A$ in $C$, its $E_n$-center, or higher Hochschild cochains, has a natural $E_{n+1}$-algebra structure. For $n=1$, the center is the endomorphism object of the regular bimodule of Definition 22.I, giving the $E_2$-structure on ordinary Hochschild cochains. [Lurie, HA, §5.3.1](https://www.math.ias.edu/~lurie/papers/HA.pdf)

## 22.9 Two-Dimensional Topological Field Theory (Optional)

### Circles, Pairs of Pants, and Frobenius Algebras

**Definition 22.W.** A commutative Frobenius algebra over a field $k$ is a finite-dimensional commutative $k$-algebra $A$ together with a linear functional

$$
\varepsilon:A\to k
$$

such that the pairing

$$
\langle a,b\rangle=\varepsilon(ab)
$$

is nondegenerate.

**Proposition 22.X.** A commutative Frobenius algebra gives the algebraic data of an ordinary two-dimensional oriented TFT. The circle has value $A$. Pairs of pants give the multiplication $\mu:A\otimes A\to A$ and its adjoint comultiplication $\Delta:A\to A\otimes A$. Disks give the unit $\eta:k\to A$ and counit $\varepsilon:A\to k$.

**Proof.** The nondegenerate pairing gives an isomorphism $A\cong A^*$. Let $\Delta$ be the adjoint of multiplication $\mu$ with respect to this pairing, meaning that

$$
\langle \mu(a,b),c\rangle
=
\langle a\otimes b,\Delta(c)\rangle
$$

for all $a,b,c\in A$. Coassociativity is adjoint to associativity, and the counit law is adjoint to the unit law, with $\varepsilon(a)=\langle 1,a\rangle$. To verify the Frobenius identity for the multiplication and comultiplication,

$$
(\mu\otimes1)(1\otimes\Delta)=\Delta\mu=(1\otimes\mu)(\Delta\otimes1).
$$

pair the value of the left side on $a\otimes b$ with $x\otimes y$. By $\langle ax,u\rangle=\langle x,au\rangle$, the result equals $\langle ax\otimes y,\Delta(b)\rangle=\varepsilon(axyb)$. The middle term gives $\langle xy,ab\rangle$ and the right term gives $\langle x\otimes by,\Delta(a)\rangle$, both equal to the same scalar. Nondegeneracy of the tensor pairing makes the three morphisms equal. These equations verify the algebraic compatibility of circles, pairs of pants, and disks. Decomposing arbitrary surfaces into generating surfaces and proving that the relations suffice uses the topological presentation of the two-dimensional bordism category. $\square$

### Values at Points and Full Dualizability

**Definition 22.O.** An object of a symmetric monoidal $(\infty,n)$-category is fully dualizable if it has a dual and if its evaluation and coevaluation 1-morphisms, and the successive higher adjoints, exist up through level $n$. This is the finiteness condition on the value at a point in a higher-dimensional topological field theory.

**External Theorem 22.P (The cobordism hypothesis).** The fully extended framed $n$-dimensional topological field theories valued in a symmetric monoidal $(\infty,n)$-category $\mathcal C$ are classified by the fully dualizable objects of $\mathcal C$. Evaluating at the point with its standard framing gives an equivalence of $\infty$-groupoids

$$
\bigl(\operatorname{Fun}^{\otimes}(\operatorname{Bord}^{fr}_n,\mathcal C)\bigr)^{\simeq}
\simeq
(\mathcal C^{fd})^{\simeq}.
$$

The right side is the maximal subgroupoid of fully dualizable objects and their equivalences. [Lurie, On the Classification of Topological Field Theories, Theorem 2.4.6](https://arxiv.org/abs/0905.0465)

**Example 22.Q.** In the two-dimensional $k$-linear Morita setting, the unit $k$ and its Morita equivalent object $M_r(k)$ for $r\ge1$ give equivalent values at a point. The bimodules of Example 22.U implement the equivalence of the matrix algebra with $k$.

**External Theorem 22.V (The smoothness and properness criterion).** In the Morita $(\infty,2)$-category of small idempotent-complete stable $k$-linear $\infty$-categories, the fully dualizable objects are the smooth and proper ones. In a dg category model $\mathcal A$, properness means that each Hom complex is perfect over $k$. Smoothness means that the diagonal bimodule is perfect over $\mathcal A^{op}\otimes_k^{\mathbb L}\mathcal A$.

## 22.10 Factorization Homology on Manifolds (Optional)

**Definition 22.K.** Let $A$ be an $E_n$-algebra in coefficients satisfying the symmetric monoidal version of Theorem 22.F, and let $M$ be a framed $n$-dimensional manifold. Factorization homology takes a colimit over finite disjoint unions of disks embedded in $M$.

$$
\int_M A\simeq \operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_n/M} A(U),
$$

Definition 42.5 writes the formula as a pointwise left Kan extension and specifies how disk embeddings act in the diagram.

**Example 22.L.** Under the stable coefficient hypotheses of Theorem 42.12, for an $E_1$-algebra $A$, factorization homology of the circle recovers Hochschild homology.

$$
\int_{S^1}A\simeq HH(A).
$$

Theorem 42.12 proves the formula using the two intervals in the intersection of two open arcs.

**External Theorem 22.M.** Under the coefficient hypotheses of Definition 22.K, if a manifold $M$ has the collar gluing of Definition 42.9, then $\int_M A$ is the relative tensor product of the factorization homologies of the two pieces over the algebra associated to their common collar. Theorem 42.10 states the formula and hypotheses. [Chapter 42](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md)

## Exercises

[Solutions to this chapter's exercises](SOLUTIONS.md#chapter-22)

<div data-mb-exercise="ct-22-1">

**Exercise 22.1.** Compare the algebra objects of an ordinary monoidal category with Definition 22.9.

</div>

<div data-mb-exercise="ct-22-2">

**Exercise 22.2.** How does an $E_\infty$-structure in a symmetric monoidal $\infty$-category compare binary multiplication with multiplication after swapping the inputs? What equality does that compatibility give if the target comes from the nerve of an ordinary symmetric monoidal category?

</div>

<div data-mb-exercise="ct-22-3">

**Exercise 22.3.** Look up the objects and the definition of inert morphism in $\mathbf{Fin}_*$.

</div>

<div data-mb-exercise="ct-22-4">

**Exercise 22.4.** Explain informally why a ring spectrum can be viewed as an $E_1$-algebra.

</div>

<div data-mb-exercise="ct-22-5">

**Exercise 22.5.** Read the hypotheses on presentable monoidal $\infty$-categories in Higher Algebra. List the uses of colimit preservation by the tensor product.

</div>

<div data-mb-exercise="ct-22-6">

**Exercise 22.6.** For $f:\langle3\rangle\to\langle2\rangle$ with $f(1)=1,f(2)=*,f(3)=1$, write the inert–active factorization of Proposition 22.5.

</div>

<div data-mb-exercise="ct-22-7">

**Exercise 22.7.** Explain how inert morphisms select input slots and how active morphisms describe operations.

</div>

<div data-mb-exercise="ct-22-8">

**Exercise 22.8.** Write down $\rho_2:\langle3\rangle\to\langle1\rangle$ and verify that it is inert.

</div>

<div data-mb-exercise="ct-22-9">

**Exercise 22.9.** Explain why the Segal condition allows an object of $\mathcal O^\otimes_{\langle n\rangle}$ to be viewed as a list of $n$ colors.

</div>

<div data-mb-exercise="ct-22-10">

**Exercise 22.10.** For ordinary rings and modules, write out the left-module action of Definition 22.D as the usual map $A\times M\to M$.

</div>

<div data-mb-exercise="ct-22-11">

**Exercise 22.11.** Write down $\operatorname{Bar}_0(M,A,N)$, $\operatorname{Bar}_1(M,A,N)$, and $\operatorname{Bar}_2(M,A,N)$.

</div>

<div data-mb-exercise="ct-22-12">

**Exercise 22.12.** Use $A=C_2$ from Example 22.AB. Replace the ends by the right regular $A$-set $M=A$ and the singleton $N=*$ with trivial action. Give the two face maps at level $1$ of the bar construction and use them to compute the relative tensor product in sets.

</div>

<div data-mb-exercise="ct-22-13">

**Exercise 22.13.** Explain why the composition of two bimodules in the Morita $\infty$-category is given by the relative tensor product.

</div>

<div data-mb-exercise="ct-22-14">

**Exercise 22.14.** For an ordinary algebra, which elements form $Z(A)$? Compare your answer with Definition 22.I.

</div>

<div data-mb-exercise="ct-22-15">

**Exercise 22.15.** Relate $\int_{S^1}A\simeq HH(A)$ to the cyclic bar construction.

</div>

<div data-mb-exercise="ct-22-16">

**Exercise 22.16.** Expand the definition of Morita equivalence and explain why $M\otimes_BN\simeq A$ and $N\otimes_AM\simeq B$ express the two inverse conditions.

</div>

<div data-mb-exercise="ct-22-17">

**Exercise 22.17.** Explain how full dualizability strengthens dualizability.

</div>

<div data-mb-exercise="ct-22-18">

**Exercise 22.18.** Use the cobordism hypothesis to explain why a fully extended TFT is determined by its value at a point.

</div>

<div data-mb-exercise="ct-22-19">

**Exercise 22.19.** Describe the left and right actions of the identity bimodule ${}_AA_A$ and explain why it is an $(A,A)$-bimodule.

</div>

<div data-mb-exercise="ct-22-20">

**Exercise 22.20.** Prove $A\otimes_AM\cong M$ for ordinary rings.

</div>

<div data-mb-exercise="ct-22-21">

**Exercise 22.21.** Suppose $M,N$ give a Morita equivalence. Verify on objects that the two possible composites of the tensor functors of Proposition 22.T are isomorphic to the identities.

</div>

<div data-mb-exercise="ct-22-22">

**Exercise 22.22.** For $A=M_n(k)$, express the isomorphism from $k^n\otimes_k(k^n)^*$ to $A$ using matrix units.

</div>

<div data-mb-exercise="ct-22-23">

**Exercise 22.23.** Explain why properness is a finiteness condition on Hom objects.

</div>

<div data-mb-exercise="ct-22-24">

**Exercise 22.24.** Give the reason why $\Delta$ is uniquely determined by $\mu$ and the pairing in a commutative Frobenius algebra.

</div>

<div data-mb-exercise="ct-22-25">

**Exercise 22.25.** In the Frobenius-algebra data of a two-dimensional TFT, explain why the cylinder represents the identity operator.

</div>

<div data-mb-exercise="ct-22-26">

**Exercise 22.26.** Compare evaluation at a circle in an ordinary two-dimensional TFT with evaluation at a point in a fully extended TFT.

</div>

<div data-mb-exercise="ct-22-27">

**Exercise 22.27.** Write the associativity and unit diagrams for an algebra object in an ordinary monoidal category.

</div>

<div data-mb-exercise="ct-22-28">

**Exercise 22.28.** Explain why homotopy coherent associativity reduces to ordinary associativity when the mapping spaces are discrete.

</div>

<div data-mb-exercise="ct-22-29">

**Exercise 22.29.** Let $F:C^\otimes\to D^\otimes$ be a strong monoidal functor. Explain how it takes the multiplication of an ordinary algebra object $A$ to the multiplication of $FA$.

</div>
