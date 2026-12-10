# Appendix D — Stone Duality and Gleason Covers

## D.0 Purpose

Construct the Stone space from ultrafilters on a Boolean algebra, then use the regular open algebra to construct the projective cover of any compact Hausdorff space. Appendix N gives the full proof of Stone duality, Appendix J checks the cover and irreducibility, and Appendix O proves projectivity of extremally disconnected spaces.

## D.1 Boolean algebras

**Definition D.1.** A Boolean algebra is a set $B$ with operations

$$
\wedge,\quad \vee,\quad \neg,\quad 0,\quad 1
$$

satisfying the finite meet, finite join, complement, and distributivity laws, and

$$
b\wedge\neg b=0,\qquad b\vee\neg b=1.
$$

It is complete if every subset $A\subset B$ has a supremum $\bigvee A$ and an infimum $\bigwedge A$.

**Example D.2.** If $X$ is a topological space, its clopen subsets form a Boolean algebra

$$
\operatorname{Clop}(X).
$$

For a finite discrete set $X$,

$$
\operatorname{Clop}(X)=\mathcal P(X).
$$

## D.2 Stone spaces

**Definition D.3.** For a Boolean algebra $B$, define its Stone space

$$
\operatorname{Stone}(B)
$$

as the set of Boolean algebra homomorphisms

$$
\varphi:B\to\{0,1\}
$$

For $b\in B$, put

$$
U_b=\{\varphi\mid \varphi(b)=1\}.
$$

Give the space the topology with clopen basis the sets $U_b$.

**Proposition D.4.** The space $\operatorname{Stone}(B)$ is compact, Hausdorff, and totally disconnected.

**Proof.** For Hausdorff separation, if $\varphi\ne\psi$, choose $b$ with $\varphi(b)\ne\psi(b)$. Then $U_b$ and $U_{\neg b}$ separate the two points. Total disconnectedness follows from the clopen basis.

For compactness, use Alexander's subbase theorem. A family of basic closed sets with the finite intersection property gives a proper filter in $B$. The Boolean prime ideal theorem, in its filter formulation, extends it to an ultrafilter, which is equivalent to a point $\varphi:B\to\{0,1\}$. $\square$

**Theorem D.5 (Stone duality).** The functor

$$
X\mapsto \operatorname{Clop}(X)
$$

gives a contravariant equivalence between profinite spaces and Boolean algebras.

**Proof.** For a Boolean algebra $B$, the map

$$
B\to \operatorname{Clop}(\operatorname{Stone}(B)),\qquad b\mapsto U_b
$$

is an isomorphism of Boolean algebras. Injectivity follows from separation of elements by ultrafilters. For surjectivity, the sets $U_b$ are a clopen basis of a compact space. Any clopen set is covered by finitely many $U_b$ and so is a union $U_{b_1\vee\cdots\vee b_n}$.

Conversely, for a profinite space $X$, a point $x\in X$ gives a homomorphism

$$
\operatorname{Clop}(X)\to\{0,1\},\qquad U\mapsto 1_{x\in U}.
$$

This defines a homeomorphism

$$
X\cong \operatorname{Stone}(\operatorname{Clop}(X)).
$$

Naturality follows from taking inverse images of clopen sets along continuous maps. $\square$

## D.3 Equivalent descriptions of profinite spaces

**Proposition D.6.** For a compact Hausdorff space $X$, the following are equivalent.

1. The space $X$ is profinite.
2. The space $X$ is compact, Hausdorff, and totally disconnected.
3. The space $X$ is an inverse limit of finite discrete spaces.
   $$
   X\simeq \varprojlim_i X_i.
   $$

**Proof.** For $(3)\Rightarrow(2)$, finite discrete spaces are compact, Hausdorff, and totally disconnected, and inverse limits preserve these properties.

For $(2)\Rightarrow(3)$, let $X_{\mathcal P}$ be the finite discrete set of parts of a finite clopen partition $\mathcal P$ of $X$. A refinement $\mathcal Q$ of $\mathcal P$ gives a natural surjection $X_{\mathcal Q}\to X_{\mathcal P}$. All the finite clopen partitions form a filtered system, and the natural map

$$
X\to\varprojlim_{\mathcal P}X_{\mathcal P}
$$

is a homeomorphism. Clopen sets separate points, giving injectivity. Compactness and the finite intersection property give surjectivity. The equivalence of $(1)$ and $(2)$ is the convention for the definition. $\square$

## D.4 Extremally disconnected spaces and complete Boolean algebras

**Definition D.7.** A topological space $X$ is extremally disconnected if the closure $\overline U$ of every open set $U\subset X$ is open.

An extremally disconnected compact Hausdorff space is often called Stonean.

**Proposition D.8.** If $B$ is a complete Boolean algebra, $\operatorname{Stone}(B)$ is extremally disconnected. If $X$ is an extremally disconnected profinite space, $\operatorname{Clop}(X)$ is a complete Boolean algebra.

**Proof.** Put $X=\operatorname{Stone}(B)$ and let $U\subset X$ be open. Form the join of all $b$ with $U_b\subset U$.

$$
c=\bigvee_{U_b\subset U} b.
$$

Then $\overline U=U_c$. The inclusion $\overline U\subset U_c$ follows from $U\subset U_c$. For the reverse inclusion, suppose $\varphi(c)=1$ and take a basic neighborhood $U_d$ of $\varphi$. We have $d\wedge c\ne0$, and completeness gives

$$
d\wedge c=\bigvee_{U_b\subset U}(d\wedge b),
$$

so $d\wedge b\ne0$ for some $b$. Hence $U_d\cap U_b\ne\varnothing$, and $U_d$ meets $U$. Thus $\varphi\in\overline U$.

Conversely, if $X$ is extremally disconnected and $\{V_i\}_{i\in I}$ is a family of clopen subsets, then

$$
\bigvee_i V_i=\overline{\bigcup_i V_i}
$$

is clopen. Complementation converts infima into suprema, giving all suprema and infima. $\square$

## D.5 Gleason cover

Let $X$ be compact Hausdorff, and let $\operatorname{RO}(X)$ denote its regular open subsets,

$$
U=\operatorname{int}\overline U.
$$

with operations

$$
U\wedge V=U\cap V,\qquad
U\vee V=\operatorname{int}\overline{U\cup V},\qquad
\neg U=\operatorname{int}(X\setminus U)
$$

These make $\operatorname{RO}(X)$ a complete Boolean algebra.

**Theorem D.9 (Gleason covers).** Every compact Hausdorff space $X$ has an extremally disconnected compact Hausdorff space $E_X$ and an irreducible continuous surjection

$$
p:E_X\to X.
$$

One can take

$$
E_X=\operatorname{Stone}(\operatorname{RO}(X)).
$$

**Proof.** Theorem J.9 of Appendix J checks that $E_X$ is extremally disconnected and the map $p$ defined by intersections of closures of opens in the ultrafilter is continuous, surjective, and irreducible. $\square$

## D.6 Projectivity of extremally disconnected objects

**Theorem D.10 (Gleason).** In $\mathbf{CHaus}$ a compact Hausdorff space $E$ is projective with respect to surjections if and only if it is extremally disconnected.

In other words, for every surjection $q:Y\to X$ and continuous map $f:E\to X$ there is a continuous map $\tilde f:E\to Y$ such that

$$
q\circ\tilde f=f.
$$

**Proof.** [Theorem O.6 of Appendix O](O_gleason_projectivity_modules.md#o4-lifting-for-compact-hausdorff-spaces) proves lifting from extremal disconnectedness, and Theorem O.7 proves the converse. $\square$

The later arguments use the lifting property of this theorem. The logical dependence in Volume I is

$$
\text{Gleason's theorem}\Rightarrow \mathbf{ED}\text{ is projective against surjections}\Rightarrow (-)(E)\text{ is exact}.
$$

## D.7 Uses in the main chapters

The main chapters use this appendix as follows.

1. Chapter 2 uses Proposition D.6 to write a profinite space as an inverse limit of finite discrete spaces.
2. Chapter 6 uses Theorem D.9 to cover every compact Hausdorff space by an extremally disconnected space.
3. Chapter 7 uses Theorem D.10 to make extremally disconnected spaces projective test objects.
4. Chapters 12 and later compute solid and analytic structures with extremally disconnected and profinite objects.
5. Appendix J develops the regular-open construction in Theorem D.9.

## Exercises

**Exercise D.1.** Prove that $\operatorname{RO}(X)$ is a Boolean algebra under the stated operations.

**Exercise D.2.** For a finite discrete set $S$, write out the homeomorphism $\operatorname{Stone}(\mathcal P(S))\cong S$.

**Exercise D.3.** Let $X$ be the Cantor set. Show that it is profinite and fails to be extremally disconnected.

**Exercise D.4.** Prove that a retract of an extremally disconnected compact Hausdorff space is extremally disconnected.
